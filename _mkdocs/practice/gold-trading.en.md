---
widgets: [chapter-quiz]
---

# 🥇 Trading gold (XAUUSD) — what you need to know

!!! abstract "Why a dedicated chapter on gold?"
    In Uzbek and Central Asian trading communities **gold (XAUUSD) is pair #1**, not EUR/USD as in Western textbooks.

    From a 2-year archive of a real trader's signals: **~75% of all signals are XAUUSD**. This chapter is therefore focused specifically on gold.

---

## 📊 What is XAUUSD

- **XAU** — the symbol for gold (from Latin *aurum*)
- **USD** — the US dollar
- **XAUUSD** — the price of 1 troy ounce of gold in dollars

**Example:** XAUUSD = 2150.50 means "1 troy ounce of gold costs 2150.50 dollars".

### Contract size at standard brokers (Exness, IC Markets, FxPro):

| Lot | Ounces | Value of 1 pip (pip = 0.10) | Price move of $1 |
|---|---|---|---|
| 0.01 (micro) | 1 | **$0.10** | $1 |
| 0.1 (mini) | 10 | **$1** | $10 |
| 1.0 (standard) | 100 | **$10** | $100 |

!!! warning "A pip on gold ≠ a pip on forex"
    On EURUSD 1 pip = 0.0001
    On XAUUSD 1 pip = **0.10 (ten cents in price)**

    The spread on gold at most brokers is 2-4 pips, and up to 10-20 pips during news events.

---

## 🧠 Gold's character — not like a forex currency

A dangerous idea also turns up in traders' practice:

> *«Тилланинг характери ва ундан фойдаланган ҳолда FULL MARGIN да кириш точкалари берилади.»*
>
> (≈ "If you know gold's character, you can enter even on full margin.")

!!! danger ""FULL MARGIN" is a way to lose the account, not a strategy"
    Entering on full margin means risking tens of percent of the account in one trade.
    With gold's daily range of 150-500 pips, **one** move against you wipes the account out.
    No "knowledge of its character" cancels the math of risk.

    The project's rule does not change: **risk ≤ 1% of the account per trade**, and position
    size comes from the stop-loss, not from "confidence". See
    [risk management in the guide](../forex-guide.md) and the
    [position calculator](../tools/position-calculator.md). The quote above is here
    as an example of what you must **not** do.

### What is characteristic of gold (but not EUR/USD):

| Property | EUR/USD | XAUUSD (Gold) |
|---|---|---|
| Daily range | 60-100 pips | **150-500 pips** |
| Reaction to news (NFP, CPI, FOMC) | moderate | **very strong** |
| Geopolitical impact | weak | **strong** (wars, crises) |
| Correlation with DXY (USD index) | **inverse**, very tight | **inverse**, weaker |
| Active hours (UTC, winter; one hour earlier in summer) | 08:00–17:00 (London) | **13:00–22:00** (New York) |
| Correlation with equities | low | **inverse** during crises |
| Seasonality | weak | **strong** (stronger in winter/spring) |

---

## 📅 When gold moves the most

### By day of the week

From the channel's 2024 statistics:
- **Monday** — slow start, traps
- **Tuesday-Thursday** — the main moves
- **Friday** — high volatility into the NY close

### By time of day (UTC)

```mermaid
gantt
    title XAUUSD activity throughout the day (UTC, winter)
    dateFormat HH:mm
    axisFormat %H:%M

    section Sessions
    Asia (low activity) :00:00, 08:00
    London (open) :crit, 08:00, 13:00
    London + NY (peak) :crit, 13:00, 17:00
    NY (continuation) :17:00, 22:00
    After NY close :22:00, 24:00
```

**Peak activity:** when both London and New York are trading simultaneously — 13:00–17:00 UTC = 18:00–22:00 Tashkent in winter, 12:00–16:00 UTC = 17:00–21:00 Tashkent in summer.

### By news event (what moves gold)

| Event | Impact | When |
|---|---|---|
| **NFP** (Non-Farm Payrolls) | 🔴 Enormous | 1st Friday of the month, winter 13:30 UTC (18:30 Tashkent), summer 12:30 UTC (17:30) |
| **CPI** (US inflation) | 🔴 Enormous | ~10th–15th, winter 13:30 UTC (18:30 Tashkent), summer 12:30 UTC (17:30) |
| **FOMC** (Fed meeting) | 🔴 Enormous | 8 times a year, winter 19:00 UTC (00:00 Tashkent), summer 18:00 UTC (23:00) |
| **Fed Chair speech** | 🔴 Enormous | as scheduled |
| **GDP** (US GDP) | 🟠 Strong | quarterly, winter 13:30 UTC (18:30 Tashkent), summer 12:30 UTC (17:30) |
| **PPI** (US PPI) | 🟡 Moderate | ~12th–15th |
| **Core PCE** | 🟡 Moderate | ~25th–30th |
| **ADP** (employment) | 🟢 Weak | the day before NFP |

!!! warning "The golden news rule"
    **30 minutes before** and **30 minutes after** red news events (NFP, CPI, FOMC) — **do NOT open positions manually**. The spread can widen 10x, price will make a sharp spike and reverse, stopping out every position.

---

## ⚙️ How to set SL/TP on gold

From channel practice, **typical sizes**:

| Trade type | Stop Loss | Take Profit | Risk with 0.01 lot | Balance that makes it 1% |
|---|---|---|---|---|
| **Scalping** (within M5-M15) | 15-25 pips | 25-50 pips | $1.50-2.50 | from $150-250 |
| **Intraday** (H1) | 30-50 pips | 50-100 pips | $3-5 | from $300-500 |
| **Swing** (H4-D1) | 100-200 pips | 200-500 pips | $10-20 | from $1,000-2,000 |

Work out your own lot in the [position calculator](../tools/position-calculator.md): pick XAU / USD.

!!! danger "With $100 it is too early to trade gold"
    0.01 lot is the broker minimum, you cannot go lower. On a $100 balance a swing trade
    with a 100-200 pip stop risks **10-20%** in one trade, not 1%.
    While the balance is small, practise on a demo or a cent account.

!!! warning "You cannot use small stops on gold the way you do on forex"
    A 5-10 pip stop on gold is a **guaranteed** stop-out on news or even ordinary market noise. Minimum 20-25 pips.

---

## 🎯 A basic strategy for beginners on gold

**Principles (derived from practice):**

1. **Do not trade against the trend** on the higher timeframe (H4)
2. **Wait for confirmation** — do not enter just because you "see a nice pattern"
3. **Stop always above/below the last significant swing high/low**, not a round number
4. **Risk-Reward minimum 1:1.5**, ideally 1:2
5. **Close half at TP1**, the second TP is a "free" position
6. **Move SL to BE (breakeven)** — after the trade moves in your favour by 30+ pips

📘 Detailed protocol: [Breakeven (move to BE)](breakeven-protocol.md) | [Scaling in](scaling-in.md)

---

## ⚠️ The biggest beginner mistakes on gold

1. **"Big lot = fast profits"** — no, it means fast deposit loss (see [LOT discipline](lot-discipline.md))
2. **Trading through news manually** — the stop will be hit, the limit won't fill cleanly
3. **Ignoring DXY** — when the dollar index rises, gold usually falls (inverse correlation)
4. **"Catching the bottom"** — gold can fall for 3-5 days in a row. Don't catch a falling knife
5. **Closing in the red on emotion** — the stop is already in place, let it do its job
6. **"I know where it's going"** — nobody knows. Work by the rules, not predictions

---

## 📡 What to monitor when trading gold

- **DXY** (US Dollar Index) — inverse correlation, always check it
- **US 10Y Treasury yields** — inverse relationship with gold
- **ForexFactory calendar** — all red USD news events
- **CME FedWatch** — market expectations for the Fed rate
- **Geopolitics** — Middle East, Taiwan, Ukraine — gold is the "safe-haven asset"

More detail: [Data and signal sources](../extras/market-data-sources.md)

---

---

<div id="chapter-quiz" data-quiz-key="gold-trading"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "What is 1 pip on XAUUSD?",
    "options": [
      "0.0001",
      "0.01",
      "0.10",
      "1.00"
    ],
    "answer": 2,
    "explain": "On gold a pip is ten cents of price (0.10), not 0.0001 like on EUR/USD. The spread is usually 2–4 pips."
  },
  {
    "q": "Why is going 'full margin' on gold a road to blowing up?",
    "options": [
      "One daily move against you wipes the account",
      "Gold does not trade at night, so stops fail",
      "The gold spread eats the deposit in a day",
      "Brokers forbid trading gold with leverage"
    ],
    "answer": 0,
    "explain": "Gold's daily range is 150–500 pips. No 'feel for the instrument' cancels the math: risk ≤ 1% of the deposit, position size is calculated from the stop-loss."
  },
  {
    "q": "During which hours (UTC, winter) is gold most active?",
    "options": [
      "00:00–06:00 — the Asian session",
      "13:00–17:00 — London and New York",
      "07:00–11:00 — the London morning",
      "20:00–23:00 — the end of New York"
    ],
    "answer": 1,
    "explain": "Gold's main moves happen in London and especially during the New York overlap (one hour earlier in summer: 12:00–16:00 UTC)."
  }
]
</script>

## 📚 What to read next

- [Position calculator](../tools/position-calculator.md) — calculate the right lot for your deposit on XAUUSD
- [LOT discipline](lot-discipline.md) — the core risk principle
- [Market cycles](cycle-theory.md) — why gold moves in cycles
- [Breakeven / Move to BE](breakeven-protocol.md) — when and how to protect a position
- [Scaling in](scaling-in.md) — when to scale a position

---

!!! info "Source of observations"
    This chapter was compiled from an analysis of a 2-year signal history and commentary by an experienced Uzbek trader. Specific entry points are not provided — this is a methodology, not "copy my approach".
