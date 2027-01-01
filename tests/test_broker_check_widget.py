"""Виджет проверки брокера повторяет данные tools/broker_check.py.

Ссылки на реестры и номера лицензий продублированы в JS намеренно: браузер не
может импортировать Python. Но разъехаться они не должны — ссылка на реестр,
ведущая не туда, обесценивает весь инструмент.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest
from broker_check import (
    KNOWN_BROKERS,
    REGULATORS,
    WARNING_LISTS,
    check_known,
    looks_like_known,
    print_report,
)
from tests.test_widget_logic import call

WIDGET = (
    Path(__file__).resolve().parent.parent
    / "_mkdocs"
    / "javascripts"
    / "widgets"
    / "broker-check.js"
)


def widget_source() -> str:
    return WIDGET.read_text(encoding="utf-8")


def test_links_match_the_cli() -> None:
    """И реестры, и списки предупреждений: то же имя ведёт на тот же адрес."""
    links = re.findall(
        r'id: "([^"]+)", flag: "[^"]+", search: "([^"]+)"', widget_source()
    )
    sites = {**WARNING_LISTS, **REGULATORS}
    assert sorted(links) == sorted((k, v["search_url"]) for k, v in sites.items())


def test_cli_says_where_the_name_must_be_typed(capsys) -> None:
    """Сайт не взял название из ссылки — человек думал, что брокера там нет."""
    print_report("OANDA", {})
    lines = capsys.readouterr().out.splitlines()
    for data in (*WARNING_LISTS.values(), *REGULATORS.values()):
        url = data["search_url"].format(name="OANDA")
        hint = "введи «OANDA» в поиск" in lines[lines.index(f"    {url}") + 1]
        assert hint == ("OANDA" not in url), url


def test_widget_knows_the_same_brokers() -> None:
    source = widget_source()
    for broker in KNOWN_BROKERS:
        assert f'"{broker}"' in source, f"нет брокера {broker}"


def test_licence_numbers_are_carried_over() -> None:
    """Номер лицензии — то, что пользователь сверяет с реестром."""
    source = widget_source()
    numbers = set()
    for entries in KNOWN_BROKERS.values():
        for text in entries.values():
            numbers.update(re.findall(r"№\s*([\w/]+)", text))
    assert numbers, "в CLI не нашлось номеров лицензий — тест потерял смысл"
    for number in numbers:
        assert number in source, f"номер лицензии {number} потерян в виджете"


@pytest.mark.parametrize(
    ("name", "exact", "like"),
    [
        ("Exness", "exness", None),
        (" ICMarkets ", "ic markets", None),
        ("Exness-Invest Pro", None, "exness"),
        ("FX Pro Capital", None, "fxpro"),
        ("e", None, None),
        ("Unknown Broker", None, None),
    ],
)
@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_licences_are_shown_only_for_the_exact_name(name, exact, like) -> None:
    """«Exness-Invest Pro» и даже буква «e» получали номера лицензий Exness."""
    assert call("broker-check", "__fxBrokerMatch", name) == {
        "exact": exact,
        "like": like,
    }
    assert list(check_known(name) or {}) == ([exact] if exact else [])
    assert looks_like_known(name) == like


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_one_decisive_flag_is_enough() -> None:
    """Гарантия прибыли, доплата за вывод, чужие руки на счёте решают сами."""
    levels = [call("broker-check", "__fxBrokerLevel", [i]) for i in range(7)]
    assert levels == ["many", "some", "some", "many", "some", "many", "some"]
    assert call("broker-check", "__fxBrokerLevel", []) == "none"
    source = widget_source()
    for block in re.findall(r"\n      flags: \[\n(.*?)\n      \]", source, re.DOTALL):
        assert len(block.splitlines()) == len(levels)
