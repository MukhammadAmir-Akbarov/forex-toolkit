"""Графики на страницах и в книгах — с подписями на языке читателя."""

from __future__ import annotations

import re
from pathlib import Path

import chart_generator
import handbook_markdown
import pytest
from chart_labels import LABELS, translate

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs" / "docs"


def pictures(page: str) -> list[Path]:
    text = (DOCS / page).read_text(encoding="utf-8")
    return [DOCS / src for src in re.findall(r"!\[[^]]*]\((images/[^)]+)\)", text)]


@pytest.mark.parametrize(
    "page", ["technical-analysis", "strategy-details", "real-analysis"]
)
def test_every_chart_has_a_translated_copy(page: str) -> None:
    found = pictures(f"{page}.md")
    assert found
    for path in found:
        for lang in ("en", "uz"):
            assert path.with_suffix(f".{lang}.png").exists(), (path.name, lang)


def test_label_without_a_translation_stops_the_generator() -> None:
    assert translate("Вход (long) 1.1118", "uz") == "Kirish (long) 1.1118"
    with pytest.raises(ValueError, match="нет перевода"):
        translate("Новая подпись", "en")


def test_translations_have_no_russian_left() -> None:
    for pair in LABELS.values():
        assert not re.search("[А-Яа-яЁё]", "".join(pair))


def test_book_takes_the_picture_of_its_language() -> None:
    page = DOCS / "technical-analysis.uz.md"
    paths = [block.path for block in handbook_markdown.blocks(page) if block.path]
    assert paths and all(path.name.endswith(".uz.png") for path in paths)


def test_drawn_patterns_match_the_trainer_rules(monkeypatch) -> None:
    """Молот на картинке спорил с правилом тренажёра: верхняя тень длиннее тела."""
    drawn: list[list[tuple[float, ...]]] = []

    def record(ax, x, o, h, low, c, width) -> None:
        if x == 0:
            drawn.append([])
        drawn[-1].append((o, h, low, c))

    monkeypatch.setattr(chart_generator, "draw_candle", record)
    monkeypatch.setattr(chart_generator, "save", lambda *_, **__: None)
    chart_generator.chart_candle_patterns()
    hammer, engulfing, doji, star = drawn

    o, h, low, c = hammer[2]
    assert min(o, c) - low >= 2 * abs(c - o) > 0 and h - max(o, c) < abs(c - o)
    o, h, low, c = star[2]
    assert h - max(o, c) >= 2 * abs(c - o) > 0 and min(o, c) - low < abs(c - o)
    before, after = engulfing[1], engulfing[2]
    assert before[3] < before[0] < after[3] and after[0] < before[3]
    assert doji[3][0] == doji[3][3]
