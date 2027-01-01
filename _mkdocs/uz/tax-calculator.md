---
verified: 2027-01-01
widgets: [_ics, tax]
---

# 🧾 Калькулятор налога (Узбекистан)

!!! abstract "Зачем это нужно"
    Доход от торговли у зарубежного брокера резидент Узбекистана **декларирует сам**.
    Этот калькулятор прикидывает, **сколько НДФЛ** придётся заплатить с годовой прибыли
    и сколько это в сумах — чтобы не было сюрпризов в апреле.

!!! danger "Это не налоговая консультация"
    Расчёт **упрощённый и образовательный**. Ставки и порядок декларирования меняются —
    проверяй актуальное на [soliq.uz](https://soliq.uz) и в личном кабинете
    [my.soliq.uz](https://my.soliq.uz), при больших суммах — у бухгалтера.
    Ставка НДФЛ 12% — проверено 2027-01-01.

## Формула

```
Чистый результат ($) =  Годовая прибыль − Годовой убыток
Налог ($)            =  Чистый результат × 12%   (только если результат > 0)
В сумах              =  Сумма ($) × Курс USD→UZS
```

---

<div class="tax-widget" id="tax-widget">

<style>
.tax-widget {
  background: var(--md-code-bg-color);
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 12px;
  padding: 1.5rem;
  margin: 1.5rem 0;
}
.tax-form {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem 1.2rem;
}
@media (max-width: 600px) {
  .tax-form { grid-template-columns: 1fr; }
}
.tax-form label {
  display: flex;
  flex-direction: column;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--md-default-fg-color);
}
.tax-form input[type=number] {
  margin-top: 0.3rem;
  padding: 0.55rem 0.7rem;
  font-size: 1rem;
  border: 1px solid var(--md-default-fg-color--lighter);
  border-radius: 6px;
  background: var(--md-default-bg-color);
  color: var(--md-default-fg-color);
  font-family: inherit;
}
.tax-form input:focus {
  outline: 2px solid var(--md-primary-fg-color);
  outline-offset: -1px;
}
.tax-form .tax-row-wide { grid-column: 1 / -1; }
.tax-form button {
  padding: 0.75rem 1rem;
  font-size: 1rem;
  font-weight: 600;
  background: var(--md-primary-fg-color);
  color: var(--md-primary-bg-color);
  border: none;
  border-radius: 6px;
  cursor: pointer;
}
.tax-form button:hover { filter: brightness(1.1); }
.tax-meta { font-size: 0.78rem; color: var(--md-default-fg-color--light); margin-top: 0.4rem; }
#tax-result {
  margin-top: 1.5rem;
  padding: 1.2rem;
  background: var(--md-default-bg-color);
  border-radius: 8px;
  border-left: 4px solid var(--md-primary-fg-color);
}
#tax-result.ok { border-left-color: #22c55e; }
.tax-result-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.5rem 1.5rem;
  margin-bottom: 0.7rem;
}
@media (max-width: 600px) {
  .tax-result-grid { grid-template-columns: 1fr; }
}
.tax-result-row {
  display: flex;
  justify-content: space-between;
  font-size: 0.92rem;
  padding: 0.2rem 0;
  border-bottom: 1px dashed var(--md-default-fg-color--lightest);
}
.tax-result-row span:first-child { color: var(--md-default-fg-color--light); }
.tax-result-row span:last-child { font-weight: 600; font-family: var(--md-code-font-family); }
.tax-headline {
  font-size: 2.2rem;
  font-weight: 700;
  color: var(--md-primary-fg-color);
  text-align: center;
  margin: 0.5rem 0 0.2rem;
  font-family: var(--md-code-font-family);
}
.tax-subhead { text-align: center; font-size: 0.85rem; color: var(--md-default-fg-color--light); margin-bottom: 1rem; }
.tax-warnings { margin-top: 0.8rem; font-size: 0.88rem; }
.tax-warnings .tax-note {
  padding: 0.5rem 0.75rem;
  margin-top: 0.4rem;
  border-radius: 6px;
  background: rgba(59, 130, 246, 0.1);
  border-left: 3px solid #3b82f6;
}
.tax-warnings .tax-ok {
  background: rgba(34, 197, 94, 0.1);
  border-left: 3px solid #22c55e;
}
.tax-warnings .tax-danger {
  background: rgba(220, 38, 38, 0.1);
  border-left: 3px solid #dc2626;
}
</style>

<form class="tax-form" onsubmit="return false">
  <label>
    Годовая прибыль (USD)
    <input type="number" id="tax-profit" value="5000" min="0" step="any" autocomplete="off">
    <span class="tax-meta">Сумма всех прибыльных сделок за год.</span>
  </label>
  <label>
    Годовой убыток (USD)
    <input type="number" id="tax-loss" value="1000" min="0" step="any" autocomplete="off">
    <span class="tax-meta">Сумма всех убыточных сделок за год (как положительное число).</span>
  </label>
  <label>
    Курс USD → UZS
    <input type="number" id="tax-rate" value="12500" min="1000" max="99000" step="any" autocomplete="off">
    <span class="tax-meta">Проверь актуальный курс на <a href="https://cbu.uz" target="_blank" rel="noopener">cbu.uz</a>.</span>
  </label>
  <button type="button" id="tax-calc-btn" class="tax-row-wide">Рассчитать</button>
</form>

<div id="tax-result" style="display: none;">
  <div class="tax-headline" id="tax-headline">—</div>
  <div class="tax-subhead" id="tax-subhead">налог к уплате</div>
  <div class="tax-result-grid">
    <div class="tax-result-row"><span>Чистый результат</span><span id="tax-out-net">—</span></div>
    <div class="tax-result-row"><span>Чистый результат (сум)</span><span id="tax-out-net-uzs">—</span></div>
    <div class="tax-result-row"><span>Ставка НДФЛ</span><span id="tax-out-rate">12%</span></div>
    <div class="tax-result-row"><span>Налог к уплате</span><span id="tax-out-tax">—</span></div>
    <div class="tax-result-row"><span>Налог (сум)</span><span id="tax-out-tax-uzs">—</span></div>
    <div class="tax-result-row"><span>После налога</span><span id="tax-out-after">—</span></div>
    <div class="tax-result-row"><span>После налога (сум)</span><span id="tax-out-after-uzs">—</span></div>
  </div>
  <div class="tax-warnings" id="tax-warnings"></div>
</div>


</div>

---

## Что декларировать

- **Кто:** налоговый резидент Узбекистана (живёшь в стране 183+ дней в году).
- **Что:** чистый годовой доход от торговли у зарубежного брокера (прибыли − убытки за календарный год).
- **Сколько:** НДФЛ **12%** от чистой прибыли — и за 2026, и за 2027 год.
- **Когда:** декларация — **до 1 апреля** года, следующего за отчётным, налог — **до 1 июня**. За 2026 год это 1 апреля и 1 июня 2027 года.
- **Где:** личный кабинет [my.soliq.uz](https://my.soliq.uz) или отделение налоговой.

Чтобы не держать сроки в голове, добавь их в календарь телефона. Напоминание придёт за две недели и накануне.

<div class="fx-tool-actions">
  <button type="button" class="calc-button" data-ics="declaration">📅 Подать декларацию</button>
  <button type="button" class="calc-button" data-ics="payment">📅 Заплатить налог</button>
</div>

Источники: [Налоговый кодекс](https://lex.uz/docs/4674893), ст. 381 (ставка), 393 (доходы из-за рубежа), 397 (срок подачи), 398 (срок уплаты),
и [Налоговый комитет о декларации за 2025 год](https://gov.uz/ru/soliq/news/view/144996).

## Что изменилось в 2027 году

Для дохода от зарубежного брокера главное осталось прежним: **12%**, подача до 1 апреля, уплата до 1 июня.

- **Возврат переплаты быстрее:** 10 рабочих дней вместо 15. Это закон ЗРУ-1216 от 29 декабря 2026 года ([UzDaily](https://www.uzdaily.uz/ru/mirziioev-utverdil-izmeneniia-v-nalogovom-zakonodatelstve-na-2027-god/), [Zamon.uz](https://zamon.uz/ru/2026/12/31/dlya-fizicheskih-lic-menyaetsya-nalogovyj-rezhim-nekotorye-dohody-osvobozhdayutsya-ot-nalogooblozheniya)).
- **Сверка до проверки:** налоговая автоматически анализирует отчётность и при расхождении присылает уведомление в личный кабинет. Ответь на него или подай уточнённую декларацию.
- **Навои и Чирчик:** кто прописан там постоянно, за 2026 и 2027 годы декларирует все доходы и расходы, срок тот же — 1 апреля ([постановление Кабмина № 574 от 19.10.2026](https://lex.uz/ru/docs/8545680)). Обычный налог с дохода у зарубежного брокера это не отменяет.

!!! info "Чего мы не смогли подтвердить"
    Текста ЗРУ-1216 на lex.uz на 1 января 2027 года мы не нашли и опираемся на сообщения прессы. Не нашли и отдельного
    разъяснения, как вычитать убыточные сделки у зарубежного форекс-брокера. Калькулятор считает чистый итог за год;
    перед подачей уточни в налоговой: [1198](tel:1198).

## Что хранить (минимум 3 года)

Три года после конца налогового года — срок, за который налоговая может проверить декларацию ([Налоговый кодекс](https://lex.uz/docs/4674893), ст. 88).

- 📄 Годовой отчёт брокера (statement) о прибылях/убытках.
- 📄 Подтверждения ввода и вывода средств.
- 📄 Выписки с карты о зачислении сумов.

## Когда нужен бухгалтер

- Есть несколько брокеров, валют или видов зарубежного дохода.
- Непонятно, какие расходы и убытки можно учитывать в твоей ситуации.
- Не уверен в заполнении или получил **запрос от налоговой**.

## Пример

Прибыль за год **$5 000**, убыток **$1 000**, курс **12 500**:

- Чистый результат: **$4 000** (50 000 000 сум)
- НДФЛ 12%: **$480** (6 000 000 сум)
- После налога: **$3 520** (44 000 000 сум)

!!! warning "Образовательный материал, не финансовый и не налоговый совет"
    Точные ставки и правила — на [soliq.uz](https://soliq.uz). Исходник расчёта:
    [tax-calculator.py](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/uz/tax-calculator.py).

---

[← Брокеры для УЗ](brokers-uz.md) · [Вывод денег →](withdrawal-guide.md)
