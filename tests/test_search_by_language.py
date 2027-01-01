"""Поиск ищет только на языке страницы (hooks/search_by_language.py).

Настоящую сборку и сам поиск проверяет tests_e2e/test_mobile_layout.py.
"""

from __future__ import annotations

import runpy
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "search_by_language.py"
on_post_build = runpy.run_path(str(HOOK))["on_post_build"]


def _site(tmp_path, script):
    bundle = tmp_path / "assets" / "javascripts" / "bundle.1.min.js"
    bundle.parent.mkdir(parents=True)
    bundle.write_text(script, encoding="utf-8")
    (tmp_path / "search").mkdir()
    (tmp_path / "search" / "search_index.json").write_text("{}", encoding="utf-8")
    return bundle


def _build(site, language):
    on_post_build({"site_dir": str(site), "theme": {"language": language}})


def test_each_language_gets_its_own_index(tmp_path):
    """i18n собирает языки по очереди: в общем файле каждый раз только один."""
    bundle = _site(tmp_path, 'x(new URL("search/search_index.json",b))')
    for language in ("ru", "en", "uz"):
        (tmp_path / "search" / "search_index.json").write_text(language, "utf-8")
        _build(tmp_path, language)
    for language in ("ru", "en", "uz"):
        index = tmp_path / "search" / f"{language}.json"
        assert index.read_text("utf-8") == language
    assert "search_index.json" not in bundle.read_text("utf-8")


def test_build_fails_when_the_theme_changes_the_loader(tmp_path):
    _site(tmp_path, "x(loadIndexSomeOtherWay())")
    with pytest.raises(RuntimeError, match="search_by_language"):
        _build(tmp_path, "ru")
