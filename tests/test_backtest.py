"""Тесты для bot/backtest.py — симулятор сделок."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

from backtest import generate_synthetic_data, print_report, simulate, stats
from strategy import (
    Direction,
    Signal,
    detect_signals,
    is_bullish_engulfing,
    prepare_dataframe,
)

ROOT = Path(__file__).resolve().parent.parent


def _run(bars, direction=Direction.LONG, **kwargs):
    """Сделка от 1.1000 со стопом 20 пипсов и целью 40. bars — свечи после входа."""
    flat = (1.1, 1.1, 1.1, 1.1)
    df = pd.DataFrame(
        [flat, *bars],
        columns=["open", "high", "low", "close"],
        index=pd.date_range("2026-01-05", periods=len(bars) + 1, freq="h"),
    )
    side = 1 if direction == Direction.LONG else -1
    signal = Signal(
        bar_index=0,
        timestamp=df.index[0],
        direction=direction,
        entry=1.1,
        stop=1.1 - side * 0.0020,
        take=1.1 + side * 0.0040,
        stop_pips=20,
        rr=2,
        reason="тест",
    )
    return simulate(df, [signal], **kwargs)


class TestOneSimulator:
    """Сделку считает один симулятор — правила проверяются здесь, для всех."""

    def test_every_tool_uses_the_same_function(self):
        """Копии расходились: одна не видела гэп, другая — спред."""
        import multi_pair_backtest
        import strategy_scan
        from strategies import compare

        for module in (multi_pair_backtest, strategy_scan, compare):
            assert module.simulate is simulate, module.__name__

    def test_spread_is_paid_once_per_trade(self):
        up = (1.1, 1.1045, 1.0995, 1.1042)
        (trade,) = _run([up], spread_pips=1.0)
        assert trade.pnl_pips == pytest.approx(39)
        assert trade.pnl_r == pytest.approx(1.95)
        down = (1.1, 1.1005, 1.0975, 1.0978)
        (trade,) = _run([down], spread_pips=1.0)
        assert trade.pnl_r == pytest.approx(-1.05)

    def test_candle_touching_both_levels_is_a_loss(self):
        both = (1.1, 1.1050, 1.0950, 1.1)
        for direction in (Direction.LONG, Direction.SHORT):
            (trade,) = _run([both], direction)
            assert (trade.outcome, trade.bars_held) == ("loss", 1)
            assert trade.pnl_r == pytest.approx(-1)

    def test_signal_on_the_last_candle_is_not_a_trade(self):
        assert _run([]) == []


class TestSimulate:
    def test_empty_signals(self, synthetic_ohlc):
        trades = simulate(synthetic_ohlc, [])
        assert trades == []

    def test_simulation_produces_trades(self, synthetic_ohlc):
        df = prepare_dataframe(synthetic_ohlc)
        signals = detect_signals(df)
        if not signals:
            pytest.skip("No signals generated on test data")
        trades = simulate(df, signals)
        # Если сигналы есть — должны быть сделки
        assert len(trades) > 0
        assert len(trades) <= len(signals)

    def test_no_overlapping_trades(self, synthetic_ohlc):
        """Симулятор не должен открывать новую сделку, пока есть открытая."""
        df = prepare_dataframe(synthetic_ohlc)
        signals = detect_signals(df)
        trades = simulate(df, signals)
        # Сортируем по времени входа
        for i in range(1, len(trades)):
            # Время входа следующей >= время выхода предыдущей
            assert trades[i].entry_time >= trades[i - 1].exit_time

    def test_trade_outcome_values(self, synthetic_ohlc):
        df = prepare_dataframe(synthetic_ohlc)
        signals = detect_signals(df)
        trades = simulate(df, signals)
        for t in trades:
            assert t.outcome in ("win", "loss", "timeout")
            # PnL соответствует исходу
            if t.outcome == "win":
                assert t.pnl_r > 0
            elif t.outcome == "loss":
                # Стоп = 1R убытка
                assert t.pnl_r == pytest.approx(-1.0, abs=0.01)


class TestStats:
    def test_empty_trades(self):
        s = stats([])
        assert s["total"] == 0

    def test_profit_by_timeout_is_a_win(self):
        """Иначе win rate расходился с журналом и другими инструментами."""
        drift = (1.1, 1.1012, 1.0995, 1.1010)
        trades = _run([drift])
        assert trades[0].outcome == "timeout"
        s = stats(trades)
        assert (s["wins"], s["losses"], s["timeouts"]) == (1, 0, 1)
        assert s["win_rate"] == 1

    def test_small_plus_is_not_called_a_losing_strategy(self, capsys):
        up, down = (1.1, 1.1045, 1.0995, 1.1042), (1.1, 1.1005, 1.0975, 1.0978)
        trades = _run([up]) * 11 + _run([down]) * 20
        print_report(stats(trades))  # Profit Factor 1.1
        assert "убыточна" not in capsys.readouterr().out

    def test_stats_structure(self, synthetic_ohlc):
        df = prepare_dataframe(synthetic_ohlc)
        signals = detect_signals(df)
        trades = simulate(df, signals)
        if not trades:
            pytest.skip("No trades")
        s = stats(trades)
        required = {
            "total",
            "wins",
            "losses",
            "win_rate",
            "profit_factor",
            "expectancy_r",
            "total_r",
            "max_drawdown_r",
        }
        assert required.issubset(s.keys())

    def test_winrate_consistency(self, synthetic_ohlc):
        df = prepare_dataframe(synthetic_ohlc)
        signals = detect_signals(df)
        trades = simulate(df, signals)
        if not trades:
            pytest.skip("No trades")
        s = stats(trades)
        # WR = wins / total
        expected_wr = s["wins"] / s["total"] if s["total"] else 0
        assert s["win_rate"] == pytest.approx(expected_wr)

    def test_profit_factor_positive_when_all_wins(self):
        """Если все сделки прибыльные — PF = inf."""
        from backtest import Trade
        import pandas as pd

        trades = [
            Trade(
                entry_time=pd.Timestamp("2025-01-01"),
                exit_time=pd.Timestamp("2025-01-02"),
                direction="long",
                entry=1.08,
                stop=1.07,
                take=1.10,
                exit_price=1.10,
                outcome="win",
                pnl_pips=200,
                pnl_r=2.0,
                reason="test",
                bars_held=24,
            )
        ]
        s = stats(trades)
        assert s["wins"] == 1
        assert s["losses"] == 0
        assert s["profit_factor"] == float("inf")


class TestSyntheticData:
    def test_generate_synthetic_data(self):
        df = generate_synthetic_data(100)
        assert len(df) == 100
        assert all(col in df.columns for col in ["open", "high", "low", "close"])
        # High >= max(open, close)
        assert (df["high"] >= df[["open", "close"]].max(axis=1)).all()
        # Low <= min(open, close)
        assert (df["low"] <= df[["open", "close"]].min(axis=1)).all()

    def test_engulfing_is_possible(self):
        """Открытие ровно по прошлому закрытию делало поглощение невозможным."""
        import pattern_scanner

        for df in (generate_synthetic_data(500), pattern_scanner.generate_synthetic()):
            rows = [row for _, row in df.iterrows()]
            assert any(map(is_bullish_engulfing, rows, rows[1:]))


def test_walk_forward_trades_even_in_short_windows():
    """При 8 окнах EMA200 не успевала разогнаться: 0 сделок в каждом."""
    import walk_forward

    results = walk_forward.walk_forward(walk_forward.generate_synthetic(), 8)
    assert sum(r["test_trades"] for r in results) > 0


def test_overfit_scan_uses_the_yen_pip(tmp_path, monkeypatch):
    import overfit_scan

    csv = tmp_path / "USDJPY_1h.csv"
    csv.write_text("datetime,open,high,low,close\n" + "2026-01-05,1,1,1,1\n" * 10)
    pips = set()
    evaluate = overfit_scan.evaluate

    def spy(df, params):
        pips.add(params["pip_size"])
        return evaluate(df, params)

    monkeypatch.setattr(overfit_scan, "evaluate", spy)
    overfit_scan.scan(csv)
    assert pips == {0.01}


@pytest.mark.parametrize(
    ("name", "extra"),
    [("USDJPY_1h.csv", []), ("my-data.csv", ["--pair", "GBP/JPY"])],
)
def test_backtest_command_uses_the_yen_pip(tmp_path, monkeypatch, name, extra):
    """С пипсом 0.0001 команда ставила «✅» убыточной стратегии на иене."""
    import backtest

    csv = tmp_path / name
    backtest.generate_synthetic_data(300).rename_axis("datetime").to_csv(csv)
    pips = []
    monkeypatch.setattr(
        backtest, "detect_signals", lambda df, **kw: pips.append(kw["pip_size"]) or []
    )
    monkeypatch.setattr(
        backtest, "simulate", lambda *a, **kw: pips.append(kw["pip_size"]) or []
    )
    monkeypatch.setattr("sys.argv", ["backtest.py", "--csv", str(csv), *extra])
    monkeypatch.chdir(tmp_path)
    backtest.main()
    assert pips == [0.01, 0.01]


def test_simulator_does_not_need_matplotlib():
    """Панель Streamlit берёт симулятор, а в её requirements matplotlib нет."""
    code = "import sys; sys.modules['matplotlib'] = None; import backtest"
    subprocess.run([sys.executable, "-c", code], cwd=ROOT / "bot", check=True)


@pytest.mark.parametrize("suffix", ["", ".en", ".uz"])
def test_readme_shows_the_real_output(suffix):
    """Пример вывода на странице обязан совпадать с тем, что увидит читатель."""
    df = prepare_dataframe(generate_synthetic_data())
    s = stats(simulate(df, detect_signals(df)))
    page = (ROOT / "_mkdocs" / "bot" / f"README{suffix}.md").read_text(encoding="utf-8")
    for shown in (
        f"{s['win_rate']:.1%}",
        f" {s['profit_factor']:.2f}\n",
        f"{s['expectancy_r']:+.2f}R",
        f"{s['total_r']:+.2f}R",
        f" {s['max_drawdown_r']:.2f}R\n",
    ):
        assert shown in page, shown
