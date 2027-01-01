# Telegram Bot sozlash bo'yicha qo'llanma — signallarni Telegramda oling

## Bu nima beradi

Har soatda (yoki jadval bo'yicha) skript:
1. EUR/USD shamlarini yuklab oladi (yfinance)
2. Bizning strategiyamizni qo'llaydi
3. Yangi signal bo'lsa — Telegramda xabar yuboradi

Xabar namunasi:
```
🚨 Forex Signal

Juft: EURUSD
Yo'nalish: 🟢 LONG
Vaqt: 2026-05-20 14:00

Kirish: 1.08520
Stop Loss: 1.08270 (25 pip)
Take Profit: 1.09020 (R:R 1:2.0)

Sabab: BullEng

⚠️ Bu savdo tavsiyasi emas. Kirishdan oldin chek-listni tekshiring.
```

## 1-qadam: Telegram-bot yaratish

1. Telegramni oching, **@BotFather** kontaktini toping
2. `/newbot` yozing
3. BotFather **bot nomi**ni so'raydi — masalan: «Forex Signals My Bot»
4. Keyin **username** so'raydi — `bot` bilan tugashi kerak, masalan: `my_forex_signals_bot`
5. **Token** bilan xabar olasiz:
   ```
   123456789:ABCdefGHIjklMNOpqrSTUvwxYZ
   ```
   **Bu sizning `TELEGRAM_BOT_TOKEN`. Hech kimga ko'rsatmang.**

## 2-qadam: chat_id olish

Bu sizning shaxsiy ID'ingiz — bot kimga yozishini bilishi uchun kerak.

### 1-usul (osonroq)

1. Telegramda **@userinfobot** ni toping
2. `/start` yozing
3. Sizning **ID** bilan xabar keladi, masalan:
   ```
   👤 Id: 123456789
   First name: Ali
   ```

   Bu sizning `TELEGRAM_CHAT_ID`.

### 2-usul (API orqali)

1. Yaratilgan botga Telegramda **biror narsa** yozing (istalgan xabar, masalan «salom»)
2. Brauzerda oching:
   ```
   https://api.telegram.org/bot<TOKEN>/getUpdates
   ```
   (`<TOKEN>` o'rniga 1-qadamdagi tokenni kiriting)
3. JSON-javobda `"chat":{"id":123456789,...}` ni toping — bu sizning chat_id

## 3-qadam: Tokenlarni `.env` fayliga yozish

Loyiha hali kompyuteringizda yo'qmi? [Uni yuklab oling va kutubxonalarni o'rnating](../КАК-ПОЛЬЗОВАТЬСЯ.md) — 5-bo'lim, bir marta qilinadi.

Terminalni oching va loyiha papkasida faqat egasi o'qiy oladigan fayl yarating:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

Unga o'z qiymatlaringizni yozing:

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

Ularni terminalga yuklang (har bir yangi oynada qaytadan):

```bash
set -a; . ./.env; set +a
```

**Windows (PowerShell):** fayl o'rniga o'zgaruvchilarni shu oynaning o'zida bering, quyidagi buyruqlarda esa `.venv/bin/python` o'rniga `.venv\Scripts\python` yozing:

```powershell
$env:TELEGRAM_BOT_TOKEN = "123456789:ABCdef..."
$env:TELEGRAM_CHAT_ID = "123456789"
```

## 4-qadam: Sinov ishga tushirish

Avval — **dry-run** (Telegramga yubormasdan):

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD --dry-run
```

Terminalda qaysi signallar **yuborilishi mumkinligi** ko'rsatiladi.

Natija yaxshi ko'rinsa — yuborish bilan ishga tushirish:

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD
```

Telegramni oching → signal kelishi kerak (agar so'nggi soatlarda mavjud bo'lsa).

## 5-qadam: Har soatda avtomatik ishga tushirish

### A-variant: cron (macOS / Linux)

```bash
crontab -e
```

Qatorni qo'shing:
```cron
5 * * * * cd ~/forex-toolkit && set -a && . ./.env && .venv/bin/python advanced/telegram_alerts.py >> /tmp/telegram_alerts.log 2>&1
```

Bu qator skriptni **har soatning 5-daqiqasida** ishga tushiradi — bu paytda soatlik sham allaqachon yopilgan bo'ladi. Loglar `/tmp/telegram_alerts.log` ga saqlanadi.

Cronda o'zgaruvchilaringiz yo'q, shuning uchun qatorning o'zi 3-qadamdagi `.env` faylini o'qiydi.

### B-variant: launchd (macOS, to'g'riroq usul)

`~/Library/LaunchAgents/local.forex-alerts.plist` faylini yarating:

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

Ishga tushiring:
```bash
launchctl load ~/Library/LaunchAgents/local.forex-alerts.plist
```

Har soatda 5-daqiqada ishga tushadi.

To'xtatish:
```bash
launchctl unload ~/Library/LaunchAgents/local.forex-alerts.plist
```

### V-variant: bulutli server (doimiy ishlash uchun)

Bunda kompyuterni yoqib qo'yish shart emas. Windows'da ham eng oson yo'l shu.

- **GitHub Actions** — bepul, server kerak emas
- **VPS** (o'z serveringiz) — oyiga $4–6 dan

Ikkala usul ham [server qo'llanmasida](SETUP-vps-deployment.md) qadam-baqadam yozilgan. Lekin avval o'z kompyuteringizda ishga tushirib ko'ring.

## 6-qadam: Tokenni xavfsiz saqlash

**⚠️ Tokenni hech qachon Git'ga yuklamang!**

- Token faqat `600` huquqli `.env` faylida turadi. Bu fayl allaqachon `.gitignore` da bor.
- Tokenni kodga, cron qatoriga va `~/.zshrc` ga yozmang: bunday fayllar ko'pincha nusxalanadi va boshqalarga ko'rsatiladi.
- Tokenni begona odam ko'rib qoldimi? @BotFather ga `/revoke` buyrug'ini yuboring — eski token ishlamay qoladi, yangisini olasiz.

## 7-qadam: Funksionallikni kengaytirish

Botni kengaytirish mumkin:

### Bir nechta juftlar
```bash
for pair in EURUSD GBPUSD USDJPY; do
  .venv/bin/python advanced/telegram_alerts.py --symbol $pair
done
```

### Bot buyruqlari (ikki tomonlama aloqa)
Botga yozish imkoniyati:
- `/status` → joriy ochiq signal
- `/stats` → so'nggi signallar statistikasi
- `/disable EURUSD` → juftni o'chirish

Bu `python-telegram-bot` kutubxonasini talab qiladi:
```bash
.venv/bin/pip install python-telegram-bot
```

### Do'stlar bilan signal guruhi
1. Telegramda guruh yarating
2. Botingizni guruhga qo'shing
3. Guruh sozlamalarida («Administratorlar» bo'limi) botni **admin** qiling
4. Guruh chat_id ni oling (`/getUpdates` orqali, JSON da manfiy ID bo'ladi)
5. Bu ID ni `TELEGRAM_CHAT_ID` sifatida ishlating

## 8-qadam: Signallar bilan nima qilish kerak

Bot signal yubordi — bu savdo qilish **buyrug'i emas**. Bu **bildirishnoma** — skriptimiz setap topganini anglatadi.

Savdoni ochishdan oldin:
1. ✅ MT5 ni oching → setap haqiqatan borligini tekshiring (bot xato qilishi mumkin)
2. ✅ [Chop etiladigan chek-list](../extras/checklist-printable.md) bo'yicha o'ting
3. ✅ [position_calculator.py](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/tools/position_calculator.py) ni ishga tushiring
4. ✅ Ochishdan OLDIN rejalashtirilgan parametrlarni jurnalga yozing
5. ✅ SL va TP bilan savdoni oching

**Signal kelishi bilan uni tekshirmasdan hech qachon savdo ochmang.**

## 9-qadam: Kun kartochkasi chiqadigan kanal

Sayt har kuni ertalab kanalga o'zbekcha bitta atama kartochkasini o'zi yuborishi mumkin. Uni GitHub
Actions yuboradi: kompyuteringiz ham, server ham kerak emas.

1. Telegramda **ochiq** kanal yarating. Uning manzili `@my_channel` ko'rinishida bo'ladi.
2. 1-qadamdagi botni kanal **administratorlariga** qo'shing va xabar chiqarishga ruxsat bering.
3. GitHub'dagi repozitoriyingizda **Settings → Secrets and variables → Actions** bo'limini
   ochib, ikkita sir yarating: `TELEGRAM_BOT_TOKEN` (bot tokeni) va `TELEGRAM_CHAT_ID`
   (kanal manzili, `@` bilan). Token faqat shu yerda turadi: uni kodga, `mkdocs.yml` ga va
   chatga qo'ymang.
4. Tekshiring: **Actions → Daily card → Run workflow**. Kartochka kanalga kelishi kerak.
5. `mkdocs.yml` faylida kanal manzilini `telegram_channel: "@my_channel"` qatoriga yozing.
   Sayt yangilangach, pastdagi belgi GitHub Discussions o'rniga kanalga olib boradi.

Chat raqami o'rniga `@manzil` yozish haqida — [Bot API hujjatlarida](https://core.telegram.org/bots/api#sendmessage).

## 10-qadam: Botdagi mini-ilova

[Mini-ilova](../tools/mini-app.md) — saytning Telegram ichida ochiladigan sahifasi: lot hisobi
va savdodan oldingi qisqa tekshiruv. Bunda server ham, token ham kerak emas, hammasi
**@BotFather** bilan yozishmada sozlanadi.

1. @BotFather ga `/setmenubutton` yozing va botni tanlang. Menyuda ham shu joy bor: `/mybots` →
   bot → **Bot Settings → Menu Button**.
2. Kerakli tildagi sahifa manzilini yuboring:

    | Til | Manzil |
    |---|---|
    | O'zbekcha | `https://mukhammadamir-akbarov.github.io/forex-toolkit/uz/tools/mini-app/` |
    | Ruscha | `https://mukhammadamir-akbarov.github.io/forex-toolkit/tools/mini-app/` |
    | Inglizcha | `https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/mini-app/` |

3. Tugma yozuvini yuboring, masalan `Lot`.
4. Telefonda bot bilan chatni oching: tugma xabar yozish maydoni yonida turadi. Uni bosing va
   sahifa ko'rinishi Telegram mavzusiga mosligini, «Yopish» tugmasi ishlashini tekshiring.
5. Xohlasangiz, bot profilida ishga tushirish tugmasini yoqing: `/mybots` → bot → **Bot
   Settings → Configure Mini App → Enable Mini App**, manzil o'sha. Shundan keyin
   `https://t.me/bot_nomi?startapp` havolasi ishlaydi: uni kanalga qadab qo'yish mumkin.

Menyu nomlari [Telegram hujjatlari](https://core.telegram.org/bots/webapps) bilan solishtirilgan.

!!! note "Sahifa odam haqida nimani biladi"
    Hech narsani. Telegram mini-ilovalarga foydalanuvchining ismi va raqamini (`initData`)
    beradi, lekin sahifa ularni o'qimaydi va hech qayerga yubormaydi. Raqamlar telefondagi
    Telegram xotirasida turadi va brauzerga o'tmaydi.

## Muammolarni bartaraf etish

### Bot /start ga javob bermayapti
- Bu normal: skript faqat xabar yuboradi, buyruqlarga javob bermaydi

### Xabarlar kelmayapti
- Botga `/start` yozing: suhbatni siz boshlamaguningizcha bot sizga yoza olmaydi
- Token va chat_id ni tekshiring — bu **sizning** ID'ingiz bo'lishi kerak, username emas
- `--dry-run` bilan ishga tushiring — signallar umuman generatsiya qilinayotganligini ko'rasiz

### yfinance ishlamay qoldi
- yfinance ba'zan tez-tez so'rovlarni bloklaydi → 10 daqiqa kuting
- Ehtimol, internet yo'q

### Signallar «eskirgan» ko'rinadi
- yfinance kotirovkalarni 15-30 daqiqa kechikish bilan beradi
- Real vaqtda savdo uchun broker API yoki pullik ma'lumotlar tasmasi kerak

---

## Yakuniy eslatma

🚨 **Telegram-bot — bu faqat bildirishnomalar.** Hech qanday avtomatik orderlar yo'q. Har bir savdo bo'yicha qarorni o'zingiz qabul qilasiz. Bot setaplarni **aniqlash** jarayonini tezlashtiradi, lekin sizning tahlil va intizomingizni almashtirmaydi.

---

[← Asosiy qo'llanmaga qaytish](../forex-guide.md)
