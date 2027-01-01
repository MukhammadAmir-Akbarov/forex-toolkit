#!/usr/bin/env python3
"""
Multi-position sizer — расчёт размеров для НЕСКОЛЬКИХ сделок одновременно.

Распределяет общий риск-бюджет (--total-risk, по умолчанию 2% депозита) между N запланированными сделками.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

# Формула calc_lots — в едином модуле forex_toolkit.fx_math (фолбэк на sys.path,
# чтобы скрипт работал и без установки пакета).
try:
    from forex_toolkit.fx_math import calc_lots, pip_value_usd_per_lot
    from forex_toolkit.risk_exposure import allocate_risk
except ModuleNotFoundError:  # запуск скрипта без установки пакета
    from pathlib import Path as _Path

    sys.path.insert(0, str(_Path(__file__).resolve().parent.parent))
    from forex_toolkit.fx_math import calc_lots, pip_value_usd_per_lot
    from forex_toolkit.risk_exposure import allocate_risk


@dataclass
class TradePlan:
    pair: str
    stop_pips: float
    pip_value: float  # USD за 1 пипс на 1 лот


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Расчёт лотов для нескольких сделок",
    )
    parser.add_argument("--deposit", "-d", type=float, required=True)
    parser.add_argument(
        "--total-risk",
        "-r",
        type=float,
        default=2.0,
        help="Общий риск-бюджет в %% (по умолч. 2.0)",
    )
    parser.add_argument(
        "--trade",
        action="append",
        nargs=2,
        metavar=("PAIR", "STOP_PIPS"),
        required=True,
        help="Сделка: пара стоп_в_пипсах. Можно указать несколько раз.",
    )
    parser.add_argument(
        "--allocation",
        choices=["equal", "weighted"],
        default="equal",
        help="Как распределять риск (equal по умолч.)",
    )
    args = parser.parse_args()

    trades: list[TradePlan] = []
    for pair, stop in args.trade:
        try:
            pip_value = pip_value_usd_per_lot(pair)
        except ValueError as error:
            parser.error(str(error))
        trades.append(TradePlan(pair.upper(), float(stop), pip_value))

    n = len(trades)
    total_risk_usd = args.deposit * args.total_risk / 100

    allocations = allocate_risk(
        total_risk_usd,
        [trade.stop_pips for trade in trades],
        args.allocation,
    )

    print(f"\n  Депозит:           ${args.deposit:,.2f}")
    print(f"  Общий риск:        {args.total_risk}% = ${total_risk_usd:.2f}")
    print(f"  Сделок:            {n}")
    print(f"  Распределение:     {args.allocation}")
    print()
    print(
        f"{'Пара':<10} {'Стоп пипс':>10} {'Риск $':>10} "
        f"{'Пипс $/лот':>11} {'Лот':>8} {'Реальн. риск $':>16}"
    )
    print("─" * 72)

    total_actual = 0.0
    for t, alloc in zip(trades, allocations):
        lots = calc_lots(alloc, t.stop_pips, t.pip_value)
        actual = lots * t.stop_pips * t.pip_value
        total_actual += actual
        print(
            f"{t.pair:<10} {t.stop_pips:>10.0f} "
            f"${alloc:>9.2f} {t.pip_value:>11.2f} {lots:>8.2f} ${actual:>14.2f}"
        )

    print("─" * 72)
    print(f"{'ИТОГО':<10} {'':<10} {'':<10} {'':<11} {'':<8} ${total_actual:>14.2f}")
    # Выше бюджета сумма не бывает: calc_lots округляет лот вниз.
    print(
        f"\nРеальный использованный риск: {total_actual / args.deposit * 100:.2f}%"
        f" из {args.total_risk}%"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
