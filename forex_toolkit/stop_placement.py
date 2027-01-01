"""Где ставить стоп: правило, по которому оценивает тренажёр «Поставь стоп».

Правило собрано из того, что уже написано на сайте, и отвечает на три вопроса:

1. **За структурой?** Стоп дальше ближайшего минимума (для продажи — максимума)
   хотя бы на 5 пипсов: так велит ``docs/strategy-details.md``.
2. **Не в шуме?** От входа до стопа не меньше одной ATR: так велит
   ``docs/order-types-mechanics.md``.
3. **Не лишнего ли?** Дальше нужного не больше чем на одну ATR. Без этого
   вопроса выигрывал бы тот, кто всегда тянет стоп до упора, а далёкий стоп
   уменьшает лот и отодвигает цель.

Исход сделки в оценку не входит: один случай ничего не говорит о том, верно ли
стоял стоп. Что было дальше, считает ``position_management.simulate``, лот —
``fx_math.calc_lots``.

Цены здесь в пипсах, как в ``replay-episodes.json``. Формулы повторяет браузер
(``widgets/stop-trainer.js``), равенство сверяет ``tests/test_stop_placement.py``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .position_management import LONG

# Сколько соседних свечей с каждой стороны должны быть выше минимума.
WING = 2
# Запас за минимумом или максимумом, в пипсах.
BUFFER_PIPS = 5


@dataclass(frozen=True)
class StopGrade:
    pips: float
    """От входа до стопа; минус — стоп не с той стороны."""
    level: float
    """Ближайший минимум (для продажи — максимум)."""
    behind: float
    """Сколько пипсов от входа до места за ним, с запасом."""
    need: int
    """Стоп по правилу: сколько пипсов от входа нужно самое меньшее."""
    limit: int
    """Дальше этого — уже лишнее."""
    structure: bool
    noise: bool
    width: bool

    @property
    def good(self) -> bool:
        return self.structure and self.noise and self.width


def structure_level(candles: list[dict], direction: str = LONG) -> float:
    """Ближайший минимум для покупки, максимум для продажи.

    Ищем с конца свечу, которая ниже двух соседних слева и двух справа. Если
    после неё цена сходила ещё ниже, берём эту новую нижнюю точку: стоп выше неё
    стоял бы внутри движения. Такой свечи нет — берём минимум всего графика.
    """
    sign = 1 if direction == LONG else -1
    side = "low" if direction == LONG else "high"
    depth = [sign * float(candle[side]) for candle in candles]
    start = 0
    for i in range(len(depth) - 1 - WING, WING - 1, -1):
        if depth[i] < min(depth[i - WING : i] + depth[i + 1 : i + 1 + WING]):
            start = i
            break
    return sign * min(depth[start:])


def grade_stop(
    candles: list[dict], stop: float, atr: float, direction: str = LONG
) -> StopGrade:
    """Оценивает стоп. Вход — по закрытию последней из показанных свечей."""
    sign = 1 if direction == LONG else -1
    entry = float(candles[-1]["close"])
    level = structure_level(candles, direction)
    behind = sign * (entry - level) + BUFFER_PIPS
    need = math.ceil(max(behind, atr))
    limit = math.floor(need + atr)
    pips = sign * (entry - stop)
    return StopGrade(
        pips=pips,
        level=level,
        behind=behind,
        need=need,
        limit=limit,
        structure=pips >= behind,
        noise=pips >= atr,
        width=pips <= limit,
    )
