"""Денежные расчёты, сверенные с числами, посчитанными руками.

Каждый случай здесь — ошибка, которая уже была на сайте или в инструментах.
Ожидаемые значения выписаны числами, а не формулой: формула в тесте повторила
бы ту же ошибку.
"""

from __future__ import annotations

import argparse
import importlib.util
import shutil
from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from tests.test_widget_logic import call

ROOT = Path(__file__).resolve().parent.parent
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="нет node")


# ─────────── Маржа: залог берётся в базовой валюте ───────────

# То же самое для Python проверяет test_fx_math.py.
# 0.1 лота, плечо 1:100 → 10 000 единиц базовой валюты / 100 = 100 единиц.
MARGIN = {
    "EURUSD": (1.08, None, 108.0),  # 100 EUR × 1.08
    "USDJPY": (150.0, None, 100.0),  # 100 USD, курс иены ни при чём
    "EURJPY": (162.0, 1.08, 108.0),  # 100 EUR × 1.08, а не × 162
}


@needs_node
@pytest.mark.parametrize("pair", MARGIN)
def test_margin_widget_gives_the_same(pair):
    price, base_rate, expected = MARGIN[pair]
    got = call("margin", "__fxCalcMargin", 0.1, price, 100, 100000, pair, base_rate)
    assert got == pytest.approx(expected)


# ─────────── Тренажёр объёма и срок декларации в браузере ───────────


@needs_node
def test_sizing_drill_never_teaches_to_exceed_the_risk():
    for problem in call("sizing-drill", "__fxDrillProblems", 300):
        lot = problem["lot"]
        assert lot >= 0.01
        assert lot in problem["options"]
        assert len(set(problem["options"])) == 4
        assert lot * problem["stop"] * 10 <= problem["riskUsd"] + 1e-6, problem


@needs_node
@pytest.mark.parametrize(
    ("today", "year"),
    [("2027-01-15", 2027), ("2027-04-01", 2027), ("2027-04-02", 2028)],
)
def test_declaration_year_is_the_nearest_first_of_april(today, year):
    spec = importlib.util.spec_from_file_location(
        "tax_calculator", ROOT / "uz" / "tax-calculator.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert module.declaration_year(date.fromisoformat(today)) == year
    assert call("tax", "__fxDeclarationYear", today) == year


# ─────────── Ведение позиции и «навык или везение» ───────────


def test_partial_is_booked_when_one_candle_jumps_to_the_target():
    """Половина на +1R, половина на +2R = +1.5R, даже если свеча дошла сразу."""
    from forex_toolkit.position_management import Plan, simulate

    candles = [
        {"open": 100, "high": 100, "low": 100, "close": 100},
        {"open": 100, "high": 125, "low": 99, "close": 122},
    ]
    outcome = simulate(
        candles,
        entry_index=0,
        entry=100.0,
        stop=90.0,
        take=120.0,
        direction="long",
        plan=Plan(partial_at=1.0, partial_fraction=0.5),
    )
    assert outcome.total_r == pytest.approx(1.5)


# ─────────── Бэктест: пауза, просадка, гэп ───────────


def test_guardian_resumes_the_next_day():
    from backtest import RiskGuardian

    guard = RiskGuardian(max_consecutive_losses=3, daily_loss_limit_r=99)
    day = pd.Timestamp("2026-06-01 10:00")
    for hour in range(3):
        guard.record_trade(day + pd.Timedelta(hours=hour), -1.0, "loss")

    assert guard.should_block(day + pd.Timedelta(hours=5)) is True
    assert guard.should_block(day + pd.Timedelta(days=1)) is False


def _gap_case():
    from strategy import Direction, Signal

    index = pd.date_range("2026-06-01", periods=3, freq="h")
    frame = pd.DataFrame(
        {
            "open": [1.1000, 1.0960, 1.0960],
            "high": [1.1000, 1.0970, 1.0970],
            "low": [1.1000, 1.0950, 1.0950],
            "close": [1.1000, 1.0960, 1.0960],
        },
        index=index,
    )
    signal = Signal(
        bar_index=0,
        timestamp=index[0],
        direction=Direction.LONG,
        entry=1.1000,
        stop=1.0980,
        take=1.1040,
        stop_pips=20.0,
        rr=2.0,
        reason="тест",
    )
    return frame, [signal]


def test_gap_through_the_stop_costs_more_than_one_r():
    """Стоп 20 пипсов, открытие на 40 ниже входа → −2R, а не −1R."""
    import backtest
    import parameter_sweep

    frame, signals = _gap_case()
    trades = backtest.simulate(frame, signals)

    assert trades[0].pnl_r == pytest.approx(-2.0)
    assert parameter_sweep.simulate(frame, signals) == [pytest.approx(-2.0)]
    # Первый же убыток — просадка от стартового баланса, а не ноль.
    assert abs(backtest.stats(trades)["max_drawdown_r"]) == pytest.approx(2.0)


# ─────────── Журнал, импорт MT5, налог, тренер ───────────


def test_journal_close_counts_yen_pips(tmp_path, monkeypatch):
    """USD/JPY 150.00 → 150.50 на 0.1 лота: 50 пипсов, 5000 иен, $33.22."""
    import journal_cli

    row = dict.fromkeys(journal_cli.HEADERS, "")
    row |= {"id": "1", "pair": "USDJPY", "direction": "long", "lot": "0.1"}
    row |= {"entry": "150.00", "outcome": "open"}
    saved: list[dict] = []
    monkeypatch.setattr(journal_cli, "read_all", lambda: [row])
    monkeypatch.setattr(journal_cli, "write_all", saved.extend)

    assert journal_cli.cmd_close(argparse.Namespace(id=1, price=150.50)) == 0
    assert saved[0]["result_pips"] == pytest.approx(50.0)
    assert saved[0]["result_usd"] == pytest.approx(33.22, abs=0.01)


def test_mt5_reversal_keeps_the_whole_profit_of_the_closed_part():
    """Разворот 0.1 → −0.1: вся прибыль $20 относится к закрытым 0.1 лота."""
    from forex_toolkit.mt5_statement import parse_mt5_html

    columns = (
        "Time Deal Symbol Type Direction Volume Price Order "
        "Commission Fee Swap Profit Balance Comment"
    ).split()

    def row(hour, side, entry, volume, price, profit):
        cells = [f"2026.06.01 {hour}:00:00", hour, "EURUSD", side, entry, volume]
        cells += [price, hour, 0, 0, 0, profit, "", ""]
        return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"

    html = (
        "<html><body><table><tr><th colspan='14'>Deals</th></tr><tr>"
        + "".join(f"<th>{c}</th>" for c in columns)
        + "</tr>"
        + row(10, "buy", "in", "0.10", "1.10000", 0)
        + row(11, "sell", "in/out", "0.20", "1.10200", "20.00")
        + row(12, "buy", "out", "0.10", "1.10100", "10.00")
        + "</table></body></html>"
    )
    result = parse_mt5_html(html)

    assert [float(t["result_usd"]) for t in result.trades] == [20.0, 10.0]
    assert result.warnings == []


def test_income_belongs_to_the_year_the_trade_was_closed():
    from forex_toolkit.tax_summary import summarize_year

    trade = {"date": "2026-12-30", "close_time": "2027-01-04 10:00"}
    trade |= {"pnl": 100.0}

    assert summarize_year([trade], 2027).profit == pytest.approx(100.0)
    assert summarize_year([trade], 2026).profit == 0


def test_coach_does_not_add_dollars_to_r():
    """Сделка без риска стоит $500: сложить её с R — получить бессмыслицу."""
    from forex_toolkit.coach import _r_multiple

    assert _r_multiple({"result_usd": "50", "risk_usd": "25"}) == pytest.approx(2.0)
    assert _r_multiple({"result_usd": "500"}) is None
