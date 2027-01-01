# 🕰️ Ten years and two crises: what happened to the strategy

!!! abstract "Why this page exists"
    The other strategy checks on this site use two years of hourly candles: the source
    gives them no further back, and there is no crisis in them. Here are daily
    EUR/USD candles for {{history.from}}–{{history.to}}. Inside are March 2020, when
    [the pandemic hit the markets](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/),
    and 2022, when the euro became cheaper than the dollar.

    Nothing was tuned to history: we took the teaching strategy Breakout as it is.

## The short answer

- Trades: {{history.trades}}, result: **{{history.total}}**. Ten years of work came to **zero**.
- The worst drawdown: **{{history.drawdown}}**.
- The last account high: {{history.no_high.from}}. {{history.no_high.years}} years passed, and by the end of {{history.to}}
  **there was still no new one**.
- The worst came outside the crises. **The worst year was 2019, the quietest one**.

R is the risk on one trade. If you risk $5, then 1R is $5.

## Year by year

| Year | Trades | Result | Daily price range, pips |
|---|---|---|---|
{{history.rows}}

Breakout buys when a day closes above the high of the previous twenty days, and
sells when it closes below the low. The stop is one and a half
[ATR](../docs/technical-analysis.md), the target is twice as far as the stop. A
trade is counted in the year it closed.

A year has {{history.year_min}}–{{history.year_max}} trades. One such year cannot tell you whether a strategy is
good or bad: chance easily produces it.

## March 2020

Price moved **{{history.march.range}} pips a day** on average, against {{history.y2019.range}} in the calm 2019.
The strategy closed {{history.march.trades}} trades that month, **about zero in total**.

The stop here is measured in ATR: when the market speeds up, the stop gets wider,
and the lot gets smaller for the same risk. So the worst trade of that month gave
{{history.march.worst}}, an ordinary loss at the stop. On such days the usual 20-pip stop is easily
hit by ordinary price movement.

But a stop is not a guarantee. The worst trade in ten years gave **{{history.worst}}**, and it
happened outside the crises, **in February 2025**: after the weekend price opened beyond the stop.

## The year 2022

The euro fell from {{history.fall.open}} to {{history.fall.low}}. It was a big move in one direction, and Breakout is
built to catch a move that continues. Yet the year ended at **{{history.y2022.r}}**: after a breakout
price came back to the stop more often than it reached the target.

Guessing where the year will go and earning on it are different things.

## The worst drawdown

The account went down from {{history.drawdown.from}} to {{history.drawdown.to}}, **more than four years**. At 0.5% risk per
trade that is about {{history.drawdown.half}} of the account, and twice as much at 1%.

The money survives such a drawdown. The question is about you: can you follow the
rules for four years while the account shrinks? The
[drawdown calculator](drawdown-recovery.md) shows how much you need to earn to get back.

## What these numbers leave out

- **The spread is included, but it is flat.** Each trade pays {{history.spread}} pips, {{history.cost}} in total. That
  is little because the stop is wide here, usually {{history.stop}} pips. For the same Breakout on
  hourly candles this spread takes {{strategies.breakout.cost}} in two years:
  [move the slider](strategy-ranking.md). In a crisis the spread is wider, and the calculation ignores that.
- **Swap is not included.** A trade lived {{history.nights}} nights on average. Every half a pip of swap
  per night against you is another {{history.swap_half}} of loss over ten years.
  [What swap is](../docs/broker-mechanics-101.md#5-swap--the-cost-of-holding-a-position-overnight).
- **The daily version is not the hourly one.** Different candles, different stops,
  different trades. This page cannot tell you how the hourly strategy would have
  gone through 2020.
- **The daily close is restored.** In the source's daily candles the close repeats
  the open. We used the open of the next candle instead. On hourly candles of the last
  two years the number of trades came out almost the same, and the result was also
  about zero.
- **One pair and one strategy.** The site's main strategy did not fit here: its
  settings are in pips for hourly candles. Breakout has no such settings.

The prices themselves were checked against the
[official ECB rate](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html):
in all ten years it never left the daily range of our candles by more than
10 pips.

## What to do about it

1. **Ask about the bad years.** If someone shows you a profitable chart, check whether
   it contains 2020 and 2022, and how deep the worst drawdown was.
2. **Look beyond the total.** You have to live through the drawdown and the time without
   a new high, while the total is visible only at the end.
3. **Keep risk at 0.5% per trade, 1% at most.** A bad stretch lasting years is
   normal, not a malfunction.
4. **Do not wait for a crisis to profit from it.** Do not open new trades for 30 minutes
   before and after important news: [how to behave around news](../practice/news-trading-protocol.md).

## Next

- [Which strategy is better](strategy-ranking.md) — the spread and six strategies on hourly candles.
- [Why a backtest lies](overfitting.md) — what happens when you do tune the settings.
- [Skill or luck](monte-carlo.md) — a check on your own series.

!!! danger "Not financial advice"
    This is a measurement of one teaching strategy on one pair. We do not recommend
    trading it, and the past does not promise the future.
