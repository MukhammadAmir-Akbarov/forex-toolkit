"""Стражи свежести: молчат, когда всё в порядке, и не врут, когда нет."""

from __future__ import annotations

import datetime as dt
import json

import check_freshness
import check_translation_drift as drift
import pytest


@pytest.mark.parametrize(
    ("case", "code"),
    [("fresh", 0), ("stale", 1), ("new locale", 1), ("new page", 1)],
)
def test_untracked_translation_fails_like_a_stale_one(
    tmp_path, monkeypatch, capsys, case, code
):
    """Новый перевод без отметки проходил проверку и потом устаревал молча."""
    docs = tmp_path / "_mkdocs"
    docs.mkdir()
    page = docs / "page.md"
    page.write_text("текст", encoding="utf-8")
    (docs / "page.en.md").write_text("text", encoding="utf-8")

    sha = drift.sha256_of(page) if case != "stale" else "старый"
    locales = {} if case == "new locale" else {"en": sha}
    entries = {} if case == "new page" else {"page.md": {"locales": locales}}
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"entries": entries}), encoding="utf-8")

    monkeypatch.setattr(drift, "MKDOCS", docs)
    monkeypatch.setattr(drift, "MANIFEST", manifest)
    monkeypatch.setattr("sys.argv", ["drift", "--fail-on-drift"])
    assert drift.main() == code
    assert ("✅" in capsys.readouterr().out) == (code == 0)


@pytest.mark.parametrize("months", [0, 12])
def test_freshness_does_not_praise_stale_pages(tmp_path, monkeypatch, capsys, months):
    """После списка устаревших страниц печаталось «всё свежее»."""
    checked = dt.date.today() - dt.timedelta(days=31 * months)
    page = tmp_path / "uz" / "taxes.md"
    page.parent.mkdir()
    page.write_text(f"---\nverified: {checked}\n---\n", encoding="utf-8")

    monkeypatch.setattr(check_freshness, "MKDOCS", tmp_path)
    monkeypatch.setattr(check_freshness, "SHOWCASE_DATA", ())
    monkeypatch.setattr("sys.argv", ["freshness"])
    assert check_freshness.main() == 0
    assert ("✅" in capsys.readouterr().out) == (months == 0)
