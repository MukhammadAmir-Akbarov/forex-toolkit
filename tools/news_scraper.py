#!/usr/bin/env python3
"""
News scraper для экономического календаря Forex Factory.

Скачивает события на сегодня/завтра, показывает только важные (red folder).
Если scraping упадёт (FF может изменить разметку) — даёт ссылку на сайт.
"""

from __future__ import annotations

import argparse
import re
import sys

import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36",
}

# Важность стоит в классе значка («icon--ff-impact-ora») или в подсказке
# («High Impact Expected»). Совпадение строгое: «low» из «overflow» не важность.
IMPACT_RE = re.compile(r"impact-(red|ora|yel|gra)|(high|medium|low) impact|(non-econ)")
IMPACTS = {
    **dict.fromkeys(("red", "high"), "🔴 ВАЖНО"),
    **dict.fromkeys(("ora", "medium"), "🟡 средне"),
    **dict.fromkeys(("yel", "low"), "🟢 низко"),
    **dict.fromkeys(("gra", "non-econ"), "⚪ без важности"),
}
# Не «неважно», а «не смогли прочитать»: такие события нельзя прятать.
UNKNOWN_IMPACT = "❓ не понята"


def fetch_calendar(date: str = "today") -> list[dict]:
    """
    Скачивает Forex Factory календарь.
    date: "today" | "tomorrow" | "this-week" | "next-week"
    """
    # Недели у сайта — отдельный параметр: «?day=this-week» он не понимает.
    weeks = {"this-week": "week=this", "next-week": "week=next"}
    query = weeks.get(date, f"day={date}")
    url = f"https://www.forexfactory.com/calendar?{query}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"Ошибка загрузки: {e}", file=sys.stderr)
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    events = []

    # Forex Factory часто меняет разметку. Пробуем несколько селекторов.
    rows = soup.find_all("tr", class_=lambda c: c and "calendar__row" in str(c))

    for row in rows:
        try:
            event = {"impact": UNKNOWN_IMPACT}
            time_cell = row.find("td", class_=lambda c: c and "time" in str(c))
            if time_cell:
                event["time"] = time_cell.text.strip()

            currency = row.find("td", class_=lambda c: c and "currency" in str(c))
            if currency:
                event["currency"] = currency.text.strip()

            impact = row.find("td", class_=lambda c: c and "impact" in str(c))
            if impact:
                mark = " ".join(
                    f"{s.get('class', '')} {s.get('title', '')}"
                    for s in impact.find_all("span")
                ).lower()
                if found := IMPACT_RE.search(mark):
                    event["impact"] = IMPACTS[found[found.lastindex]]

            event_cell = row.find("td", class_=lambda c: c and "event" in str(c))
            if event_cell:
                event["name"] = event_cell.text.strip()

            if event.get("name") and event.get("currency"):
                events.append(event)
        except Exception:
            continue

    return events


def print_events(events: list[dict], filter_high: bool = False) -> None:
    if not events:
        print("\nНе удалось загрузить календарь.")
        print("Открой вручную: https://www.forexfactory.com/calendar")
        return

    unknown = sum(1 for e in events if e["impact"] == UNKNOWN_IMPACT)
    if unknown:
        print(f"\n⚠️  Важность не распознана у {unknown} из {len(events)} событий.")
        print("Красные новости могут быть среди них — проверь на сайте:")
        print("https://www.forexfactory.com/calendar")

    if filter_high:
        events = [
            e for e in events if "🔴" in e["impact"] or e["impact"] == UNKNOWN_IMPACT
        ]

    if not events:
        print("\n✓ Красных новостей за этот период нет.")
        return

    print(f"\n{'Время':<10} {'Валюта':<8} {'Важность':<14} Событие")
    print("─" * 70)
    for e in events:
        print(
            f"{e.get('time', '?'):<10} "
            f"{e.get('currency', '?'):<8} "
            f"{e.get('impact', '?'):<14} "
            f"{e.get('name', '?')[:50]}"
        )
    print()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Экономический календарь Forex Factory",
    )
    parser.add_argument(
        "--day",
        choices=["today", "tomorrow", "this-week", "next-week"],
        default="today",
    )
    parser.add_argument(
        "--high-only", action="store_true", help="Только красные новости"
    )
    args = parser.parse_args()

    print(f"\n📰 Forex Factory · {args.day}")
    print("=" * 70)

    events = fetch_calendar(args.day)
    print_events(events, args.high_only)

    if events:
        print(f"Всего событий: {len(events)}")
        high = sum(1 for e in events if "🔴" in e["impact"])
        if high > 0:
            print(
                f"⚠️  Красных: {high} — новые сделки не открывай за 30 минут до и после них"
            )

    print("\n💡 Полный календарь: https://www.forexfactory.com/calendar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
