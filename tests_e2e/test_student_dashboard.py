"""e2e smoke для личного кабинета ученика."""

from __future__ import annotations

import json

import pytest


@pytest.mark.parametrize("prefix", ["", "en/", "uz/"])
def test_student_dashboard_empty_state(pw_page, site_url, prefix):
    page = pw_page
    page.goto(f"{site_url}/{prefix}extras/dashboard/")
    page.wait_for_selector("#student-dashboard .sd-hero")

    # Семь карточек: тест готовности, обучение, экзамен, Replay, журнал, квизы, стрик.
    assert page.locator(".sd-card").count() == 7
    assert "0%" in page.text_content(".sd-hero")
    assert page.text_content("#sd-next-text").strip()


@pytest.mark.parametrize("exam_passed", [True, False])
def test_student_dashboard_reads_existing_local_state(pw_page, site_url, exam_passed):
    """Всё прочитано, журнал чистый — но без экзамена «осторожно на реал» нельзя."""
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.evaluate(
        """
        (examPassed) => {
          // Главная в меню есть, кнопки «пройдено» на ней нет — не отмечаем.
          const links = '.md-nav--primary .md-nav__link[href]';
          const menu = [...document.querySelectorAll(links)]
            .map((a) => new URL(a.href))
            .filter((url) => url.host === location.host && url.pathname !== '/')
            .map((url) => url.pathname);
          localStorage.setItem('fx-progress-v1', JSON.stringify([...new Set(menu)]));
          if (examPassed) localStorage.setItem('forex_exam_passed', '1');
          localStorage.setItem('forex_exam_best', examPassed ? '92' : '79');
          localStorage.setItem(
            'forex_replay_stats',
            JSON.stringify({
              version: 2, trades: 5, wins: 3, losses: 2, skips: 0,
              wr: 60, avgR: '0.80', weakCategory: 's'
            })
          );
          localStorage.setItem(
            'forex_journal_summary',
            JSON.stringify({
              trades: 12, discipline: 96.5, pnl: 87.25, totalR: 4.2
            })
          );
        }
        """,
        exam_passed,
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")

    assert "12 сделок" in page.text_content("#student-dashboard")
    level = page.locator(".sd-pill").first.inner_text()
    if exam_passed:
        assert "92%" in page.text_content("#student-dashboard")
        assert "Live Caution" in level
        assert "флэт" in page.text_content("#sd-next-text")
    else:
        assert "Live Caution" not in level
        assert "экзамен" in page.text_content("#sd-next-text")
    assert page.locator(".sd-badge.is-on", has_text="Весь учебник").count() == 1


@pytest.mark.parametrize("backup_version", [1, 2, 3, 4])
def test_dashboard_full_backup_requires_preview_confirmation(
    pw_page, site_url, backup_version
):
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.evaluate(
        """
        () => {
          localStorage.setItem('fx-progress-v1', JSON.stringify(['/old/']));
          localStorage.setItem('forex_journal_data_v2', JSON.stringify({text: 'old'}));
          localStorage.setItem('forex_trade_drafts_v1', JSON.stringify([]));
        }
        """
    )
    payload = {
        "version": backup_version,
        "exported_at": "2026-08-06T00:00:00.000Z",
        "localStorage": {
            "fx-progress-v1": json.dumps(["/one/", "/two/"]),
            "forex_journal_data_v2": json.dumps(
                {"text": "id,date\n1,2026-08-06", "name": "journal.csv"}
            ),
            "forex_trade_drafts_v1": json.dumps(
                [{"id": "plan-1", "status": "plan", "pair": "EURUSD"}]
            ),
            "forex_tool_settings_v1": json.dumps({"tradeDesk": {"riskPct": 1}}),
        },
    }
    if backup_version >= 2:
        payload["schema"] = "forex-toolkit-backup"
    page.set_input_files(
        "#sd-import",
        {
            "name": "forex-dashboard-backup.json",
            "mimeType": "application/json",
            "buffer": json.dumps(payload).encode(),
        },
    )

    page.locator("#sd-restore").wait_for(state="visible")
    assert "2" in page.locator("#sd-restore").inner_text()
    assert page.evaluate("JSON.parse(localStorage.getItem('fx-progress-v1'))") == [
        "/old/"
    ]

    page.click("#sd-confirm-restore")
    assert page.evaluate("JSON.parse(localStorage.getItem('fx-progress-v1'))") == [
        "/one/",
        "/two/",
    ]
    assert (
        page.evaluate("JSON.parse(localStorage.getItem('forex_trade_drafts_v1'))[0].id")
        == "plan-1"
    )


def test_dashboard_export_contains_full_local_data(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.evaluate(
        """
        () => {
          localStorage.setItem('forex_journal_data_v2',
            JSON.stringify({text: 'full journal'}));
          localStorage.setItem('forex_trade_drafts_v1', JSON.stringify([{id: 'p1'}]));
          localStorage.setItem('forex_tool_settings_v1', JSON.stringify({risk: 1}));
        }
        """
    )
    with page.expect_download() as download_info:
        page.click("#sd-export")
    payload = json.loads(download_info.value.path().read_text())
    assert payload["version"] == 4
    assert payload["schema"] == "forex-toolkit-backup"
    assert payload["localStorage"]["forex_journal_data_v2"]
    assert payload["localStorage"]["forex_trade_drafts_v1"]
    assert payload["localStorage"]["forex_tool_settings_v1"]
    assert payload["localStorage"]["forex_data_meta_v1"]
    assert json.loads(payload["localStorage"]["forex_data_meta_v1"])["lastBackupAt"]


def test_dashboard_backup_covers_flashcards(pw_page, site_url):
    """Прогресс 104 карточек — часть backup: динамические ключи ftk-flash-*."""
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.evaluate(
        """
        () => {
          localStorage.setItem('ftk-flash-3', JSON.stringify({s: 2}));
          localStorage.setItem('ftk-flash-streak', '7');
          localStorage.setItem('unrelated-key', 'не трогать');
        }
        """
    )
    with page.expect_download() as download_info:
        page.click("#sd-export")
    storage = json.loads(download_info.value.path().read_text())["localStorage"]
    assert json.loads(storage["ftk-flash-3"]) == {"s": 2}
    assert storage["ftk-flash-streak"] == "7"
    assert "unrelated-key" not in storage


def test_dashboard_shows_readiness_test_and_leads_newcomers_to_it(pw_page, site_url):
    """Тест готовности — первый шаг новичка, поэтому он обязан быть в кабинете."""
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.wait_for_selector("#student-dashboard .sd-hero")

    first = page.locator(".sd-card").first
    # Заголовок карточки CSS переводит в верхний регистр, inner_text отдаёт его
    # уже отрисованным — сравниваем без учёта регистра.
    assert "тест готовности" in first.inner_text().lower()
    assert "нет данных" in first.inner_text()
    assert "sd-card--warn" in (first.get_attribute("class") or "")
    assert "тест готовности" in page.text_content("#sd-next-text").lower()
    assert "tools/risk-profile" in first.locator("a").get_attribute("href")

    page.evaluate(
        """
        () => localStorage.setItem('forex_risk_profile_v1', JSON.stringify({
          percent: 31.7, band: 'high_risk', weak: ['finance'],
          takenAt: new Date().toISOString()
        }))
        """
    )
    page.reload()
    card = page.locator(".sd-card").first
    assert "31.7%" in card.inner_text()
    assert "пока не начинай" in card.inner_text()


def test_dashboard_streak_counts_consecutive_days(pw_page, site_url):
    """Стрик — дни подряд по fx-activity-v1, включая сегодня."""
    from datetime import date, timedelta

    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    today = date.today()
    days = [(today - timedelta(days=i)).isoformat() for i in range(4)]
    page.evaluate(
        "(d) => localStorage.setItem('fx-activity-v1', JSON.stringify(d))", days
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")
    card = page.locator(".sd-card", has_text="Стрик")
    assert "4" in card.inner_text()


def test_dashboard_streak_survives_today_without_activity(pw_page, site_url):
    """Сегодня ещё ничего не делал — стрик со вчерашнего дня не обрывается."""
    from datetime import date, timedelta

    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    today = date.today()
    days = [(today - timedelta(days=i)).isoformat() for i in range(1, 4)]
    page.evaluate(
        "(d) => localStorage.setItem('fx-activity-v1', JSON.stringify(d))", days
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")
    card = page.locator(".sd-card", has_text="Стрик")
    assert "3" in card.inner_text()


def test_mark_read_records_activity_day(pw_page, site_url):
    """Кнопка «прочитано» пишет день в fx-activity-v1 — база стрика."""
    from datetime import date

    page = pw_page
    page.goto(f"{site_url}/docs/technical-analysis/")
    page.wait_for_selector(".fx-progress__btn")
    page.click(".fx-progress__btn")
    days = page.evaluate("JSON.parse(localStorage.getItem('fx-activity-v1') || '[]')")
    assert date.today().isoformat() in days
    # Повторный клик (снятие отметки) не должен плодить дубликаты.
    page.click(".fx-progress__btn")
    page.click(".fx-progress__btn")
    days = page.evaluate("JSON.parse(localStorage.getItem('fx-activity-v1') || '[]')")
    assert days.count(date.today().isoformat()) == 1


def test_dashboard_weekly_goal_counts_days_of_current_week(pw_page, site_url):
    """Недельная цель 5/7: считаются активные дни текущей недели (с понедельника)."""
    from datetime import date, timedelta

    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    # Нельзя ссылаться на дни позже сегодняшнего — они не считаются.
    days = [
        (monday + timedelta(days=i)).isoformat() for i in range(today.weekday() + 1)
    ]
    # Виджет упирает счётчик в цель (Math.min): в сб/вс дней 6–7, а пишет 5/5.
    expected = min(len(days), 5)
    page.evaluate(
        """
        (days) => {
          localStorage.setItem('fx-activity-v1', JSON.stringify(days));
        }
        """,
        days,
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")
    card = page.locator(".sd-card", has_text="Стрик")
    assert f"{expected}/5" in card.inner_text()


def test_dashboard_suggests_retaking_quizzes_after_three_weeks(pw_page, site_url):
    """Сданный 30 дней назад квиз попадает в блок «Пора повторить»."""
    from datetime import datetime, timedelta, timezone

    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    old = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    page.evaluate(
        """
        (old) => localStorage.setItem('fx-quiz-v1', JSON.stringify({
          'breakeven-protocol': {score: 3, total: 3, passed: true, updatedAt: old}
        }))
        """,
        old,
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")
    block = page.locator("#sd-retake")
    block.wait_for(state="visible")
    link = block.locator("a").first
    assert "breakeven-protocol" in (link.get_attribute("href") or "")


def test_dashboard_no_retake_block_for_fresh_quizzes(pw_page, site_url):
    """Свежесданный квиз не должен попадать в повторение."""
    page = pw_page
    page.goto(f"{site_url}/extras/dashboard/")
    page.evaluate(
        """
        () => localStorage.setItem('fx-quiz-v1', JSON.stringify({
          'breakeven-protocol': {score: 3, total: 3, passed: true,
                                 updatedAt: new Date().toISOString()}
        }))
        """
    )
    page.reload()
    page.wait_for_selector("#student-dashboard .sd-hero")
    assert page.locator("#sd-retake").count() == 0
