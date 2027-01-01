"""Сколько стоили привычки за период.

Зачем: журнал уже хранит, соблюдался ли план, с какой эмоцией входили и на
какой паре. Но он показывает это раздельно — «дисциплина 78%», «худшая эмоция
FOMO» — и никогда не отвечает на вопрос, который меняет поведение: **во что
конкретно мне обошлась эта привычка в деньгах**. Число в долларах убеждает
там, где процент не убеждает.

Метод. Для каждой привычки делим сделки на две группы — где привычка была и
где её не было — и сравниваем средний результат. Разницу умножаем на число
сделок с привычкой: столько потеряно (или заработано) относительно того, как
человек торгует без неё.

Чего этот расчёт НЕ доказывает, и это надо говорить прямо: связь наблюдаемая,
а не причинная. Возможно, на эмоции входят в худшие моменты рынка, а не эмоция
портит сделку. На маленькой выборке разница вообще может быть шумом — поэтому
рядом всегда стоит число сделок, а привычки с одной-двумя сделками
отбрасываются. То же и с нормой: сравнивать с одной-двумя сделками «без
привычки» нельзя, одна удача раздула бы цену в разы.

Здесь же — сравнение демо и реального счёта: те же записи журнала, другой
разрез. Браузер повторяет его в ``account-compare.js``. И отчёт за месяц: его
повторяет ``metrics()`` в ``journal.js``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

# Меньше этого числа сделок — с привычкой или без неё — обсуждать нечего: одна
# крайняя сделка сделает любую привычку «самой дорогой».
MIN_TRADES = 3

# Эмоции, которые журнал считает тревожными (совпадает со списком в journal-money.js).
TENSE_EMOTIONS = ("anxious", "frustrated", "fomo", "angry")


@dataclass(frozen=True)
class HabitCost:
    """Во что обошлась одна привычка."""

    key: str
    trades: int
    total: float
    """Суммарный результат сделок с привычкой."""
    avg_with: float
    avg_without: float
    cost: float
    """Разница со «своей нормой», умноженная на число сделок."""

    def as_dict(self) -> dict[str, float | int | str]:
        return {
            "key": self.key,
            "trades": self.trades,
            "total": round(self.total, 2),
            "avg_with": round(self.avg_with, 2),
            "avg_without": round(self.avg_without, 2),
            "cost": round(self.cost, 2),
        }


def _amount(value: object) -> float | None:
    try:
        amount = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return amount if math.isfinite(amount) else None


def _has_broken_rules(trade: dict) -> bool:
    return str(trade.get("rules", "")).lower() == "no"


def _is_tense(trade: dict) -> bool:
    return str(trade.get("emotion", "")).lower() in TENSE_EMOTIONS


HABITS = {
    "broke_rules": _has_broken_rules,
    "traded_tense": _is_tense,
}


def cost_of(trades: list[dict], matches) -> HabitCost | None:
    """Стоимость одной привычки; ``None``, если сравнивать не с чем."""
    with_habit: list[float] = []
    without: list[float] = []
    for trade in trades:
        amount = _amount(trade.get("pnl"))
        if amount is None:
            continue
        (with_habit if matches(trade) else without).append(amount)

    if len(with_habit) < MIN_TRADES or len(without) < MIN_TRADES:
        return None

    avg_with = sum(with_habit) / len(with_habit)
    avg_without = sum(without) / len(without)
    return HabitCost(
        key="",
        trades=len(with_habit),
        total=sum(with_habit),
        avg_with=avg_with,
        avg_without=avg_without,
        cost=(avg_with - avg_without) * len(with_habit),
    )


def expensive_habits(trades: list[dict], *, limit: int = 3) -> list[HabitCost]:
    """Самые дорогие привычки периода, от худшей к лучшей.

    Возвращаются только те, что обошлись в минус: список называется «дорогие
    привычки», и хвалить за дисциплину — задача другого блока.
    """
    found: list[HabitCost] = []
    for key, matches in HABITS.items():
        measured = cost_of(trades, matches)
        if measured is None or measured.cost >= 0:
            continue
        found.append(
            HabitCost(
                key=key,
                trades=measured.trades,
                total=measured.total,
                avg_with=measured.avg_with,
                avg_without=measured.avg_without,
                cost=measured.cost,
            )
        )

    # Дополнительно — худшая группа по паре и по сетапу: это тоже привычка,
    # просто выраженная выбором инструмента.
    for field in ("pair", "setup"):
        worst = _worst_group(trades, field)
        if worst is not None:
            found.append(worst)

    found.sort(key=lambda item: item.cost)
    return found[:limit]


def _worst_group(trades: list[dict], field: str) -> HabitCost | None:
    groups: dict[str, list[float]] = {}
    for trade in trades:
        amount = _amount(trade.get("pnl"))
        name = str(trade.get(field) or "").strip()
        if amount is None or not name:
            continue
        groups.setdefault(name, []).append(amount)

    # Худшая — по цене относительно остальных сделок, а не по сумме: пара с самым
    # большим минусом могла терять меньше своей нормы, чем другая.
    worst: HabitCost | None = None
    for name, inside in groups.items():
        outside = [
            v for other, values in groups.items() if other != name for v in values
        ]
        if len(inside) < MIN_TRADES or len(outside) < MIN_TRADES:
            continue
        avg_with = sum(inside) / len(inside)
        avg_without = sum(outside) / len(outside)
        cost = (avg_with - avg_without) * len(inside)
        if cost < (worst.cost if worst else 0):
            worst = HabitCost(
                key=f"{field}:{name}",
                trades=len(inside),
                total=sum(inside),
                avg_with=avg_with,
                avg_without=avg_without,
                cost=cost,
            )
    return worst


def month_of(value: object) -> str | None:
    """``YYYY-MM`` из даты вида ``YYYY-MM-DD``."""
    text = str(value or "").strip()
    if len(text) < 7 or text[4] != "-":
        return None
    year, month = text[:4], text[5:7]
    if not (year.isdigit() and month.isdigit()):
        return None
    return f"{year}-{month}" if 1 <= int(month) <= 12 else None


def months_in(trades: list[dict]) -> list[str]:
    """Месяцы журнала от свежего к старому."""
    seen = {m for m in (month_of(t.get("date")) for t in trades) if m}
    return sorted(seen, reverse=True)


def trades_of_month(trades: list[dict], month: str) -> list[dict]:
    return [t for t in trades if month_of(t.get("date")) == month]


# Меньше стольких сделок в столбце — первые наблюдения, а не вывод. Тот же порог
# журнал просит для любой стратегии.
MIN_COMPARE_TRADES = 30


def _account_column(trades: list[dict]) -> dict[str, Any]:
    wins = sum(t.get("outcome") == "win" for t in trades)
    decisive = wins + sum(t.get("outcome") == "loss" for t in trades)
    r_values = [float(t["r"]) for t in trades if t.get("rValid") is not False]
    known = [t["rules"] for t in trades if t.get("rules")]
    return {
        "trades": len(trades),
        "decisive": decisive,
        "win_rate": wins / decisive * 100 if decisive else None,
        "avg_r": sum(r_values) / len(r_values) if r_values else None,
        "r_trades": len(r_values),
        "rules_share": known.count("yes") / len(known) * 100 if known else None,
        "rules_trades": len(known),
    }


def compare_accounts(trades: list[dict]) -> dict[str, Any]:
    """Демо и реальный счёт рядом; записи — как в веб-журнале.

    Безубыток не входит в процент прибыльных, сделка без известного риска — в
    средний R, сделка без отметки — в долю «по правилам». Сделка без счёта не
    попадает ни в один столбец: угадывать счёт нельзя.

    ``noise`` — на сколько пунктов процент прибыльных у двух столбцов может
    разойтись чисто случайно (95%, худший случай — доля 50%).
    """
    closed = [t for t in trades if t.get("outcome") != "open"]
    demo = _account_column([t for t in closed if t.get("account") == "demo"])
    real = _account_column([t for t in closed if t.get("account") == "real"])
    n_demo, n_real = demo["decisive"], real["decisive"]
    noise = (
        min(100.0, 98 * math.sqrt(1 / n_demo + 1 / n_real))
        if n_demo and n_real
        else None
    )
    return {
        "demo": demo,
        "real": real,
        "unassigned": len(closed) - demo["trades"] - real["trades"],
        "noise": noise,
        "small": min(demo["trades"], real["trades"]) < MIN_COMPARE_TRADES,
    }


def worst_losing_streak(trades: list[dict]) -> int:
    """Самая длинная серия убытков. Безубыток её не прерывает, как в RiskGuardian."""
    longest = current = 0
    for trade in trades:
        if trade.get("outcome") == "loss":
            current += 1
            longest = max(longest, current)
        elif trade.get("outcome") == "win":
            current = 0
    return longest


def month_report(trades: list[dict], month: str) -> dict[str, Any]:
    """Месяц журнала: сделки по порядку, итог в R и в деньгах, худшая серия."""
    closed = [t for t in trades_of_month(trades, month) if t.get("outcome") != "open"]
    return {
        **_account_column(closed),
        "total_r": sum(t["r"] for t in closed if t.get("rValid") is not False),
        "pnl": sum(_amount(t.get("pnl")) or 0.0 for t in closed),
        "worst_streak": worst_losing_streak(closed),
    }
