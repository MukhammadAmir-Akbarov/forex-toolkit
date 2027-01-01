# VPS Deployment Guide — запуск ботов 24/7

> Чтобы Telegram-бот, MT5 EA или Streamlit работали **постоянно**, нужен сервер. Этот гайд — как настроить **VPS (Virtual Private Server)** недорого.

## Когда нужен VPS

- ✅ Telegram-бот, который должен слать сигналы 24/7
- ✅ MT5 EA, который должен торговать ночью когда ты спишь
- ✅ Streamlit-панель, на которую ты заходишь с любого своего компьютера
- ✅ Cron-задачи (бэктест каждый день, отчёт каждую неделю)

## Когда НЕ нужен

- ❌ Только демо-обучение
- ❌ Торгуешь руками (ноут всегда с тобой)
- ❌ Не готов платить $5–15 каждый месяц (для MT5 на Windows — $16–50)

## Сколько стоит

| Провайдер | Цена | Что подходит |
|---|---|---|
| **Hetzner CX23** | ~€6/мес | Telegram-бот, Streamlit |
| **DigitalOcean Basic** | $6/мес | Любой Python-скрипт |
| **AWS EC2 t4g.small** | ~$15/мес | Производительность |
| **Contabo VPS S** | €5/мес | Бюджетный вариант |
| **Российские провайдеры** | $3-10/мес | Для CIS, но санкции |

Цены примерные и меняются — сверь на сайте провайдера.

**Рекомендую:** Hetzner или DigitalOcean. Простые, надёжные.

---

## Часть 1: Linux VPS для Python-ботов

### Шаг 1: Регистрация и создание VPS

#### Hetzner (пример)

1. https://www.hetzner.com/cloud
2. Регистрация → email подтверждение
3. **Add Server**:
   - Location: **Helsinki** (быстрее для Узбекистана) или **Falkenstein**
   - OS: **Ubuntu 24.04**
   - Type: **CX23** (~€6/мес: 2 vCPU, 4GB RAM, 40GB SSD)
   - Authentication: **Add SSH key** (создай локально, см. ниже)
   - Name: `my-bot-server`
4. Жми **Create** → через 30 сек сервер готов

#### Генерация SSH ключа (на своём компьютере)

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
# Enter, Enter, Enter (пароль необязателен)
cat ~/.ssh/id_ed25519.pub
# Скопируй вывод → вставь в Hetzner при создании сервера
```

### Шаг 2: Подключение к серверу

После создания получишь **IP-адрес**. Дальше в примерах стоит `203.0.113.10` — подставь свой.

```bash
ssh root@203.0.113.10
# первый раз спросит подтверждение, ответь yes
```

### Шаг 3: Базовая настройка сервера

```bash
# Обновить пакеты
apt update && apt upgrade -y

# Установить инструменты
apt install -y python3 python3-pip python3-venv git tmux htop curl

# Создать пользователя (не работать под root!)
adduser trader
usermod -aG sudo trader

# Настроить SSH для нового пользователя
mkdir -p /home/trader/.ssh
cp ~/.ssh/authorized_keys /home/trader/.ssh/
chown -R trader:trader /home/trader/.ssh
chmod 700 /home/trader/.ssh

# Проверь в НОВОМ окне терминала, что вход работает: ssh trader@203.0.113.10
# Только после этого запрещай root-вход:
nano /etc/ssh/sshd_config
# Найди и измени: PermitRootLogin no
systemctl restart ssh

# Файрвол: снаружи открыт только SSH
apt install ufw -y
ufw allow OpenSSH
ufw enable

# Выйти из root
exit
```

С этого момента подключайся как `trader`:
```bash
ssh trader@203.0.113.10
```

### Шаг 4: Деплой бота

```bash
# На VPS
cd ~
git clone https://github.com/MukhammadAmir-Akbarov/forex-toolkit.git
cd forex-toolkit

# Окружение
python3 -m venv .venv
.venv/bin/pip install -e .           # хватит для бота
.venv/bin/pip install -e ".[web]"    # если нужна ещё и панель Streamlit
```

Список библиотек уже записан в `pyproject.toml`, отдельный файл создавать не надо.

### Шаг 5: Запуск Telegram-бота как сервиса

Сначала положи токены в файл, который может прочитать только его владелец:

```bash
cd ~/forex-toolkit
touch .env && chmod 600 .env
nano .env
```

```ini
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

`.env` уже в `.gitignore`, в Git он не попадёт. Не пиши токен прямо в юнит: файлы юнитов может прочитать любой пользователь сервера.

Теперь создай systemd-юнит — описание сервиса. Бот работает от обычного пользователя `trader`, не от root:

```bash
sudo nano /etc/systemd/system/telegram-alerts.service
```

Вставь:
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

И таймер (запуск каждый час):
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

Запуск:
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-alerts.timer
sudo systemctl start telegram-alerts.timer

# Проверка
systemctl status telegram-alerts.timer
journalctl -u telegram-alerts.service -n 50
```

### Шаг 6: Streamlit как сервис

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

⚠️ **У панели нет пароля.** Поэтому она слушает только сам сервер (`127.0.0.1`), и из интернета её не открыть. Заходи через SSH-туннель — набери на **своём компьютере**:

```bash
ssh -N -L 8501:127.0.0.1:8501 trader@203.0.113.10
```

Команда молчит — это нормально: туннель работает, пока открыто окно. Открой в браузере http://localhost:8501, а в конце нажми Ctrl+C.

#### Если нужен вход без SSH: HTTPS и пароль

Понадобится свой домен, направленный на IP сервера. Caddy сам получит сертификат HTTPS и будет спрашивать пароль:

```bash
sudo apt install caddy -y
caddy hash-password    # спросит пароль и покажет его хеш
sudo nano /etc/caddy/Caddyfile
```

```text
panel.example.com {
    basicauth {
        trader СЮДА_ХЕШ
    }
    reverse_proxy 127.0.0.1:8501
}
```

```bash
sudo ufw allow 80,443/tcp
sudo systemctl reload caddy
```

В Caddy 2.8 и новее вместо `basicauth` пишут `basic_auth`. Порт 8501 в файрволе не открывай: через него войдут мимо пароля.

---

## Часть 2: VPS для MT5 (Windows)

⚠️ MT5 — Windows-приложение. Для запуска нужен **Windows VPS**, не Linux.

### Провайдеры с Windows

| Провайдер | Цена | Подходит |
|---|---|---|
| **Forex VPS** (специализированный) | $20-50/мес | Очень близко к серверам брокеров |
| **Vultr Windows** | $16/мес | Универсальный |
| **DigitalOcean (через WINE)** | $6/мес | Только для опытных |

### Forex VPS — главное преимущество

Серверы близко к серверам брокеров → **меньше latency** (задержка). Особенно важно для скальпинга. Многие предлагают:
- Готовая Windows 10
- MT5 / MT4 предустановлены
- 24/7 uptime
- Backup
- $20-30/мес

Примеры:
- **ForexVPS.net**
- **BeeksFX**
- **CNS** (Commercial Network Services)

### Установка MT5 на Windows VPS

1. Подключись через RDP (Remote Desktop, встроен в Windows)
2. Скачай MT5 с сайта брокера
3. Войди в свой счёт
4. Перетащи EA из MQL5/Experts
5. Включи **AutoTrading** в верхней панели
6. **Минимизируй** окно (не закрывай!) — MT5 продолжит работать
7. Отключись от RDP — MT5 работает автономно

### Безопасность Windows VPS

- ✅ Установи антивирус
- ✅ Включи **Windows Firewall**
- ✅ **Не сохраняй** RDP пароли
- ✅ **Отключи Login** для всех других пользователей
- ✅ **Не открывай сайты** на этом сервере — он только для MT5

---

## Часть 3: Backup и мониторинг

### Бэкапы

Конфигурации и журналы важно бэкапить.

#### Cron-бэкап на тот же VPS

```bash
mkdir -p ~/backups

# В crontab -e (без библиотек и без токенов)
0 3 * * * tar -czf ~/backups/forex-$(date +\%Y\%m\%d).tar.gz --exclude=.venv --exclude=.env -C ~ forex-toolkit
```

#### Бэкап в S3 / Backblaze (off-site)

```bash
# Установка rclone
sudo apt install rclone -y
rclone config  # настройка Backblaze B2 / AWS S3

# В cron
0 4 * * * rclone sync ~/forex-toolkit/journal/ remote:forex-backup/journal/
```

### Мониторинг uptime

Бесплатные сервисы, которые **пингуют** твой сервер и шлют алерт, если упал:

- **UptimeRobot** — 50 мониторов бесплатно
- **BetterStack** — премиум
- **HealthChecks.io** — для cron-задач

Настройка UptimeRobot:
1. Регистрация
2. Add monitor → **Ping** (панель снаружи закрыта, проверяем сам сервер)
3. Адрес: IP твоего сервера
4. Interval: 5 минут
5. Alert: email / Telegram

### Логи

Все логи системных сервисов:
```bash
# Последние 100 строк
journalctl -u telegram-alerts.service -n 100

# Live tail (следить в реальном времени)
journalctl -u streamlit-forex.service -f

# За последние 24 часа
journalctl --since "24 hours ago" -u telegram-alerts.service
```

---

## Часть 4: Безопасность

### Главные правила

1. **Никаких паролей в коде.** Токены — в файле `.env` с правами `600`.
2. **SSH только по ключу.** Отключи пароли:
   ```bash
   sudo nano /etc/ssh/sshd_config
   # PasswordAuthentication no
   sudo systemctl restart ssh
   ```
3. **Fail2ban** — блокирует IP после неудачных попыток:
   ```bash
   sudo apt install fail2ban -y
   ```
4. **Регулярные обновления:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
   Или автоматически:
   ```bash
   sudo apt install unattended-upgrades -y
   ```
5. **Не давай root-доступ** никаким скриптам.

### Что НЕ делать

- ❌ Не размещай свои **брокерские пароли** на VPS открыто
- ❌ Не давай **публичный доступ** к своему MT5
- ❌ Не клонируй с GitHub репозиторий с **личными данными** журнала
- ❌ Не используй один сервер для нескольких клиентов / друзей

---

## Часть 5: Экономия

### Как платить меньше

1. **Hetzner**: оплата за час. Выключенный сервер тоже стоит денег — ненужный **удаляй**
2. **DigitalOcean credits** — есть промокоды на $100-200 для новых пользователей
3. **AWS Free Tier** — новым до $200 кредитов на 6 месяцев
4. **Oracle Free Tier** — ARM-сервер бесплатно (2 CPU, 12 GB RAM), но простаивающий могут забрать

### Минимальная конфигурация для Telegram-бота

- 1 vCPU
- 512 MB RAM (хватает)
- 10 GB SSD
- = **$4–6/мес**

Для MT5 нужно больше:
- 2+ vCPU
- 4 GB RAM
- Windows = +$10-20/мес

---

## Часть 6: Альтернативы VPS

### Бесплатные / условно-бесплатные

| Сервис | Что | Ограничения |
|---|---|---|
| **GitHub Actions** | Cron-задачи | Приватный репозиторий — 2000 мин/мес |
| **Railway.app** | Контейнеры | $5/мес кредитов |
| **Render.com** | Сервисы | Задачи по расписанию — от $1/мес |
| **PythonAnywhere** | Python-скрипты | Задачи по расписанию — от $10/мес |
| **Replit** | Любой код | Платно для всегда-онлайн |

### Если только Telegram-бот

Можешь даже не покупать VPS — используй **GitHub Actions**. Сделай свою копию [репозитория](https://github.com/MukhammadAmir-Akbarov/forex-toolkit) кнопкой **Fork**, во вкладке **Actions** разреши запуск и добавь в копию файл `.github/workflows/telegram-alerts.yml`:
```yaml
name: Telegram Alerts
on:
  schedule:
    - cron: '5 * * * *'  # каждый час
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

Токены добавь в **Settings → Secrets and variables → Actions** — готово, бесплатно. В публичном репозитории GitHub выключает расписание после 60 дней без изменений; включить снова можно во вкладке **Actions**.

---

## Чек-лист готовности VPS

```
☐ VPS создан и SSH работает
☐ Не-root пользователь создан
☐ root SSH отключён
☐ Firewall (ufw / Windows Firewall) настроен
☐ Проект склонирован
☐ venv создан, зависимости установлены
☐ .env файл с токенами на месте, права 600 (не в Git!)
☐ Панель слушает 127.0.0.1, порт 8501 в файрволе закрыт
☐ Systemd-сервис настроен и запущен
☐ Логи проверены
☐ UptimeRobot настроен
☐ Бэкап настроен
☐ unattended-upgrades включены
```

**Все ☑ → твой бот работает 24/7 без тебя.**

---

[← К Telegram setup](SETUP-telegram.md) · [← К главному гайду](../forex-guide.md)
