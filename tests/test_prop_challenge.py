"""Челлендж проп-фирмы: правила лимитов и числа таблицы на странице.

Равенство с виджетом проверяет ``test_widget_logic.py``.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from forex_toolkit.edge_test import breakeven_win_rate
from forex_toolkit.prop_challenge import simulate_challenge

PAGE = Path(__file__).resolve().parent.parent / "_mkdocs/tools/prop-challenge.md"

BASE = {
    "win_rate": 0.45,
    "reward_risk": 1.5,
    "risk_percent": 1.0,
    "trades_per_day": 2,
    "target_percent": 10.0,
    "daily_limit_percent": 5.0,
    "total_limit_percent": 10.0,
    "days": 22,
    "fee": 100.0,
    "cost_r": 0.1,
}


def test_daily_limit_resets_every_day() -> None:
    """Шесть стопов по 1% за день рвут лимит 5%, по два в день — нет."""
    losing = {**BASE, "win_rate": 0.0, "cost_r": 0.0, "simulations": 10}
    assert simulate_challenge(**{**losing, "trades_per_day": 6})["daily_chance"] == 1
    assert simulate_challenge(**losing)["total_chance"] == 1
    # Ровно 5 из 5 — это уже касание лимита, а не «ещё чуть-чуть».
    assert simulate_challenge(**{**losing, "trades_per_day": 5})["daily_chance"] == 1


def test_no_success_has_no_price_and_zero_target_is_rejected() -> None:
    never = simulate_challenge(**{**BASE, "win_rate": 0.0})
    assert never["pass_chance"] == 0
    assert never["attempts_per_pass"] is never["cost_per_pass"] is None
    assert never["cost_per_payout"] is None
    with pytest.raises(ValueError):
        simulate_challenge(**{**BASE, "target_percent": 0})


def test_page_table_comes_from_the_model() -> None:
    """Таблица страницы пересчитывается; EN и UZ сверяет test_tables_match."""
    rows = re.findall(
        r"^\| ([\d.]+)% × (\d+) \| (\d+) \| ([\d.]+)% \| ([\d.]+)% \| ([\d.]+)% \|$",
        PAGE.read_text(encoding="utf-8"),
        re.M,
    )
    assert len(rows) >= 5
    for risk, trades, days, *shown in rows:
        case = {
            **BASE,
            "risk_percent": float(risk),
            "trades_per_day": int(trades),
            "days": int(days),
        }
        mine = simulate_challenge(**case)
        coin = simulate_challenge(**{**case, "win_rate": breakeven_win_rate(1.5, 1.0)})
        expected = (mine["pass_chance"], mine["payout_chance"], coin["pass_chance"])
        assert shown == [f"{value * 100:.1f}" for value in expected], (risk, trades)
