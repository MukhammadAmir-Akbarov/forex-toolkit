"""Старые адреса чек-листов и шаблонов журнала ведут на живые страницы."""

from __future__ import annotations

import re
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "_mkdocs"
HOOK = runpy.run_path(str(ROOT / "hooks" / "redirects.py"))
CYRL = runpy.run_path(str(ROOT / "hooks" / "translit_cyrl.py"))
SITE_URL = "https://example.test/kit/"


@pytest.mark.parametrize("old, new", HOOK["REDIRECTS"].items())
def test_old_page_is_gone_and_the_new_one_has_the_section(old: str, new: str) -> None:
    path, _, anchor = new.partition("#")
    for suffix in (".md", ".en.md", ".uz.md"):
        assert not (DOCS / f"{old}{suffix}").exists(), "страница перекроет переход"
        page = DOCS / f"{path.rstrip('/')}{suffix}"
        if not page.exists():
            page = DOCS / path / f"README{suffix}"
        assert not anchor or f"{{#{anchor}}}" in page.read_text(encoding="utf-8")


def test_every_language_gets_a_redirect_page(tmp_path: Path) -> None:
    for lang in ("ru", "en", "uz"):
        config = {
            "site_dir": str(tmp_path),
            "site_url": SITE_URL,
            "theme": {"language": lang},
        }
        HOOK["on_post_build"](config)
        CYRL["on_post_build"](config)
    for prefix in ("", "en/", "uz/", "uz-cyrl/"):
        page = tmp_path / prefix / "extras" / "daily-routine" / "index.html"
        html = page.read_text(encoding="utf-8")
        assert 'content="0; url=../../journal/#day"' in html
        assert f'<link rel="canonical" href="{SITE_URL}{prefix}journal/">' in html


def test_hook_runs_before_the_cyrillic_copy() -> None:
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    hooks = re.findall(r"^  - hooks/(\w+)\.py", config, re.M)
    assert hooks.index("redirects") < hooks.index("translit_cyrl")
