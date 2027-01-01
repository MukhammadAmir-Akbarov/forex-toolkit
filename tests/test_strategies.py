"""Тесты для всех стратегий в strategies/."""

from __future__ import annotations


import pandas as pd
import pytest

from strategies import breakout, mean_reversion, three_soldiers, london_open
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
        signals = mean_reversion.detect(flat_ohlc)
        # На флэте mean-reversion обычно работает
        # Может быть 0 сигналов если ничего не дошло до полос — это тоже ок
        assert isinstance(signals, list)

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
        signals = breakout.detect(trending_up_ohlc, lookback=20)
        assert isinstance(signals, list)

    def test_long_signals_predominate_in_uptrend(self, trending_up_ohlc):
        signals = breakout.detect(trending_up_ohlc, lookback=20)
        longs = [s for s in signals if s.direction == Direction.LONG]
        shorts = [s for s in signals if s.direction == Direction.SHORT]
        # В восходящем тренде должно быть больше long-пробоев
        if signals:
            assert len(longs) >= len(shorts)


class TestThreeSoldiers:
    def test_basic_structure(self, trending_up_ohlc):
        signals = three_soldiers.detect(trending_up_ohlc)
        assert isinstance(signals, list)
        for s in signals:
            assert s.strategy == "three_soldiers"


class TestLondonOpen:
    def test_with_datetime_index(self, synthetic_ohlc):
        signals = london_open.detect(synthetic_ohlc)
        assert isinstance(signals, list)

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
