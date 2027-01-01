---
widgets: [sessions, chapter-quiz]
---

# 🕐 Trading Sessions and Market Hours

!!! abstract "Why this matters"
    Forex runs 24 hours a day, 5 days a week, but **activity is not equal at all times**.
    Volatility, spreads, and the character of price movement all depend on which session is
    currently open. Knowing session hours lets you choose the time when your pair actually
    moves — and avoid sitting in a "dead" market.

## Four Sessions

| Session | Winter, UTC | Winter, Tashkent | Summer, UTC | Summer, Tashkent | Character |
|---|---|---|---|---|---|
| 🇦🇺 Sydney | 21:00–06:00 | 02:00–11:00 | 22:00–07:00 | 03:00–12:00 | Quiet, opens the week |
| 🇯🇵 Tokyo (Asia) | 00:00–09:00 | 05:00–14:00 | 00:00–09:00 | 05:00–14:00 | JPY, AUD; moderate |
| 🇬🇧 London (Europe) | 08:00–17:00 | 13:00–22:00 | 07:00–16:00 | 12:00–21:00 | Highest volume, tight spreads |
| 🇺🇸 New York (US) | 13:00–22:00 | 18:00–03:00 | 12:00–21:00 | 17:00–02:00 | High volatility, US news |

!!! warning "Daylight Saving Time (DST)"
    Tashkent is UTC+5 all year round. London and New York change their clocks, so in summer
    both sessions start **one hour earlier** in Tashkent time. Tokyo does not change its clocks.
    In Sydney summer and winter are reversed, so it shifts the other way.

    The clocks do not change on the same day: New York switches on the second Sunday of March
    and the first Sunday of November, London on the last Sunday of March and October. Between
    those dates New York is on its summer schedule while London is on the winter one.

---

<div class="calc-widget" id="ts-widget">

<form class="pos-calc-form" onsubmit="return false">
  <label>
    Your timezone
    <select id="ts-tz">
      <option value="Asia/Tashkent" selected>Tashkent (UTC+5)</option>
      <option value="Asia/Almaty">Almaty / Astana (UTC+5)</option>
      <option value="Europe/Moscow">Moscow (UTC+3)</option>
      <option value="Europe/London">London</option>
      <option value="America/New_York">New York</option>
      <option value="Asia/Tokyo">Tokyo</option>
      <option value="UTC">UTC</option>
    </select>
  </label>
</form>

<div id="ts-result">
  <div class="pc-headline" id="ts-clock">—</div>
  <div class="pc-result-grid" id="ts-sessions"></div>
  <div class="pc-warnings" id="ts-warnings"></div>
</div>

</div>

---

## Overlaps — where the money is

The strongest moves happen when **two sessions are open simultaneously**:

- **London + New York** — **the main window**: 13:00–17:00 UTC = 18:00–22:00 Tashkent in winter,
  12:00–16:00 UTC = 17:00–21:00 Tashkent in summer.
  Maximum volume, tightest spreads, best liquidity for EUR/USD, GBP/USD.
- **Tokyo + London** — a short window that energises the European open: 08:00–09:00 UTC =
  13:00–14:00 Tashkent in winter, 07:00–09:00 UTC = 12:00–14:00 Tashkent in summer.

If you have limited time, trade the **London/New York overlap**. The majority of daily
volatility on major pairs falls within that window.

## Which pairs are active when

| Session | Active pairs |
|---|---|
| Tokyo | USD/JPY, AUD/USD, NZD/USD, JPY crosses |
| London | EUR/USD, GBP/USD, EUR/GBP, USD/CHF |
| New York | EUR/USD, GBP/USD, USD/CAD, gold (XAU/USD) |

## Practical takeaways

1. **Asia is quiet for EUR/GBP majors.** You can sit out the flat and avoid false breakouts.
2. **Do not trade at Friday's close or Monday's open** — spreads are wider, gaps occur.
3. **US news releases during the New York session** — check the
   [calendar](news-trading-protocol.md#2-economic-calendar--how-to-read-it) and do not open trades within 30 minutes before or 30 minutes after a release.
4. **Tight spreads = lower costs.** London/New York is cheaper to enter than quiet
   Asia. Calculate the difference with the [cost calculator](../tools/cost-calculator.md).

---

!!! danger "Not financial advice"
    Session hours are a guide. Real activity depends on the day of the week, public holidays,
    and the news background. Always look at the current market, not just the schedule.

---

<div id="chapter-quiz" data-quiz-key="trading-sessions"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Which session overlap is the main window by volume and volatility?",
    "options": [
      "Tokyo + London",
      "London + New York",
      "Sydney + Tokyo",
      "New York + Sydney"
    ],
    "answer": 1,
    "explain": "The London/New York overlap (winter 13:00–17:00 UTC, summer 12:00–16:00) means maximum volume, tight spreads and the best liquidity on EUR/USD and GBP/USD."
  },
  {
    "q": "Why do London and New York hours 'drift' by ±1 hour?",
    "options": [
      "Brokers shift the schedule themselves",
      "Tashkent changes its time zone",
      "Because of daylight saving time",
      "Exchanges adjust to public holidays"
    ],
    "answer": 2,
    "explain": "Because of DST (Uzbekistan doesn't have it) the sessions shift an hour relative to Tashkent: London opens at 13:00 in winter and at 12:00 in summer."
  },
  {
    "q": "What characterises the Asian session?",
    "options": [
      "A calm market, JPY and AUD pairs move",
      "The highest volatility of the day in EUR/USD",
      "The main US news comes out at that time",
      "Spreads on all pairs are the day's lowest"
    ],
    "answer": 0,
    "explain": "Asia is moderate: JPY and AUD pairs move; majors in European currencies mostly sit still."
  }
]
</script>
