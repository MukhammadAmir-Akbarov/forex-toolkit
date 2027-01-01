---
verified: 2027-01-01
---

# 👥 Copy trading and PAMM: what to check before you invest

!!! abstract "In short"
    In copy trading and PAMM someone else makes the decisions while you lose the
    money. The tool itself is not a scam, but a beautiful profit chart is easy to get
    in a dangerous way. Look not at the profit but at the drawdown, the track
    record length and the number of trades.

!!! warning "Educational material — not financial advice"
    We recommend neither platforms nor managers.

## How it works

| Method | Who opens the trades | Where the money is | What you pay |
|---|---|---|---|
| Signals | You, on someone's tip | In your account | Subscription |
| Copy trading | Software repeats another trader's trades | In your account | Spread, commission, profit share |
| PAMM | The manager, with one trade for everyone | In a shared account, your part matches your contribution | Profit share, spread, sometimes an entry or exit fee |
| "Give it to me, I'll trade it" | A stranger | With the stranger | Usually all your money |

PAMM stands for percentage allocation: the profit and loss of the shared account
is split by the investors' shares. A setup like this, with a master account and
client shares, is described for example in
[a complaint by the US regulator CFTC](https://www.cftc.gov/sites/default/files/idc/groups/public/@lrenforcementactions/documents/legalpleading/enfparagoncomplaint103111.pdf).

The last row of the table is not copy trading but the most common scam. Do not
send money to a private person's card or wallet. What the law of Uzbekistan says
is covered in [Law and forex](../uz/law-faq.md).

## What regulators say

- **A licence to manage money.** If trades are copied automatically, without your
  confirmation, the UK regulator treats it as portfolio management and requires
  the firm to be authorised. Limits you set yourself do not change that
  ([FCA](https://www.fca.org.uk/firms/copy-trading)).
- **Past profit must not be the headline of the ad.** The European regulator
  expects results for the last 5 years or, if the service is younger, for its
  whole life but at least 12 full months. Risks must be as visible as benefits
  ([ESMA, 2023](https://www.esma.europa.eu/sites/default/files/2023-03/ESMA35-42-1428_Supervisory_Briefing_on_Copy_Trading.pdf)).
- **Copying pushes people to take risk.** In an experiment people took more risk
  when they saw others succeed, and even more when they could copy others
  directly
  ([Management Science, 2020](https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622)).

Keep the background in mind too: according to ESMA,
[74–89% of retail accounts](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
lose money on CFDs. The person you copy trades the same market.

## What it costs

- **Profit share.** A percentage of what was earned, set by the manager. The loss
  stays entirely yours: the manager does not share it.
- **Spread and commission.** You pay them on every copied trade. If the manager is
  paid for turnover, it pays them to trade more often.
- **Subscription, entry or exit fee.** Not everywhere. Look in the agreement.

### High-water mark: what you must not pay for twice

The **high-water mark** is the highest level the account has reached. The profit
share is taken only from what is above it
([this is how ESMA defines it](https://www.esma.europa.eu/sites/default/files/library/esma34-39-992_guidelines_on_performance_fees_en.pdf)).
Without this rule you pay for getting your own money back.

Example: $500, the manager's share is 30%.

| Month | Result | Account with a high-water mark | Account without it |
|---|---|---|---|
| 1 | +20% | $570.00 (fee $30.00) | $570.00 (fee $30.00) |
| 2 | −20% | $456.00 | $456.00 |
| 3 | +20% | $547.20 (fee $0) | $519.84 (fee $27.36) |

In the third month the account has not returned to $570 yet, so there is nothing
to charge for. No high-water mark in the terms — walk past.

## Why a martingale can have a beautiful chart

Martingale means doubling the lot after a loss. One winning trade closes the whole
series in profit, and the chart climbs like an even staircase. Until the first long
losing streak.

Here is what happens to an account that starts with 0.5% risk:

| Losses in a row | Risk of the last trade | Lost in total |
|---|---|---|
| 1 | 0.5% | 0.5% |
| 3 | 2% | 3.5% |
| 5 | 8% | 15.5% |
| 7 | 32% | 63.5% |

The eighth trade needs 64% of the deposit, and only 36.5% is left. The end.

Now the main point. Say entries are random and the target equals the stop. How many
of these accounts look perfect:

| Series of trades | The chart shows | Accounts without a crash |
|---|---|---|
| 50 | +25% | 68% |
| 100 | +50% | 46% |
| 200 | +100% | 21% |

There is zero skill here: every other account lost 63.5% in a single series. But in
the ranking you will only see the survivors. It is the same
[survivorship bias as in signal channels](../tools/signal-cost.md).

!!! danger "How to spot a martingale in the history"
    - The lot grows after a loss: 0.01 → 0.02 → 0.04.
    - Many trades are open in the same direction at once.
    - Almost every trade wins, but the profit on each is tiny.
    - The balance climbs evenly while the equity dives. The balance hides the loss
      of open trades, the equity shows it.

    How this differs from adding to a winner is explained in
    [Scaling-in](scaling-in.md).

## Your copy is worse than the original

- **Minimum lot.** The trader has $10,000 and opens 0.10 lot. Your $200 should get
  0.002 lot, but less than 0.01 is usually not allowed. Your risk is **5 times**
  bigger than theirs.
- **Delay.** Your trade opens later. Around news the price difference can be big:
  this is [slippage](../docs/order-types-mechanics.md).
- **A different entry.** Join in the middle of a series and you get only its losing
  end.

So copying with a $100–300 deposit makes almost no sense: that amount needs a cent
account, both for you and for the trader you copy.

## What to look at

| What | Better | Be careful |
|---|---|---|
| Drawdown | Shown by equity and smaller than you are ready to lose | Only the balance is shown. After a 50% drawdown you need +100% to get back |
| Track record | Over 12 months, with bad months in it | Under 12 months |
| Number of trades | Hundreds | Under 100: the win rate still swings by ±10 points from luck |
| Lot and leverage | The lot does not grow after a loss | The lot doubles. Leverage above 1:30, the European cap for retail clients on major pairs |
| Worst trade | Comparable to a usual profit | One loss eats months of profit |
| Manager's own money | Invested on the same terms, the amount is visible | None, or they will not say |
| Return | 1–3% a month is already strong | "A steady 10% a month", "no losses" |

The manager's own money is not enough: check whether they also trade a personal
account on the side. In 2025 a US court ordered a firm and its owner to pay more
than $2.8 million: they booked winning trades to themselves and losing ones to the
clients' pool ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9127-25)).

## Check before you invest

- [ ] The firm is in the regulator's register. Search on the regulator's own site;
      the [broker check](../tools/broker-check.md) helps.
- [ ] I have read the agreement: profit share, high-water mark, spread, term and
      withdrawal conditions.
- [ ] The money goes only to a firm from the register, not to a person's card or
      wallet.
- [ ] Nobody asked for my account password or an SMS code.
- [ ] I looked at the equity and the worst drawdown, not only at the profit.
- [ ] I know at what loss I will disconnect, and I wrote the number down in advance.
- [ ] I copy on demo first, then with the minimum amount, and I have tested a
      withdrawal.
- [ ] This is money I can lose completely. Not a loan and not money to live on.

If even one box is empty, do not invest.

!!! tip "An honest question to yourself"
    Copying does not teach you to trade. When the manager crashes, you will have
    neither the money nor the skill. 50 demo trades of your own give you more and
    cost nothing.

## Next

- [What a signal subscription really costs](../tools/signal-cost.md) — run it on
  your own deposit.
- [Drawdown recovery](../tools/drawdown-recovery.md) — how much it takes to get
  back to zero.
- [Scam protection](../uz/scam-protection.md) — signs of fraud.
- [I have already sent the money](../uz/money-sent.md) — if they will not return
  it.
