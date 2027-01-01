"""Общие типы и индикаторы для всех стратегий."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import pandas as pd

from forex_toolkit.indicators import (  # noqa: F401  стратегии берут их отсюда
    atr,
    bollinger,
    ema,
    rsi,
    sma,
)


class Direction(str, Enum):
    LONG = "long"
    SHORT = "short"


@dataclass
class Signal:
    bar_index: int
    timestamp: pd.Timestamp
    direction: Direction
    entry: float
    stop: float
    take: float
    stop_pips: float
    rr: float
    reason: str
    strategy: str
