"""forex_toolkit.fx_math — единый источник правды для финансовой математики.

Сюда вынесены формулы, которые раньше дублировались в нескольких местах
(``tools/pip_calculator.py``, ``tools/position_calculator.py``,
``tools/multi_position_sizer.py`` и в самом пакете). Любой калькулятор должен
импортировать формулы отсюда, а не переписывать их заново — так значения не
разъедутся между инструментами.

Никаких внешних зависимостей — только стандартная библиотека.
"""

from __future__ import annotations

import math

__all__ = [
    "PIP_VALUE_USD_PER_LOT",
    "LIVE_SENSITIVE_PAIRS",
    "STANDARD_LOT_UNITS",
    "MIN_LOT",
    "normalize_pair",
    "pip_size",
    "stop_pips",
    "pip_value_in_quote",
    "pip_value_in_account_currency",
    "pip_value_usd_per_lot",
    "calc_lots",
    "margin_required",
]

# Один стандартный лот = 100 000 единиц базовой валюты.
STANDARD_LOT_UNITS = 100_000

# Золото: лот — 100 унций, пипс — $0.10 (так считает страница про золото).
GOLD_LOT_OUNCES = 100

# Минимальный шаг лота у большинства брокеров.
MIN_LOT = 0.01

# Пара по умолчанию для маржи. Константа, а не литерал в сигнатуре: подмену на
# «eurusd» тестом не поймать (регистр выравнивается), и мутационный гейт краснеет.
DEFAULT_PAIR = "EURUSD"

# Приблизительная стоимость 1 пипса на 1 стандартный лот (100 000 единиц)
# при счёте в USD. Для пар, где USD стоит первым, и для кросс-пар реальная
# стоимость зависит от текущего курса — см. LIVE_SENSITIVE_PAIRS и опцию
# ``--live`` в position_calculator. Значения ниже — снимок на момент создания.
PIP_VALUE_USD_PER_LOT: dict[str, float] = {
    "EURUSD": 10.00,
    "GBPUSD": 10.00,
    "AUDUSD": 10.00,
    "NZDUSD": 10.00,
    "XAUUSD": 10.00,  # лот — 100 унций, пипс — $0.10
    "USDJPY": 6.70,  # зависит от курса USD/JPY (~150)
    "USDCHF": 11.30,  # зависит от курса USD/CHF (~0.88)
    "USDCAD": 7.30,  # зависит от курса USD/CAD (~1.37)
    "EURJPY": 6.70,
    "GBPJPY": 6.70,
    "EURGBP": 12.70,
}

# Пары, у которых стоимость пипса в USD напрямую зависит от текущей котировки
# (всё, где USD — base, и все кросс-пары). Для них рекомендуется ``--live``.
LIVE_SENSITIVE_PAIRS: set[str] = {
    "USDJPY",
    "USDCHF",
    "USDCAD",
    "EURJPY",
    "GBPJPY",
    "EURGBP",
}


def normalize_pair(pair: str) -> str:
    """Приводит пару к виду ``EURUSD`` из ``eur/usd``, ``EUR-USD``, ``eur usd``."""
    return pair.upper().replace("/", "").replace("-", "").replace(" ", "")


def pip_size(pair: str) -> float:
    """Размер пипса: 0.01 для пар с JPY, 0.1 для золота, иначе 0.0001."""
    pair = normalize_pair(pair)
    if pair.startswith("XAU"):
        return 0.1
    return 0.01 if "JPY" in pair else 0.0001


def stop_pips(pair: str, direction: str, entry: float, stop: float) -> float:
    """Расстояние от входа до стопа в пипсах — по двум ценам с графика.

    Минус означает, что стоп стоит не с той стороны от входа, ноль — что цены
    совпали. Округление до сотых убирает шум вычитания дробей.

    Raises:
        ValueError: направление не ``long`` и не ``short``.
    """
    if direction not in ("long", "short"):
        raise ValueError("Направление — long или short")
    distance = entry - stop if direction == "long" else stop - entry
    return round(distance / pip_size(pair), 2)


def _lot_units(pair: str) -> int:
    return (
        GOLD_LOT_OUNCES
        if normalize_pair(pair).startswith("XAU")
        else STANDARD_LOT_UNITS
    )


def pip_value_in_quote(lots: float, pair: str) -> float:
    """Стоимость 1 пипса в КОТИРУЕМОЙ валюте (USD для EUR/USD)."""
    return lots * _lot_units(pair) * pip_size(pair)


def pip_value_in_account_currency(
    lots: float,
    pair: str,
    account_ccy: str,
    current_price: float,
) -> float:
    """Стоимость пипса в валюте счёта.

    Args:
        lots: размер позиции в лотах
        pair: торгуемая пара (например, ``EURUSD``, ``USDJPY``)
        account_ccy: валюта счёта (``USD``, ``EUR``, ...)
        current_price: текущая цена торгуемой пары

    Raises:
        ValueError: если нужна кросс-конвертация, для которой не хватает курса.
    """
    pair = normalize_pair(pair)
    account_ccy = account_ccy.upper()
    base, quote = pair[:3], pair[3:]

    pip_in_quote = pip_value_in_quote(lots, pair)

    if account_ccy == quote:
        return pip_in_quote
    if account_ccy == base:
        return pip_in_quote / current_price

    raise ValueError(
        f"Кросс-конвертация {quote}→{account_ccy} требует доп. курс. "
        f"Используй точный расчёт через терминал брокера."
    )


def pip_value_usd_per_lot(pair: str, price: float | None = None) -> float:
    """Стоимость 1 пипса на 1 лот в USD.

    USD вторым — точно; USD первым — точно по ``price``; кросс-пары — снимок
    из ``PIP_VALUE_USD_PER_LOT`` (для точного числа нужен второй курс).

    Raises:
        ValueError: пара незнакома, и посчитать её стоимость пипса нечем.
    """
    pair = normalize_pair(pair)
    if pair[3:] == "USD":
        return pip_value_in_quote(1.0, pair)
    if pair[:3] == "USD" and price:
        return pip_value_in_quote(1.0, pair) / price
    if pair in PIP_VALUE_USD_PER_LOT:
        return PIP_VALUE_USD_PER_LOT[pair]
    raise ValueError(f"Стоимость пипса для {pair} неизвестна")


def calc_lots(risk_usd: float, stop_pips: float, pip_value: float) -> float:
    """Размер позиции в лотах, округлённый ВНИЗ до шага 0.01.

    Округление вниз гарантирует, что реальный риск не превысит плановый.
    Возвращает 0.0 при некорректных входных данных (стоп или стоимость пипса ≤ 0).
    """
    if stop_pips <= 0 or pip_value <= 0:
        return 0.0
    raw = risk_usd / (stop_pips * pip_value)
    return math.floor(raw * 100 + 1e-9) / 100


def margin_required(
    lots: float,
    price: float,
    leverage: float,
    contract_size: int | None = None,
    pair: str = DEFAULT_PAIR,
    base_to_usd: float | None = None,
) -> float:
    """Маржа в USD = лоты × контракт × курс БАЗОВОЙ валюты к доллару / плечо.

    Залог берётся с суммы в базовой валюте (первой в паре), поэтому:

    - EUR/USD, GBP/USD: курс базовой валюты к доллару и есть цена пары;
    - USD/JPY, USD/CHF: базовая валюта — сам доллар, цена пары не нужна;
    - EUR/JPY, EUR/GBP: нужен отдельный курс EUR/USD — ``base_to_usd``.

    Без ``contract_size`` берётся стандартный лот пары: 100 000 единиц валюты
    или 100 унций золота.

    Raises:
        ValueError: для кросс-пары не передан ``base_to_usd``.
    """
    pair = normalize_pair(pair)
    base, quote = pair[:3], pair[3:]
    if base == "USD":
        rate = 1.0
    elif quote == "USD":
        rate = price
    elif base_to_usd is not None and base_to_usd > 0:
        rate = base_to_usd
    else:
        raise ValueError(f"Для {pair} нужен курс {base}/USD: маржа берётся в {base}.")
    if contract_size is None:
        contract_size = _lot_units(pair)
    return lots * contract_size * rate / leverage
