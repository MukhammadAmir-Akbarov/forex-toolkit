"""Страница о приватности называет всё, что сайт отправляет наружу.

Повод — страница молчала о запросах курса к чужим сайтам и называла включённые
комментарии выключенными. Тест читает исходники без сети: новый внешний хост или
новое событие счётчика роняют его, пока их не опишут на всех трёх языках.

Запросы самой темы Material (шрифты, api.github.com, unpkg.com) лежат в её сборке,
а не в наших исходниках, поэтому тест их не видит.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "_mkdocs"
PAGES = ("privacy.md", "privacy.en.md", "privacy.uz.md")

# Загрузка с адресом прямо в коде: fetch("https://…"), src="//…", @import url('…').
_LOADED = re.compile(
    r"(?:fetch\(|\bsrc\s*=|@import\s+url\()\s*[\"'`]?(?:https?:)?//([\w.-]+)"
)
_URL = re.compile(r"[\"'`]https?://([\w.-]+)")
_SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script[^>]*>", re.S | re.I)


def hosts(source: str, scripts: list[str]) -> set[str]:
    """Внешние хосты, к которым обращается файл."""
    found = set(_LOADED.findall(source))
    for script in scripts:
        # Адрес могли вынести в переменную: рядом с fetch считаем любой.
        if "fetch(" in script:
            found.update(_URL.findall(script))
    return found


def external_hosts() -> set[str]:
    found: set[str] = set()
    for path in DOCS.rglob("*.js"):
        source = path.read_text(encoding="utf-8")
        found |= hosts(source, [source])
    for path in [*DOCS.rglob("*.md"), *(ROOT / "overrides").rglob("*.html")]:
        source = path.read_text(encoding="utf-8")
        found |= hosts(source, _SCRIPT.findall(source))
    for path in DOCS.rglob("*.css"):
        found |= hosts(path.read_text(encoding="utf-8"), [])
    return found


def counter_events() -> set[str]:
    source = (DOCS / "javascripts" / "analytics.js").read_text(encoding="utf-8")
    block = re.search(r"var ALLOWED = \{(.*?)\};", source, re.S)
    assert block
    return set(re.findall(r"(\w+): true", block.group(1)))


def test_scanner_sees_requests() -> None:
    """Сломанный regex нашёл бы ноль хостов, и проверка страницы стала бы пустой."""
    assert {"open.er-api.com", "api.frankfurter.app", "giscus.app"} <= external_hosts()
    direct = 'fetch("https://new.example/rate")'
    variable = 'var API = "https://new.example/rate"; fetch(API);'
    assert hosts(direct, [direct]) == {"new.example"}
    assert hosts(variable, [variable]) == {"new.example"}


@pytest.mark.parametrize("page", PAGES)
def test_page_names_everything_sent(page: str) -> None:
    text = (DOCS / page).read_text(encoding="utf-8")
    missing = sorted(h for h in external_hosts() | counter_events() if h not in text)
    assert not missing, f"{page}: сайт это отправляет, а страница молчит: {missing}"


def test_every_tracked_event_is_allowed() -> None:
    """Событие не из ALLOWED молча выбрасывается: одиннадцать так и не дошли."""
    sources = [*DOCS.rglob("*.js"), *DOCS.rglob("*.md")]
    used = {
        name
        for path in sources
        for name in re.findall(
            r"fxTrack\(\"([a-z0-9_]+)\"", path.read_text(encoding="utf-8")
        )
    }
    assert used and used <= counter_events()


def test_profit_never_travels_in_the_query_string() -> None:
    """Параметры адреса получает счётчик, а часть после «#» остаётся в браузере."""
    for path in DOCS.rglob("*.js"):
        assert "?amount=" not in path.read_text(encoding="utf-8"), path.name
