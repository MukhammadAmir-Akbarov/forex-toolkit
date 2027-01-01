---
widgets: [chapter-quiz]
---

# 🎯 LOT — the one thing that will make or break you

!!! abstract "From a real trader's practice (2 years, ~8,000 signals)"
    This chapter is not textbook theory. This is **the most important observation** an experienced trader drew from 2 years of daily gold trading and statistics tracking:

    > **"Pips, SL, TP — all of that is secondary. The main focus must be on the LOT. What makes you or breaks you is the LOT, not the entry point."**

---

## 🚨 Why are 68% of traders in the red?

Real statistics from a channel with thousands of subscribers:

```
22% — in profit (correct risk selection)
68% — in the red (oversized lots)
10% — at zero / just starting out
```

The reason for the 68% is **always the same**: they slowly grind out pennies of profit, and then **one trade with a large lot** wipes out an entire month's results.

!!! danger "Example from practice"
    Deposit $100. A trader opens a **0.1 lot** position on gold (XAUUSD).

    - 1 pip = ~$1 (for 0.1 lot)
    - Stop-loss at 50 pips = **$50 loss** = **50% of the deposit in one trade**
    - 2 stops in a row = deposit cut in half

    **This is not trading. This is a lottery.**

---

## 📐 Lot sizing rule from a practitioner

The exact formula in his own words:

> **«$100 баланси - 0,01 дан максимал 3-4 та очинг ундан кўп эмас. Мусилмончилик аста секинли билан.»**
>
> *Translation: with a $100 balance — open a maximum of 3–4 positions at 0.01 lot each. Calmly, without rushing.*

### "LOT vs Balance" table (from practice)

| Balance | Max lot per position | Max simultaneous positions | Max total lot |
|---|---|---|---|
| $100 | 0.01 | 3-4 | 0.04 |
| $300 | 0.03 | 3-4 | 0.12 |
| $500 | 0.05 | 3-4 | 0.20 |
| $1,000 | 0.10 | 3-4 | 0.40 |
| $5,000 | 0.50 | 3-4 | 2.00 |
| $10,000 | 1.00 | 3-4 | 4.00 |

!!! warning "This is not «you can go higher». This is the ceiling."
    If you opened a 0.05 lot position on a $100 balance — you are gambling at a casino, not trading.

!!! danger "This table is NOT a substitute for calculating risk from the stop"
    The table has neither a stop-loss nor an instrument — but real risk depends on
    exactly those. Example: 0.01 lot on gold (XAUUSD) with a 150-pip stop means
    approximately **$15** of risk. On a $100 deposit that is **15% per trade**, and 3–4
    positions already mean tens of percent. This **grossly violates** the project rule "risk ≤ 1%".

    Always calculate size from risk and stop, not from balance:
    **risk ($) = lot × stop (pips) × pip value**. Use the
    [position calculator](../tools/position-calculator.md) to do the math. The table above is only
    an upper lot boundary, to be used once the risk-based calculation has already been done.

---

## 🎯 Why so small?

### 1. Psychology of decisions at different lot sizes

When you are in a position at **2% of your deposit**, you think:
> "Okay, the market moved against me. I'll wait for my stop — it's in place."

When you are in a position at **20% of your deposit**, you think:
> "I can't afford this loss! I'll move my stop right now, it'll bounce back..."

**Large lot → panic decisions → moved stop → disaster.**

### 2. Drawdown must be survivable

A streak of 5 losing trades in a row is **normal** even for a good strategy.

- At lot 0.01 (risk 1%): drawdown = -5% → you survive and keep trading
- At lot 0.05 (risk 5%): drawdown = -25% → psychologically brutal, you start breaking rules
- At lot 0.1 (risk 10%): drawdown = -50% → deposit is nearly wiped out

---

## 💡 Quotes from an experienced trader on lot size

!!! quote "On lot — the main point"
    *«Трайдингда 1-устивор ахамият бериш керак бўлган ягона нарса бу - ЛОТ!!! Сизни бор хам йўқ хам қиладиганни шу - ЛОТ!!!»*

    **Translation:** In trading, the single thing you must prioritize above all else is the LOT. What will make you wealthy or leave you with nothing — that is the LOT.

!!! quote "On a good strategy"
    *«Нима учун яхши даромадда бўлган пайтингиздаги стратегиянгизни доимий ишлатмайсиз майдалаб бўлса хам - муҳими фойдадасизку.»*

    **Translation:** Why don't you consistently use the strategy that brought you good income, even in small amounts? The point is — you are in profit.

!!! quote "On discipline"
    *«ЛОТни хурмат қилишни ўрганмас экансиз, ишонинг лучше трейдингдан кетиш керак.»*

    **Translation:** If you don't learn to respect the LOT — believe me, it is better to leave trading altogether.

---

## ✅ Checklist: "Do I respect the lot?"

Check yourself before every trade:

- [ ] My lot is ≤ 0.01 per every $100 of balance
- [ ] I am opening no more than 3–4 positions simultaneously
- [ ] My potential loss on this trade is ≤ 1% of balance
- [ ] If I lose — it will be unpleasant, but not a catastrophe
- [ ] I am NOT increasing lot size after a losing trade to "get even"
- [ ] I am NOT increasing lot size after a winning trade out of euphoria

!!! danger "If even one item is NO — do not open the trade."

---

---

<div id="chapter-quiz" data-quiz-key="lot-discipline"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "The main reason most traders lose, per the chapter's statistics:",
    "options": [
      "Bad entry points",
      "Trading too often",
      "Oversized lots",
      "The wrong broker"
    ],
    "answer": 2,
    "explain": "68% are in the red because of oversized lots: cents of profit are collected for weeks, then one big-lot trade wipes out the month."
  },
  {
    "q": "Deposit $100, gold 0.1 lot, 50-pip stop. What is the loss if stopped?",
    "options": [
      "$1 — 1% of the deposit",
      "$5 — 5% of the deposit",
      "$10 — 10% of the deposit",
      "$50 — 50% of the deposit"
    ],
    "answer": 3,
    "explain": "For 0.1 lot of gold a pip is ≈ $1: 50 pips = $50 = 50% of the deposit in a single trade. That's a lottery, not trading."
  },
  {
    "q": "What should position size be calculated from, per the project rule?",
    "options": [
      "From the balance: bigger account, bigger lot",
      "From confidence in the signal and the trend",
      "From the money at risk and the stop size",
      "From free margin and available leverage"
    ],
    "answer": 2,
    "explain": "risk ($) = lot × stop (pips) × pip value. The 'lot vs balance' table is only an upper cap after the risk-based calculation."
  }
]
</script>

## 🔗 What to read next

- [Position Calculator](../tools/position-calculator.md) — calculate your correct lot size
- [Win Rate × Risk-Reward](../tools/winrate-rr-calculator.md) — what math you need to maintain
- [Trading Psychology](../extras/psychology.md) — why your brain wants to break lot rules
- [Anti-Tilt Protocol](../extras/anti-tilt-protocol.md) — what to do when you have already broken them

---

!!! info "Source of observations"
    This chapter is based on an analysis of a 2-year archive of public messages from an experienced Uzbek trader. All generalizations have been verified against ~8,000 signals and the channel's public statistics. This is **not a retelling of specific signals**, but an extracted methodology.
