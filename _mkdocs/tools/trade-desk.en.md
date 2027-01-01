---
widgets: [strategy-lab, _pip-math, trade-desk]
---

# Pre-trade Desk

One sequential screen to size a position, complete the pre-trade checklist and
save a journal-ready plan. Data stays in your browser.

## Strategy lab

Freeze entry conditions, invalidation and maximum risk before a trade sample.
When the rules change, the lab creates a new version so old and new results are
not mixed.

<div id="strategy-lab-widget" class="strategy-lab"></div>

## New trade plan

<div id="trade-desk-widget" class="fx-tool" data-corr-src="../../../data/market-analytics.json"></div>

!!! tip "After saving"
    Select **Open plan in journal**. Move the trade from **Plan** to **Open**,
    then add the result, commission and review after closing it. The original
    entry reason stays unchanged. CSV remains available as a fallback export.

!!! note "Where the numbers come from"
    - **Stop.** If you only have prices, open the line under the stop field and enter the entry and the stop: the pips are worked out for you.
    - **Limits.** Risk per trade, the daily limit and the number of trades come from your [trading plan](../extras/trading-plan-template.md). You can change them here under “Limit settings”: the plan and the [checklist](../extras/pre-trade-check.md) will see the same numbers.
    - **Cent account.** Enter the balance in dollars, choose the pair, then divide “USD/pip per lot” by 100: for EUR/USD that is 0.1. The result is a cent lot. For gold on a cent account use the [position calculator](position-calculator.md#cent-account): here the pip value also sets the pip size.

For several simultaneous trades, start with the
[aggregate risk calculator](risk-exposure-calculator.md).
