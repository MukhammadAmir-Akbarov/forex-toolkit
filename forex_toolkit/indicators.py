"""Технические индикаторы для forex-стратегий."""

from __future__ import annotations

import pandas as pd


def ema(s: pd.Series, period: int, min_periods: int = 0) -> pd.Series:
    """Exponential Moving Average.

    ``min_periods`` — сколько свечей нужно для первого значения, раньше NaN.
    Без разгона EMA200 в начале ряда показывает не тренд, а первую цену.
    """
    return s.ewm(span=period, adjust=False, min_periods=min_periods).mean()


def sma(s: pd.Series, period: int) -> pd.Series:
    """Simple Moving Average."""
    return s.rolling(period).mean()


def rsi(s: pd.Series, period: int = 14) -> pd.Series:
    """Relative Strength Index (Wilder).

    Не было убытков — 100, не было прибылей — 0, цена не двигалась — 50.
    """
    delta = s.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, adjust=False).mean()
    rs = avg_gain / avg_loss  # без убытков — inf, совсем без движения — NaN
    return (100 - 100 / (1 + rs)).fillna(50)


def atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    """Average True Range (волатильность)."""
    high_low = df["high"] - df["low"]
    high_close = (df["high"] - df["close"].shift()).abs()
    low_close = (df["low"] - df["close"].shift()).abs()
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return tr.rolling(period).mean()


def bollinger(
    s: pd.Series, period: int = 20, std_mult: float = 2.0
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """Bollinger Bands → (upper, middle, lower)."""
    middle = sma(s, period)
    std = s.rolling(period).std()
    upper = middle + std_mult * std
    lower = middle - std_mult * std
    return upper, middle, lower


def macd(
    s: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """MACD → (macd_line, signal_line, histogram)."""
    macd_line = ema(s, fast) - ema(s, slow)
    signal_line = ema(macd_line, signal)
    hist = macd_line - signal_line
    return macd_line, signal_line, hist
