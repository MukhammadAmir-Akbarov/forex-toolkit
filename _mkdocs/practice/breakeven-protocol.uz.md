---
widgets: [chapter-quiz]
---

# 🛡️ Seyf (Move to Breakeven) — stop-lossni zararsizlik nuqtasiga ko'chirish

!!! abstract "Amaliyotdan (arxivda 509 ta eslatma)"
    «Seyf» — MDH treyderlik doiralarida ishlatiladigan o'zbek-rus atamasi. **Stop Loss ni kirish nuqtasiga ko'chirish** demak — shu tarzda pozitsiyadagi risk deyarli yo'qoladi.

    2 yillik amaliyot arxivida bu texnikaning **509 ta eslatmasi** bor. Bu eng ko'p ishlatiladigan himoya usuli.

---

## 🎯 «Seyf» nima

```
BUY 1.0850 da ochdik
Stop Loss: 1.0800 (50 pip xavf)
Take Profit: 1.0950 (100 pip maqsad)

Narx yuqoriga 1.0900 ga bordi (+50 pip foyda)

→ Stop Loss ni 1.0800 dan 1.0850 ga (kirish nuqtasiga) ko'chiramiz
→ Endi narx qaytsa ham — BIZ YO'QOTMAYMIZ

Bu — «seyf», zararsiz pozitsiya.
```

!!! tip "Psixologik samara"
    Zararsizlikka ko'chirgandan so'ng **mutlaqo xotirjamsiz**. Savdo yangi stop narxida kichik foydada yopilishi yoki to'liq TP ga yetishi mumkin. Minus endi kam ehtimolli va kichik, lekin **mumkin**: gep yoki yangilikda stop o'z narxidan yomonroq bajariladi, spred va svop ham saqlanib qoladi.

    Bu katta stressni olib tashlaydi va keyingi savdolarga e'tibor qaratishga imkon beradi.

---

## 📐 Seyfga qachon ko'chirish — aniq qoidalar

### 1-qoida: TP gacha bo'lgan masofaning 50% ga yetildi

```
Kirish: 1.0850
SL: 1.0800 (50 pip xavf)
TP: 1.0950 (100 pip maqsad)

→ Narx 1.0900 ga yetganda (TP yo'lining 50%) — SL ni zararsizlikka ko'chiring
```

### 2-qoida: 1:1 RR darajasiga yetildi

Foyda dastlabki xavf hajmiga tenglaship ketishi bilanoq (RR=1), zararsizlikka ko'chiring.

```
Agar SL = 30 pip bo'lsa, +30 pip foydadan keyin zararsizlikka ko'chiring
Agar SL = 50 pip bo'lsa, +50 pip foydadan keyin zararsizlikka ko'chiring
```

### 3-qoida: Narx eng yaqin qarshilik darajasiga yetdi

TP yo'lida **kuchli qarshilik** (BUY uchun) yoki **qo'llab-quvvatlash** (SELL uchun) mavjud bo'lsa — undan oldin albatta zararsizlikka ko'chiring. Narxning orqaga qaytish ehtimoli yuqori.

### 4-qoida: Qizil yangilikdan oldin

**Muhim yangilikdan 15-30 daqiqa oldin** (NFP, CPI, FOMC) — barcha ochiq pozitsiyalarni albatta zararsizlikka ko'chiring yoki qisman yoping.

---

## ⚠️ Seyfga qachon ko'chirmaslik kerak

### ❌ Juda erta

SL ni zararsizlikka narx TP ga boradigan yo'lning atigi 10-20% ni bosib o'tganda ko'chirsangiz — **orqaga qaytishda chiqarib yuboradi** va siz o'sishni o'tkazib yuborasiz.

Bozor nafas oladi. **Unga orqaga qaytish uchun joy bering.**

### ❌ Harakatdan oldingi konsolidatsiyada

Narx +20 pip o'tib, konsolidatsiyada (flat) to'xtab qolgan bo'lsa — darhol ko'chirmang. Ko'chirishni o'z tomoning darajasi **singanidan keyin** bajaring.

### ❌ Strukturaviy jihatdan savdo harakatni hali isbotlamagan bo'lsa

Zararsizlikka ko'chirish kirish nuqtasidan kamida bitta HH (BUY uchun Higher High) yoki LL (SELL uchun Lower Low) shakllanganidan **keyin** bo'lishi kerak.

---

## 🔢 «Seyf» matematikasi

### Seyfsiz:

```
Bir xil lot bilan 10 ta savdo
Xavf: savdoga 1%, RR = 1:2

Ssenariy: 5 g'alaba, 5 mag'lubiyat
Win: +5 × 2% = +10%
Loss: -5 × 1% = -5%
Jami: +5%
```

### Seyf bilan (to'g'ri qo'llanilganda):

```
10 ta savdo, xavf 1%, RR = 1:2, TP ga +50% da seyf
5 «g'alaba»dan — 2 tasi zararsizlikka chiqdi (seyfdan keyin qaytdi) = +0%
5 «mag'lubiyat»dan — 1 tasi +50% ga yetib, zararsizlikka chiqdi, 4 tasi stopda yopildi

3 g'alaba × 2% = +6%
3 zararsizlik × 0% = 0%
4 mag'lubiyat × 1% = -4%
Jami: +2%

⚠️ Juda erta ko'chirilsa — natija yomonroq bo'lishi mumkin!
```

**Xulosa:** seyf xavfni kamaytiradi, lekin **foydani ham kamaytirishi mumkin**. Muvozanat aniq hisoblangan bo'lishi kerak.

---

## 🎯 Seyf vs Trailing Stop

| Parametr | Seyf (qat'iy zararsizlik) | Trailing Stop (suruvchi) |
|---|---|---|
| Murakkablik | ✅ Oddiy | ⚠️ Sozlash talab etadi |
| Qachon ishga tushadi | Oldindan belgilangan darajadan keyin | Narx ortidan doimo siljib turadi |
| «Shovqin» bilan chiqarib yuborish xavfi | Past | Yuqori (tor bo'lsa) |
| Mos keladi | Skalping, yangiliklar | Swing, trendli harakatlar |
| Hissiy yuklanma | Past | Past |

**Yangi boshlovchi uchun tavsiya:** oddiy «Seyf» dan boshlang. Trailing — 6+ oy amaliyotdan keyin.

---

## 📋 «Seyf qilsa bo'ladimi?» tekshiruv ro'yxati

SL ni zararsizlikka ko'chirishdan oldin tekshiring:

- [ ] Kirishdan TP gacha bo'lgan yo'lning kamida 50% bosib o'tildi
- [ ] Narx yumaloq raqamda emas (1.0900, 2000.00) — u yerda tez-tez orqaga qaytishlar bo'ladi
- [ ] Orqamda yaqin qarshilik/qo'llab-quvvatlash yo'q
- [ ] Qizil yangilikgacha 30 daqiqadan ko'proq vaqt bor (yoki yangilik SABABLI ko'chirilyapman)
- [ ] SL ni ortiqcha foydaga ko'chirmayman (ya'ni «zararsizlikdan yaxshiroq») — faqat zararsizlikka
- [ ] Broker SL o'zgartirishga ruxsat beradi (Trading Halt emas)

---

## 💬 Amaliyotchi iqtibosi

!!! quote
    *«+50 пипс ✅✅ сейф киламиз - сессия алмашадиган пайтга келиб колди»*

    **Tarjima:** «+50 pipda ✅✅ seyf qilamiz — sessiyalar almashadigan vaqt keldi.»

G'oya: **sessiya almashinuvi (London → NY, NY → Osiyo) = narx burilish xavfi**. Pozitsiyani himoyalash shart.

---

---

<div id="chapter-quiz" data-quiz-key="breakeven-protocol"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "«Seyf» (zararsizlikka o'tkazish) nima?",
    "options": [
      "Pozitsiyaning yarmini foydada yopish",
      "Stop Lossni kirish narxiga ko'chirish",
      "Take Profitni narxga yaqinroq ko'chirish",
      "Savdoni qo'lda nolga yopish"
    ],
    "answer": 1,
    "explain": "SL kirish nuqtasiga ko'chgach, narx qaytishi mumkin, lekin bitim nolga yaqin yopiladi. Spred, svop yoki gep tufayli kichik minus bo'lishi mumkin."
  },
  {
    "q": "Stopni zararsizlikka qachon ko'chirish to'g'ri?",
    "options": [
      "Ochilishi bilanoq, riskni yo'qotish uchun",
      "Narx TPgacha yo'lning 10%ini o'tganda",
      "1:1 RR yoki TPgacha yarim yo'ldan keyin",
      "Savdo ozgina foydaga chiqishi bilanoq"
    ],
    "answer": 2,
    "explain": "Juda erta ko'chirish pozitsiyani oddiy korreksiya bilan urib tashlaydi. Mo'ljallar: TPgacha 50% yo'l, foyda = risk (1:1), kuchli daraja yoki oldinda qizil yangilik."
  },
  {
    "q": "Nega stopni zararsizlikka juda erta ko'chirmaslik kerak?",
    "options": [
      "Broker har bir ko'chirish uchun haq oladi",
      "Stop ko'chirilsa, take-profit bekor bo'ladi",
      "Broker kirish narxidagi stopni bajarmaydi",
      "Oddiy korreksiya savdoni erta yopib qo'yadi"
    ],
    "answer": 3,
    "explain": "Narxga erk bering: ko'chirish struktura harakatni tasdiqlagach (kirish nuqtasidan yangi HH/LL) amalga oshiriladi."
  }
]
</script>

## 🔗 Endi nimani o'qish kerak

- [Qo'shimcha kirish](scaling-in.md) — teskari texnika: foydali pozitsiyaga qo'shilish
- [LOT-intizomi](lot-discipline.md) — hamma narsaning asosi
- [Treyding psixologiyasi](../extras/psychology.md) — nega zararsizlikka juda erta ko'chirishdan qo'rqasiz
- [Pozitsiya kalkulyatori](../tools/position-calculator.md) — to'g'ri hisoblangan pozitsiya seyf bo'yicha qarorlarni osonlashtiradi
