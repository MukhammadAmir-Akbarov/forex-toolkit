"""Тесты для всех стратегий в strategies/."""

from __future__ import annotations


import pandas as pd
import pytest

from backtest import simulate
from strategies import (
    breakout,
    breakout_v2,
    london_open,
    mean_reversion,
    three_soldiers,
)
from strategies.common import Direction, ema, sma, atr, bollinger


class TestCommonIndicators:
    def test_ema_length_preserved(self, synthetic_ohlc):
        e = ema(synthetic_ohlc["close"], 20)
        assert len(e) == len(synthetic_ohlc)

    def test_sma_vs_ema_smoothing(self, synthetic_ohlc):
        """SMA и EMA одинаковой длины — обе сглаживают."""
        s = sma(synthetic_ohlc["close"], 50)
        e = ema(synthetic_ohlc["close"], 50)
        # Обе должны иметь меньшую волатильность, чем оригинал
        # (упрощённая проверка)
        orig_std = synthetic_ohlc["close"].std()
        assert s.dropna().std() < orig_std
        assert e.dropna().std() < orig_std

    def test_atr_positive(self, synthetic_ohlc):
        """ATR всегда положительный."""
        a = atr(synthetic_ohlc, 14)
        assert (a.dropna() >= 0).all()

    def test_bollinger_bands_order(self, synthetic_ohlc):
        """Upper >= Middle >= Lower."""
        upper, middle, lower = bollinger(synthetic_ohlc["close"], 20, 2)
        valid = ~upper.isna()
        assert (upper[valid] >= middle[valid]).all()
        assert (middle[valid] >= lower[valid]).all()


class TestMeanReversion:
    def test_returns_signals_in_flat(self, flat_ohlc):
        """В флэте mean-reversion должна находить сигналы."""
        assert mean_reversion.detect(flat_ohlc), "стратегия перестала находить входы"

    def test_signal_structure(self, flat_ohlc):
        signals = mean_reversion.detect(flat_ohlc)
        for s in signals:
            assert s.direction in (Direction.LONG, Direction.SHORT)
            assert s.entry > 0
            if s.direction == Direction.LONG:
                assert s.stop < s.entry
                assert s.take > s.entry

    def test_empty_short_df(self):
        import pandas as pd

        empty = pd.DataFrame(columns=["open", "high", "low", "close"])
        assert mean_reversion.detect(empty) == []


class TestBreakout:
    def test_returns_signals_in_trend(self, trending_up_ohlc):
        assert breakout.detect(trending_up_ohlc, lookback=20)

    def test_long_signals_predominate_in_uptrend(self, trending_up_ohlc):
        signals = breakout.detect(trending_up_ohlc, lookback=20)
        longs = [s for s in signals if s.direction == Direction.LONG]
        shorts = [s for s in signals if s.direction == Direction.SHORT]
        # В восходящем тренде должно быть больше long-пробоев
        assert len(longs) > len(shorts)


class TestBreakoutV2:
    """Тренд вверх с пробоем на свече 100, полка, второй пробой на свече 260."""

    @pytest.fixture
    def breakout_ohlc(self):
        closes = [1.10 + i * 0.0002 + 0.003 * (i >= 100) for i in range(250)]
        closes += [1.1510] * 10 + [1.1590] * 10
        df = pd.DataFrame({"close": closes})
        df["open"] = df["close"].shift(fill_value=1.10)
        df["high"] = df[["open", "close"]].max(axis=1) + 0.0005
        df["low"] = df[["open", "close"]].min(axis=1) - 0.0005
        return df

    def test_no_signals_until_ema200_is_ready(self, breakout_ohlc):
        """В первых 200 свечах фильтр тренда ещё ничего не знает о тренде."""
        assert [s.bar_index for s in breakout.detect(breakout_ohlc)] == [100, 260]
        signals = breakout_v2.detect(breakout_ohlc, min_atr_pips=1)
        assert [s.bar_index for s in signals] == [260]

    def test_breakout_and_its_levels(self, breakout_ohlc):
        (signal,) = breakout_v2.detect(breakout_ohlc)
        assert signal.direction == Direction.LONG
        assert signal.entry == pytest.approx(1.1590)
        risk = signal.entry - signal.stop
        assert signal.take - signal.entry == pytest.approx(2 * risk)
        assert signal.stop_pips == pytest.approx(risk / 0.0001)

    def test_short_against_the_trend_is_filtered(self, breakout_ohlc):
        """Пробой вниз выше EMA200 — против тренда, сделки нет."""
        df = breakout_ohlc.copy()
        df.loc[260, ["low", "close"]] = [1.1445, 1.1450]
        plain = breakout_v2.detect(df, use_trend_filter=False)
        filtered = breakout_v2.detect(df)
        assert any(s.bar_index == 260 for s in plain)
        assert not any(s.bar_index == 260 for s in filtered)

    def test_quiet_market_is_skipped(self, breakout_ohlc):
        assert breakout_v2.detect(breakout_ohlc, min_atr_pips=1000) == []


class TestThreeSoldiers:
    def test_entry_candle_can_hit_the_stop(self):
        """Вход на открытии четвёртой свечи, и стоп задет на ней же.

        Раньше сделка начиналась со свечи после неё, и этот убыток пропадал.
        """
        rows = [
            (1.1000, 1.1012, 1.0998, 1.1010),
            (1.1010, 1.1022, 1.1008, 1.1020),
            (1.1020, 1.1032, 1.1018, 1.1030),
            (1.1030, 1.1034, 1.0980, 1.1033),
            (1.1033, 1.1100, 1.1030, 1.1099),
        ]
        df = pd.DataFrame(rows, columns=["open", "high", "low", "close"])
        trade = simulate(df, three_soldiers.detect(df))[0]
        assert trade.entry == pytest.approx(1.1030)
        assert (trade.outcome, trade.bars_held) == ("loss", 1)

    def test_basic_structure(self, trending_up_ohlc):
        signals = three_soldiers.detect(trending_up_ohlc)
        assert signals
        for s in signals:
            assert s.strategy == "three_soldiers"


class TestLondonOpen:
    def test_with_datetime_index(self, synthetic_ohlc):
        assert london_open.detect(synthetic_ohlc)

    def test_without_datetime_index(self):
        """Без DatetimeIndex — возвращает пустой список."""
        import pandas as pd

        df = pd.DataFrame(
            {
                "open": [1.0] * 100,
                "high": [1.001] * 100,
                "low": [0.999] * 100,
                "close": [1.0] * 100,
            }
        )
        # default RangeIndex
        assert london_open.detect(df) == []

    @pytest.mark.parametrize("index_tz", ["UTC", "Europe/London", None])
    @pytest.mark.parametrize(
        "day,open_hour_utc", [("2026-01-12", 8), ("2026-07-13", 7)]
    )
    def test_range_is_the_first_london_hour(self, day, open_hour_utc, index_tz):
        """Лондон открывается в 08:00 местного: 08:00 UTC зимой, 07:00 летом.

        Широкий диапазон и пробой стоят только на первом часе. Стратегия,
        которая берёт диапазон с другого часа, сигналов здесь не увидит.
        """
        index = pd.date_range(day, periods=72, freq="h", tz="UTC")
        df = pd.DataFrame(
            {"open": 1.1, "high": 1.1002, "low": 1.0998, "close": 1.1}, index=index
        )
        df.loc[index.hour == open_hour_utc, ["high", "low"]] = [1.1010, 1.0990]
        df.loc[index.hour == open_hour_utc + 1, ["high", "close"]] = 1.1015
        # Пояс индекса — это запись, а не другое время: ответ обязан совпасть.
        df.index = index.tz_convert(index_tz)

        signals = london_open.detect(df)

        assert [index[s.bar_index].hour for s in signals] == [open_hour_utc + 1] * 3
        assert {(s.direction, s.stop) for s in signals} == {(Direction.LONG, 1.0990)}
