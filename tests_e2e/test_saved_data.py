"""Данные читателя в браузере: не теряются и не могут выполнить чужой код.

Журнал считает по сохранённым планам статистику и годовой итог для налога,
поэтому молча обрезать список нельзя. Резервными копиями люди обмениваются,
поэтому каждое поле такого файла — недоверенный ввод.
"""

from __future__ import annotations

import json

import pytest

BAD = '"><img src=x onerror="window.__pwned=1">'

PLAN = {
    "id": BAD,
    "date": BAD,
    "pair": BAD,
    "direction": BAD,
    "setup": BAD,
    "emotion": BAD,
    "planned_reason": BAD,
    "review_focus": BAD,
    "lot_size": BAD,
    "risk_usd": BAD,
    "risk_pct": BAD,
    "stop_pips": BAD,
    "usd_uzs": BAD,
    "result_usd": BAD,
    "commission_usd": BAD,
    "opened_at": BAD,
    "strategy": {"id": BAD, "name": BAD, "version": BAD, "maxRiskPct": BAD},
}
POISON = {
    "fx-progress-v1": [BAD],
    "fx-activity-v1": [BAD],
    "fx-quiz-v1": {BAD: {"score": BAD, "total": BAD, "passed": True, "attempts": BAD}},
    "forex_exam_best": BAD,
    "forex_quiz_best": BAD,
    "ftk_dom_best": BAD,
    "ftk_drill_best": BAD,
    "ftk_news_best": BAD,
    "ftk-mc-last": BAD,
    "ftk-flash-streak": BAD,
    "ftk-flash-session": BAD,
    "ftk-progress-streak": BAD,
    "forex_replay_stats": {
        "trades": BAD,
        "winRate": BAD,
        "avgR": BAD,
        "weakCategory": BAD,
        "categories": {BAD: {"total": BAD, "correct": BAD}},
        "errors": [BAD],
        "date": BAD,
    },
    "forex_journal_summary": {
        "trades": BAD,
        "winRate": BAD,
        "pnl": BAD,
        "totalR": BAD,
        "avgR": BAD,
        "maxDrawdown": BAD,
        "discipline": BAD,
        "updated": BAD,
        "accounts": {"demo": {"trades": 1, "win_rate": BAD}, "real": BAD, "noise": BAD},
    },
    "forex_journal_data_v2": {
        "text": "x",
        "name": BAD,
        "kind": "csv",
        "savedAt": BAD,
        "rows": [
            {
                **dict.fromkeys(("id", "time", "pair", "direction", "setup"), BAD),
                **{"emotion": BAD, "date": "2026-12-01", "close_time": ""},
                **{"timestamp": 1, "hour": 1, "weekday": 1, "pnl": 1, "risk": 1},
                **{"r": 1, "rValid": True, "outcome": "win", "rules": "yes"},
            }
        ],
    },
    "forex_trade_drafts_v1": [
        {**PLAN, "status": status, "closed_at": "2026-12-01T10:00:00.000Z"}
        for status in ("plan", "open", "closed")
    ]
    + [
        {**PLAN, "source": "manual", "status": "closed", "review_lesson": BAD},
        {**PLAN, "id": "m", "status": "closed", "account": BAD},
    ],
    "forex_tool_settings_v1": {
        "tradeDesk": {"balance": BAD, "riskPct": BAD, "pair": BAD, "usdUzs": BAD},
        "riskBudget": {
            **{"daily": BAD, "weekly": BAD},
            **{"maxTrades": BAD, "perTrade": BAD},
        },
        "tax": {"source": "journal", "year": BAD, "profit": BAD, "trades": BAD},
        "monteCarlo": {
            "source": "journal",
            "sampleSize": BAD,
            "trades": BAD,
            "winRate": BAD,
            "rewardRisk": BAD,
        },
    },
    "forex_first15_v1": {"plan": BAD, "replay": BAD, "updatedAt": BAD},
    "forex_journal_risk_history_v1": [{"date": BAD, "r": BAD, "pnl": BAD}],
    "forex_strategy_playbooks_v1": [
        {
            "id": BAD,
            "baseId": BAD,
            "name": BAD,
            "version": BAD,
            "active": True,
            "session": BAD,
            "timeframe": BAD,
            "entryRules": BAD,
            "invalidation": BAD,
            "maxRiskPct": BAD,
            "targetTrades": BAD,
            "createdAt": BAD,
        }
    ],
    "forex_training_queue_v1": [
        {"id": BAD, "type": "structure", "category": BAD, "progress": 1, "target": BAD},
        {"id": "b", "type": BAD, "category": BAD, "progress": BAD, "target": 10},
    ],
    "forex_data_meta_v1": {"lastBackupAt": BAD},
    "forex_risk_profile_v1": {
        "percent": BAD,
        "band": BAD,
        "total": BAD,
        "max_score": BAD,
        "weak_categories": [BAD],
        "categories": {BAD: BAD},
        "updatedAt": BAD,
    },
    "ftk_roadmap_diag_v1": {"v": 1, "passed": {"1": BAD}, "scores": BAD, "date": BAD},
    "forex_onboarding_v1": {"exp": BAD, "money": BAD, "goal": BAD},
    "forex_challenge_v1": {"start": BAD},
    "forex_mistake_cards_v1": [
        {"id": BAD, "q": BAD, "a": BAD, "explain": BAD, "src": BAD}
    ],
}
PAGES = (
    "",
    "extras/dashboard/",
    "extras/progress/",
    "extras/pre-trade-check/",
    "journal/web-journal/",
    "journal/demo-vs-real-comparison/",
    "tools/trade-desk/",
    "tools/trade-desk/",
    "tools/replay-trainer/?queue=1",
    "tools/flashcards/",
    "tools/risk-profile/",
    "tools/exam/",
    "tools/quiz/",
    "tools/monte-carlo/",
    "tools/dom-trainer/",
    "uz/tax-calculator/?journal=1",
    "roadmap/",
    "forex-guide/",
)


def seed(page, site_url: str, data: dict) -> None:
    page.goto(f"{site_url}/privacy/")
    page.evaluate(
        "data => Object.keys(data).forEach(k => localStorage.setItem(k, data[k]))",
        {k: v if isinstance(v, str) else json.dumps(v) for k, v in data.items()},
    )


@pytest.mark.parametrize("path", PAGES)
def test_hostile_backup_cannot_run_code(pw_page, site_url, path):
    page = pw_page
    seed(page, site_url, POISON)
    response = page.goto(f"{site_url}/{path}")
    assert response.ok, f"нет страницы {path}"
    page.wait_for_timeout(400)
    assert page.evaluate("window.__pwned") is None, f"{path}: чужой код выполнился"
    assert page.locator('img[src="x"]').count() == 0, f"{path}: чужая разметка"


def closed(index: int) -> dict:
    return {
        "id": f"p{index}",
        "status": "closed",
        "date": "2026-12-01",
        "pair": "EURUSD",
        "direction": "long",
        "risk_usd": 10,
        "result_usd": 1,
        "closed_at": "2026-12-01T10:00:00.000Z",
    }


def test_old_trades_survive_after_one_hundred(pw_page, site_url):
    page = pw_page
    plans = [closed(i) for i in range(130)] + [
        {**closed(999), "id": "old-open", "status": "open"}
    ]
    seed(page, site_url, {"forex_trade_drafts_v1": plans})
    page.goto(f"{site_url}/journal/web-journal/")
    # Открытая сделка в хвосте списка видна, её можно закрыть.
    page.click('[data-action="show-review"][data-id="old-open"]')
    form = page.locator('.journal-review[data-plan-id="old-open"]')
    form.locator('[name="result"]').fill("5")
    form.locator('button[type="submit"]').click()

    saved = page.evaluate("JSON.parse(localStorage.getItem('forex_trade_drafts_v1'))")
    assert len(saved) == 131
    assert all(plan["status"] == "closed" for plan in saved)
    assert page.text_content("#journal-m-trades") == "131"


def test_full_storage_is_reported_not_swallowed(pw_page, site_url):
    page = pw_page
    plan = {**closed(1), "status": "plan"}
    seed(page, site_url, {"forex_trade_drafts_v1": [plan]})
    page.goto(f"{site_url}/journal/web-journal/")
    page.evaluate(
        "() => { Storage.prototype.setItem = () => { throw new Error('full'); }; }"
    )
    page.click('[data-action="open"]')
    assert "закончилось место" in page.locator("#journal-error").inner_text()


def test_backup_carries_progress_and_pretrade_counters(pw_page, site_url):
    page = pw_page
    extra = {
        "ftk-progress-demo": "1",
        "ftk-progress-lastday": "2026-12-31",
        "ftk-pretrade-greenattempts": "4",
        "ftk-pretrade-redattempts": "2",
    }
    seed(page, site_url, extra)
    page.goto(f"{site_url}/extras/dashboard/")
    with page.expect_download() as info:
        page.click("#sd-export")
    path = info.value.path()
    stored = json.loads(path.read_text(encoding="utf-8"))["localStorage"]
    assert {key: stored[key] for key in extra} == extra

    page.evaluate("localStorage.clear()")
    page.set_input_files(
        "#sd-import",
        {
            "name": "backup.json",
            "mimeType": "application/json",
            "buffer": path.read_bytes(),
        },
    )
    page.click("#sd-confirm-restore")
    for key, value in extra.items():
        assert page.evaluate("k => localStorage.getItem(k)", key) == value


@pytest.mark.parametrize("prefix", ["", "en/", "uz/"])
def test_pretrade_checkbox_itself_can_be_ticked(pw_page, site_url, prefix):
    """Клик по самой галочке снимал её обратно — работал только клик по строке."""
    page = pw_page
    page.goto(f"{site_url}/{prefix}extras/pre-trade-check/")
    for index in range(8):
        page.click(f"#pt-cb-{index}")
        assert page.is_checked(f"#pt-cb-{index}")
        assert "checked" in page.get_attribute(f"#pt-item-{index}", "class")
    page.click("#pt-item-0 .pretrade-item-title")
    assert not page.is_checked("#pt-cb-0")


@pytest.mark.parametrize("prefix", ["en/", "uz/"])
def test_translated_home_stays_in_its_language(pw_page, site_url, prefix):
    page = pw_page
    page.goto(f"{site_url}/{prefix}")
    links = page.eval_on_selector_all(
        ".fx-hero a, .fx-features a, .fx-path a", "nodes => nodes.map(a => a.href)"
    )
    local = [href for href in links if href.startswith(site_url)]
    assert len(local) == 12
    assert all(href.startswith(f"{site_url}/{prefix}") for href in local), local


@pytest.mark.parametrize(
    ("moment", "names"),
    [
        ("2026-07-15T12:30:00Z", ["Лондон", "Нью-Йорк"]),
        ("2026-01-14T12:30:00Z", ["Лондон"]),
        ("2026-07-10T21:30:00Z", ["Выходные"]),
        # В Сиднее уже суббота: пятничный вечер закрывает один Нью-Йорк.
        ("2026-01-09T21:30:00Z", ["Нью-Йорк"]),
        ("2026-01-11T22:30:00Z", ["Сидней"]),
    ],
)
def test_session_ticker_follows_daylight_saving(pw_page, site_url, moment, names):
    page = pw_page
    page.clock.set_fixed_time(moment)
    page.goto(site_url)
    text = page.inner_text("#fx-session-ticker")
    for name in ("Лондон", "Нью-Йорк", "Токио", "Сидней", "Выходные"):
        assert (name in text) == (name in names), f"{moment}: {text!r}"


def test_reading_counter_can_reach_the_end(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/forex-guide/")
    page.evaluate(
        """() => localStorage.setItem('fx-progress-v1', JSON.stringify(
          [...document.querySelectorAll('.md-nav--primary .md-nav__link[href]')]
            .map(a => new URL(a.href).pathname).filter(p => p !== '/')))"""
    )
    page.reload()
    numbers = [
        int(n) for n in page.inner_text(".fx-progress__count").split() if n.isdigit()
    ]
    assert numbers[0] == numbers[1] > 50


# Safari с «Блокировать все cookie»: любое обращение к хранилищу — исключение.
NO_STORAGE = """Object.defineProperty(window, 'localStorage', {
  get() { throw new Error('denied'); } });"""


def test_checks_answer_without_browser_storage(pw_page, site_url):
    page = pw_page
    page.add_init_script(NO_STORAGE)
    page.goto(f"{site_url}/extras/pre-trade-check/")
    page.evaluate("ptCheck()")
    assert page.inner_text("#pt-result").strip()

    page.goto(f"{site_url}/tools/quiz/")
    page.evaluate("quizStart(); qIdx = QUIZ.length; quizFinish()")
    assert "%" in page.inner_text("#quiz-result")


@pytest.mark.parametrize("win_rate, rr, word", [(50, 1, "в нуле"), (33, 1, "убыточна")])
def test_zero_edge_is_not_called_a_loss(pw_page, site_url, win_rate, rr, word):
    page = pw_page
    page.goto(f"{site_url}/tools/risk-of-ruin/")
    page.fill("#mc-wr", str(win_rate))
    page.fill("#mc-rr", str(rr))
    page.click("button[onclick='runMC()']")
    page.wait_for_function(
        "w => document.getElementById('mc-verdict').innerText.includes(w)", arg=word
    )
