"""Месячный отчёт: журнал по шаблону проекта и личные файлы вне репозитория."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import monthly_report
import pytest

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "journal" / "trading-journal-template.csv"


def test_journal_from_the_template_gives_a_full_report(tmp_path):
    """«Win» и entry_price из шаблона давали отчёт с нулём сделок."""
    trades = monthly_report.load_trades(TEMPLATE, "2026-05")
    assert trades[0]["outcome"] == "win"
    assert trades[0]["entry"] == "1.0852"

    page = monthly_report.generate_report(trades, "2026-05", tmp_path).read_text(
        "utf-8"
    )
    assert f'<div class="value blue">{len(trades)}</div>' in page
    assert (tmp_path / "monthly-equity.png").exists()


def test_other_month_is_empty():
    assert monthly_report.load_trades(TEMPLATE, "2026-06") == []


def test_personal_report_is_not_tracked_by_git(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["monthly_report.py"])
    seen = []
    monkeypatch.setattr(Path, "mkdir", lambda self, **kw: seen.append(self))
    monkeypatch.setattr(monthly_report, "load_trades", lambda *a: [])
    monthly_report.main()

    report = seen[0] / "monthly-report-2026-05.html"
    result = subprocess.run(["git", "check-ignore", "-q", str(report)], cwd=ROOT)
    if result.returncode == 128:
        pytest.skip("не git-репозиторий")
    assert result.returncode == 0, f"{report} попадёт в git add"
