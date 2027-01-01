"""Вердикт «Готов ли я к реалу?»: страницы, якоря и логика критериев.

Логика выполняется в песочнице Node (``tests/widget_sandbox.mjs``), как в
``test_drawdown_widget.py``. Пороги обязаны совпадать с чек-листом
``journal/README.md#demo-real``: 3 месяца, PF ≥ 1.5, winrate ≥ 40%,
нарушения < 5%.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.test_widget_logic import call

ROOT = Path(__file__).resolve().parent.parent
WIDGET = ROOT / "_mkdocs" / "javascripts" / "widgets" / "readiness.js"
SANDBOX = ROOT / "tests" / "widget_sandbox.mjs"
PAGES = [
    ROOT / "_mkdocs" / "tools" / f"demo-readiness{s}.md" for s in ("", ".en", ".uz")
]
INPUTS = ["rd-months", "rd-trades", "rd-winrate", "rd-rr", "rd-dd", "rd-viol"]

READY = {
    "months": 3,
    "trades": 50,
    "winrate": 40,
    "rr": 2.25,  # PF = 0.4·2.25/0.6 = 1.5 ровно на границе
    "maxDD": 20,
    "violations": 4.9,
    "journal": True,
    "canLose": True,
}


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.name)
def test_page_declares_widget_and_inputs(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert text.startswith("---\nwidgets: [readiness]\n---")
    for el in [*INPUTS, "rd-journal", "rd-canlose", "rd-result"]:
        assert f'id="{el}"' in text, f"{page.name}: нет #{el}"


def _verdict(stats: dict) -> dict:
    done = subprocess.run(
        ["node", str(SANDBOX), str(WIDGET), "__fxReadiness", "-", "ru"],
        input=json.dumps([stats]),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert done.returncode == 0, done.stderr
    payload = json.loads(done.stdout)
    assert "error" not in payload, payload["error"]
    return payload["result"]


NO_NODE = shutil.which("node") is None


@pytest.mark.skipif(NO_NODE, reason="нет node")
def test_all_thresholds_met_is_ready() -> None:
    v = _verdict(READY)
    assert v["ready"] is True
    assert v["pf"] == pytest.approx(1.5)
    assert v["expectancy"] == pytest.approx(0.4 * 2.25 - 0.6)


@pytest.mark.skipif(NO_NODE, reason="нет node")
@pytest.mark.parametrize(
    ("overrides", "failed"),
    [
        ({"months": 2}, "months"),
        ({"trades": 49}, "trades"),
        ({"winrate": 39, "rr": 3}, "winrate"),  # PF 1.92 — валится только winrate
        ({"rr": 2.2}, "pf"),
        ({"maxDD": 21}, "maxDD"),
        ({"violations": 5}, "violations"),
        ({"journal": False}, "journal"),
        ({"canLose": False}, "canLose"),
    ],
)
def test_one_unmet_item_means_too_early(overrides, failed) -> None:
    v = _verdict({**READY, **overrides})
    assert v["ready"] is False
    assert [c["id"] for c in v["checks"] if not c["ok"]] == [failed]


# ── Числа из журнала ─────────────────────────────────────────────────────────
ROWS = [
    # id, день, сумма, правила, счёт
    ("1", "2026-09-10", 30, "yes", "demo"),
    ("2", "2026-10-01", -10, "no", "demo"),
    ("3", "2026-11-15", 20, "", "demo"),
    ("4", "2026-11-20", 500, "no", "real"),
    ("5", "2026-11-21", -500, "no", ""),
]
PLANS = [
    {
        "id": "p1",
        "status": "closed",
        "account": "demo",
        "date": "2026-12-12",
        "closed_at": "2026-12-12T10:00:00Z",
        "result_usd": "-18",
        "commission_usd": 2,
        "risk_usd": 20,
        "followed_rules": True,
    },
    {"id": "p2", "status": "open", "account": "demo", "date": "2026-12-20"},
]


@pytest.mark.skipif(NO_NODE, reason="нет node")
def test_numbers_come_from_demo_trades_only_and_match_the_journal() -> None:
    rows = [
        {
            "id": i,
            "date": day,
            "timestamp": n,
            "pnl": pnl,
            "r": pnl / 20,
            "outcome": "win" if pnl > 0 else "loss",
            "rules": rules,
            "account": account,
        }
        for n, (i, day, pnl, rules, account) in enumerate(ROWS)
    ]
    got = call("readiness", "__fxReadinessJournal", {"rows": rows}, PLANS)
    assert (got["trades"], got["real"], got["unassigned"]) == (4, 1, 1)
    assert got["months"] == 3  # 10 сентября — 12 декабря
    assert got["pnl"] == [30, -10, 20, -20]

    # Те же сделки в самом журнале: winrate, PF и дисциплина обязаны совпасть.
    demo = [r for r in rows if r["account"] == "demo"]
    demo += call("journal", "__fxPlanRows", PLANS)
    journal = call("journal", "__fxMetrics", demo)
    assert got["winrate"] == pytest.approx(journal["winRate"])
    assert got["violations"] == pytest.approx(100 - journal["discipline"])
    assert _verdict({**READY, **got})["pf"] == pytest.approx(journal["pf"])

    # Депозит 1000, пик 1040, после последней сделки 1020.
    assert call("readiness", "__fxReadinessDrawdown", got["pnl"], 1000) == (
        pytest.approx(20 / 1040 * 100)
    )


@pytest.mark.skipif(NO_NODE, reason="нет node")
def test_missing_numbers_stay_empty_instead_of_guessed() -> None:
    row = {"id": "1", "date": "2026-12-01", "pnl": 5, "outcome": "win"}
    got = call(
        "readiness", "__fxReadinessJournal", {"rows": [{**row, "account": "demo"}]}, []
    )
    assert got["rr"] is None and got["violations"] is None
    assert call("readiness", "__fxReadinessJournal", None, None)["trades"] == 0
