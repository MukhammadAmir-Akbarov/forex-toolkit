---
widgets: [risk-of-ruin]
---

# 🎲 Barbodlik xavfi (Monte-Karlo)

!!! abstract "Nima uchun bu kerak"
    Daromadlilik kalkulyatori **o'rtacha kutishni** ko'rsatadi. Lekin o'rtacha — bu xayol: bir xil strategiyaga ega ikki treyderning 100 savdodagi natijalari faqat **g'alabalar va mag'lubiyatlar tartibi** tufayli butunlay farq qilishi mumkin.

    Monte-Karlo sizning strategiyangizni **2 000 marta** turli savdo tartiblari bilan ishlatib, **real natijalar diapazonini** ko'rsatadi: eng yaxshidan eng yomongacha. Bu xavfning halol manzarasi.

---

## 🧮 Monte-Karlo simulyatori

<div class="calc-widget">

<div class="calc-row">
  <label>Win Rate (foydali savdolar %)</label>
  <input type="number" id="mc-wr" min="1" max="99" step="1" value="50">
  <span>%</span>
</div>

<div class="calc-row">
  <label>Risk-Reward Ratio (RR)</label>
  <input type="number" id="mc-rr" min="0.1" max="20" step="0.1" value="2.0">
  <span>mas. 2.0 = 1:2</span>
</div>

<div class="calc-row">
  <label>Savdo boshiga xavf (depozit %)</label>
  <input type="number" id="mc-risk" min="0.1" max="20" step="0.1" value="1.0">
  <span>%</span>
</div>

<div class="calc-row">
  <label>Savdolar soni</label>
  <input type="number" id="mc-trades" min="20" max="500" step="10" value="100">
</div>

<button class="calc-button" onclick="runMC()">Simulyatsiya qilish</button>

<div class="mc-progress-bar-wrap" id="mc-pbwrap"><div class="mc-progress-bar" id="mc-pb"></div></div>
<div class="mc-running-msg" id="mc-msg">2 000 yo'l simulyatsiya qilinmoqda...</div>

<div id="mc-result" class="calc-result" style="display:none"></div>

<div class="mc-canvas-wrap" id="mc-canvas-wrap" style="display:none">
  <canvas id="mc-canvas"></canvas>
</div>

<div id="mc-verdict" class="mc-verdict" style="display:none"></div>

</div>

---

## 📖 Natijalarni qanday o'qish kerak

| Ko'rsatkich | Bu nimani anglatadi |
|---|---|
| **Kapital medianasi** | Treyderlarning yarmi bu ko'rsatkichdan yuqori, yarmi — past natija oladi |
| **Eng yomon 5%** | Sizning strategiyangiz bilan har 20-chi treyder shu holatda bo'ladi |
| **1.0x dan past ehtimoli** | Strategiya N ta savdoda qancha tez-tez zarar beradi |
| **Cho'kish ≥ 20%** | Nechta ssenariyda cho'qqidan -20% ko'rasiz |

!!! warning "Nima uchun mediana va o'rtacha farq qiladi"
    Kapitalning multiplikativ o'sishi (geometrik o'sish) tufayli **o'rtacha har doim oshirib ko'rsatiladi**. Misol: 90% holatlarda -10% yo'qotsangiz, 10% holatlarda +100% olsangiz, o'rtacha = +1%, lekin mediana = -10%. **Medianaga qarang** — bu oddiy treyderning haqiqiy tajribasi.

---

## 🧮 Matematika (monte_carlo.py ning aniq nusxasi)

Har bir simulyatsiya `equity = 1.0` dan boshlanadi va har bir savdoda:

```
agar random() < win_rate:
    equity = equity × (1 + risk × rr)   # g'alaba
aks holda:
    equity = equity × (1 - risk)          # mag'lubiyat
```

Maksimal cho'kish (drawdown) cho'qqidan hisoblanadi:
```
peak  = max(peak, equity)
dd    = (peak - equity) / peak
```

Bu `tools/monte_carlo.py` dagi `simulate_one()` funksiyasining aniq tarjimasi.

---

## 💡 Yangi boshlovchi uchun asosiy xulosalar

### 1. Savdo boshiga 2–5% xavf — «o'rtacha» emas

!!! danger "5% xavf — bu tajovuzkor"
    Savdo boshiga 5% xavf va Win Rate 50% / RR 2.0 bilan 100 ta savdoda **median cho'kish** taxminan 28%. Ko'pchilik yangi boshlovchilar buni ko'tarolmay hisobni yopadi. Proflarning standarti — savdo boshiga 0.5–1%.

### 2. Savdolar tartibi muhim

!!! info "Yomon seriya yaxshisi kelishidan oldin halok qiladi"
    Musbat EV bilan ham, agar dastlabki 10–20 savdo yutqizish bo'lsa (bu muntazam sodir bo'ladi), cho'kish qo'rqitib to'xtatishi mumkin. Monte-Karlo bu tarqalish qanchalik keng ekanini ko'rsatadi.

### 3. Foydali strategiya ≠ barqaror o'sish

!!! example "Misol"
    WR = 40%, RR = 2.0, xavf = savdo boshiga 2%, 100 ta savdo:

    - Matematik kutish: savdo boshiga **+0.2R** (foydali strategiya)
    - Lekin ~9% simulyatsiyalar zarar bilan tugaydi
    - Simulyatsiyalarning yarmida cho'kish 18% dan, o'ntadan to'rttasida esa 20% dan oshadi

    Bu **normal** — lekin vahimaga tushmaslik uchun buni oldindan bilishingiz kerak.
    Xavfni 1% ga kamaytirsangiz, 20% dan katta cho'kish atigi ~2% holatda qoladi.

---

## 🔗 Keyingi o'qish uchun

- [WinRate × RR kalkulyatori](winrate-rr-calculator.md) — matematik kutishni tushunish
- [LOT-intizomi](../practice/lot-discipline.md) — nima uchun lot hajmi muhim
- [Xavfsizlik (Move to BE)](../practice/breakeven-protocol.md) — cho'kishlarni kamaytirish
- [Treyding psixologiyasi](../extras/psychology.md) — cho'kishni yengish

---

!!! note "O'quv materiali"
    Ushbu simulyator faqat **o'quv maqsadida** va xavf matematikasini tushunish uchun mo'ljallangan. Bu moliyaviy maslahat emas va natija kafolati ham emas. Haqiqiy savdo har doim kiritilgan mablag'larning to'liq yo'qotilishi xavfini o'z ichiga oladi.
