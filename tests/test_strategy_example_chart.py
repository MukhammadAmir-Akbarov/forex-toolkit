"""Учебная картинка сигнала обязана показывать то правило, которое объясняет."""

from __future__ import annotations

from pathlib import Path

import pytest
from chart_generator import strategy_example

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs" / "docs"


def test_entry_is_at_ema50() -> None:
    """На старой картинке вход стоял в 65 пипсах над EMA50 при правиле «до 10»."""
    df, signal = strategy_example()
    bar = df.iloc[signal.bar_index]
    assert signal.direction == "long"
    assert abs(signal.entry - bar["ema50"]) <= 0.0010
    assert bar["close"] > bar["open"], "подпись обещает бычью свечу"


@pytest.mark.parametrize("suffix", ["", ".en", ".uz"])
def test_page_quotes_the_prices_from_the_picture(suffix: str) -> None:
    _, signal = strategy_example()
    text = (DOCS / f"strategy-details{suffix}.md").read_text(encoding="utf-8")
    for price in (signal.entry, signal.stop, signal.take):
        assert f"{price:.4f}" in text
