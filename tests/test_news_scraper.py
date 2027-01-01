"""Календарь: «красных новостей нет» — только если важность прочитана у всех."""

from __future__ import annotations

from types import SimpleNamespace

import news_scraper
import pytest

ROW = """<table><tr class="calendar__row">
<td class="calendar__cell calendar__time">3:30pm</td>
<td class="calendar__cell calendar__currency">USD</td>
<td class="calendar__cell calendar__impact">{icon}</td>
<td class="calendar__cell calendar__event">Non-Farm Payrolls</td>
</tr></table>"""


def _report(monkeypatch, capsys, icon: str) -> str:
    page = SimpleNamespace(text=ROW.format(icon=icon), raise_for_status=lambda: None)
    monkeypatch.setattr(news_scraper.requests, "get", lambda *a, **k: page)
    news_scraper.print_events(news_scraper.fetch_calendar(), filter_high=True)
    return capsys.readouterr().out


@pytest.mark.parametrize(
    "icon", ["", "<svg/>", '<span class="overflow-hidden i-7"></span>']
)
def test_changed_markup_is_not_a_quiet_day(monkeypatch, capsys, icon):
    out = _report(monkeypatch, capsys, icon)
    assert "Красных новостей за этот период нет" not in out
    assert "не распознана у 1 из 1" in out
    assert "Non-Farm Payrolls" in out


@pytest.mark.parametrize(
    "icon",
    [
        '<span class="icon icon--ff-impact-red"></span>',
        '<span class="icon" title="High Impact Expected"></span>',
    ],
)
def test_red_news_is_shown(monkeypatch, capsys, icon):
    out = _report(monkeypatch, capsys, icon)
    assert "🔴 ВАЖНО" in out
    assert "не распознана" not in out


@pytest.mark.parametrize("color", ["ora", "yel", "gra"])
def test_quiet_period_is_named_quiet(monkeypatch, capsys, color):
    icon = f'<span class="icon icon--ff-impact-{color}"></span>'
    out = _report(monkeypatch, capsys, icon)
    assert "Красных новостей за этот период нет" in out
    assert "не распознана" not in out
