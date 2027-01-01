# Telegram Bot Setup Guide — получай сигналы в Telegram

## Что это даёт

Каждый час (или по расписанию) скрипт:
1. Скачивает свечи EUR/USD (yfinance)
2. Применяет нашу стратегию
3. Если есть свежий сигнал — присылает тебе сообщение в Telegram

Пример сообщения:
```
🚨 Forex Signal

Пара: EURUSD
Направление: 🟢 LONG
Время: 2026-05-20 14:00

Вход: 1.08520
Stop Loss: 1.08270 (25 пипсов)
Take Profit: 1.09020 (R:R 1:2.0)

Причина: BullEng

⚠️ Это не торговая рекомендация. Проверь чек-лист перед входом.
```

## Шаг 1: Создание Telegram-бота

1. Открой Telegram, найди контакт **@BotFather**
2. Напиши `/newbot`
3. BotFather попросит **имя бота** — например: «Forex Signals My Bot»
4. Затем попросит **username** — должен заканчиваться на `bot`, например: `my_forex_signals_bot`
5. Получишь сообщение с **токеном**:
   ```
   123456789:ABCdefGHIjklMNOpqrSTUvwxYZ
   ```
   **Это твой `TELEGRAM_BOT_TOKEN`. Никому не показывай.**

## Шаг 2: Получение chat_id

Это твой персональный ID, чтобы бот знал, кому писать.

### Способ 1 (проще)

1. В Telegram найди **@userinfobot**
2. Напиши ему `/start`
3. Получишь сообщение с твоим **ID**, например:
   ```
   👤 Id: 123456789
   First name: Ali
   ```

   Это твой `TELEGRAM_CHAT_ID`.

### Способ 2 (через API)

1. Напиши **что-нибудь** созданному боту в Telegram (любое сообщение, например «привет»)
2. Открой в браузере:
   ```
   https://api.telegram.org/bot<TOKEN>/getUpdates
   ```
   (вместо `<TOKEN>` подставь токен из шага 1)
3. В JSON-ответе найди `"chat":{"id":123456789,...}` — это твой chat_id

## Шаг 3: Токены в файле `.env`

Проекта ещё нет на компьютере? [Скачай его и поставь библиотеки](../КАК-ПОЛЬЗОВАТЬСЯ.md) — раздел 5, делается один раз.

Открой терминал и создай в папке проекта файл, который может прочитать только его владелец:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

Впиши в него свои значения:

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

Загрузи их в терминал (в каждом новом окне — заново):

```bash
set -a; . ./.env; set +a
```

**Windows (PowerShell):** вместо файла задай переменные прямо в окне, а в командах ниже пиши `.venv\Scripts\python` вместо `.venv/bin/python`:

```powershell
$env:TELEGRAM_BOT_TOKEN = "123456789:ABCdef..."
$env:TELEGRAM_CHAT_ID = "123456789"
```

## Шаг 4: Тестовый запуск

Сначала — **dry-run** (без отправки в Telegram):

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD --dry-run
```

Увидишь в терминале, какие сигналы **были бы** отправлены.

Если выглядит ок — запуск с отправкой:

```bash
.venv/bin/python advanced/telegram_alerts.py --symbol EURUSD
```

Открой Telegram → должен прийти сигнал (если он есть в последних часах).

## Шаг 5: Автоматический запуск каждый час

### Вариант А: cron (macOS / Linux)

```bash
crontab -e
```

Добавь строку:
```cron
5 * * * * cd ~/forex-toolkit && set -a && . ./.env && .venv/bin/python advanced/telegram_alerts.py >> /tmp/telegram_alerts.log 2>&1
```

Эта строка запускает скрипт **каждый час в 5 минут** — часовая свеча к этому времени уже закрыта. Логи сохраняются в `/tmp/telegram_alerts.log`.

В cron нет твоих переменных, поэтому строка сама читает файл `.env` из шага 3.

### Вариант Б: launchd (macOS, более правильный способ)

Создай файл `~/Library/LaunchAgents/local.forex-alerts.plist`:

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

Запусти:
```bash
launchctl load ~/Library/LaunchAgents/local.forex-alerts.plist
```

Будет запускаться каждый час в 5 минут.

Остановить:
```bash
launchctl unload ~/Library/LaunchAgents/local.forex-alerts.plist
```

### Вариант В: облачный сервер (для постоянной работы)

Компьютер при этом держать включённым не нужно. На Windows это и есть самый простой путь.

- **GitHub Actions** — бесплатно, сервер не нужен
- **VPS** (свой сервер) — от $4–6 в месяц

Оба способа по шагам — в [гайде по серверу](SETUP-vps-deployment.md). Но сначала разберись с локальным запуском.

## Шаг 6: Хранение токена безопасно

**⚠️ Никогда не пушь токен в Git!**

- Токен лежит только в файле `.env` с правами `600`. Файл уже в `.gitignore`.
- Не вписывай токен в код, в строку cron и в `~/.zshrc`: такие файлы часто копируют и показывают другим.
- Токен увидел кто-то чужой? Напиши @BotFather команду `/revoke` — старый токен перестанет работать, и ты получишь новый.

## Шаг 7: Расширение функциональности

Можно расширить бота:

### Несколько пар
```bash
for pair in EURUSD GBPUSD USDJPY; do
  .venv/bin/python advanced/telegram_alerts.py --symbol $pair
done
```

### Команды бота (двусторонняя связь)
Сделать так, чтобы ты мог писать боту:
- `/status` → текущий открытый сигнал
- `/stats` → статистика последних сигналов
- `/disable EURUSD` → выключить пару

Это требует библиотеки `python-telegram-bot`:
```bash
.venv/bin/pip install python-telegram-bot
```

### Группа сигналов с друзьями
1. Создай группу в Telegram
2. Добавь твоего бота в группу
3. Сделай бота **админом** в настройках группы (раздел «Администраторы»)
4. Получи group chat_id (тоже через `/getUpdates`, в JSON будет отрицательный ID)
5. Используй этот ID как `TELEGRAM_CHAT_ID`

## Шаг 8: Что делать с сигналами

Бот шлёт сигнал — **это не команда** торговать. Это **уведомление**, что наш скрипт нашёл сетап.

Перед открытием сделки:
1. ✅ Открой MT5 → проверь, действительно ли есть сетап (бот может ошибаться)
2. ✅ Пройди по [printable чек-листу](../extras/checklist-printable.md)
3. ✅ Запусти [position_calculator.py](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/tools/position_calculator.py)
4. ✅ Запиши планируемые параметры в журнал ДО открытия
5. ✅ Открой сделку с SL и TP

**Никогда не открывай сделку сразу по сигналу без проверки.**

## Шаг 9: Канал с карточкой дня

Каждое утро сайт может сам присылать в канал одну карточку с термином, на узбекском.
Отправляет её GitHub Actions, свой компьютер и сервер не нужны.

1. Создай **публичный** канал в Telegram. Его адрес выглядит как `@my_channel`.
2. Добавь бота из шага 1 в **администраторы** канала и разреши ему публиковать сообщения.
3. В своём репозитории на GitHub открой **Settings → Secrets and variables → Actions** и
   создай два секрета: `TELEGRAM_BOT_TOKEN` (токен бота) и `TELEGRAM_CHAT_ID` (адрес
   канала вместе с `@`). Токен живёт только здесь: в код, в `mkdocs.yml` и в чат его не
   вставляй.
4. Проверь: вкладка **Actions → Daily card → Run workflow**. Карточка должна прийти в канал.
5. В `mkdocs.yml` впиши адрес канала в строку `telegram_channel: "@my_channel"`. После
   выкладки значок в подвале сайта поведёт в канал, а не в GitHub Discussions.

Про `@адрес` вместо номера чата — в [документации Bot API](https://core.telegram.org/bots/api#sendmessage).

## Шаг 10: Мини-приложение в боте

[Мини-приложение](../tools/mini-app.md) — это страница сайта, которая открывается прямо в
Telegram: расчёт лота и короткая проверка перед сделкой. Ни сервер, ни токен здесь не нужны,
всё настраивается в переписке с **@BotFather**.

1. Напиши @BotFather `/setmenubutton` и выбери бота. То же место в меню: `/mybots` → бот →
   **Bot Settings → Menu Button**.
2. Отправь адрес страницы на нужном языке:

    | Язык | Адрес |
    |---|---|
    | Узбекский | `https://mukhammadamir-akbarov.github.io/forex-toolkit/uz/tools/mini-app/` |
    | Русский | `https://mukhammadamir-akbarov.github.io/forex-toolkit/tools/mini-app/` |
    | Английский | `https://mukhammadamir-akbarov.github.io/forex-toolkit/en/tools/mini-app/` |

3. Отправь надпись для кнопки, например `Lot`.
4. Открой чат с ботом на телефоне: кнопка стоит рядом с полем сообщения. Нажми её и
   проверь, что тема совпадает с темой Telegram, а кнопка «Закрыть» работает.
5. По желанию включи кнопку запуска в профиле бота: `/mybots` → бот → **Bot Settings →
   Configure Mini App → Enable Mini App**, адрес тот же. После этого работает ссылка
   `https://t.me/имя_бота?startapp`: её можно закрепить в канале.

Названия пунктов сверены с [документацией Telegram](https://core.telegram.org/bots/webapps).

!!! note "Что страница знает о человеке"
    Ничего. Telegram передаёт мини-приложениям имя и номер пользователя (`initData`), но
    страница их не читает и никуда не отправляет. Числа лежат в памяти Telegram на телефоне
    и в браузер не переходят.

## Troubleshooting

### Бот не отвечает на /start
- Это нормально: скрипт только отправляет сообщения и на команды не отвечает

### Сообщения не приходят
- Напиши боту `/start`: пока ты не начал диалог, бот не может тебе писать
- Проверь токен и chat_id — должен быть **твой** ID, не username
- Запусти с `--dry-run` — увидишь, генерируются ли сигналы вообще

### yfinance падает
- yfinance иногда блокирует частые запросы → жди 10 минут
- Возможно, нет интернета

### Сигналы кажутся «не свежими»
- yfinance отдаёт котировки с задержкой 15-30 минут
- Для торговли в реальном времени нужен API брокера или платный data feed

---

## Финальное напоминание

🚨 **Telegram-бот — это просто уведомления.** Никаких автоматических ордеров. Ты сам принимаешь решение по каждой сделке. Бот ускоряет процесс **обнаружения** сетапов, но не заменяет твой анализ и дисциплину.

---

[← К главному гайду](../forex-guide.md)
