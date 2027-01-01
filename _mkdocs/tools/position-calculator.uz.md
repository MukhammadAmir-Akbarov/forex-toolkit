---
widgets: [_pip-math, position]
---

# 📐 Pozitsiya hajmi kalkulyatori

!!! abstract "Nima uchun bu kerak"
    Pozitsiya hajmi — bozorda **tirik qolish-qolmasligingizning** asosiy omili. Agar har savdoda depozitning 0.5% xavf ostiga qo'ysangiz, ketma-ket 10 marta yo'qotsangiz ham faqat 5% yo'qotasiz. Agar 5% xavf ostiga qo'ysangiz, xuddi shu 10 yo'qotish **hisobning 40 foizini olib ketadi** va uni qaytarish uchun +67% ishlash kerak.

    Bu kalkulyator siz xohlagan miqdorda **aniq** xavf ostiga qo'yishingizni kafolatlaydi — improvizatsiya va his-tuyg'ularsiz.

## Formula

```
Xavf miqdori ($)  =  Depozit × Xavf% / 100
Lotlar            =  Xavf miqdori / (Stop pipsda × Pip qiymati)
Yumalash          ←  pastga 0.01 gacha (broker minimumi) — real xavf
                     hech qachon rejalanganidan ortmaydi
```

---

<div class="pos-calc-widget" id="pos-calc">

<style>
.pos-calc-widget {
  background: var(--md-code-bg-color);
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 12px;
  padding: 1.5rem;
  margin: 1.5rem 0;
}
.pos-calc-form {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem 1.2rem;
}
@media (max-width: 600px) {
  .pos-calc-form { grid-template-columns: 1fr; }
}
.pos-calc-form label {
  display: flex;
  flex-direction: column;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--md-default-fg-color);
}
.pos-calc-form input[type=number],
.pos-calc-form input[type=text],
.pos-calc-form select {
  margin-top: 0.3rem;
  padding: 0.55rem 0.7rem;
  font-size: 1rem;
  border: 1px solid var(--md-default-fg-color--lighter);
  border-radius: 6px;
  background: var(--md-default-bg-color);
  color: var(--md-default-fg-color);
  font-family: inherit;
}
.pos-calc-form input:focus,
.pos-calc-form select:focus {
  outline: 2px solid var(--md-primary-fg-color);
  outline-offset: -1px;
}
.pos-calc-form .pc-row-wide { grid-column: 1 / -1; }
.pos-calc-form .pc-checkbox {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 0.5rem;
  font-weight: 500;
  cursor: pointer;
}
.pos-calc-form .pc-checkbox input { margin: 0; }
#pc-result {
  margin-top: 1.5rem;
  padding: 1.2rem;
  background: var(--md-default-bg-color);
  border-radius: 8px;
  border-left: 4px solid var(--md-primary-fg-color);
}
#pc-result.warn { border-left-color: #f59e0b; }
#pc-result.danger { border-left-color: #dc2626; }
.pc-result-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.5rem 1.5rem;
  margin-bottom: 0.7rem;
}
@media (max-width: 600px) {
  .pc-result-grid { grid-template-columns: 1fr; }
}
.pc-result-row {
  display: flex;
  justify-content: space-between;
  font-size: 0.92rem;
  padding: 0.2rem 0;
  border-bottom: 1px dashed var(--md-default-fg-color--lightest);
}
.pc-result-row span:first-child { color: var(--md-default-fg-color--light); }
.pc-result-row span:last-child { font-weight: 600; font-family: var(--md-code-font-family); }
.pc-headline {
  font-size: 2.2rem;
  font-weight: 700;
  text-align: center;
  margin: 0.5rem 0 1rem;
  font-family: var(--md-code-font-family);
}
#pc-result.warn .pc-headline { color: #d97706; }
#pc-result.danger .pc-headline { color: #dc2626; }
.pc-warnings {
  margin-top: 0.8rem;
  font-size: 0.88rem;
}
.pc-warnings .pc-warn {
  padding: 0.5rem 0.75rem;
  margin-top: 0.4rem;
  border-radius: 6px;
  background: rgba(245, 158, 11, 0.1);
  border-left: 3px solid #f59e0b;
}
.pc-warnings .pc-danger {
  background: rgba(220, 38, 38, 0.1);
  border-left-color: #dc2626;
}
.pc-warnings .pc-info {
  background: rgba(59, 130, 246, 0.1);
  border-left: 3px solid #3b82f6;
}
.pos-calc-form button {
  padding: 0.75rem 1rem;
  font-size: 1rem;
  font-weight: 600;
  background: var(--md-primary-fg-color);
  color: var(--md-primary-bg-color);
  border: none;
  border-radius: 6px;
  cursor: pointer;
}
.pos-calc-form button:hover { filter: brightness(1.1); }
.pc-meta { font-size: 0.78rem; color: var(--md-default-fg-color--light); margin-top: 0.4rem; }
</style>

<form class="pos-calc-form" onsubmit="return false">
  <label>
    Hisob turi
    <select id="pc-account" autocomplete="off">
      <option value="standard">Oddiy (dollar)</option>
      <option value="cent">Sent hisobi (sent)</option>
    </select>
  </label>
  <label>
    <span id="pc-balance-label">Hisob balansi (USD)</span>
    <input type="number" id="pc-balance" value="1000" min="1" step="any" autocomplete="off">
    <span class="pc-meta" id="pc-balance-usd"></span>
  </label>
  <label>
    Savdoga xavf (%)
    <input type="number" id="pc-risk" value="0.5" min="0.01" max="10" step="any" autocomplete="off">
    <span class="pc-meta">Yangi boshlovchiga 0.5% tavsiya etiladi, ko'pi bilan 1%.</span>
  </label>
  <label>
    Valyuta jufti
    <select id="pc-pair">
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
    <input type="number" id="pc-stop" value="25" min="1" step="any" autocomplete="off">
    <span class="pc-meta">Kirish nuqtasidan stopgacha bo'lgan masofa.</span>
  </label>
  <div id="pc-price-stop" class="fx-price-stop pc-row-wide"></div>
  <label>
    USD→UZS kursi (so'm, ixtiyoriy)
    <input type="number" id="pc-uzs" value="12600" min="0" step="any" autocomplete="off">
  </label>
  <label class="pc-checkbox pc-row-wide">
    <input type="checkbox" id="pc-live">
    <span>Jonli kursdan foydalanish (Frankfurter / ECB) — USDJPY, USDCHF, USDCAD va kross-juftliklar uchun aniqroq</span>
  </label>
  <button type="button" id="pc-calc-btn" class="pc-row-wide">Hisoblash</button>
</form>

<div id="pc-result" style="display: none;">
  <div class="pc-headline" id="pc-headline">— lot</div>
  <div class="pc-result-grid">
    <div class="pc-result-row"><span>Balans</span><span id="pc-out-balance">—</span></div>
    <div class="pc-result-row"><span>Rejalashtirilgan xavf</span><span id="pc-out-risk-plan">—</span></div>
    <div class="pc-result-row"><span>Stop-loss</span><span id="pc-out-stop">—</span></div>
    <div class="pc-result-row"><span>Juftlik</span><span id="pc-out-pair">—</span></div>
    <div class="pc-result-row"><span>Pip qiymati</span><span id="pc-out-pip">—</span></div>
    <div class="pc-result-row"><span>Hajm (aniq)</span><span id="pc-out-lots-exact">—</span></div>
    <div class="pc-result-row"><span>Hajm (yaxlitlangan)</span><span id="pc-out-lots-rounded">—</span></div>
    <div class="pc-result-row"><span>Real xavf</span><span id="pc-out-actual">—</span></div>
    <div class="pc-result-row" id="pc-out-uzs-row"><span>Xavf so'mda</span><span id="pc-out-uzs">—</span></div>
  </div>
  <div class="pc-warnings" id="pc-warnings"></div>
</div>


</div>

---

## Qanday foydalanish kerak

1. **Hisob turi** — oddiy yoki [sent hisobi](#sent-hisobi).
2. **Balans** — joriy balans: oddiy hisobda dollarda, sent hisobida sentda, terminal qanday ko'rsatsa, shunday.
3. **Savdoga xavf** — bir savdoda yo'qotishga tayyor bo'lgan balans foizi. Yangi boshlovchi: **0.5%**.
4. **Juftlik** — nima bilan savdo qilyapsiz.
5. **Stop-loss** — kirish nuqtasidan stopgacha bo'lgan masofa, grafik tahlilingizdan (long uchun oxirgi minimumdan past, short uchun oxirgi maksimumdan yuqori). Faqat narxlarni bilsangiz, shu maydon ostidagi qatorni ochib, kirish va stop narxini yozing: pip o'zi hisoblanadi, iyena va oltinda ham.
6. **Jonli kursdan foydalanish** — USDJPY va pip qiymati kursga bog'liq bo'lgan boshqa juftliklar uchun. Bepul ro'yxatdan o'tmasdan ishlovchi API orqali ECB kurslarini oladi.

Terminalda **faqat yaxlitlangan lot qiymatini** kiriting — bu real ochish mumkin bo'lgan miqdor.

---

## Misol

| Parametr | Qiymat |
|---|---|
| Balans | $1 000 |
| Xavf | 0.5% = $5.00 |
| Stop-loss | 25 pips |
| Juftlik | EUR/USD (pip qiymati = $10) |
| **Pozitsiya hajmi** | **0.02 lot** (standartning 1/50) |

Yo'qotish vaqtida: 25 pips × $10/pip × 0.02 lot = **$5** = balansning 0.5%. Aniq.

---

## Sent hisobi

Sent hisobida terminal pulni sentda ko'rsatadi: $100 — bu 10 000 sent (USC). Lot pul hisobida odatda oddiysidan 100 baravar kichik, shuning uchun 1 lotda EUR/USD pipi $10 emas, 10 sent turadi. $100 bilan 0.5% qoidasi faqat shu yerda sig'ishining sababi ham shu:

| $100, xavf 0.5%, stop 25 pips, EUR/USD | Oddiy hisob | Sent hisobi |
|---|---|---|
| Terminaldagi balans | 100 USD | 10 000 USC |
| Rejadagi xavf | $0.50 | 50 sent = $0.50 |
| Kerakli lot | 0.002 — minimumdan kichik | 0.20 |
| Ochsangiz, xavf | $2.50 (2.5%), lot 0.01 | $0.50 (0.5%) |

!!! warning "Bu broker sharti, hamma uchun qoida emas"
    - **Lot hajmi.** Hisob shartlaridan pip qiymatini toping: 1 lotda EUR/USD uchun u 10 sent bo'lishi kerak. Bu 1 000 birlikli lot. Brokeringizda boshqacha bo'lsa, bu hisob-kitob to'g'ri kelmaydi.
    - **Eng kichik lot.** Ko'pincha 0.01, lekin 0.1 ham bo'ladi — hisob shartlariga qarang. Kalkulyator minimumdan kichik son ko'rsatsa, savdoni o'tkazib yuboring.

---

## Eng yaxshi amaliyot

!!! warning "Stopsiz hisoblamang"
    Agar **qayerda** stopingiz ekanini bilmasangiz, pozitsiya hajmini hisoblay olmaysiz. Bu — savdongizni tushunmasligingiz degani. Ochmang.

!!! danger "Qaytarib olish uchun hajmni oshirmang"
    Bu — **tilt**. Yo'qotishdan keyin hajm **o'zgarmaydi** yoki **kamayadi**. Hech qachon oshmaydi.

!!! tip "Stopni o'zgartiring, hajmni emas"
    Ko'proq potensial foyda istasangiz — **take-profit** ni o'zgartiring yoki piramidlash usulidan foydalaning. Pozitsiya hajmi — xavf funksiyasi, ishonchnikidan emas.

---

## Python versiyasi

Bu kalkulyator [`tools/position_calculator.py`](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/tools/position_calculator.py) ning aniq JS portidir. Xuddi shu formula, qiymatlar va ogohlantirishlar. Terminaldan:

```bash
.venv/bin/python tools/position_calculator.py --balance 1000 --risk 0.5 --stop 25 --pair EURUSD
# yoki jonli kurs bilan:
.venv/bin/python tools/position_calculator.py --balance 1000 --risk 0.5 --stop 25 --pair USDJPY --live
```

Sent hisobi uchun `--balance`ga sentni yozing: $100 o'rniga 10000. Shunda lot sent hisobining loti bo'ladi, javobdagi `$` belgili summalar esa — sent.

Qulay bo'lganidan foydalaning. Saytdagi kalkulyator to'liq oflayn ishlaydi (birinchi yuklashdan keyin) va sizning raqamlaringizni hech qayerga yubormaydi — barcha hisoblash brauzerda.
