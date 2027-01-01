"""e2e для локального веб-журнала: CSV-импорт, метрики и фильтры."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def number(text: str) -> float:
    """Число из локализованной строки: '$1,234.56', '$1 234,56', '2.30R'."""
    value = (
        text.replace("$", "")
        .replace("R", "")
        .replace("%", "")
        .replace("\xa0", "")
        .replace("\u202f", "")
        .replace(" ", "")
        .strip()
    )
    decimal = max(value.rfind(","), value.rfind("."))
    if decimal < 0:
        return float(value)
    integer = re.sub(r"[.,]", "", value[:decimal])
    return float(integer + "." + value[decimal + 1 :])


@pytest.mark.parametrize("prefix", ["", "en/", "uz/"])
def test_web_journal_demo_and_filter(pw_page, site_url, prefix):
    page = pw_page
    page.goto(f"{site_url}/{prefix}journal/web-journal/")
    page.click("#journal-demo")
    page.wait_for_selector("#journal-dashboard", state="visible")

    assert page.text_content("#journal-m-trades").strip() == "6"
    assert number(page.text_content("#journal-m-winrate")) == pytest.approx(50.0)
    assert number(page.text_content("#journal-m-pf")) == pytest.approx(1.72)
    assert number(page.text_content("#journal-m-pnl")) == pytest.approx(23.0)
    assert number(page.text_content("#journal-m-r")) == pytest.approx(2.3)
    assert number(page.text_content("#journal-m-dd")) == pytest.approx(20.0)
    assert number(page.text_content("#journal-m-discipline")) == pytest.approx(66.7)
    assert page.locator("#journal-heatmap .journal-heatmap-cell").count() == 168
    assert page.locator("#journal-by-pair tr").count() == 3
    assert page.locator("#journal-by-setup tr").count() == 5
    assert page.locator("#journal-by-direction tr").count() == 2
    assert page.locator("#journal-by-emotion tr").count() == 3
    assert page.locator("#journal-insights-list li").count() >= 3

    page.select_option("#journal-rules", "no")
    assert page.text_content("#journal-m-trades").strip() == "2"
    assert number(page.text_content("#journal-m-pnl")) == pytest.approx(-22.0)
    assert page.locator("#journal-table-body tr").count() == 2


@pytest.mark.parametrize(
    "name,body,expected",
    [
        ("mt4-report.html", "<html><body><h1>MT4 Statement</h1></body></html>", "MT5"),
        ("cabinet.csv", "account;balance\n123;500\n", "date, pair"),
    ],
)
def test_unreadable_file_says_what_to_do(
    pw_page, site_url, tmp_path, name, body, expected
):
    """A dead-end "check the format" leaves an MT4 user with nowhere to go."""
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    bad = tmp_path / name
    bad.write_text(body, encoding="utf-8")
    page.set_input_files("#journal-file", bad)
    message = page.locator("#journal-error")
    message.wait_for(state="visible")
    assert expected in message.inner_text()


def test_web_journal_extended_csv_upload(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.set_input_files(
        "#journal-file", ROOT / "journal" / "trading-journal-template.csv"
    )
    page.click('[data-quality="valid"]')
    page.wait_for_selector("#journal-dashboard", state="visible")

    assert page.text_content("#journal-m-trades").strip() == "2"
    assert number(page.text_content("#journal-m-winrate")) == pytest.approx(50.0)
    assert number(page.text_content("#journal-m-pf")) == pytest.approx(2.0)
    assert number(page.text_content("#journal-m-pnl")) == pytest.approx(5.0)
    assert number(page.text_content("#journal-m-r")) == pytest.approx(1.0)
    assert number(page.text_content("#journal-m-discipline")) == pytest.approx(100.0)
    assert page.locator("#journal-table-body tr").count() == 2
    assert "trust the plan" not in page.text_content("#journal-table-body")
    assert page.locator("#journal-by-emotion tr").count() == 2


def test_web_journal_imports_mt5_html(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.set_input_files(
        "#journal-file", ROOT / "tests" / "fixtures" / "mt5-statement.html"
    )
    page.click('[data-quality="valid"]')
    page.wait_for_selector("#journal-dashboard", state="visible")

    assert page.text_content("#journal-m-trades").strip() == "3"
    assert number(page.text_content("#journal-m-winrate")) == pytest.approx(66.7)
    assert number(page.text_content("#journal-m-pnl")) == pytest.approx(21.4)
    assert page.locator("#journal-by-pair tr").count() == 2
    assert page.locator("#journal-table-body tr").count() == 3

    page.reload()
    page.wait_for_selector("#journal-dashboard", state="visible")
    assert page.text_content("#journal-m-trades").strip() == "3"


def test_web_journal_restores_and_clears_local_data(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.set_input_files(
        "#journal-file", ROOT / "journal" / "trading-journal-template.csv"
    )
    page.click('[data-quality="valid"]')
    page.wait_for_selector("#journal-dashboard", state="visible")

    stored = page.evaluate("() => localStorage.getItem('forex_journal_data_v2')")
    assert stored

    page.reload()
    page.wait_for_selector("#journal-dashboard", state="visible")
    assert page.text_content("#journal-m-trades").strip() == "2"
    assert "trading-journal-template.csv" in page.text_content("#journal-status")

    # Отказ в подтверждении обязан сохранить журнал: данные лежат только в
    # браузере, и раньше один клик стирал их молча.
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.click("#journal-clear")
    assert page.is_visible("#journal-dashboard"), "отказ от подтверждения стёр журнал"
    assert page.evaluate("() => localStorage.getItem('forex_journal_data_v2')")

    asked = []
    page.once("dialog", lambda dialog: (asked.append(dialog.message), dialog.accept()))
    page.click("#journal-clear")
    assert asked, "очистка журнала прошла без подтверждения"
    assert "2" in asked[0], f"в вопросе нет числа сделок: {asked[0]!r}"
    assert not page.is_visible("#journal-dashboard")
    assert page.evaluate("() => localStorage.getItem('forex_journal_data_v2')") is None


def test_web_journal_exports_summary(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/en/journal/web-journal/")
    page.click("#journal-demo")

    with page.expect_download() as csv_download:
        page.click("#journal-export-csv")
    assert csv_download.value.suggested_filename == "forex-journal-summary.csv"

    with page.expect_download() as html_download:
        page.click("#journal-export-html")
    assert html_download.value.suggested_filename == "forex-journal-summary.html"


def test_import_quality_preview_excludes_duplicates_and_protects_monte_carlo(
    pw_page, site_url
):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    csv = """id,date,time,pair,result_usd,risk_usd,unknown_note
1,2026-08-04,10:00,EURUSD,10,10,ok
1,2026-08-04,10:00,EURUSD,10,10,duplicate
2,2026-08-05,11:00,GBPUSD,-5,,missing risk
"""
    page.set_input_files(
        "#journal-file",
        {"name": "quality.csv", "mimeType": "text/csv", "buffer": csv.encode()},
    )
    panel = page.locator("#journal-quality")
    # FileReader асинхронный: is_visible() без ожидания выигрывает гонку на
    # быстрой машине и проигрывает в CI.
    panel.wait_for(state="visible")
    assert "3" in panel.inner_text()
    assert "unknown_note" in panel.inner_text()
    assert panel.locator("tr.is-problem").count() == 1
    page.click('[data-quality="valid"]')
    saved = page.evaluate(
        "JSON.parse(localStorage.getItem('forex_journal_data_v2')).rows"
    )
    assert len(saved) == 2
    assert sum(1 for row in saved if row["rValid"]) == 1
    page.click("#journal-monte-carlo")
    page.wait_for_url("**/tools/monte-carlo/?journal=1")
    assert "1" in page.locator("#mco-source").inner_text()


def test_weekly_report_compares_weeks_and_exports_markdown(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.click("#journal-demo")
    report = page.locator("#journal-weekly-report")
    assert report.is_visible()
    assert "2026-05-18" in report.inner_text()
    assert "Предыдущая неделя" in report.inner_text()
    with page.expect_download() as download_info:
        page.click('[data-weekly="markdown"]')
    download = download_info.value
    assert download.suggested_filename == "forex-weekly-report.md"
    assert "Автоматический недельный отчёт" in download.path().read_text()


def test_month_report_curve_and_stop_rules(pw_page, site_url):
    """Два месяца сделок: выбор месяца, кривая и день, когда стоп сберёг бы деньги."""
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    rows = [("2026-03-11", "09:00", 2), ("2026-05-18", "09:00", -1)]
    rows += [("2026-05-18", f"{hour}:00", -1) for hour in (10, 11, 12)]
    csv = "id,date,time,pair,result_usd,risk_usd\n" + "".join(
        f"{index},{date},{time},EURUSD,{r * 10},10\n"
        for index, (date, time, r) in enumerate(rows, 1)
    )
    page.set_input_files(
        "#journal-file",
        {"name": "two-months.csv", "mimeType": "text/csv", "buffer": csv.encode()},
    )
    page.click('[data-quality="valid"]')
    report = page.locator("#journal-weekly-report")
    report.locator('[data-kind="month"]').click()
    assert "2026-05" in report.locator("[data-report] p").first.inner_text()
    assert report.locator(".journal-curve circle").count() == 2
    report.locator("select").select_option("2026-03")
    assert "2.00R" in report.locator(".journal-weekly__metrics").inner_text()
    with page.expect_download() as download_info:
        page.click('[data-weekly="markdown"]')
    assert download_info.value.suggested_filename == "forex-monthly-report.md"

    rules = page.locator("#journal-stop-rules")
    rules.locator("summary").click()
    days = rules.locator("tbody tr")
    # Лимиты по умолчанию: после −2R за день две оставшиеся сделки пропущены.
    assert days.count() == 1 and "2026-05-18" in days.inner_text()
    assert "-2.00R" in days.inner_text()
    rules.locator('[name="limit"]').fill("")
    assert "-1.00R" in days.inner_text()


def test_trade_plan_lifecycle_and_review_preserve_original_reason(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.evaluate(
        """
        () => localStorage.setItem('forex_trade_drafts_v1', JSON.stringify([{
          id: 'plan-review-1', status: 'plan', date: '2026-08-06', pair: 'EURUSD',
          direction: 'long', setup: 'pullback', risk_usd: 10,
          planned_reason: 'EMA50 held before entry'
        }]))
        """
    )
    page.reload()

    assert "EMA50 held before entry" in page.locator("#journal-plans").inner_text()
    page.click('button[data-action="open"]')
    assert (
        page.evaluate(
            "JSON.parse(localStorage.getItem('forex_trade_drafts_v1'))[0].status"
        )
        == "open"
    )
    page.click('button[data-action="show-review"]')
    form = page.locator("form.journal-review")
    form.locator('[name="result"]').fill("15")
    form.locator('[name="commission"]').fill("2")
    form.locator('[name="emotion"]').select_option("frustrated")
    form.locator('[name="rules"]').select_option("no")
    form.locator('[name="stop"]').select_option("yes")
    form.locator('[name="lesson"]').fill("Wait for confirmation")
    form.locator('button[type="submit"]').click()

    trade = page.evaluate(
        "JSON.parse(localStorage.getItem('forex_trade_drafts_v1'))[0]"
    )
    assert trade["status"] == "closed"
    assert trade["planned_reason"] == "EMA50 held before entry"
    assert trade["review_lesson"] == "Wait for confirmation"
    assert trade["review_focus"]
    assert number(page.text_content("#journal-m-pnl")) == pytest.approx(13.0)
    tasks = page.evaluate("JSON.parse(localStorage.getItem('forex_training_queue_v1'))")
    assert {task["type"] for task in tasks} >= {"stop", "rules"}


def test_journal_opens_personal_monte_carlo_profile(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/journal/web-journal/")
    page.click("#journal-demo")
    page.click("#journal-monte-carlo")
    page.wait_for_url("**/tools/monte-carlo/?journal=1")

    assert page.locator("#mco-source").is_visible()
    assert "6" in page.locator("#mco-source").inner_text()
    assert float(page.input_value("#mco-wr")) == pytest.approx(50.0)
    assert page.locator("#mco-risk-comparison .fx-metrics > div").count() == 3


def test_manual_trade_marks_and_accounts_survive_a_second_import(pw_page, site_url):
    """Ручная сделка на демо, отчёт MT5 с реального, отметка и тот же отчёт снова."""
    page = pw_page
    report = ROOT / "tests" / "fixtures" / "mt5-statement.html"
    page.goto(f"{site_url}/journal/web-journal/")
    page.click("#journal-entry summary")
    form = page.locator("#journal-entry form")
    form.locator('[name="pair"]').fill("eur/usd")
    form.locator('[name="direction"]').select_option("long")
    form.locator('[name="date"]').fill("2026-05-01")
    form.locator('[name="usd"]').fill("-5")
    form.locator('[name="account"]').select_option("demo")
    form.locator('button[type="submit"]').click()
    assert page.text_content("#journal-m-trades").strip() == "1"

    page.set_input_files("#journal-file", report)
    page.locator("#journal-quality select").select_option("real")
    page.click('[data-quality="valid"]')
    assert page.text_content("#journal-m-trades").strip() == "4"

    marks = page.locator("#journal-marks")
    assert "GBPUSD" in marks.locator(".journal-plan-card").inner_text()
    marks.locator('[data-field="rules"][data-value="no"]').click()
    marks.locator('[data-field="emotion"][data-value="fomo"]').click()
    # Две отметки — и сама открылась следующая сделка.
    assert "EURUSD" in marks.locator(".journal-plan-card").inner_text()

    page.reload()
    page.set_input_files("#journal-file", report)
    account = page.locator("#journal-quality select")
    account.wait_for(state="visible")
    assert account.input_value() == "real", "счёт знакомого файла не узнан"
    page.click('[data-quality="valid"]')
    assert page.text_content("#journal-m-trades").strip() == "4"
    rows = page.evaluate(
        "JSON.parse(localStorage.getItem('forex_journal_data_v2')).rows"
    )
    marked = [row for row in rows if row.get("marked")]
    assert [(row["pair"], row["rules"], row["emotion"]) for row in marked] == [
        ("GBPUSD", "no", "fomo")
    ]
    assert {row["account"] for row in rows} == {"real"}

    page.goto(f"{site_url}/journal/demo-vs-real-comparison/")
    cells = page.locator("#account-compare tbody tr").first.locator("td")
    assert cells.all_inner_texts() == ["1", "3"]
