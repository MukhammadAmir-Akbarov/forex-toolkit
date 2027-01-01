"""Тест готовности с клавиатуры: стрелки листают варианты, Enter и пробел отвечают."""

from __future__ import annotations


def _focused(page) -> dict:
    return page.evaluate(
        """() => ({
          question: document.querySelector('.risk-profile__progress').textContent,
          legend: document.activeElement.closest('fieldset')
            ?.querySelector('legend').textContent,
          value: document.activeElement.value,
        })"""
    )


def test_arrows_browse_options_and_enter_or_space_answers(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/tools/risk-profile/")
    page.focus("#rp-start")
    page.keyboard.press("Enter")
    first = _focused(page)
    assert "1 из" in first["question"]

    page.keyboard.press("ArrowDown")
    page.keyboard.press("ArrowDown")
    browsed = _focused(page)
    assert browsed["question"] == first["question"], "стрелка перескочила вопрос"
    assert browsed["value"] == "2"

    page.keyboard.press("Enter")
    second = _focused(page)
    assert "2 из" in second["question"]
    assert second["legend"] and second["legend"] != first["legend"]

    # Пробел на ещё не выбранном варианте — тоже ответ.
    page.keyboard.press("Space")
    assert "3 из" in _focused(page)["question"]

    # «Назад» возвращает к выбранному варианту, а клик по нему же ведёт дальше.
    page.click("#rp-back")
    page.click("#rp-back")
    assert _focused(page)["value"] == "2"
    page.locator('input[name="rp-answer"]').nth(2).click()
    assert "2 из" in _focused(page)["question"]
