"""Просадка и срок без нового максимума на странице про десять лет истории."""

from __future__ import annotations

from types import SimpleNamespace

import pandas as pd
from long_history_scan import load_daily, worst_stretches


def test_drawdown_and_the_longest_wait_for_a_new_high():
    def day(number: int) -> pd.Timestamp:
        return pd.Timestamp("2020-01-01") + pd.Timedelta(days=number)

    def run(*results, end=100):
        trades = [SimpleNamespace(exit_time=day(at), pnl_r=r) for at, r in results]
        return worst_stretches(trades, day(0), day(end))

    # Максимум на 10-й день, дно на 30-й, новый максимум на 60-й.
    got = run((10, 2.0), (20, -1.0), (30, -2.0), (40, 1.5), (60, 2.0), (70, -1.0))
    assert got["drawdown"] == {"r": 3.0, "from": day(10), "to": day(30)}
    assert got["no_high"] == {"from": day(10), "to": day(60), "ended": True}

    # Убыток с первой сделки — тоже просадка, а ожидание длится до конца данных.
    got = run((10, -1.0), (90, 0.5))
    assert got["drawdown"] == {"r": 1.0, "from": day(0), "to": day(10)}
    assert got["no_high"] == {"from": day(0), "to": day(100), "ended": False}


def test_daily_close_is_the_next_open_inside_the_day(tmp_path):
    """Закрытие в источнике равно открытию; понедельник может открыться с гэпом."""
    csv = tmp_path / "EURUSD_1d.csv"
    csv.write_text(
        "Date,open,high,low,close\n"
        "2025-01-30 00:00:00+00:00,1.04,1.05,1.03,1.04\n"
        "2025-01-31 00:00:00,1.045,1.046,1.036,1.045\n"
        "2025-02-03 00:00:00,1.025,1.033,1.021,1.025\n"
    )
    assert load_daily(csv)["close"].to_list() == [1.045, 1.036]
