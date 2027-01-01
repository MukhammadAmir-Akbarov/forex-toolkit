---
widgets: [chapter-quiz]
---

# 🔁 Bozor sikllari — nega bozor «tasodifiy» emas

!!! abstract "Bozorni tushunishning asosiy modeli"
    Tajribali treyderning amaliyotidan:

    > **«Forexda sikllarni tushungan treyder vaqtni emas, to'lqinni kutadi.»**

    Bozor tasodifiy emas. U **sikllar** bilan harakat qiladi. Bu sikllarni tushungan odam «his-tuyg'u bilan» savdo qiladiganlardan ancha ustun turadi.

---

## 🎯 3 turdagi sikl

```mermaid
graph TD
    A[🔁 Bozor sikllari] --> B[1. Trend Cycle<br/>Texnik]
    A --> C[2. Fundamental Cycle<br/>Makroiqtisodiy]
    A --> D[3. Psychological Cycle<br/>Hissiy]

    B --> B1[Yuqoriga trend]
    B --> B2[Konsolidatsiya]
    B --> B3[Pastga trend]

    C --> C1[FRS stavkasini pasaytiradi]
    C --> C2[Iqtisodiy o'sish]
    C --> C3[Qizib ketish + inflyatsiya]
    C --> C4[Stavkani oshiradi]

    D --> D1[😊 Eyforiya<br/>hamma narsani sotib olgisi keladi]
    D --> D2[😎 Ishonch<br/>treyderlar longda]
    D --> D3[😨 Qo'rquv<br/>sotishlar boshlanadi]
    D --> D4[😱 Vahima<br/>ommaviy sotish]

    style B fill:#10b981,color:#fff
    style C fill:#3b82f6,color:#fff
    style D fill:#ef4444,color:#fff
```

---

## 🔵 1. Trend-sikl (texnik)

**Grafikda eng ko'zga tashlanadigan sikl.**

```
[Yuqoriga trend] → [Konsolidatsiya / flat] → [Pastga trend] → [Konsolidatsiya] → ...
```

### Har bir fazada nima qilish kerak

| Faza | Nima qilish | Nima QILMASLIK |
|---|---|---|
| **Yuqoriga trend (uptrend)** | Narx qo'llab-quvvatlash darajasiga qaytganda BUY | «Juda baland bo'lib ketdi» deb SELL ochish |
| **Konsolidatsiya** | Skalping, kanal chegaralarida kichik savdolar | Katta lotlar ochish — chegara ko'pincha soxta yoriladi |
| **Pastga trend (downtrend)** | Narx qarshilik darajasiga qaytganda SELL | «Allaqachon arzon-ku» deb tubni ushlashga urinish |

!!! tip "Faza almashinuvining belgisi"
    Trend **bir lahzada burilmaydi**. Avval konsolidatsiya shakllanadi — katta taymfreymda (H4, D1) **keng yon harakat**. Shundan keyingina burilish bo'ladi.

    Narx teskari tomonga tik ketganini ko'rsangiz, bu, katta ehtimol bilan, burilish emas, **trend ichidagi korreksiya**.

---

## 🟢 2. Fundamental sikl (makroiqtisodiy)

**Yillab** davom etadi, lekin juftlikning umumiy yo'nalishini belgilaydi.

### Misol: FRS stavkasi sikli

```mermaid
graph LR
    A[Inqiroz / retsessiya] --> B[FRS stavkani ~0% gacha pasaytiradi]
    B --> C[Arzon pul → iqtisodiy o'sish]
    C --> D[Inflyatsiya o'sa boshlaydi]
    D --> E[FRS stavkani oshiradi]
    E --> F[Iqtisodiyot sekinlashadi]
    F --> A

    style B fill:#22c55e,color:#fff
    style E fill:#ef4444,color:#fff
```

**Siklning har bir fazasida boshqa-boshqa aktivlar yutadi:**

| Faza | USD kuchlimi? | Oltin? | Aksiyalar? | Nima bilan savdo qilish |
|---|---|---|---|---|
| Stavka pasayishi | ❌ Zaiflashadi | ✅ O'sadi | ✅ O'sadi | Long XAUUSD, Long SPX |
| Past stavka | ❌ Zaiflashadi | ✅ O'sadi | ✅ O'sadi | Long xavfli aktivlar |
| Stavka o'sishi | ✅ Kuchayadi | ❌ Tushadi | ❌ Tushadi | Short XAUUSD, Long USD |
| Yuqori stavka | ✅ Kuchli | ❌ Zaifroq | ⚠️ Yon harakat | Carry trade, kuzatish |
| FRS burilishi | ❌ Zaiflasha boshlaydi | ✅ O'sa boshlaydi | ✅ Keskin o'sadi | Burilishga savdo |

!!! info "Joriy sikl (2025-2026)"
    [Ma'lumotlar manbalari](../extras/market-data-sources.md) sahifasidan tekshiring: siklning qaysi joyida turganimizni bilish uchun **FOMC ning so'nggi qarorlariga** va **CME FedWatch** ga qarang.

---

## 🔴 3. Psixologik sikl (hissiy)

**Eng makkori.** Bir vaqtning o'zida yuz minglab treyderga ta'sir qiladi.

### Hissiy siklning fazalari

```mermaid
graph LR
    A[😴 Zerikish<br/>'hech narsa bo'lmayapti'] --> B[🤔 Qiziqish<br/>'balki kirsam bo'lar']
    B --> C[😊 Eyforiya<br/>'men dahoman, hammasi o'syapti!']
    C --> D[😱 Shok<br/>'nega tushyapti?!']
    D --> E[😨 Qo'rquv<br/>'chiqib ketish kerak!']
    E --> F[😞 Umidsizlik<br/>'bo'ldi, minusda sotdim']
    F --> A

    style C fill:#22c55e,color:#fff
    style E fill:#ef4444,color:#fff
```

### «Olomon» odatda qayerda, professionallar qayerda sotib oladi

```
😴 Zerikish       ← bu yerda professionallar sotib oladi (hech kim ishonmaydi)
🤔 Qiziqish       ← trend boshlanishi
😊 Eyforiya       ← bu yerda olomon sotib oladi (OAV "yuqoriga!" deb qichqiradi)
😱 Shok           ← burilish, olomon longlarni ushlab turibdi
😨 Qo'rquv        ← olomon sotadi
😞 Umidsizlik     ← bu yerda professionallar yana sotib oladi
```

!!! danger "Psixologik sikl almashayotganining asosiy belgisi"
    **Taksichilar, sartaroshlar, qarindoshlar** «bitkoin/oltin/dollarni qanday sotib olsa bo'ladi» deb so'ray boshlasa — bu **siklning cho'qqisi**. Olomon trendni quvib yetmoqda. 1-3 oydan keyin burilish bo'ladi.

    **OAV «bozor quladi» degan vahimaga to'lib ketsa** va hamma tanishlaringiz «investitsiyadan chiqayotgan» bo'lsa — bu **tub**. 1-3 oydan keyin o'sish boshlanadi.

---

## 🧠 Savdoda sikllardan qanday foydalanish

### 1-daraja: katta taymfreymdagi trendga qarang

- D1 — umumiy trend qanday?
- H4 — o'rta muddatli trend qanday?
- H1 — qayerda kirasiz

**Qoida:** katta trend YO'NALISHIDA savdo qiling (Trend Cycle).

### 2-daraja: fundamental siklni kuzating

- ForexFactory taqvimiga obuna bo'ling
- CME FedWatch ni har hafta ko'ring
- FOMC kunlarida qo'lda ochilgan pozitsiyalarni yoping yoki himoyalang

### 3-daraja: his-tuyg'ularingizni nazorat qiling

Ketma-ket foydali savdolardan keyin (5+ g'alaba) — **lotni kamaytiring**. Bu sizning «eyforiyangiz».
Ketma-ket zararlardan keyin (3+ stop) — **lotni yanada kamaytiring**. Bu sizning «qo'rquvingiz».

«O'zimga ishonaman, demak lotni oshiraman» degan fikr xato. Lot katta bo'lsa, odam asabiylashadi va ko'proq xato qiladi.

---

## 📊 Mavsumiy sikllar

### «Sell in May and go away»

Fond bozorining mashhur qonuniyati:
- **May - Oktabr:** faollik past, orqaga chekinishlar tez-tez bo'ladi
- **Noyabr - Aprel:** o'sish, buqali kayfiyat

**Oltin:** qishda kuchayadi (himoya kayfiyati), yozda zaiflashadi.

### Bir amaliyotchi bu haqda shunday yozgan:

!!! quote
    *«May oyidan boshlab yozning oxirigacha ko'pincha sentyabr yoki oktyabrga qadar fond bozorlarida sezilarli o'sish bo'lmaydi. Sabablari: yirik investorlar ta'tilga chiqadi, dividend mavsumi tugaydi. Trendoviy uzoq muddatli treyderlar kuni yakunlanib, scalpingchilar mavsumi yaqinlashmoqda (ping-pong).»*

    **Mazmuni:** may oyidan yoz oxirigacha (ko'pincha sentabr-oktabrgacha) fond bozorlarida sezilarli o'sish bo'lmaydi. Sabablar: yirik investorlar ta'tilga chiqadi, dividend mavsumi tugaydi. Trend bo'yicha savdo qiluvchilar davri tugab, skalperlar mavsumi boshlanadi (ping-pong).

---

## ✅ «Qaysi siklda ekanimni tushunamanmi?» tekshiruv ro'yxati

Pozitsiya ochishdan oldin o'zingizdan so'rang:

- [ ] D1 dagi trend qanday? (uptrend / downtrend / sideways)
- [ ] H4 dagi trend qanday? (D1 bilan mos keladimi?)
- [ ] Hozir iqtisodiy sikl qaysi fazada? (stavka oshyaptimi yoki pasayyaptimi?)
- [ ] Olomon qayerda? (eyforiya / vahima / zerikish?)
- [ ] Qaysi mavsum? (qish/yoz, oy boshi/oxiri)
- [ ] Men katta trend yo'nalishidamanmi yoki unga qarshimi?

**3+ savolga javobingiz bo'lmasa** — grafikni yoping. Avval o'qing, keyin savdo qiling.

---

---

<div id="chapter-quiz" data-quiz-key="cycle-theory"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Bob qanday uch turdagi tsiklni ko'rib chiqadi?",
    "options": [
      "Trend, fundamental, psixologik",
      "Qisqa, o'rta va uzoq muddatli",
      "To'planish, o'sish va taqsimlash",
      "Osiyo, London va Nyu-York sikllari"
    ],
    "answer": 0,
    "explain": "Texnik tsikl (trend ↔ konsolidatsiya), makroiqtisodiy (MB stavkalari) va hissiy tsikl (eyforiya → vahima)."
  },
  {
    "q": "Haqiqiy trend o'zgarishidan ko'pincha nima oldin keladi?",
    "options": [
      "Trendga qarshi keskin vertikal harakat",
      "Katta taymfreymda keng yonlama harakat",
      "M5 da trendga qarshi bitta katta sham",
      "Kichik grafikda o'rtachalar kesishishi"
    ],
    "answer": 1,
    "explain": "Teskari vertikal harakat — odatda trend ichidagi korreksiya. Faza almashinuvi H4/D1da keng yonboshdan boshlanadi."
  },
  {
    "q": "Psixologik tsiklning vahima fazasida olomon nima qiladi?",
    "options": [
      "Ommaviy sotib oladi",
      "Chetda kutib turadi",
      "Lotlarni oshiradi",
      "Ommaviy sotadi"
    ],
    "answer": 3,
    "explain": "Hissiyotlar tsikli: eyforiya → ishonch → qo'rquv → vahima. Vahima — pastda ommaviy sotuvlar."
  }
]
</script>

## 🔗 Endi nimani o'qish kerak

- [Texnik tahlil](../docs/technical-analysis.md) — grafiklarda trendlarni aniqlash
- [Ma'lumotlar manbalari](../extras/market-data-sources.md) — makrosikl ma'lumotlari qayerdan olinadi
- [Treyding psixologiyasi](../extras/psychology.md) — hissiy siklni qanday nazorat qilish
- [Mind map](../extras/mind-map.md) — treyder bilishi kerak bo'lgan mavzular xaritasi
