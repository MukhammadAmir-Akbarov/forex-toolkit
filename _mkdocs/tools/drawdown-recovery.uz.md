---
widgets: [drawdown]
---

# 🩹 Cho'kishdan (drawdown) tiklanish kalkulyatori

!!! abstract "Nega −50% «shunchaki +50% qaytarish» emas"
    Cho'kish (drawdown) — bu depozitning cho'qqisidan pasayishi. Yangi boshlovchilarning asosiy tuzog'i shundaki, foizdagi zarar va foyda **assimetrik**: hisobning yarmini yo'qotgandan keyin nolga qaytish uchun qoldiqni **ikki baravar** oshirish kerak bo'ladi.

    Bu kalkulyator joriy chuqurlik qanday foyda talab qilishini — va «tezda qoplab olish» matematik jihatdan nega erishib bo'lmas ekanini ko'rsatadi.

---

## 🧮 Interaktiv kalkulyator

<div class="calc-widget">

<div class="calc-row">
  <label>Joriy cho'kish (depozit cho'qqisidan %)</label>
  <input type="number" id="dd-input" min="0" max="95" step="1" value="20">
  <span>%</span>
</div>

<button class="calc-button" id="dd-calc-btn">Hisoblash</button>

<div id="dd-result" class="calc-result"></div>

</div>

---

## 📐 Formula (kalkulyatorsiz ham ishlaydi)

Agar depozit `d` foizga tushgan bo'lsa, cho'qqidan `100 − d` qoladi. Boshlang'ich summaga qaytish uchun qoldiqni shuncha oshirish kerak:

```
talab qilinadigan foyda % = d / (100 − d) × 100
```

Misol: 20% cho'kish → 80% qoldi → qoldiqdan `20 / 80 × 100 = +25%` foyda kerak.

---

## 📋 Shpargalka-jadval

| Cho'kish | Depozit qoldig'i | Tiklanish uchun kerak foyda | Cho'kishdan necha baravar ko'p |
|---|---|---|---|
| −5% | 95% | +5.3% | ×1.05 |
| −10% | 90% | +11.1% | ×1.11 |
| −20% | 80% | +25.0% | ×1.25 |
| −30% | 70% | +42.9% | ×1.43 |
| −40% | 60% | +66.7% | ×1.67 |
| −50% | 50% | +100.0% | ×2.00 |

!!! warning "Xavfli zona 30% cho'kishdan boshlanadi"
    −30% dan chuqurroqda talab qilinadigan foyda cho'kishning o'zidan **tezroq** o'sadi va chuqurlikning har bir keyingi foizi tobora qimmatlashadi. Kuchaytirilgan risk bilan «qoplab olish» odatda yanada chuqur chuqurlik bilan tugaydi — hisoblar aynan shunday yo'qotiladi.

---

## 🎯 Bundan qanday xulosa chiqadi

1. **Chuqurlikka tushmaslik — undan chiqishdan arzon.** −10% cho'kish deyarli simmetrik qoplanadi (+11.1%), −50% esa jasorat talab qiladi (+100%).
2. **Savdo boshiga ko'pi bilan 1% risk — chuqur cho'kishdan himoya.** Ketma-ket 10 ta stop 1% riskda depozitning −10% ini beradi (tiklanadi). 10% riskda esa −65% (tiklanish uchun +186% kerak).
3. **Cho'kishdan keyin risk kamaytiriladi, oshirilmaydi.** Kattalashtirilgan lot bilan «qoplash» −20% ni −50% ga aylantirishning eng ishonchli usuli.

---

## 🔗 Keyin nima o'qish kerak

- [Vayron bo'lish xavfi (Monte-Karlo)](risk-of-ruin.md) — cho'kishlar ssenariylar bo'yicha qanday taqsimlanadi
- [WinRate × RR kalkulyatori](winrate-rr-calculator.md) — strategiyangizning matematik kutilmasi
- [Pozitsiya kalkulyatori](position-calculator.md) — riskni 1% chegarasida ushlab turish
- [LOT intizomi](../practice/lot-discipline.md) — nega lot hajmi hammani hal qiladi
- [Treyding psixologiyasi](../extras/psychology.md) — nega qoplab olishga shoshilgisi keladi

---

!!! note "O'quv materiali"
    Kalkulyator **faqat o'qitish** va risk matematikasini tushunish uchun mo'ljallangan. Bu moliyaviy maslahat emas va natijani kafolatlamaydi. Haqiqiy savdo har doim kiritilgan mablag'ning to'liq yo'qotilishi xavfini o'z ichiga oladi.
