# VPS Deployment Guide — botlarni 24/7 ishlatish

> Telegram-bot, MT5 EA yoki Streamlit **doimo ishlashi** uchun server kerak. Bu qo'llanma — **VPS (Virtual Private Server)** ni arzon narxda qanday sozlash haqida.

## VPS qachon kerak

- ✅ 24/7 signal yuboradigan Telegram-bot
- ✅ Siz uxlayotganingizda kechasi savdo qiladigan MT5 EA
- ✅ O'zingizning istalgan kompyuteringizdan ochiladigan Streamlit-panel
- ✅ Cron-vazifalar (har kuni bektestlash, har hafta hisobot)

## VPS qachon KERAK EMAS

- ❌ Faqat demo-o'rganish
- ❌ Qo'l bilan savdo qilasiz (noutbuk har doim yoningizda)
- ❌ Har oy $5–15 to'lashga tayyor emassiz (Windows'dagi MT5 uchun — $16–50)

## Qancha turadi

| Provayder | Narx | Nima uchun mos |
|---|---|---|
| **Hetzner CX23** | ~€6/oy | Telegram-bot, Streamlit |
| **DigitalOcean Basic** | $6/oy | Har qanday Python-skript |
| **AWS EC2 t4g.small** | ~$15/oy | Yuqori unumdorlik |
| **Contabo VPS S** | €5/oy | Byudjet varianti |
| **Rossiya provayderlar** | $3-10/oy | MDH uchun, ammo sanksiyalar |

Narxlar taxminiy va o'zgarib turadi — provayder saytida tekshiring.

**Tavsiya:** Hetzner yoki DigitalOcean. Oddiy, ishonchli.

---

## 1-qism: Python-botlar uchun Linux VPS

### 1-qadam: Ro'yxatdan o'tish va VPS yaratish

#### Hetzner (misol)

1. https://www.hetzner.com/cloud
2. Ro'yxatdan o'tish → email tasdiqlash
3. **Add Server**:
   - Location: **Helsinki** (O'zbekiston uchun tezroq) yoki **Falkenstein**
   - OS: **Ubuntu 24.04**
   - Type: **CX23** (~€6/oy: 2 vCPU, 4GB RAM, 40GB SSD)
   - Authentication: **Add SSH key** (lokal yarating, pastga qarang)
   - Name: `my-bot-server`
4. **Create** tugmasini bosing → 30 soniyadan keyin server tayyor

#### SSH kalitini yaratish (o'z kompyuteringizda)

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
# Enter, Enter, Enter (parol ixtiyoriy)
cat ~/.ssh/id_ed25519.pub
# Chiqishni nusxalang → server yaratishda Hetzner'ga joylashtiring
```

### 2-qadam: Serverga ulanish

Yaratilgandan so'ng **IP-manzil** olasiz. Quyidagi misollarda `203.0.113.10` yozilgan — o'rniga o'zingiznikini qo'ying.

```bash
ssh root@203.0.113.10
# birinchi marta tasdiqlash so'raldi, yes deb javob bering
```

### 3-qadam: Serverni asosiy sozlash

```bash
# Paketlarni yangilash
apt update && apt upgrade -y

# Asboblarni o'rnatish
apt install -y python3 python3-pip python3-venv git tmux htop curl

# Foydalanuvchi yaratish (root ostida ishlamang!)
adduser trader
usermod -aG sudo trader

# Yangi foydalanuvchi uchun SSH sozlash
mkdir -p /home/trader/.ssh
cp ~/.ssh/authorized_keys /home/trader/.ssh/
chown -R trader:trader /home/trader/.ssh
chmod 700 /home/trader/.ssh

# YANGI terminal oynasida kirish ishlashini tekshiring: ssh trader@203.0.113.10
# Shundan keyingina root kirishini yoping:
nano /etc/ssh/sshd_config
# Topib o'zgartiring: PermitRootLogin no
systemctl restart ssh

# Xavfsizlik devori: tashqaridan faqat SSH ochiq
apt install ufw -y
ufw allow OpenSSH
ufw enable

# Root'dan chiqish
exit
```

Bundan keyin `trader` sifatida ulaning:
```bash
ssh trader@203.0.113.10
```

### 4-qadam: Botni joylashtirish

```bash
# VPS da
cd ~
git clone https://github.com/MukhammadAmir-Akbarov/forex-toolkit.git
cd forex-toolkit

# Virtual muhit
python3 -m venv .venv
.venv/bin/pip install -e .           # bot uchun yetarli
.venv/bin/pip install -e ".[web]"    # Streamlit panel ham kerak bo'lsa
```

Kutubxonalar ro'yxati `pyproject.toml` da yozilgan, alohida fayl yaratish shart emas.

### 5-qadam: Telegram-botni servis sifatida ishga tushirish

Avval tokenlarni faqat egasi o'qiy oladigan faylga yozing:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

`.env` allaqachon `.gitignore` da bor, Git'ga tushmaydi. Tokenni unit faylining o'ziga yozmang: bunday fayllarni serverning istalgan foydalanuvchisi o'qiy oladi.

Endi systemd-unit, ya'ni servis tavsifini yarating. Bot root nomidan emas, oddiy `trader` foydalanuvchisi nomidan ishlaydi:

```bash
sudo nano /etc/systemd/system/telegram-alerts.service
```

Quyidagini joylashtiring:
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

Va taymer (har soatda ishga tushirish):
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

Ishga tushirish:
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-alerts.timer
sudo systemctl start telegram-alerts.timer

# Tekshirish
systemctl status telegram-alerts.timer
journalctl -u telegram-alerts.service -n 50
```

### 6-qadam: Streamlit servis sifatida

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

⚠️ **Panelda parol yo'q.** Shuning uchun u faqat serverning o'zini (`127.0.0.1`) tinglaydi va internetdan ochilmaydi. Unga SSH-tunnel orqali kiring — **o'z kompyuteringizda** yozing:

```bash
ssh -N -L 8501:127.0.0.1:8501 trader@203.0.113.10
```

Buyruq hech narsa chiqarmaydi — bu normal: oyna ochiq turguncha tunnel ishlaydi. Brauzerda http://localhost:8501 ni oching, ish tugagach Ctrl+C bosing.

#### SSH'siz kirish kerak bo'lsa: HTTPS va parol

Server IP manziliga yo'naltirilgan o'z domeningiz kerak bo'ladi. Caddy HTTPS sertifikatini o'zi oladi va parol so'raydi:

```bash
sudo apt install caddy -y
caddy hash-password    # parol so'raydi va uning xeshini ko'rsatadi
sudo nano /etc/caddy/Caddyfile
```

```text
panel.example.com {
    basicauth {
        trader XESHNI_SHU_YERGA
    }
    reverse_proxy 127.0.0.1:8501
}
```

```bash
sudo ufw allow 80,443/tcp
sudo systemctl reload caddy
```

Caddy 2.8 va undan yangi versiyalarda `basicauth` o'rniga `basic_auth` yoziladi. Xavfsizlik devorida 8501-portni ochmang: u orqali parolsiz kirib olishadi.

---

## 2-qism: MT5 uchun VPS (Windows)

⚠️ MT5 — Windows-ilova. Ishlatish uchun **Windows VPS** kerak, Linux emas.

### Windows bilan provayderlar

| Provayder | Narx | Mos keladi |
|---|---|---|
| **Forex VPS** (ixtisoslashgan) | $20-50/oy | Broker serverlarga juda yaqin |
| **Vultr Windows** | $16/oy | Universal |
| **DigitalOcean (WINE orqali)** | $6/oy | Faqat tajribalilarga |

### Forex VPS — asosiy afzalligi

Serverlar broker serverlariga yaqin → **kamroq latency** (kechikish). Ayniqsa skalping uchun muhim. Ko'pchilik taklif etadi:
- Tayyor Windows 10
- MT5 / MT4 o'rnatilgan holda
- 24/7 uptime
- Zaxiralash (Backup)
- $20-30/oy

Misollar:
- **ForexVPS.net**
- **BeeksFX**
- **CNS** (Commercial Network Services)

### Windows VPS ga MT5 o'rnatish

1. RDP (Remote Desktop, Windows'ga o'rnatilgan) orqali ulaning
2. MT5 ni broker saytidan yuklab oling
3. Hisobingizga kiring
4. EA ni MQL5/Experts dan torting
5. Yuqori paneldagi **AutoTrading** ni yoqing
6. Oynani **kichiklashtiring** (yopmang!) — MT5 ishlashda davom etadi
7. RDP dan uzing — MT5 mustaqil ishlaydi

### Windows VPS xavfsizligi

- ✅ Antivirus o'rnating
- ✅ **Windows Firewall** ni yoqing
- ✅ RDP parollarini **saqlamang**
- ✅ Boshqa barcha foydalanuvchilar uchun **Kirish imkonini o'chiring**
- ✅ Bu serverda **saytlarni ochimang** — u faqat MT5 uchun

---

## 3-qism: Zaxiralash va monitoring

### Zaxiralash (Backup)

Konfiguratsiyalar va jurnallarni zaxiralash muhim.

#### Xuddi shu VPS'ga cron-zaxiralash

```bash
mkdir -p ~/backups

# crontab -e ichida (kutubxonalarsiz va tokenlarsiz)
0 3 * * * tar -czf ~/backups/forex-$(date +\%Y\%m\%d).tar.gz --exclude=.venv --exclude=.env -C ~ forex-toolkit
```

#### S3 / Backblaze'ga zaxiralash (tashqi)

```bash
# rclone o'rnatish
sudo apt install rclone -y
rclone config  # Backblaze B2 / AWS S3 sozlash

# cron da
0 4 * * * rclone sync ~/forex-toolkit/journal/ remote:forex-backup/journal/
```

### Uptime monitoringi

Serveringizni **ping** qilib, yiqilsa xabar yuboradigan bepul xizmatlar:

- **UptimeRobot** — 50 ta monitor bepul
- **BetterStack** — premium
- **HealthChecks.io** — cron-vazifalar uchun

UptimeRobot sozlash:
1. Ro'yxatdan o'tish
2. Add monitor → **Ping** (panel tashqaridan yopiq, serverning o'zini tekshiramiz)
3. Manzil: serveringizning IP manzili
4. Interval: 5 daqiqa
5. Xabar: email / Telegram

### Loglar

Barcha tizim servislari loglari:
```bash
# Oxirgi 100 qator
journalctl -u telegram-alerts.service -n 100

# Live tail (real vaqtda kuzatish)
journalctl -u streamlit-forex.service -f

# Oxirgi 24 soat uchun
journalctl --since "24 hours ago" -u telegram-alerts.service
```

---

## 4-qism: Xavfsizlik

### Asosiy qoidalar

1. **Kodda parol bo'lmasin.** Tokenlarni `600` huquqli `.env` faylida saqlang.
2. **SSH faqat kalit orqali.** Parollarni o'chiring:
   ```bash
   sudo nano /etc/ssh/sshd_config
   # PasswordAuthentication no
   sudo systemctl restart ssh
   ```
3. **Fail2ban** — muvaffaqiyatsiz urinishlardan keyin IP ni bloklaydi:
   ```bash
   sudo apt install fail2ban -y
   ```
4. **Muntazam yangilanishlar:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
   Yoki avtomatik:
   ```bash
   sudo apt install unattended-upgrades -y
   ```
5. **Hech qanday skriptga root-kirish bermang.**

### Nima QILMASLIK kerak

- ❌ **Broker parollaringizni** VPS da ochiq saqlamang
- ❌ MT5 ingizga **ommaviy kirish** bermang
- ❌ GitHub dan **shaxsiy jurnal ma'lumotlari** bo'lgan repozitoriyni klonlamang
- ❌ Bir serverni bir nechta mijoz / do'stlar uchun ishlatmang

---

## 5-qism: Tejash

### Kamroq to'lash yo'llari

1. **Hetzner**: soatbay to'lov. O'chirib qo'yilgan server uchun ham pul olinadi — keraksizini **butunlay yo'q qiling** (Delete)
2. **DigitalOcean credits** — yangi foydalanuvchilar uchun $100-200 promo-kodlar mavjud
3. **AWS Free Tier** — yangi foydalanuvchilarga 6 oyga $200 gacha kredit
4. **Oracle Free Tier** — bepul ARM-server (2 CPU, 12 GB RAM), lekin bekor turganini qaytarib olishlari mumkin

### Telegram-bot uchun minimal konfiguratsiya

- 1 vCPU
- 512 MB RAM (yetarli)
- 10 GB SSD
- = **$4–6/oy**

MT5 uchun ko'proq kerak:
- 2+ vCPU
- 4 GB RAM
- Windows = +$10-20/oy

---

## 6-qism: VPS muqobillar

### Bepul / shartli bepul

| Xizmat | Nima | Cheklovlar |
|---|---|---|
| **GitHub Actions** | Cron-vazifalar | Yopiq repozitoriy — 2000 min/oy |
| **Railway.app** | Konteynerlar | $5/oy kredit |
| **Render.com** | Xizmatlar | Jadval bo'yicha vazifalar — $1/oydan |
| **PythonAnywhere** | Python-skriptlar | Jadval bo'yicha vazifalar — $10/oydan |
| **Replit** | Har qanday kod | Har doim onlayn uchun pullik |

### Faqat Telegram-bot bo'lsa

VPS sotib olmasangiz ham bo'ladi — **GitHub Actions** dan foydalaning. **Fork** tugmasi bilan [repozitoriy](https://github.com/MukhammadAmir-Akbarov/forex-toolkit) nusxasini oling, **Actions** bo'limida ishga tushirishga ruxsat bering va nusxangizga `.github/workflows/telegram-alerts.yml` faylini qo'shing:
```yaml
name: Telegram Alerts
on:
  schedule:
    - cron: '5 * * * *'  # har soat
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

Tokenlarni **Settings → Secrets and variables → Actions** bo'limiga qo'shing — tayyor, bepul. Ochiq repozitoriyda GitHub 60 kun o'zgarish bo'lmasa jadvalni o'chiradi; uni **Actions** bo'limida qayta yoqish mumkin.

---

## VPS tayyor bo'lish nazorat ro'yxati

```
☐ VPS yaratildi va SSH ishlayapti
☐ Root bo'lmagan foydalanuvchi yaratildi
☐ Root SSH o'chirildi
☐ Xavfsizlik devori (ufw / Windows Firewall) sozlandi
☐ Loyiha klonlandi
☐ venv yaratildi, bog'liqliklar o'rnatildi
☐ .env fayli tokenlar bilan joyida, huquqlari 600 (Git'da emas!)
☐ Panel 127.0.0.1 ni tinglaydi, 8501-port xavfsizlik devorida yopiq
☐ Systemd-servis sozlandi va ishga tushirildi
☐ Loglar tekshirildi
☐ UptimeRobot sozlandi
☐ Zaxiralash sozlandi
☐ unattended-upgrades yoqildi
```

**Barchasi ☑ → botingiz sizisiz 24/7 ishlaydi.**

---

[← Telegram setup ga](SETUP-telegram.md) · [← Asosiy qo'llanmaga](../forex-guide.md)
