"""Книга (PDF и DOCX): таблицы настоящие, разметка markdown в текст не протекает."""

from __future__ import annotations

import re
from pathlib import Path

import handbook_markdown
import pytest
from handbook_chapters import SRC

SAMPLE = """---
widgets: [chapter-quiz]
---
# 🎯 Глава

!!! info "🌐 Перевод"
    Язык переключается вверху страницы.

!!! warning "Осторожно"
    Текст **плашки**.

Список сразу за абзацем, ~10 пунктов:
- [ ] первый
- второй
   - вложенный

🚩 строка один
🚩 строка два

Oʻzbekcha va o'zbekcha:
| Пара | Что `это` |
|---|:---:|
| **EUR/USD** | ~~нет~~ ✅ [да](x.md) |

```
| не | таблица |
```

<div id="quiz" data-quiz-key="x"></div>
<script type="application/json">[{"q": "Вопрос?"}]</script>
<!-- заметка -->

> Обязуюсь:
> - не спешить

1. Спроси себя:
   > Готов?

[← К гайду](a.md) · [Дальше →](b.md)
"""
MESS = re.compile(
    r"\|\s*:?-{3}|^\s*\||\{\{|!!!|\*\*|~~|```|</?\w+[ >]|<!--|\]\(|\[[ x]\]"
    r"|^\s*(?:#{1,6}|[-*+]) ",
    re.M,
)
SOURCES = ["sample", "forex-guide.md", "forex-guide.en.md", "forex-guide.uz.md"]


@pytest.fixture(params=SOURCES)
def chapter(request) -> tuple[list[handbook_markdown.Block], int]:
    """Блоки главы и число таблиц в её исходнике."""
    path = SRC / request.param
    text = SAMPLE if request.param == "sample" else path.read_text(encoding="utf-8")
    tables = len(re.findall(r"^\|[-:| ]+\|$", text, re.M))
    assert tables
    return handbook_markdown.parse(text, SRC), tables


def test_sample_becomes_blocks() -> None:
    blocks = handbook_markdown.parse(SAMPLE, Path())
    assert [
        (b.kind, b.level, b.marker, handbook_markdown.plain(b.runs)) for b in blocks
    ] == [
        ("heading", 1, "", "🎯 Глава"),
        ("note", 0, "", "Осторожно\nТекст плашки."),
        ("text", 0, "", "Список сразу за абзацем, ~10 пунктов:"),
        ("item", 1, "☐", "первый"),
        ("item", 1, "•", "второй"),
        ("item", 2, "•", "вложенный"),
        ("text", 0, "", "🚩 строка один\n🚩 строка два"),
        ("text", 0, "", "Oʻzbekcha va o'zbekcha:"),
        ("table", 0, "", ""),
        ("code", 0, "", "| не | таблица |"),
        ("note", 0, "", "Обязуюсь:\n• не спешить"),
        ("item", 1, "1.", "Спроси себя:"),
        ("note", 0, "", "Готов?"),
    ]
    assert [[handbook_markdown.plain(c) for c in row] for row in blocks[8].rows] == [
        ["Пара", "Что это"],
        ["EUR/USD", "нет ✅ да"],
    ]


def test_columns_fit_the_page() -> None:
    cell = [handbook_markdown.Run("длинный текст " * 20)]
    short = [handbook_markdown.Run("да")]
    widths = handbook_markdown.column_widths([[short, cell]], 100, len)
    assert sum(widths) == pytest.approx(100)
    assert widths[0] >= len("да")


def test_pdf_has_tables_and_no_markup(chapter, tmp_path) -> None:
    pytest.importorskip("reportlab")
    import build_pdf
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Table

    blocks, tables = chapter
    build_pdf.register_cyrillic_fonts()
    story = build_pdf.flowables(blocks, build_pdf.make_styles())
    found = [item for item in story if isinstance(item, Table)]
    assert len(found) == tables
    for table in found:
        assert table.wrap(build_pdf.TEXT_WIDTH, 1000)[0] <= build_pdf.TEXT_WIDTH + 0.01

    cells = [cell for table in found for row in table._cellvalues for cell in row]
    text = "\n".join(
        item.getPlainText(identify=True)
        for item in [*story, *cells]
        if type(item) is Paragraph
    )
    assert not MESS.search(text), MESS.search(text)
    assert not re.search("[\U0001f000-\U0001faff]", text), "в шрифте нет эмодзи"
    out = tmp_path / "book.pdf"
    SimpleDocTemplate(str(out)).build(story)
    assert out.stat().st_size > 1000


def test_docx_has_tables_and_no_markup(chapter) -> None:
    pytest.importorskip("docx")
    import build_docx

    blocks, tables = chapter
    doc = build_docx.new_document("ru")
    build_docx.add_blocks(doc, blocks)
    assert len(doc.tables) == tables
    assert any(p.style.name.startswith("Heading") for p in doc.paragraphs)
    cells = [c.text for t in doc.tables for row in t.rows for c in row.cells]
    text = [p.text for p in doc.paragraphs if p.style.name != "Code"]
    found = MESS.search("\n".join([*text, *cells]))
    assert not found, found
