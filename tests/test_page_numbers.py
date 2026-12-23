"""Числа замеров на страницах: токены на месте, а слова вокруг них — правда.

Токен ``{{multipair.spread}}`` обновится сам, но фраза «безубыток оказался
худшим» — нет. Поэтому каждое такое утверждение записано в ``CLAIMS`` вместе с
условием, при котором оно верно. Пересчитали набор и условие нарушилось — тест
назовёт страницу и фразу, которую надо переписать на трёх языках.
"""

from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "_mkdocs"
HOOK = ROOT / "hooks" / "page_numbers.py"

_spec = importlib.util.spec_from_file_location("page_numbers", HOOK)
page_numbers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(page_numbers)


def number(token: str) -> float:
    return float(re.sub(r"[R%]", "", page_numbers.value(token)).replace("−", "-"))


def _tokens(path: Path) -> Counter[str]:
    return Counter(page_numbers.TOKEN.findall(path.read_text(encoding="utf-8")))


TOKEN_PAGES = [
    page
    for page in sorted(DOCS.rglob("*.md"))
    if not page.name.endswith((".en.md", ".uz.md")) and _tokens(page)
]


def _volatility() -> dict[str, list[float]]:
    return page_numbers._load("market-analytics")["volatility"]["values"]


def _overfitting_rows() -> list[dict]:
    return page_numbers._load("overfitting")["rows"]


# (страница, фраза из русского текста, условие)
CLAIMS = [
    (
        "tools/strategy-ranking.md",
        "Худшая на прошлом стала **первой**",
        lambda: (
            page_numbers.value("strategies.rows").splitlines()[-1].endswith("→ 1 |")
        ),
    ),
    (
        "tools/strategy-ranking.md",
        "Своё место не сохранила ни одна",
        lambda: (
            not re.search(r"\| (\d+) → \1 \|", page_numbers.value("strategies.rows"))
        ),
    ),
    (
        "tools/strategy-ranking.md",
        "отрицательная связь",
        lambda: number("strategies.correlation") < 0,
    ),
    (
        "tools/overfitting.md",
        "здесь сработал **хуже**, чем выбор наугад",
        lambda: number("overfitting.future_r") < number("overfitting.median"),
    ),
    (
        "tools/strategy-ranking.md",
        "Шесть стратегий",
        lambda: number("strategies.count") == 6,
    ),
    (
        "tools/overfitting.md",
        "теряла почти при любых параметрах",
        lambda: (
            sum(row["out"]["total_r"] < 0 for row in _overfitting_rows())
            >= 0.8 * number("overfitting.count")
        ),
    ),
    (
        "tools/overfitting.md",
        "тоже отрицательная",
        lambda: number("overfitting.median") < 0,
    ),
    (
        "tools/multipair.md",
        "**в плюсе остались",
        lambda: number("multipair.profitable") > number("multipair.pairs") / 2,
    ),
    (
        "tools/multipair.md",
        "намного больше, чем даёт перенос",
        lambda: number("multipair.moved") > 0 and number("multipair.ratio") >= 1.5,
    ),
    (
        "tools/position-management.md",
        "оказался худшим",
        lambda: (
            number("archive.be.total")
            < min(number(f"archive.{p}") for p in ("hold", "half.total", "trail.total"))
        ),
    ),
    (
        "tools/position-management.md",
        "а испортил меньше",
        lambda: number("archive.be.hurt") < number("archive.be.helped"),
    ),
    (
        "tools/position-management.md",
        "вредило почти вдвое чаще, чем помогало, — и почти ничего",
        lambda: (
            1.5 <= number("archive.half.hurt") / number("archive.half.helped") < 2
            and -2 < number("archive.half.gain") < 0
        ),
    ),
    (
        "tools/position-management.md",
        "почти поровну",
        lambda: (
            number("archive.trail.gain") < 0
            and abs(number("archive.trail.helped") - number("archive.trail.hurt")) <= 5
        ),
    ),
    (
        "tools/position-management.md",
        "почти ноль",
        lambda: abs(number("archive.hold")) < 3,
    ),
    (
        "tools/pattern-trainer.md",
        "**реже,\nчем монетка**",
        lambda: number("archive.hammer.rate") < 50,
    ),
    (
        "tools/pattern-trainer.md",
        "почти в каждой второй",
        lambda: 0.4 < number("archive.doji.found") / number("archive.candles") <= 0.55,
    ),
    # Котировки обновляются каждую неделю — пороги здесь мягче.
    (
        "tools/market-analytics.md",
        "Почти у всех пар пик приходится на 13:00–15:00 UTC",
        lambda: (
            sum(h.index(max(h)) in (13, 14, 15) for h in _volatility().values()) >= 6
        ),
    ),
    (
        "tools/market-analytics.md",
        "Иеновые пары ходят намного шире",
        lambda: number("analytics.peak.GBPJPY") > 1.6 * number("analytics.peak.EURUSD"),
    ),
    (
        "tools/market-analytics.md",
        "У EUR/USD и GBP/USD ночью тихо",
        lambda: all(
            page_numbers.night_ratio(_volatility()[p]) > 1.8
            for p in ("EURUSD", "GBPUSD")
        ),
    ),
    (
        "tools/market-analytics.md",
        "почти как в пик",
        lambda: (
            number("analytics.midnight.USDJPY") > 0.75 * number("analytics.peak.USDJPY")
        ),
    ),
    (
        "tools/market-analytics.md",
        "вы держите не две позиции",
        lambda: all(
            number(f"analytics.corr.{p}") > 0.7
            for p in ("AUDUSD.NZDUSD", "EURJPY.GBPJPY", "EURUSD.GBPUSD")
        ),
    ),
    (
        "tools/market-analytics.md",
        "Отрицательная корреляция AUD/USD и USD/CAD",
        lambda: number("analytics.corr.AUDUSD.USDCAD") < -0.4,
    ),
]


@pytest.mark.parametrize("page,phrase,holds", CLAIMS, ids=[c[1][:40] for c in CLAIMS])
def test_words_around_the_numbers_are_still_true(page, phrase, holds) -> None:
    text = (DOCS / page).read_text(encoding="utf-8")
    assert phrase in text, f"{page}: фразы «{phrase}» больше нет — обнови CLAIMS"
    assert holds(), f"{page}: данные изменились, фраза «{phrase}» больше не верна"


@pytest.mark.parametrize("page", TOKEN_PAGES, ids=lambda p: p.stem)
def test_translations_use_the_same_numbers(page: Path) -> None:
    for language in ("en", "uz"):
        translated = page.with_suffix(f".{language}.md")
        assert _tokens(page) == _tokens(translated), translated.name


@pytest.mark.parametrize("page", TOKEN_PAGES, ids=lambda p: p.stem)
def test_no_result_is_typed_by_hand(page: Path) -> None:
    """На странице с токенами результат вида «−9.7R» руками не пишут."""
    if page.stem == "replay-trainer":
        return  # там +2.0R и −1.0R — объяснение R-кратного, а не замер
    for path in (page, page.with_suffix(".en.md"), page.with_suffix(".uz.md")):
        typed = re.findall(r"[+\-−]\d+\.\d+R", path.read_text(encoding="utf-8"))
        assert not typed, f"{path.name}: {typed} — поставь токен"


def test_every_token_has_a_value() -> None:
    missing = []
    for path in DOCS.rglob("*.md"):
        for token in _tokens(path):
            try:
                page_numbers.value(token)
            except KeyError:
                missing.append(f"{path.relative_to(DOCS)}: {token}")
    assert not missing, missing


def test_the_printed_guide_has_no_tokens() -> None:
    """PDF и DOCX собираются из этих файлов мимо хука."""
    for path in DOCS.glob("forex-guide*.md"):
        assert not _tokens(path), path.name


def _render(markdown: str) -> str:
    page = SimpleNamespace(file=SimpleNamespace(src_uri="tools/x.md"))
    return page_numbers.on_page_markdown(markdown, page=page, config=None, files=None)


def test_hook_fills_tokens_and_leaves_github_expressions_alone() -> None:
    assert _render("пар {{multipair.pairs}}") == "пар 8"
    assert _render("${{ secrets.TOKEN }}") == "${{ secrets.TOKEN }}"


def test_unknown_token_stops_the_build() -> None:
    with pytest.raises(page_numbers.PluginError, match="tools/x.md.*multipair.typo"):
        _render("{{multipair.typo}}")


def test_hook_works_without_pandas() -> None:
    """Сайт собирают джобы, где pandas не установлен."""
    code = (
        "import sys, runpy; sys.modules['pandas'] = None; "
        f"m = runpy.run_path({str(HOOK)!r}); "
        "[m['group'](name) for name in m['_GROUPS']]"
    )
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
