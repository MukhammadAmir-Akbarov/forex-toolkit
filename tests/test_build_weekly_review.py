"""«Неделя на рынке»: незаконченная неделя не уходит на сайт."""

import datetime as dt

import pytest
from build_weekly_review import common_weeks, last_complete_week

MONDAY = dt.date(2026, 12, 21)


def _weeks(days: int) -> dict[dt.date, list[dict]]:
    def candles(monday: dt.date, count: int) -> list[dict]:
        return [{"t": f"{monday + dt.timedelta(days=i)}T10:00"} for i in range(count)]

    previous = MONDAY - dt.timedelta(days=7)
    return {previous: candles(previous, 5), MONDAY: candles(MONDAY, days)}


@pytest.mark.parametrize(
    ("days", "today", "expected"),
    [
        (4, "2026-12-24", "2026-12-14"),  # четверг: неделя ещё идёт
        (5, "2026-12-25", "2026-12-14"),  # пятница: рынок открыт до вечера
        (4, "2026-12-26", "2026-12-21"),  # праздничная пятница не мешает
        (2, "2026-12-26", "2026-12-14"),  # двух дней мало
    ],
)
def test_week_is_taken_only_after_it_ends(days, today, expected):
    found = last_complete_week(_weeks(days), dt.date.fromisoformat(today))
    assert found.isoformat() == expected


def test_short_history_gives_fewer_weeks_instead_of_hanging():
    """Раньше цикл искал восьмую общую неделю бесконечно."""
    short, long = _weeks(5), _weeks(5)
    long[MONDAY - dt.timedelta(days=14)] = long[MONDAY]
    found = common_weeks({"EURUSD": short, "GBPUSD": long}, 8)
    assert found == [MONDAY, MONDAY - dt.timedelta(days=7)]
