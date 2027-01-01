# VPS Deployment Guide — Running Bots 24/7

> For a Telegram bot, MT5 EA, or Streamlit app to run **continuously**, you need a server. This guide covers how to set up a **VPS (Virtual Private Server)** affordably.

## When You Need a VPS

- ✅ A Telegram bot that must send signals 24/7
- ✅ An MT5 EA that should trade at night while you sleep
- ✅ A Streamlit dashboard you open from any of your own computers
- ✅ Cron jobs (daily backtest, weekly report)

## When You Do NOT Need One

- ❌ Demo-only learning
- ❌ Manual trading (your laptop is always with you)
- ❌ You are not ready to pay $5–15 every month ($16–50 for MT5 on Windows)

## How Much Does It Cost

| Provider | Price | Best For |
|---|---|---|
| **Hetzner CX23** | ~€6/month | Telegram bot, Streamlit |
| **DigitalOcean Basic** | $6/month | Any Python script |
| **AWS EC2 t4g.small** | ~$15/month | Higher performance |
| **Contabo VPS S** | €5/month | Budget option |
| **CIS providers** | $3–10/month | Regional, but sanction risks |

Prices are approximate and change — check the provider's website.

**Recommendation:** Hetzner or DigitalOcean — simple and reliable.

---

## Part 1: Linux VPS for Python Bots

### Step 1: Sign Up and Create a VPS

#### Hetzner (example)

1. https://www.hetzner.com/cloud
2. Register → confirm email
3. **Add Server**:
   - Location: **Helsinki** (faster for Uzbekistan) or **Falkenstein**
   - OS: **Ubuntu 24.04**
   - Type: **CX23** (~€6/month: 2 vCPU, 4 GB RAM, 40 GB SSD)
   - Authentication: **Add SSH key** (generate locally, see below)
   - Name: `my-bot-server`
4. Click **Create** → server is ready in about 30 seconds

#### Generating an SSH Key (on your computer)

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
# Press Enter, Enter, Enter (passphrase is optional)
cat ~/.ssh/id_ed25519.pub
# Copy the output → paste it into Hetzner when creating the server
```

### Step 2: Connect to the Server

After creation you will receive an **IP address**. The examples below use `203.0.113.10` — replace it with yours.

```bash
ssh root@203.0.113.10
# First connection will ask for confirmation — type yes
```

### Step 3: Basic Server Setup

```bash
# Update packages
apt update && apt upgrade -y

# Install tools
apt install -y python3 python3-pip python3-venv git tmux htop curl

# Create a non-root user
adduser trader
usermod -aG sudo trader

# Configure SSH for the new user
mkdir -p /home/trader/.ssh
cp ~/.ssh/authorized_keys /home/trader/.ssh/
chown -R trader:trader /home/trader/.ssh
chmod 700 /home/trader/.ssh

# In a NEW terminal window check that login works: ssh trader@203.0.113.10
# Only then disable root login:
nano /etc/ssh/sshd_config
# Find and change: PermitRootLogin no
systemctl restart ssh

# Firewall: only SSH is open to the outside
apt install ufw -y
ufw allow OpenSSH
ufw enable

# Exit root session
exit
```

From this point on, connect as `trader`:
```bash
ssh trader@203.0.113.10
```

### Step 4: Deploy the Bot

```bash
# On the VPS
cd ~
git clone https://github.com/MukhammadAmir-Akbarov/forex-toolkit.git
cd forex-toolkit

# Create virtual environment
python3 -m venv .venv
.venv/bin/pip install -e .           # enough for the bot
.venv/bin/pip install -e ".[web]"    # if you also want the Streamlit dashboard
```

The list of libraries is already in `pyproject.toml`; you do not need a separate file.

### Step 5: Run the Telegram Bot as a Service

First put the tokens into a file that only its owner can read:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

`.env` is already in `.gitignore`, so it will not get into Git. Do not write the token into the unit itself: any user of the server can read unit files.

Now create a systemd unit — the description of the service. The bot runs as the regular user `trader`, not as root:

```bash
sudo nano /etc/systemd/system/telegram-alerts.service
```

Paste:
```ini
[Unit]
Description=Forex Telegram Alerts
After=network.target

[Service]
Type=oneshot
User=trader
NoNewPrivileges=true
WorkingDirectory=/home/trader/forex-toolkit
EnvironmentFile=/home/trader/forex-toolkit/.env
ExecStart=/home/trader/forex-toolkit/.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD

[Install]
WantedBy=multi-user.target
```

And a timer (runs every hour):
```bash
sudo nano /etc/systemd/system/telegram-alerts.timer
```

```ini
[Unit]
Description=Run Forex Telegram Alerts every hour

[Timer]
OnCalendar=*-*-* *:05:00
Persistent=true

[Install]
WantedBy=timers.target
```

Start it:
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-alerts.timer
sudo systemctl start telegram-alerts.timer

# Check status
systemctl status telegram-alerts.timer
journalctl -u telegram-alerts.service -n 50
```

### Step 6: Streamlit as a Service

```bash
sudo nano /etc/systemd/system/streamlit-forex.service
```

```ini
[Unit]
Description=Forex Streamlit App
After=network.target

[Service]
Type=simple
User=trader
NoNewPrivileges=true
WorkingDirectory=/home/trader/forex-toolkit
ExecStart=/home/trader/forex-toolkit/.venv/bin/streamlit run advanced/streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable streamlit-forex.service
sudo systemctl start streamlit-forex.service
```

⚠️ **The dashboard has no password.** That is why it listens only on the server itself (`127.0.0.1`) and cannot be opened from the internet. Connect through an SSH tunnel — run this on **your own computer**:

```bash
ssh -N -L 8501:127.0.0.1:8501 trader@203.0.113.10
```

The command prints nothing — that is normal: the tunnel works while the window is open. Open http://localhost:8501 in your browser, and press Ctrl+C when you are done.

#### If you need access without SSH: HTTPS and a password

You will need your own domain pointing to the server's IP. Caddy gets the HTTPS certificate itself and asks for the password:

```bash
sudo apt install caddy -y
caddy hash-password    # asks for a password and prints its hash
sudo nano /etc/caddy/Caddyfile
```

```text
panel.example.com {
    basicauth {
        trader PUT_THE_HASH_HERE
    }
    reverse_proxy 127.0.0.1:8501
}
```

```bash
sudo ufw allow 80,443/tcp
sudo systemctl reload caddy
```

In Caddy 2.8 and newer, `basicauth` is written as `basic_auth`. Do not open port 8501 in the firewall: it would let people in past the password.

---

## Part 2: VPS for MT5 (Windows)

⚠️ MT5 is a Windows application. You need a **Windows VPS**, not Linux.

### Providers with Windows

| Provider | Price | Suitable For |
|---|---|---|
| **Forex VPS** (specialized) | $20–50/month | Very close to broker servers |
| **Vultr Windows** | $16/month | General purpose |
| **DigitalOcean (via WINE)** | $6/month | Experienced users only |

### Forex VPS — Main Advantage

Servers located close to broker servers → **lower latency**. Especially important for scalping. Most offer:
- Ready-made Windows 10
- MT5 / MT4 pre-installed
- 24/7 uptime
- Backup
- $20–30/month

Examples:
- **ForexVPS.net**
- **BeeksFX**
- **CNS** (Commercial Network Services)

### Installing MT5 on a Windows VPS

1. Connect via RDP (Remote Desktop, built into Windows)
2. Download MT5 from your broker's website
3. Log in to your account
4. Drag your EA into MQL5/Experts
5. Enable **AutoTrading** in the top toolbar
6. **Minimize** the window (do not close!) — MT5 will keep running
7. Disconnect from RDP — MT5 operates autonomously

### Windows VPS Security

- ✅ Install antivirus software
- ✅ Enable **Windows Firewall**
- ✅ **Do not save** RDP passwords
- ✅ **Disable login** for all other users
- ✅ **Do not browse websites** on this server — it is for MT5 only

---

## Part 3: Backup and Monitoring

### Backups

Configuration files and trade journals must be backed up.

#### Cron Backup on the Same VPS

```bash
mkdir -p ~/backups

# In crontab -e (without the libraries and without the tokens)
0 3 * * * tar -czf ~/backups/forex-$(date +\%Y\%m\%d).tar.gz --exclude=.venv --exclude=.env -C ~ forex-toolkit
```

#### Off-Site Backup to S3 / Backblaze

```bash
# Install rclone
sudo apt install rclone -y
rclone config  # configure Backblaze B2 / AWS S3

# In cron
0 4 * * * rclone sync ~/forex-toolkit/journal/ remote:forex-backup/journal/
```

### Uptime Monitoring

Free services that **ping** your server and send an alert if it goes down:

- **UptimeRobot** — 50 free monitors
- **BetterStack** — premium tier
- **HealthChecks.io** — for cron jobs

Setting up UptimeRobot:
1. Register
2. Add monitor → **Ping** (the dashboard is closed to the outside, so we check the server itself)
3. Address: your server's IP
4. Interval: 5 minutes
5. Alert: email / Telegram

### Logs

All system service logs:
```bash
# Last 100 lines
journalctl -u telegram-alerts.service -n 100

# Live tail (follow in real time)
journalctl -u streamlit-forex.service -f

# Last 24 hours
journalctl --since "24 hours ago" -u telegram-alerts.service
```

---

## Part 4: Security

### Core Rules

1. **No passwords in code.** Keep tokens in the `.env` file with permissions `600`.
2. **SSH key-only access.** Disable password authentication:
   ```bash
   sudo nano /etc/ssh/sshd_config
   # PasswordAuthentication no
   sudo systemctl restart ssh
   ```
3. **Fail2ban** — blocks IPs after repeated failed attempts:
   ```bash
   sudo apt install fail2ban -y
   ```
4. **Regular updates:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
   Or automatically:
   ```bash
   sudo apt install unattended-upgrades -y
   ```
5. **Never grant root access** to any scripts.

### What NOT to Do

- ❌ Do not store your **broker passwords** on the VPS in plain text
- ❌ Do not expose **public access** to your MT5
- ❌ Do not clone a GitHub repository that contains **personal journal data**
- ❌ Do not share one server across multiple clients or friends

---

## Part 5: Cost Savings

### How to Pay Less

1. **Hetzner**: hourly billing. A switched-off server still costs money — **delete** the one you do not need
2. **DigitalOcean credits** — promo codes for $100–200 available for new users
3. **AWS Free Tier** — up to $200 in credits for 6 months for new users
4. **Oracle Free Tier** — a free ARM server (2 CPU, 12 GB RAM), but an idle one may be taken back

### Minimum Configuration for a Telegram Bot

- 1 vCPU
- 512 MB RAM (sufficient)
- 10 GB SSD
- = **$4–6/month**

MT5 requires more:
- 2+ vCPU
- 4 GB RAM
- Windows = +$10–20/month

---

## Part 6: VPS Alternatives

### Free / Conditionally Free

| Service | What | Limitations |
|---|---|---|
| **GitHub Actions** | Cron jobs | Private repository — 2,000 min/month |
| **Railway.app** | Containers | $5/month in credits |
| **Render.com** | Services | Scheduled jobs — from $1/month |
| **PythonAnywhere** | Python scripts | Scheduled jobs — from $10/month |
| **Replit** | Any code | Paid for always-online |

### If You Only Need a Telegram Bot

You may not need a VPS at all — use **GitHub Actions**. Make your own copy of the [repository](https://github.com/MukhammadAmir-Akbarov/forex-toolkit) with the **Fork** button, allow workflows in the **Actions** tab and add the file `.github/workflows/telegram-alerts.yml` to your copy:
```yaml
name: Telegram Alerts
on:
  schedule:
    - cron: '5 * * * *'  # every hour
  workflow_dispatch:

jobs:
  alert:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -e .
      - env:
          TELEGRAM_BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
        run: python advanced/telegram_alerts.py
```

Add the tokens in **Settings → Secrets and variables → Actions** — done, completely free. In a public repository GitHub turns the schedule off after 60 days without changes; you can turn it back on in the **Actions** tab.

---

## VPS Readiness Checklist

```
☐ VPS created and SSH is working
☐ Non-root user created
☐ Root SSH login disabled
☐ Firewall (ufw / Windows Firewall) configured
☐ Project cloned
☐ venv created, dependencies installed
☐ .env file with tokens in place, permissions 600 (not in Git!)
☐ Dashboard listens on 127.0.0.1, port 8501 is closed in the firewall
☐ Systemd service configured and running
☐ Logs verified
☐ UptimeRobot configured
☐ Backup configured
☐ unattended-upgrades enabled
```

**All ☑ → your bot runs 24/7 without you.**

---

[← Telegram setup](SETUP-telegram.md) · [← Main guide](../forex-guide.md)
