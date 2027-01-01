"""Шанс пройти челлендж проп-фирмы и во что обходится один успех.

Зачем: реклама показывает счёт на $100 000 и молчит о том, сколько попыток
сгорает на одну удачную. Здесь один и тот же торговец проходит челлендж тысячи
раз, и видно обе цифры: долю прошедших и долю дошедших до первой выплаты.

Правила модели:

* всё в процентах от начального счёта, риск на сделку постоянный;
* дневной лимит считается от баланса на начало дня и обнуляется каждый день;
* коснулся лимита или цели — попытка закончена в ту же секунду;
* издержки ``cost_r`` платит каждая сделка, и прибыльная, и убыточная;
* прошёл — ещё ``PAYOUT_DAYS`` дней с теми же лимитами. Выплата есть, если
  лимит не задет и счёт в плюсе.

Чего модель не видит: плавающий убыток открытых сделок, лимит, который
подтягивается за прибылью, второй этап и отказ фирмы платить. Всё это шанс
только уменьшает.

Зеркало — ``_mkdocs/javascripts/widgets/prop-challenge.js``, одинаковый порядок
обращений к генератору; сверка в ``tests/test_widget_logic.py``.
"""

from __future__ import annotations

from .monte_carlo import ParkMiller

# Две торговые недели: фирмы платят раз в две недели или раз в месяц.
PAYOUT_DAYS = 10

# Сумма шагов по 0.1% не даёт ровно 10%: касание лимита не должно теряться.
EPS = 1e-9


def _stage(
    rng: ParkMiller,
    win_rate: float,
    win: float,
    loss: float,
    trades_per_day: int,
    days: int,
    target: float | None,
    daily_limit: float,
    total_limit: float,
) -> tuple[str, float]:
    """Один этап: чем кончился (``passed``/``daily``/``total``/``time``) и баланс."""
    balance = 0.0
    for _ in range(days):
        day_start = balance
        for _ in range(trades_per_day):
            balance += win if rng.random() < win_rate else -loss
            if day_start - balance >= daily_limit - EPS:
                return "daily", balance
            if balance <= -total_limit + EPS:
                return "total", balance
            if target is not None and balance >= target - EPS:
                return "passed", balance
    return "time", balance


def simulate_challenge(
    win_rate: float,
    reward_risk: float,
    risk_percent: float,
    trades_per_day: int,
    target_percent: float,
    daily_limit_percent: float,
    total_limit_percent: float,
    days: int,
    fee: float,
    cost_r: float = 0.1,
    simulations: int = 5000,
    seed: int = 42,
) -> dict[str, float | None]:
    """Доли исходов и цена успеха.

    ``attempts_per_pass``, ``cost_per_pass`` и ``cost_per_payout`` равны ``None``,
    если за все прогоны успеха не случилось: делить не на что.
    """
    if not 0 <= win_rate <= 1 or reward_risk <= 0 or cost_r < 0 or fee < 0:
        raise ValueError("invalid strategy parameters")
    if min(risk_percent, target_percent, daily_limit_percent, total_limit_percent) <= 0:
        raise ValueError("risk, target and limits must be positive")
    if min(trades_per_day, days, simulations) < 1:
        raise ValueError("trades, days and simulations must be positive")

    rng = ParkMiller(seed)
    win = risk_percent * (reward_risk - cost_r)
    loss = risk_percent * (1 + cost_r)
    rules = (daily_limit_percent, total_limit_percent)
    ends = {"passed": 0, "daily": 0, "total": 0, "time": 0}
    payouts = 0
    for _ in range(simulations):
        end = _stage(
            rng, win_rate, win, loss, trades_per_day, days, target_percent, *rules
        )[0]
        ends[end] += 1
        if end == "passed":
            end, balance = _stage(
                rng, win_rate, win, loss, trades_per_day, PAYOUT_DAYS, None, *rules
            )
            payouts += end == "time" and balance > EPS
    passed = ends["passed"]
    return {
        "pass_chance": passed / simulations,
        "daily_chance": ends["daily"] / simulations,
        "total_chance": ends["total"] / simulations,
        "time_chance": ends["time"] / simulations,
        "payout_chance": payouts / simulations,
        "attempts_per_pass": simulations / passed if passed else None,
        "cost_per_pass": fee * simulations / passed if passed else None,
        "cost_per_payout": fee * simulations / payouts if payouts else None,
    }
