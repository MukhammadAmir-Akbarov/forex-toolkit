#!/usr/bin/env python3
"""
Сборка глав из _mkdocs/ в один PDF-учебник через reportlab.

Запуск (нужны зависимости .[dev,docs]):
  .venv/bin/python tools/build_pdf.py --lang ru|en|uz|all [--out-dir ПАПКА]

Создаёт: forex-handbook.pdf, forex-handbook-en.pdf, forex-handbook-uz.pdf.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    XPreformatted,
)

try:
    import handbook_chapters
    import handbook_markdown
except ModuleNotFoundError:  # запуск не из каталога tools/
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import handbook_chapters
    import handbook_markdown

from handbook_markdown import Block, Run

FILES = {
    "ru": "forex-handbook.pdf",
    "en": "forex-handbook-en.pdf",
    "uz": "forex-handbook-uz.pdf",
}
# Ширина текста: A4 минус поля по 2 см и внутренние отступы рамки reportlab.
TEXT_WIDTH = A4[0] - 4 * cm - 12

# Имена зарегистрированных шрифтов с кириллицей
FONT_REGULAR = "DejaVu"
FONT_MONO = "DejaVuMono"


def register_cyrillic_fonts() -> None:
    """
    Регистрирует DejaVu Sans (+ Mono) для reportlab.

    Без этого reportlab использует Helvetica/Courier, в которых НЕТ кириллицы,
    и весь русский текст в PDF превращается в чёрные квадраты (tofu).

    Шрифты берутся из matplotlib (он уже в зависимостях) — никаких новых
    пакетов или системных зависимостей.
    """
    import matplotlib.font_manager as fm

    ttf_dir = Path(fm.findfont("DejaVu Sans")).parent
    variants = {
        FONT_REGULAR: ttf_dir / "DejaVuSans.ttf",
        f"{FONT_REGULAR}-Bold": ttf_dir / "DejaVuSans-Bold.ttf",
        f"{FONT_REGULAR}-Italic": ttf_dir / "DejaVuSans-Oblique.ttf",
        f"{FONT_REGULAR}-BoldItalic": ttf_dir / "DejaVuSans-BoldOblique.ttf",
        FONT_MONO: ttf_dir / "DejaVuSansMono.ttf",
        f"{FONT_MONO}-Bold": ttf_dir / "DejaVuSansMono-Bold.ttf",
    }
    for name, path in variants.items():
        if not path.exists():
            print(f"  ⚠️  Шрифт не найден: {path}", file=sys.stderr)
            continue
        pdfmetrics.registerFont(TTFont(name, str(path)))

    # Связываем варианты в семейство, чтобы <b>, <i> работали в Paragraph
    registerFontFamily(
        FONT_REGULAR,
        normal=FONT_REGULAR,
        bold=f"{FONT_REGULAR}-Bold",
        italic=f"{FONT_REGULAR}-Italic",
        boldItalic=f"{FONT_REGULAR}-BoldItalic",
    )
    registerFontFamily(
        FONT_MONO,
        normal=FONT_MONO,
        bold=f"{FONT_MONO}-Bold",
        italic=FONT_MONO,
        boldItalic=f"{FONT_MONO}-Bold",
    )


# Цветных эмодзи в DejaVu нет. Знаки со смыслом меняем на похожие из шрифта,
# остальные (украшения) убираем — иначе на их месте чёрные квадраты.
SYMBOLS = {
    "✅": ("✔", "#15803d"),
    "❌": ("✘", "#dc2626"),
    "⛔": ("✘", "#dc2626"),
    "🚫": ("✘", "#dc2626"),
    "🚩": ("⚑", "#dc2626"),
    "⭐": ("★", "#d97706"),
    "🔴": ("●", "#dc2626"),
    "🟠": ("●", "#ea580c"),
    "🟡": ("●", "#eab308"),
    "🟢": ("●", "#16a34a"),
    "🔵": ("●", "#2563eb"),
}


# ---------- Стили ----------


def make_styles():
    base = getSampleStyleSheet()
    styles = {
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=36,
            textColor=colors.HexColor("#1e40af"),
            spaceAfter=20,
            alignment=TA_CENTER,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            parent=base["Normal"],
            fontName=FONT_REGULAR,
            fontSize=18,
            textColor=colors.HexColor("#374151"),
            spaceAfter=12,
            alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=22,
            leading=27,
            textColor=colors.HexColor("#1e40af"),
            spaceBefore=20,
            spaceAfter=12,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=16,
            leading=20,
            textColor=colors.HexColor("#1f2937"),
            spaceBefore=16,
            spaceAfter=8,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "h3",
            parent=base["Heading3"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=13,
            leading=16,
            textColor=colors.HexColor("#374151"),
            spaceBefore=10,
            spaceAfter=6,
            keepWithNext=True,
        ),
        "h4": ParagraphStyle(
            "h4",
            parent=base["Heading4"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#374151"),
            spaceBefore=8,
            spaceAfter=4,
            keepWithNext=True,
        ),
        "tagline": ParagraphStyle(
            "tagline",
            parent=base["Normal"],
            fontName=FONT_REGULAR,
            fontSize=10,
            leading=14,
            alignment=TA_CENTER,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName=FONT_REGULAR,
            fontSize=10,
            leading=14,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["BodyText"],
            fontName=FONT_REGULAR,
            fontSize=10,
            leading=14,
            leftIndent=20,
            bulletIndent=5,
            bulletFontName=FONT_REGULAR,
            spaceAfter=3,
        ),
        "cell": ParagraphStyle(
            "cell",
            parent=base["BodyText"],
            fontName=FONT_REGULAR,
            fontSize=8.5,
            leading=11,
            spaceBefore=0,
            spaceAfter=0,
        ),
        "head": ParagraphStyle(
            "head",
            parent=base["BodyText"],
            fontName=f"{FONT_REGULAR}-Bold",
            fontSize=8.5,
            leading=11,
            spaceBefore=0,
            spaceAfter=0,
            textColor=colors.white,
        ),
        "caption": ParagraphStyle(
            "caption",
            parent=base["BodyText"],
            fontName=f"{FONT_REGULAR}-Italic",
            fontSize=8.5,
            textColor=colors.HexColor("#6b7280"),
            alignment=TA_CENTER,
            spaceAfter=10,
        ),
        "code": ParagraphStyle(
            "code",
            parent=base["Code"],
            fontName=FONT_MONO,
            fontSize=8,
            leading=10,
            leftIndent=10,
            rightIndent=10,
            backColor=colors.HexColor("#f3f4f6"),
            borderColor=colors.HexColor("#d1d5db"),
            borderWidth=1,
            borderPadding=6,
            spaceBefore=10,  # рамка рисуется снаружи абзаца: место под неё
            spaceAfter=14,
        ),
        "warning": ParagraphStyle(
            "warning",
            parent=base["BodyText"],
            fontName=FONT_REGULAR,
            fontSize=10,
            leading=14,
            backColor=colors.HexColor("#fee2e2"),
            borderColor=colors.HexColor("#dc2626"),
            borderWidth=1,
            borderPadding=8,
            spaceBefore=12,
            spaceAfter=16,
            leftIndent=5,
            rightIndent=5,
        ),
    }
    return styles


def markup(runs: list[Run], font: str = FONT_REGULAR) -> str:
    """Куски текста → разметка reportlab (``<b>``, ``<font>``), без эмодзи."""
    out = []
    for run in runs:
        name = FONT_MONO if run.code else font
        text = _printable(run.text, name).replace("\n", "<br/>")
        if run.code:
            text = f'<font name="{FONT_MONO}">{text}</font>'
        for on, tag in ((run.bold, "b"), (run.italic, "i"), (run.strike, "strike")):
            if on:
                text = f"<{tag}>{text}</{tag}>"
        out.append(text)
    return "".join(out).strip()


def _printable(text: str, font: str) -> str:
    """Экранирует текст и заменяет знаки, которых нет в шрифте."""
    glyphs = pdfmetrics.getFont(font).face.charToGlyph
    # В моноширинном блоке эмодзи занимает две клетки: держим рамки ровными.
    wide = font == FONT_MONO

    def swap(match: re.Match[str]) -> str:
        char, space = match.groups()
        if char in SYMBOLS:
            glyph, color = SYMBOLS[char]
            return f'<font color="{color}">{glyph}</font>{" " * wide}{space}'
        if ord(char) in glyphs:
            return escape(char) + space
        return "  " + space if wide else ""

    return re.sub("([^\n\ufe0f])\ufe0f?( ?)", swap, text)


def table(block: Block, styles: dict) -> Table:
    """Таблица с переносом в ячейках; заголовок повторяется на каждой странице."""
    font, size = styles["head"].fontName, styles["head"].fontSize
    widths = handbook_markdown.column_widths(
        block.rows,
        TEXT_WIDTH,
        lambda text: pdfmetrics.stringWidth(text, font, size) + 12,
    )
    cells = [
        [Paragraph(markup(cell), styles["cell" if n else "head"]) for cell in row]
        for n, row in enumerate(block.rows)
    ]
    return Table(
        cells,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT",
        spaceBefore=6,
        spaceAfter=12,
        style=[
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e40af")),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [colors.white, colors.HexColor("#f3f4f6")],
            ),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ],
    )


def code(block: Block, styles: dict) -> XPreformatted:
    """Код и рамки из символов: строки не переносятся, длинные — мельче."""
    text = block.runs[0].text
    longest = max(map(len, text.split("\n")))
    size = min(8, (TEXT_WIDTH - 20) / (0.603 * longest))  # 0.602 — клетка DejaVu Mono
    style = ParagraphStyle(
        "code-fit", parent=styles["code"], fontSize=size, leading=size * 1.25
    )
    return XPreformatted(_printable(text, FONT_MONO), style)


def flowables(blocks: list[Block], styles: dict) -> list:
    """Блоки главы → элементы reportlab."""
    out: list = []
    for block in blocks:
        text = markup(block.runs)
        if block.kind == "heading":
            out.append(Paragraph(text, styles[f"h{min(block.level, 4)}"]))
        elif block.kind == "table":
            out.append(table(block, styles))
        elif block.kind == "code":
            out.append(code(block, styles))
        elif block.kind == "note":
            out.append(Paragraph(text, styles["warning"]))
        elif block.kind == "image":
            out.append(
                Image(block.path, width=15 * cm, height=10 * cm, kind="proportional")
            )
            out.append(Paragraph(text, styles["caption"]))
        elif block.level:  # пункт списка или его продолжение
            indent = 15 * (block.level - 1)
            style = ParagraphStyle(
                "item",
                parent=styles["bullet"],
                leftIndent=20 + indent,
                bulletIndent=5 + indent,
            )
            out.append(Paragraph(text, style, bulletText=block.marker or None))
        else:
            out.append(Paragraph(text, styles["body"]))
    return out


def build(lang: str, out_dir: Path) -> Path:
    register_cyrillic_fonts()
    cover = handbook_chapters.COVERS[lang]
    styles = make_styles()
    warning = [Run(cover["warning_label"], bold=True), Run(f"\n\n{cover['warning']}")]
    story = [
        Spacer(1, 3 * cm),
        Paragraph("FOREX", styles["title"]),
        Paragraph(markup([Run(cover["subtitle"])]), styles["subtitle"]),
        Spacer(1, 2 * cm),
        Paragraph(markup([Run(cover["tagline"])]), styles["tagline"]),
        Spacer(1, 4 * cm),
        Paragraph(markup(warning), styles["warning"]),
    ]
    for _, path in handbook_chapters.chapters(lang):
        story.append(PageBreak())
        story += flowables(handbook_markdown.blocks(path), styles)

    out = out_dir / FILES[lang]
    SimpleDocTemplate(
        str(out),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title=cover["title"],
        author="forex-trading project",
        lang=lang,
    ).build(story)
    return out


if __name__ == "__main__":
    sys.exit(handbook_chapters.main(build, "Сборка PDF-учебника"))
