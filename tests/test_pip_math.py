"""Пипс, лот и цена пипса в браузере — те же, что в forex_toolkit/fx_math.py.

Таблица в `_pip-math.js` — копия. Без сверки она разошлась бы с Python молча, а
цена ошибки у золота — десятикратный лот.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys

import pytest

from forex_toolkit.fx_math import (
    PIP_VALUE_USD_PER_LOT,
    margin_required,
    pip_size,
    pip_value_in_quote,
    stop_pips,
)
from tests.test_fx_math import STOP_CASES
from tests.test_widget_logic import ROOT, WIDGETS, call

DOCS = ROOT / "_mkdocs"
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="нет node")

# Кроме таблицы — пары, которые есть только в калькуляторе пипса.
PAIRS = [*PIP_VALUE_USD_PER_LOT, "AUDJPY", "CHFJPY", "EURAUD", "EURCHF", "xau/usd"]


@needs_node
@pytest.mark.parametrize("pair", PAIRS)
def test_browser_pip_equals_python(pair: str) -> None:
    got = call("_pip-math", "__fxPip", pair)
    assert got["size"] == pip_size(pair)
    assert got["size"] * got["units"] == pytest.approx(pip_value_in_quote(1.0, pair))
    table = PIP_VALUE_USD_PER_LOT.get(pair.upper().replace("/", ""))
    assert got["usd"] == table


@needs_node
@pytest.mark.parametrize(
    ("stop", "pip_value", "risk", "deposit"),
    [
        (100, 10, 0.5, 2000),
        (100, 10, 1, 1000),
        (25, 10, 0.3, 834),  # 833.33 вверх: на $833 риск уже больше
    ],
)
def test_deposit_that_fits_the_minimum_lot(stop, pip_value, risk, deposit) -> None:
    assert call("_pip-math", "__fxMinDeposit", stop, pip_value, risk) == deposit


@needs_node
@pytest.mark.parametrize("pair,direction,entry,stop,expected", STOP_CASES)
def test_stop_from_prices_equals_python(pair, direction, entry, stop, expected) -> None:
    got = call("_pip-math", "__fxStopPips", pair, direction, entry, stop)
    assert got == stop_pips(pair, direction, entry, stop) == expected


@needs_node
@pytest.mark.parametrize(
    ("text", "price"),
    [("1,0850", 1.085), (" 3 600.5 ", 3600.5), ("3,600.50", 3600.5), ("1.08.5", None)],
)
def test_price_is_read_the_way_people_type_it(text, price) -> None:
    assert call("_pip-math", "__fxParsePrice", text) == price


@needs_node
@pytest.mark.parametrize(
    ("pair", "price", "fits"),
    [
        ("EURUSD", 1.085, True),
        ("USDJPY", 1.085, False),  # курс евро при иене: стоп в сто раз меньше
        ("EURUSD", 150.2, False),
        ("XAUUSDm", 3600, True),
        ("XAUUSD", 3.6, False),  # «3,600» — запятая тысяч прочитана как дробная
    ],
)
def test_price_of_another_pair_is_noticed(pair, price, fits) -> None:
    low, high = call("_pip-math", "__fxPriceRange", pair)
    assert (low <= price <= high) is fits


@needs_node
def test_unknown_pair_has_no_price_range() -> None:
    assert call("_pip-math", "__fxPriceRange", "BTCUSD") is None


@needs_node
@pytest.mark.parametrize("dollars", [50, 100, 300])
def test_cent_account_is_the_same_formula_in_cents(dollars) -> None:
    """$100 — это 10 000 центов и пипс 10 центов: лот тот же, что у $10 000."""
    from forex_toolkit.position_calculator import calculate_position

    cents = calculate_position(dollars * 100, 0.5, 25, "EURUSD")
    got = call("position", "__fxPosition", dollars * 100, 0.5, 25, 10, True)
    assert got["lotsRounded"] == cents.lots_rounded
    assert got["lots"] == pytest.approx(cents.lots)
    assert got["balance"] == dollars
    assert got["actualRisk"] == pytest.approx(cents.actual_risk / 100)
    assert got["actualRiskPct"] == pytest.approx(cents.actual_risk_percent)


@needs_node
def test_gold_margin_in_the_browser_equals_python() -> None:
    units = call("_pip-math", "__fxPip", "XAUUSD")["units"]
    got = call("margin", "__fxCalcMargin", 0.01, 3600, 30, units, "XAUUSD", None)
    assert got == pytest.approx(120.0)
    assert got == pytest.approx(margin_required(0.01, 3600, 30, pair="XAUUSD"))


def test_helper_is_declared_before_the_calculators() -> None:
    """Без `_pip-math` калькулятор падает на первой же паре."""
    users = {
        path.stem
        for path in WIDGETS.glob("*.js")
        if "F.pip." in path.read_text(encoding="utf-8")
    }
    assert users == {
        "position",
        "pip",
        "margin",
        "cost",
        "trade-desk",
        "risk-exposure",
        "stop-trainer",
    }
    pages = 0
    for page in DOCS.rglob("*.md"):
        found = re.search(
            r"^widgets: \[(.*)\]$", page.read_text(encoding="utf-8"), re.M
        )
        names = [name.strip() for name in found[1].split(",")] if found else []
        for user in users & set(names):
            assert "_pip-math" in names[: names.index(user)], page
            pages += 1
    # Калькулятор позиции стоит ещё и в мини-приложении Telegram.
    assert pages == (len(users) + 1) * 3

    offline = (DOCS / "service-worker.js").read_text(encoding="utf-8")
    assert '"./javascripts/widgets/_pip-math.js"' in offline


@pytest.mark.parametrize("pair", ["XAUUSD", "GBPUSD"])
def test_margin_command_asks_for_the_price(pair: str) -> None:
    """Цена EUR/USD по умолчанию давала за золото залог в четыре цента."""

    def run(*args: str) -> subprocess.CompletedProcess[str]:
        script = ROOT / "tools" / "margin_calculator.py"
        return subprocess.run(
            [sys.executable, str(script), "--pair", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )

    refused = run(pair)
    assert refused.returncode == 2
    assert f"Для {pair} укажи текущую цену через --price" in refused.stderr
    assert run(pair, "--price", "3600").returncode == 0


def test_position_command_explains_the_gold_stop() -> None:
    from position_calculator import calculate_position, format_result

    fits = format_result(calculate_position(1000, 1, 100, "XAUUSD"))
    assert "100 пипсов = $10.00 хода цены" in fits
    assert "нужен депозит" not in fits

    small = format_result(calculate_position(1000, 0.5, 100, "XAUUSD"))
    assert "нужен депозит от $2,000." in small
    assert "хода цены" not in format_result(calculate_position(1000, 1, 20, "EURUSD"))
