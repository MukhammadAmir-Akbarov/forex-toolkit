"""Сайт обновляется сам: связка «обновили данные → задеплоили».

Пуш от GITHUB_TOKEN не запускает другие воркфлоу, и разрыв этой связки ничем
себя не выдаёт: обновления зелёные, а сайт показывает старые данные.
"""

from __future__ import annotations

import subprocess
import textwrap
from pathlib import Path

import pytest

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
UPDATE = (WORKFLOWS / "update-data.yml").read_text(encoding="utf-8")
DEPLOY = (WORKFLOWS / "deploy-docs.yml").read_text(encoding="utf-8")
CARD = (WORKFLOWS / "daily-card.yml").read_text(encoding="utf-8")


def test_data_update_starts_the_deploy_after_the_push() -> None:
    push = UPDATE.index("git push\n")
    assert UPDATE.index("gh workflow run deploy-docs.yml --ref main") > push
    assert "\n  actions: write" in UPDATE, "без этого права запуск деплоя — 403"
    assert "GH_TOKEN: ${{ github.token }}" in UPDATE
    assert "\n  workflow_dispatch:" in DEPLOY


def test_deploys_are_queued_not_raced() -> None:
    assert "\nconcurrency:\n  group: deploy-docs\n  cancel-in-progress: false" in DEPLOY


@pytest.mark.parametrize(
    ("token", "chat", "goes_on"),
    [("", "", False), ("t", "", True), ("", "@c", True), ("t", "@c", True)],
)
def test_daily_card_is_silent_only_without_both_secrets(
    tmp_path, token: str, chat: str, goes_on: bool
) -> None:
    """Один секрет из двух — ошибка настройки: её покажет красный daily_card.py."""
    step = CARD.split("        run: |\n", 1)[1].split("\n\n", 1)[0]
    output = tmp_path / "out"
    output.touch()
    subprocess.run(
        ["bash", "-e", "-c", textwrap.dedent(step)],
        env={"TOKEN": token, "CHAT": chat, "GITHUB_OUTPUT": str(output)}
        | {"PATH": "/usr/bin:/bin"},
        check=True,
    )
    assert output.read_text().startswith("day=20") is goes_on


def test_daily_card_is_marked_only_after_it_was_sent() -> None:
    """Отметка до отправки съела бы карточку при сбое Telegram."""
    send = CARD.index("python tools/daily_card.py --lang uz")
    assert CARD.index("actions/cache/restore@") < send < CARD.index("cache/save@")
    assert "if: steps.send.outcome == 'success'" in CARD
    look, send_step = CARD.split("id: sent\n", 1)[1].split("id: send\n", 1)
    assert "cache/restore@" in look
    assert "steps.sent.outputs.cache-hit != 'true'" in send_step.split("run:", 1)[0]
    assert "if: github.ref == 'refs/heads/main'" in CARD, "у веток свои кеши"
    assert CARD.count("key: daily-card-${{ steps.plan.outputs.day }}") == 2
    assert CARD.count("path: card-sent") == 2, "другой путь — другой кеш"


def test_every_source_of_the_site_starts_the_deploy() -> None:
    """Правка только в hooks/ меняла сайт, но выкладку не вызывала.

    includes/ — словарь подсказок, forex_toolkit/ — расчёт чисел на страницах
    (hooks/page_numbers.py).
    """
    folders = ("_mkdocs", "hooks", "overrides", "includes", "forex_toolkit")
    for source in (*(f"{folder}/**" for folder in folders), "mkdocs.yml"):
        assert f'\n      - "{source}"\n' in DEPLOY, source


def test_codeql_checks_one_language_per_job() -> None:
    """Опечатка «language» молча включала оба языка в каждом из двух заданий."""
    codeql = (WORKFLOWS / "codeql.yml").read_text(encoding="utf-8")
    init = codeql.split("codeql-action/init@", 1)[1].split("- name:", 1)[0]
    assert "\n          languages: ${{ matrix.language }}\n" in init
