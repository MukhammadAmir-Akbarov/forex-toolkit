---
widgets: [risk-of-ruin]
---

# 🎲 Risk of Ruin (Monte Carlo)

!!! abstract "Why this matters"
    A profitability calculator shows **average expectation**. But averages are an illusion: two traders with the same strategy can get completely different results over 100 trades simply because of the **order of wins and losses**.

    Monte Carlo runs your strategy **2,000 times** with a different trade order each time and shows you the **range of realistic outcomes**: from best-case to worst-case. This is an honest picture of risk.

---

## 🧮 Monte Carlo Simulator

<div class="calc-widget">

<div class="calc-row">
  <label>Win Rate (% of winning trades)</label>
  <input type="number" id="mc-wr" min="1" max="99" step="1" value="50">
  <span>%</span>
</div>

<div class="calc-row">
  <label>Risk-Reward Ratio (RR)</label>
  <input type="number" id="mc-rr" min="0.1" max="20" step="0.1" value="2.0">
  <span>e.g. 2.0 = 1:2</span>
</div>

<div class="calc-row">
  <label>Risk per trade (% of account)</label>
  <input type="number" id="mc-risk" min="0.1" max="20" step="0.1" value="1.0">
  <span>%</span>
</div>

<div class="calc-row">
  <label>Number of trades</label>
  <input type="number" id="mc-trades" min="20" max="500" step="10" value="100">
</div>

<button class="calc-button" onclick="runMC()">Simulate</button>

<div class="mc-progress-bar-wrap" id="mc-pbwrap"><div class="mc-progress-bar" id="mc-pb"></div></div>
<div class="mc-running-msg" id="mc-msg">Simulating 2,000 paths...</div>

<div id="mc-result" class="calc-result" style="display:none"></div>

<div class="mc-canvas-wrap" id="mc-canvas-wrap" style="display:none">
  <canvas id="mc-canvas"></canvas>
</div>

<div id="mc-verdict" class="mc-verdict" style="display:none"></div>

</div>

---

## 📖 How to read the results

| Metric | What it means |
|---|---|
| **Median equity** | Half of traders with your strategy end up above this, half below |
| **Worst 5%** | 1 in every 20 traders with your strategy lands here |
| **Probability below 1.0x** | How often the strategy produces a loss over N trades |
| **Drawdown ≥ 20%** | In how many scenarios you will see −20% from peak before recovery |

!!! warning "Why median and mean differ"
    Due to multiplicative equity growth (geometric compounding) **the mean is always inflated**. Example: if in 90% of cases you lose −10%, and in 10% of cases you gain +100%, the mean = +1%, but the median = −10%. **Look at the median** — that is the real experience of a typical trader.

---

## 🧮 The math (exact replica of monte_carlo.py)

Each simulation starts with `equity = 1.0` and on every trade:

```
if random() < win_rate:
    equity = equity × (1 + risk × rr)   # win
else:
    equity = equity × (1 - risk)          # loss
```

Maximum drawdown is measured from the peak:
```
peak  = max(peak, equity)
dd    = (peak - equity) / peak
```

This is a direct translation of `simulate_one()` from `tools/monte_carlo.py`.

---

## 💡 Key takeaways for beginners

### 1. Risking 2–5% per trade is NOT "moderate"

!!! danger "5% risk is aggressive"
    With 5% risk per trade and Win Rate 50% / RR 2.0, the **median drawdown** over 100 trades is about 28%. Most beginners cannot take this and close their account. The professional standard is 0.5–1% per trade.

### 2. Trade order matters

!!! info "A bad streak kills you before the good streak arrives"
    Even with positive EV, if the first 10–20 trades are all losses (which happens regularly), the drawdown can scare you into quitting. Monte Carlo shows just how wide this spread really is.

### 3. A profitable strategy ≠ steady growth

!!! example "Example"
    WR = 40%, RR = 2.0, risk = 2% per trade, 100 trades:

    - Mathematical expectation: **+0.2R** per trade (profitable strategy)
    - But ~9% of simulations finish in the red
    - Half of the simulations go through a drawdown above 18%, and four in ten above 20%

    This is **normal** — but you need to know this in advance so you do not panic.
    Cut the risk to 1% and a drawdown above 20% remains in only ~2% of cases.

---

## 🔗 What to read next

- [WinRate × RR calculator](winrate-rr-calculator.md) — understand expected value
- [LOT discipline](../practice/lot-discipline.md) — why position size is critical
- [Move to BE protocol](../practice/breakeven-protocol.md) — reduce drawdowns
- [Trading psychology](../extras/psychology.md) — surviving a drawdown

---

!!! note "Educational material"
    This simulator is intended **for educational purposes only** to understand the mathematics of risk. This is not financial advice and does not guarantee any result. Real trading always carries the risk of losing all invested capital.
