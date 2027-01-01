from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

DATA = Path(__file__).resolve().parent.parent / "_mkdocs" / "data"


def _expected_pair_count() -> int:
    """Селектор пар строится из replay-episodes.json — ждём столько же опций."""
    document = json.loads((DATA / "replay-episodes.json").read_text(encoding="utf-8"))
    return len({episode["pair"] for episode in document["episodes"]})


@pytest.mark.parametrize("prefix", ["", "en/", "uz/"])
def test_replay_2_loads_market_catalog(site_url, pw_page, prefix):
    page = pw_page
    page.goto(f"{site_url}/{prefix}tools/replay-trainer/")
    page.wait_for_selector("#rp-pair")

    assert page.locator("#rp-pair option").count() == _expected_pair_count()
    assert page.locator("#rp-tf option").count() == 2
    assert page.locator("#replay-canvas").is_visible()


def test_replay_places_levels_on_canvas_and_runs(site_url, pw_page):
    page = pw_page
    page.goto(f"{site_url}/tools/replay-trainer/")
    page.wait_for_selector("#rp-pair")

    page.select_option("#rp-pair", "USDJPY")
    page.select_option("#rp-tf", "D1")
    assert "USDJPY D1" in page.locator("#rp-meta").inner_text()

    page.click("#rp-buy")
    canvas = page.locator("#replay-canvas")
    box = canvas.bounding_box()
    assert box is not None
    x = box["width"] * 0.55
    canvas.click(position={"x": x, "y": box["height"] * 0.50})
    canvas.click(position={"x": x, "y": box["height"] * 0.72})
    canvas.click(position={"x": x, "y": box["height"] * 0.25})

    assert page.locator("#rp-value-entry").inner_text() != "--"
    assert page.locator("#rp-value-sl").inner_text() != "--"
    assert page.locator("#rp-value-tp").inner_text() != "--"
    assert page.locator("#rp-start").is_enabled()

    page.click("#rp-start")
    page.wait_for_selector("#rp-result", state="visible", timeout=6_000)


def test_replay_session_saves_v2_stats(site_url, pw_page):
    page = pw_page
    page.goto(f"{site_url}/tools/replay-trainer/")
    page.wait_for_selector("#rp-skip")

    # Число эпизодов на рынок берём из самого виджета: тест жёстко пропускал
    # шесть, и после расширения набора до десяти сессия просто не кончалась.
    total = page.evaluate(
        "() => Number((document.getElementById('rp-meta').textContent"
        ".match(/(\\d+)\\s*\\|/) || [])[1] || 0)"
    )
    assert total > 0, "не удалось прочитать число эпизодов из #rp-meta"

    for _ in range(total):
        page.click("#rp-skip")
        page.click("#rp-next")

    page.wait_for_selector(".rp-stats")
    stored = page.evaluate(
        "() => JSON.parse(localStorage.getItem('forex_replay_stats'))"
    )

    assert stored["version"] == 2
    assert stored["trades"] == 0
    assert stored["skips"] == total
    assert stored["errors"] == []


def test_replay_keyboard_table_and_personal_queue(site_url, pw_page):
    page = pw_page
    page.goto(f"{site_url}/tools/replay-trainer/")
    page.evaluate(
        """
        () => localStorage.setItem('forex_training_queue_v1', JSON.stringify([{
          id: 'fomo-pause', type: 'fomo', category: '', progress: 9,
          target: 10, createdAt: new Date().toISOString(), completedAt: null
        }]))
        """
    )
    page.reload()
    page.wait_for_selector("#replay-canvas")
    canvas = page.locator("#replay-canvas")
    assert canvas.get_attribute("role") == "img"
    assert page.locator("#rp-chart-description").inner_text()
    page.click("#rp-table-toggle")
    assert page.locator("#rp-candle-table").is_visible()
    assert page.locator("#rp-candle-table tbody tr").count() == 12
    canvas.focus()
    page.keyboard.press("b")
    page.keyboard.press("ArrowUp")
    assert page.locator("#rp-value-entry").inner_text() != "--"
    page.keyboard.press("Space")
    page.wait_for_selector("#rp-result", state="visible")
    task = page.evaluate(
        "JSON.parse(localStorage.getItem('forex_training_queue_v1'))[0]"
    )
    assert task["progress"] == 10
    assert task["completedAt"]


@pytest.mark.parametrize("decision", ["rp-skip", "rp-start"])
def test_episode_is_counted_once(site_url, pw_page, decision):
    """Пропустил — сделку уже не открыть; запустил — не пропустить и не повторить."""
    page = pw_page
    page.goto(f"{site_url}/tools/replay-trainer/")
    page.wait_for_selector("#rp-pair")
    page.click("#rp-buy")
    canvas = page.locator("#replay-canvas")
    box = canvas.bounding_box()
    assert box is not None
    x = box["width"] * 0.55
    for level in (0.50, 0.72, 0.25):
        canvas.click(position={"x": x, "y": box["height"] * level})
    assert page.locator("#rp-start").is_enabled()

    page.click(f"#{decision}")
    # Все оставшиеся пути к второму решению: кнопки, клик по графику, клавиши.
    page.evaluate("() => document.getElementById('rp-start').click()")
    page.evaluate("() => document.getElementById('rp-skip').click()")
    canvas.click(position={"x": x, "y": box["height"] * 0.25})
    page.evaluate("() => document.getElementById('rp-start').click()")
    canvas.press("Enter")
    canvas.press("Space")
    page.wait_for_selector("#rp-result", state="visible")
    page.wait_for_timeout(3_000)  # лишняя доигровка идёт по 80 мс на свечу

    counts = re.findall(r"\d+", page.locator("#rp-progress").inner_text())
    assert sum(map(int, counts)) == 1, counts


def test_replay_restarts_after_finished_session(site_url, pw_page):
    """Последний эпизод закрыт — новая сессия обязана открыть первый заново."""
    page = pw_page
    page.goto(f"{site_url}/tools/replay-trainer/")
    page.wait_for_selector("#rp-skip")
    while page.locator("#rp-skip").count():
        page.click("#rp-skip")
        page.click("#rp-next")

    page.click("#rp-restart")
    assert page.locator("#rp-meta").inner_text()
    assert page.locator("#rp-buy").is_enabled()
