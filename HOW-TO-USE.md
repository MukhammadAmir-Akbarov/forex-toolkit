# How to use this project — a tour

> This is a reference: what lives where in the project and how to run the Python scripts. Learning does not start here: if you are new, go to the [First 15 minutes](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/first-15/); if you already trade, take the [level check](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/roadmap/#roadmap-diag).

---

## 1. What's actually in the project?

You have **3 types of materials**:

| Type | What it is | Where it lives |
|---|---|---|
| 📚 **Books** (study texts) | Explain forex theory | `_mkdocs/` — these are the pages of the website |
| 📝 **Templates** | Ready-made forms for keeping a journal | `journal/` and `_mkdocs/journal/` |
| 🛠️ **Programs** (Python) | Tools that compute things for you | `tools/`, `bot/` |

You can use **only the texts** (without Python at all) — that's enough to learn how to trade. Python is a bonus for those who want to automate calculations and understand the market more deeply.

---

## 2. The project map at a glance

```
forex-toolkit/
│
├── 📖 README.md                    ← short project map
├── 📖 HOW-TO-USE.md                ← you are here
│
├── 📚 _mkdocs/                     ← all the texts of the website
│   ├── КАК-ПОЛЬЗОВАТЬСЯ.md         ← the same guide on the website
│   ├── forex-guide.md              ← ⭐ MAIN TEXTBOOK
│   ├── docs/
│   │   ├── technical-analysis.md   ← how to read charts
│   │   ├── strategy-details.md     ← a specific trading strategy
│   │   └── images/                 ← pictures for the textbooks
│   └── journal/
│       ├── README.md               ← journal instructions
│       └── trading-journal-template.md ← template for Notion/Obsidian
│
├── 📝 journal/                     ← trade table
│   └── trading-journal-template.csv← template for Google Sheets
│
├── 🛠️ tools/                       ← calculator
│   ├── position_calculator.py      ← calculates position size
│   └── chart_generator.py          ← creates charts for the textbooks
│
├── 🛠️ bot/                         ← strategy backtester
│   ├── strategy.py                 ← strategy rules in code
│   └── backtest.py                 ← runs the strategy on history
│
├── data/                           ← downloaded quotes (appear once you download them)
└── .venv/                          ← Python with libraries (appears after installation, don't touch)
```

---

## 3. Where to start learning

There is one learning order, and this page does not repeat it:

- **You are new** → [First 15 minutes](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/first-15/) → [readiness test](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/risk-profile/) → [learning roadmap](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/roadmap/) → [first demo trade on a phone](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/practice/first-trade-phone/). You don't need Python for it.
- **You already trade** → [level check](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/roadmap/#roadmap-diag) → [web journal](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/journal/web-journal/) → [am I ready for live](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/demo-readiness/).

What this page describes comes in handy along the way:

| When | What to open |
|---|---|
| Before every trade | [Position calculator](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/position-calculator/) in the browser or `tools/position_calculator.py` |
| After every trade | [Web journal](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/journal/web-journal/) or a [Google Sheets table](_mkdocs/journal/README.en.md) |
| Once you have learned a strategy | `bot/backtest.py` shows how it behaves over the long run |

---

## 4. How to open Markdown files (the `.md` ones)

Markdown is a text format with markup. You can open it **in several ways**:

### Option 1: VSCode (recommended)
1. Open the `forex-toolkit/` folder in VSCode (File → Open Folder)
2. Click on any `.md` file on the left
3. **Ctrl+Shift+V** (or **Cmd+Shift+V** on Mac) — this opens a nice preview

In the preview, you'll see:
- Colored headings
- Clickable links
- Pictures right in the text
- Tables

### Option 2: GitHub / Obsidian
If you push the folder to GitHub, all `.md` files render beautifully automatically.

Obsidian / Notion are great apps for managing this kind of knowledge base.

### Option 3: Any text editor
You can even open them in Notepad, but it won't look nice (no formatting).

---

## 5. How to use the Python scripts

> If you've never written Python — don't worry. You don't need to know anything. Just run the commands.

### Step 1: Open the terminal

- **macOS:** Cmd+Space → "Terminal" → Enter
- **Windows:** Win+R → "powershell" → Enter
- **VSCode:** Terminal → New Terminal

### Step 2: Download the project and install the libraries (once)

You need [Python](https://www.python.org/downloads/) 3.10 or newer and [Git](https://git-scm.com/downloads).

**macOS / Linux:**

```bash
cd ~
git clone https://github.com/MukhammadAmir-Akbarov/forex-toolkit.git
cd forex-toolkit
python3 -m venv .venv
.venv/bin/pip install -e .
```

**Windows (PowerShell):**

```powershell
cd ~
git clone https://github.com/MukhammadAmir-Akbarov/forex-toolkit.git
cd forex-toolkit
py -m venv .venv
.venv\Scripts\pip install -e .
```

No Git? Open the [project page](https://github.com/MukhammadAmir-Akbarov/forex-toolkit), press **Code → Download ZIP**, unpack the archive, rename the folder to `forex-toolkit` and move it to your home folder. Then go into it and run the same last two commands.

Next time it is enough to go to the project folder:

```bash
cd ~/forex-toolkit
```

### Step 3: Run the commands

Any Python script is run like this:

```bash
.venv/bin/python <path-to-script>
```

On Windows write `.venv\Scripts\python` instead of `.venv/bin/python` — this goes for every command on the site.

**Examples:**

```bash
# Position calculator (will ask questions)
.venv/bin/python tools/position_calculator.py

# Calculator in one line (no questions)
.venv/bin/python tools/position_calculator.py --balance 1000 --risk 0.5 --stop 25 --pair EURUSD

# Strategy backtest
.venv/bin/python bot/backtest.py

# Regenerate all charts for the textbooks (usually not needed)
.venv/bin/python tools/chart_generator.py
```

### What is `.venv/`?

It's a **Python virtual environment** — an isolated little box with `matplotlib`, `numpy`, `pandas` and other libraries installed. You created it in Step 2, and it does not get in the way of other programs on your computer.

**Don't delete `.venv/`**, or the scripts will stop working. If you accidentally delete it — repeat the last two commands of Step 2.

---

## 6. What each script shows — with examples

### tools/position_calculator.py — position calculator

**Why:** calculates how many lots to put in a trade so you don't lose more than X% of your account.

**Example run:**

```bash
.venv/bin/python tools/position_calculator.py --balance 1000 --risk 0.5 --stop 25 --pair EURUSD
```

**What you'll see:**

```
╭─────────────────────────────────────────╮
│  POSITION SIZE CALCULATOR               │
╰─────────────────────────────────────────╯

Input data:
  Balance:           $1,000.00
  Risk:              0.50% = $5.00
  Stop loss:         25 pips
  Pair:              EURUSD
  Pip value:         $10.00 per 1 lot

Calculation:
  Size (exact):      0.0200 lots
  Size (rounded):    0.02 lots
  Real risk:         $5.00 (0.50%)

→ Enter in terminal: 0.02 lots
```

**How to read it:** "Enter in terminal: 0.02 lots" — this is the number you type into MetaTrader when opening the trade.

---

### bot/backtest.py — strategy backtester

**Why:** runs the strategy on historical data and tells you **whether it would have been profitable**.

**Example run:**

```bash
.venv/bin/python bot/backtest.py
```

**What you'll see:**

```
Generating 2000 synthetic H1 candles…
Period: 2026-01-01 → 2026-03-25 (2000 candles)
Scanning signals…
  Signals found: 26
Running trades…
  Real entries (no overlaps): 21

╭──────────────────────────────────────────────────╮
│  BACKTEST RESULTS                                │
╰──────────────────────────────────────────────────╯

  Total trades:         21
  Winning:              12
  Losing:               9
  Win rate:             57.1%
  Profit Factor:        2.61
  Expectancy:           +0.69R / trade
  Total:                +14.52R

  ✅ Profit Factor ≥ 1.5 — solid statistics.

  Chart saved: equity-curve.png
```

**How to read it:**

- **Win rate 57.1%** — more than half the trades were winners.
- **Profit Factor 2.61** — for every $1 of loss, there was $2.61 of profit. Good (the benchmark is ≥ 1.5).
- **Expectancy +0.69R** — *on average*, one trade brought in 0.69 of what you risked.
- **Total +14.52R** — the cumulative result: 14.5 times the size of a single risk.

⚠️ The numbers look nice because the candles here are **made up** and the spread is not subtracted. On real history the same strategy earns almost nothing — see the [real analysis](_mkdocs/docs/real-analysis.en.md).

What is **R**? It's **one unit of your risk**. If you risked $5 — that's "1R." A $10 profit = "+2R." Handy for measuring results independently of how big your account is.

The image `equity-curve.png` shows how your notional balance grew/fell from trade to trade.

---

### bot/strategy.py — strategy code (not required reading)

This is the **"brain" of the backtester**: the strategy rules are programmed here — EMA50, RSI, candle patterns, entry conditions.

You **don't need to touch it**. Open it if you're curious: you'll see how theory turns into code.

---

### tools/chart_generator.py — textbook image generator

**Already run once.** It generated PNG files in `_mkdocs/docs/images/` that are displayed in the textbooks.

You only need to run it again if you want to change the style of the charts.

---

## 7. What NOT to do

- ❌ **Do not open a real account immediately** after reading. At least 3 months and 50+ trades on demo.
- ❌ **Don't run `backtest.py` and think it's "a bot that trades for you"**. It's a history simulator, not a live auto-trader.
- ❌ **Do not edit `.venv/`** — that's a service folder.
- ❌ **Do not push the `journal/` folder with real trades publicly** to GitHub (it contains your personal stats). `.gitignore` is already set up to protect it, but double-check.
- ❌ **Do not believe promises of easy money** — not from bloggers, not from channels, not from "gurus."

---

## 8. If something doesn't work

### A script won't run — "command not found" or "No such file"
Check that you're in the `forex-toolkit/` folder:

```bash
pwd
# the path must end with: forex-toolkit
```

If not — `cd ~/forex-toolkit`. If you are, then Step 2 from section 5 has not been done yet.

### Script says "No module named 'matplotlib'"
Run it through `.venv/bin/python`, not just `python` or `python3`:

```bash
# ❌ This won't work:
python tools/position_calculator.py

# ✅ This works:
.venv/bin/python tools/position_calculator.py
```

### Images in Markdown aren't displaying
Open the Markdown through **VSCode preview** (Cmd+Shift+V) or upload the folder to GitHub.

### `position_calculator.py` says "no such pair"
Majors are supported. Full list:

```bash
.venv/bin/python tools/position_calculator.py --list-pairs
```

---

## 9. Summary

You have:

- 🎓 **A textbook in 4 Markdown files** (~1500 lines of theory with pictures)
- 📝 **A ready-made journal template** in two formats
- 🧮 **A position size calculator** for every trade
- 📊 **A backtester** to test the strategy on history
- 🖼️ **12 educational charts** styled like a real trading terminal

About 25 files total. It's a **self-sufficient course**: you can learn without buying any paid courses.

**The main rule:** don't rush. 3+ months and 50+ trades on demo → then a small real account → then gradual growth. You have everything you need. The rest is just your discipline.

---

📖 Next step → the [First 15 minutes](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/first-15/) if you haven't done them yet. Otherwise go back to your level on the [learning roadmap](https://mukhammadamir-akbarov.github.io/forex-toolkit/en/roadmap/).
