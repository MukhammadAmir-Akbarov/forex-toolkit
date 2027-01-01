"""Открытые экраны на телефоне: доступность, ширина и снимки для глаз.

Остальные проверки смотрят страницу сразу после загрузки. Здесь — то, что
появляется после нажатия: поиск, мастер на главной, вердикт, вопрос экзамена.
Снимки складываются в папку из FTK_SCREENS, в CI она прикладывается к прогону.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

AXE = Path(__file__).resolve().parent.parent / "node_modules/axe-core/axe.min.js"
PHONE = {"width": 390, "height": 844}


def open_search(page) -> None:
    page.click("label.md-header__button[for='__search']")
    page.fill(".md-search__input", "стоп")
    page.wait_for_selector(".md-search-result__item")
    # Полсекунды после открытия фон поиска шире экрана, потом тема закрепляет
    # страницу. Быстрая машина успевала измерить ширину до этого.
    page.wait_for_selector("body[data-md-scrolllock]")


def open_wizard(page) -> None:
    page.click("#fx-onboarding summary")
    for name in page.evaluate(
        "[...new Set([...document.querySelectorAll('input[name^=onb-]')]"
        ".map(i => i.name))]"
    ):
        page.locator(f"input[name='{name}']").first.check()
    page.click("#onb-go")
    page.wait_for_selector("#onb-redo")


def open_exam(page) -> None:
    page.click("#exam-start-btn")
    page.click("#exam-options button >> nth=0")


def open_broker(page) -> None:
    page.fill("#bc-name", "Exnes")
    page.press("#bc-name", "Enter")
    page.wait_for_selector(".broker-check__registries")


def open_lot(page) -> None:
    page.select_option("#pc-pair", "XAUUSD")


SCREENS = {
    "search": ("/", open_search),
    "wizard": ("/", open_wizard),
    "exam": ("/tools/exam/", open_exam),
    "broker": ("/tools/broker-check/", open_broker),
    "position": ("/tools/position-calculator/", open_lot),
}


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("name", SCREENS)
def test_open_screen_is_usable_on_a_phone(pw_page, site_url, name, theme):
    if not AXE.exists():
        assert not os.environ.get("CI"), "в CI нужен npm ci: без axe проверка пустая"
        pytest.skip("нет axe-core: npm ci")
    path, act = SCREENS[name]
    page = pw_page
    page.set_viewport_size(PHONE)
    page.emulate_media(color_scheme=theme, reduced_motion="reduce")
    if path == "/":
        # Бейдж сессий на главной меняется по часам. Берём самый пёстрый случай:
        # среда, Лондон и Нью-Йорк открыты вместе.
        page.clock.install(time=datetime(2027, 1, 6, 14, tzinfo=timezone.utc))
    page.goto(f"{site_url}{path}")
    scheme = {"light": "default", "dark": "slate"}[theme]
    page.evaluate("s => document.body.setAttribute('data-md-color-scheme', s)", scheme)
    act(page)

    if folder := os.environ.get("FTK_SCREENS"):
        Path(folder).mkdir(parents=True, exist_ok=True)
        page.screenshot(path=f"{folder}/{name}-{theme}.png")

    assert page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth + 1"
    ), "появилась горизонтальная прокрутка"

    page.add_script_tag(path=str(AXE))
    found = page.evaluate(
        """async () => (await axe.run(document, {
          runOnly: ['wcag2a', 'wcag2aa'] })).violations
          .filter(v => ['serious', 'critical'].includes(v.impact))
          .map(v => v.id + ': ' + v.nodes.slice(0, 3).map(n => n.target.join(' ')
            + ' — ' + n.failureSummary.split('\\n')[1]).join(' | '))"""
    )
    assert not found, "\n".join(found)
