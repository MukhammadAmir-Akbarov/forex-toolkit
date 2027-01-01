"""MkDocs-хук: старый адрес страницы ведёт на новый.

Семь страниц с чек-листами и шаблонами журнала сведены к «Перед сделкой»,
веб-журналу, листу для печати и странице о журнале. Старые ссылки остались в
закладках и в поиске, поэтому на каждом адресе лежит короткая страница с
переходом. GitHub Pages серверных переадресаций не умеет.

Хук срабатывает после каждого языка и пишет страницы только для него. В
mkdocs.yml он стоит ДО translit_cyrl.py: тот сделает копии для /uz-cyrl/ сам.
"""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Any

# Старый адрес → новый, оба от корня языка. Якоря проверяет tools/check_links.py.
REDIRECTS = {
    "extras/pre-trade-check": "tools/trade-desk/",
    "extras/daily-routine": "journal/#day",
    "journal/trading-journal-template": "journal/web-journal/",
    "journal/journal-extended": "journal/#state",
    "journal/weekly-report-template": "journal/#week",
    "journal/mistakes-log": "journal/#month",
    "journal/demo-vs-real-comparison": "journal/#demo-real",
}
TEXT = {
    "ru": "Страница переехала",
    "en": "This page has moved",
    "uz": "Sahifa ko'chdi",
}
PAGE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{text}</title>
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
</head>
<body><p><a href="{url}">{text}</a></p></body>
</html>
"""


def on_post_build(config: Any, **_: Any) -> None:
    lang = config["theme"]["language"][:2]
    prefix = "" if lang == "ru" else f"{lang}/"
    for old, new in REDIRECTS.items():
        page = Path(config["site_dir"]) / prefix / old / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        canonical = f"{config['site_url']}{prefix}{new.partition('#')[0]}"
        page.write_text(
            PAGE.format(
                lang=lang,
                text=escape(TEXT[lang], quote=False),
                canonical=canonical,
                url="../" * (old.count("/") + 1) + new,
            ),
            encoding="utf-8",
        )
