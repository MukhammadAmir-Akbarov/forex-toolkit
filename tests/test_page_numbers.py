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

import handbook_chapters
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "_mkdocs"
HOOK = ROOT / "hooks" / "page_numbers.py"

_spec = importlib.util.spec_from_file_location("page_numbers", HOOK)
page_numbers = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(page_numbers)


def number(token: str) -> float:
    return float(re.sub(r"[R%±]", "", page_numbers.value(token)).replace("−", "-"))


def _tokens(path: Path) -> Counter[str]:
    return Counter(page_numbers.TOKEN.findall(path.read_text(encoding="utf-8")))


def _places(path: Path) -> list[Counter[str]]:
    """Токены по местам: каждая ячейка таблицы и каждый абзац отдельно.

    Сравнение всей страницы сразу не заметило бы «помог» на месте «навредил».
    """
    parts = re.split(r"\n\s*\n|(?<!\\)\|", path.read_text(encoding="utf-8"))
    return [Counter(found) for found in map(page_numbers.TOKEN.findall, parts) if found]


TOKEN_PAGES = [
    page
    for page in sorted(DOCS.rglob("*.md"))
    if not page.name.endswith((".en.md", ".uz.md"))
    and any(_tokens(path) for path in page.parent.glob(f"{page.stem}*.md"))
]


def _volatility() -> dict[str, list[float]]:
    return page_numbers._load("market-analytics")["volatility"]["values"]


def _pairs() -> list[list[str]]:
    """Строки таблицы multipair: пара, перенос, своё лучшее."""
    rows = page_numbers.value("multipair.rows").replace("*", "").splitlines()
    return [[cell.strip() for cell in row.strip("|").split("|")] for row in rows]


def _daily_kinds(pair: str = "") -> list[str]:
    """Вид дневных эпизодов архива: u — рост, d — падение, s — боковик."""
    episodes = page_numbers._load("replay-episodes")["episodes"]
    return [e["cat"] for e in episodes if e["tf"] == "D1" and pair in e["pair"]]


def _overfitting_rows() -> list[dict]:
    return page_numbers._load("overfitting")["rows"]


def _history() -> dict:
    return page_numbers._load("long-history")


def _year(key: str, pick) -> str:
    """Год, где поле самое маленькое (pick=min) или самое большое (pick=max)."""
    return pick(_history()["years"], key=lambda row: row[key])["period"]


# (страница, фраза из русского текста, условие)
CLAIMS = [
    (
        "tools/strategy-ranking.md",
        "**предпоследняя на прошлом**",
        lambda: (
            page_numbers.value("strategies.rows").splitlines()[-2].endswith("→ 1 |")
        ),
    ),
    (
        "tools/strategy-ranking.md",
        "Своё место не сохранила ни одна стратегия",
        lambda: (
            not re.search(r"\| (\d+) → \1 \|", page_numbers.value("strategies.rows"))
        ),
    ),
    (
        "tools/strategy-ranking.md",
        "плюс превратился в минус",
        lambda: re.search(
            r"\| Three Soldiers \| \+[\d.]+R \| −",
            page_numbers.value("strategies.rows"),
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
        "tools/strategy-ranking.md",
        "**на будущем — ни\nодной**",
        lambda: number("strategies.paid.future") == 0,
    ),
    (
        "tools/strategy-ranking.md",
        "**больше всех сделок**",
        lambda: (
            max(
                page_numbers._load("strategies")["strategies"],
                key=lambda s: s["past"]["trades"] + s["future"]["trades"],
            )["name"]
            == "Breakout"
        ),
    ),
    (
        "tools/strategy-ranking.md",
        "забирает десятую часть риска",
        lambda: number("strategies.spread") == 1.5,
    ),
    (
        "tools/long-history.md",
        "Десять лет работы ушли **в ноль**",
        lambda: (
            abs(number("history.total")) < 3
            and number("history.to") - number("history.from") == 9
        ),
    ),
    (
        "tools/long-history.md",
        "**нового так и не было**",
        lambda: not _history()["no_high"]["ended"],
    ),
    (
        "tools/long-history.md",
        "**Худший год — 2019, самый тихий**",
        lambda: _year("total_r", min) == _year("day_range", min) == "2019",
    ),
    (
        "tools/long-history.md",
        "**вместе около нуля**",
        lambda: abs(number("history.march.r")) < 0.3,
    ),
    (
        "tools/long-history.md",
        "дала {{history.march.worst}}, обычный убыток по\nстопу",
        lambda: abs(number("history.march.worst") + 1) < 0.1,
    ),
    (
        "tools/long-history.md",
        "**в феврале 2025**: после выходных цена открылась сразу за стопом",
        lambda: _year("worst_r", min) == "2025" and number("history.worst") < -1.5,
    ),
    (
        "tools/long-history.md",
        "евро стал дешевле доллара",
        lambda: number("history.fall.low") < 1 and number("history.y2022.r") < 0,
    ),
    (
        "tools/long-history.md",
        "**больше четырёх лет**",
        lambda: (
            pd.Timestamp(_history()["drawdown"]["to"])
            - pd.Timestamp(_history()["drawdown"]["from"])
            > pd.Timedelta(days=4 * 365.25)
        ),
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
        "tools/multipair.md",
        "Заметную прибыль дали только четыре пары",
        lambda: sum(number(f"multipair.{row[0]}.r") > 5 for row in _pairs()) == 4,
    ),
    (
        "tools/multipair.md",
        "лишь второе место",
        lambda: _pairs()[1][0] == "EURUSD",
    ),
    (
        "tools/multipair.md",
        "то есть почти ноль",
        lambda: all(0 < number(f"multipair.{p}.r") < 2 for p in ("USDJPY", "AUDUSD")),
    ),
    (
        "tools/multipair.md",
        "закончила в минусе",
        lambda: _pairs()[-1][0] == "EURJPY" and _pairs()[-1][2].startswith("−"),
    ),
    (
        "tools/strategy-ranking.md",
        "она в минусе на обеих частях: последняя на прошлом, вторая на\nбудущем",
        lambda: re.fullmatch(
            r"\| London Open Range \| \*\*−[\d.]+R\*\* \| −[\d.]+R \| 6 → 2 \|",
            page_numbers.value("strategies.rows").splitlines()[-1],
        ),
    ),
    (
        "tools/position-management.md",
        "Все три разницы меньше своего",
        lambda: all(
            abs(number(f"archive.{plan}.gain")) < number(f"archive.{plan}.noise")
            for plan in ("be", "half", "trail")
        ),
    ),
    (
        "tools/position-management.md",
        "Безубыток помогал чаще, чем вредил",
        lambda: (
            number("archive.be.helped") > number("archive.be.hurt")
            and number("archive.be.gain") < 0
        ),
    ),
    (
        "tools/position-management.md",
        "С половиной наоборот",
        lambda: (
            number("archive.half.helped") < number("archive.half.hurt")
            and number("archive.half.gain") > 0
        ),
    ),
    (
        "tools/position-management.md",
        "один план не вывел его в плюс",
        lambda: all(
            number(f"archive.{name}") < 0
            for name in ("hold", "be.total", "half.total", "trail.total")
        ),
    ),
    (
        "tools/position-management.md",
        "этот минус меньше своего случайного разброса",
        lambda: abs(number("archive.hold")) < number("archive.hold.noise"),
    ),
    (
        "tools/replay-trainer.md",
        "преобладает боковик, а у GBPJPY трендов нет совсем",
        lambda: (
            _daily_kinds().count("s") > len(_daily_kinds()) / 2
            and set(_daily_kinds("GBPJPY")) == {"s"}
        ),
    ),
    (
        "tools/pattern-trainer.md",
        "**почти\nкак монетка**",
        lambda: abs(number("archive.hammer.rate") - 50) < 3,
    ),
    (
        "tools/pattern-trainer.md",
        "тоже держатся около половины",
        lambda: all(
            abs(number(f"archive.{key}.rate") - 50) < 6
            for key in ("shooting_star", "bullish_engulfing", "bearish_engulfing")
        ),
    ),
    # Котировки обновляются каждую неделю — пороги здесь мягче.
    (
        "tools/market-analytics.md",
        "Почти у всех пар пик приходится на 13:00–15:00 UTC",
        lambda: sum(h.index(max(h)) in (13, 14) for h in _volatility().values()) >= 6,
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
        assert _places(page) == _places(translated), translated.name
        if language == "en":  # порядок слов как в русском — сверяем и его
            assert list(_tokens(page)) == list(_tokens(translated)), translated.name


@pytest.mark.parametrize("page", TOKEN_PAGES, ids=lambda p: p.stem)
def test_no_result_is_typed_by_hand(page: Path) -> None:
    """На странице с токенами результат вида «−9.7R» руками не пишут.

    Целые R («цель 2R»), проценты и места тест не видит.
    """
    if page.stem == "replay-trainer":
        return  # там +2.0R и −1.0R — объяснение R-кратного, а не замер
    for path in (page, page.with_suffix(".en.md"), page.with_suffix(".uz.md")):
        typed = re.findall(r"[+\-−–]?\d+[.,]\d+R\b", path.read_text(encoding="utf-8"))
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
    """PDF и DOCX собираются из этих глав мимо хука."""
    for lang in ("ru", *handbook_chapters.LOCALES):
        for _, path in handbook_chapters.chapters(lang):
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
    for typo in (
        "{{ multipair.spread }}",
        "{{Multipair.spread}}",
        "{{multipair.spread}",
    ):
        with pytest.raises(page_numbers.PluginError, match="опечаткой"):
            _render(typo)


def test_hook_works_without_pandas() -> None:
    """Сайт собирают джобы, где pandas не установлен."""
    code = (
        "import sys, runpy; sys.modules['pandas'] = None; "
        f"m = runpy.run_path({str(HOOK)!r}); "
        "[m['group'](name) for name in m['_GROUPS']]"
    )
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
