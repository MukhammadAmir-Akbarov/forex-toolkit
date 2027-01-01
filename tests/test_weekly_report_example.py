"""Пример недельного отчёта сходится со своим же списком сделок — на трёх языках.

Повод: в примере стоял средний RR 1.7 при 2.3 по сделкам, а депозит вырос на
сумму, которой сделки не давали.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

PAGES = sorted(
    (Path(__file__).resolve().parent.parent / "_mkdocs" / "journal").glob(
        "weekly-report-template*.md"
    )
)
USD_PER_PIP = 0.10  # золото, базовый лот 0.01


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.name)
def test_example_matches_its_trades(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    trades = [
        (int(pips), int(lot or 1))
        for pips, lot in re.findall(
            r"XAUUSD (?:buy|sell) ([+-]\d+) pips \S+(?: \((\d)x)?", text
        )
    ]
    wins = [pips for pips, _ in trades if pips > 0]
    losses = [-pips for pips, _ in trades if pips < 0]
    stats = text[text.index("XAUUSD sell +200") :]
    usd = sum(pips * lot for pips, lot in trades) * USD_PER_PIP
    ratio = (sum(wins) / len(wins)) / (sum(losses) / len(losses))

    for expected in (
        f": {len(trades)}\n",
        f"Win Rate: {len(wins) / len(trades):.0%}\n",
        f"RR: {ratio:.1f} ",
        f"Profit Factor: {sum(wins) / sum(losses):.1f} ",
        f"Total Win pips: +{sum(wins)}\n",
        f"Total Loss pips: -{sum(losses)}\n",
        f"Net Result: +{sum(wins) - sum(losses)} pips\n",
        f": ${1000 + usd:.0f}\n",
        f"+{usd / 1000:.0%}\n",
    ):
        assert expected in stats, expected
