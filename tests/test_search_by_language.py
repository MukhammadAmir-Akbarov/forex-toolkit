"""Поиск ищет только на языке страницы (hooks/search_by_language.py)."""

from __future__ import annotations

import json
import runpy
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "search_by_language.py"
on_post_build = runpy.run_path(str(HOOK))["on_post_build"]


def _site(tmp_path, script):
    (tmp_path / "search").mkdir()
    js = tmp_path / "assets" / "javascripts"
    js.mkdir(parents=True)
    (js / "bundle.1.min.js").write_text(script, encoding="utf-8")
    places = {"": "ru", "uz/law-faq/": "ru", "uz/uz/law-faq/": "uz", "en/": "en"}
    for place, lang in places.items():
        (tmp_path / place).mkdir(parents=True, exist_ok=True)
        (tmp_path / place / "index.html").write_text(
            f'<!doctype html>\n<html lang="{lang}" class="no-js">', encoding="utf-8"
        )
    docs = [{"location": p} for p in (*places, "uz/law-faq/#a")]
    index = {"config": {"lang": ["ru"]}, "docs": docs}
    index_file = tmp_path / "search" / "search_index.json"
    index_file.write_text(json.dumps(index), encoding="utf-8")
    return js / "bundle.1.min.js"


def test_each_language_gets_its_own_index(tmp_path):
    bundle = _site(tmp_path, 'x(new URL("search/search_index.json",b))')
    for _ in range(2):  # i18n зовёт хук на каждый язык
        on_post_build({"site_dir": str(tmp_path)})
    found = {
        lang: json.loads((tmp_path / "search" / f"{lang}.json").read_text("utf-8"))
        for lang in ("ru", "en", "uz")
    }
    assert {k: [d["location"] for d in v["docs"]] for k, v in found.items()} == {
        # /uz/law-faq/ — русская страница раздела «Узбекистан».
        "ru": ["", "uz/law-faq/", "uz/law-faq/#a"],
        "en": ["en/"],
        "uz": ["uz/uz/law-faq/"],
    }
    assert "search_index.json" not in bundle.read_text("utf-8")


def test_build_fails_when_the_theme_changes_the_loader(tmp_path):
    _site(tmp_path, "x(loadIndexSomeOtherWay())")
    with pytest.raises(RuntimeError, match="search_by_language"):
        on_post_build({"site_dir": str(tmp_path)})
