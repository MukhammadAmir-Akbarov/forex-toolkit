"""Стоп ценой, центовый счёт и лимиты из торгового плана — на самих страницах.

Арифметику сверяет ``tests/test_pip_math.py``; здесь — что цифры доходят от поля
до поля и от страницы до страницы.
"""

from __future__ import annotations

from forex_toolkit.risk_budget import RiskLimits, risk_budget_summary


def test_stop_by_price_fills_the_pips(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/tools/position-calculator/")
    page.click("#pc-price-stop summary")
    page.select_option("#pc-pair", "USDJPY")
    page.fill("#pc-stop-entry", "150,25")
    page.fill("#pc-stop-price", "149.95")
    assert page.input_value("#pc-stop") == "30"
    assert page.inner_text("#pc-out-lots-rounded") == "0.02"

    # Стоп не с той стороны: старые пипсы не остаются рядом с новыми ценами.
    page.select_option("#pc-stop-direction", "short")
    assert page.input_value("#pc-stop") == ""
    assert "не с той стороны" in page.inner_text("#pc-stop-note")

    page.fill("#pc-stop", "25")
    assert page.input_value("#pc-stop-entry") == ""


def test_cent_account_keeps_the_sum_and_shrinks_the_lot(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/tools/position-calculator/")
    page.fill("#pc-balance", "100")
    assert "центовом счёте" in page.inner_text("#pc-warnings")
    page.select_option("#pc-account", "cent")
    assert page.input_value("#pc-balance") == "10000"
    assert page.inner_text("#pc-out-lots-rounded") == "0.20"
    assert page.inner_text("#pc-out-actual").startswith("50¢")


def test_plan_limits_reach_the_checklist_and_the_desk(pw_page, site_url):
    page = pw_page
    page.goto(f"{site_url}/extras/trading-plan-template/")
    for name, number in (("perTrade", "0.4"), ("daily", "1.5"), ("maxTrades", "2")):
        page.fill(f"#pl-{name}", number)
        page.press(f"#pl-{name}", "Tab")

    page.goto(f"{site_url}/extras/pre-trade-check/")
    assert "0.4%" in page.inner_text("#pt-title-1")
    assert "меньше 2, " in page.inner_text("#pt-title-7")

    page.evaluate(
        """() => localStorage.setItem('forex_trade_drafts_v1', JSON.stringify(
          [1, 2].map(id => ({id, status: 'open', risk_pct: 0.1,
                             opened_at: new Date().toISOString()}))))"""
    )
    page.goto(f"{site_url}/tools/trade-desk/")
    assert page.input_value("#td-risk") == "0.4"
    page.fill("#td-risk", "1.2")
    budget = page.evaluate("() => window.__fxRiskBudget")
    expected = risk_budget_summary(
        planned_percent=0,
        open_percent=0.2,
        new_percent=1.2,
        trades=[],
        limits=RiskLimits(
            daily_loss_r=1.5, max_trade_percent=0.4, max_trades_per_day=2
        ),
        trades_today=2,
    )
    assert budget["reasons"] == expected["reasons"] == ["risk", "trades"]
    assert "1.2% выше 1%" in page.inner_text("#td-risk-budget")
