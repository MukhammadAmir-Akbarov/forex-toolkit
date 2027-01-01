---
widgets: [chapter-quiz]
---

# 📡 Yangiliklar asosida savdo — xavfsiz kirish protokoli

!!! abstract "Nima uchun bu muhim"
    Yangiliklar — **pozitsion treyder uchun eng xavfli lahza** va **impuls treyderi uchun
    eng yaxshi lahza**. Zarar va foyda o'rtasidagi farq — bu **protokol**: NIMA savdo qilish,
    QANDAY savdo qilish va QACHON umuman savdo qilmaslikni bilish.

!!! danger "Xavf haqida ogohlantirish"
    Yangiliklar asosida savdo **ekstremal o'zgaruvchanlik**, spredning kengayishi, slippage
    va geplar bilan bog'liq. Yirik relizdan (NFP, stavka, CPI) **30 daqiqa oldin va 30 daqiqa
    keyin yangi savdo ochmang**. Allaqachon ochiq savdoni oldindan yoping yoki kamaytiring, stopni
    esa uzoqlashtirmang. 3+ oy demo hisob tajribasi bo'lmaguncha yangiliklarda umuman savdo qilmang.

---

## Mundarija

1. [Nima uchun yangiliklar bozor uchun shunchalik xavfli](#1-nima-uchun-yangiliklar-bozor-uchun-shunchalik-xavfli)
2. [Iqtisodiy kalendar — o'qish usuli](#2-iqtisodiy-kalendar--oqish-usuli)
3. [Asosiy voqealar — muhimlik ierarxiyasi](#3-asosiy-voqealar--muhimlik-ierarxiyasi)
4. [Xavfsiz yangiliklar savdo strategiyalari](#4-xavfsiz-yangiliklar-savdo-strategiyalari)
5. [NFP taktikasi](#5-nfp-taktikasi)
6. [FOMC (Fed majlisi) taktikasi](#6-fomc-fed-majlisi-taktikasi)
7. [Yangiliklar savdosida Stop-Loss](#7-yangiliklar-savdosida-stop-loss)
8. [Kirishdan oldingi tekshiruv ro'yxati](#8-kirishdan-oldingi-tekshiruv-royxati)

---

## 1. Nima uchun yangiliklar bozor uchun shunchalik xavfli

Asosiy ma'lumotlar e'lon qilinganda quyidagilar sodir bo'ladi:

1. **Algoritm treyderlar** (HFT-botlar) ma'lumotlarni **millisekundlar ichida** o'qiydi va kotirovkalarni darhol qayta belgilaydi
2. **Spred kengayadi** — ba'zi juftliklarda reliz paytida 0,5 pipdan 20–50 pipga qadar
3. **Likvidlik yo'qoladi** — brokerlar savdoning «noto'g'ri» tomonida qolmaslik uchun orderlarni kitobdan olib tashlaydi
4. **Slippage** — Market-orderlar kutilgandan 5–30 pip yomonroq bajariladi

```
Misol: NFP prognozdan ancha kuchli chiqdi
Relizdan oldin: EUR/USD bid/ask = 1.08450 / 1.08453 (spred 0.3 pip)
Reliz lahzasi: spred 1.07900 / 1.09000 ga kengayadi (!!!!)
2–3 soniyadan keyin: 1.07980 / 1.07990 — bozor yangi narxni «topdi»
```

Agar 1.08100 da Sell-stop turgan bo'lsa — u 1.07920 da bajariladi (18 pip slippage).

---

## 2. Iqtisodiy kalendar — o'qish usuli

Asosiy manbalar (bepul, tarix va prognozlar bilan):
- **Forex Factory** (forexfactory.com) — sanoat standarti
- **Investing.com** — mamlakat bo'yicha filtrlar bilan
- **Dailyfx.com** — tahlil bilan

### Forex Factory rang ma'nolari:

| Rang | Muhimlik | Nima qilish kerak |
|---|---|---|
| 🔴 Qizil | Yuqori — bozor 50–300+ pip harakat qilishi mumkin | **Pozitsiyalarni yoping** yoki kirmang |
| 🟠 To'q sariq | O'rta — 10–50 pip harakat | Ehtiyot bo'ling, hajmni kamaytiring |
| 🟡 Sariq | Past — 10 pipdan kam | Odatda e'tiborsiz qoldirish mumkin |

### Kalendardagi uch raqam:

```
Voqea: Non-Farm Payrolls (NFP)
Oldingi: 175K  ← o'tgan oy (qayta ko'rib chiqilishi mumkin)
Prognoz: 180K  ← analitiklar konsensusi
Haqiqiy: 220K  ← reliz paytida paydo bo'ladi
```

**Bozor reaktsiyasi mantiqi:**
- Haqiqiy >> Prognoz → **ijobiy kutilmagan natija** → mamlakat valyutasi kuchayadi
- Haqiqiy << Prognoz → **salbiy kutilmagan natija** → mamlakat valyutasi zaiflashadi
- Haqiqiy ≈ Prognoz → zaif reaktsiya yoki «yangilikda sotish»

!!! warning "«Mish-mishda sotib ol, yangilikda sot»"
    Bozor ko'pincha kutilgan ma'lumotlarni narxga **allaqachon kiritgan** bo'ladi.
    NFP prognoz bo'yicha chiqsa — reaktsiya bo'lmasligi yoki teskari yo'nalishi mumkin.

---

## 3. Asosiy voqealar — muhimlik ierarxiyasi

### 1-daraja (🔴🔴🔴 — pozitsiyalarni albatta yoping)

| Voqea | Valyuta | Chastotasi | Kutilgan harakat |
|---|---|---|---|
| **NFP** (Non-Farm Payrolls) | USD | Har oyning 1-juma kuni | 80–200 pip |
| **FOMC foiz stavkasi qarori** | USD | Yiliga 8× | 100–300 pip |
| **FOMC Matbuot anjumani** | USD | Yiliga 8× | 50–150 pip |
| **ECB stavka qarori** | EUR | Yiliga 8× | 80–200 pip |
| **BoE stavka qarori** | GBP | Yiliga 8× | 80–200 pip |
| **AQSh CPI** (inflyatsiya) | USD | Har oy | 50–150 pip |
| **AQSh YIM** | USD | Har chorak | 30–100 pip |

### 2-daraja (🟠🟠 — ehtiyotkorlik)

- PMI Ishlab chiqarish va Xizmatlar (EUR, USD, GBP)
- Chakana savdo (USD, EUR)
- Iste'molchilar ishonchi (USD)
- Ishsizlik nafaqasi arizalari (USD, haftalik)

### 3-daraja (🟡 — e'tiborsiz qoldirish mumkin)

- Building Permits, Factory Orders va AQShning boshqa «ikkinchi darajali» ma'lumotlari

---

## 4. Xavfsiz yangiliklar savdo strategiyalari

### A-strategiya: «Chang cho'kishini kut» (yangi boshlovchilar uchun tavsiya etiladi)

```
1. Yangilik chiqdi (masalan, 13:30 UTC = Toshkentda 18:30)
2. 30 daqiqa kutasiz (spred normallanadi, shovqin tinadi)
3. Impuls YO'NALISHINI ko'rib chiqasiz
4. Impuls yo'nalishida pullback da kirasiz (Limit order)
5. SL — birinchi 5 daqiqaning qarama-qarshi ekstremumi orqasida
```

Afzalligi: kam slippage xavfi, prognozni emas faktni savdo qilasiz.

### B-strategiya: Yangilik oldidan Straddle

```
1. Relizdan 30 daqiqa oldin bozor bir yon harakatni shakllantiryapti
2. Yon harakat USTIGA Buy Stop + PASTIGA Sell Stop qo'yasiz
3. Narx istalgan tomonga yorilib chiqadi — orderlardan biri ishga tushadi
4. Ikkinchisini qo'lda bekor qilasiz yoki OCA dan foydalanasiz
```

!!! warning "Straddle xavfi"
    Agar ikkala order ham ishga tushsa (birinchi bir tomonga, keyin qaytish) — zarar × 2.
    Har bir order uchun **SL o'rnating**. Keng spredli juftliklarda ishlatmang.

    Bu sxema «30 daqiqa oldin va 30 daqiqa keyin» qoidasini buzadi: savdo aynan yangilik
    lahzasida ochiladi. Yangi boshlovchiga to'g'ri kelmaydi — u bu yerda tushunish uchun,
    takrorlash uchun emas.

### C-strategiya: Markaziy bank siklida pozitsion savdo (ilg'or daraja)

Agar Fed bir necha oydan beri stavkani oshirayotgan bo'lsa → USD ning yuqoriga trendi barqaror.
Har bir majlisda savdo qilish shart emas — stavkalar **trendi yo'nalishida** savdo qilish kifoya.

---

## 5. NFP taktikasi

NFP — AQShning eng muhim oylik hisoboti. **Har oyning birinchi juma kuni** e'lon qilinadi: qishda 13:30 UTC = Toshkentda 18:30, yozda 12:30 UTC = Toshkentda 17:30.

### NFP atrofida EUR/USD xulq-atvori:

```
30 daqiqa oldin: yon harakat, kam hajm, spred kengaya boshlaydi
Reliz paytida: 1–3 soniyada 50–200 pip harakat
1–5 daqiqadan keyin: dastlabki harakatning 30–50% ga teskari qaytish (shakeout)
15–30 daqiqadan keyin: kun yo'nalishi shakllanadi
```

### NFP protokoli:

Quyidagi soatlar qishki. Yozda hammasi bir soat oldin.

NFP juma kuni chiqadi, chek-list bo'yicha esa yangi boshlovchi juma kuni Toshkent vaqti bilan 18:00 dan keyin savdo ochmaydi. Shuning uchun yangi boshlovchi bu yerda faqat kuzatadi. 5-qadam — demoda 3 oydan ko'proq savdo qilgan va bu istisnoni savdo rejasiga oldindan yozib qo'yganlar uchun.

1. **13:00 UTC gacha (Toshkentda 18:00)** — ochiq pozitsiyalarni tekshiring. Bor bo'lsa — yoping yoki kamaytiring. Stopni uzoqlashtirmang.
2. **13:00–13:30 UTC (Toshkentda 18:00–18:30)** — yangi pozitsiya ochmaslik. Spred allaqachon kengaymoqda.
3. **13:30 UTC (Toshkentda 18:30)** — HECH NARSA QILMAYSIZ. Ma'lumotlarga qarang.
4. **13:30–14:00 UTC (Toshkentda 18:30–19:00)** — kutasiz: «birinchi shakeout» (teskari tomonga soxta harakat) o'tadi va ikkinchi harakat boshlanadi.
5. **14:00 UTC dan keyin (Toshkentda 19:00)** — **ikkinchi** harakat yo'nalishida pullback da Limit order bilan kirasiz.
6. **SL** — relizdan keyin dastlabki 10 daqiqaning pasti/yuqorisidan nariroqda.
7. **TP** — SLning 1,5–2 barobari (min RR 1:1,5, maqsad 1:2).

!!! success "Muvaffaqiyatli NFP namunasi"
    ```
    NFP: haqiqiy 250K, prognoz 180K (USD uchun kuchli ijobiy)
    EUR/USD 10 soniyada 1.0850 dan 1.0790 ga tushadi
    1.0810 gacha qaytish (yuqoriga shakeout)
    1.0808 da Sell Limit bilan kiramiz
    SL = 1.0845 (shakeout maksimumidan yuqori), TP = 1.0752
    Xavf 37 pip, maqsad 56 pip (RR ≈ 1:1.5)
    ```

---

## 6. FOMC (Fed majlisi) taktikasi

FOMC — **yiliga 8 marta**, odatda chorshanba. Qaror qishda 19:00 UTC = Toshkentda 00:00 da (allaqachon payshanba),
yozda 18:00 UTC = Toshkentda 23:00 da chiqadi. Matbuot anjumani — qarordan 30 daqiqa keyin.

### Uch reaktsiya stsenariysi:

| Stsenariy | Nima bo'ldi | USD reaktsiyasi |
|---|---|---|
| **Hawkish kutilmagan natija** | Stavka prognozdan yuqori ko'tarildi yoki ritorika qattiq | USD kuchayadi |
| **Dovish kutilmagan natija** | Stavka tushirildi yoki kelajakdagi tushirish ishoralari | USD zaiflashadi |
| **Kutilgandek** | Stavka va ritorika prognoz bo'yicha | USD neytral yoki «yangilikda sot» |

### Matbuot anjumanining o'ziga xosligi:

Birinchi reaktsiya (darhol) — **stavka qarorining o'ziga**.
Ikkinchi reaktsiya (30 daqiqadan keyin va undan so'ng) — **Fed raisining so'zlariga**.

Ba'zan ular **turli tomonga** ketadi: stavkani o'zgartirmadilar (neytral), lekin rais «tushirishga
tayyormiz» dedi → USD tushadi.

!!! tip "FOMC ni qanday savdo qilish"
    Qaror lahzasida savdo qilish shart emas. Eng yaxshi vaqt — matbuot anjumanidan **30 daqiqa keyin yoki undan kechroq**,
    bozor ma'lumotni hazm qilgach. Spred normallanadi, yo'nalish ko'rinadi.

---

## 7. Yangiliklar savdosida Stop-Loss

Kengaygan spred = **SL narxga yetishidan oldin ishga tushishi mumkin**.

```
Sell kirish 1.0830, SL 1.0850 da turibdi (kirishdan 20 pip yuqori)
Yangilik paytida spred 6 pip: Bid = 1.0846, Ask = 1.0852
Sell Ask bo'yicha yopiladi → grafik (Bid) 1.0850 ga yetmagan bo'lsa ham, SL ishga tushadi
Keyin narx 1.0760 ga tushdi — lekin siz allaqachon pozitsiyasiz
```

### Yangiliklar uchun SL qoidalari:

1. Yangilikdan oldin **ochiq savdoning stopini uzoqlashtirmang** — pozitsiyani yoping yoki kamaytiring. Relizdan keyin kirsangiz, SLni boshidanoq odatdagidan 1,5 barobar keng qo'ying va puldagi xavf oshmasligi uchun lotni kamaytiring
2. **SLni hech qachon to'g'ridan-to'g'ri darajaga qo'ymang** — faqat undan nari (+3–5 pip bufer)
3. **OCO** — ikkala tomonni qo'ysangiz, ikkovi ham SL ga ega bo'lishi kerak
4. **«Yaxshi» bajarilishni kutmang** — keng spredda haqiqatni qabul qiling

---

## 8. Kirishdan oldingi tekshiruv ro'yxati

- [ ] Keyingi 4 soat uchun iqtisodiy kalendarni tekshirdimmi?
- [ ] Ochiq pozitsiyalarni yopdimmi yoki kamaytirdimmi? (Stopni uzoqlashtirmayman)
- [ ] Prognozni va qaysi raqam «yaxshi» yoki «yomon» ekanligini bilamanmi?
- [ ] Relizdan keyin kirish oldidan 30 daqiqa kutyapmanmi?
- [ ] SLim kengaygan spredni hisobga oladimi (oddiy spredning +30–50%)?
- [ ] Pozitsiya hajmim kamaytirilganmi (bitimga hisobning maksimal 0,5%)?
- [ ] Narx boshqa tomonga ketsa «B rejam» bormi?

!!! quote "Tajribali treyderning qoidasi"
    *«Har bir yangilikni savdo qilish shart emas. Eng yaxshi savdo — o'tkazib yuborgan savdongiz,
    hisobingizni quritgan savdongiz emas.»*

!!! tip "O'zingizni sinang"
    Protokolni oltita real vaziyatda sinab ko'ring — CPI va NFP dan 2015-yilgi
    Shveytsariya markaziy banki qaroriga qadar: [yangiliklar simulyatori](../tools/news-simulator.md).

---


---

<div id="chapter-quiz" data-quiz-key="news-trading-protocol"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Pozitsiya ochiq, kalendar esa 20 daqiqadan keyin «qizil» yangilikni ko'rsatmoqda. Protokol bo'yicha harakat?",
    "options": [
      "Lotni ikki baravar qilish",
      "Hech narsa qilmaslik",
      "Pozitsiyadan chiqish yoki uni zararsizlikka o'tkazish",
      "Boshqa tomonga burilish"
    ],
    "answer": 2,
    "explain": "Qizil hodisalar bozorni kengayuvchi spred bilan 50–300+ pips siljitadi — pozitsiya yopiladi yoki zararsizlikka o'tkaziladi, yangisi ochilmaydi."
  },
  {
    "q": "Kuchli reliz paytida spredga nima bo'ladi?",
    "options": [
      "Nolgacha torayadi",
      "Kengayadi: pipsning uchidan 20–50 pipsgacha",
      "O'zgarmaydi",
      "Umuman yo'qoladi"
    ],
    "answer": 1,
    "explain": "Likvidlik yo'qoladi, brokerlar orderlarni kitobdan olib tashlaydi — spred sakraydi, market-orderlar slippage bilan bajariladi."
  },
  {
    "q": "Katta yangiliklarda savdo qilish bo'yicha yangi boshlovchiga tavsiya:",
    "options": [
      "Maksimal lot bilan savdo — harakat kafolatlangan",
      "NFPda faqat SELL",
      "Narx tezkor bo'lganda reliz soniyasida kirish",
      "Relizdan 30 daqiqa oldin va 30 daqiqa keyin savdo ochmaslik"
    ],
    "answer": 3,
    "explain": "Yangiliklar — ekstremal volatillik, geplar va slippage. Avval demo va kuzatuv, jang emas."
  }
]
</script>

*← [Savdo sessiyalari](trading-sessions.uz.md) · [Texnik tahlil →](../docs/technical-analysis.uz.md)*
