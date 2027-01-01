"""MkDocs-хук: у каждого языка своя база поиска.

mkdocs-static-i18n складывает разделы RU, EN и UZ в один search_index.json.
Узбекский читатель по слову «stop» получал вперемешку английские и русские
страницы, а телефон качал базу всех трёх языков (770 KB gzip вместо ~240).

Путь к базе зашит в скрипт темы, настройки для него нет, поэтому хук подставляет
туда язык страницы. Общий файл остаётся: его просит скрипт из старого кэша.
"""

from __future__ import annotations

import json
import re
from functools import cache
from pathlib import Path
from typing import Any
from urllib.parse import unquote

LANGS = ("ru", "en", "uz")
_OLD = '"search/search_index.json"'
_NEW = '"search/"+document.documentElement.lang.slice(0,2)+".json"'


def page_lang(site: Path, location: str) -> str:
    """Язык берём со страницы: русский раздел про Узбекистан лежит в /uz/law-faq/,
    узбекский — в /uz/uz/law-faq/, по адресу их не различить."""
    page = site / unquote(location.split("#", 1)[0]) / "index.html"
    if not page.exists():  # i18n зовёт хук и до сборки остальных языков
        return "ru"
    with page.open(encoding="utf-8") as html:
        found = re.search(r'<html[^>]*\blang="(\w\w)', html.read(2000))
    return found[1] if found and found[1] in LANGS else "ru"


def on_post_build(config: Any, **_: Any) -> None:
    site = Path(config["site_dir"])
    source = site / "search" / "search_index.json"
    if not source.exists():
        return
    index = json.loads(source.read_text("utf-8"))
    lang_of = cache(lambda page: page_lang(site, page))
    langs = [lang_of(doc["location"].split("#", 1)[0]) for doc in index["docs"]]
    for lang in LANGS:
        docs = [
            d for d, found in zip(index["docs"], langs, strict=True) if found == lang
        ]
        text = json.dumps(
            {**index, "docs": docs}, ensure_ascii=False, separators=(",", ":")
        )
        (source.parent / f"{lang}.json").write_text(text, "utf-8")

    bundles = list((site / "assets" / "javascripts").glob("bundle.*.min.js"))
    for bundle in bundles:
        bundle.write_text(bundle.read_text("utf-8").replace(_OLD, _NEW), "utf-8")
    if not any(_NEW in b.read_text("utf-8") for b in bundles):
        raise RuntimeError(
            "Тема загружает базу поиска по-другому: поправь hooks/search_by_language.py"
        )
