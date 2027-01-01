#!/usr/bin/env python3
"""
Сборка глав из _mkdocs/ в один Word-документ: те же главы, что в PDF.

Запуск (нужны зависимости .[dev,docs]):
  .venv/bin/python tools/build_docx.py --lang ru|en|uz|all [--out-dir ПАПКА]

Создаёт: forex-guide-rus.docx, forex-guide-en.docx, forex-guide-uz.docx.
"""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

try:
    import handbook_chapters
    import handbook_markdown
except ModuleNotFoundError:  # запуск не из каталога tools/
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import handbook_chapters
    import handbook_markdown

from handbook_markdown import Block, Run

FILES = {
    "ru": "forex-guide-rus.docx",
    "en": "forex-guide-en.docx",
    "uz": "forex-guide-uz.docx",
}
# Язык проверки орфографии: без него Word подчёркивает весь текст красным.
SPELLING = {"ru": "ru-RU", "en": "en-US", "uz": "uz-Latn-UZ"}
TEXT_WIDTH_CM = 17
MONO = "Courier New"
INDENT_CM = 0.635  # шаг табуляции стиля «List Bullet»


def new_document(lang: str) -> Document:
    """Пустой документ с полями, шрифтами и стилями «Код» и «Плашка»."""
    doc = Document()
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(doc.sections[0], side, Cm(2))
    doc.sections[0].page_width, doc.sections[0].page_height = Cm(21), Cm(29.7)
    doc.core_properties.title = handbook_chapters.COVERS[lang]["title"]
    doc.core_properties.author = "forex-trading project"
    for tag in doc.styles.element.iter(qn("w:lang")):
        tag.set(qn("w:val"), SPELLING[lang])

    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)
    for name, color in (("Code", "F3F4F6"), ("Note", "FEE2E2")):
        style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = doc.styles["Normal"]
        shade = OxmlElement("w:shd")
        shade.set(qn("w:val"), "clear")
        shade.set(qn("w:fill"), color)
        style.element.get_or_add_pPr().append(shade)
    doc.styles["Code"].font.name = MONO
    doc.styles["Code"].font.size = Pt(8)
    return doc


def write(paragraph: Paragraph, runs: list[Run], size: float | None = None) -> None:
    for item in runs:
        run = paragraph.add_run(item.text)
        run.bold, run.italic = item.bold or None, item.italic or None
        run.font.strike = item.strike or None
        if item.code:
            run.font.name = MONO
        if size:
            run.font.size = Pt(size)


def add_table(doc: Document, rows: list[list[list[Run]]]) -> None:
    table = doc.add_table(len(rows), len(rows[0]), style="Light Grid Accent 1")
    # Шапка повторяется на каждой странице.
    table.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    widths = handbook_markdown.column_widths(
        rows, TEXT_WIDTH_CM, lambda text: 0.2 * len(text) + 0.4
    )
    for column, width in zip(table.columns, widths, strict=True):
        column.width = Cm(width)
    for row, line in zip(rows, table.rows, strict=True):
        for runs, cell, width in zip(row, line.cells, widths, strict=True):
            cell.width = Cm(width)
            space = cell.paragraphs[0].paragraph_format
            space.space_before = space.space_after = Pt(2)
            write(cell.paragraphs[0], runs, size=9.5)
    doc.add_paragraph()


def add_item(doc: Document, block: Block) -> None:
    """Пункт списка. Номера и «☐» — текстом: нумерация Word не начинается заново."""
    bullet = block.marker == "•"
    paragraph = doc.add_paragraph(style="List Bullet" if bullet else None)
    paragraph.paragraph_format.left_indent = Cm(INDENT_CM * block.level)
    paragraph.paragraph_format.space_after = Pt(3)
    if block.marker:
        paragraph.paragraph_format.first_line_indent = Cm(-INDENT_CM)
        if not bullet:
            paragraph.add_run(f"{block.marker}\t")
    write(paragraph, block.runs)


def add_blocks(doc: Document, blocks: list[Block]) -> None:
    for block in blocks:
        if block.kind == "heading":
            write(doc.add_heading(level=min(block.level, 9)), block.runs)
        elif block.kind == "table":
            add_table(doc, block.rows)
        elif block.kind == "image":
            doc.add_picture(str(block.path), width=Cm(15))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            write(doc.add_paragraph(style="Caption"), block.runs)
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif block.kind in ("code", "note"):
            write(doc.add_paragraph(style=block.kind.title()), block.runs)
        elif block.level:
            add_item(doc, block)
        else:
            write(doc.add_paragraph(), block.runs)


def add_cover(doc: Document, cover: dict[str, str]) -> None:
    for text, size in (
        ("📈 FOREX", 48),
        (cover["subtitle"], 18),
        (cover["tagline"], 12),
    ):
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(36)
        write(paragraph, [Run(text, bold=size == 48)], size)
    doc.paragraphs[0].runs[0].font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    warning = [Run(cover["warning_label"], bold=True), Run(f"\n{cover['warning']}")]
    paragraph = doc.add_paragraph(style="Note")
    paragraph.paragraph_format.space_before = Pt(72)
    write(paragraph, warning)


def build(lang: str, out_dir: Path) -> Path:
    doc = new_document(lang)
    add_cover(doc, handbook_chapters.COVERS[lang])
    for _, path in handbook_chapters.chapters(lang):
        doc.add_page_break()
        add_blocks(doc, handbook_markdown.blocks(path))
    out = out_dir / FILES[lang]
    doc.save(str(out))
    return out


if __name__ == "__main__":
    sys.exit(handbook_chapters.main(build, "Сборка Word-учебника"))
