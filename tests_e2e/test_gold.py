"""Золото в калькуляторах и в «Перед сделкой»."""

from __future__ import annotations

import re

import pytest

from tests_e2e.test_calculators import money, money_any

GOLD_TEXTS = {
    "": ("нужен депозит от $2000", "раздели его число пипсов на 10"),
    "en/": ("balance of at least $2000", "divide its number of pips by 10"),
    "uz/": ("kamida $2000 depozit", "broker ko'rsatgan pip sonini 10 ga bo'ling"),
}


def clean(text: str) -> str:
    """Убирает разделители тысяч: у каждой локали и версии браузера они свои."""
    return re.sub(r"(?<=\d)[\s,.](?=\d{3})", "", text)


@pytest.mark.parametrize("prefix", GOLD_TEXTS)
def test_position_names_the_deposit_gold_needs(pw_page, site_url, prefix):
    page = pw_page
    deposit, divide = GOLD_TEXTS[prefix]
    page.goto(f"{site_url}/{prefix}tools/position-calculator/")
    page.select_option("#pc-pair", "XAUUSD")
    page.fill("#pc-balance", "1000")
    page.fill("#pc-stop", "100")
    page.fill("#pc-risk", "1")
    assert page.inner_text("#pc-out-lots-rounded") == "0.01"
    assert money_any(page.inner_text("#pc-out-actual").split(" (")[0]) == 10
    stop = page.inner_text("#pc-out-stop").replace(",", ".")
    assert "$10.00" in stop
    # Голое «= $10» под строкой риска читалось бы как потеря по стопу.
    assert not stop.endswith("$10.00")
    notes = clean(page.inner_text("#pc-warnings"))
    assert "$2000" not in notes
    # Стоп назван и в долларах хода: брокеры считают пипс золота по-разному.
    assert "100 × $0" in notes
    assert divide in notes
    assert "$10.00" in notes.replace(",", ".")

    page.fill("#pc-risk", "0.5")
    assert deposit in clean(page.inner_text("#pc-warnings"))

    page.select_option("#pc-pair", "EURUSD")
    assert "🥇" not in page.inner_text("#pc-warnings")


def test_margin_of_one_ounce(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/tools/margin-calculator/")
    page.select_option("#mc-pair", "XAUUSD")
    assert page.input_value("#mc-price") == "3600"
    page.fill("#mc-lots", "0.01")
    page.fill("#mc-price", "3600")
    page.select_option("#mc-leverage", "30")
    assert money(page.inner_text("#mc-out-margin")) == 120
    assert page.inner_text("#mc-out-contract") == "100 унц."


def test_desk_pip_value_follows_the_pair(pw_page, site_url):
    """Раньше цена пипса оставалась от прошлой пары, и лот считался по чужой."""
    page = pw_page
    page.goto(f"{site_url}/tools/trade-desk/")
    pip = page.locator("#td-pip")
    for pair, value in [("USD/JPY", "6.7"), ("xauusd", "10"), ("BTCUSD", "")]:
        page.fill("#td-pair", pair)
        assert pip.input_value() == value, pair
    page.click("#td-calc")
    assert "цену пипса" in page.inner_text("#td-result")
    page.fill("#td-pip", "1")
    assert "0.25 lot" in page.inner_text("#td-result")


def test_gold_note_is_on_the_other_pages(pw_page, site_url):
    page = pw_page
    divide = GOLD_TEXTS[""][1]
    page.goto(f"{site_url}/tools/pip-calculator/")
    page.select_option("#pp-pair", "XAUUSD")
    assert divide in page.inner_text("#pp-warnings")

    page.goto(f"{site_url}/tools/cost-calculator/")
    page.select_option("#co-pair", "XAUUSD")
    page.fill("#co-spread", "3")
    notes = page.inner_text("#co-warnings").replace(",", ".")
    assert "3 × $0.10 = $0.30" in notes
    assert divide in notes


def test_desk_note_follows_the_pip_value_of_the_reader(pw_page, site_url):
    """Кто ввёл $1 за пипс, уже считает пипс по $0.01. Поделит ещё раз — лот ×10."""
    page = pw_page
    page.goto(f"{site_url}/tools/trade-desk/")
    page.fill("#td-pair", "XAUUSDm")
    page.fill("#td-risk", "1")
    assert page.input_value("#td-pip") == "10"
    page.fill("#td-stop", "100")
    page.click("#td-calc")
    result = page.locator("#td-result")
    assert "0.01 lot" in result.inner_text()
    assert GOLD_TEXTS[""][1] in result.inner_text()

    page.fill("#td-pip", "1")
    page.fill("#td-stop", "1000")
    text = result.inner_text().replace(",", ".")
    assert "0.01 lot" in text
    assert "1000 × $0.01 = $10.00" in text
    assert "раздели" not in text


@pytest.mark.parametrize(
    ("url", "pair", "live", "headline"),
    [
        ("position", "#pc-pair", "#pc-live", "#pc-headline"),
        ("pip", "#pp-pair", "#pp-live", "#pp-headline"),
    ],
)
def test_late_rate_does_not_replace_gold(pw_page, site_url, url, pair, live, headline):
    """Курс иены пришёл, когда уже выбрано золото: лот на экране не меняется."""
    page = pw_page
    waiting = []
    page.route("**/api.frankfurter.app/**", lambda route: waiting.append(route))
    page.goto(f"{site_url}/tools/{url}-calculator/")
    page.check(live)
    page.select_option(pair, "USDJPY")
    page.select_option(pair, "XAUUSD")
    before = page.inner_text(headline)
    assert waiting
    for route in waiting:
        route.fulfill(json={"rates": {"JPY": 150}})
    page.wait_for_timeout(300)
    assert page.inner_text(headline) == before


def tick_all(page) -> None:
    for box in page.locator("#td-checks input").all():
        box.check()


def saved_plans(page) -> list[dict]:
    return page.evaluate(
        "JSON.parse(localStorage.getItem('forex_trade_drafts_v1') || '[]')"
    )


def test_desk_does_not_save_a_plan_below_the_minimum_lot(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/tools/trade-desk/")
    page.fill("#td-pair", "XAUUSD")
    page.fill("#td-stop", "100")
    page.fill("#td-risk", "0.5")
    tick_all(page)
    page.click("#td-save")
    assert "нужен депозит от $2000" in clean(page.inner_text("#td-status"))
    assert "нужен депозит от $2000" in clean(page.inner_text("#td-result"))
    assert saved_plans(page) == []

    page.fill("#td-risk", "1")
    assert page.inner_text("#td-status") == ""
    page.click("#td-save")
    assert page.is_enabled("#td-download")
    [plan] = saved_plans(page)
    assert (plan["pair"], plan["lot_size"], plan["risk_usd"]) == ("XAUUSD", 0.01, 10)

    # План на экране уже другой: старое «сохранено» и CSV к нему не относятся.
    page.fill("#td-stop", "1000")
    assert page.inner_text("#td-status") == ""
    assert page.is_disabled("#td-download")

    page.reload()
    assert page.input_value("#td-pair") == "XAUUSD"
    assert page.input_value("#td-pip") == "10"


@pytest.mark.parametrize(
    ("saved", "pair", "pip"),
    [
        ({"pair": "USDJPY", "pipValue": 6.4}, "USDJPY", "6.4"),
        ({"pipValue": 6.7}, "EURUSD", "10"),  # запись старой версии, без пары
    ],
)
def test_desk_restores_the_pair_with_its_pip_value(pw_page, site_url, saved, pair, pip):
    page = pw_page
    page.goto(f"{site_url}/tools/trade-desk/")
    page.evaluate(
        "s => localStorage.setItem('forex_tool_settings_v1',"
        " JSON.stringify({tradeDesk: s}))",
        saved,
    )
    page.reload()
    assert page.input_value("#td-pair") == pair
    assert page.input_value("#td-pip") == pip


def test_new_page_never_runs_an_old_cached_script(pw_page, site_url):
    """Старый position.js из кэша не знает золота и писал бы «NaN лот»."""
    page = pw_page
    url = f"{site_url}/tools/position-calculator/"
    page.goto(url)
    page.wait_for_function("navigator.serviceWorker.controller !== null", timeout=60000)
    page.evaluate(
        """async () => {
          const cache = await caches.open((await caches.keys())[0]);
          const old = new Response("window.__old = 1",
            { headers: { "Content-Type": "text/javascript" } });
          await cache.put(new URL("../../javascripts/widgets/position.js",
            location.href).href, old);
        }"""
    )
    page.reload()
    page.select_option("#pc-pair", "XAUUSD")
    assert page.evaluate("window.__old") is None
    assert "NaN" not in page.inner_text("#pc-headline")

    # Без сети и без скрипта с меткой выручает копия из офлайн-списка.
    page.evaluate(
        """async () => {
          const cache = await caches.open((await caches.keys())[0]);
          for (const request of await cache.keys())
            if (request.url.includes("?v=")) await cache.delete(request);
        }"""
    )
    page.context.set_offline(True)
    page.reload()
    assert page.evaluate("window.__old") == 1
