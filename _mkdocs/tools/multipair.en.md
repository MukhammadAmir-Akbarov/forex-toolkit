---
widgets: [multipair]
---

# 🌍 Does the tuning carry over to other pairs

!!! abstract "The neighbouring question to overfitting"
    On the [previous page](overfitting.md) the tuning did not survive a move
    **through time**. Here the question runs along another axis: does it survive
    a move **between markets**?

    We take the parameters that came out best on EUR/USD and apply them without
    a single change to seven other pairs. Answer first — then look at the table.

<div id="multipair" data-src="../../../data/multipair.json"></div>

---

## What came out

Eight pairs, hourly candles, two years, {{multipair.trades_min}} to {{multipair.trades_max}} trades per pair.
The home pair is EUR/USD, shown in bold.

| Pair | Transferred | Its own best |
|---|---|---|
{{multipair.rows}}

## The answer turned out subtler than expected

Honestly: I expected a collapse. It did not happen — **{{multipair.profitable}} pairs out of {{multipair.pairs}}
stayed positive**. But on USD/JPY and AUD/USD that means {{multipair.USDJPY.r}} and {{multipair.AUDUSD.r}}
over two years, which is almost zero, and the spread is not included. Only four
pairs made a clear profit.

But the sign is not the thing to look at. Look at four other things.

**The range is {{multipair.spread}}.** From {{multipair.worst_r}} on {{multipair.worst}} to {{multipair.best_r}} on {{multipair.best}}. Had you
picked the "wrong" pair, you would have lost while following the very same
rules.

**The home pair did not win.** EUR/USD, the one everything was tuned on, came
only second. So the parameters are not "sharpened for EUR/USD" — they are
simply one set among many.

**Fitting promises far more than transferring delivers.** Summed over all
pairs: transferred **{{multipair.moved}}**, fitted per pair **{{multipair.fitted}}**. That {{multipair.ratio}}×
difference is
exactly the beautiful number shown in advertising — obtained by choosing after
the fact, which is what the [overfitting page](overfitting.md) is about.

**{{multipair.own}} pairs out of {{multipair.pairs}} prefer their own parameters.** If every pair has its
own "best", then "best" is a property of the sample, not of the strategy. On
EUR/JPY even fitting did not help: the best of all tested settings still ended in loss.

## The mistake I nearly published

The first run produced zero and four trades over two years on the JPY pairs. It
looked like a ready-made conclusion: "the strategy does not work on yen pairs."

The conclusion would have been false. The pip on JPY pairs is 0.01, not 0.0001,
and I was not passing it. The filter "price within N pips of the EMA" was
computed in units a hundred times too large and almost never triggered. After
the fix GBP/JPY produced {{multipair.GBPJPY.trades}} trades and **{{multipair.GBPJPY.r}}**.

The moral is not only technical. Before explaining a weak result by properties
of the market, check whether the measurement is at fault. The test
`test_jpy_pairs_were_measured_with_their_own_pip` now fails if the pip size
becomes shared again.

## What to do about it

1. **Check a strategy on several pairs.** One pair is one sample.
2. **Do not tune parameters per pair.** It makes the report look
   better and adds nothing to the future result.
3. **Look at the worst pair, not the average one.** You do not trade the
   average; you trade a specific pair.

## Next

- [Why a backtest lies](overfitting.md) — the same trap along the time axis.
- [Skill or luck](monte-carlo.md) — a check on your own series of trades.

!!! danger "Not financial advice"
    The numbers are measured on eight pairs over one period. Over another period
    they will differ — which is the content of this page.
