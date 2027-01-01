"""Файлы календаря (.ics) из ``_ics.js``: формат RFC 5545 и верные даты.

Календарь телефона на ошибку в файле не жалуется, а молча ничего не добавляет,
поэтому формат проверяем здесь. Сроки по налогу сверяем с калькулятором налога:
двух мнений о том, какое 1 апреля ближайшее, на сайте быть не должно.
"""

from __future__ import annotations

import re
from datetime import date, datetime

import pytest

from tests.test_widget_logic import ROOT, call, pytestmark  # noqa: F401

HOME = "https://example.org/uz/"
KINDS = ("declaration", "payment", "week", "cards")


def event(kind: str, now: str, locale: str = "ru") -> dict[str, str]:
    """Проверяет строки файла и возвращает поля события (без вложенных VALARM)."""
    text = call("_ics", "__fxIcs", kind, now, HOME, locale=locale)
    assert text.endswith("\r\n")
    assert "\n" not in text.replace("\r\n", ""), "перевод строки обязан быть CRLF"
    lines = text[:-2].split("\r\n")
    assert max(len(line.encode()) for line in lines) <= 75

    lines = text[:-2].replace("\r\n ", "").split("\r\n")
    assert lines[:2] == ["BEGIN:VCALENDAR", "VERSION:2.0"]
    assert lines[-2:] == ["END:VEVENT", "END:VCALENDAR"]
    assert lines.count("BEGIN:VEVENT") == 1, (
        "несколько событий читает не всякий телефон"
    )
    assert lines.count("BEGIN:VALARM") == lines.count("END:VALARM") >= 1

    body = lines[lines.index("BEGIN:VEVENT") + 1 : lines.index("BEGIN:VALARM")]
    fields = dict(line.split(":", 1) for line in body)
    assert re.fullmatch(r"[\w-]+@forex-toolkit", fields["UID"])
    assert re.fullmatch(r"\d{8}T\d{6}Z", fields["DTSTAMP"])
    for name in ("SUMMARY", "DESCRIPTION"):
        assert fields[name] and "undefined" not in fields[name]
        # Голая запятая, точка с запятой или обратная черта ломают поле.
        assert not re.search(r"(?<!\\)[,;]|\\(?![,;n\\])", fields[name]), fields[name]
    return fields


@pytest.mark.parametrize("locale", ["ru", "en", "uz"])
@pytest.mark.parametrize("kind", KINDS)
def test_file_follows_the_calendar_format(kind: str, locale: str) -> None:
    fields = event(kind, "2027-01-15T10:00:00", locale)
    assert fields["DESCRIPTION"].count(HOME) == 1


@pytest.mark.parametrize(
    "today", ["2027-01-15", "2027-04-01", "2027-04-02", "2027-06-02", "2027-12-31"]
)
def test_tax_dates_agree_with_the_tax_calculator(today: str) -> None:
    filing = event("declaration", f"{today}T12:00:00")
    year = call("tax", "__fxDeclarationYear", today)
    assert filing["DTSTART;VALUE=DATE"] == f"{year}0401"
    assert filing["DTEND;VALUE=DATE"] == f"{year}0402"
    assert str(year - 1) in filing["SUMMARY"]

    paying = event("payment", f"{today}T12:00:00")["DTSTART;VALUE=DATE"]
    due = datetime.strptime(paying, "%Y%m%d").date()
    assert (due.month, due.day) == (6, 1)
    assert 0 <= (due - date.fromisoformat(today)).days <= 366


@pytest.mark.parametrize("day", range(4, 11))  # понедельник — воскресенье
def test_repeating_reminders_start_in_the_future_on_the_right_day(day: int) -> None:
    now = datetime(2027, 1, day, 21, 0)
    week, cards = (event(kind, now.isoformat()) for kind in ("week", "cards"))
    first = datetime.strptime(week["DTSTART"], "%Y%m%dT%H%M%S")
    assert week["RRULE"] == "FREQ=WEEKLY;BYDAY=TU"
    assert first.weekday() == 1 and 0 < (first - now).total_seconds() < 7 * 86400
    assert cards["RRULE"] == "FREQ=DAILY"
    assert datetime.strptime(cards["DTSTART"], "%Y%m%dT%H%M%S") > now


def test_demo_trades_do_not_ask_for_a_tax_return() -> None:
    """Кабинет напоминал о декларации и тем, у кого в журнале только демо."""
    demo, real = ({"date": "2026-05-05", "account": a} for a in ("demo", "real"))
    assert not call("dashboard", "__fxDeclarationDue", "2027-02-01", [demo])["due"]
    due = call("dashboard", "__fxDeclarationDue", "2027-02-01", [demo, real])
    assert due["due"] and due["trades"] == 1


def test_pages_with_a_reminder_button_load_the_script() -> None:
    """Кнопка без скрипта молча ничего не делает."""
    docs = ROOT / "_mkdocs"
    script = (docs / "javascripts/widgets/_ics.js").read_text(encoding="utf-8")
    found = set()
    for page in docs.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        for kind in re.findall(r'data-ics="(\w+)"', text):
            found.add(kind)
            assert re.search(r"^widgets: \[.*\b_ics\b", text, re.M), page
            assert f"{kind}: function" in script, f"{page}: {kind}"
    assert found == set(KINDS)
