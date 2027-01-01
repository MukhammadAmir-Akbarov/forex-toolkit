"""Список сразу под абзацем должен быть списком, а код и таблицы — прежними."""

import runpy
from pathlib import Path

import markdown
import pytest

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "list_gaps.py"
add_gaps = runpy.run_path(str(HOOK))["add_gaps"]


@pytest.mark.parametrize(
    "text",
    [
        "Это НЕ:\n- раз\n- два",
        "**Шаги:**\n1. раз\n2. два",
        "> Помни:\n> - раз\n> - два",
        "!!! note\n    Помни:\n    - раз\n    - два",
    ],
)
def test_list_after_a_paragraph_becomes_a_list(text: str) -> None:
    html = markdown.markdown(add_gaps(text), extensions=["admonition"])
    assert html.count("<li>") == 2


@pytest.mark.parametrize(
    "text",
    [
        "```\nитог:\n- раз\n```",
        "- раз\n- два",
        "- раз\n  продолжение\n- два",
        "цена выросла до\n30. Потом упала",
        "<div>\n- раз\n</div>",
        "текст\n\n- раз",
    ],
)
def test_everything_else_stays_as_written(text: str) -> None:
    assert add_gaps(text) == text
