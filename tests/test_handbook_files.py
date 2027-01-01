"""Книга (PDF, DOCX, EPUB): таблицы настоящие, разметка markdown не протекает."""

from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree

import handbook_markdown
import pytest
from handbook_chapters import COVERS, SRC, chapters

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


@pytest.mark.parametrize("lang", COVERS)
def test_epub_opens_and_has_every_chapter(lang: str, tmp_path) -> None:
    """Читалка отвергает книгу из-за одной незакрытой метки или битой ссылки."""
    import build_epub

    with zipfile.ZipFile(build_epub.build(lang, tmp_path)) as book:
        names = book.namelist()
        first = book.infolist()[0]
        assert (first.filename, first.compress_type) == ("mimetype", 0)
        assert book.read(first) == b"application/epub+zip"
        trees = {
            name.removeprefix("EPUB/"): ElementTree.fromstring(book.read(name))
            for name in names
            if name.endswith((".xhtml", ".opf", ".ncx", ".xml"))
        }

    ids = {
        name: {e.get("id") for e in tree.iter() if e.get("id")}
        for name, tree in trees.items()
    }
    items = {e.get("id"): e for e in trees["book.opf"].iter() if e.get("href")}
    assert all(re.match("[A-Za-z]", item) for item in items), "id с цифры — не XML"
    inside = {name.removeprefix("EPUB/") for name in names if name.startswith("EPUB/")}
    assert {item.get("href") for item in items.values()} == inside - {"book.opf"}
    spine = [e.get("idref") for e in trees["book.opf"].iter() if e.get("idref")]
    assert set(spine) < set(items)

    links = [e.get("href") or e.get("src") for t in trees.values() for e in t.iter()]
    for link in filter(None, links):
        name, _, anchor = link.partition("#")
        assert name in inside, link
        assert not anchor or anchor in ids[name], link

    assert all(t.get("lang", lang) == lang for t in trees.values())
    titles = ["".join(a.itertext()) for a in trees["nav.xhtml"].iter() if a.get("href")]
    assert [name for name, _ in chapters(lang) if name not in titles] == []
    pictures = [n for n in inside if n.startswith("img")]
    wanted = {
        block.path
        for _, path in chapters(lang)
        for block in handbook_markdown.blocks(path)
        if block.kind == "image"
    }
    assert len(pictures) == len(wanted) > 0


def test_epub_has_tables_and_no_markup(chapter) -> None:
    import build_epub

    blocks, tables = chapter
    body, _ = build_epub.xhtml(blocks, {})
    tree = ElementTree.fromstring(f"<body>{body}</body>")
    assert len(tree.findall("table")) == tables
    lines = ["".join(e.itertext()) for e in tree if e.tag not in ("pre", "table")]
    cells = ["".join(e.itertext()) for e in tree.iter() if e.tag in ("td", "th")]
    found = MESS.search("\n".join([*lines, *cells]))
    assert not found, found


def test_release_carries_every_book_file() -> None:
    """Собранный, но не приложенный файл молча не доходит до читателя."""
    pytest.importorskip("docx")
    pytest.importorskip("reportlab")
    import build_docx
    import build_epub
    import build_pdf

    release = SRC.parent / ".github" / "workflows" / "release.yml"
    attached = release.read_text(encoding="utf-8").split("gh release create", 1)[1]
    for builder in (build_pdf, build_docx, build_epub):
        for name in builder.FILES.values():
            assert f" {name} " in attached, name


def test_download_links_point_at_files_the_release_publishes() -> None:
    """README звал за узбекским PDF, которого в релизе не было: читатель видел 404."""
    root = Path(__file__).resolve().parent.parent
    workflow = (root / ".github/workflows/release.yml").read_text(encoding="utf-8")
    published = set(re.findall(r"^ +(forex-[\w-]+\.\w+) \\$", workflow, re.M))
    assert len(published) == 9

    pages = [root / "README.md", *SRC.glob("index*.md")]
    linked = {
        name
        for page in pages
        for name in re.findall(
            r"releases/latest/download/([\w.-]+)", page.read_text(encoding="utf-8")
        )
    }
    assert linked == published


def test_changelog_has_notes_for_the_current_version() -> None:
    """Текст релиза берётся из CHANGELOG: без раздела версии выпуск остановится."""
    root = Path(__file__).resolve().parent.parent
    version = re.search(
        r'^version = "(.+)"$', (root / "pyproject.toml").read_text("utf-8"), re.M
    ).group(1)
    assert f"## [{version}]" in (root / "CHANGELOG.md").read_text("utf-8")
    assert f'__version__ = "{version}"' in (
        root / "forex_toolkit/__init__.py"
    ).read_text("utf-8")
