#!/usr/bin/env python3
"""Разбор глав учебника: markdown → плоский список блоков для книги.

Общий для ``build_pdf.py``, ``build_docx.py`` и ``build_epub.py``. Сам markdown
разбирает та же библиотека, что собирает сайт (Python-Markdown, приходит с
mkdocs), здесь её HTML раскладывается на блоки: заголовок, абзац, пункт списка,
плашка, код, таблица, картинка. Виджеты, квизы и скрипты в книгу не попадают.

Нужны зависимости ``.[dev,docs]``.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import NamedTuple

import markdown
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

EXTENSIONS = [
    "admonition",
    "attr_list",
    "md_in_html",
    "nl2br",  # строки «🚩 …» подряд — это строки, а не один абзац
    "sane_lists",
    "tables",
    "pymdownx.details",
    "pymdownx.superfences",
    "pymdownx.tabbed",
    "pymdownx.tilde",
]
# «~10 пунктов» — это «примерно», а не нижний индекс.
EXTENSION_CONFIGS = {"pymdownx.tilde": {"subscript": False}}

# На бумаге бесполезны: виджеты, формы, встроенные данные квизов.
SKIP = {"script", "style", "template", "iframe", "svg", "canvas", "hr"}
SKIP |= {"form", "input", "button", "select", "textarea", "label"}
CONTAINERS = {"p", "div", "section", "figure", "details"}
STYLES = {"strong": "bold", "b": "bold", "em": "italic", "i": "italic"}
STYLES |= {"code": "code", "del": "strike"}

QUOTE = re.compile(r"\s*> ?")
# Список, таблица, цитата: то, что в главах идёт сразу за строкой абзаца.
STARTS = (re.compile(r"(?:[-*+]|\d+\.) "), re.compile(r"\|"), QUOTE)


class Run(NamedTuple):
    """Кусок текста с одним начертанием. ``\\n`` внутри — перенос строки."""

    text: str = ""
    bold: bool = False
    italic: bool = False
    code: bool = False
    strike: bool = False


class Block(NamedTuple):
    """Один блок книги. ``kind``: heading, text, item, note, code, table, image."""

    kind: str
    runs: list[Run] = []
    level: int = 0  # уровень заголовка либо вложенность списка
    marker: str = ""  # «•», «1.», «☐» — только у item
    rows: list[list[list[Run]]] = []  # первая строка — заголовок таблицы
    path: Path | None = None


def plain(runs: list[Run]) -> str:
    return "".join(run.text for run in runs)


def blocks(path: Path) -> list[Block]:
    """Блоки главы из файла; картинки ищутся относительно него.

    У перевода ``page.uz.md`` свои картинки ``x.uz.png``, если они есть. Сайт
    подставляет их так же (mkdocs-static-i18n).
    """
    found = parse(path.read_text(encoding="utf-8"), path.parent)
    lang = Path(path.stem).suffix  # "", ".en" или ".uz"

    def localized(block: Block) -> Block:
        own = block.path and block.path.with_suffix(lang + block.path.suffix)
        return block._replace(path=own) if own and own.exists() else block

    return [localized(block) for block in found]


def parse(text: str, base: Path) -> list[Block]:
    html = markdown.markdown(
        _as_python_markdown(text),
        extensions=EXTENSIONS,
        extension_configs=EXTENSION_CONFIGS,
    )
    return [
        block
        for block in _walk(BeautifulSoup(html, "html.parser"), base)
        # «← К главному гайду · Психология →» — навигация сайта, в книге лишняя
        if not (block.kind == "text" and plain(block.runs).startswith("←"))
    ]


def _as_python_markdown(text: str) -> str:
    """Приводит текст глав к диалекту Python-Markdown.

    Главы написаны как для GitHub: список идёт сразу за абзацем, вложенность —
    2–3 пробела. Python-Markdown без пустой строки и четырёх пробелов склеивает
    такой список в сплошной абзац.
    """
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out: list[str] = []
    fence = False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        elif not fence:
            # ponytail: один уровень вложенности, глубже в главах не бывает
            line = re.sub(r"^ {2,3}(?=\S)", "    ", line)
            before = out[-1] if out else ""
            quoted = QUOTE.match(before) and QUOTE.match(line)
            pair = [QUOTE.sub("", x, count=1) if quoted else x for x in (before, line)]
            if _needs_gap(*pair):
                out.append(">" if quoted else "")
        out.append(line)
    return "\n".join(out)


def _needs_gap(before: str, line: str) -> bool:
    if not before.strip() or before.startswith(" "):
        return False
    return any(start.match(line) and not start.match(before) for start in STARTS)


def _walk(node: Tag, base: Path, depth: int = 0) -> Iterator[Block]:
    """Блоки внутри тега; строчные теги подряд собираются в один абзац."""
    inline: list[Run] = []
    for child in [*node.children, None]:
        found = None if child is None else _block(child, base, depth)
        if child is not None and found is None:
            inline += _runs(child)
            continue
        runs = _tidy(inline)
        inline = []
        if runs:
            yield Block("text", runs, level=depth)
        yield from found or ()


def _block(node, base: Path, depth: int) -> Iterator[Block] | list[Block] | None:
    """Блоки одного тега или ``None``, если тег строчный."""
    name = getattr(node, "name", None)
    if name is None:
        return None
    classes = node.get("class") or []
    if name in SKIP:
        return []
    if re.fullmatch(r"h[1-6]", name):
        return [Block("heading", _tidy(_runs(node)), level=int(name[1]))]
    if name == "pre":
        return [Block("code", [Run(node.get_text().strip("\n"))], level=depth)]
    if name == "table":
        rows = [
            [_tidy(_runs(cell)) for cell in row.find_all(["th", "td"])]
            for row in node.find_all("tr")
        ]
        return [Block("table", rows=rows)]
    if name == "img":
        alt = _tidy([Run(node.get("alt", ""))])
        return [Block("image", alt, path=(base / node["src"]).resolve())]
    if name in ("ul", "ol"):
        return _items(node, base, depth)
    if name == "blockquote" or name == "details" or "admonition" in classes:
        return _note(node, base)
    return _walk(node, base, depth) if name in CONTAINERS else None


def _items(node: Tag, base: Path, depth: int) -> Iterator[Block]:
    """Пункты списка: маркер получает первый абзац, остальное идёт с отступом."""
    for number, li in enumerate(
        node.find_all("li", recursive=False), int(node.get("start", 1))
    ):
        marker = f"{number}." if node.name == "ol" else "•"
        for block in _walk(li, base, depth + 1):
            if marker and block.kind == "text":
                task = re.match(r"\[([ xX])\] ", block.runs[0].text)
                runs = block.runs
                if task:
                    marker = "☐" if task[1] == " " else "☑"
                    runs = [runs[0]._replace(text=runs[0].text[4:]), *runs[1:]]
                block = block._replace(kind="item", marker=marker, runs=runs)
                marker = ""
            yield block


def _note(node: Tag, base: Path) -> list[Block]:
    """Цитата или ``!!!`` — одна плашка, абзацы внутри через перенос строки."""
    title = node.find(["p", "summary"], class_="admonition-title") or node.summary
    if title:
        title = _tidy(_runs(title.extract(), Run(bold=True)))
        if plain(title).startswith("🌐"):  # «язык переключается вверху страницы»
            return []
    runs: list[Run] = title or []
    for block in _walk(node, base):
        if runs:
            runs = [*runs, Run("\n")]
        if block.marker:
            runs = [*runs, Run(f"{block.marker} ")]
        runs = [*runs, *block.runs]
    return [Block("note", runs)] if runs else []


def _runs(node, style: Run = Run()) -> list[Run]:
    if isinstance(node, NavigableString):
        if isinstance(node, Comment):
            return []
        return [style._replace(text=re.sub(r"[ \t\n]+", " ", node))]
    if node.name in SKIP:
        return []
    if node.name == "br":
        return [Run("\n")]
    if node.name in STYLES:
        style = style._replace(**{STYLES[node.name]: True})
    return [run for child in node.children for run in _runs(child, style)]


def _tidy(runs: list[Run]) -> list[Run]:
    """Убирает пробелы по краям абзаца и после переноса строки."""
    out: list[Run] = []
    for run in runs:
        if not out or out[-1].text.endswith("\n"):
            run = run._replace(text=run.text.lstrip(" \n"))
        if run.text:
            out.append(run)
    while out and not out[-1].text.strip():
        out.pop()
    if out:
        out[-1] = out[-1]._replace(text=out[-1].text.rstrip())
    return out


def column_widths(
    rows: list[list[list[Run]]], total: float, measure: Callable[[str], float]
) -> list[float]:
    """Ширины колонок таблицы: не шире ``total`` и по возможности без разрыва слов."""
    columns = [[plain(cell) for cell in column] for column in zip(*rows, strict=True)]
    want = [max(measure(text) for text in column) for column in columns]
    if sum(want) <= total:
        return want
    need = [
        max(measure(word) for text in column for word in text.split() or [""])
        for column in columns
    ]
    spare = total - sum(need)
    if spare <= 0:
        return [width * total / sum(need) for width in need]
    extra = [w - n for w, n in zip(want, need, strict=True)]
    return [n + spare * part / sum(extra) for n, part in zip(need, extra, strict=True)]
