---
widgets: [dom-trainer]
---

# 🧱 Order Book & Tape Trainer

!!! abstract "What this is"
    The only way to learn order flow is **practice**, not one more article.
    This is a book (DOM) and tape simulator: you watch 25 ticks, then the
    tape stops — and you predict where the next 5 ticks will go. The book
    imbalance here carries a **weak but real** signal — just like a live market.

<div id="dom-trainer"></div>

---

## How to play

1. Press **“Start round”** — simply watch 25 ticks: which side of the book
   holds more size, what prints hit the tape, whether any are large.
2. The tape stops. Choose **⬆ Up** or **⬇ Down** for the next 5 ticks.
3. Read the breakdown: right or wrong, and how the imbalance related to the outcome.
4. A series is 10 rounds. Your best score is saved in the browser.

## What counts as skill

One series is only 10 predictions, and luck is easy to mistake for skill. Here is
how often a plain coin gets the same score or better:

| Score | A coin gets this or more |
|---|---|
| 7 out of 10 | 17.2% — every sixth series |
| 8 out of 10 | 5.5% — one series in 18 |
| 9 out of 10 | 1.1% — one series in 93 |
| 20 out of 30, three series in a row | 4.9% — one case in 20 |

So **9+ out of 10**, or **20+ out of 30** over three series in a row, looks like
skill, while **7–8 out of 10** is a good score but not proof yet. **5–6 out of 10** —
coin-flip level: don't be discouraged, that's the trainer's main lesson.
Count every series in a row, not just your best one.

The book gives a **probability, not an answer**, and the signal is weak by
design — on a real market, spread and noise eat even more of it.

Anyone promising you can “see where price will go” from the book is selling
an illusion. The real skill is knowing when the odds are slightly better than
usual — and trading only with an edge from risk management.

## What to carry over to a live market

- **Imbalance beats the last print.** One large print is noise; a persistent
  size advantage on one side is information.
- **A large print against the imbalance is often a trap.** Absorption of a
  big order without price movement says more than the order itself.
- **A prediction is a bet on probability.** Even a correct read loses 3–4
  times out of 10. That's why no skill replaces a stop loss.

## Further reading

- [Order Flow / Volume Profile](../growth/order-flow-volume-profile.md) — the theory: delta, absorption, volume profile.
- [Market structure](../practice/market-structure.md) — where those 5 ticks head on the bigger scale.
- [Replay trainer](replay-trainer.md) — the same exercise, on candlesticks.

!!! danger "Not financial advice"
    The simulation is a teaching model, not a promise of income. The signal in
    the trainer is stronger than a real book's imbalance, and ignores spread,
    slippage and commissions. 7 out of 10 here ≠ 70% on a live account.
