---
template: mini-app.html
widgets: [mini-app, _pip-math, position]
---

# Лот и проверка перед сделкой

<div id="mini-app" class="fx-no-translit">

<div class="pos-calc-widget">
  <form class="pos-calc-form" id="ma-form" onsubmit="return false">
    <label>
      Тип счёта
      <select id="pc-account" autocomplete="off">
        <option value="standard">Обычный (доллары)</option>
        <option value="cent">Центовый (центы)</option>
      </select>
    </label>
    <label>
      <span id="pc-balance-label">Депозит (USD)</span>
      <input type="number" id="pc-balance" value="1000" min="1" step="any" required autocomplete="off">
      <span class="pc-meta" id="pc-balance-usd"></span>
    </label>
    <label>
      Риск на сделку (%)
      <input type="number" id="pc-risk" value="0.5" min="0.01" max="10" step="any" required autocomplete="off">
      <span class="pc-meta">Новичку — 0.5%, потолок — 1%.</span>
    </label>
    <label>
      Валютная пара
      <select id="pc-pair" autocomplete="off">
        <option value="EURUSD">EUR / USD</option>
        <option value="XAUUSD">XAU / USD (золото)</option>
        <option value="GBPUSD">GBP / USD</option>
        <option value="AUDUSD">AUD / USD</option>
        <option value="NZDUSD">NZD / USD</option>
        <option value="USDJPY">USD / JPY</option>
        <option value="USDCHF">USD / CHF</option>
        <option value="USDCAD">USD / CAD</option>
        <option value="EURJPY">EUR / JPY</option>
        <option value="GBPJPY">GBP / JPY</option>
        <option value="EURGBP">EUR / GBP</option>
      </select>
    </label>
    <label class="pc-row-wide">
      Стоп-лосс (пипсов)
      <input type="number" id="pc-stop" value="25" min="1" step="any" required autocomplete="off">
    </label>
    <div id="pc-price-stop" class="fx-price-stop pc-row-wide"></div>
    <details class="pc-row-wide">
      <summary>Курс сума и точный курс пары</summary>
      <label>
        Курс USD→UZS (сум, необязательно)
        <input type="number" id="pc-uzs" value="12600" min="0" step="any" autocomplete="off">
      </label>
      <label class="pc-checkbox">
        <input type="checkbox" id="pc-live" autocomplete="off">
        <span>Взять курс пары из интернета (Frankfurter / ECB): точнее для USDJPY, USDCHF, USDCAD и кросс-пар</span>
      </label>
    </details>
    <button type="button" id="pc-calc-btn" class="pc-row-wide">Рассчитать</button>
  </form>
  <div id="pc-result" style="display: none;">
    <div class="pc-headline" id="pc-headline">— лот</div>
    <div class="pc-result-row"><span>Реальный риск</span><span id="pc-out-actual">—</span></div>
    <div class="pc-result-row" id="pc-out-uzs-row"><span>Риск в сумах</span><span id="pc-out-uzs">—</span></div>
    <div class="pc-warnings" id="pc-warnings"></div>
    <details>
      <summary>Весь расчёт</summary>
      <div class="pc-result-row"><span>Депозит</span><span id="pc-out-balance">—</span></div>
      <div class="pc-result-row"><span>План риска</span><span id="pc-out-risk-plan">—</span></div>
      <div class="pc-result-row"><span>Стоп-лосс</span><span id="pc-out-stop">—</span></div>
      <div class="pc-result-row"><span>Пара</span><span id="pc-out-pair">—</span></div>
      <div class="pc-result-row"><span>Стоимость пипса</span><span id="pc-out-pip">—</span></div>
      <div class="pc-result-row"><span>Размер (точный)</span><span id="pc-out-lots-exact">—</span></div>
      <div class="pc-result-row"><span>Размер (округлён)</span><span id="pc-out-lots-rounded">—</span></div>
    </details>
  </div>
</div>

<h2>Перед сделкой</h2>

<div class="fx-tool">
  <div id="ma-checks" class="fx-checks">
    <label><input type="checkbox" autocomplete="off"> <span>Вход подходит под мой торговый план, а не под настроение.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Стоп известен до входа, и дальше я его не передвину.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>До цели хотя бы в 1.5 раза дальше, чем до стопа, лучше в 2 раза.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Важной новости нет ни за 30 минут до входа, ни в ближайшие 30 минут.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Я спокоен, не отыгрываюсь и готов потерять всю сумму риска.</span></label>
  </div>
  <div id="ma-verdict" class="fx-result" role="status"></div>
  <div id="ma-close" hidden><button type="button">Закрыть</button></div>
</div>

</div>

При депозите $100–300 выбирай центовый счёт: на обычном даже самый маленький лот
часто выходит за 0.5% риска. Пока нет 50+ сделок на демо, открывай их только там.

**Подробнее на сайте:** [калькулятор позиции](position-calculator.md) ·
[«Перед сделкой» с лимитами и журналом](trade-desk.md) · [учебник](../index.md)

Лот считается на твоём устройстве, сайт не получает ни чисел, ни твоего имени в
Telegram. Поля помнит та программа, где открыта страница: из Telegram в браузер они
не переходят. Это учебный расчёт, а не финансовый совет.
