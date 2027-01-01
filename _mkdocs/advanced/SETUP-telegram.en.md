# Telegram Bot Setup Guide — receive signals in Telegram

## What this gives you

Every hour (or on a schedule) the script:
1. Downloads EUR/USD candles (yfinance)
2. Applies our strategy
3. If there is a fresh signal — sends you a message in Telegram

Example message:
```
🚨 Forex Signal

Pair: EURUSD
Direction: 🟢 LONG
Time: 2026-05-20 14:00

Entry: 1.08520
Stop Loss: 1.08270 (25 pips)
Take Profit: 1.09020 (R:R 1:2.0)

Reason: BullEng

⚠️ This is not a trading recommendation. Check your checklist before entering.
```

## Step 1: Create a Telegram bot

1. Open Telegram and find the contact **@BotFather**
2. Send `/newbot`
3. BotFather will ask for a **bot name** — for example: "Forex Signals My Bot"
4. Then it will ask for a **username** — must end in `bot`, for example: `my_forex_signals_bot`
5. You will receive a message containing your **token**:
   ```
   123456789:ABCdefGHIjklMNOpqrSTUvwxYZ
   ```
   **This is your `TELEGRAM_BOT_TOKEN`. Never share it with anyone.**

## Step 2: Get your chat_id

This is your personal ID so the bot knows who to write to.

### Method 1 (easier)

1. In Telegram find **@userinfobot**
2. Send `/start`
3. You will get a message with your **ID**, for example:
   ```
   👤 Id: 123456789
   First name: Ali
   ```

   This is your `TELEGRAM_CHAT_ID`.

### Method 2 (via API)

1. Send **any message** to your newly created bot in Telegram (any text, for example "hello")
2. Open in your browser:
   ```
   https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
   ```
   (replace `<YOUR_TOKEN>` with the token from Step 1)
3. In the JSON response find `"chat":{"id":123456789,...}` — that is your chat_id

## Step 3: Put the tokens in a `.env` file

No project on your computer yet? [Download it and install the libraries](../КАК-ПОЛЬЗОВАТЬСЯ.md) — section 5, you do it once.

Open a terminal and create a file in the project folder that only its owner can read:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

Write your own values into it:

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

Load them into the terminal (again in every new window):

```bash
set -a; . ./.env; set +a
```

**Windows (PowerShell):** instead of the file, set the variables right in the window, and in the commands below write `.venv\Scripts\python` instead of `.venv/bin/python`:

```powershell
$env:TELEGRAM_BOT_TOKEN = "123456789:ABCdef..."
$env:TELEGRAM_CHAT_ID = "123456789"
```

## Step 4: Test run

First — a **dry-run** (without sending to Telegram):

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD --dry-run
```

You will see in the terminal which signals **would have been** sent.

If it looks good — run with actual sending:

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD
```

Open Telegram → a signal should arrive (if one exists in the recent hours).

## Step 5: Automatic run every hour

### Option A: cron (macOS / Linux)

```bash
crontab -e
```

Add this line:
```cron
5 * * * * cd ~/forex-toolkit && set -a && . ./.env && .venv/bin/python advanced/telegram_alerts.py >> /tmp/telegram_alerts.log 2>&1
```

This line runs the script **every hour at minute 5** — by then the hourly candle has already closed. Logs are saved to `/tmp/telegram_alerts.log`.

cron does not have your variables, so the line reads the `.env` file from Step 3 itself.

### Option B: launchd (macOS, the more robust approach)

Create the file `~/Library/LaunchAgents/local.forex-alerts.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
"http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>local.forex-alerts</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/sh</string>
    <string>-c</string>
    <string>cd ~/forex-toolkit; set -a; . ./.env; exec .venv/bin/python advanced/telegram_alerts.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Minute</key>
    <integer>5</integer>
  </dict>
  <key>StandardOutPath</key>
  <string>/tmp/telegram_alerts.log</string>
  <key>StandardErrorPath</key>
  <string>/tmp/telegram_alerts.error.log</string>
</dict>
</plist>
```

Load it:
```bash
launchctl load ~/Library/LaunchAgents/local.forex-alerts.plist
```

It will run every hour at minute 5.

Stop it:
```bash
launchctl unload ~/Library/LaunchAgents/local.forex-alerts.plist
```

### Option C: cloud server (for always-on operation)

You do not need to keep your computer on. On Windows this is also the easiest way.

- **GitHub Actions** — free, no server needed
- **VPS** (your own server) — from $4–6 a month

Both ways are described step by step in the [server guide](SETUP-vps-deployment.md). But get the local setup working first.

## Step 6: Store the token securely

**⚠️ Never push the token to Git!**

- Keep the token only in the `.env` file with permissions `600`. The file is already in `.gitignore`.
- Do not write the token into the code, the cron line or `~/.zshrc`: such files are often copied and shown to others.
- Did someone else see the token? Send @BotFather the `/revoke` command — the old token stops working and you get a new one.

## Step 7: Extend the functionality

You can extend the bot:

### Multiple pairs
```bash
for pair in EURUSD GBPUSD USDJPY; do
  .venv/bin/python advanced/telegram_alerts.py --symbol $pair
done
```

### Bot commands (two-way interaction)
Allow yourself to message the bot:
- `/status` → current open signal
- `/stats` → statistics of recent signals
- `/disable EURUSD` → disable a pair

This requires the `python-telegram-bot` library:
```bash
.venv/bin/pip install python-telegram-bot
```

### Signal group with friends
1. Create a group in Telegram
2. Add your bot to the group
3. Make the bot an **admin** in the group settings (the "Administrators" section)
4. Get the group chat_id (also via `/getUpdates`, the JSON will contain a negative ID)
5. Use that ID as `TELEGRAM_CHAT_ID`

## Step 8: What to do with signals

The bot sends a signal — **that is not a command** to trade. It is a **notification** that our script found a setup.

Before opening a trade:
1. ✅ Open MT5 → verify that the setup is actually there (the bot can be wrong)
2. ✅ Go through the [printable checklist](../extras/checklist-printable.md)
3. ✅ Run [position_calculator.py](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/tools/position_calculator.py)
4. ✅ Write the planned parameters in your journal BEFORE opening
5. ✅ Open the trade with SL and TP

**Never open a trade immediately on a signal without verification.**

## Step 9: A channel with the card of the day

Every morning the site can send one term card, in Uzbek, to a channel by itself. GitHub
Actions does the sending, so you need neither your own computer nor a server.

1. Create a **public** channel in Telegram. Its address looks like `@my_channel`.
2. Add the bot from step 1 to the channel **administrators** and let it post messages.
3. In your GitHub repository open **Settings → Secrets and variables → Actions** and create
   two secrets: `TELEGRAM_BOT_TOKEN` (the bot token) and `TELEGRAM_CHAT_ID` (the channel
   address with the `@`). The token lives only here: do not paste it into the code,
   `mkdocs.yml` or a chat.
4. Check it: **Actions → Daily card → Run workflow**. The card should arrive in the channel.
5. In `mkdocs.yml` put the channel address in the line `telegram_channel: "@my_channel"`.
   After the next deploy the icon in the site footer leads to the channel instead of GitHub
   Discussions.

Using an `@address` instead of a chat number is described in the [Bot API docs](https://core.telegram.org/bots/api#sendmessage).

## Step 10: The mini app in your bot

The [mini app](../tools/mini-app.md) is a page of this site that opens right inside
Telegram: lot size plus a short pre-trade check. You need neither a server nor the token
here; everything is set up in a chat with **@BotFather**.

1. Send @BotFather `/setmenubutton` and pick the bot. The same place in the menu: `/mybots` →
   your bot → **Bot Settings → Menu Button**.
2. Send the address of the page in the language you need:

    | Language | Address |
    |---|---|
    | Uzbek | `https://mukhammadamir-akbarov.github.io/forex-toolkit/uz/tools/mini-app/` |
    | Russian | `https://mukhammadamir-akbarov.github.io/forex-toolkit/tools/mini-app/` |
    | English | `https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/mini-app/` |

3. Send the button text, for example `Lot`.
4. Open the chat with the bot on your phone: the button sits next to the message field. Tap
   it and check that the theme matches Telegram and the “Close” button works.
5. If you like, turn on the launch button in the bot profile: `/mybots` → your bot → **Bot
   Settings → Configure Mini App → Enable Mini App**, same address. After that the link
   `https://t.me/bot_username?startapp` works, and you can pin it in the channel.

The menu names were checked against the [Telegram docs](https://core.telegram.org/bots/webapps).

!!! note "What the page knows about a person"
    Nothing. Telegram passes the user's name and ID to mini apps (`initData`), but the page
    does not read them or send them anywhere. The numbers stay in Telegram's memory on the
    phone and do not move to the browser.

## Troubleshooting

### Bot does not respond to /start
- That is normal: the script only sends messages and does not answer commands

### Messages are not arriving
- Send the bot `/start`: until you start the chat, the bot cannot write to you
- Check the token and the chat_id — it must be **your** ID, not a username
- Run with `--dry-run` — you will see whether signals are being generated at all

### yfinance crashes
- yfinance sometimes throttles frequent requests → wait 10 minutes
- Possibly no internet connection

### Signals seem "stale"
- yfinance delivers quotes with a 15–30 minute delay
- For real-time trading you need a broker API or a paid data feed

---

## Final reminder

🚨 **The Telegram bot is just notifications.** No automatic orders. You make the decision on every trade yourself. The bot speeds up the process of **finding** setups, but it does not replace your analysis and discipline.

---

[← Back to the main guide](../forex-guide.md)
