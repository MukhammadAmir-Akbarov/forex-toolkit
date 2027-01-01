#!/usr/bin/env python3
"""
Сборка глав из _mkdocs/ в EPUB для чтения с телефона: те же главы, что в PDF.

Запуск (нужны зависимости .[dev]):
  .venv/bin/python tools/build_epub.py --lang ru|en|uz|all [--out-dir ПАПКА]

Создаёт: forex-handbook.epub, forex-handbook-en.epub, forex-handbook-uz.epub.

EPUB — это zip с XHTML внутри, поэтому хватает стандартного ``zipfile``: pandoc
на раннерах GitHub не установлен (проверено 2027-01-01, ubuntu-24.04 и 26.04).
"""

from __future__ import annotations

import datetime as dt
import io
import sys
import uuid
import zipfile
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

try:
    import handbook_chapters
    import handbook_markdown
except ModuleNotFoundError:  # запуск не из каталога tools/
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import handbook_chapters
    import handbook_markdown

from handbook_markdown import Block, Run, plain

FILES = {
    "ru": "forex-handbook.epub",
    "en": "forex-handbook-en.epub",
    "uz": "forex-handbook-uz.epub",
}
CONTENTS = {"ru": "Оглавление", "en": "Contents", "uz": "Mundarija"}
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".xhtml": "application/xhtml+xml"}
MIME |= {".css": "text/css", ".ncx": "application/x-dtbncx+xml"}

CSS = """
body { line-height: 1.5; }
h1, h2, h3, h4 { line-height: 1.25; text-align: left; }
img { max-width: 100%; height: auto; }
figure { margin: 1em 0; text-align: center; }
figcaption { font-size: .8em; }
table { border-collapse: collapse; width: 100%; font-size: .8em; margin: 1em 0; }
th, td { border: 1px solid #999; padding: .3em; text-align: left; }
/* Читалка листает страницами: всё, что шире экрана, просто обрезается. */
body { overflow-wrap: anywhere; }
/* Слова рвём посередине, только когда иначе не влезть: столбцов много или
   шрифт крупный. */
th, td { overflow-wrap: break-word; hyphens: auto; -webkit-hyphens: auto; }
.wide th, .wide td { overflow-wrap: anywhere; }
@media (max-width: 19em) { th, td { overflow-wrap: anywhere; } }
th { background: #e5e7eb; color: #111; }
pre { white-space: pre-wrap; line-height: 1.3; margin: 1em 0; }
.note { border-left: .25em solid #dc2626; margin: 1em 0; padding: .2em .8em; }
.item { margin: .3em 0; text-indent: -1.2em; }
"""


def inline(runs: list[Run]) -> str:
    """Куски текста → строчная разметка XHTML."""
    out = []
    for run in runs:
        text = escape(run.text).replace("\n", "<br/>")
        for on, tag in (
            (run.code, "code"),
            (run.bold, "strong"),
            (run.italic, "em"),
            (run.strike, "s"),
        ):
            if on:
                text = f"<{tag}>{text}</{tag}>"
        out.append(text)
    return "".join(out)


def table(rows: list[list[list[Run]]]) -> str:
    def line(tag: str, row: list[list[Run]]) -> str:
        cells = "".join(f"<{tag}>{inline(cell)}</{tag}>" for cell in row)
        return f"<tr>{cells}</tr>"

    body = "".join(line("td", row) for row in rows[1:])
    wide = ' class="wide"' if len(rows[0]) > 6 else ""
    return f"<table{wide}><thead>{line('th', rows[0])}</thead><tbody>{body}</tbody></table>"


def xhtml(blocks: list[Block], images: dict[Path, str]) -> tuple[str, list]:
    """Блоки главы → XHTML и её разделы ``(якорь, название)`` для оглавления.

    Новые картинки дописываются в ``images``: путь на диске → имя внутри книги.
    """
    out: list[str] = []
    sections: list[tuple[str, str]] = []
    for number, block in enumerate(blocks):
        text = inline(block.runs)
        if block.kind == "heading":
            level = min(block.level, 6)
            out.append(f'<h{level} id="h{number}">{text}</h{level}>')
            if block.level == 2:
                sections.append((f"h{number}", plain(block.runs)))
        elif block.kind == "table":
            out.append(table(block.rows))
        elif block.kind == "image":
            name = f"img{len(images):02d}-{block.path.name}"
            name = images.setdefault(block.path, name)
            alt = escape(plain(block.runs))
            out.append(
                f'<figure><img src="{name}" alt="{alt}"/>'
                f"<figcaption>{text}</figcaption></figure>"
            )
        elif block.kind == "code":
            code = block.runs[0].text
            # Рамки из символов рассыпаются при переносе, поэтому их пишем мельче.
            # Знак моноширинного шрифта — 0.6em, на экране телефона около 20em.
            framed = set(code) & set("│─")
            longest = max(map(len, code.split("\n")))
            size = min(0.85, 20 / (0.6 * longest)) if framed else 0.85
            out.append(f'<pre style="font-size:{size:.2f}em">{escape(code)}</pre>')
        elif block.kind == "note":
            out.append(f'<div class="note"><p>{text}</p></div>')
        elif block.level:  # пункт списка или его продолжение
            shift = f"margin-left:{1.2 * block.level:.1f}em"
            marker = f"{block.marker} " if block.marker else ""
            kind = "item" if marker else "more"
            out.append(f'<p class="{kind}" style="{shift}">{marker}{text}</p>')
        else:
            out.append(f"<p>{text}</p>")
    return "\n".join(out), sections


def page(lang: str, title: str, body: str) -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" '
        'xmlns:epub="http://www.idpf.org/2007/ops" '
        f'lang="{lang}" xml:lang="{lang}"><head><title>{escape(title)}</title>'
        '<link rel="stylesheet" type="text/css" href="book.css"/></head>\n'
        f"<body>\n{body}\n</body></html>\n"
    )


def cover_image(cover: dict[str, str]) -> bytes:
    """Обложка PNG. Шрифт с кириллицей лежит в matplotlib — он уже в зависимостях."""
    import matplotlib.font_manager as fm

    font = fm.findfont(fm.FontProperties(family="DejaVu Sans", weight="bold"))
    image = Image.new("RGB", (1200, 1800), "#1e40af")
    draw = ImageDraw.Draw(image)
    lines = [("FOREX", 190, 560, "#ffffff"), (cover["tagline"], 40, 1400, "#bfdbfe")]
    words = cover["subtitle"].split()
    half = (len(words) + 1) // 2
    subtitle = f"{' '.join(words[:half])}\n{' '.join(words[half:])}"
    for text, size, top, color in (*lines, (subtitle, 62, 900, "#ffffff")):
        face = ImageFont.truetype(font, size)
        # Длинный перевод не должен вылезти за край.
        while draw.multiline_textbbox((0, 0), text, face)[2] > 1040:
            size -= 2
            face = ImageFont.truetype(font, size)
        draw.multiline_text(
            (600, top), text, color, face, anchor="ma", align="center", spacing=24
        )
    out = io.BytesIO()
    image.save(out, "PNG", optimize=True)
    return out.getvalue()


def table_of_contents(lang: str, chapters: list) -> tuple[str, str]:
    """Оглавление дважды: nav для EPUB 3 и ncx для старых читалок."""
    nav, ncx, order = [], [], 0
    for name, title, sections in chapters:
        links = [(name, title), *((f"{name}#{a}", text) for a, text in sections)]
        nav_links = [f'<a href="{href}">{escape(text)}</a>' for href, text in links]
        points = []
        for href, text in links:
            order += 1
            points.append(
                f'<navPoint id="p{order}" playOrder="{order}"><navLabel><text>'
                f'{escape(text)}</text></navLabel><content src="{href}"/>'
            )
        inner = "".join(f"<li>{link}</li>" for link in nav_links[1:])
        nav.append(f"<li>{nav_links[0]}{f'<ol>{inner}</ol>' if inner else ''}</li>")
        ncx.append(
            points[0] + "".join(f"{p}</navPoint>" for p in points[1:]) + "</navPoint>"
        )
    title = CONTENTS[lang]
    body = f'<nav epub:type="toc"><h1>{title}</h1><ol>{"".join(nav)}</ol></nav>'
    return page(lang, title, body), "".join(ncx)


def build(lang: str, out_dir: Path) -> Path:
    cover = handbook_chapters.COVERS[lang]
    title = f"{cover['title']}. {cover['subtitle']}"
    images: dict[Path, str] = {}
    files: dict[str, str | bytes] = {"book.css": CSS, "cover.png": cover_image(cover)}
    warning = [Run(cover["warning_label"], bold=True), Run(f"\n{cover['warning']}")]
    files["cover.xhtml"] = page(
        lang,
        title,
        f'<figure><img src="cover.png" alt="{escape(title)}"/></figure>\n'
        f'<div class="note"><p>{inline(warning)}</p></div>',
    )
    chapters = []
    for number, (name, path) in enumerate(handbook_chapters.chapters(lang), 1):
        body, sections = xhtml(handbook_markdown.blocks(path), images)
        files[f"ch{number:02d}.xhtml"] = page(lang, name, body)
        chapters.append((f"ch{number:02d}.xhtml", name, sections))
    files["nav.xhtml"], points = table_of_contents(lang, chapters)
    files |= {name: path.read_bytes() for path, name in images.items()}

    book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, FILES[lang])}"
    files["toc.ncx"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        f'<head><meta name="dtb:uid" content="{book_id}"/></head>'
        f"<docTitle><text>{escape(title)}</text></docTitle>"
        f"<navMap>{points}</navMap></ncx>\n"
    )
    special = {
        "nav.xhtml": ' properties="nav"',
        "cover.png": ' properties="cover-image"',
    }
    manifest = "".join(
        f'<item id="{Path(name).stem}-{Path(name).suffix[1:]}" href="{name}" '
        f'media-type="{MIME[Path(name).suffix]}"{special.get(name, "")}/>\n'
        for name in files
    )
    spine = ["cover", "nav", *(Path(name).stem for name, _, _ in chapters)]
    now = dt.datetime.now(dt.timezone.utc)
    files["book.opf"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
        f'unique-identifier="id" xml:lang="{lang}">\n'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'<dc:identifier id="id">{book_id}</dc:identifier>\n'
        f"<dc:title>{escape(title)}</dc:title>\n<dc:language>{lang}</dc:language>\n"
        "<dc:creator>forex-trading project</dc:creator>\n"
        f'<meta property="dcterms:modified">{now:%Y-%m-%dT%H:%M:%SZ}</meta>\n'
        '<meta name="cover" content="cover-png"/>\n</metadata>\n'
        f'<manifest>\n{manifest}</manifest>\n<spine toc="toc-ncx">\n'
        + "".join(f'<itemref idref="{name}-xhtml"/>\n' for name in spine)
        + "</spine>\n</package>\n"
    )

    out = out_dir / FILES[lang]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as book:
        # mimetype обязан быть первым и несжатым: по нему читалка узнаёт EPUB.
        book.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        book.writestr(
            "META-INF/container.xml",
            '<?xml version="1.0"?>\n<container version="1.0" '
            'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
            '<rootfile full-path="EPUB/book.opf" '
            'media-type="application/oebps-package+xml"/></rootfiles></container>\n',
        )
        for name, data in files.items():
            book.writestr(f"EPUB/{name}", data)
    return out


if __name__ == "__main__":
    sys.exit(handbook_chapters.main(build, "Сборка EPUB-учебника"))
