"""Числа в примерах из текста сходятся с расчётом — на трёх языках.

Эти примеры набраны руками (в главах книги токены нельзя), и каждый уже был
посчитан неверно: спред вычитали дважды, 1:1.86 называли 1:2, пять убытков подряд
ждали «раз в 32 сделки», а для SWIFT называли три разных минимума.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from forex_toolkit.fx_math import pip_value_in_quote

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs"
LOCALES = ("", ".en", ".uz")


def _text(page: str, locale: str) -> str:
    text = (DOCS / f"{page}{locale}.md").read_text(encoding="utf-8")
    return re.sub(r"(?<=\d)[ ,\u00a0](?=\d{3}\b)", "", text)  # 2 600 и 2,600 → 2600


@pytest.mark.parametrize("locale", LOCALES)
def test_guide_trade_counts_spread_once(locale: str) -> None:
    ask, stop, target = 1.08512, 1.0825, 1.0900
    text = _text("forex-guide", locale)
    assert f"1:{(target - ask) / (ask - stop):.2f}" in text
    assert f"{(target - ask) * 1e4:.1f}" in text
    assert f"{(ask - stop) * 1e4:.1f}" in text
    assert "$19**" not in text  # «чистая прибыль» после второго вычета спреда


@pytest.mark.parametrize("locale", LOCALES)
def test_faq_wait_for_five_losses(locale: str) -> None:
    # Среднее ожидание серии длины k при вероятности p: (1 − p^k) / ((1 − p)·p^k).
    p, k = 0.5, 5
    wait = (1 - p**k) / ((1 - p) * p**k)
    assert re.search(rf"\b{wait:.0f}\b", _text("extras/faq", locale))


@pytest.mark.parametrize("locale", LOCALES)
def test_ten_percent_a_month_for_three_years(locale: str) -> None:
    assert f"+{(1.1**36 - 1) * 100:.0f}%" in _text("uz/trading-vs-deposit", locale)


@pytest.mark.parametrize("locale", LOCALES)
def test_eurjpy_pip_uses_usdjpy(locale: str) -> None:
    row = next(
        line
        for line in _text("tools/pip-calculator", locale).splitlines()
        if line.startswith("| EUR/JPY")
    )
    rate = float(re.search(r"USD/JPY\D*(\d+)", row).group(1))
    assert f"${pip_value_in_quote(1, 'EURJPY') / rate:.2f}" in row


@pytest.mark.parametrize("locale", LOCALES)
def test_swift_threshold_follows_the_calculator(locale: str) -> None:
    """Порог SWIFT — комиссия калькулятора против процента карты, одно число."""
    guide = _text("uz/withdrawal-guide", locale)
    fixed = float(re.search(r"swift: \{.*?feeFixed: ([\d.]+)", guide, re.S).group(1))
    card = float(re.search(r"visa: \{.*?feePct: ([\d.]+)", guide, re.S).group(1))
    threshold = f"${fixed / card:.0f}"
    assert threshold in guide
    swift = [s for s in _text("uz/brokers-uz", locale).splitlines() if "SWIFT" in s]
    assert all(threshold in line for line in swift) and swift
