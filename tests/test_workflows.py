"""Сайт обновляется сам: связка «обновили данные → задеплоили».

Пуш от GITHUB_TOKEN не запускает другие воркфлоу, и разрыв этой связки ничем
себя не выдаёт: обновления зелёные, а сайт показывает старые данные.
"""

from __future__ import annotations

from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
UPDATE = (WORKFLOWS / "update-data.yml").read_text(encoding="utf-8")
DEPLOY = (WORKFLOWS / "deploy-docs.yml").read_text(encoding="utf-8")


def test_data_update_starts_the_deploy_after_the_push() -> None:
    push = UPDATE.index("git push\n")
    assert UPDATE.index("gh workflow run deploy-docs.yml --ref main") > push
    assert "\n  actions: write" in UPDATE, "без этого права запуск деплоя — 403"
    assert "GH_TOKEN: ${{ github.token }}" in UPDATE
    assert "\n  workflow_dispatch:" in DEPLOY


def test_deploys_are_queued_not_raced() -> None:
    assert "\nconcurrency:\n  group: deploy-docs\n  cancel-in-progress: false" in DEPLOY


def test_every_source_of_the_site_starts_the_deploy() -> None:
    """Правка только в hooks/ меняла сайт, но выкладку не вызывала."""
    for source in ("_mkdocs/**", "hooks/**", "overrides/**", "mkdocs.yml"):
        assert f'\n      - "{source}"\n' in DEPLOY, source
