"""Паритет порта транслитерации (hooks/translit_cyrl.py) с translit-core.js.

Если эти тесты падают — Python-порт разошёлся с клиентским переключателем,
и статические /uz-cyrl/ страницы будут отличаться от того, что видит юзер по
тумблеру. Таблица повторяет правила translit-core.js:toCyrillic, а сверка на всех
узбекских страницах прогоняет через Node сам translit-core.js.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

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
