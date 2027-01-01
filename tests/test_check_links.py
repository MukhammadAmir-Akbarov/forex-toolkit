"""Чекер внутренних ссылок: битая страница, битый якорь и адреса сайта.

Сайт в тестах — несколько файлов во временной папке, mkdocs не запускается.
"""

from __future__ import annotations

from pathlib import Path

import check_links
import pytest


def _site(tmp_path: Path, body: str) -> Path:
    """Мини-сайт: страница tools/quiz/ с ``body`` и несколько целей для ссылок."""
    for rel, html in {
        "tools/quiz/index.html": body,
        "tools/flashcards/index.html": '<h2 id="колода">x</h2>',
        "КАК-ПОЛЬЗОВАТЬСЯ/index.html": "<p>x</p>",
        "index.html": "<p>x</p>",
        "data/prices.csv": "a,b",
        "empty/readme.txt": "папка без index.html",
    }.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
    return tmp_path


@pytest.mark.parametrize(
    "href",
    [
        "../flashcards/",
        "../flashcards/?queue=1",
        "../flashcards/index.html",
        "../flashcards/#колода",
        "../flashcards/#%D0%BA%D0%BE%D0%BB%D0%BE%D0%B4%D0%B0",
        "../../%D0%9A%D0%90%D0%9A-%D0%9F%D0%9E%D0%9B%D0%AC%D0%97%D0%9E%D0%92%D0%90%D0%A2%D0%AC%D0%A1%D0%AF/",
        "/forex-toolkit/tools/flashcards/",
        "../../data/prices.csv",
        "../..",
        "#",
        "https://example.com/missing/",
        "mailto:a@example.com",
        "javascript:void(0)",
    ],
)
def test_good_links_pass(tmp_path: Path, href: str) -> None:
    site = _site(tmp_path, f'<a href="{href}">x</a>')
    assert check_links.check_site(site)[2] == []


@pytest.mark.parametrize(
    ("body", "reason"),
    [
        ('<a href="flashcards.md">x</a>', "страницы нет"),
        ('<a href="journal/">x</a>', "страницы нет"),
        ('<a href="../../empty/">x</a>', "страницы нет"),  # папка без index.html
        ('<a href="/tools/flashcards/">x</a>', "страницы нет"),  # без префикса сайта
        ('<a href="../flashcards/#нет">x</a>', "якорь #нет"),
        # Блок результата квиза: ссылка лежит в строке внутри <script>.
        ('<script>r.innerHTML = `<a href="flashcards.md">x</a>`;</script>', "страницы"),
    ],
)
def test_broken_links_are_reported(tmp_path: Path, body: str, reason: str) -> None:
    problems = check_links.check_site(_site(tmp_path, body))[2]
    assert len(problems) == 1
    assert reason in problems[0]


def test_computed_script_links_are_skipped(tmp_path: Path) -> None:
    body = """<script>
      a = `<a href="${url}">x</a><a href="../${slug}/">x</a>`;
      b = '<a href="' + url + '">x</a>';
    </script>"""
    assert check_links.check_site(_site(tmp_path, body))[2] == []


def test_missing_picture_is_reported(tmp_path: Path) -> None:
    """Картинка без файла: так узбекская кириллица чуть не осталась без графиков."""
    site = _site(tmp_path, '<img src="../../images/chart.uz.png">')
    assert len(check_links.check_site(site)[2]) == 1
