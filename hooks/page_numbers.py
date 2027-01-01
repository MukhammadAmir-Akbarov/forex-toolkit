"""Числа замеров на страницах берутся из ``_mkdocs/data/*.json`` при сборке.

На странице стоит ``{{multipair.spread}}``, на сайт попадает ``65.6R``. Раньше
эти числа были вписаны руками на трёх языках: набор пересчитывали, а страница
продолжала говорить старое.

Расчёт тот же, что в пакете: берём его ``summarize()``. Пакет не импортируем
целиком — его ``__init__`` тянет pandas, а сайт собирается без него.

Незнакомое имя и лишние скобки ``{{`` останавливают сборку. Токены нельзя ставить в ``forex-guide*.md``:
PDF и DOCX собираются из этих файлов напрямую, мимо хука.
"""

from __future__ import annotations

import importlib
import json
import re
import sys
import types
from datetime import date
from functools import lru_cache
from math import sqrt
from pathlib import Path
from statistics import stdev

from mkdocs.exceptions import PluginError

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_mkdocs" / "data"

# Имя без пробелов внутри скобок: ``${{ secrets.X }}`` на страницах про GitHub
# Actions — это не наш токен.
TOKEN = re.compile(r"\{\{([a-z]+(?:\.\w+)+)\}\}")

_PACKAGE = "_fx_without_pandas"
SPREAD = 1.5  # пипсов: обычный счёт по EUR/USD, для примеров на страницах
_CONTEXT = 30  # свечей до решения, как в виджете position-management.js


def _module(name: str):
    """Модуль пакета без выполнения ``forex_toolkit/__init__.py``."""
    if _PACKAGE not in sys.modules:
        package = types.ModuleType(_PACKAGE)
        package.__path__ = [str(ROOT / "forex_toolkit")]
        sys.modules[_PACKAGE] = package
    return importlib.import_module(f"{_PACKAGE}.{name}")


def _load(name: str) -> dict:
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def _signed(value: float, digits: int = 1) -> str:
    return f"{value:+.{digits}f}".replace("-", "−")


def _r(value: float) -> str:
    return _signed(value) + "R"


def _slash(pair: str) -> str:
    return f"{pair[:3]}/{pair[3:]}"


def _multipair() -> dict[str, object]:
    summary = _module("multipair").summarize(_load("multipair"))
    results = sorted(summary.results, key=lambda r: -r.transferred_r)
    moved = sum(r.transferred_r for r in results)
    fitted = sum(r.own_best_r for r in results)
    rows = []
    for r in results:
        cell = _r(r.transferred_r)
        if r in (summary.best, summary.worst):
            cell = f"**{cell}**"
        name = f"**{r.pair}**" if r.pair == summary.home_pair else r.pair
        rows.append(f"| {name} | {cell} | {_r(r.own_best_r)} |")
    values: dict[str, object] = {
        "rows": "\n".join(rows),
        "pairs": summary.pairs,
        "profitable": summary.profitable,
        "own": summary.own_params_differ,
        "spread": f"{summary.spread:.1f}R",
        "best": _slash(summary.best.pair),
        "best_r": _r(summary.best.transferred_r),
        "worst": _slash(summary.worst.pair),
        "worst_r": _r(summary.worst.transferred_r),
        "moved": _r(moved),
        "fitted": _r(fitted),
        "ratio": f"{fitted / moved:.1f}",
        "trades_min": min(r.transferred_trades for r in results),
        "trades_max": max(r.transferred_trades for r in results),
    }
    for r in results:
        values[f"{r.pair}.r"] = _r(r.transferred_r)
        values[f"{r.pair}.trades"] = r.transferred_trades
    return values


def _strategies() -> dict[str, object]:
    document = _load("strategies")
    ranking = _module("strategy_ranking")
    summary = ranking.summarize(document)
    paid = ranking.summarize(document, spread=SPREAD).results
    breakout = next(s for s in document["strategies"] if s["name"] == "Breakout")
    halves = (breakout["past"], breakout["future"])
    results = summary.results
    past = sorted(results, key=lambda s: -s.past_r)
    future = sorted(results, key=lambda s: -s.future_r)
    rows = []
    for place, s in enumerate(past, 1):
        before, after = _r(s.past_r), _r(s.future_r)
        if s in (past[0], past[-1]):
            before = f"**{before}**"
        if s is future[0]:
            after = f"**{after}**"
        rows.append(
            f"| {s.name} | {before} | {after} | {place} → {future.index(s) + 1} |"
        )
    london = next(s for s in results if s.name.startswith("London"))

    def zero(spread: float | None) -> str:
        return "—" if spread is None else f"{spread:.1f}"

    return {
        "rows": "\n".join(rows),
        "count": summary.considered,
        "best_past_rank": summary.best_past_rank_future,
        "correlation": _signed(summary.rank_correlation, 2),
        "london_past": london.past_trades,
        "london_future": london.future_trades,
        "spread": SPREAD,
        "zero.rows": "\n".join(
            f"| {s.name} | {zero(s.past_zero)} | {zero(s.future_zero)} |" for s in past
        ),
        "paid.past": sum(s.past_r > 0 for s in paid),
        "paid.future": sum(s.future_r > 0 for s in paid),
        "breakout.trades": sum(half["trades"] for half in halves),
        "breakout.cost": f"{SPREAD * sum(half['r_per_pip'] for half in halves):.1f}R",
    }


def _history() -> dict[str, object]:
    document = _load("long-history")
    spread = document["meta"]["spread_pips"]
    years = {row["period"]: row for row in document["years"]}
    march = document["march_2020"]
    drawdown, no_high = document["drawdown"], document["no_high"]
    since, until = (date.fromisoformat(no_high[key]) for key in ("from", "to"))
    values: dict[str, object] = {
        "rows": "\n".join(
            f"| {year} | {row['trades']} | {_r(row['total_r'])} | {row['day_range']:.0f} |"
            for year, row in years.items()
        ),
        "from": document["meta"]["from"][:4],
        "to": document["meta"]["to"][:4],
        "trades": document["trades"],
        "year_min": min(row["trades"] for row in years.values()),
        "year_max": max(row["trades"] for row in years.values()),
        "worst": _r(min(row["worst_r"] for row in years.values())),
        "total": _r(document["total_r"]),
        "spread": spread,
        "stop": f"{document['median_stop']:.0f}",
        "cost": f"{spread * document['r_per_pip']:.1f}R",
        "nights": f"{document['nights_avg']:.0f}",
        "swap_half": f"{0.5 * document['r_per_night_pip']:.1f}R",
        "drawdown": f"{drawdown['r']:.1f}R",
        "drawdown.from": drawdown["from"][:7],
        "drawdown.to": drawdown["to"][:7],
        "drawdown.half": f"{drawdown['r'] * 0.5:.0f}%",
        "no_high.from": no_high["from"][:7],
        "no_high.years": f"{(until - since).days / 365.25:.0f}",
        "march.trades": march["trades"],
        "march.r": _r(march["total_r"]),
        "march.worst": _r(march["worst_r"]),
        "march.range": f"{march['day_range']:.0f}",
        "fall.open": f"{years['2022']['open']:.2f}",
        "fall.low": f"{years['2022']['low']:.2f}",
    }
    for year, row in years.items():
        values[f"y{year}.r"] = _r(row["total_r"])
        values[f"y{year}.range"] = f"{row['day_range']:.0f}"
    return values


def _overfitting() -> dict[str, object]:
    document = _load("overfitting")
    summary = _module("overfitting").summarize(document["rows"])
    return {
        "bars": f"{document['meta']['bars_total']:,}".replace(",", "\u00a0"),
        "count": summary.considered,
        "past_r": _r(summary.best_in.in_total_r),
        "past_trades": summary.best_in.in_trades,
        "future_r": _r(summary.best_in.out_total_r),
        "future_trades": summary.best_in.out_trades,
        "rank": summary.rank_out,
        "worse_than": summary.rank_out - 1,
        "median": _r(summary.median_out),
        "correlation": _signed(summary.correlation, 2),
    }


def _noise(per_episode: list[float]) -> str:
    """Предел для 90% случайных сумм; покупка и продажа эпизода — одно наблюдение."""
    return f"±{1.645 * stdev(per_episode) * sqrt(len(per_episode)):.0f}R"


def _archive() -> dict[str, object]:
    """Набор эпизодов: им пользуются тренажёры Replay, фигур и ведения сделки."""
    outcomes, management = _module("pattern_outcomes"), _module("position_management")
    document = _load("replay-episodes")
    series = [outcomes.decode_episode(episode) for episode in document["episodes"]]
    values: dict[str, object] = {
        "episodes": len(series),
        "candles": sum(len(candles) for candles in series),
        "pairs": ", ".join(document["pairs"]),
        "pairs_count": len(document["pairs"]),
        "sets": len(document["pairs"]) * len(document["timeframes"]),
        "per_set": len(series)
        // (len(document["pairs"]) * len(document["timeframes"])),
        "trades": len(series) * 2,
        "from": min(episode["t"][0] for episode in document["episodes"])[:7],
    }
    # Фигуры ищем в целых пунктах: после перевода в цены свеча ровно на границе
    # правила (тело — 10% диапазона) попадала в доджи или нет по ошибке округления.
    names = ("open", "high", "low", "close")
    pips = [[dict(zip(names, k)) for k in e["k"]] for e in document["episodes"]]
    for key, stats in outcomes.collect_stats(pips).items():
        values[f"{key}.found"] = stats.found
        values[f"{key}.worked"] = stats.worked
        values[f"{key}.rate"] = f"{stats.rate:.1%}"
    # Доджи считаем по всем свечам: collect_stats берёт только те, за которыми
    # есть ещё пять, и делить их число на весь архив нельзя.
    doji = sum(m.key == "doji" for c in pips for m in outcomes.find_patterns(c))
    values["doji.all"] = doji
    values["doji.share"] = f"{doji / values['candles']:.1%}"

    plans = {
        "be": management.Plan(breakeven_at=1.0),
        "half": management.Plan(partial_at=1.0),
        "trail": management.Plan(trail_r=1.0),
    }
    for key, plan in plans.items():
        comparisons, gains, holds = [], [], []
        for episode, candles in zip(document["episodes"], series):
            risk = episode["atr"] * episode["pip"]
            entry = candles[_CONTEXT - 1]["close"]
            pair = [
                management.compare(
                    candles,
                    entry_index=_CONTEXT - 1,
                    entry=entry,
                    stop=entry - sign * risk,
                    take=entry + sign * 2 * risk,
                    direction=direction,
                    plan=plan,
                )
                for direction, sign in (("long", 1), ("short", -1))
            ]
            comparisons += pair
            gains.append(sum(c.managed.total_r - c.plain.total_r for c in pair))
            holds.append(sum(c.plain.total_r for c in pair))
        verdict = management.summarize(comparisons)
        hold, total = round(verdict.plain_total, 1), round(verdict.managed_total, 1)
        values["hold"] = _r(hold)
        values["hold.noise"] = _noise(holds)
        values[f"{key}.total"] = _r(total)
        values[f"{key}.gain"] = _r(total - hold)  # сходится с соседними столбцами
        values[f"{key}.noise"] = _noise(gains)
        values[f"{key}.helped"] = verdict.helped
        values[f"{key}.hurt"] = verdict.hurt
    return values


NIGHT = (22, 23, 0, 1, 2, 3, 4, 5)  # часы UTC


def night_ratio(hours: list[float]) -> float:
    """Во сколько раз час пика шире среднего ночного часа."""
    return max(hours) / (sum(hours[h] for h in NIGHT) / len(NIGHT))


def _analytics() -> dict[str, object]:
    document = _load("market-analytics")
    volatility = document["volatility"]["values"]
    ratios = [night_ratio(hours) for hours in volatility.values()]
    values: dict[str, object] = {
        "from": document["meta"]["from"][:7],
        "to": document["meta"]["to"][:7],
        "pairs": len(volatility),
        "night_min": f"{min(ratios):.1f}",
        "night_max": f"{max(ratios):.1f}",
    }
    for pair, hours in volatility.items():
        values[f"peak.{pair}"] = f"{max(hours):.1f}"
        values[f"midnight.{pair}"] = f"{hours[0]:.1f}"
    matrix = document["correlations"]
    for pair, row in zip(matrix["pairs"], matrix["values"]):
        for other, value in zip(matrix["pairs"], row):
            values[f"corr.{pair}.{other}"] = f"{value:.2f}".replace("-", "−")
    return values


_GROUPS = {
    "multipair": _multipair,
    "strategies": _strategies,
    "history": _history,
    "overfitting": _overfitting,
    "archive": _archive,
    "analytics": _analytics,
}


@lru_cache(maxsize=None)
def group(name: str) -> dict[str, object]:
    return _GROUPS[name]() if name in _GROUPS else {}


def value(token: str) -> str:
    """Значение токена; ``KeyError``, если такого имени нет."""
    prefix, _, field = token.partition(".")
    return str(group(prefix)[field])


def on_pre_build(config) -> None:  # noqa: ARG001
    group.cache_clear()  # mkdocs serve: данные могли пересчитать между сборками


def on_page_markdown(markdown: str, *, page, config, files) -> str:  # noqa: ARG001
    def fill(match: re.Match[str]) -> str:
        try:
            return value(match[1])
        except KeyError:
            raise PluginError(
                f"{page.file.src_uri}: неизвестное число {match[0]} — "
                "имена в hooks/page_numbers.py"
            ) from None

    filled = TOKEN.sub(fill, markdown)
    broken = re.search(r"(?<!\$)\{\{.{0,40}", filled)
    if broken:
        raise PluginError(f"{page.file.src_uri}: токен с опечаткой: {broken[0]}")
    return filled
