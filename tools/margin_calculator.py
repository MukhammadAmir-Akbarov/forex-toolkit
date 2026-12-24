#!/usr/bin/env python3
"""
Калькулятор маржи: показывает, сколько денег «замёрзнет» под позицию.
"""

from __future__ import annotations

import argparse
import sys

# Формула margin_required — в едином модуле forex_toolkit.fx_math (фолбэк на
# sys.path, чтобы скрипт работал и без установки пакета).
try:
    from forex_toolkit.fx_math import margin_required, normalize_pair
except ModuleNotFoundError:  # запуск скрипта без установки пакета
    from pathlib import Path as _Path

    sys.path.insert(0, str(_Path(__file__).resolve().parent.parent))
    from forex_toolkit.fx_math import margin_required, normalize_pair


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Калькулятор маржи",
    )
    parser.add_argument("--lots", type=float, default=0.01)
    parser.add_argument("--pair", default="EURUSD", help="Пара, например USDJPY")
    parser.add_argument(
        "--price",
        type=float,
        help="Текущая цена пары; у золота — цена унции (для EURUSD по умолчанию 1.08)",
    )
    parser.add_argument(
        "--base-rate",
        type=float,
        help="Для кросс-пар (EURJPY, EURGBP): курс базовой валюты к USD",
    )
    parser.add_argument(
        "--leverage", type=int, default=30, help="Плечо (например 30 для 1:30)"
    )
    parser.add_argument(
        "--deposit", type=float, help="Депозит (опц.) — покажет %% использования маржи"
    )
    args = parser.parse_args()

    pair = normalize_pair(args.pair)
    price = args.price
    if price is None:
        # Цена EUR/USD другой паре не подходит: у золота маржа вышла бы $0.04.
        if pair.endswith("USD") and pair != "EURUSD":
            parser.error(f"Для {pair} укажи текущую цену через --price.")
        price = 1.08
    try:
        margin = margin_required(
            args.lots,
            price,
            args.leverage,
            pair=pair,
            base_to_usd=args.base_rate,
        )
    except ValueError as error:
        parser.error(f"{error} Укажи его через --base-rate.")

    print(f"\n  Пара:       {pair}")
    print(f"  Лот:        {args.lots}")
    if args.price is not None or pair == "EURUSD":
        print(f"  Цена:       {price}")
    print(f"  Плечо:      1:{args.leverage}")
    print(f"\n  → Маржа:    ${margin:,.2f}")

    if args.deposit:
        pct = margin / args.deposit * 100
        print(f"  → Депозит:  ${args.deposit:,.2f}")
        print(f"  → Использование маржи: {pct:.2f}%")
        if pct > 50:
            print("\n⚠️  Маржа > 50% депозита — рискованно, мало свободы для просадки")
        elif pct > 20:
            print("\n⚠️  Маржа > 20% депозита — высокая нагрузка")

    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
