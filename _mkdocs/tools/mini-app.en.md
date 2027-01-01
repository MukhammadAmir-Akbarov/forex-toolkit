---
template: mini-app.html
widgets: [mini-app, _pip-math, position]
---

# Lot size and pre-trade check

<div id="mini-app" class="fx-no-translit">

<div class="pos-calc-widget">
  <form class="pos-calc-form" id="ma-form" onsubmit="return false">
    <label>
      Account type
      <select id="pc-account" autocomplete="off">
        <option value="standard">Standard (dollars)</option>
        <option value="cent">Cent (cents)</option>
      </select>
    </label>
    <label>
      <span id="pc-balance-label">Account balance (USD)</span>
      <input type="number" id="pc-balance" value="1000" min="1" step="any" required autocomplete="off">
      <span class="pc-meta" id="pc-balance-usd"></span>
    </label>
    <label>
      Risk per trade (%)
      <input type="number" id="pc-risk" value="0.5" min="0.01" max="10" step="any" required autocomplete="off">
      <span class="pc-meta">Beginner: 0.5%. Ceiling: 1%.</span>
    </label>
    <label>
      Currency pair
      <select id="pc-pair" autocomplete="off">
        <option value="EURUSD">EUR / USD</option>
        <option value="XAUUSD">XAU / USD (gold)</option>
        <option value="GBPUSD">GBP / USD</option>
        <option value="AUDUSD">AUD / USD</option>
        <option value="NZDUSD">NZD / USD</option>
        <option value="USDJPY">USD / JPY</option>
        <option value="USDCHF">USD / CHF</option>
        <option value="USDCAD">USD / CAD</option>
        <option value="EURJPY">EUR / JPY</option>
        <option value="GBPJPY">GBP / JPY</option>
        <option value="EURGBP">EUR / GBP</option>
      </select>
    </label>
    <label class="pc-row-wide">
      Stop-loss (pips)
      <input type="number" id="pc-stop" value="25" min="1" step="any" required autocomplete="off">
    </label>
    <div id="pc-price-stop" class="fx-price-stop pc-row-wide"></div>
    <details class="pc-row-wide">
      <summary>So'm rate and live pair rate</summary>
      <label>
        USD→UZS rate (so'm, optional)
        <input type="number" id="pc-uzs" value="12600" min="0" step="any" autocomplete="off">
      </label>
      <label class="pc-checkbox">
        <input type="checkbox" id="pc-live" autocomplete="off">
        <span>Take the pair rate from the internet (Frankfurter / ECB): more accurate for USDJPY, USDCHF, USDCAD and cross pairs</span>
      </label>
    </details>
    <button type="button" id="pc-calc-btn" class="pc-row-wide">Calculate</button>
  </form>
  <div id="pc-result" style="display: none;">
    <div class="pc-headline" id="pc-headline">— lot</div>
    <div class="pc-result-row"><span>Actual risk</span><span id="pc-out-actual">—</span></div>
    <div class="pc-result-row" id="pc-out-uzs-row"><span>Risk in so'm</span><span id="pc-out-uzs">—</span></div>
    <div class="pc-warnings" id="pc-warnings"></div>
    <details>
      <summary>Full calculation</summary>
      <div class="pc-result-row"><span>Balance</span><span id="pc-out-balance">—</span></div>
      <div class="pc-result-row"><span>Planned risk</span><span id="pc-out-risk-plan">—</span></div>
      <div class="pc-result-row"><span>Stop-loss</span><span id="pc-out-stop">—</span></div>
      <div class="pc-result-row"><span>Pair</span><span id="pc-out-pair">—</span></div>
      <div class="pc-result-row"><span>Pip value</span><span id="pc-out-pip">—</span></div>
      <div class="pc-result-row"><span>Size (exact)</span><span id="pc-out-lots-exact">—</span></div>
      <div class="pc-result-row"><span>Size (rounded)</span><span id="pc-out-lots-rounded">—</span></div>
    </details>
  </div>
</div>

<h2>Before the trade</h2>

<div class="fx-tool">
  <div id="ma-checks" class="fx-checks">
    <label><input type="checkbox" autocomplete="off"> <span>The entry fits my trading plan, not my mood.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>The stop is set before entry, and I will not move it further away.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>The target is at least 1.5 times as far as the stop, better 2 times.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>There is no major news within 30 minutes before the entry or 30 minutes after it.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>I am calm, not chasing a loss, and ready to lose the full risk amount.</span></label>
  </div>
  <div id="ma-verdict" class="fx-result" role="status"></div>
  <div id="ma-close" hidden><button type="button">Close</button></div>
</div>

</div>

With a $100–300 balance choose a cent account: on a standard one even the smallest lot
often goes above 0.5% risk. Until you have 50+ demo trades, open trades only on demo.

**More on the site:** [position calculator](position-calculator.md) ·
[Pre-trade Desk with limits and a journal](trade-desk.md) · [handbook](../index.md)

The lot is worked out on your device; the site receives neither your numbers nor your
Telegram name. The fields are remembered by the app where the page is open: they do not
move from Telegram to your browser. This is a learning tool, not financial advice.
