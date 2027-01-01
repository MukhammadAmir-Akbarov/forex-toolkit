#!/usr/bin/env python3
"""
Проверка статуса лицензии форекс-брокера.

Использует публичные данные регуляторов:
  - FCA (UK): Financial Services Register (требует API key для полного доступа,
              но базовая проверка через публичный поиск)
  - CySEC (Cyprus): открытый список инвестиционных фирм
  - ASIC (Australia): открытая база данных

Скрипт строит URL для поиска и опционально парсит HTML.
Для уверенности всегда проверяй вручную на официальном сайте регулятора.
"""

from __future__ import annotations

import argparse
import re
import sys
import webbrowser
from urllib.parse import quote

import requests


REGULATORS = {
    "FCA": {
        "name": "Financial Conduct Authority (UK)",
        "search_url": "https://register.fca.org.uk/s/search?q={name}&type=Companies",
        "verify_url": "https://register.fca.org.uk/",
        "country": "🇬🇧 Великобритания",
    },
    "CySEC": {
        "name": "Cyprus Securities and Exchange Commission",
        "search_url": "https://www.cysec.gov.cy/en-GB/entities/investment-firms/cypriot/",
        "verify_url": "https://www.cysec.gov.cy/en-GB/entities/investment-firms/cypriot/",
        "country": "🇨🇾 Кипр",
    },
    "ASIC": {
        "name": "Australian Securities and Investments Commission",
        "search_url": "https://connectonline.asic.gov.au/RegistrySearch/faces/landing/SearchRegisters.jspx?searchText={name}",
        "verify_url": "https://asic.gov.au/online-services/search-asic-s-registers/",
        "country": "🇦🇺 Австралия",
    },
    "NFA": {
        "name": "National Futures Association (US)",
        "search_url": "https://www.nfa.futures.org/BasicNet/",
        "verify_url": "https://www.nfa.futures.org/BasicNet/",
        "country": "🇺🇸 США",
    },
    "FINMA": {
        "name": "Swiss Financial Market Supervisory Authority",
        "search_url": "https://www.finma.ch/en/finma-public/authorised-institutions-individuals-and-products/",
        "verify_url": "https://www.finma.ch/en/finma-public/",
        "country": "🇨🇭 Швейцария",
    },
}

# Кого регуляторы уже назвали: фирмы без разрешения и подделки под чужое имя.
# {name} стоит только там, где сайт правда ищет по имени из адреса. Проверено
# 2027-01-01: IOSCO, FSMA и CFTC ищут, у CySEC фильтр только на самой странице.
WARNING_LISTS = {
    "IOSCO I-SCAN": {
        "name": "предупреждения регуляторов разных стран",
        "search_url": "https://www.iosco.org/i-scan/?Keywords={name}",
        "country": "🌍 Мир",
    },
    "FCA Warning List": {
        "name": "фирмы без разрешения и клоны",
        "search_url": "https://www.fca.org.uk/consumers/warning-list-unauthorised-firms",
        "country": "🇬🇧 Великобритания",
    },
    "CySEC Non Approved Domains": {
        "name": "адреса сайтов, а не названия",
        "search_url": "https://www.cysec.gov.cy/en-GB/investor-protection/non-approved-domains/",
        "country": "🇨🇾 Кипр",
    },
    "FSMA Warnings": {
        "name": "мошеннические торговые платформы",
        "search_url": "https://www.fsma.be/en/warnings/companies-operating-unlawfully-in-belgium?field_ct_company_name_value={name}",
        "country": "🇧🇪 Бельгия",
    },
    "CFTC RED List": {
        "name": "иностранные фирмы без регистрации в США",
        "search_url": "https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm?combine={name}",
        "country": "🇺🇸 США",
    },
}


KNOWN_BROKERS = {
    "exness": {
        "FCA": "Exness (UK) Ltd — №730729 (был активен на 2025)",
        "CySEC": "Exness (Cy) Ltd — №178/12",
        "FSA Seychelles": "для клиентов из СНГ — менее жёсткий регулятор",
    },
    "ic markets": {
        "ASIC": "IC Markets Ltd — №335692",
        "CySEC": "IC Markets EU — №362/18",
    },
    "pepperstone": {
        "FCA": "Pepperstone Ltd — №684312",
        "ASIC": "Pepperstone Group Ltd — №414530",
        "CySEC": "Pepperstone EU — №388/20",
    },
    "fxpro": {
        "FCA": "FxPro UK Ltd — №509956",
        "CySEC": "FxPro Financial Services — №078/07",
    },
    "tickmill": {
        "FCA": "Tickmill UK Ltd — №717270",
        "CySEC": "Tickmill Europe — №278/15",
        "FSCA": "Tickmill SA — FSP 49464",
    },
    "fp markets": {
        "ASIC": "First Prudential Markets — №286354",
        "CySEC": "FP Markets EU — №371/18",
    },
}


def check_fca_register(broker_name: str) -> dict:
    """Простая проверка через публичный поиск FCA."""
    url = REGULATORS["FCA"]["search_url"].format(name=quote(broker_name))
    try:
        resp = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10,
            allow_redirects=True,
        )
        return {
            "url": url,
            "status_code": resp.status_code,
            "ok": resp.ok,
            "found_keywords": broker_name.lower() in resp.text.lower(),
        }
    except requests.RequestException as e:
        return {"url": url, "error": str(e)}


def _squeeze(name: str) -> str:
    return re.sub(r"[\s._-]+", "", name.lower())


def check_known(broker_name: str) -> dict | None:
    """Лицензии из базы — только при полном совпадении имени."""
    for known_key, data in KNOWN_BROKERS.items():
        if _squeeze(known_key) == _squeeze(broker_name):
            return {known_key: data}
    return None


def looks_like_known(broker_name: str) -> str | None:
    """Известный брокер, имя которого есть внутри чужого: «Exness-Invest Pro»."""
    if check_known(broker_name):
        return None
    key = _squeeze(broker_name)
    return next((name for name in KNOWN_BROKERS if _squeeze(name) in key), None)


def print_links(sites: dict, broker: str) -> None:
    for site_id, site in sites.items():
        print(f"  {site['country']} {site_id} ({site['name']}):")
        print(f"    {site['search_url'].format(name=quote(broker))}")
        if "{name}" not in site["search_url"]:
            print(f"    ↑ ссылка без названия: введи «{broker}» в поиск на странице")
        print()


def print_report(broker: str, results: dict, open_urls: bool = False) -> None:
    print()
    print("=" * 70)
    print(f"  ПРОВЕРКА БРОКЕРА: {broker}")
    print("=" * 70)
    print()

    # Из встроенной базы
    known = check_known(broker)
    if known:
        print("📚 ИЗ БАЗЫ (исторические данные, проверяй актуальность!):")
        for name, regs in known.items():
            print(f"\n  {name.title()}:")
            for reg, info in regs.items():
                print(f"    • {reg}: {info}")
        print()
    elif similar := looks_like_known(broker):
        print(f"⚠️  Похоже на «{similar}», но название не совпадает.")
        print("    Мошенники копируют имена. Сверь название, номер и адрес сайта.\n")
    else:
        print("⚠️  Брокер не в нашей базе. Проверь вручную ниже.\n")

    print("🚨 СПИСКИ ПРЕДУПРЕЖДЕНИЙ (нет в списке — ещё не значит безопасно):\n")
    print_links(WARNING_LISTS, broker)
    print("🔍 РЕЕСТРЫ ЛИЦЕНЗИЙ ДЛЯ РУЧНОЙ ПРОВЕРКИ:\n")
    print_links(REGULATORS, broker)

    if open_urls:
        print("Открываю в браузере...")
        for site in (*WARNING_LISTS.values(), *REGULATORS.values()):
            webbrowser.open(site["search_url"].format(name=quote(broker)))

    print("=" * 70)
    print("⚠️  ВАЖНО:")
    print("  • Лицензии меняются. Информация может устареть.")
    print("  • Всегда проверяй на ОФИЦИАЛЬНОМ сайте регулятора.")
    print("  • Нашёл фирму в списке предупреждений — сверь адрес сайта:")
    print("    там бывают и подделки под честные компании.")
    print("  • Многие брокеры имеют несколько юрлиц:")
    print("    - Регулируемое (для ЕС/UK) — строгое")
    print("    - Офшорное (для клиентов из СНГ) — слабее")
    print("  • Спроси у брокера: «к какому юрлицу подключается мой счёт?»")
    print()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Проверка статуса брокера у регуляторов",
    )
    parser.add_argument("broker", help="Название брокера (например 'IC Markets')")
    parser.add_argument("--open", action="store_true", help="Открыть ссылки в браузере")
    parser.add_argument(
        "--check-fca",
        action="store_true",
        help="Попытаться найти на FCA через HTTP (экспериментально)",
    )
    args = parser.parse_args()

    results = {}
    if args.check_fca:
        print("🌐 Проверяю FCA...")
        results["FCA"] = check_fca_register(args.broker)
        if results["FCA"].get("found_keywords"):
            print(f"  ✓ FCA: возможно найден '{args.broker}'")
        else:
            print("  ❌ FCA: не найдено явных упоминаний")

    print_report(args.broker, results, args.open)
    return 0


if __name__ == "__main__":
    sys.exit(main())
