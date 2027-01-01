"""Быстрая сверка расчётов виджетов с Python — без браузера.

Зачем: та же сверка через Playwright поднимает браузер ради одного числа, и
135 браузерных сценариев идут три с половиной минуты. Сами расчёты браузер не
требуют: они не трогают DOM и уже выставлены наружу как ``window.__fx*``.
Здесь виджет выполняется в песочнице Node (``tests/widget_sandbox.mjs``) и
отвечает за миллисекунды.

Браузерные сверки при этом остаются: они проверяют другое — что виджет вообще
подключился к странице, отрисовал результат и перевёл интерфейс. Разделение
такое: **здесь арифметика, там страница.**

Если Node не установлен, тесты пропускаются: у пакета нет и не должно быть
зависимости от него.
"""

from __future__ import annotations

import errno
import json
import shutil
import subprocess
from math import comb
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SANDBOX = ROOT / "tests" / "widget_sandbox.mjs"
WIDGETS = ROOT / "_mkdocs" / "javascripts" / "widgets"

pytestmark = pytest.mark.skipif(
    shutil.which("node") is None, reason="нет node — быстрые сверки пропускаем"
)


def call(widget: str, function: str, *args, locale: str = "ru"):
    """Зовёт функцию виджета в песочнице Node и возвращает её результат.

    Аргументы уходят через stdin, а не через командную строку: сверка на полном
    архиве свечей занимает 278 КБ, а в Linux один аргумент командной строки
    ограничен 128 КБ. На macOS такого предела нет — поэтому первая версия
    проходила локально и падала в CI на всех ubuntu-джобах сразу.
    """
    completed = subprocess.run(
        ["node", str(SANDBOX), str(WIDGETS / f"{widget}.js"), function, "-", locale],
        input=json.dumps(list(args)),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert completed.returncode == 0, completed.stderr
    payload = json.loads(completed.stdout)
    assert "error" not in payload, f"{widget}.{function}: {payload['error']}"
    return payload["result"]


# ─────────────────────────── Годовой итог для декларации ───────────────────

TAX_CASES = {
    "прибыльный год": [
        {"date": "2025-02-03", "pnl": 300.0},
        {"date": "2025-07-19", "pnl": -120.0},
        {"date": "2025-12-30", "pnl": 45.5},
    ],
    "убыточный год": [
        {"date": "2025-01-05", "pnl": -200.0},
        {"date": "2025-03-11", "pnl": 50.0},
    ],
    "битые записи": [
        {"date": "2025-04-04", "pnl": 80.0},
        {"date": "2025-04-05", "pnl": None},
        {"date": "не дата", "pnl": 999.0},
    ],
    "пустой журнал": [],
}


@pytest.mark.parametrize("name", list(TAX_CASES), ids=list(TAX_CASES))
def test_tax_summary_matches_python(name: str) -> None:
    from forex_toolkit.tax_summary import summarize_all

    trades = TAX_CASES[name]
    got = call("journal-money", "__fxTaxSummary", trades)
    expected = [year.as_dict() for year in summarize_all(trades)]

    assert len(got) == len(expected), f"{name}: разное число лет"
    for browser, python in zip(got, expected):
        assert browser["year"] == python["year"]
        assert browser["trades"] == python["trades"]
        for field in ("profit", "loss", "net", "taxable", "tax"):
            assert round(browser[field], 2) == python[field], f"{name}: {field}"


# ─────────────────────────── Дорогие привычки ──────────────────────────────


def trade(day, pnl, rules="yes", emotion="calm", pair="EURUSD", setup="a"):
    return {
        "date": f"2026-03-{day:02d}",
        "pnl": pnl,
        "rules": rules,
        "emotion": emotion,
        "pair": pair,
        "setup": setup,
    }


HABIT_CASES = {
    "нарушение плана": (
        [trade(i, 10.0) for i in range(1, 7)]
        + [trade(i, -30.0, rules="no") for i in range(10, 14)]
    ),
    "эмоция и пара": (
        [trade(i, 12.0) for i in range(1, 8)]
        + [trade(i, -25.0, emotion="fomo", pair="GBPJPY") for i in range(10, 14)]
    ),
    "чистый месяц": [trade(i, 5.0) for i in range(1, 12)],
    "норма из двух сделок — не норма": (
        [trade(i, -5.0, rules="no", pair="GBPJPY") for i in range(1, 7)]
        + [trade(i, 900.0) for i in range(20, 22)]
    ),
    "вред важнее суммы": (
        [trade(i, -1.0, pair="AUDUSD") for i in range(1, 4)]
        + [trade(i, 0.5, pair="GBPJPY") for i in range(4, 24)]
        + [trade(i, 20.0) for i in range(4, 24)]
    ),
    "две сделки — не привычка": (
        [trade(i, 8.0) for i in range(1, 10)]
        + [trade(i, -500.0, rules="no") for i in range(20, 22)]
    ),
}


@pytest.mark.parametrize("name", list(HABIT_CASES), ids=list(HABIT_CASES))
def test_habits_match_python(name: str) -> None:
    from forex_toolkit.habits import expensive_habits

    trades = HABIT_CASES[name]
    got = call("journal-money", "__fxHabits", trades, 3)
    expected = [habit.as_dict() for habit in expensive_habits(trades, limit=3)]

    assert len(got) == len(expected), f"{name}: разное число привычек"
    for browser, python in zip(got, expected):
        assert browser["key"] == python["key"]
        assert browser["trades"] == python["trades"]
        for field in ("total", "avg_with", "avg_without", "cost"):
            assert round(browser[field], 2) == python[field], f"{name}: {field}"


# ─────────────────────────── Капитал для жизни ─────────────────────────────

LIVING_CASES = [
    (500.0, 0.015, 6, 1000.0, 200.0),
    (300.0, 0.01, 3, 0.0, 100.0),
    (1000.0, 0.03, 12, 5000.0, 500.0),
    (200.0, 0.005, 0, 0.0, 0.0),
]


@pytest.mark.parametrize(
    "case", LIVING_CASES, ids=[f"${c[0]:.0f}" for c in LIVING_CASES]
)
def test_living_capital_matches_python(case) -> None:
    from forex_toolkit.living_capital import plan_for

    need, monthly_return, buffer_months, start, add = case
    got = call(
        "living-capital",
        "__fxLivingCapital",
        need,
        monthly_return,
        buffer_months,
        start,
        add,
    )
    expected = plan_for(
        monthly_need=need,
        monthly_return=monthly_return,
        buffer_months=buffer_months,
        start=start,
        monthly_add=add,
    ).as_dict()

    for field in ("gross_needed", "required_capital", "buffer", "total_needed"):
        assert round(got[field], 2) == expected[field], field
    assert got["months_to_reach"] == expected["months_to_reach"]


# ─────────────────────────── Месяцы журнала ────────────────────────────────


def test_months_match_python() -> None:
    from forex_toolkit.habits import months_in

    trades = [
        {"date": "2026-03-01"},
        {"date": "2026-01-15"},
        {"date": "не дата"},
        {"date": "2025-12-31"},
    ]
    assert call("journal-money", "__fxMonths", trades) == months_in(trades)


@pytest.mark.parametrize(
    ("value", "pnl", "expected"),
    [
        ("Win", None, "win"),
        ("open", 0, "open"),
        ("opened", 5, "open"),
        ("", None, "open"),
        ("", 0, "be"),
        ("", -3, "loss"),
    ],
)
def test_trade_outcome_matches_python(value, pnl, expected) -> None:
    """Сделка без результата открыта, а не закрыта в безубыток."""
    from forex_toolkit.coach import _outcome

    row = {"outcome": value, "result_usd": "" if pnl is None else pnl}
    assert _outcome(row) == expected
    assert call("journal", "__fxOutcome", value, pnl) == expected


# ─────────────── Ручная запись, отметки и счёт в журнале ───────────────────


def manual(**fields):
    base = {"pair": "eur/usd", "direction": "short", "date": "2026-12-30"}
    return call("journal-entry", "__fxManualTrade", {**base, **fields}, "2026-12-31")


def test_manual_trade_becomes_a_journal_row() -> None:
    in_r = manual(r="-1", rules="no", emotion="fomo", account="demo", note=" рано ")
    in_usd = manual(usd="12,5")
    first, second = call("journal", "__fxPlanRows", [in_r["plan"], in_usd["plan"]])

    assert (first["pair"], first["outcome"], first["r"]) == ("EURUSD", "loss", -1)
    assert first["pnl"] is None, "суммы не было, а журнал её выдумал"
    assert (first["rules"], first["emotion"]) == ("no", "fomo")
    assert (first["account"], first["note"]) == ("demo", "рано")
    assert (second["pnl"], second["rValid"], second["rules"]) == (12.5, False, "")
    assert second["account"] == "", "счёт не указан, угадывать нельзя"

    assert manual()["error"] == "usd"
    assert manual(usd="5", r="-1")["error"] == "r"
    assert manual(usd="5", date="2027-01-01")["error"] == "date"


def mt5(ticket, pnl=5.0, **extra):
    return {"id": ticket, "pair": "EURUSD", "pnl": pnl, "source": "mt5"} | extra


def test_repeated_import_keeps_marks_and_other_accounts() -> None:
    marked = mt5("1", marked=True, rules="no", emotion="fomo", account="real")
    old = [marked, mt5("2", account=""), mt5("3", account="demo")]
    bare = [mt5("1", rules="", emotion=""), mt5("4", rules="", emotion="")]

    merged = call("journal", "__fxMergeImport", old, bare, "")
    rows = {row["id"]: row for row in merged["rows"]}
    assert sorted(rows) == ["1", "2", "3", "4"] and len(merged["rows"]) == 4
    assert [rows["1"][k] for k in ("rules", "emotion", "account")] == [
        "no",
        "fomo",
        "real",
    ]
    assert rows["2"]["account"] == "" and rows["3"]["account"] == "demo"

    # CSV заменяет прежний импорт своего счёта, чужой не трогает.
    csv = [{"date": "2026-12-01", "pair": "GBPUSD", "pnl": 1.0, "source": "csv"}]
    replaced = call("journal", "__fxMergeImport", old, csv, "real")
    assert [row.get("id") for row in replaced["rows"]] == ["2", "3", None]
    assert replaced["lost"] == 1 and replaced["rows"][-1]["account"] == "real"


def test_account_comparison_matches_python() -> None:
    from forex_toolkit.habits import compare_accounts

    def row(account, outcome, r, rules="", known=True):
        return {
            "account": account,
            "outcome": outcome,
            "r": r,
            "rValid": known,
            "rules": rules,
        }

    trades = (
        [row("demo", "win", 2.0, "yes")] * 20
        + [row("demo", "loss", -1.0, "no")] * 15
        + [row("real", "loss", -1.0, "yes"), row("real", "be", 0.0)]
        + [row("real", "win", 0.0, known=False), row("real", "open", 0.0)]
        + [row("", "win", 5.0), {"outcome": "win", "r": 1.0}]
    )
    got = call("account-compare", "__fxCompareAccounts", trades)
    expected = compare_accounts(trades)
    assert got["unassigned"] == expected["unassigned"] == 2
    assert got["small"] is expected["small"] is True
    assert got["noise"] == pytest.approx(expected["noise"])
    for account in ("demo", "real"):
        assert got[account] == pytest.approx(expected[account])
    assert expected["real"]["trades"] == 3 and expected["real"]["win_rate"] == 50
    assert expected["real"]["avg_r"] == -0.5
    assert call("account-compare", "__fxCompareAccounts", []) == compare_accounts([])


def test_month_report_matches_python() -> None:
    from forex_toolkit.habits import month_report, trades_of_month

    def row(outcome, r, pnl, rules="", known=True, date="2026-05-04"):
        base = {"date": date, "outcome": outcome, "r": r, "pnl": pnl}
        return base | {"rValid": known, "rules": rules}

    trades = [
        row("loss", -1.0, -10.0, "no"),
        row("be", 0.0, 0.0, "yes"),
        row("loss", 0.0, -7.5, known=False),
        row("loss", -1.2, None),
        row("win", 2.0, 20.0, "yes"),
        row("loss", -1.0, -10.0, "yes"),
        row("loss", -9.0, -90.0, date="2026-06-01"),
    ]
    expected = month_report(trades, "2026-05")
    got = call("journal", "__fxMetrics", trades_of_month(trades, "2026-05"))
    assert [got[key] for key in ("trades", "worstStreak")] == [6, 3]
    assert [expected[key] for key in ("trades", "worst_streak")] == [6, 3]
    for js, python in (
        ("totalR", "total_r"),
        ("pnl", "pnl"),
        ("winRate", "win_rate"),
        ("discipline", "rules_share"),
    ):
        assert got[js] == pytest.approx(expected[python]), js
    assert expected["pnl"] == -7.5 and expected["rules_share"] == 75


def stop_rules(trades, losses, limit):
    """Расчёт в браузере; заодно сверяет его с Python."""
    from backtest import replay_stop_rules

    got = call("journal-report", "__fxStopRules", trades, losses, limit)
    expected = replay_stop_rules(trades, losses, limit)
    assert len(got["days"]) == len(expected["days"])
    for left, right in zip(
        [*got["days"], got["avoided"], got["missed"]],
        [*expected["days"], expected["avoided"], expected["missed"]],
    ):
        assert left.pop("date", None) == right.pop("date", None)
        assert left == pytest.approx(right)
    return got


def test_stop_rules_replay_matches_risk_guardian() -> None:
    import random

    def trade(date, time, outcome, r, close=""):
        row = {"date": date, "time": time, "outcome": outcome, "close_time": close}
        return row | {"r": r, "pnl": r * 10}

    day, closed = "2026-05-04", "2026.05.04 12:00:00"
    trades = [
        trade(day, "9:30", "loss", -1.0, closed),
        trade(day, "10:00", "loss", -1.0, closed),
        # Открыта до сигнала «стоп» — правило её не отменяет.
        trade(day, "11:00", "loss", -1.0, closed),
        trade(day, "13:00", "loss", -1.0),
        trade(day, "14:00", "win", 3.0),
        # Назавтра торговля продолжается.
        trade("2026-05-05", "09:00", "win", 2.0),
    ]
    for losses, limit in ((3, None), (None, 3), (3, 3)):
        got = stop_rules(trades, losses, limit)
        assert got["avoided"] == {"trades": 1, "r": 1, "pnl": 10}
        assert got["missed"] == {"trades": 1, "r": 3, "pnl": 30}
    assert stop_rules(trades, None, None)["days"] == []
    # Правило может и отрезать прибыль, ничего не сберёгши.
    cut = stop_rules(trades, 4, None)
    assert cut["avoided"]["trades"] == 0 and cut["missed"]["r"] == 3

    dice = random.Random(7)
    journal = []
    for _ in range(400):
        date = f"2026-{dice.randint(1, 3):02}-{dice.randint(1, 28):02}"
        hour, r = dice.randint(0, 20), dice.choice([-1.0, -0.7, 0.0, 1.5])
        time = dice.choice(["", f"{hour}:05", f"{hour:02}:05:30"])
        close = dice.choice(["", f"{date} {hour + 3:02}:00", "2026-04-01", "?"])
        outcome = "win" if r > 0 else "loss" if r < 0 else "be"
        journal.append(trade(date, time, outcome, r, close))
    for losses, limit in ((3, 2), (2, None), (None, 1.5)):
        assert stop_rules(journal, losses, limit)["days"]


# ─────────────────────────── Сама песочница ────────────────────────────────


def test_sandbox_reports_a_missing_function_instead_of_passing() -> None:
    """Опечатка в имени должна валить тест, а не тихо возвращать пустоту."""
    completed = subprocess.run(
        ["node", str(SANDBOX), str(WIDGETS / "journal.js"), "__fxНетТакой", "[]", "ru"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    payload = json.loads(completed.stdout)
    assert "error" in payload and "не объявлена" in payload["error"]


def test_a_command_line_too_long_never_passes_quietly() -> None:
    """Длинный аргумент обязан отвергаться — но отказывают разные слои.

    Сверка на полном архиве занимает 278 КБ. В Linux один аргумент командной
    строки ограничен 128 КБ: там процесс даже не запускается, `execve` отдаёт
    E2BIG. В macOS предела нет, и молчаливый проход как раз и был причиной
    того, что сверка зеленела локально и валила все ubuntu-джобы сразу —
    поэтому песочница отказывает сама.

    Годится любой из двух отказов. Не годится третий исход: тихо посчитать.
    """
    oversized = json.dumps([[{"date": "2025-01-01", "pnl": 1.0}] * 4000])
    command = [
        "node",
        str(SANDBOX),
        str(WIDGETS / "journal-money.js"),
        "__fxTaxSummary",
        oversized,
        "ru",
    ]
    try:
        completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
    except OSError as error:  # Linux: до Node дело не доходит
        assert error.errno == errno.E2BIG, error
        return

    payload = json.loads(completed.stdout)  # macOS: отказывает песочница
    assert "stdin" in payload.get("error", ""), payload


def test_sandbox_takes_a_payload_larger_than_the_command_line_limit() -> None:
    """А через stdin тот же объём обязан проходить — иначе сверять нечем."""
    trades = [{"date": "2025-01-01", "pnl": 1.0}] * 4000
    assert len(json.dumps([trades]).encode()) > 131_072, "набор перестал быть большим"
    assert call("journal-money", "__fxTaxSummary", trades)[0]["trades"] == 4000


def test_sandbox_runs_every_widget_that_exposes_logic() -> None:
    """Если виджет перестанет выполняться вне браузера, узнаем сразу."""
    for widget, function in (
        ("journal-money", "__fxTaxSummary"),
        ("journal-money", "__fxHabits"),
        ("journal", "__fxMergeImport"),
        ("journal-entry", "__fxManualTrade"),
        ("journal-report", "__fxStopRules"),
        ("living-capital", "__fxLivingCapital"),
        ("trade-desk", "__fxRiskBudget"),
    ):
        completed = subprocess.run(
            ["node", str(SANDBOX), str(WIDGETS / f"{widget}.js"), function, "[]", "ru"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        payload = json.loads(completed.stdout)
        assert "виджет не выполнился" not in payload.get("error", ""), (
            f"{widget}: {payload.get('error')}"
        )


# ─────────────────────── Свечные паттерны и их исход ────────────────────────
# Проверяем не только совпадение, но и то, что тренажёр не приукрашивает:
# доля отработавших должна оставаться около половины.


def _archive_series():
    from forex_toolkit.pattern_outcomes import decode_episode

    episodes = json.loads(
        (ROOT / "_mkdocs" / "data" / "replay-episodes.json").read_text(encoding="utf-8")
    )["episodes"]
    return [decode_episode(episode) for episode in episodes]


def test_pattern_stats_match_python_on_the_real_archive():
    from forex_toolkit.pattern_outcomes import collect_stats

    series = _archive_series()
    got = call("pattern-trainer", "__fxPatternStats", series, 5)
    expected = {key: stat.as_dict() for key, stat in collect_stats(series).items()}

    assert set(got) == set(expected), "разный набор паттернов"
    for key, python in expected.items():
        browser = got[key]
        assert browser["found"] == python["found"], f"{key}: разное число находок"
        assert browser["worked"] == python["worked"], (
            f"{key}: разное число отработавших"
        )
        assert browser["flat"] == python["flat"], f"{key}: разное число ничьих"
        assert round(browser["rate"], 4) == python["rate"], f"{key}: разная доля"


def test_browser_finds_the_same_patterns_in_a_single_series():
    from forex_toolkit.pattern_outcomes import find_patterns

    candles = _archive_series()[0]
    got = call("pattern-trainer", "__fxFindPatterns", candles)
    expected = [{"index": m.index, "key": m.key} for m in find_patterns(candles)]

    assert got == expected


@pytest.mark.parametrize("index", [10, 20, 30])
def test_outcome_matches_python(index: int) -> None:
    from forex_toolkit.pattern_outcomes import outcome_after

    candles = _archive_series()[0]
    got = call("pattern-trainer", "__fxPatternOutcome", candles, index, 5)

    assert got == outcome_after(candles, index, horizon=5)


# ──────────────────── Переобучение: браузер == пакет ───────────────────────


def _overfit_rows() -> list[dict]:
    path = ROOT / "_mkdocs" / "data" / "overfitting.json"
    return json.loads(path.read_text(encoding="utf-8"))["rows"]


def test_overfitting_summary_matches_python() -> None:
    """Вывод страницы — это число. Оно обязано совпасть с пакетом до знака."""
    from forex_toolkit.overfitting import summarize

    rows = _overfit_rows()
    got = call("overfitting", "__fxOverfitSummary", rows, 20)
    expected = summarize(rows, min_trades=20)

    assert expected is not None
    assert got["considered"] == expected.considered
    assert got["rank_out"] == expected.rank_out
    assert round(got["median_out"], 3) == round(expected.median_out, 3)
    assert round(got["mean_out"], 3) == round(expected.mean_out, 3)
    assert round(got["correlation"], 6) == round(expected.correlation, 6)
    assert round(got["degradation"], 3) == round(expected.degradation, 3)
    assert got["beat_median"] == expected.beat_median
    assert got["best_in"]["params"] == expected.best_in.params
    assert got["best_out"]["params"] == expected.best_out.params


def test_overfitting_thin_samples_are_dropped_in_the_browser_too() -> None:
    """Фильтр по числу сделок обязан работать в обоих зеркалах одинаково."""
    from forex_toolkit.overfitting import summarize

    rows = [
        {
            "params": {"rr": 1},
            "in": {"total_r": 99.0, "trades": 2},
            "out": {"total_r": 99.0, "trades": 2},
        },
        {
            "params": {"rr": 2},
            "in": {"total_r": 10.0, "trades": 50},
            "out": {"total_r": 3.0, "trades": 50},
        },
    ]
    got = call("overfitting", "__fxOverfitSummary", rows, 20)
    expected = summarize(rows, min_trades=20)
    assert got["considered"] == expected.considered == 1
    assert got["best_in"]["params"] == expected.best_in.params == {"rr": 2}


def test_overfitting_correlation_matches_python() -> None:
    from forex_toolkit.overfitting import correlation

    for xs, ys in (
        ([1.0, 2.0, 3.0], [2.0, 4.0, 6.0]),
        ([1.0, 2.0, 3.0], [6.0, 4.0, 2.0]),
        ([1.0, 1.0, 1.0], [3.0, 7.0, 11.0]),
        ([3.0, -1.0, 4.0, 1.5], [2.0, 2.5, -3.0, 0.0]),
    ):
        got = call("overfitting", "__fxOverfitCorrelation", xs, ys)
        assert round(got, 9) == round(correlation(xs, ys), 9), (xs, ys)


# ────────────── Перенос между парами: браузер == пакет ─────────────────────


def test_multipair_summary_matches_python() -> None:
    from forex_toolkit.multipair import summarize

    document = json.loads(
        (ROOT / "_mkdocs" / "data" / "multipair.json").read_text(encoding="utf-8")
    )
    got = call("multipair", "__fxMultiPair", document, 20)
    expected = summarize(document, min_trades=20)

    assert expected is not None
    for field in ("pairs", "measurable", "thin", "profitable", "own_params_differ"):
        assert got[field] == getattr(expected, field), field
    assert got["best"]["pair"] == expected.best.pair
    assert got["worst"]["pair"] == expected.worst.pair
    assert round(got["median_r"], 3) == round(expected.median_r, 3)
    assert round(got["spread"], 3) == round(expected.spread, 3)


def test_multipair_keeps_thin_pairs_out_of_the_numbers_in_the_browser_too() -> None:
    """Пара с четырьмя сделками не должна становиться результатом ни там, ни там."""
    from forex_toolkit.multipair import summarize

    document = {
        "meta": {"home_pair": "EURUSD", "home_params": {"rr": 3.0}},
        "pairs": [
            {
                "pair": "EURUSD",
                "transferred": {"total_r": 20.0, "trades": 100},
                "own_best": {"params": {"rr": 3.0}, "result": {"total_r": 20.0}},
            },
            {
                "pair": "USDJPY",
                "transferred": {"total_r": 4.0, "trades": 4},
                "own_best": {"params": {}, "result": {}},
            },
        ],
    }
    got = call("multipair", "__fxMultiPair", document, 20)
    expected = summarize(document, min_trades=20)

    assert got["thin"] == expected.thin == 1
    assert got["profitable"] == expected.profitable == 1
    assert got["worst"]["pair"] == expected.worst.pair == "EURUSD"
    assert got["results"][1]["own_best_r"] is None


# ──────────── Устойчивость рейтинга стратегий: браузер == пакет ────────────


def test_strategy_ranking_matches_python() -> None:
    from forex_toolkit.strategy_ranking import summarize

    document = json.loads(
        (ROOT / "_mkdocs" / "data" / "strategies.json").read_text(encoding="utf-8")
    )
    got = call("strategy-ranking", "__fxStrategyRanking", document, 20)
    expected = summarize(document, min_trades=20)

    assert expected is not None
    for field in ("considered", "kept_place", "skipped", "best_past_rank_future"):
        assert got[field] == getattr(expected, field), field
    assert got["best_past"]["name"] == expected.best_past.name
    assert got["best_future"]["name"] == expected.best_future.name
    assert round(got["rank_correlation"], 6) == round(expected.rank_correlation, 6)
    assert got["order_held"] == expected.order_held


def test_spread_in_the_ranking_matches_python_and_the_simulator() -> None:
    """Ползунок вычитает спред из суммы, симулятор — из каждой сделки."""
    import pandas as pd
    from strategy_scan import _measure

    from forex_toolkit.strategy_ranking import summarize

    path = ROOT / "_mkdocs" / "data" / "strategies.json"
    document = json.loads(path.read_text(encoding="utf-8"))
    for spread in (0.5, 1.5, 3.0):
        got = call("strategy-ranking", "__fxStrategyRanking", document, 20, spread)
        expected = summarize(document, min_trades=20, spread=spread)
        assert got["results"] == [
            pytest.approx(r.as_dict(), abs=1e-3) for r in expected.results
        ]
        assert round(got["rank_correlation"], 6) == round(expected.rank_correlation, 6)

    # Три сделки: обычный стоп, гэп за стоп и цель. Стопы разные — 10, 20 и 5 пипсов.
    from backtest import simulate
    from strategy import Direction, Signal

    bars = [(1.1, 1.1, 1.1), (1.1, 1.1, 1.0985), (1.1, 1.1, 1.1), (1.095, 1.096, 1.094)]
    bars += [(1.1, 1.1, 1.1), (1.1, 1.102, 1.1)]
    frame = pd.DataFrame(bars, columns=["open", "high", "low"])
    frame["close"] = frame["open"]
    signals = [
        Signal(i, i, Direction.LONG, 1.1, 1.1 - stop, 1.1 + 2 * stop, 0, 2, "")
        for i, stop in ((0, 0.0010), (2, 0.0020), (4, 0.0005))
    ]
    half = _measure(frame, lambda df, pip_size: signals, 0.0001)
    paid = simulate(frame, signals, pip_size=0.0001, spread_pips=1.5)
    assert half["trades"] == 3 and half["total_r"] == pytest.approx(-1 - 2.5 + 2)
    assert sum(t.pnl_r for t in paid) == pytest.approx(
        half["total_r"] - 1.5 * half["r_per_pip"], abs=1e-3
    )


def test_rank_correlation_matches_python_including_ties() -> None:
    """Равные значения — место, где зеркала легче всего разъезжаются."""
    from forex_toolkit.strategy_ranking import rank_correlation

    for xs, ys in (
        ([3.0, 2.0, 1.0], [30.0, 20.0, 10.0]),
        ([3.0, 2.0, 1.0], [10.0, 20.0, 30.0]),
        ([5.0, 5.0, 1.0], [1.0, 2.0, 3.0]),
        ([1.0, 1.0, 1.0], [3.0, 2.0, 1.0]),
        ([2.0, -4.6, 16.6, 22.2], [13.1, 11.9, -10.5, -8.3]),
    ):
        got = call("strategy-ranking", "__fxRankCorrelation", xs, ys)
        assert round(got, 9) == round(rank_correlation(xs, ys), 9), (xs, ys)


# ─────────── Ведение открытой позиции: браузер == пакет ────────────────────

# Сделка-линейка: вход 100, стоп 90 (риск 10), цель 120 (+2R).
_PM_TRADE = {"entryIndex": 0, "entry": 100.0, "stop": 90.0, "take": 120.0}


def _bar(high, low, close=None, open_=None):
    opened = min(max(100, low), high) if open_ is None else open_
    return {"open": opened, "high": high, "low": low, "close": close or low}


PM_CASES = {
    "цель": ([_bar(100, 100, 100), _bar(125, 99)], {}),
    "стоп": ([_bar(100, 100, 100), _bar(105, 85)], {}),
    "и стоп, и цель в одной свече": ([_bar(100, 100, 100), _bar(125, 85)], {}),
    "безубыток спас": (
        [_bar(100, 100, 100), _bar(112, 99), _bar(101, 95, 96)],
        {"breakeven_at": 1},
    ),
    "половина и стоп": (
        [_bar(100, 100, 100), _bar(112, 99), _bar(105, 85)],
        {"partial_at": 1, "partial_fraction": 0.5},
    ),
    "трейл": (
        [_bar(100, 100, 100), _bar(115, 99), _bar(116, 104)],
        {"trail_r": 1},
    ),
    "таймаут": ([_bar(100, 100, 100), _bar(105, 99, 104)], {}),
    "гэп за стоп": ([_bar(100, 100, 100), _bar(88, 84, 86, open_=85)], {}),
    "гэп за безубыток": (
        [_bar(100, 100, 100), _bar(112, 99, 108), _bar(97, 94, 95, open_=96)],
        {"breakeven_at": 1},
    ),
    "безубыток задет внутри свечи": (
        [_bar(100, 100, 100), _bar(112, 97, 98), _bar(97, 94, 95, open_=96)],
        {"breakeven_at": 1},
    ),
}


@pytest.mark.parametrize("name", list(PM_CASES), ids=list(PM_CASES))
def test_position_management_matches_python(name: str) -> None:
    from forex_toolkit.position_management import Plan, simulate

    candles, plan = PM_CASES[name]
    got = call(
        "position-management",
        "__fxManagePosition",
        candles,
        dict(_PM_TRADE, direction="long", plan=plan),
    )
    expected = simulate(
        candles,
        entry_index=0,
        entry=100.0,
        stop=90.0,
        take=120.0,
        direction="long",
        plan=Plan(**plan),
    )

    assert expected is not None
    assert round(got["total_r"], 6) == round(expected.total_r, 6), name
    assert got["reason"] == expected.reason, name
    assert got["moved_to_breakeven"] == expected.moved_to_breakeven, name
    assert got["partial_taken"] == expected.partial_taken, name


def test_position_management_verdict_matches_python() -> None:
    """Свод по многим сделкам — то число, ради которого страница написана."""
    from forex_toolkit.position_management import Plan, compare, summarize

    plan = {"breakeven_at": 1}
    sets = [candles for candles, _ in PM_CASES.values()]

    browser = []
    for candles in sets:
        got = call(
            "position-management",
            "__fxComparePosition",
            candles,
            dict(_PM_TRADE, direction="long", plan=plan),
        )
        if got:
            browser.append(got)
    got_verdict = call("position-management", "__fxManageVerdict", browser)

    expected = summarize(
        [
            c
            for c in (
                compare(
                    candles,
                    entry_index=0,
                    entry=100.0,
                    stop=90.0,
                    take=120.0,
                    direction="long",
                    plan=Plan(**plan),
                )
                for candles in sets
            )
            if c
        ]
    )

    assert expected is not None
    assert got_verdict["trades"] == expected.trades
    assert got_verdict["helped"] == expected.helped
    assert got_verdict["hurt"] == expected.hurt
    assert got_verdict["same"] == expected.same
    assert round(got_verdict["difference"], 6) == round(expected.difference, 6)


# ─────────────────────────── Тренажёр стакана: везение или умение ──────────


def _coin(hits: int, rounds: int) -> float:
    """Шанс монетки угадать не меньше ``hits`` раз."""
    return sum(comb(rounds, k) for k in range(hits, rounds + 1)) / 2**rounds


@pytest.mark.parametrize("locale", ["ru", "en", "uz"])
def test_dom_trainer_calls_only_rare_luck_a_skill(locale: str) -> None:
    """«Умение» — только то, что монетка повторяет реже раза из двадцати."""
    verdict = {
        hits: call("dom-trainer", "__fxDomVerdict", hits, locale=locale)
        for hits in range(11)
    }
    great = [hits for hits in verdict if verdict[hits] == verdict[10]]
    assert all(_coin(hits, 10) < 0.05 for hits in great)
    assert verdict[7] not in (verdict[10], verdict[6])

    suffix = "" if locale == "ru" else f".{locale}"
    page = (ROOT / f"_mkdocs/tools/dom-trainer{suffix}.md").read_text(encoding="utf-8")
    for hits, rounds in ((7, 10), (8, 10), (9, 10), (20, 30)):
        assert f"{_coin(hits, rounds):.1%}" in page, f"{hits} из {rounds}"


# ─────────────────────────── Кабинет: сколько учебника прочитано ───────────

CHAPTERS = ["docs/pips/", "practice/news/", "uz/law-faq/"]


@pytest.mark.parametrize("home", ["/", "/en/", "/uz/", "/repo/", "/repo/uz-cyrl/"])
def test_dashboard_counts_chapters_not_language_copies(home: str) -> None:
    """Глава, прочитанная на двух языках, — одна; 100 % достижимы без главной."""
    site = "/repo/" if home.startswith("/repo/") else "/"
    menu = [home, *(home + chapter for chapter in CHAPTERS)]

    done = [
        site + "docs/pips/",
        site + "en/docs/pips/",
        site + "uz/law-faq/",  # раздел uz/ русской версии, а не узбекский язык
        site + "uz/uz/law-faq/",
        site + "old/removed-page/",
        None,
    ]
    assert call("dashboard", "__fxChapterProgress", done, menu, home) == {
        "read": 2,
        "total": 3,
    }

    done.append(site + "uz-cyrl/practice/news/")
    assert call("dashboard", "__fxChapterProgress", done, menu, home) == {
        "read": 3,
        "total": 3,
    }


# ─────────────────────── Челлендж проп-фирмы ────────────────────────────────

PROP_BASE = {
    "winRate": 0.45,
    "rr": 1.5,
    "risk": 1.0,
    "trades": 2,
    "target": 10.0,
    "daily": 5.0,
    "total": 10.0,
    "days": 22,
    "fee": 100.0,
    "cost": 0.1,
}


@pytest.mark.parametrize(
    "change",
    [
        {},
        {"risk": 2.0, "trades": 3},
        {"risk": 8.0},  # одна сделка больше дневного лимита
        {"winRate": 0.0},  # успеха нет — None, а не деление на ноль
        {"winRate": 1.0, "fee": 0.0},
        {"risk": 0.1, "target": 1.0, "days": 250},
    ],
    ids=str,
)
def test_prop_challenge_matches_python(change: dict) -> None:
    """Одно зерно — одни и те же исходы до последнего прогона."""
    from forex_toolkit.prop_challenge import simulate_challenge

    p = {**PROP_BASE, **change}
    expected = simulate_challenge(
        win_rate=p["winRate"],
        reward_risk=p["rr"],
        risk_percent=p["risk"],
        trades_per_day=p["trades"],
        target_percent=p["target"],
        daily_limit_percent=p["daily"],
        total_limit_percent=p["total"],
        days=p["days"],
        fee=p["fee"],
        cost_r=p["cost"],
        simulations=1000,
        seed=7,
    )
    assert call("prop-challenge", "__fxPropChallenge", p, 1000, 7) == expected
