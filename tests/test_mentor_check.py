"""«Проверь наставника»: какие признаки решают в одиночку, а какие нет.

Оценка (``window.__fxMentorAssess`` в mentor-check.js) выполняется в
Node-песочнице. Отметки, перезагрузка и карточка проверяются в браузере.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
WIDGETS = ROOT / "_mkdocs" / "javascripts" / "widgets"
SANDBOX = ROOT / "tests" / "widget_sandbox.mjs"
WIDGET = WIDGETS / "mentor-check.js"

needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="нет node")


def _assess(*flags: str) -> dict:
    done = subprocess.run(
        ["node", str(SANDBOX), str(WIDGET), "__fxMentorAssess", "-"],
        input=json.dumps([list(flags)]),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert done.returncode == 0, done.stderr
    payload = json.loads(done.stdout)
    assert "error" not in payload, payload["error"]
    return payload["result"]


@needs_node
@pytest.mark.parametrize(
    "flag", ["guarantee", "manage", "card", "payout", "registry", "complaints"]
)
def test_each_decisive_flag_alone_says_do_not_pay(flag: str) -> None:
    """Эти шесть признаков подтвердил владелец проекта."""
    assert _assess(flag)["level"] == "stop"


@needs_node
@pytest.mark.parametrize("flag", ["referral", "deposit", "rush", "showoff", "nodemo"])
def test_other_flags_alone_say_check_first(flag: str) -> None:
    assert _assess(flag)["level"] == "check"


@needs_node
def test_weaker_flags_add_up() -> None:
    assert _assess()["level"] == "none"
    assert _assess("rush", "showoff")["level"] == "check"
    assert _assess("referral", "rush")["level"] == "stop"
    assert _assess("rush", "showoff", "nodemo") == {
        "count": 3,
        "score": 3,
        "level": "stop",
    }


def test_answers_and_names_are_not_collected() -> None:
    """Обещание на странице: ответы не сохраняются, имени не спрашиваем."""
    source = WIDGET.read_text(encoding="utf-8")
    for banned in ("localStorage", "sessionStorage", "fxTrack", 'type="text"'):
        assert banned not in source, f"виджет использует {banned}"


@pytest.mark.parametrize("widget", ["dashboard", "mentor-check"])
def test_share_card_loads_where_it_is_used(widget: str) -> None:
    """Без _share-card.js кнопка «Поделиться» молча не сработает."""
    pages = [
        page
        for page in (ROOT / "_mkdocs").rglob("*.md")
        if re.search(rf"^widgets: \[.*\b{widget}\b.*\]", page.read_text("utf-8"), re.M)
    ]
    assert len(pages) == 3, pages
    for page in pages:
        head = page.read_text("utf-8").split("\n---\n", 1)[0]
        assert f"_share-card, {widget}" in head, page


def test_share_card_is_cached_for_offline_dashboard() -> None:
    worker = (ROOT / "_mkdocs" / "service-worker.js").read_text(encoding="utf-8")
    assert '"./javascripts/widgets/_share-card.js"' in worker
