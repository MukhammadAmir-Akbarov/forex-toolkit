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

Eight pairs, hourly candles, two years, 103 to 211 trades per pair.

| Pair | Transferred | Its own best |
|---|---|---|
| USDCAD | **+33.2R** | +33.2R |
| EURUSD *(home)* | +25.4R | +25.4R |
| GBPJPY | +19.2R | +41.4R |
| NZDUSD | +17.4R | +37.0R |
| AUDUSD | +1.6R | +13.0R |
| USDJPY | +0.1R | +16.0R |
| GBPUSD | −1.5R | +19.2R |
| EURJPY | **−32.4R** | −0.4R |

## The answer turned out subtler than expected

Honestly: I expected a collapse. It did not happen — **six pairs out of eight
stayed positive**. But on USD/JPY that means +0.1R over two years, which is
zero, and the spread is not included. Only four pairs made a clear profit.

But the thing to look at is not the sign. It is these three.

**The range is 65.6R.** From −32.4R on EUR/JPY to +33.2R on USD/CAD. Had you
picked the "wrong" pair, you would have lost while following the very same
rules.

**The home pair did not win.** EUR/USD, the one everything was tuned on, came
only second. So the parameters are not "sharpened for EUR/USD" — they are
simply one set among many.

**Fitting promises almost three times what transferring delivers.** Summed over
all pairs: transferred **+63.1R**, fitted per pair **+184.8R**. That 2.9×
difference is
exactly the beautiful number shown in advertising — obtained by choosing after
the fact, which is what the [overfitting page](overfitting.md) is about.

**Six pairs out of eight prefer their own parameters.** If every pair has its
own "best", then "best" is a property of the sample, not of the strategy. On
EUR/JPY even fitting did not help: the best of 54 settings still ended in loss.

## The mistake I nearly published

The first run produced zero and four trades over two years on the JPY pairs. It
looked like a ready-made conclusion: "the strategy does not work on yen pairs."

The conclusion would have been false. The pip on JPY pairs is 0.01, not 0.0001,
and I was not passing it. The filter "price within N pips of the EMA" was
computed in units a hundred times too large and almost never triggered. After
the fix GBP/JPY produced 103 trades and **+19.2R**.

The moral is not only technical. Before explaining a weak result by properties
of the market, check whether the measurement is at fault. The test
`test_jpy_pairs_were_measured_with_their_own_pip` now fails if the pip size
becomes shared again.

## What to do about it

1. **Check a strategy on several pairs.** One pair is one sample.
2. **Do not tune parameters per pair.** It makes the report look almost three
   times better and adds nothing to the future result.
3. **Look at the worst pair, not the average one.** You do not trade the
   average; you trade a specific pair.

## Next

- [Why a backtest lies](overfitting.md) — the same trap along the time axis.
- [Skill or luck](monte-carlo.md) — a check on your own series of trades.

!!! danger "Not financial advice"
    The numbers are measured on eight pairs over one period. Over another period
    they will differ — which is the content of this page.
