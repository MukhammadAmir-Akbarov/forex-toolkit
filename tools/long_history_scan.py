#!/usr/bin/env python3
"""Десять лет дневных свечей EUR/USD: что стало со стратегией в 2020 и 2022.

Часовые котировки источник отдаёт только за ~730 дней, и все витрины-уроки
стоят на них. Кризисов там нет. Дневные есть за всю историю — этот прогон
показывает годы, март 2020, 2022, худшую просадку и самый долгий срок без
нового максимума.

Закрытие дневной свечи в источнике битое: оно повторяет открытие (у EUR/USD
тело меньше пункта в двух свечах из трёх). Поэтому закрытием считаем открытие
следующей свечи, зажатое в диапазон дня. Сверка с часовым архивом той же пары:
обычная ошибка 3 пункта, по пятницам 9, а у закрытия из источника — 28.

Стратегия — Breakout: у неё нет настроек в пунктах, стоп и цель растут вместе
с ATR. Основная стратегия проекта на такие свечи не ложится: её допуски заданы
в пунктах для H1, а поглощение при склеенных свечах не возникает вовсе.

Запуск (сначала python tools/fetch_quotes.py --pair EURUSD --timeframe 1d):
    python tools/long_history_scan.py
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bot"))

from backtest import Trade, simulate, stats  # noqa: E402
from forex_toolkit.fx_math import pip_size  # noqa: E402
from strategies import breakout  # noqa: E402

# Десять полных лет. Границы закреплены: страница — урок, а не живая витрина.
START, END = pd.Timestamp("2017-01-01"), pd.Timestamp("2026-12-31")
WARMUP = pd.Timedelta(days=60)  # Breakout набирает 20-дневный максимум и ATR
SPREAD_PIPS = 1.5  # обычный счёт; вычтен из каждой сделки


def load_daily(csv: Path) -> pd.DataFrame:
    """Дневные свечи с восстановленным закрытием (см. описание файла)."""
    df = pd.read_csv(csv)
    df.index = pd.to_datetime(df.pop("Date").str[:10])
    df["close"] = df["open"].shift(-1).clip(df["low"], df["high"])
    return df.iloc[:-1]  # у последней свечи следующего открытия ещё нет


def worst_stretches(trades: list[Trade], start, end) -> dict:
    """Худшая просадка и самый долгий срок без нового максимума, по закрытиям."""
    equity = peak = worst = 0.0
    records, drawdown = [start], {"r": 0.0, "from": start, "to": start}
    for trade in trades:
        equity += trade.pnl_r
        if equity > peak:
            peak = equity
            records.append(trade.exit_time)
        elif peak - equity > worst:
            worst = peak - equity
            drawdown = {
                "r": round(worst, 3),
                "from": records[-1],
                "to": trade.exit_time,
            }
    since, until = max(
        zip(records, [*records[1:], end]), key=lambda span: span[1] - span[0]
    )
    return {
        "drawdown": drawdown,
        "no_high": {"from": since, "to": until, "ended": until != end},
    }


def _window(df: pd.DataFrame, trades: list[Trade], period: str, pip: float) -> dict:
    """Итог сделок, закрытых в этом году или месяце, и ход цены за это время."""
    days = df.loc[period]
    closed = [t for t in trades if str(t.exit_time).startswith(period)]
    return {
        "period": period,
        "trades": len(closed),
        "total_r": round(sum(t.pnl_r for t in closed), 3),
        "worst_r": round(min((t.pnl_r for t in closed), default=0.0), 3),
        "day_range": round(float((days["high"] - days["low"]).mean() / pip), 1),
        "open": round(float(days["open"].iloc[0]), 4),
        "high": round(float(days["high"].max()), 4),
        "low": round(float(days["low"].min()), 4),
    }


def scan(csv: Path) -> dict:
    pair = csv.stem.split("_")[0]
    pip = pip_size(pair)
    df = load_daily(csv)
    if df.index[0] > START - WARMUP or df.index[-1] < END:
        sys.exit(
            f"❌ {csv.name}: история {df.index[0]:%Y-%m-%d} → {df.index[-1]:%Y-%m-%d}, "
            f"а нужна {START - WARMUP:%Y-%m-%d} → {END:%Y-%m-%d}. Скачай всю:\n"
            f"   python tools/fetch_quotes.py --pair {pair} --timeframe 1d"
        )
    df = df.loc[START - WARMUP : END]
    signals = [s for s in breakout.detect(df, pip_size=pip) if s.timestamp >= START]
    trades = simulate(df, signals, pip_size=pip, spread_pips=SPREAD_PIPS)
    numbers = stats(trades)
    nights = [(t.exit_time - t.entry_time).days for t in trades]
    stops = [abs(t.entry - t.stop) / pip for t in trades]

    return {
        "meta": {
            "source": csv.name,
            "pair": pair,
            "timeframe": "1d",
            "strategy": "Breakout",
            "from": f"{START:%Y-%m-%d}",
            "to": f"{END:%Y-%m-%d}",
            "spread_pips": SPREAD_PIPS,
        },
        "trades": len(trades),
        "total_r": round(numbers["total_r"], 3),
        "win_rate": round(numbers["win_rate"] * 100, 2),
        "median_stop": round(float(pd.Series(stops).median()), 1),
        # Сколько R забирает каждый пункт спреда и каждый пункт свопа за ночь.
        "r_per_pip": round(sum(1 / stop for stop in stops), 3),
        "r_per_night_pip": round(sum(n / stop for n, stop in zip(nights, stops)), 3),
        "nights_avg": round(sum(nights) / len(nights), 1),
        **worst_stretches(trades, START, END),
        "years": [
            _window(df, trades, str(year), pip)
            for year in range(START.year, END.year + 1)
        ],
        "march_2020": _window(df, trades, "2020-03", pip),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", type=Path, default=ROOT / "data" / "EURUSD_1d.csv")
    parser.add_argument(
        "--out", type=Path, default=ROOT / "_mkdocs" / "data" / "long-history.json"
    )
    args = parser.parse_args()
    document = scan(args.csv)
    args.out.write_text(
        json.dumps(
            document,
            ensure_ascii=False,
            indent=1,
            default=lambda day: f"{day:%Y-%m-%d}",
        ),
        encoding="utf-8",
    )
    print(f"записано: {args.out}")
    print(f"{document['trades']} сделок, {document['total_r']:+.1f}R за десять лет")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
