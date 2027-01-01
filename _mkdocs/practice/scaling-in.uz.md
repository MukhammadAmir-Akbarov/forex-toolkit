---
widgets: [chapter-quiz]
---

# 📈 Qo'shimcha kirish (Scaling-in) — pozitsiyaga qachon qo'shish kerak

!!! abstract "Amaliyotdan (arxivda 229 ta eslatma)"
    «Dolivka» (Qo'shimcha kirish) — **allaqachon foydali** pozitsiyani kattalashtirish uchun unga qo'shimcha kirish.

    Muhim: bu **zarardagi pozitsiyani o'rtalashtirish emas** (o'sha usul depozitlarni yo'q qiladi).

---

## 🎯 To'g'ri qo'shimcha kirish nima

### ❌ NOTO'G'RI (zararni o'rtalashtirish)

```
BUY 0.01 @ 1.0850   ← ochildi
Narx PASTGA 1.0820 ga boradi (minus 30 pips)
BUY 0.02 @ 1.0820   ← "o'rtacha yaxshilash uchun" qo'shildi
Narx 1.0790 ga boradi (yana minus 30)
BUY 0.04 @ 1.0790   ← yana qo'shildi
...

Natija: depozit yo'q qilindi.
Bu kazino, savdo emas.
```

### ✅ TO'G'RI (foydaga qo'shimcha kirish)

```
BUY 0.01 @ 1.0850   ← ochildi, depozitning 1% xavfi
Narx YUQORIGA 1.0875 ga boradi (+25 pip foyda)
SL avval BU ga ko'chiriladi ("Seyf" ga qarang)
Endi asosiy pozitsiya xavfi ≈ 0 (gep va sirpanish qoladi)
BUY 0.01 @ 1.0875   ← 1-qo'shimcha HH parbozida
Ikkalasining SL darhol 1.0865 ga: asosiy +15, qo'shimcha −10 → g'oya zararda emas

Narx 1.0900 ga yetadi
Ikkalasining SL qo'shimcha kirish nuqtasidan yuqoriga siljitiladi
BUY 0.005 @ 1.0900  ← 2-qo'shimcha kirish

Trend to'xtaganda — to'liq yopiladi.
```

---

## 📐 Qo'shimcha kirish qoidalari

### 1-qoida: Avval «Seyf», keyin qo'shimcha kirish

**Hali zarari bo'lgan pozitsiyaga qo'shimcha kirmang.**

Avval:
1. Asosiy pozitsiyaning SL ni BU ga ko'chiring
2. Harakat tasdiqlangach kuting (yangi HH / LL)
3. Shundagina — qo'shimcha kirish

**Butun g'oya bo'yicha xavf — asosiy pozitsiya va barcha qo'shimchalar birga — depozitning 1% idan oshmasin.** Asosiy pozitsiyaning BU da turishi qo'shimcha xavfini yo'q qilmaydi: uning o'z stopi va o'z ehtimoliy zarari bor.

### 2-qoida: Qo'shimcha kirish loti = birinchi pozitsiya loti (yoki undan kam)

```
Asosiy: 0.01
1-qo'shimcha: 0.01 (yoki 0.005)
2-qo'shimcha: 0.005 (yanada kichikroq)
```

**Qo'shimcha kirishda lotni hech qachon oshirmang!** «Ishonchim komil, 0.05 qo'yaman» = katta xato.

Broker 0.005 lot bermasa (minimal lot odatda 0.01) — yuqoriga yaxlitlamang, ikkinchi qo'shimchani o'tkazib yuboring.

### 3-qoida: Faqat daraja parbozida qo'shimcha kirish

«His-tuyg'u bilan» emas, **struktura bo'yicha**:
- BUY uchun: oldingi HH (Higher High) parbozi
- SELL uchun: oldingi LL (Lower Low) parbozi

### 4-qoida: 2 ta qo'shimcha kirishdan ko'p emas

```
Asosiy pozitsiya → 1-qo'shimcha → 2-qo'shimcha → TO'XTASH
```

Agar bir to'lqinda 3 ta va undan ko'p qo'shimcha kirish qilsangiz — bu **kibr va ochko'zlik**, strategiya emas.

### 5-qoida: Oxirgi qo'shimcha kirishda SL oldingi ostiga tortiladi

```
Asosiy @ 1.0850 → SL 1.0850 (BU)
1-qo'shimcha @ 1.0875 → ikkalasining SL 1.0865 (asosiy +15 pip, 1-qo'shimcha −10)
2-qo'shimcha @ 1.0900 → barchasining SL 1.0885 (asosiy +35, 1-qo'shimcha +10, 2-qo'shimcha −15)
```

---

## 🎯 Qachon qo'shimcha kirish, qachon YO'Q

### ✅ Qo'shimcha kirishning MANTIQLI bo'lgan holatlari:

- Kuchli trend kuni (FOMC dan keyin — faqat bozor tinchlanib, spred odatdagi holatga qaytganda)
- Tasdiqlangan kalit daraja parbozi
- Swing da (H4+) konsolidatsiyadan keyin
- Asosiy pozitsiya allaqachon BU da

### ❌ Qo'shimcha kirishning MANTIQSIZ bo'lgan holatlari:

- Flatsda, yonbosh bozorda
- Juma kechqurunida (pozitsiya yaqinda yopiladi)
- Asosiy pozitsiya hali BU da bo'lmasa
- Qizil yangilikdan 30 daqiqa oldin va keyin
- **Yangilik vaqtida** (oltin, EUR/USD): spred kengayadi, stop yomonroq narxda ishlashi mumkin — xavf rejadagidan katta chiqadi
- Eyforiyadasiz va «hamma narsani tushunaman» deb o'ylasangiz

---

## 🔢 Qo'shimcha kirish matematikasi

### Qo'shimcha kirishsiz:

```
1 pozitsiya, lot 0.01
Harakat: +100 pip
Foyda: $10 (1 pip = $0.10 uchun)
```

### To'g'ri qo'shimcha kirish bilan:

```
Asosiy 0.01 @ 1.0850 → +100 pip = $10
1-qo'shimcha (0.01) @ 1.0875 → +75 pip = $7.50
2-qo'shimcha (0.005) @ 1.0900 → +50 pip = $2.50

Jami: $20
```

Bu misolda foyda ikki baravar ko'p — **lekin faqat narx 100 pipning hammasini bosib o'tgani uchun.** Agar 1-qo'shimchadan keyin narx burilib, 1.0865 dagi umumiy stopni ursa, $0.50 qoladi (asosiy +$1.50, qo'shimcha −$1.00), qo'shimchasiz esa $1.50 bo'lardi.

### Noto'g'ri qo'shimcha kirish (o'rtalashtirish) bilan:

```
Asosiy 0.01 @ 1.0850
"O'rtalashtiraman" 0.02 @ 1.0820 → zarar allaqachon $3
"Yana o'rtalashtiraman" 0.04 @ 1.0790 → zarar allaqachon $12
Narx yana -80 ga, 1.0710 gacha boradi → barchasi bo'yicha STOP:
  asosiy   -140 pip = -$14
  ikkinchi -110 pip = -$22
  uchinchi  -80 pip = -$32

JAMI: bitta savdoda -$68, holbuki xavf $3 bo'lishi kerak edi.
```

---

## ⚠️ Qo'shimcha kirishning asosiy xatolari

### ❌ «Ishonchim komil, ulkan qo'shimcha qo'yaman»

Bu hissiy qaror. Qo'shimcha kirish loti **qat'iy ≤** asosiy lotga teng.

### ❌ SL ko'chirmasdan qo'shimcha kirish

Eng xavfli xato: qo'shildi, SL ni tortmadi, bozor buruldi — bir vaqtning o'zida ikki pozitsiyani yo'qotasiz.

### ❌ «Xedjlash uchun» teskari tomonga qo'shimcha kirish

Bu boshda tartibsizlik yaratadi. Xedj istasangiz — pozitsiyani yoping va teskari tomonga yangi oching.

### ❌ Tahlilsiz uchinchi-to'rtinchi marta qo'shimcha kirish

2 ta qo'shimcha kirishdan keyin **albatta** baholash kerak:
- Depozit haddan ziyod yuklanganmi?
- Harakatning cho'qqisida turibmizmi?
- Texnik tahlil nima deydi?

---

## 📊 Qo'shimcha kirish vs Pyramiding vs Martingale

| Usul | Bu nima | Xavfsizmi? |
|---|---|---|
| **Qo'shimcha kirish (to'g'ri)** | Himoyalangan asos bilan foydaga qo'shish | ⚠️ Faqat butun g'oya bo'yicha xavf ≤ 1% bo'lsa |
| **Pyramiding** | Treyder adabiyotida qo'shimcha kirish bilan bir xil | ⚠️ Xuddi shu shart |
| **Martingale** | Zarardan keyin lotni ikkilantirish | ❌ Depozitning kafolatlangan o'limi |
| **O'rtalashtirish** | Zarariga qo'shish | ❌ Depozitlarni yo'q qiladi |
| **Hedge-grid** | Ikki tomonga ham orderlar to'ri | ⚠️ Yangi boshlovchi uchun juda xavfli |

**Yangi boshlovchi uchun: FAQAT himoyalangan asos bilan foydaga qo'shimcha kirish. Nuqta.**

---

## ✅ To'g'ri qo'shimcha kirishning nazorat ro'yxati

Har bir qo'shimcha kirishdan oldin:

- [ ] Asosiy pozitsiya allaqachon BU da (SL = kirish)
- [ ] Qo'shimcha kirish loti ≤ asosiy lot
- [ ] Bu daraja parbozida qo'shimcha kirish (HH / LL), «his bilan» emas
- [ ] Men 3+ qo'shimcha kirishda emasman (maksimum 2)
- [ ] Qizil yangilikkacha 30 daqiqadan ko'p vaqt bor va oxirgisidan keyin 30 daqiqadan ko'p o'tgan
- [ ] Qo'shimcha kirishdan keyin darhol ikki pozitsiyaning ham SL ni tortaman
- [ ] Butun g'oya bo'yicha xavf (asosiy + barcha qo'shimchalar) depozitning 1% idan oshmaydi

---

## 💬 Amaliyotchi iqtibosi

!!! quote
    *«ТП1 +30 пипс ✅✅ сейф киламиз ... доливка @ 1965.»*

    **Tarjima:** «Take Profit 1 +30 pip ga yetdi ✅✅ seyf qilamiz ... @ 1965 da qo'shimcha kirish.»

Tartib: **foyda → seyf → qo'shimcha kirish**. Aksincha emas.

---

---

<div id="chapter-quiz" data-quiz-key="scaling-in"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Dolivka (scaling-in) — bu:",
    "options": [
      "Narxni o'rtachalash uchun zarardagi pozitsiyaga qo'shish",
      "Stop zararsizlikka o'tkazilgandan keyin foydali pozitsiyaga qo'shish",
      "Qarama-qarshi bitim ochish",
      "Foydani qisman yopish"
    ],
    "answer": 1,
    "explain": "Qo'shish faqat riski qolmagan pozitsiyaga amalga oshiriladi: bazaviy stop allaqachon zararsizlikda. Minusga qo'shish — o'rtachalash, u depozitlarni yo'q qiladi."
  },
  {
    "q": "Dolivka loti bazaviy pozitsiyaga nisbatan qanday bo'lishi kerak?",
    "options": [
      "Ikki baravar katta",
      "Mavjud maksimal",
      "Teng yoki kichikroq",
      "Kayfiyatga qarab ixtiyoriy"
    ],
    "answer": 2,
    "explain": "Dolivkada lotni hech qachon oshirma: «ishonchim komil, kattaroq qo'yaman» — tipik katta xato."
  },
  {
    "q": "Qayerda qo'shish to'g'ri?",
    "options": [
      "Intuitsiya bo'yicha",
      "Tasdiqlanmagan trendga qarshi korreksiyada",
      "Kun o'rtasida",
      "Strukturaviy daraja proboyida: BUY uchun HH, SELL uchun LL"
    ],
    "answer": 3,
    "explain": "Qo'shish his-tuyg'u bo'yicha emas, struktura bo'yicha: yangi tasdiqni kut (oldingi ekstremum proboyi)."
  }
]
</script>

## 🔗 Keyingi nima o'qish kerak

- [Seyf (Move to BE)](breakeven-protocol.md) — majburiy oldindan shart
- [LOT-disciplina](lot-discipline.md) — barcha pozitsiyalar hajmining asosi
- [Bozor sikllari](cycle-theory.md) — qo'shimcha kirish uchun trend qanchalik kuchli
- [Pozitsiya kalkulyatori](../tools/position-calculator.md) — umumiy xavfni hisoblash
