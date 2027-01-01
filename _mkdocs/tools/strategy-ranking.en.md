---
widgets: [strategy-ranking]
---

# 🏁 Which strategy is better — and does that answer hold

!!! abstract "The third question of the same family"
    [Overfitting](overfitting.md) — does the tuning carry through time.
    [Carrying over to other pairs](multipair.md) — does it carry between
    markets. Here: **does the ranking of the strategies themselves hold**.

    Six strategies from the repository, real EUR/USD H1 candles. Only the first
    60% of the history is shown. Pick who will come first on the other 40%.

<div id="strategy-ranking" data-src="../../../data/strategies.json"></div>

---

## What came out

| Strategy | Past | Future | Place |
|---|---|---|---|
{{strategies.rows}}

Slippage is included: if price opened beyond the stop (a gap), the exit is counted
at the open, not at the stop. If one candle touched both the stop and the target,
it counts as a stop. Spread and commission are not deducted in this table.

The best of the past **ranked {{strategies.best_past_rank}} out of {{strategies.count}}** on the future. First place
went to the one that was **second to last on the past**. Not one strategy kept
its place. Order agreement: **{{strategies.correlation}}**.

## Now add the spread

Pick a strategy at the top of the page, and a slider appears above the table. Move it
and watch the results and places change.

Below is the spread at which a strategy's profit runs out. A dash means it loses even
with no spread.

| Strategy | Past, pips | Future, pips |
|---|---|---|
{{strategies.zero.rows}}

At a spread of {{strategies.spread}} pips, {{strategies.paid.past}} out of {{strategies.count}} stay in profit on the past and **none on the
future**. EUR/USD can easily cost that much on a standard account with no commission.

**The more trades and the closer the stop, the more the spread costs.** With a 15-pip
stop, a spread of {{strategies.spread}} pips takes a tenth of the risk, from a winning trade and a losing
one alike. Breakout opened **the most trades**, {{strategies.breakout.trades}}, and such a spread would cost it
{{strategies.breakout.cost}}. Work out your own spread in the
[cost calculator](cost-calculator.md).

The slider simplifies things: its spread never changes. In reality it is wider at night
and around news. A wide spread also hits the stop more often, and the calculation
leaves that out.

## What this means and what it does not

**It means:** a ranking of strategies built on history gives you no ground for
choosing. Neither first place nor last said anything about the next year.

**It does not mean:** that the order always inverts and you should pick the
worst. Six strategies is a small sample, and a negative correlation here can
easily be chance. The claim is exactly one: **you cannot lean on such a
ranking.**

This is the very same trap as on the overfitting page. Picking the best of six
strategies is the same selection as picking the best of 54 parameter sets. The
beautiful result goes to whoever tried more variants.

## Why not "comparison on synthetic data"

The repository has `strategies/compare.py`, which compares the same strategies
on **generated** candles. For illustrating the mechanics that is fine; for the
claim "this strategy is better" it is not — the numbers would be invented. So
here it is a real archive, with the time split stated explicitly.

## The mistake I nearly published

The first run produced **zero trades** for London Open Range on both parts. It
looked like a property of the strategy: "it finds no signals."

In fact `london_open.detect` first checks that the data index is a datetime
index and silently returns an empty list otherwise. No error — just "no signals
found". It now produces {{strategies.london_past}} and {{strategies.london_future}} trades.

The same trap twice in one day: **a zero result is more often a broken
measurement than a property of the thing measured.** The test
`test_every_strategy_actually_traded` now fails if a strategy stops receiving
the data it needs.

## Two mistakes I did publish

**The first was in the clock.** London Open Range trades the breakout of **London's first hour**, but the code
used 10:00 UTC. London opens at 08:00 local time, so that was the third hour of
the session in winter and the fourth in summer. With the wrong hour the strategy
came out worst on the past and best on the future, and this page used it as its
main example.

The hour now follows London time:

| London's first hour | UTC | Tashkent (UTC+5) |
|---|---|---|
| Winter | 08:00–09:00 | 13:00–14:00 |
| Summer | 07:00–08:00 | 12:00–13:00 |

With the right hour it loses on both parts: last on the past, second on the
future. The page's conclusion held, but its most striking example was a clock
error.

**The second was in the simulator.** Three Soldiers enters at the open of the
fourth candle, but the stop was checked only from the fifth. Losses that happened
right on the entry candle disappeared, and on the future the strategy was in
profit. Now the entry candle counts, and the profit has turned into a loss.

**Check a beautiful result as strictly as a zero one.**

## What to do about it

1. **Do not choose a strategy from one backtest.** One run is one sample.
2. **Look at the logic, not the bottom line.** A clear reason why a trade should
   work survives a change of period better than a beautiful equity curve.
3. **Check stability.** Different periods, different pairs, different
   parameters. A result that holds in only one combination is not a result.

## Next

- [Ten years and two crises](long-history.md) — Breakout on daily candles since 2017.
- [Why a backtest lies](overfitting.md) — the same trap on parameters.
- [Carrying over to other pairs](multipair.md) — the same on markets.
- [Skill or luck](monte-carlo.md) — a check on your own series.

!!! danger "Not financial advice"
    The numbers are measured on one pair over one period. None of the six
    strategies is recommended for trading — they exist as teaching examples.
