---
widgets: [_pip-math, stop-trainer]
---

# 🛑 Place the stop: a trainer on real candles

!!! abstract "What it is"
    You get an hourly chart from the archive, the trade direction and the entry
    price. All that is left is the stop. After you answer you see whether it is in
    the right place, how many pips it is, what lot it gives at 0.5% risk and what
    price did next.

<div id="stop-trainer" data-src="../../../data/replay-episodes.json"></div>

---

## How the grade works

The stop is correct if it passes all three checks:

| Check | What it takes | Why |
|---|---|---|
| Behind the structure | The stop is at least 5 pips beyond the nearest low. For a sell, beyond the nearest high | If price breaks that place, the trade idea has failed |
| Outside the noise | At least one ATR between the entry and the stop | ATR is the average candle range. An ordinary candle will touch a closer stop |
| Nothing extra | No more than one ATR beyond what is needed | The further the stop, the smaller the lot and the further the 1:2 target |

**The nearest low** is the last candle that went lower than its two neighbours on
the left and two on the right. If price went even lower after that, the new lowest
point counts. For a sell everything is mirrored: the nearest high.

The 5-pip buffer comes from the [strategy breakdown](../docs/strategy-details.md),
and "no closer than one ATR" from the [lesson on orders](../docs/order-types-mechanics.md).

## Example

Buying EUR/USD at 1.0860. The nearest low is 1.0842, ATR is 12 pips.

1. The low is 18 pips away, **23 pips** with the buffer. That is more than one ATR.
2. The stop goes to **1.0837**. Beyond 35 pips from the entry is already too much.
3. A $1000 balance at 0.5% risk is $5. Lot: 5 ÷ (23 × 10) = 0.0217, rounded down to **0.02**.
4. The 1:2 target is 46 pips away, at 1.0906.

## Why the outcome does not affect the grade

One trade does not prove the stop was right. The market hits good stops too, and a
random one sometimes makes money. So the trainer first grades where the stop is and
only then shows what happened next.

If your stop was wrong, you also see how the stop by the rule would have ended.
Sometimes it does worse than yours, and that is normal. The rule can only be tested
on a long series: at least 50 demo trades.

## What the trainer simplifies

- **The entry is already chosen.** With the trend, and in a range it alternates
  between buying and selling. It is not a signal or an example of a good entry.
- **Hard spots are left out.** If the correct stop is further than 4 ATR, the chart is
  not here. In real life such a trade is better skipped: the stop is too far away.
- **Only 15 candles follow.** If a candle touched both the stop and the target, the
  stop counts: an hourly candle does not show which came first.
- **No spread and no news.** In real trading you do not open a new trade within 30
  minutes before an important release or 30 minutes after it.

## How to practise

1. Do 10 charts in a row. Aim for 8 correct.
2. Find the low or the high by eye first, and only then move the stop.
3. If you miss, the rule goes to your [flashcards](flashcards.md) by itself, under the "🔁 My mistakes" filter.

## Next

- [Position calculator](position-calculator.md) — the lot for your stop and balance.
- [Replay Trainer](replay-trainer.md) — the whole trade: entry, stop and target.
- [What to do while the trade is open](position-management.md) — why you do not move the stop away.

!!! danger "Not financial advice"
    This is a learning exercise on past prices. It does not tell you where the market will go.
