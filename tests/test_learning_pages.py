"""Страницы учёбы: серия дней, число карточек, перевод меню, события статистики.

Всё это ломалось тихо: сборка зелёная, а читатель из Ташкента ночью терял серию,
видел «105 карточек» вместо 104 и русские пункты в английском меню.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "_mkdocs"
LOCALES = ("", ".en", ".uz")

# 01:30 ночи 11 марта в Ташкенте — по UTC это ещё 10 марта.
NIGHT = "2026-03-10T20:30:00Z"


def streak(source: str, names: str, call: str, last_day: str) -> int:
    """Считает серию кодом страницы в Ташкенте ночью 11 марта."""
    match = re.search(names, source, re.S)
    assert match, "не нашёл функции серии"
    script = (
        f"const Real = Date; const now = new Real({NIGHT!r}).getTime();"
        "globalThis.Date = class extends Real {"
        " constructor(...a) { a.length ? super(...a) : super(now); } };"
        "const store = {'ftk-flash-streak': '5', 'ftk-progress-streak': '5',"
        f" 'ftk-flash-lastday': {last_day!r}, 'ftk-progress-lastday': {last_day!r}}};"
        "const localStorage = {getItem: (key) => store[key] ?? null};"
        "const read = localStorage.getItem;"
        "const KEY_LASTDAY = 'ftk-flash-lastday', KEY_STREAK = 'ftk-flash-streak';"
        f"{match[0]}\nconsole.log(JSON.stringify({call}));"
    )
    done = subprocess.run(
        ["node", "-e", script],
        capture_output=True,
        text=True,
        timeout=60,
        env={**os.environ, "TZ": "Asia/Tashkent"},
    )
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


CARDS = r"  function localDay.*?(?=  function touchStreak)"
PROGRESS = r"function ftkGet\(.*?(?=function ftkMarkDay)"
SOURCES = {
    **{f"tools/flashcards{x}.md": (CARDS, "getStreak().streak") for x in LOCALES},
    **{f"extras/progress{x}.md": (PROGRESS, "ftkGetStreak()") for x in LOCALES},
}


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
@pytest.mark.parametrize("path", SOURCES)
def test_streak_counts_local_days_and_drops_a_broken_one(path: str) -> None:
    source = (DOCS / path).read_text(encoding="utf-8")
    assert streak(source, *SOURCES[path], "2026-03-11") == 5  # сегодня
    assert streak(source, *SOURCES[path], "2026-03-10") == 5  # вчера
    assert streak(source, *SOURCES[path], "2026-03-09") == 0  # прервалась


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_reminder_does_not_praise_a_broken_streak() -> None:
    source = (DOCS / "javascripts/reminders.js").read_text(encoding="utf-8")
    parts = r"  function day\(.*?(?=  function store)"
    assert streak(source, parts, "liveStreak()", "2026-03-10") == 5
    assert streak(source, parts, "liveStreak()", "2026-03-09") == 0


@pytest.mark.parametrize("suffix", LOCALES)
def test_pages_promise_as_many_cards_as_there_are(suffix: str) -> None:
    page = (DOCS / f"tools/flashcards{suffix}.md").read_text(encoding="utf-8")
    quiz = (DOCS / f"tools/quiz{suffix}.md").read_text(encoding="utf-8")
    count = len(re.findall(r'^\s*\{front:"', page, re.M))

    shown = re.findall(
        r"\b(\d{2,3})(?=/\d+ |</span>|</div>|\)</option>| карточ| forex| ta kar)", page
    )
    linked = re.search(r"\(flashcards\.md\)[^\n]*?(\d+)", quiz)
    assert len(shown) >= 5
    assert {int(number) for number in shown} == {count}
    assert linked and int(linked[1]) == count


@pytest.mark.parametrize("locale", ["en", "uz"])
def test_menu_has_no_untranslated_items(locale: str) -> None:
    """Пункт без перевода молча остаётся русским в чужом меню."""
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    block = config[config.index(f"- locale: {locale}") :]
    block = block[block.index("nav_translations:") :]
    block = re.split(r"\n(?! {12}|\n)", block)[0]
    keys = re.findall(r'^ {12}"(.+?)": "', block, re.M)
    translated = set(keys)
    # Повтор ключа YAML не замечает: побеждает последний перевод.
    assert len(keys) == len(translated), f"{locale}: ключ перевода записан дважды"

    nav = config[config.index("\nnav:\n") :].split("\n", 2)[2]
    nav = re.split(r"\n(?=\S)", nav)[0]
    titles = {t for t in re.findall(r'^\s*- "?(.+?)"?:', nav, re.M)}
    russian = {t for t in titles if re.search("[а-яё]", t, re.I)}
    assert len(russian) > 50
    assert russian <= translated, russian - translated


def test_every_tracked_event_is_allowed() -> None:
    """Событие вне списка разрешённых analytics.js молча отбрасывает."""
    source = (DOCS / "javascripts/analytics.js").read_text(encoding="utf-8")
    allowed = set(re.findall(r"^    (\w+): true", source, re.M))
    sent = {
        event
        for script in (DOCS / "javascripts").rglob("*.js")
        for event in re.findall(r'fxTrack\("(\w+)"', script.read_text(encoding="utf-8"))
    }
    assert sent and sent <= allowed, sent - allowed
