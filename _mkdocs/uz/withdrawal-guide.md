---
verified: 2026-11-01
widgets: [chapter-quiz]
---

# Гид по выводу денег от брокера в Узбекистан

> ⚠️ Информация общая, на момент составления (комиссии — 2026-11-01, налоги и реестр криптобирж — 2027-01-01). Конкретные комиссии, сроки и **правовой статус** меняются — уточняй перед операцией.

!!! danger "Важно: P2P-обмен крипты в Узбекистане вне закона"
    С **26 мая 2025** Binance отключил P2P для резидентов Узбекистана, а Национальное
    агентство перспективных проектов (**НАПП**) разъяснило: операции через P2P-площадки
    и любая деятельность с криптоактивами **вне лицензированных провайдеров — незаконны**
    и влекут ответственность (введена в том числе уголовная за незаконный оборот
    криптоактивов).

    **Легально менять USDT на сумы можно только** через лицензированных НАПП провайдеров:
    Binance — через партнёра **CoinPay** ([coinpay.uz](https://coinpay.uz)),
    **кошелёк в Telegram**, а также биржи **Asterium** и **T-FIRM** (лицензия с 16 декабря
    2026) и лицензированные крипто-магазины. Биржа **UzNEX (Kobea) лишилась лицензии 25 мая 2026**,
    а четырём крипто-магазинам осенью лицензии приостановили — перед обменом открой [реестр НАПП](https://napp.uz/ru/pages/erlsp).
    Операции с криптоактивами до 1 января 2029 года не облагаются налогом
    ([ПП-3832, п. 2](https://lex.uz/docs/3806048), проверено в январе 2027).
    **Прибыль от форекса это не освобождает**: ты заработал её у брокера, а не на крипте.
    Вывод через USDT этого не меняет — прибыль нужно декларировать.

    Если не хочешь связываться с криптой — используй банковские каналы ниже
    (SWIFT / Visa-Mastercard / Wise): они легальны и проще по отчётности.

    Источники: [spot.uz](https://www.spot.uz/ru/2025/05/28/blocked-p2p/),
    [gazeta.uz](https://www.gazeta.uz/en/2025/01/17/binance/),
    [podrobno.uz](https://podrobno.uz/cat/obchestvo/binance-mozhno-p2p-nelzya-napp-razyasnilo-poryadok-operatsiy-s-kripto-aktivami-dlya-grazhdan-uzbekis/),
    [napp.uz](https://napp.uz).

---

## Калькулятор комиссии вывода

!!! info "Образовательный материал, не финансовый совет"
    Расчёт ориентировочный: комиссии могут меняться в любой момент. Всегда проверяй актуальные условия на сайте брокера и платёжной системы перед реальным переводом.

<style>
.wd-calc-select {
  flex: 1 1 200px;
  padding: 0.45rem 0.7rem;
  font-size: 1rem;
  border: 1px solid var(--md-default-fg-color--lighter);
  border-radius: 6px;
  background: var(--md-default-bg-color);
  color: var(--md-default-fg-color);
  font-family: inherit;
}
.wd-calc-select:focus {
  outline: 2px solid var(--md-primary-fg-color);
  outline-offset: -1px;
}
.wd-best-row {
  margin-top: 0.9rem;
  padding: 0.65rem 0.9rem;
  border-radius: 6px;
  background: rgba(34, 197, 94, 0.1);
  border-left: 3px solid #22c55e;
  font-size: 0.92rem;
}
.wd-rate-hint {
  font-size: 0.78rem;
  color: var(--md-default-fg-color--light);
  margin-top: 0.25rem;
}
</style>

<div class="calc-widget">

<div class="calc-row">
  <label>Сумма вывода (USD)</label>
  <input type="number" id="wd-amount" min="1" max="100000" step="1" value="500">
  <span>USD</span>
</div>

<div class="calc-row">
  <label>Метод вывода</label>
  <select id="wd-method" class="wd-calc-select">
    <option value="usdt">💰 USDT TRC-20</option>
    <option value="visa">💳 Visa / Mastercard (USD)</option>
    <option value="swift">🏦 SWIFT в банк Узбекистана</option>
    <option value="wise">📲 Wise</option>
    <option value="skrill">💵 Skrill / Neteller</option>
  </select>
</div>

<div class="calc-row">
  <label>Курс USD → UZS</label>
  <input type="number" id="wd-rate" min="1000" max="99000" step="100" value="12600">
  <span>сум</span>
</div>
<div class="wd-rate-hint" style="margin-left:0; padding: 0 0 0.5rem 0;">
  Курс примерный — проверь сам на <a href="https://cbu.uz" target="_blank" rel="noopener">cbu.uz</a> или у своего банка
</div>

<button class="calc-button" onclick="calcWithdrawal()">Рассчитать</button>

<div id="wd-result" class="calc-result"></div>

</div>

<script>
(function() {
  var METHODS = {
    usdt: {
      label: 'USDT → лицензированная биржа (CoinPay)',
      feeFixed: 4,
      feePct: 0,
      exchangeSpread: 0.02,
      speed: '15–60 мин',
      note: 'Комиссия брокера ~$3 + сеть TRC-20 ~$1. Продажа USDT за сумы — только через лицензированного НАПП провайдера (CoinPay/Asterium, реестр napp.uz), спред ~2%. P2P для резидентов УЗ закрыт и вне закона.'
    },
    visa: {
      label: 'Visa / Mastercard',
      feeFixed: 0,
      feePct: 0.02,
      exchangeSpread: 0,
      speed: '1–5 дней',
      note: 'Комиссия 1–3% от суммы. Взята середина 2%.'
    },
    swift: {
      label: 'SWIFT в банк Узбекистана',
      feeFixed: 52,
      feePct: 0,
      exchangeSpread: 0,
      speed: '3–7 рабочих дней',
      note: 'Фиксированная сумма: брокер $0–30 + банк-посредник $15–25 + твой банк $0–20, вместе обычно $30–75. Взята середина $52.'
    },
    wise: {
      label: 'Wise',
      feeFixed: 3,
      feePct: 0.0075,
      exchangeSpread: 0,
      speed: '1–3 дня',
      note: 'Фиксированная ~$3 + 0.5–1% за конвертацию. Взята середина 0.75%.'
    },
    skrill: {
      label: 'Skrill / Neteller',
      feeFixed: 0,
      feePct: 0.025,
      exchangeSpread: 0,
      speed: '1–2 дня',
      note: 'Комиссия 2–3% от суммы. Взята середина 2.5%.'
    }
  };

  function calcFee(amount, methodKey) {
    var m = METHODS[methodKey];
    var fee = m.feeFixed + amount * m.feePct + amount * m.exchangeSpread;
    return fee;
  }

  function findCheapest(amount) {
    var best = null;
    var bestFee = Infinity;
    Object.keys(METHODS).forEach(function(key) {
      var fee = calcFee(amount, key);
      if (fee < bestFee) {
        bestFee = fee;
        best = key;
      }
    });
    return { key: best, fee: bestFee };
  }

  function fmt(n) {
    return n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  }

  function fmtUZS(n) {
    return Math.round(n).toLocaleString('ru-RU');
  }

  window.calcWithdrawal = function() {
    var amount = parseFloat(document.getElementById('wd-amount').value);
    var methodKey = document.getElementById('wd-method').value;
    var rate = parseFloat(document.getElementById('wd-rate').value);
    var resultEl = document.getElementById('wd-result');

    if (!amount || amount <= 0) {
      resultEl.innerHTML = '<div class="calc-warn"><h4>Укажи сумму вывода</h4></div>';
      return;
    }
    if (!rate || rate < 1000) {
      resultEl.innerHTML = '<div class="calc-warn"><h4>Укажи курс USD → UZS</h4></div>';
      return;
    }

    var m = METHODS[methodKey];
    var fee = calcFee(amount, methodKey);
    var net = Math.max(0, amount - fee);
    var netUZS = net * rate;
    var feePct = (fee / amount) * 100;

    var statusClass = feePct <= 2 ? 'calc-ok' : feePct <= 4 ? 'calc-warn' : 'calc-error';
    var statusLabel = feePct <= 2 ? 'Низкие комиссии' : feePct <= 4 ? 'Средние комиссии' : 'Высокие комиссии';

    var cheapest = findCheapest(amount);
    var cheapestLabel = METHODS[cheapest.key].label;
    var isCheapestSelected = cheapest.key === methodKey;

    var cheapestHtml;
    if (isCheapestSelected) {
      cheapestHtml = '<div class="wd-best-row">Самый дешёвый метод для <strong>$' + fmt(amount) + '</strong> — это <strong>' + cheapestLabel + '</strong> (уже выбран). Комиссия ~$' + fmt(cheapest.fee) + '.</div>';
    } else {
      cheapestHtml = '<div class="wd-best-row">Самый дешёвый метод для <strong>$' + fmt(amount) + '</strong> — <strong>' + cheapestLabel + '</strong> (~$' + fmt(cheapest.fee) + ' комиссии). Ты выбрал другой вариант — он обходится дороже на $' + fmt(fee - cheapest.fee) + '.</div>';
    }

    var html = '<div class="' + statusClass + '">'
      + '<h4>' + statusLabel + ' — ' + m.label + '</h4>'
      + '<table class="calc-table">'
      + '<tr><td><strong>Сумма вывода</strong></td><td>$' + fmt(amount) + '</td></tr>'
      + '<tr><td><strong>Ориентировочная комиссия</strong></td><td>−$' + fmt(fee) + ' (' + feePct.toFixed(1) + '%)</td></tr>'
      + '<tr><td><strong>Получишь на руки (USD)</strong></td><td><strong>$' + fmt(net) + '</strong></td></tr>'
      + '<tr><td><strong>Примерно в сумах</strong></td><td><strong>' + fmtUZS(netUZS) + ' сум</strong></td></tr>'
      + '<tr><td><strong>Скорость</strong></td><td>' + m.speed + '</td></tr>'
      + '</table>'
      + '<p style="margin:0.7rem 0 0; font-size:0.85rem; color:var(--md-default-fg-color--light);">Примечание: ' + m.note + '</p>'
      + '</div>'
      + cheapestHtml;

    resultEl.innerHTML = html;
  };

  document.addEventListener('DOMContentLoaded', function() {
    // Журнал знает прибыль за год и присылает её сюда: показанная там сумма
    // не равна тому, что придёт на карту, а раньше это была только сноска.
    var fromJournal = new URLSearchParams(window.location.hash.slice(1)).get('amount');
    var asNumber = parseFloat(fromJournal);
    if (isFinite(asNumber) && asNumber > 0) {
      document.getElementById('wd-amount').value = Math.min(asNumber, 100000).toFixed(0);
    }
    window.calcWithdrawal();
    document.getElementById('wd-amount').addEventListener('input', window.calcWithdrawal);
    document.getElementById('wd-method').addEventListener('change', window.calcWithdrawal);
    document.getElementById('wd-rate').addEventListener('input', window.calcWithdrawal);
  });
})();
</script>

---

## Главное правило

**Выводи одной суммой и держи документы под рукой.** Не дели вывод на части: серия мелких переводов похожа на попытку обойти контроль. Проверить, что брокер вообще платит, лучше заранее — одним пробным выводом $20-30 сразу после пополнения.

---

## Способы вывода — обзор

| Способ | Скорость | Комиссия | Сумма | Сложность | Легальность в УЗ |
|---|---|---|---|---|---|
| 💳 Visa/Mastercard USD | 1-5 дней | 1-3% | до $5k | 🟢 простая | ✅ банковский канал |
| 🏦 SWIFT в УЗС банк | 3-7 дней | $30-75, от суммы не зависит | от ~$2 600 | 🟡 средняя | ✅ банковский канал |
| 📲 Wise | 1-3 дня | 1-2% | до $10k | 🟡 средняя | ✅ банковский канал |
| 💵 Skrill / Neteller | 1-2 дня | 2-3% | до $5k | 🟢 простая | ⚠️ уточняй у банка при вводе в УЗ |
| 💰 USDT → лицензированная биржа | 15-60 мин | ~2% + $4 | без лимита | 🟡 средняя | ✅ только через CoinPay/Asterium |
| ❌ USDT → P2P (Binance и пр.) | — | — | — | — | 🚫 закрыт 26.05.2025, **вне закона** |

---

## Способ 1: USDT через лицензированную биржу (CoinPay/Asterium)

Быстрый крипто-путь, но менять USDT на сумы можно **только** через провайдера,
лицензированного НАПП. P2P на Binance и других зарубежных площадках для резидентов
Узбекистана закрыт и **вне закона** — этот шаг ниже заменён на легальный.

!!! warning "Не используй P2P"
    Раньше этот путь заканчивался «продай USDT на P2P». **Так больше нельзя.**
    Продавай USDT за сумы только на лицензированной площадке (реестр — [napp.uz](https://napp.uz)).
    Если не нужна крипта — банковские каналы (Способ 2–3) легальны и проще для налоговой.

### Шаги

#### 1. У брокера: вывод в USDT
- Личный кабинет → Вывод средств → USDT TRC-20
- Указываешь свой USDT-адрес (получишь из шага 2)
- Брокер обычно списывает 1-5 USD комиссию + сетевая комиссия TRC-20 ≈ $1
- Срок: обычно **15–60 минут**, иногда до 24 часов

#### 2. Лицензированный провайдер (CoinPay / Asterium / кошелёк в Telegram)
- Зарегистрируйся и пройди верификацию (KYC) на лицензированной НАПП площадке.
  Binance работает легально только через партнёра **CoinPay** ([coinpay.uz](https://coinpay.uz)).
  Биржа UzNEX (Kobea) лишилась лицензии в мае 2026 — проверяй реестр [napp.uz](https://napp.uz) перед сделкой.
- В кошельке площадки → Deposit → USDT TRC-20 → скопируй адрес
- Этот адрес отдаёшь брокеру

#### 3. Продажа USDT за сумы — на площадке провайдера (НЕ P2P)
- На лицензированной площадке: продай USDT за UZS → вывод на карту HUMO/UZCARD
- Курс/спред обычно ~1–3% от рынка
- Зачисление на карту — как правило в тот же день
- ✅ Это легальный канал; ❌ вкладка «P2P» у Binance для УЗ недоступна и незаконна

### Стоимость пути USDT → сум

Пример вывод $1 000:
- Брокер → USDT: −$3 комиссия
- TRC-20 сеть: −$1
- Спред лицензированной биржи ~2%: −$20
- **Итого «съедается»: ~$24 (2.4%)**

### Плюсы
- Быстро
- Низкие комиссии

### Минусы
- Нужна верификация на бирже (паспорт + селфи)
- Доступно только через лицензированных провайдеров — обычных P2P-продавцов использовать нельзя
- Налог с прибыли от форекса никуда не исчезает: льгота касается только операций с криптоактивами

---

## Способ 2: SWIFT в банк Узбекистана

### Шаги

1. Открыть **долларовый счёт** в банке: Капиталбанк, Hamkorbank, Asaka, Anorbank, Узпромстройбанк
2. У брокера: Вывод → Bank Wire → ввести SWIFT-реквизиты
3. Срок: **3-7 рабочих дней**, иногда дольше

### Стоимость

- Комиссия брокера: $0-30 (зависит от брокера)
- Комиссия посредника-банка: $15-25
- Комиссия твоего банка: $0-20
- **Итого обычно $30-75** независимо от суммы (фиксированная)

**С какой суммы выгодно.** Минимума для SWIFT нет, но комиссия одна и та же и для $500, и для $5 000. Возьмём $52, как в калькуляторе выше:

| Вывод | SWIFT | Карта, 2% |
|---|---|---|
| $500 | $52 (10.4%) | $10 |
| $1 000 | $52 (5.2%) | $20 |
| $2 600 | $52 (2%) | $52 |
| $5 000 | $52 (1%) | $100 |

До **$2 600** дешевле карта, выше — SWIFT (52 ÷ 0.02 = 2 600). Подставь тарифы своего брокера и банка: граница сдвинется.

### Минусы
- Долго
- Может быть запрос документов от банка (происхождение средств)
- На счёт физлица — иногда задержки

---

## Способ 3: Wise (бывший TransferWise)

### Шаги

1. Регистрируешь Wise-счёт (USD)
2. У брокера: Вывод → Wise (если поддерживается) или SWIFT на Wise
3. На Wise меняешь USD на UZS
4. Wise переводит на твою карту HUMO/UZCARD

### Стоимость
- Wise: 0.5-1% за перевод USD → UZS
- + $2-5 фиксированная комиссия

### Минусы
- Не все брокеры выводят на Wise напрямую
- Лимиты Wise зависят от верификации

---

## ⚠️ Чего НЕ делать

### Не продавай USDT через P2P
- P2P-вкладка Binance для резидентов УЗ закрыта с 26.05.2025
- По разъяснениям НАПП P2P-операции граждан **незаконны** и влекут ответственность
- Это не теория: в августе 2024 года суд в Ташкенте за продажу крипты через «P2P-торговлю»
  на Binance назначил **15 суток ареста** и конфисковал телефон
  ([uznews.uz](https://uznews.uz/ru/news/75752), ст. 155-4 КоАО)
- Меняй крипту на сумы только через лицензированных провайдеров (реестр на [napp.uz](https://napp.uz))

### Не используй обменники в Telegram «без KYC»
- Часто мошенники
- Курс может быть отличным, но риск 100% потери высокий

### Не выводи на «чужие» USDT-кошельки
- Друг, родственник, «менеджер» — нет
- Только на свой кошелёк на бирже

### Не дроби переводы, чтобы банк «не заметил»
- Серия мелких переводов вместо одного сама по себе выглядит подозрительно
- Банк может спросить об источнике денег при любой сумме — это нормально
- Готовь ответ заранее: договор с брокером, отчёт по счёту, подтверждение вывода

---

## Документы для хранения

После каждого вывода сохраняй:

- 📄 **Подтверждение от брокера** (выписка о выводе)
- 📄 **TXID транзакции** USDT (если через крипту)
- 📄 **Чек лицензированного провайдера** об обмене USDT на сумы (если через крипту)
- 📄 **Выписку с карты** с зачислением сумов
- 📄 **Чек ATM** при снятии налички

Храни **минимум 3 года** на случай вопросов от налоговой.

---

## Налоги — кратко

Посчитать сумму: [калькулятор налога](tax-calculator.md).

Основное:
- Декларируется **чистый годовой доход** (прибыли − убытки)
- НДФЛ 12%, в 2027 году ставка не изменилась
- Подача декларации до 1 апреля следующего года, уплата налога — до 1 июня. За 2026 год — 1 апреля и 1 июня 2027
- Платится не от каждой сделки, а **итого за год**
- Способ вывода ничего не меняет: карта, SWIFT или USDT — прибыль от форекса декларируется одинаково
- Льгота [ПП-3832](https://lex.uz/docs/3806048) — только для операций с самими криптоактивами. Отдельного разъяснения про прибыль от форекса, выведенную в USDT, мы не нашли: если сомневаешься, уточни в налоговой — [1198](tel:1198)

Источник: [Налоговый кодекс](https://lex.uz/docs/4674893), ст. 381, 393, 397, 398 (проверено в январе 2027).

---

## Когда стоит подключить бухгалтера

- Доход от трейдинга **> $5 000 / год**
- Есть основная работа с белой зарплатой → нужна правильная общая декларация
- Не уверен в правильности заполнения
- Получил **запрос от налоговой** — обязательно к специалисту

---

## Контакты для проверки (не рекомендация, для справки)

| Где | Что |
|---|---|
| soliq.uz | Официальный сайт Налогового комитета |
| Личный кабинет налогоплательщика | my.soliq.uz |
| Контакт-центр soliq | [1198](tel:1198) |

---


---

<div id="chapter-quiz" data-quiz-key="withdrawal-guide"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Как легально поменять USDT на сумы в Узбекистане?",
    "options": [
      "Через P2P-раздел крупной биржи",
      "Через провайдера из реестра НАПП",
      "Через обменник с хорошими отзывами",
      "Через знакомого с банковской картой"
    ],
    "answer": 1,
    "explain": "P2P для резидентов Узбекистана вне закона; легально — только провайдеры из реестра НАПП (актуальный список на napp.uz)."
  },
  {
    "q": "Если не хочешь связываться с криптой, какие каналы вывода легальны?",
    "options": [
      "SWIFT, карты Visa/Mastercard, Wise",
      "Наличные через знакомых за границей",
      "Перевод на карту другого человека",
      "Никакие: легальна только крипта"
    ],
    "answer": 0,
    "explain": "Банковские каналы (SWIFT, карты, Wise) легальны и проще по отчётности — гид рекомендует их тем, кто не работает с криптой."
  },
  {
    "q": "Ты заработал на форексе и вывел прибыль в USDT через лицензированного провайдера. Что с налогом?",
    "options": [
      "Налога нет: операции с криптой льготные",
      "Налог уже удержал провайдер при выводе",
      "Платить нужно, только если спросит банк",
      "Прибыль декларируется: НДФЛ 12%"
    ],
    "answer": 3,
    "explain": "Льгота касается операций с криптоактивами, а прибыль получена у брокера. Способ вывода не меняет обязанность её задекларировать."
  }
]
</script>

[← К главному гайду](../forex-guide.md)
