"""Платные сигналы и копирование сделок: сколько стоят и сколько там везения.

Зачем: подписка за $30 кажется мелочью, пока её не поделишь на депозит, а
«десять сигналов подряд в плюс» — доказательством, пока не посчитаешь, сколько
каналов угадали бы столько же, подбрасывая монету.

Формулы страниц ``tools/signal-cost`` и ``practice/copy-trading``. Первые две
повторяет виджет ``signal-cost.js``, равенство проверяет
``tests/test_signal_cost.py``.
"""

from __future__ import annotations

# Сильный результат — 1–3% в месяц, риск новичка на сделку — 0.5%.
STRONG_MONTH = 0.03
WEAK_MONTH = 0.01
BEGINNER_RISK = 0.005


def subscription_load(price: float, deposit: float) -> dict[str, float]:
    """Сколько надо заработать за месяц, только чтобы вернуть цену подписки.

    ``r_needed`` — то же в рисках на сделку: сколько раз по 0.5% депозита.
    ``deposit_at_3`` и ``deposit_at_1`` — депозит, при котором подписку отбивает
    месяц в 3% и в 1%. Прибыли читателю при этом ещё не остаётся.
    """
    if price <= 0 or deposit <= 0:
        raise ValueError("цена и депозит должны быть больше нуля")
    return {
        "percent": price / deposit * 100,
        "r_needed": price / (deposit * BEGINNER_RISK),
        "strong_low": deposit * WEAK_MONTH,
        "strong_high": deposit * STRONG_MONTH,
        "deposit_at_3": price / STRONG_MONTH,
        "deposit_at_1": price / WEAK_MONTH,
        "year": price * 12,
    }


def lucky_channels(channels: int, streak: int, win_rate: float) -> dict[str, object]:
    """Сколько каналов угадают все сигналы подряд чистым везением.

    ``left`` — сколько каналов в среднем остаётся без ошибки после каждого
    сигнала, ``at_least_one`` — шанс, что безошибочным будет хотя бы один.
    """
    if channels < 1 or streak < 1 or not 0 < win_rate < 1:
        raise ValueError("нужны канал, сигнал и вероятность от 0 до 1")
    return {
        "left": [channels * win_rate**step for step in range(streak + 1)],
        "at_least_one": 1 - (1 - win_rate**streak) ** channels,
    }


def random_win_rate(target: float, stop: float) -> float:
    """Доля прибыльных сделок при входе наугад, без учёта спреда.

    Цена без направления доходит до ближней отметки чаще: цель 10 пипсов при
    стопе 90 срабатывает в 90% случаев и всё равно ничего не зарабатывает.
    """
    return stop / (target + stop)


def martingale(risk: float, losses: int, cycles: int) -> dict[str, float]:
    """Удвоение лота после убытка: цель равна стопу, вход наугад.

    Серия заканчивается первой прибылью (+``risk`` от стартового депозита) или
    ``losses`` убытками подряд. ``loss`` — потеря в плохой серии,
    ``survive`` — доля счетов, у которых за ``cycles`` серий её не случилось.
    """
    return {
        "loss": risk * (2**losses - 1),
        "survive": (1 - 0.5**losses) ** cycles,
        "gain": risk * cycles,
    }
