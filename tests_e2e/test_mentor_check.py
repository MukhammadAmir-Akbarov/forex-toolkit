"""e2e: «Проверь наставника» и общая карточка «Поделиться»."""

from __future__ import annotations

from datetime import date, timedelta

import pytest

PAGE = "uz/scam-protection/"

# На Mac и телефонах открылось бы системное меню «Поделиться», и тест ждал бы
# его вечно. Без Web Share карточка скачивается — одинаково на любой машине.
NO_WEB_SHARE = "Object.defineProperty(navigator, 'canShare', { value: undefined })"


@pytest.mark.parametrize(
    ("prefix", "check_first", "do_not_pay"),
    [
        ("", "Сначала проверь", "Не переводи деньги"),
        ("en/", "Check first", "Do not send money"),
        ("uz/", "Avval tekshiring", "Pul o'tkazmang"),
    ],
)
def test_verdict_follows_the_ticks(pw_page, site_url, prefix, check_first, do_not_pay):
    page = pw_page
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"{site_url}/{prefix}{PAGE}")

    labels = page.locator("#mentor-check-widget label span").all_inner_texts()
    assert len(labels) == 11 and all(labels), labels
    # Подсказка глоссария внутри подписи перехватила бы нажатие на галочку.
    assert page.locator("#mentor-check-widget .fx-term").count() == 0

    verdict = page.locator("#mc-verdict")
    share = page.locator("#mc-share")
    assert "is-none" in verdict.get_attribute("class")
    assert not share.is_visible(), "нулю признаков нечем делиться"

    page.check('.mc-flag[value="rush"]')
    assert "is-check" in verdict.get_attribute("class")
    assert verdict.locator("strong").inner_text() == check_first
    assert share.is_visible()

    page.check('.mc-flag[value="guarantee"]')
    assert "is-stop" in verdict.get_attribute("class")
    assert verdict.locator("strong").inner_text() == do_not_pay
    assert "undefined" not in page.inner_text("#mentor-check-widget")

    page.uncheck('.mc-flag[value="rush"]')
    page.uncheck('.mc-flag[value="guarantee"]')
    assert "is-none" in verdict.get_attribute("class")
    assert not share.is_visible()
    assert errors == []


def test_ticks_are_gone_after_reload(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/{PAGE}")
    page.check('.mc-flag[value="guarantee"]')
    page.reload()
    assert page.locator(".mc-flag").count() == 11
    assert page.locator(".mc-flag:checked").count() == 0


def test_share_card_is_drawn_and_cleared_when_ticks_change(pw_page, site_url):
    page = pw_page
    page.add_init_script(NO_WEB_SHARE)
    page.goto(f"{site_url}/{PAGE}")
    page.check('.mc-flag[value="card"]')
    page.evaluate(
        """() => {
          const draw = FXW.shareCard;
          FXW.shareCard = (out, sum, opts) => {
            window.__card = sum;
            draw(out, sum, opts);
          };
        }"""
    )
    with page.expect_download() as download:
        page.click("#mc-share")
    # Карточку увидят чужие люди: на ней только вердикт и число, без признаков.
    assert page.evaluate("window.__card") == {
        "headline": "🛑 Не переводи деньги",
        "rows": [["Проверка наставника: тревожных признаков", "1 из 11"]],
        "text": "🛑 Не переводи деньги\n"
        "Проверка наставника: тревожных признаков: 1 из 11",
    }
    assert download.value.suggested_filename == "mentor-check.png"
    image = page.locator("#mc-share-out img")
    assert image.evaluate("i => i.decode().then(() => i.naturalWidth)") == 1200

    page.check('.mc-flag[value="rush"]')
    assert image.count() == 0, "карточка осталась от прежних отметок"


def test_dashboard_still_draws_its_card(pw_page, site_url):
    page = pw_page
    page.add_init_script(NO_WEB_SHARE)
    page.goto(f"{site_url}/extras/dashboard/")
    with page.expect_download() as download:
        page.click("#sd-share")
    assert download.value.suggested_filename == "forex-toolkit-progress.png"
    image = page.locator("#sd-share-out img")
    assert image.evaluate("i => i.decode().then(() => i.naturalWidth)") == 1200


def test_challenge_day_opens_the_week_badge(pw_page, site_url):
    """Кнопка «выполнено» закрывает день челленджа и тут же даёт значок."""
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    today = date.today()
    days = [(today - timedelta(days=i)).isoformat() for i in range(1, 7)]
    page.evaluate(
        "(d) => localStorage.setItem('fx-activity-v1', JSON.stringify(d))", days
    )
    page.reload()
    week = page.locator(".sd-badge", has_text="Неделя подряд")
    assert "is-on" not in week.get_attribute("class"), "шесть дней — ещё не неделя"

    page.click("#sd-ch-start")
    grid = page.locator(".sd-ch-grid")
    assert grid.inner_text() == "🔸" + "⬜" * 29
    page.click("#sd-ch-mark")
    assert grid.inner_text() == "✅" + "⬜" * 29
    assert page.locator("#sd-ch-mark").count() == 0, "день отметили бы дважды"
    assert "is-on" in week.get_attribute("class")


@pytest.mark.parametrize("prefix", ["", "uz/"])
def test_verdict_is_in_sight_on_a_phone(pw_page, site_url, prefix):
    """Список длиннее экрана: вывод под ним не увидели бы без прокрутки."""
    page = pw_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(f"{site_url}/{prefix}{PAGE}")
    page.check('.mc-flag[value="guarantee"]')
    page.locator('.mc-flag[value="guarantee"]').evaluate(
        "i => i.closest('label').scrollIntoView({block: 'center'})"
    )
    box = page.locator("#mc-verdict").bounding_box()
    assert 0 < box["y"] and box["y"] + box["height"] <= 812, box
    # Переключатель «Lotin / Кирил» висит внизу узбекской страницы.
    toggle = page.locator(".fx-script-toggle")
    assert toggle.count() == (1 if prefix else 0), "переключатель не на своём языке"
    if prefix:
        assert box["y"] + box["height"] <= toggle.bounding_box()["y"]


def test_tapping_a_label_does_not_move_the_page(pw_page, site_url):
    """Прыжок страницы подставлял под второе нажатие чужую строку."""
    page = pw_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(f"{site_url}/{PAGE}")
    label = page.locator('label:has(.mc-flag[value="registry"]) span')
    label.evaluate("s => s.scrollIntoView({block: 'end', behavior: 'instant'})")
    before = page.evaluate("window.scrollY")
    label.click()
    page.wait_for_timeout(400)
    assert page.evaluate("window.scrollY") == before
    assert page.locator('.mc-flag[value="registry"]').is_checked()


@pytest.mark.parametrize("prefix", ["uz/", "uz-cyrl/"])
def test_verdict_is_cyrillic_for_cyrillic_readers(pw_page, site_url, prefix):
    page = pw_page
    page.add_init_script("localStorage.setItem('fx-uz-script', 'cyrl')")
    page.goto(f"{site_url}/{prefix}{PAGE}")
    page.wait_for_function(
        "document.querySelector('#mentor-check-widget label').innerText"
        ".includes('Даромадни')"
    )
    page.check('.mc-flag[value="guarantee"]')
    heading = page.locator("#mc-verdict strong")
    assert heading.inner_text() == "Пул ўтказманг"
    page.check('.mc-flag[value="rush"]')
    assert heading.inner_text() == "Пул ўтказманг"

    if prefix == "uz/":
        page.click('.fx-script-toggle [data-mode="latn"]')
        assert heading.inner_text() == "Pul o'tkazmang"
        page.uncheck('.mc-flag[value="guarantee"]')
        assert heading.inner_text() == "Avval tekshiring"
