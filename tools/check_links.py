#!/usr/bin/env python3
"""Кросс-локальный чекер внутренних ссылок и якорей по СОБРАННОМУ сайту.

Зачем: `mkdocs build --strict` видит только markdown-ссылки на `.md`. Мимо него
проходят сырой HTML (`<a href="../page.md">` остаётся как есть и даёт 404),
ссылки на папку (`[journal/](journal/)`) и фрагменты `#anchor` — а мы уже ловили
вручную битые русские якоря в EN-страницах (заголовки перевели, а `#якорь`
остался старым). Инструмент парсит готовый `site/` и для каждой внутренней
ссылки проверяет, что на диске есть файл или папка с `index.html`, а если есть
`#fragment` — что на целевой странице реально есть элемент с таким `id`.

Работает по реальному HTML, который сгенерировал MkDocs, поэтому не зависит от
тонкостей slugify (uslugify, кириллица, двойные дефисы) — берём настоящие `id`.

Ссылки, которые собирают внешние файлы `javascripts/*.js`, не видны: их адрес
зависит от страницы, где виджет запущен.

Использование:
    python tools/check_links.py            # требует собранный site/
    python tools/check_links.py --build    # собрать site/ перед проверкой
    python tools/check_links.py --site DIR  # нестандартный каталог сайта

Код возврата 1, если найдены битые ссылки или якоря (для CI).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

REPO = Path(__file__).resolve().parent.parent
SITE = REPO / "site"
# Путь сайта на GitHub Pages (site_url в mkdocs.yml): с него начинаются
# абсолютные ссылки в 404.html, а всё, что вне его, — чужой адрес, то есть 404.
BASE = "/forex-toolkit/"

# <a href="..."> в строках встроенных скриптов: HTMLParser не разбирает теги
# внутри <script>. Адреса с подстановкой (`${url}`, `' + url + '`) пропускаем.
_SCRIPT_HREF = re.compile(r"""<a\s[^>]*?\bhref=(["'])([^"'$\s]+)\1""")


class _Collector(HTMLParser):
    """Собирает из HTML-страницы: id/name (якоря), href ссылок и src картинок."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self._in_script = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._in_script = tag == "script"
        d = dict(attrs)
        if d.get("id"):
            self.ids.add(d["id"])
        # <a name="..."> — устаревший якорь, но MkDocs/расширения могут давать.
        if tag == "a" and d.get("name"):
            self.ids.add(d["name"])
        if tag == "a" and d.get("href"):
            self.hrefs.append(d["href"])
        if tag == "img" and d.get("src"):
            self.hrefs.append(d["src"])

    def handle_endtag(self, tag: str) -> None:
        self._in_script = False

    def handle_data(self, data: str) -> None:
        if self._in_script:
            self.hrefs += [m[1] for m in _SCRIPT_HREF.findall(data)]


def _parse(path: Path) -> _Collector:
    c = _Collector()
    c.feed(path.read_text(encoding="utf-8", errors="replace"))
    return c


def _is_external(href: str) -> bool:
    # Любая схема (https:, mailto:, tel:, javascript: …) или //host.
    return href.startswith("//") or bool(urlsplit(href).scheme)


def check_site(site: Path) -> tuple[int, int, list[str]]:
    """Возвращает (проверено_ссылок, страниц, список_проблем)."""
    pages = {p: _parse(p) for p in sorted(site.rglob("*.html"))}
    problems: list[str] = []
    checked = 0

    for page, parsed in pages.items():
        rel_page = page.relative_to(site)
        for raw in parsed.hrefs:
            href = raw.strip()
            if not href or _is_external(href):
                continue
            checked += 1

            # Разрешаем относительный URL от URL текущей страницы.
            url = urlsplit(urljoin(BASE + rel_page.as_posix(), href))
            path = unquote(url.path)
            target = site / path.removeprefix(BASE)
            if target.is_dir():
                target /= "index.html"
            if not path.startswith(BASE) or not target.is_file():
                problems.append(
                    f"  ❌ {rel_page}  →  {href}\n"
                    f"     страницы нет в собранном сайте: {path}"
                )
                continue

            # У не-HTML (png/py/csv) якоря не наша забота.
            frag = unquote(url.fragment)
            if frag and target in pages and frag not in pages[target].ids:
                problems.append(
                    f"  ❌ {rel_page}  →  {href}\n"
                    f"     якорь #{frag} отсутствует на целевой странице"
                )

    return checked, len(pages), problems


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Чекер внутренних ссылок и якорей по site/"
    )
    ap.add_argument("--site", type=Path, default=SITE)
    ap.add_argument(
        "--build", action="store_true", help="собрать site/ перед проверкой"
    )
    args = ap.parse_args()

    if args.build:
        print("🔨 mkdocs build --strict …")
        r = subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict", "--quiet"],
            cwd=REPO,
        )
        if r.returncode != 0:
            print("❌ build упал — чинить сборку прежде чем проверять ссылки.")
            return r.returncode

    if not args.site.exists():
        print(
            f"❌ Каталог сайта не найден: {args.site}\n"
            f"   Собери его: python tools/check_links.py --build"
        )
        return 1

    checked, pages, problems = check_site(args.site)
    print(f"🔗 Проверено внутренних ссылок: {checked} на {pages} страницах")
    if problems:
        print(f"\n⚠️  Битых ссылок и якорей: {len(problems)}\n")
        print("\n".join(problems))
        print(
            "\nПочини ссылку или заголовок-цель. В сыром HTML и скриптах пиши адрес "
            "готовой страницы (../page/), а не .md: MkDocs его не перепишет. "
            "Якоря берутся из реального HTML (slugify MkDocs), так что проверяй "
            "точное написание #фрагмента."
        )
        return 1
    print("✅ Все внутренние ссылки ведут на существующие страницы и заголовки.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
