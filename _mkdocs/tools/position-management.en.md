---
widgets: [position-management]
---

# 🎚️ What to do while the trade is open

!!! abstract "This was the hole in the learning path"
    "Before the trade" sizes the risk. The journal reviews the result. But the
    decisions are made **in between** — and those are exactly what the journal
    later flags: moved the stop, closed early, held too long. There was nothing
    to practise the cause on.

    Here the trade is already open. Stop is one ATR, target is 2R, fifteen real
    archive candles ahead. Choose what you will do and you get two numbers: what
    happened on this trade, and what the same plan did across all {{archive.trades}} trades.

<div id="position-management" data-src="../../../data/replay-episodes.json"></div>

---

## What the archive showed

{{archive.episodes}} episodes in both directions — {{archive.trades}} trades. Same entry, same stop, different
behaviour afterwards.

| Plan | Total | Against "just hold" | Random swing | Helped | Hurt |
|---|---|---|---|---|---|
| Just hold | {{archive.hold}} | — | {{archive.hold.noise}} | — | — |
| Breakeven at +1R | {{archive.be.total}} | **{{archive.be.gain}}** | {{archive.be.noise}} | {{archive.be.helped}} | {{archive.be.hurt}} |
| Half off at +1R | {{archive.half.total}} | **{{archive.half.gain}}** | {{archive.half.noise}} | {{archive.half.helped}} | {{archive.half.hurt}} |
| Trail 1R | {{archive.trail.total}} | **{{archive.trail.gain}}** | {{archive.trail.noise}} | {{archive.trail.helped}} | {{archive.trail.hurt}} |

"Random swing" shows how far such a number moves on its own: even if the plan
changes nothing, nine times out of ten it stays within this distance of zero.

## Three conclusions

**No plan gave a reliable gain.** All three differences are smaller than their
random swing. Another set of candles could easily change the order, so "breakeven
is worse than half off" does not follow from this.

**"Helped more often" does not mean "earned more".** Breakeven helped more often
than it hurt ({{archive.be.helped}} against {{archive.be.hurt}}), yet it came out worse than just
holding: the trades it spoiled cost more than the ones it saved. Half off is the
opposite: it hurt more often ({{archive.half.hurt}} against {{archive.half.helped}}), yet it came out better than
just holding. Count the sum in R, not the
number of cases. This is probably the most useful thing on the page.

**Managing a trade does not fix the entry.** With no plan at all this set gave
{{archive.hold}}, and no plan brought it into profit. But this loss is also within
its random swing: the archive does not prove that such an entry always loses.

## An honest caveat

The scheme itself — stop of one ATR, target 2R, entry in both directions with no
analysis — made no money on this archive. It is a common ruler for all four plans, not a working
system. The table does **not** say you should never manage a trade. It says
something else: **test your plan on your own trades** instead of taking it on trust.

As on the [overfitting page](overfitting.md): one archive, one period. Another
set will give other numbers.

## How it is counted

The rule without which the numbers would flatter: **if a candle touched both
the stop and the target, the stop counts.** The order of movement inside a
candle is unknown, so the worse case is taken. Plan triggers are checked after
the stop — otherwise a candle that reached both breakeven and the stop would
look like a win.

If a candle opened already beyond the stop (a gap), the exit is counted at the
opening price. Such a loss is bigger than 1R, just as on a real account.

R is measured against the original risk: a partial close reduces size but does
not rebase the arithmetic.

## Next

- [Replay trainer](replay-trainer.md) — entry and stop placement.
- [Trading journal](../journal/web-journal.md) — the same journal that flags a
  moved stop; now there is somewhere to practise the cause.
- [Skill or luck](monte-carlo.md) — why one series proves nothing.

!!! danger "Not financial advice"
    Measured on {{archive.candles}} candles of {{archive.pairs_count}} pairs. Another set will give other numbers
    — that is part of the lesson, not a disclaimer for form's sake.
