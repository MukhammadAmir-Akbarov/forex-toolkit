"""MkDocs-хук: у каждого языка своя база поиска.

mkdocs-static-i18n собирает языки по очереди и в самом конце складывает их в один
search_index.json. Узбекский читатель по слову «stop» получал вперемешку
английские и русские страницы, а телефон качал базу всех трёх языков (770 KB gzip
вместо ~240).

Хук срабатывает после каждого языка, пока в search_index.json только он, и
откладывает копию. Путь к базе зашит в скрипт темы, настройки для него нет,
поэтому туда подставляется язык страницы. Общий файл остаётся: его просит скрипт
из старого кэша.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

_OLD = '"search/search_index.json"'
_NEW = '"search/"+document.documentElement.lang.slice(0,2)+".json"'


def on_post_build(config: Any, **_: Any) -> None:
    site = Path(config["site_dir"])
    source = site / "search" / "search_index.json"
    if not source.exists():
        return
    shutil.copyfile(source, source.with_name(f"{config['theme']['language'][:2]}.json"))

    bundles = list((site / "assets" / "javascripts").glob("bundle.*.min.js"))
    for bundle in bundles:
        bundle.write_text(bundle.read_text("utf-8").replace(_OLD, _NEW), "utf-8")
    if not any(_NEW in b.read_text("utf-8") for b in bundles):
        raise RuntimeError(
            "Тема загружает базу поиска по-другому: поправь hooks/search_by_language.py"
        )
