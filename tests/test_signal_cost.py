"""Подписка на сигналы и копитрейдинг: виджет, Python и числа на страницах.

Страницы убеждают цифрами, поэтому каждая цифра таблиц проверяется формулой,
а виджет обязан считать то же, что ``forex_toolkit/signal_cost.py``.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from forex_toolkit.signal_cost import (
    lucky_channels,
    martingale,
    random_win_rate,
    subscription_load,
)
from tests.test_widget_logic import call

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs"


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_widget_matches_python() -> None:
    for price, deposit in ((30, 200), (19.9, 500), (100, 3000)):
        got = call("signal-cost", "__fxSubscriptionLoad", price, deposit)
        assert got == pytest.approx(subscription_load(price, deposit))
    for case in ((1000, 10, 0.5), (50, 3, 0.6), (1, 1, 0.9)):
        got = call("signal-cost", "__fxLuckyChannels", *case)
        expected = lucky_channels(*case)
        assert got["left"] == pytest.approx(expected["left"])
        assert got["at_least_one"] == pytest.approx(expected["at_least_one"])


@pytest.mark.parametrize("suffix", ["", ".en", ".uz"])
def test_pages_show_what_the_formulas_give(suffix: str) -> None:
    signals = (DOCS / f"tools/signal-cost{suffix}.md").read_text(encoding="utf-8")
    rows = []
    for deposit in (200, 500, 1000, 3000):
        load = subscription_load(30, deposit)
        rows.append(
            f"| ${deposit} | {load['percent']:.0f}% "
            f"| ${load['strong_low']:.0f}–{load['strong_high']:.0f} |"
        )
    for streak in (3, 5, 10):
        left = [lucky_channels(1000, streak, p)["left"][-1] for p in (0.5, 0.6, 0.9)]
        rows.append(f"| {streak} | " + " | ".join(f"{n:.0f}" for n in left) + " |")
    for target, stop, ratio in (
        (40, 20, "1:2"),
        (20, 20, "1:1"),
        (10, 30, "1:0.33"),
        (10, 90, "1:0.11"),
    ):
        rows.append(
            f"| {target} | {stop} | {ratio} | {random_win_rate(target, stop):.0%} |"
        )
    assert [row for row in rows if row not in signals] == []

    copying = (DOCS / f"practice/copy-trading{suffix}.md").read_text(encoding="utf-8")
    rows = []
    for losses in (1, 3, 5, 7):
        last = 0.5 * 2 ** (losses - 1)
        lost = martingale(0.5, losses, 1)["loss"]
        rows.append(f"| {losses} | {last:g}% | {lost:g}% |")
    for cycles in (50, 100, 200):
        result = martingale(0.5, 7, cycles)
        rows.append(f"| {cycles} | +{result['gain']:.0f}% | {result['survive']:.0%} |")
    # Доля 30%: после +20%, −20%, +20% прибыль выше отметки $570 не поднялась.
    mark = 500 * 1.2 - 500 * 0.2 * 0.3
    third = mark * 0.8 * 1.2
    fee = (third - mark * 0.8) * 0.3
    assert third < mark
    for value in (mark, mark * 0.8, third, third - fee, fee):
        rows.append(f"${value:.2f}")
    assert [row for row in rows if row not in copying] == []
