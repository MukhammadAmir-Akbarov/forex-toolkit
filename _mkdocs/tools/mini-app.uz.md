---
template: mini-app.html
widgets: [mini-app, _pip-math, position]
---

# Lot va savdodan oldingi tekshiruv

<div id="mini-app" class="fx-no-translit">

<div class="pos-calc-widget">
  <form class="pos-calc-form" id="ma-form" onsubmit="return false">
    <label>
      Hisob turi
      <select id="pc-account" autocomplete="off">
        <option value="standard">Oddiy (dollar)</option>
        <option value="cent">Sent hisobi (sent)</option>
      </select>
    </label>
    <label>
      <span id="pc-balance-label">Hisob balansi (USD)</span>
      <input type="number" id="pc-balance" value="1000" min="1" step="any" required autocomplete="off">
      <span class="pc-meta" id="pc-balance-usd"></span>
    </label>
    <label>
      Savdoga xavf (%)
      <input type="number" id="pc-risk" value="0.5" min="0.01" max="10" step="any" required autocomplete="off">
      <span class="pc-meta">Yangi boshlovchiga 0.5%, ko'pi bilan 1%.</span>
    </label>
    <label>
      Valyuta jufti
      <select id="pc-pair" autocomplete="off">
        <option value="EURUSD">EUR / USD</option>
        <option value="XAUUSD">XAU / USD (oltin)</option>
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
      Stop-loss (pips)
      <input type="number" id="pc-stop" value="25" min="1" step="any" required autocomplete="off">
    </label>
    <div id="pc-price-stop" class="fx-price-stop pc-row-wide"></div>
    <details class="pc-row-wide">
      <summary>So'm kursi va juftlikning aniq kursi</summary>
      <label>
        USD→UZS kursi (so'm, ixtiyoriy)
        <input type="number" id="pc-uzs" value="12600" min="0" step="any" autocomplete="off">
      </label>
      <label class="pc-checkbox">
        <input type="checkbox" id="pc-live" autocomplete="off">
        <span>Juftlik kursini internetdan olish (Frankfurter / ECB): USDJPY, USDCHF, USDCAD va kross-juftliklar uchun aniqroq</span>
      </label>
    </details>
    <button type="button" id="pc-calc-btn" class="pc-row-wide">Hisoblash</button>
  </form>
  <div id="pc-result" style="display: none;">
    <div class="pc-headline" id="pc-headline">— lot</div>
    <div class="pc-result-row"><span>Real xavf</span><span id="pc-out-actual">—</span></div>
    <div class="pc-result-row" id="pc-out-uzs-row"><span>Xavf so'mda</span><span id="pc-out-uzs">—</span></div>
    <div class="pc-warnings" id="pc-warnings"></div>
    <details>
      <summary>To'liq hisob</summary>
      <div class="pc-result-row"><span>Balans</span><span id="pc-out-balance">—</span></div>
      <div class="pc-result-row"><span>Rejalashtirilgan xavf</span><span id="pc-out-risk-plan">—</span></div>
      <div class="pc-result-row"><span>Stop-loss</span><span id="pc-out-stop">—</span></div>
      <div class="pc-result-row"><span>Juftlik</span><span id="pc-out-pair">—</span></div>
      <div class="pc-result-row"><span>Pip qiymati</span><span id="pc-out-pip">—</span></div>
      <div class="pc-result-row"><span>Hajm (aniq)</span><span id="pc-out-lots-exact">—</span></div>
      <div class="pc-result-row"><span>Hajm (yaxlitlangan)</span><span id="pc-out-lots-rounded">—</span></div>
    </details>
  </div>
</div>

<h2>Savdodan oldin</h2>

<div class="fx-tool">
  <div id="ma-checks" class="fx-checks">
    <label><input type="checkbox" autocomplete="off"> <span>Kirish kayfiyatimga emas, savdo rejamga mos.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Stop kirishdan oldin ma'lum, uni uzoqqa surmayman.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Maqsadgacha masofa stopgacha bo'lgan masofadan kamida 1.5 baravar, yaxshisi 2 baravar uzoq.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Kirishdan 30 daqiqa oldin ham, 30 daqiqa keyin ham muhim yangilik yo'q.</span></label>
    <label><input type="checkbox" autocomplete="off"> <span>Xotirjamman, zararni qaytarishga urinmayapman va butun xavf summasini yo'qotishga tayyorman.</span></label>
  </div>
  <div id="ma-verdict" class="fx-result" role="status"></div>
  <div id="ma-close" hidden><button type="button">Yopish</button></div>
</div>

</div>

Balansingiz $100–300 bo'lsa, sent hisobini tanlang: oddiy hisobda eng kichik lot ham
ko'pincha 0.5% xavfdan oshib ketadi. Demoda 50+ savdo to'plamaguningizcha faqat demoda savdo qiling.

**Saytda batafsil:** [pozitsiya kalkulyatori](position-calculator.md) ·
[limitlar va jurnal bilan «Savdodan oldingi ekran»](trade-desk.md) · [darslik](../index.md)

Lot qurilmangizning o'zida hisoblanadi: sayt na raqamlaringizni, na Telegramdagi ismingizni
oladi. Maydonlarni sahifa ochilgan dastur eslab qoladi: ular Telegramdan brauzerga o'tmaydi.
Bu o'quv hisobi, moliyaviy maslahat emas.
