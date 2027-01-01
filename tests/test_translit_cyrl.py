"""Паритет порта транслитерации (hooks/translit_cyrl.py) с translit-core.js.

Если эти тесты падают — Python-порт разошёлся с клиентским переключателем,
и статические /uz-cyrl/ страницы будут отличаться от того, что видит юзер по
тумблеру. Таблица повторяет правила translit-core.js:toCyrillic, а сверка на всех
узбекских страницах прогоняет через Node сам translit-core.js.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote

import pytest

_ROOT = Path(__file__).resolve().parent.parent
_HOOK = _ROOT / "hooks" / "translit_cyrl.py"
_spec = importlib.util.spec_from_file_location("translit_cyrl", _HOOK)
assert _spec and _spec.loader
translit_cyrl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(translit_cyrl)

to_cyrillic = translit_cyrl.to_cyrillic
transliterate_html = translit_cyrl.transliterate_html


@pytest.mark.parametrize(
    ("latin", "cyrillic"),
    [
        ("o'zbek", "ўзбек"),  # o' → ў
        ("g'isht", "ғишт"),  # g' → ғ
        ("ta'rif", "таъриф"),  # tutuq belgisi ' → ъ
        ("shahar", "шаҳар"),  # sh → ш, h → ҳ
        ("chiroyli", "чиройли"),  # ch → ч
        ("yo'l", "йўл"),  # y + o' (pre-pass), не «yo»→ё
        ("Toshkent", "Тошкент"),  # регистр + sh
        ("savdo", "савдо"),
        ("e", "э"),  # e в начале слова → э
        ("men", "мен"),  # e внутри слова → е
        # Коды остаются латиницей, суффикс и слова рядом — кириллица.
        ("USDCAD juftligi 33.2R berdi", "USDCAD жуфтлиги 33.2R берди"),
        ("EUR/USD, XAUUSD va USDT'ni", "EUR/USD, XAUUSD ва USDT'ни"),
        ("MT5dagi EMA50, H1 da ATR", "MT5даги EMA50, H1 да ATR"),
        ("R dagi foyda, R:R 1:2, −2.7R", "R даги фойда, R:R 1:2, −2.7R"),
        ("VPS'ga, SLni, S&P 500", "VPS'га, SLни, S&P 500"),
        # Узбекские слова заглавными — не коды, даже если внутри R, MA или EMA.
        ("TO'R, MA'LUMOT, EMAS", "ТЎР, МАъЛУМОТ, ЭМАС"),
        ("CHEK KERAK, FRS, AQSh", "ЧЕК КЕРАК, ФРС, АҚШ"),
        ("Rasm, Risk, Real", "Расм, Риск, Реал"),
        ("xato", "хато"),  # x → х (не sw с h)
        ("hisob", "ҳисоб"),  # h → ҳ
        # ts: в заимствованиях — ц, на стыке с узбекским окончанием — тс.
        ("litsenziya, Protsent", "лицензия, Процент"),
        ("matritsa, INVESTITSIYA", "матрица, ИНВЕСТИЦИЯ"),
        ("ketsa, qaytsa, yo'qotsangiz", "кетса, қайтса, йўқотсангиз"),
        ("aytsin, ishlatsinlar", "айтсин, ишлатсинлар"),
        ("sifatsiz, davlatshunos", "сифатсиз, давлатшунос"),
        ("meditsina, tsikl", "медицина, цикл"),
    ],
)
def test_to_cyrillic_parity(latin: str, cyrillic: str) -> None:
    assert to_cyrillic(latin) == cyrillic


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_python_and_browser_agree_on_every_uzbek_page() -> None:
    pages = sorted((_ROOT / "_mkdocs").rglob("*.uz.md"))
    assert pages
    text = "\n".join(page.read_text(encoding="utf-8") for page in pages)
    completed = subprocess.run(
        [
            "node",
            str(_ROOT / "tests" / "widget_sandbox.mjs"),
            str(_ROOT / "_mkdocs" / "javascripts" / "translit-core.js"),
            "__fxToCyrillic",
            "-",
            "uz",
        ],
        input=json.dumps([text]),
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    browser = json.loads(completed.stdout)["result"].split("\n")
    ours = to_cyrillic(text).split("\n")
    assert len(browser) == len(ours)
    assert [pair for pair in zip(browser, ours) if pair[0] != pair[1]][:5] == []


def test_html_entity_stays_inside_the_word() -> None:
    """В браузере «S&amp;P» и «o&#39;zbek» — один текстовый узел, без разрыва."""
    html = "<td>S&amp;P 500 &lt; 2R, o&#39;zbek</td>"
    assert transliterate_html(html) == "<td>S&amp;P 500 &lt; 2R, ўзбек</td>"


def test_html_transliterates_only_visible_text() -> None:
    html = (
        "<p>Salom dunyo</p>"
        "<code>const narx = 1</code>"
        '<a href="/uz/withdrawal-guide/">havola</a>'
        '<span class="fx-no-translit">brand</span>'
    )
    out = transliterate_html(html)
    assert "Салом дунё" in out  # видимый текст кириллизован
    assert "<code>const narx = 1</code>" in out  # код не тронут
    assert 'href="/uz/withdrawal-guide/"' in out  # атрибут/ссылка не тронуты
    assert ">brand<" in out  # .fx-no-translit пропущен
    assert "ҳавола" in out  # текст ссылки кириллизован


def test_html_preserves_script_and_attrs() -> None:
    html = '<script>var pair="EURUSD";</script><input id="pp-pair" value="x">'
    assert transliterate_html(html) == html  # ничего видимого — байт-в-байт


def test_only_uzbek_pages_are_copied_and_listed_in_sitemap(tmp_path: Path) -> None:
    """Раздел `uz/` есть в каждом языке: русский лежит в /uz/, английский в /en/uz/."""
    base = "https://example.org/kit/"
    pages = {
        "uz/scam/": "ru",
        "en/uz/scam/": "en",
        "uz/uz/scam/": "uz",
        "uz/КАК/": "uz",
    }
    # Ссылка «Русский» в переключателе языка, как её пишет mkdocs-static-i18n.
    russian = {
        "uz/scam/": "./",
        "en/uz/scam/": "../../../uz/scam/",
        "uz/uz/scam/": "../../scam/",
        "uz/КАК/": "../../КАК/",
    }
    blocks = ""
    for path, lang in pages.items():
        page = tmp_path / path / "index.html"
        page.parent.mkdir(parents=True)
        page.write_text(
            f'<html lang="{lang}"><head>'
            + ('<link rel="alternate" href="./" hreflang="uz">' if lang == "uz" else "")
            + "</head><body><p>Salom</p>"
            f'<a href="{russian[path]}" hreflang="ru">RU</a></body></html>',
            encoding="utf-8",
        )
        blocks += (
            f"<url><loc>{base}{quote(path)}</loc>"
            f'<xhtml:link rel="alternate" hreflang="ru" href="{base}uz/scam/"/>'
            f'<xhtml:link rel="alternate" hreflang="uz" href="{base}uz/uz/scam/"/>'
            "</url>"
        )
    sitemap = tmp_path / "sitemap.xml"
    sitemap.write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{blocks}</urlset>',
        encoding="utf-8",
    )
    (tmp_path / "sitemap.xml.gz").write_bytes(b"")

    (tmp_path / "uz" / "images").mkdir()
    (tmp_path / "uz" / "images" / "chart.png").write_bytes(b"png")

    translit_cyrl.on_post_build({"site_dir": str(tmp_path), "site_url": base})

    assert (tmp_path / "uz-cyrl" / "images" / "chart.png").read_bytes() == b"png"
    copies = {
        page.relative_to(tmp_path).as_posix(): page.read_text(encoding="utf-8")
        for page in (tmp_path / "uz-cyrl").rglob("*.html")
    }
    assert set(copies) == {"uz-cyrl/uz/scam/index.html", "uz-cyrl/КАК/index.html"}
    for html in copies.values():
        assert 'lang="uz-Cyrl"' in html
        assert "Салом" in html
    # Русской копии нет, поэтому ссылка ведёт на сам русский оригинал.
    assert 'href="../../../uz/scam/"' in copies["uz-cyrl/uz/scam/index.html"]
    assert 'href="../../КАК/"' in copies["uz-cyrl/КАК/index.html"]

    # Метка «uz» ведёт с копии на латиницу, «uz-Cyrl» — на саму копию.
    scam = copies["uz-cyrl/uz/scam/index.html"]
    assert 'href="../../../uz/uz/scam/" hreflang="uz"' in scam
    assert 'href="./" hreflang="uz-Cyrl"' in scam

    text = sitemap.read_text(encoding="utf-8")
    # Копию называет каждая языковая версия страницы — метки взаимны.
    cyrl = f'hreflang="uz-Cyrl" href="{base}uz-cyrl/uz/scam/"'
    assert text.count(cyrl) == text.count("<url>")
    # Ссылки на другие языки в новых блоках остаются настоящими адресами.
    assert re.findall(r"<loc>([^<]*uz-cyrl[^<]*)</loc>", text) == [
        f"{base}uz-cyrl/uz/scam/",
        f"{base}uz-cyrl/{quote('КАК')}/",
    ]
    assert text.count("<url>") == len(pages) + 2
    assert gzip.decompress((tmp_path / "sitemap.xml.gz").read_bytes()).decode() == text
