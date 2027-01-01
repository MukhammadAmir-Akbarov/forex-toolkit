---
widgets: [chapter-quiz]
---

# 📡 News Trading — Safe Entry Protocol

!!! abstract "Why this matters"
    News events are the **most dangerous moments** for position traders and the **best moments**
    for momentum traders. The difference between a loss and a profit is a **protocol**: knowing
    WHAT to trade, HOW to trade, and WHEN not to trade at all.

!!! danger "Risk warning"
    News trading involves **extreme volatility**, spread widening, slippage, and gaps.
    **Do not open a new trade within 30 minutes before and 30 minutes after** a major release
    (NFP, rate decision, CPI). Close or reduce an already open one in advance, and do not move
    its stop further away. Until you have 3+ months of demo experience, do not trade news at all.

---

## Table of Contents

1. [Why News Is So Dangerous for Markets](#1-why-news-is-so-dangerous-for-markets)
2. [Economic Calendar — How to Read It](#2-economic-calendar--how-to-read-it)
3. [Key Events — Importance Hierarchy](#3-key-events--importance-hierarchy)
4. [Safe News Trading Strategies](#4-safe-news-trading-strategies)
5. [NFP (Non-Farm Payrolls) Tactics](#5-nfp-non-farm-payrolls-tactics)
6. [FOMC (Fed Meeting) Tactics](#6-fomc-fed-meeting-tactics)
7. [Stop-Loss in News Trading](#7-stop-loss-in-news-trading)
8. [Pre-Entry Checklist](#8-pre-entry-checklist)

---

## 1. Why News Is So Dangerous for Markets

When key data is released, the following happens:

1. **Algorithmic traders** (HFT bots) read data in **milliseconds** and reprice quotes instantly
2. **Spread widens** — on some pairs from 0.5 pips to 20–50 pips at release moment
3. **Liquidity disappears** — brokers pull orders from the book to avoid being on the "wrong"
   side of the trade
4. **Slippage** — Market orders execute 5–30 pips worse than expected

```
Example: NFP comes in much stronger than forecast
Before release: EUR/USD bid/ask = 1.08450 / 1.08453 (0.3 pip spread)
Release moment: spread widens to 1.07900 / 1.09000 (!!!!)
2–3 seconds later: 1.07980 / 1.07990 — market "found" new price
```

If you had a Sell-stop at 1.08100 — it executes at 1.07920 (18 pip slippage).

---

## 2. Economic Calendar — How to Read It

Main sources (free, with history and forecasts):
- **Forex Factory** (forexfactory.com) — industry standard
- **Investing.com** — with country filters
- **Dailyfx.com** — with analysis

### Forex Factory color meanings:

| Color | Importance | What to do |
|---|---|---|
| 🔴 Red | High — market can move 50–300+ pips | **Close positions** or don't enter |
| 🟠 Orange | Medium — 10–50 pip move | Caution, reduce size |
| 🟡 Yellow | Low — less than 10 pips | Usually can be ignored |

### Three numbers in the calendar:

```
Event: Non-Farm Payrolls (NFP)
Previous: 175K  ← last month's number (may be revised)
Forecast:  180K  ← analyst consensus
Actual:    220K  ← real value (appears at release time)
```

**Market reaction logic:**
- Actual >> Forecast → **positive surprise** → country's currency strengthens
- Actual << Forecast → **negative surprise** → country's currency weakens
- Actual ≈ Forecast → weak reaction or "sell the news"

!!! warning "'Buy the rumor, sell the news'"
    The market has often **already priced in** expected data. If NFP comes in exactly at
    forecast — there may be no reaction, or it may reverse (profit-taking).

---

## 3. Key Events — Importance Hierarchy

### Level 1 (🔴🔴🔴 — always close positions)

| Event | Currency | Frequency | Expected move |
|---|---|---|---|
| **NFP** (Non-Farm Payrolls) | USD | 1st Friday of month | 80–200 pips |
| **FOMC Interest Rate Decision** | USD | 8× per year | 100–300 pips |
| **FOMC Press Conference** | USD | 8× per year | 50–150 pips |
| **ECB Rate Decision** | EUR | 8× per year | 80–200 pips |
| **BoE Rate Decision** | GBP | 8× per year | 80–200 pips |
| **US CPI** (inflation) | USD | Monthly | 50–150 pips |
| **US GDP** | USD | Quarterly | 30–100 pips |

### Level 2 (🟠🟠 — caution)

- PMI Manufacturing & Services (EUR, USD, GBP)
- Retail Sales (USD, EUR)
- Consumer Confidence (USD)
- Jobless Claims (USD, weekly)

### Level 3 (🟡 — can be ignored)

- Building Permits, Factory Orders and other "secondary" US data

---

## 4. Safe News Trading Strategies

### Strategy A: "Wait for the dust to settle" (recommended for beginners)

```
1. News released (for example at 13:30 UTC = 18:30 Tashkent)
2. Wait 30 minutes (spread normalizes, noise settles)
3. Look at the DIRECTION of the impulse
4. Enter in the direction of the impulse on a pullback (Limit order)
5. SL — behind the opposite extreme of the first 5 minutes
```

Advantage: less slippage risk, trading the fact rather than the forecast.

### Strategy B: Straddle before the news

```
1. 30 minutes before release, market forms a range (consolidation)
2. Place Buy Stop ABOVE the range + Sell Stop BELOW the range
3. Price breaks in any direction — one order triggers
4. Cancel the other order manually or use OCA (One Cancels All)
```

!!! warning "Straddle risk"
    If both orders trigger (first one direction, then reversal) — loss × 2.
    **Always set SL** for each order. Don't use on pairs with wide spreads.

    This setup breaks the "30 minutes before and 30 minutes after" rule: the trade opens at the
    very moment of the news. It is not for beginners — it is here to understand, not to copy.

### Strategy C: Positional trading on the central bank cycle (advanced)

If the Fed has been raising rates for several months → upward USD trend is sustained.
No need to trade every meeting — just trade **in the direction of the rate trend**.

---

## 5. NFP (Non-Farm Payrolls) Tactics

NFP is the most important monthly US report. Released on the **first Friday of each month**: 13:30 UTC = 18:30 Tashkent in winter, 12:30 UTC = 17:30 Tashkent in summer.

### EUR/USD behavior around NFP:

```
30 min before: sideways, low volume, spread starts widening
At release: 50–200 pip move in 1–3 seconds
1–5 min after: reversal of 30–50% of initial move (shakeout)
15–30 min after: real direction of the day forms
```

### NFP Protocol:

The times below are for winter. In summer everything is one hour earlier.

NFP comes out on a Friday, and by the checklist a beginner opens no trades on Friday after 18:00 Tashkent time. So a beginner only watches here. Step 5 is for those who have more than 3 months on demo and have written this exception into their trading plan in advance.

1. **Before 13:00 UTC (18:00 Tashkent)** — check open positions. If any — close or reduce them. Do not move the stop further away.
2. **13:00–13:30 UTC (18:00–18:30 Tashkent)** — don't open new positions. Spread already widening.
3. **13:30 UTC (18:30 Tashkent)** — DO NOTHING. Watch the data.
4. **13:30–14:00 UTC (18:30–19:00 Tashkent)** — wait: the "first shakeout" (false move in opposite direction) passes and the second move begins.
5. **After 14:00 UTC (19:00 Tashkent)** — enter in the direction of the **second** move with Limit order on pullback.
6. **SL** — below/above the low/high of the first 10 minutes post-release.
7. **TP** — 1.5–2× the SL (min RR 1:1.5, target 1:2).

!!! success "Successful NFP example"
    ```
    NFP: actual 250K vs forecast 180K (strong USD positive)
    EUR/USD drops from 1.0850 to 1.0790 in 10 seconds
    Pullback to 1.0810 (shakeout up)
    Enter Sell Limit at 1.0808
    SL = 1.0845 (above shakeout high), TP = 1.0752
    Risk 37 pips, target 56 pips (RR ≈ 1:1.5)
    ```

---

## 6. FOMC (Fed Meeting) Tactics

FOMC — **8 times per year**, usually Wednesday. The decision comes at 19:00 UTC = 00:00 Tashkent (already Thursday) in winter
and at 18:00 UTC = 23:00 Tashkent in summer. The press conference starts 30 minutes after the decision.

### Three reaction scenarios:

| Scenario | What happened | USD reaction |
|---|---|---|
| **Hawkish Surprise** | Rate hiked more than expected or rhetoric is hawkish | USD strengthens |
| **Dovish Surprise** | Rate cut or hints at future cuts | USD weakens |
| **As Expected** | Rate and rhetoric exactly per forecast | USD neutral or "sell the news" |

### Press conference nuance:

First reaction (immediate) — to the **rate decision itself**.
Second reaction (30 minutes later and beyond) — to **the Fed Chair's words**.

Sometimes they go in **opposite directions**: rate held (neutral), but the Chair said "ready to cut"
→ USD falls.

!!! tip "How to trade FOMC"
    No need to trade at the moment of the decision. Best time — **30 minutes after the press conference or later**,
    when the market has processed the information. Spread normalized, direction visible.

---

## 7. Stop-Loss in News Trading

Widened spread = **your SL can trigger before price reaches it**.

```
Sell entry at 1.0830, SL set at 1.0850 (20 pips above entry)
At the news moment the spread is 6 pips: Bid = 1.0846, Ask = 1.0852
A Sell closes on the Ask → SL triggers, though the chart (Bid) never reached 1.0850
Then price fell to 1.0760 — but you're already out
```

### SL rules for news:

1. **Do not move the stop of an open trade further away** before news — close or reduce the position. If you enter after the release, set the SL 1.5× wider than normal from the start and cut the lot so the risk in money does not grow
2. **Never place SL exactly on a level** — always behind it (+3–5 pip buffer)
3. **OCO (One Cancels Other)** — if placing both sides, both need SL
4. **Don't expect "good" fills** — with wide spread, accept reality

---

## 8. Pre-Entry Checklist

- [ ] Have I checked the economic calendar for the next 4 hours?
- [ ] Have I closed or reduced open positions? (I do not move the stop further away)
- [ ] Do I know the forecast and what "good" and "bad" numbers look like?
- [ ] Am I waiting 30 minutes after the release before entering?
- [ ] Does my SL account for wider spread (+30–50% of normal)?
- [ ] Is position size reduced (max 0.5% of account per trade)?
- [ ] Do I have a plan "B" if price goes the other way?

!!! quote "Experienced trader's rule"
    *"You don't have to trade every news event. The best trade is the one you skipped,
    rather than the one that emptied your account."*

!!! tip "Test yourself"
    Run the protocol through six real situations — from CPI and NFP to the Swiss
    central bank decision of 2015: [news simulator](../tools/news-simulator.md).

---


---

<div id="chapter-quiz" data-quiz-key="news-trading-protocol"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "A position is open and a 'red' release hits in 20 minutes. What does the protocol say?",
    "options": [
      "Move the stop further away so it isn't hit",
      "Add in the direction of the expected news",
      "Close the position or move it to breakeven",
      "Change nothing: the stop already limits the loss"
    ],
    "answer": 2,
    "explain": "Red events move the market 50–300+ pips with widening spreads — close the position or move it to breakeven, and don't open new ones."
  },
  {
    "q": "What happens to the spread during a major release?",
    "options": [
      "Narrows: many orders come into the market",
      "Widens: from under a pip to 20–50 pips",
      "Stays the same: the broker has fixed it",
      "Widens, but by no more than one pip"
    ],
    "answer": 1,
    "explain": "Liquidity vanishes, brokers pull orders from the book — the spread spikes and market orders fill with slippage."
  },
  {
    "q": "The recommendation for beginners on major news trading:",
    "options": [
      "Enter in the first second while price is fast",
      "Place orders on both sides of price in advance",
      "Trade the usual lot with a wider stop-loss",
      "Open no trades 30 minutes before and 30 after"
    ],
    "answer": 3,
    "explain": "News means extreme volatility, gaps and slippage. First comes demo and observation, not battle."
  }
]
</script>

*← [Trading sessions](trading-sessions.en.md) · [Technical analysis →](../docs/technical-analysis.en.md)*
