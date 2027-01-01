---
widgets: [chapter-quiz]
---

# 📡 Yangiliklar asosida savdo — xavfsiz kirish protokoli

!!! abstract "Nima uchun bu muhim"
    Yangilik — pozitsion treyder uchun **eng xavfli lahza**, impuls bilan ishlaydigan treyder
    uchun esa **eng yaxshi lahza**. Zarar bilan foyda orasidagi farq — **protokol**: NIMA bilan
    va QANDAY savdo qilishni, QACHON esa umuman savdo qilmaslikni bilish.

!!! danger "Xavf haqida ogohlantirish"
    Yangiliklar asosida savdo **haddan tashqari keskin tebranish**, spredning kengayishi, sirpanish
    va geplar bilan bog'liq. Yirik yangilikdan (NFP, stavka, CPI) **30 daqiqa oldin va 30 daqiqa
    keyin yangi savdo ochmang**. Allaqachon ochiq savdoni oldindan yoping yoki kamaytiring, stopni
    esa uzoqlashtirmang. Demo-hisobda 3+ oylik tajribangiz bo'lmaguncha yangiliklarda umuman savdo qilmang.

---

## Mundarija

1. [Nima uchun yangiliklar bozor uchun shunchalik xavfli](#1-nima-uchun-yangiliklar-bozor-uchun-shunchalik-xavfli)
2. [Iqtisodiy taqvim — o'qish usuli](#2-iqtisodiy-taqvim--oqish-usuli)
3. [Asosiy voqealar — muhimlik ierarxiyasi](#3-asosiy-voqealar--muhimlik-ierarxiyasi)
4. [Xavfsiz yangiliklar savdo strategiyalari](#4-xavfsiz-yangiliklar-savdo-strategiyalari)
5. [NFP taktikasi](#5-nfp-taktikasi)
6. [FOMC (Fed majlisi) taktikasi](#6-fomc-fed-majlisi-taktikasi)
7. [Yangiliklar savdosida Stop-Loss](#7-yangiliklar-savdosida-stop-loss)
8. [Kirishdan oldingi tekshiruv ro'yxati](#8-kirishdan-oldingi-tekshiruv-royxati)

---

## 1. Nima uchun yangiliklar bozor uchun shunchalik xavfli

Asosiy ma'lumotlar e'lon qilinganda quyidagilar sodir bo'ladi:

1. **Algoritmik treyderlar** (HFT-botlar) ma'lumotni **millisekundlarda** o'qiydi va kotirovkalarni bir zumda o'zgartiradi
2. **Spred kengayadi** — ba'zi juftliklarda yangilik chiqqan paytda 0,5 pipdan 20–50 pipgacha
3. **Likvidlik yo'qoladi** — brokerlar savdoning «noto'g'ri» tomonida qolmaslik uchun orderlarini stakandan olib tashlaydi
4. **Sirpanish (slippage)** — Market-orderlar siz kutgandan 5–30 pip yomonroq bajariladi

```
Misol: NFP prognozdan ancha kuchli chiqdi
Relizdan oldin: EUR/USD bid/ask = 1.08450 / 1.08453 (spred 0.3 pip)
Reliz lahzasi: spred 1.07900 / 1.09000 ga kengayadi (!!!!)
2–3 soniyadan keyin: 1.07980 / 1.07990 — bozor yangi narxni «topdi»
```

Agar 1.08100 da Sell-stop turgan bo'lsa — u 1.07920 da bajariladi (18 pip sirpanish).

---

## 2. Iqtisodiy taqvim — o'qish usuli

Asosiy manbalar (bepul, tarix va prognozlar bilan):
- **Forex Factory** (forexfactory.com) — sohadagi standart
- **Investing.com** — mamlakat bo'yicha filtrlar bilan
- **Dailyfx.com** — tahlil bilan

### Forex Factory rang ma'nolari:

| Rang | Muhimlik | Nima qilish kerak |
|---|---|---|
| 🔴 Qizil | Yuqori — bozor 50–300+ pip harakat qilishi mumkin | **Pozitsiyalarni yoping** yoki kirmang |
| 🟠 To'q sariq | O'rta — 10–50 pip harakat | Ehtiyot bo'ling, hajmni kamaytiring |
| 🟡 Sariq | Past — 10 pipdan kam | Odatda e'tiborsiz qoldirish mumkin |

### Taqvimdagi uch raqam:

```
Voqea: Non-Farm Payrolls (NFP)
Oldingi: 175K  ← o'tgan oy (qayta ko'rib chiqilishi mumkin)
Prognoz: 180K  ← analitiklar konsensusi
Haqiqiy: 220K  ← reliz paytida paydo bo'ladi
```

**Bozor reaksiyasi mantiqi:**
- Haqiqiy >> Prognoz → **ijobiy kutilmagan natija** → mamlakat valyutasi kuchayadi
- Haqiqiy << Prognoz → **salbiy kutilmagan natija** → mamlakat valyutasi zaiflashadi
- Haqiqiy ≈ Prognoz → reaksiya kuchsiz yoki «sell the news» (yangilik chiqqach sotish)

!!! warning "«Buy the rumor, sell the news» — mish-mishda ol, yangilikda sot"
    Bozor ko'pincha kutilgan ma'lumotlarni narxga **allaqachon kiritgan** bo'ladi.
    NFP aynan prognozdagidek chiqsa, reaksiya bo'lmasligi yoki teskari bo'lishi mumkin
    (foydani yopish).

---

## 3. Asosiy voqealar — muhimlik ierarxiyasi

### 1-daraja (🔴🔴🔴 — pozitsiyalarni albatta yoping)

| Voqea | Valyuta | Qachon chiqadi | Kutilgan harakat |
|---|---|---|---|
| **NFP** (Non-Farm Payrolls) | USD | Har oyning 1-juma kuni | 80–200 pip |
| **FOMC foiz stavkasi qarori** | USD | Yiliga 8× | 100–300 pip |
| **FOMC Matbuot anjumani** | USD | Yiliga 8× | 50–150 pip |
| **ECB stavka qarori** | EUR | Yiliga 8× | 80–200 pip |
| **BoE stavka qarori** | GBP | Yiliga 8× | 80–200 pip |
| **AQSh CPI** (inflyatsiya) | USD | Har oy | 50–150 pip |
| **AQSh GDP** (YaIM) | USD | Har chorak | 30–100 pip |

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
2. 30 daqiqa kutasiz (spred o'z holiga qaytadi, shovqin tinadi)
3. Impuls YO'NALISHINI aniqlaysiz
4. Impuls yo'nalishida orqaga chekinishda kirasiz (Limit order)
5. SL — birinchi 5 daqiqaning qarama-qarshi ekstremumi orqasida
```

Afzalligi: sirpanish xavfi kamroq, prognozga emas, chiqqan natijaga qarab savdo qilasiz.

### B-strategiya: Yangilik oldidan Straddle

```
1. Yangilikdan 30 daqiqa oldin bozor yon harakatga o'tadi (consolidation)
2. Yon harakat USTIGA Buy Stop + PASTIGA Sell Stop qo'yasiz
3. Narx istalgan tomonga yorib o'tadi — orderlardan biri ishga tushadi
4. Ikkinchisini qo'lda bekor qilasiz yoki OCA (One Cancels All) qo'yasiz
```

!!! warning "Straddle xavfi"
    Agar ikkala order ham ishga tushsa (avval bir tomonga yorib o'tish, keyin burilish) — zarar × 2.
    Har bir order uchun **SL o'rnating**. Keng spredli juftliklarda ishlatmang.

    Bu sxema «30 daqiqa oldin va 30 daqiqa keyin» qoidasini buzadi: savdo aynan yangilik
    lahzasida ochiladi. Yangi boshlovchiga to'g'ri kelmaydi — u bu yerda tushunish uchun,
    takrorlash uchun emas.

### C-strategiya: Markaziy bank siklida pozitsion savdo (ilg'or daraja)

Agar Fed bir necha oydan beri stavkani oshirayotgan bo'lsa → USD ning ko'tarilish trendi barqaror bo'ladi.
Har bir majlisda savdo qilish shart emas — stavkalar **trendi yo'nalishida** savdo qilish kifoya.

---

## 5. NFP taktikasi

NFP — AQShning eng muhim oylik hisoboti. **Har oyning birinchi juma kuni** e'lon qilinadi: qishda 13:30 UTC = Toshkentda 18:30, yozda 12:30 UTC = Toshkentda 17:30.

### NFP atrofida EUR/USD o'zini qanday tutadi:

```
30 daqiqa oldin: yon harakat, kam hajm, spred kengaya boshlaydi
Reliz paytida: 1–3 soniyada 50–200 pip harakat
1–5 daqiqadan keyin: dastlabki harakatning 30–50% ini qaytarib oladi (shakeout)
15–30 daqiqadan keyin: kunning haqiqiy trendi shakllanadi
```

### NFP protokoli:

Quyidagi soatlar qishki. Yozda hammasi bir soat oldin.

NFP juma kuni chiqadi, chek-list bo'yicha esa yangi boshlovchi juma kuni Toshkent vaqti bilan 18:00 dan keyin savdo ochmaydi. Shuning uchun yangi boshlovchi bu yerda faqat kuzatadi. 5-qadam — demoda 3 oydan ko'proq savdo qilgan va bu istisnoni savdo rejasiga oldindan yozib qo'yganlar uchun.

1. **13:00 UTC gacha (Toshkentda 18:00)** — ochiq pozitsiyalarni tekshiring. Bor bo'lsa — yoping yoki kamaytiring. Stopni uzoqlashtirmang.
2. **13:00–13:30 UTC (Toshkentda 18:00–18:30)** — yangi pozitsiya ochmang. Spred allaqachon kengaymoqda.
3. **13:30 UTC (Toshkentda 18:30)** — HECH NARSA QILMAYSIZ. Ma'lumotlarga qarang.
4. **13:30–14:00 UTC (Toshkentda 18:30–19:00)** — kutasiz: «birinchi shakeout» (teskari tomonga soxta harakat) o'tadi va ikkinchi harakat boshlanadi.
5. **14:00 UTC dan keyin (Toshkentda 19:00)** — **ikkinchi** harakat yo'nalishida orqaga chekinishda Limit order bilan kirasiz.
6. **SL** — yangilikdan keyingi dastlabki 10 daqiqaning minimumidan pastda / maksimumidan yuqorida.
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

### Uch reaksiya ssenariysi:

| Ssenariy | Nima bo'ldi | USD reaksiyasi |
|---|---|---|
| **Hawkish Surprise** | Stavka kutilganidan ko'proq oshirildi yoki bayonot qattiq bo'ldi | USD kuchayadi |
| **Dovish Surprise** | Stavka tushirildi yoki tez orada tushirilishiga ishora qilindi | USD zaiflashadi |
| **As Expected** | Stavka ham, bayonot ham aynan prognozdagidek | USD deyarli o'zgarmaydi yoki «sell the news» |

### Matbuot anjumanining o'ziga xosligi:

Birinchi reaksiya (darhol) — **stavka qarorining o'ziga**.
Ikkinchi reaksiya (30 daqiqadan keyin va undan so'ng) — **Fed raisining so'zlariga**.

Ba'zan ular **turli tomonga** ketadi: stavkani o'zgartirmadilar (neytral), lekin rais «tushirishga
tayyormiz» dedi → USD tushadi.

!!! tip "FOMC kuni qanday yo'l tutish kerak"
    Qaror chiqqan lahzada savdo qilish shart emas. Eng yaxshi vaqt — matbuot anjumanidan **30 daqiqa keyin yoki undan kechroq**,
    bozor ma'lumotni hazm qilgach. Bu paytga kelib spred o'z holiga qaytadi, trend ko'rinadi.

---

## 7. Yangiliklar savdosida Stop-Loss

Spred kengaysa, **narx SL ga yetmasdan turib ham SL ishga tushishi mumkin**.

```
Sell kirish 1.0830, SL 1.0850 da turibdi (kirishdan 20 pip yuqori)
Yangilik paytida spred 6 pip: Bid = 1.0846, Ask = 1.0852
Sell Ask bo'yicha yopiladi → grafik (Bid) 1.0850 ga yetmagan bo'lsa ham, SL ishga tushadi
Keyin narx 1.0760 ga tushdi — lekin siz allaqachon pozitsiyasiz
```

### Yangiliklar uchun SL qoidalari:

1. Yangilikdan oldin **ochiq savdoning stopini uzoqlashtirmang** — pozitsiyani yoping yoki kamaytiring. Relizdan keyin kirsangiz, SLni boshidanoq odatdagidan 1,5 barobar keng qo'ying va puldagi xavf oshmasligi uchun lotni kamaytiring
2. **SLni hech qachon to'g'ridan-to'g'ri darajaga qo'ymang** — faqat undan nari (+3–5 pip bufer)
3. **OCO (One Cancels Other)** — bir vaqtda ikkala tomonga order qo'ysangiz, ikkovi ham SL ga ega bo'lishi kerak
4. **«Yaxshi» narxda bajarilishini kutmang** — spred kengayganda bor narxga ko'ning

---

## 8. Kirishdan oldingi tekshiruv ro'yxati

- [ ] Keyingi 4 soat uchun iqtisodiy taqvimni tekshirdimmi?
- [ ] Ochiq pozitsiyalarni yopdimmi yoki kamaytirdimmi? (Stopni uzoqlashtirmayman)
- [ ] Prognozni va qaysi raqam «yaxshi» yoki «yomon» ekanligini bilamanmi?
- [ ] Yangilik chiqqach, kirishdan oldin 30 daqiqa kutyapmanmi?
- [ ] SLim kengaygan spredni hisobga oladimi (oddiy spredning +30–50%)?
- [ ] Hajm kamaytirilganmi (bitta savdoda ko'pi bilan depozitning 0,5% i)?
- [ ] Narx boshqa tomonga ketsa «B rejam» bormi?

!!! quote "Tajribali treyderning qoidasi"
    *«Har bir yangilikda savdo qilish shart emas. Hisobni quritgan savdodan ko'ra
    o'tkazib yuborilgan savdo yaxshi.»*

!!! tip "O'zingizni sinang"
    Protokolni oltita real vaziyatda sinab ko'ring — CPI va NFP dan tortib 2015-yilgi
    Shveytsariya markaziy banki qarorigacha: [yangiliklar simulyatori](../tools/news-simulator.md).

---


---

<div id="chapter-quiz" data-quiz-key="news-trading-protocol"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Pozitsiya ochiq, taqvim esa 20 daqiqadan keyin «qizil» yangilikni ko'rsatmoqda. Protokol bo'yicha harakat?",
    "options": [
      "Urib ketmasligi uchun stopni uzoqroq surish",
      "Kutilayotgan yangilik tomoniga hajm qo'shish",
      "Pozitsiyani yopish yoki zararsizlikka o'tkazish",
      "Hech narsani o'zgartirmaslik: stop zararni cheklagan"
    ],
    "answer": 2,
    "explain": "Qizil hodisalar bozorni kengayuvchi spred bilan 50–300+ pips siljitadi — pozitsiya yopiladi yoki zararsizlikka o'tkaziladi, yangisi ochilmaydi."
  },
  {
    "q": "Kuchli reliz paytida spredga nima bo'ladi?",
    "options": [
      "Torayadi: bozorga juda ko'p order keladi",
      "Kengayadi: pips ulushidan 20–50 pipsgacha",
      "O'zgarmaydi: uni broker belgilab qo'ygan",
      "Kengayadi, lekin ko'pi bilan bir pipsga"
    ],
    "answer": 1,
    "explain": "Likvidlik yo'qoladi, brokerlar orderlarni kitobdan olib tashlaydi — spred sakraydi, market-orderlar slippage bilan bajariladi."
  },
  {
    "q": "Katta yangiliklarda savdo qilish bo'yicha yangi boshlovchiga tavsiya:",
    "options": [
      "Narx tez harakatlanganda birinchi soniyada kirish",
      "Oldindan narxning ikki tomoniga order qo'yib chiqish",
      "Kengroq stop bilan odatdagi lotda savdo qilish",
      "30 daqiqa oldin va 30 daqiqa keyin savdo ochmaslik"
    ],
    "answer": 3,
    "explain": "Yangiliklar — ekstremal volatillik, geplar va slippage. Avval demo va kuzatuv, jang emas."
  }
]
</script>

*← [Savdo sessiyalari](trading-sessions.uz.md) · [Texnik tahlil →](../docs/technical-analysis.uz.md)*
