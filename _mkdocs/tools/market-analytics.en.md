---
widgets: [market-analytics]
---

# 📊 When the market moves and what moves together

!!! abstract "Two questions to settle before the trade"
    **When should you sit down to trade?** Not "when it's convenient" — when
    price actually moves. Otherwise you sit through a flat market and invent
    trades out of boredom.

    **How many positions do I really have open?** Three trades on three
    different pairs can turn out to be a single bet repeated three times.

    Both maps are computed from hourly candles of eight pairs,
    {{analytics.from}} → {{analytics.to}} — these are measurements, not opinions.

<div id="market-analytics" data-src="../../../data/market-analytics.json"></div>

---

## What the first map shows

**Almost every pair peaks between 13:00 and 15:00 UTC (18:00–20:00 in Tashkent).**
That is the London–New York overlap: the two largest markets are open at
once, and the peak hourly candle is {{analytics.night_min}}–{{analytics.night_max}} times larger than the
average night one. The full session schedule is on the
[Trading sessions](../practice/trading-sessions.md) page.

**Yen pairs move much further.** GBP/JPY covers {{analytics.peak.GBPJPY}} pips per candle at the
peak, versus {{analytics.peak.EURUSD}} for EUR/USD. The same stop in pips on a yen pair is a
smaller part of its usual move — and ordinary noise takes it out. Position
size is derived from the stop, so the
[position calculator](position-calculator.md) is not a formality here.

**The night (22:00–06:00 UTC) is not quiet for everyone.** EUR/USD and GBP/USD
are quiet at night. For yen pairs Tokyo is open: USD/JPY covers
{{analytics.midnight.USDJPY}} pips at 00:00 UTC, almost as much as at its peak
({{analytics.peak.USDJPY}}). "The market sleeps at night" does not hold for every pair:
check the row of yours.

## What the second map shows

**AUD/USD and NZD/USD move together at {{analytics.corr.AUDUSD.NZDUSD}}. EUR/JPY and GBP/JPY — at {{analytics.corr.EURJPY.GBPJPY}}.**
Such a correlation means: opening both pairs is not two positions but almost
one position with double the lot. If each trade risks 1%, the real risk on that
one idea is nearly 2%.

**Negative correlation of AUD/USD and USD/CAD ({{analytics.corr.AUDUSD.USDCAD}}).** Being long AUD/USD and
USD/CAD at the same time partly cancels itself out: profit on one leg shows
up as a loss on the other, while spread and swap are paid on both.

The total risk across all open trades, counting shared currencies, is what
the [exposure calculator](risk-exposure-calculator.md) computes — that is
exactly its job.

## What to do with this

1. **Trade your strategy's hours.** Breakout systems belong to the session
   overlap; pullback systems can live in the quiet hours. The map shows
   which is which.
2. **Count correlated positions as one.** EUR/USD + GBP/USD ({{analytics.corr.EURUSD.GBPUSD}}) is not
   diversification — it is doubling up.
3. **Come back to the map.** A script recomputes the data and the numbers on
   this page from fresh quotes every week — the matrix drifts, and that is normal.

## Further reading

- [Trading sessions](../practice/trading-sessions.md) — the schedule and the mechanics of the overlaps.
- [Portfolio exposure](risk-exposure-calculator.md) — how much risk is already open.
- [Transfer between pairs](multipair.md) — what one setup gave on eight pairs.

!!! danger "Not financial advice"
    Correlations and volatility are statistics for a specific period
    ({{analytics.from}} → {{analytics.to}}). Around crises and rate shifts the matrix
    changes: pairs that moved together can drift apart. This is a map of
    the terrain, not a weather forecast.
