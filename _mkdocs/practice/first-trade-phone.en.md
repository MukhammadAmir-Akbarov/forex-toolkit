---
verified: 2027-01-01
---

# 📱 Demo account and first trade on a phone

!!! tip "The beginner's route — step 4 of 4"
    [First 15 minutes](../first-15.md) → [readiness test](../tools/risk-profile.md) → [learning roadmap](../roadmap.md) → **first demo trade on a phone** (you are here)

In half an hour you will install MetaTrader 5, open a demo account and make one
practice trade: with a stop, a target and a journal entry. No money needed. The job
of the first trade is to learn the order of steps, not to earn.

!!! info "Check before you start"
    - **The market is open.** Forex runs Monday to Friday; on weekends a trade will not
      open. [Market hours in Tashkent time](trading-sessions.md).
    - **No major news nearby.** New trades are not opened within 30 minutes before it or
      30 minutes after. [How to read the calendar](news-trading-protocol.md).

## 1. Install the app

Get MetaTrader 5 only from the official store. The developer shown there is
**MetaQuotes Software Corp.**

- [Google Play](https://play.google.com/store/apps/details?id=net.metaquotes.metatrader5) for Android (Android 5.0 or later);
- [App Store](https://apps.apple.com/uz/app/metatrader-5/id413251709) for iPhone (iOS 15.0 or later).

!!! danger "A file from Telegram is not the app"
    Someone sent you a "special version" as a file or a link outside the store? Don't
    install it. Fakes are used to steal passwords and money.

## 2. Open a demo account

Button names below are in English, as in the MetaQuotes help. If your app is in
another language, the labels are translated but the order is the same.

=== "Android"

    1. Open the app. On first launch it offers a demo account itself. Otherwise open the
       side panel at the top left, tap the account, then **Open an account**.
    2. In the search, type the name of your broker's server, at least three letters.
    3. Tap the line with the server, then **Demo account**.
    4. Fill in first name, last name, mobile number and email. The register button is at the bottom.
    5. Save the login and password, tap **Ready**.

=== "iPhone"

    1. Open the **Settings** tab at the bottom, go to accounts and tap **New Account**.
    2. In the search, type the name of your broker's server, at least three letters.
    3. Tap the line with the server, then **Demo account**.
    4. Fill in first name, last name, mobile number and email. Tap **Register** at the top.
    5. Copy the login and password with **Copy to clipboard**, save them and tap **Start**.

**Where do I find the server name?** On the broker's website. We don't recommend any
particular broker. Check yours first: [broker check](../tools/broker-check.md).

**You will get two passwords.** With the master one you can trade. With the investor
one you can only look. Send neither to anyone.

**What balance?** A demo may give you as much as $100,000. Calculate as if you had
$1000: you will get used to amounts that look like real ones.

!!! warning "You may get a call after registering"
    The broker now has your number and may press you to deposit "right now". Don't agree.
    A demo needs neither a transfer nor a photo of your passport. If they ask for these,
    they are most likely opening a live account for you. [Check what you are being promised](../uz/scam-protection.md#mentor-check).

## 3. Choose a pair

Take **EUR/USD** for the first trade. In the app it is written `EURUSD`, sometimes with
a broker suffix, for example `EURUSDm`.

- **Android:** the **Quotes** screen → **Add** at the top → find the pair.
- **iPhone:** the **Quotes** tab → search field → tap the pair → **Done**.

## 4. Calculate the trade before entry

The stop, the target and the lot are decided in advance, not after the button. An
example for a $1000 deposit, 0.5% risk and a price of 1.08500:

| | Buy | Sell |
|---|---|---|
| Entry | 1.08500 | 1.08500 |
| Stop, 25 pips | 1.08250 **below** | 1.08750 **above** |
| Target, 50 pips | 1.09000 **above** | 1.08000 **below** |
| Lot | 0.02 | 0.02 |
| Loss at the stop | $5 | $5 |
| Profit at the target | $10 | $10 |

Remember: when buying, the stop is below the entry; when selling, above it. The target is
always on the other side. Reward to risk here is 2 to 1. If it comes out below 1.5 to 1,
the trade is not opened.

Now do the same for your own price:

1. Look at the pair's price in the app. A pip is the fourth decimal place; the fifth is
   a pipette, one tenth of a pip. 25 pips is 0.00250.
2. Open the [position calculator](../tools/position-calculator.md), enter deposit 1000,
   risk 0.5, stop 25 and EUR/USD. It shows a lot of **0.02**.
3. On the [Pre-trade Desk](../tools/trade-desk.md) enter the same numbers and save the
   plan. It goes to the journal by itself.

## 5. Open the trade

1. Go to the **Trade** screen and tap **New order**.
2. Check the pair: `EURUSD`.
3. The order type is a market one: **Market Execution** or **Instant Execution**, depending
   on the broker. Buy Limit, Sell Limit, Buy Stop and Sell Stop are pending orders; you don't need them now.
4. Enter the volume **0.02**. The app remembers the volume of the previous trade, so check
   it every time.
5. Enter **Stop Loss** and **Take Profit** as prices, for example 1.08250 and 1.09000. On
   Android they are under **Add Stop Levels**. Zero or an empty field means no protection.
6. Read it aloud: demo, EURUSD, 0.02, stop, target.
7. Tap **Buy** or **Sell**. The app says the order is done or gives the reason for refusal.

!!! tip "A small minus right after entry is the spread"
    You buy slightly higher and sell slightly lower. The difference is the cost of the trade.

## 6. Check the protection

Find your position on the **Trade** screen. It must have both a stop and a target.
Something missing? Add it at once:

- **Android:** press and hold the position → **Modify position**.
- **iPhone:** tap the position or swipe it from right to left → **Modify position**.

After that, do not move the stop further away. The trade ends by itself: at the stop
or at the target.

## 7. Close the trade

Normally you don't close by hand. But try it once, so you know where the button is:

- **Android:** press and hold the position → **Close position** → the button at the bottom.
- **iPhone:** tap the position or swipe it from right to left → **Close position**.

## 8. Write it in the journal

Open **History**: on Android it is in the side panel, on iPhone at the bottom. It shows
the entry price, the exit price and the result.

Then open the [web journal](../journal/web-journal.md). The plan from step 4 is already
there: mark it as open, then close it and enter the result. Add three lines:

- why you entered;
- whether you did everything by the plan;
- what you will do differently next time.

## Common mistakes

| Mistake | How it ends | How to avoid it |
|---|---|---|
| A live account instead of demo | You are learning with your own money | In step 2 tap exactly **Demo account**. Before every trade look at which account is open |
| Lot 1.00 instead of 0.02 | A 25-pip stop takes $250, which is 25% of $1000 | Compare the lot with the calculator every time |
| Lot 0.10 "so I can feel it" | The same stop takes $25, or 2.5% | Risk 0.5%, ceiling 1% |
| Stop on the wrong side | The order is refused: "Invalid S/L or T/P" | Buy: stop below the price. Sell: stop above the price |
| "I'll add the stop later" | One jerk of the price and the loss is bigger than planned | Enter the stop and target before tapping Buy or Sell |

## What next

One trade proves nothing. You need **50 or more** demo trades by the same rules, each
of them in the journal. Go back to the [learning roadmap](../roadmap.md): it tells you
what to study between trades. Once you have enough, the
[demo verdict](../tools/demo-readiness.md) will tell you whether you are ready.

??? note "Where the button names come from"
    Button names come from the English MetaQuotes help, but the full pages did not open for
    us: we saw only excerpts from them in search results. We have not checked the steps on a
    phone, so labels in your version of the app may differ.

    - Android: [opening a demo account](https://www.metatrader5.com/en/mobile-trading/android/help/settings_accounts/account_open), [opening and closing positions](https://www.metatrader5.com/en/mobile-trading/android/help/trade/open_positions), [modifying a position](https://www.metatrader5.com/en/mobile-trading/android/help/trade/change_positions), [history](https://www.metatrader5.com/en/mobile-trading/android/help/history)
    - iPhone: [opening a demo account](https://www.metatrader5.com/en/mobile-trading/iphone/help/settings_accounts/account_open), [opening and closing positions](https://www.metatrader5.com/en/mobile-trading/iphone/help/trade/open_positions), [trade](https://www.metatrader5.com/en/mobile-trading/iphone/help/trade), [history](https://www.metatrader5.com/en/mobile-trading/iphone/help/history)
