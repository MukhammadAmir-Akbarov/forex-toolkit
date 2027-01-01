---
widgets: [strategy-lab, _pip-math, trade-desk]
---

# Savdodan oldingi ekran

Bitta ketma-ket ekran: pozitsiyani hisoblash, checklistdan o'tish va jurnalga
tayyor rejani saqlash. Ma'lumotlar brauzerda qoladi.

## Strategiya laboratoriyasi

Savdolar seriyasidan oldin kirish, bekor qilish va maksimal risk qoidalarini
belgilang. Qoidalar o'zgarsa, laboratoriya yangi versiya yaratadi va eski
natijalarni yangi natijalar bilan aralashtirmaydi.

<div id="strategy-lab-widget" class="strategy-lab"></div>

## Yangi savdo rejasi

<div id="trade-desk-widget" class="fx-tool" data-corr-src="../../../data/market-analytics.json"></div>

!!! tip "Saqlagandan keyin"
    **Rejani jurnalda ochish** tugmasini bosing. Savdoni **Plan** holatidan
    **Ochiq** holatiga o'tkazing, yopilgandan keyin natija, komissiya va tahlilni
    kiriting. Dastlabki kirish sababi o'zgarmaydi. CSV zaxira eksport sifatida qoladi.

!!! note "Sonlar qayerdan olinadi"
    - **Stop.** Faqat narxlarni bilsangiz, stop maydoni ostidagi qatorni ochib, kirish va stop narxini yozing: pip o'zi hisoblanadi.
    - **Limitlar.** Bitta savdoga risk, kunlik limit va savdolar soni [savdo rejasidan](../extras/trading-plan-template.md) olinadi. Ularni shu yerda «Limit sozlamalari»da o'zgartirish mumkin: reja va [tekshiruv ro'yxati](../extras/pre-trade-check.md) ham o'sha sonlarni ko'radi.
    - **Sent hisobi.** Depozitni dollarda yozing, juftlikni tanlang, so'ng «1 lot uchun USD/pip»ni 100 ga bo'ling: EUR/USD uchun 0.1 bo'ladi. Natija — sent hisobining loti. Sent hisobida oltinni [pozitsiya kalkulyatorida](position-calculator.md#sent-hisobi) hisoblang: bu yerda pip qiymati uning o'lchamini ham belgilaydi.

Bir nechta savdo uchun avval [umumiy risk kalkulyatoridan](risk-exposure-calculator.md) foydalaning.
