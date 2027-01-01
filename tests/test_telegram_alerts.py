"""Оповещения: старый сигнал не уходит, пара читается в любом написании."""

from __future__ import annotations

import os
import time
from types import SimpleNamespace

import pandas as pd
import pytest

alerts = pytest.importorskip("telegram_alerts")


def test_signal_age_ignores_the_computer_time_zone(monkeypatch):
    """Свеча в поясе биржи, компьютер в Ташкенте: сигнал «старел» на часы."""
    now = pd.Timestamp("2026-06-01 12:00", tz="UTC")
    monkeypatch.setitem(os.environ, "TZ", "Asia/Tashkent")
    time.tzset()
    try:
        for written in (
            pd.Timestamp("2026-06-01 12:00", tz="Europe/London"),  # 11:00 UTC
            pd.Timestamp("2026-06-01 11:00"),
        ):
            assert alerts.signal_age(written, now) == pd.Timedelta(hours=1)
    finally:
        monkeypatch.undo()
        time.tzset()


def test_unfinished_hour_is_dropped():
    """Время свечи — её открытие: в 12:05 свеча 12:00 ещё идёт."""
    opened = pd.date_range("2026-06-01 10:00", periods=3, freq="h", tz="UTC")
    df = pd.DataFrame({"close": [1.0, 2.0, 3.0]}, index=opened)

    now = pd.Timestamp("2026-06-01 12:05", tz="UTC")
    assert list(alerts.closed_candles(df, now)["close"]) == [1.0, 2.0]


def _run(monkeypatch, symbol: str, hours_ago: int) -> tuple[int, list, list]:
    """main() без сети: один сигнал указанной давности."""
    at = pd.Timestamp.now(tz="UTC") - pd.Timedelta(hours=hours_ago)
    signal = SimpleNamespace(
        timestamp=at,
        direction=SimpleNamespace(value="long"),
        entry=162.0,
        stop=161.5,
        take=163.0,
        stop_pips=50.0,
        rr=2.0,
        reason="тест",
    )
    sent: list[str] = []
    pips: list[float] = []
    monkeypatch.setattr(alerts, "fetch_data", lambda _s: pd.DataFrame(index=[at]))
    monkeypatch.setattr(alerts, "prepare_dataframe", lambda df: df)
    monkeypatch.setattr(
        alerts,
        "detect_signals",
        lambda _df, pip_size: pips.append(pip_size) or [signal],
    )
    monkeypatch.setattr(
        alerts, "send_telegram", lambda text, *_: sent.append(text) or True
    )
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "t")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "1")
    monkeypatch.setattr("sys.argv", ["telegram_alerts.py", "--symbol", symbol])
    return alerts.main(), sent, pips


def test_only_fresh_signals_are_sent(monkeypatch):
    code, sent, _ = _run(monkeypatch, "EURJPY", hours_ago=1)
    assert code == 0 and len(sent) == 1 and "EURJPY" in sent[0]
    assert _run(monkeypatch, "EURJPY", hours_ago=3)[1] == []


@pytest.mark.parametrize(
    ("symbol", "pip", "ticker"),
    [
        ("EURUSD", 0.0001, "EURUSD=X"),
        ("eur/jpy", 0.01, "EURJPY=X"),
        ("GBP-JPY", 0.01, "GBPJPY=X"),
    ],
)
def test_pair_name_gives_the_right_pip_and_ticker(monkeypatch, symbol, pip, ticker):
    yfinance = pytest.importorskip("yfinance")
    asked: list[str] = []

    def fake(name):
        asked.append(name)
        return SimpleNamespace(history=lambda **_: pd.DataFrame())

    monkeypatch.setattr(yfinance, "Ticker", fake)
    with pytest.raises(RuntimeError):
        alerts.fetch_data(symbol)
    assert asked == [ticker]
    assert _run(monkeypatch, symbol, hours_ago=1)[2] == [pip]
