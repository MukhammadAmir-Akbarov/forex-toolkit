#!/usr/bin/env python3
"""
Сравнительный бэктестер всех стратегий.

Прогоняет каждую стратегию на одних и тех же данных,
выводит сводную таблицу метрик и сравнительный график equity curves.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bot"))

from backtest import simulate, stats  # noqa: E402
from strategies import (  # noqa: E402
    breakout, london_open, mean_reversion, three_soldiers,
)
from strategy import detect_signals, prepare_dataframe  # noqa: E402


def generate_synthetic(bars: int = 3000, seed: int = 42) -> pd.DataFrame:
    """Цикличный рынок: тренд → флэт → обратный тренд."""
    rng = np.random.default_rng(seed)
    times = pd.date_range("2025-01-01", periods=bars, freq="h")
    closes = [1.08]
    for i in range(bars - 1):
        phase = (i % 1500) / 1500
        if phase < 0.35:
            drift = 0.0002  # uptrend
        elif phase < 0.55:
            drift = 0.0     # flat
        elif phase < 0.85:
            drift = -0.00015  # downtrend
        else:
            drift = 0.0
        closes.append(closes[-1] + rng.normal(drift, 0.001))
    closes = np.array(closes)
    gaps = rng.normal(0, 0.0001, bars - 1)  # без них поглощение невозможно
    opens = np.concatenate([[closes[0]], closes[:-1] + gaps])
    highs = np.maximum(opens, closes) + rng.uniform(0.0001, 0.001, bars)
    lows = np.minimum(opens, closes) - rng.uniform(0.0001, 0.001, bars)
    return pd.DataFrame({
        "open": opens, "high": highs, "low": lows, "close": closes,
    }, index=times)


def main() -> int:
    parser = argparse.ArgumentParser(description="Сравнение стратегий")
    parser.add_argument("--bars", type=int, default=3000)
    images = ROOT / "_mkdocs" / "docs" / "images"
    parser.add_argument("--out", type=Path, default=images / "strategy-compare.png")
    args = parser.parse_args()

    print(f"Генерирую {args.bars} свечей...")
    df = generate_synthetic(args.bars)

    strategies_def = [
        ("EMA50 Pullback", lambda: detect_signals(prepare_dataframe(df))),
        ("Mean Reversion", lambda: mean_reversion.detect(df)),
        ("Breakout", lambda: breakout.detect(df)),
        ("Three Soldiers", lambda: three_soldiers.detect(df)),
        ("London Open Range", lambda: london_open.detect(df)),
    ]

    all_trades = {}
    for name, fn in strategies_def:
        signals = fn()
        trades = simulate(df, signals)
        all_trades[name] = trades

    # Сводная таблица
    print(f"\n{'Стратегия':<20} {'Сделок':>8} {'WR%':>6} "
          f"{'PF':>6} {'Exp R':>8} {'Итого R':>10} {'DD':>8}")
    print("─" * 75)
    for name, trades in all_trades.items():
        s = stats(trades)
        print(f"{name:<20} {s['total']:>8} {s['win_rate'] * 100:>5.1f} "
              f"{s['profit_factor']:>6.2f} {s['expectancy_r']:>+8.2f} "
              f"{s['total_r']:>+10.2f} {s['max_drawdown_r']:>8.2f}")

    # График: сравнительные equity curves
    fig, ax = plt.subplots(figsize=(13, 7))
    colors = ["#1e40af", "#10b981", "#f59e0b", "#ef4444", "#7c3aed"]
    for (name, trades), color in zip(all_trades.items(), colors):
        if not trades:
            continue
        cum = np.cumsum([t.pnl_r for t in trades])
        x = list(range(len(cum)))
        ax.plot(x, cum, label=f"{name} ({stats(trades)['total_r']:+.1f}R)",
                color=color, linewidth=2)

    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xlabel("Номер сделки")
    ax.set_ylabel("Кумулятивный результат (R)")
    ax.set_title("Сравнение equity curves — все стратегии на одних данных",
                 fontsize=13, weight="bold")
    ax.legend(loc="upper left", fontsize=10)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(args.out, dpi=130)
    plt.close()

    print(f"\nГрафик сравнения: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
