---
widgets: [chapter-quiz]
---

# ⚙️ Brokerning haqiqiy mexanikasi — «sahna ortida» nima bo'ladi

!!! abstract "Nima uchun bu muhim"
    Ko'pchilik yangi boshlovchilar shunday o'ylaydi: «EUR/USD sotib oldim — bozor reaksiya
    ko'rsatdi». Haqiqatda sizning orderingiz «bozorga» hech qachon yetib bormasligi mumkin —
    broker savdoning qarama-qarshi tomonini o'zi olishi mumkin. Buni bilsangiz, **sirpanish
    (slippage), rekvotalar va spred kengayishi** qayerdan kelishini tushunasiz va reklamaga emas, haqiqiy shartlarga
    qarab broker tanlaysiz.

> **Ta'lim materiali.** Tavsiflangan mexanizmlar — sanoatning umumiy ma'lum faktlari,
> muayyan brokerlar haqidagi da'volar emas.

---

## Mundarija

1. [Ikki bajarish modeli: MM va ECN/STP](#1-ikki-bajarish-modeli-mm-va-ecnstp)
2. [Sirpanish (slippage): qayerdan va nima uchun](#2-sirpanish-slippage-qayerdan-va-nima-uchun)
3. [Rekvota (requote) — bu nima va undan qanday qochish](#3-rekvota-requote--bu-nima-va-undan-qanday-qochish)
4. [Spred: Qat'iy va suzuvchi](#4-spred-qatiy-va-suzuvchi)
5. [Svop — pozitsiyani kechasi ushlab turishning narxi](#5-svop--pozitsiyani-kechasi-ushlab-turishning-narxi)
6. [Marja va Margin Call: mexanika](#6-marja-va-margin-call-mexanika)
7. [Haqiqiy manfaatlar to'qnashuvi](#7-haqiqiy-manfaatlar-toqnashuvi)
8. [Brokerni obyektiv mezonlar bo'yicha qanday tanlash](#8-brokerni-obyektiv-mezonlar-boyicha-qanday-tanlash)

---

## 1. Ikki bajarish modeli: MM va ECN/STP

### Market Maker (MM) — «Oshxona»

Broker **sizning savdongizning qarama-qarshi tomonini o'zi oladi**. Siz EUR/USD sotib oldingiz — broker sotdi.

```
Siz: Buy 0.1 lot EUR/USD 1.08463 da
Broker ichida: 0.1 lot «sotish» ni qabul qildi

Broker bu risk bilan nima qilishi mumkin:
A) Likvidlik provayderida xedjlaydi (halol MM)
B) Xedjlamaydi va yutqazishingizga «umid qiladi» (manfaatlar to'qnashuvi)
```

**MM broker belgilari:**
- Qat'iy spred (EUR/USD da kechasi ham 2–3 pip)
- Tez bozorda rekvotalar
- Minimal depozit $10–50
- «Instant Execution»

### ECN (Elektron aloqa tarmog'i)

Sizning orderingiz **haqiqatan bozorga chiqadi** — banklar, boshqa brokerlar va institutsional
o'yinchilardan iborat likvidlik havzasiga.

```
Siz: Buy 0.1 lot EUR/USD
Broker: ECN platformasiga yuboradi
ECN: sotuvchi topadi (boshqa treyder, bank, LP)
Bajarish: eng yaxshi mavjud narx bo'yicha
```

**ECN broker belgilari:**
- Suzuvchi spred (0,0 pipdan boshlab + lotiga $3–5 komissiya)
- Rekvotalar yo'q (har doim Market Execution)
- Minimal depozit $200–1000
- Shaffof narx belgilash

### STP (To'g'ridan-to'g'ri o'tkazish)

Gibrid: orderlar avtomatik ravishda likvidlik provayderiga o'tadi, lekin broker komissiya
o'rniga **spredga ustama** qo'shishi mumkin.

| Mezon | Market Maker | ECN/STP |
|---|---|---|
| Bajarish | Instant / Requote | Market (rekvotasiz) |
| Spred | Qat'iy, keng | Suzuvchi, tor + komissiya |
| Manfaatlar to'qnashuvi | Mumkin | Minimal |
| Minimal depozit | Past ($10–100) | Yuqoriroq ($200+) |
| Kim uchun | Ta'lim, kichik hisoblar | Faol savdo |

---

## 2. Sirpanish (slippage): qayerdan va nima uchun

**Sirpanish (slippage)** — order yuborilgan paytdagi narx va bajarish narxi o'rtasidagi farq.

### Sabablari:

1. **Tezlik**: bozor orderingiz yetib borguncha tezroq harakat qiladi (10–100 ms)
2. **Likvidlik**: katta hajmda bir narxda yetarli kontragent yo'q
3. **Volatillik**: yangiliklar paytida narx millisekundlar ichida bir necha tikka sakraydi

```
Ijobiy sirpanish misoli (siz foydasiga):
Buy Market 1.08463 da yuborildi
1.08459 da bajarildi → 0,4 pip yaxshiroq
(ECN da bu order yo'lda bo'lgan paytda narx SIZGA FOYDALI tomonga harakat qilganda bo'ladi)

Salbiy sirpanish misoli (zarar):
Buy Market 1.08463 da yuborildi
1.08481 da bajarildi → 1,8 pip yomonroq
(Order bajarilayotganda narx sakrab ketdi)
```

### Sirpanishni qanday kamaytirish mumkin:

- **Likvid vaqtlarda** savdo qiling (London/Nyu-York, Osiyo sessiyasi emas)
- **Market o'rniga Limit** ishlating — narxni kafolatlaydi, lekin bajarilishni emas
- **Yangiliklar chiqishi paytida Market** ishlatmang
- Brokerning **bajarish sifati hisobotlarida** o'rtacha sirpanishni tekshiring

---

## 3. Rekvota (requote) — bu nima va undan qanday qochish

**Rekvota (requote)** — broker sizning narxingizni rad etib, boshqa narx taklif qiladi.

```
1.08463 da «Buy» ni bosdingiz
Oyna: «Narx o'zgardi. Yangi narx: 1.08471. Qabul qilasizmi?»
```

Bu MM brokerlarda **Instant Execution** uchun odatiy holat. Market Execution da rekvotalar
yo'q — order har doim bajariladi, lekin bozor narxida.

### Rekvotalardan qanday qochish:

1. **Market Execution** bilan ishlaydigan broker tanlang
2. **Yangiliklar chiqishi lahzasida Market** ishlatmang
3. Statistikani tekshiring: brokerlar rekvotalar foizini e'lon qilishi shart

---

## 4. Spred: Qat'iy va suzuvchi

**Spred** — Ask (sotib olish) va Bid (sotish) o'rtasidagi farq. Bu — treyderning asosiy «solig'i».

```
EUR/USD: Bid = 1.08450, Ask = 1.08453
Spred = 0,3 pip (yoki 0,1 lot uchun $0,30)
```

### Spred qachon kengayadi:

| Vaqt / Voqea | EUR/USD spredi |
|---|---|
| London+NY kesishishi (qishda 13:00–17:00 UTC = Toshkentda 18:00–22:00, yozda bir soat oldin) | 0,1–0,5 pip |
| Osiyo sessiyasi | 0,5–1,5 pip |
| 🔴 yangilikdan 5 daqiqa oldin/keyin | 3–50+ pip |
| Juma kechqurun / dam olish kunlari | 2–5 pip |
| Hafta boshlanishi (yakshanba 22:00 UTC = Toshkentda dushanba 03:00, yozda bir soat oldin) | 5–15 pip |

### Spredning haqiqiy narxi

```
Strategiya: kuniga 10 savdo, 0,1 lot EUR/USD, spred = 0,5 pip
Bir savdoda spred narxi = 0,5 pip × $1 = $0,50
Kuniga = $0,50 × 10 = $5,00
Oyiga (22 kun) = $110,00
```

Bu har bir savdoda **nolga chiqish narxi**: nolga qaytish uchun narx hech bo'lmaganda
spredcha yurishi kerak.

---

## 5. Svop — pozitsiyani kechasi ushlab turishning narxi

**Svop (Rollover)** — **pozitsiyani server yarim kechasidan o'tkazib saqlash uchun** olinadigan
to'lov yoki qo'shiladigan pul. Bu Nyu-York vaqti bilan 17:00: qishda 22:00 UTC = Toshkentda 03:00, yozda 21:00 UTC = Toshkentda 02:00.

Mantiq: siz bir valyutani ushlab turibsiz, boshqasini esa «qarzga olgansiz». Bu ikki valyuta
foiz stavkalarining farqi — svop shu.

```
Long EUR/USD (EUR ushlab turibsiz, USD qarzga olgansiz):
EUR stavkasi = 4,0%, USD stavkasi = 5,5%
4,0% olasiz, 5,5% to'laysiz
Svop = manfiy (siz to'laysiz)

Short EUR/USD (USD ushlab turibsiz, EUR qarzga olgansiz):
5,5% olasiz, 4,0% to'laysiz
Svop = musbat (sizga qo'shiladi)
```

### Chorshanba kuni uch baravar svop

Forex bozorida hisob-kitob T+2 (ikki ish kuni) bo'yicha ketadi. Chorshanba kuni 22:00 UTC dan (yozda 21:00) o'tkazib saqlangan pozitsiya
uch kunlik svop oladi (chorshanba + shanba + yakshanba). Skalperlar uchun muhim.

!!! warning "Ekzotik juftliklarda svop"
    USD/TRY, USD/ZAR, USD/BRL kabi juftliklarda longlar uchun svop **kuniga lotiga −$10–30**
    ga yetishi mumkin. 10+ kun ushlab turilsa, narx qimirlamasa ham sezilarli zarar bo'ladi.

### Svopsiz hisoblar (islomiy)

Brokerlar musulmonlar uchun **svopsiz** hisoblar taklif qiladi. Lekin odatda pozitsiya
3+ kun ushlansa, svop o'rniga **ma'muriy to'lov** oladi. Har doim haqiqiy shartlarni tekshiring.

---

## 6. Marja va Margin Call: mexanika

**Marja** — pozitsiya ochilganda broker bloklab qo'yadigan garov.

```
Hisob: $1000, kredit yelkasi (leverage) 1:100, 0,1 lot EUR/USD ochasiz
Pozitsiya qiymati = 10 000 EUR ≈ $10 800
Marja = $10 800 / 100 = $108 → broker $1000 dan $108 ni bloklaydi
Erkin marja = $1000 − $108 = $892
```

### Margin Call va Stop Out

| Daraja | Nima bo'ladi |
|---|---|
| **Margin Call** (~100% marja darajasi) | Broker ogohlantiradi: hisobni to'ldiring |
| **Stop Out** (~50% marja darajasi) | Broker pozitsiyalarni majburiy yopadi |

```
Stop Out misoli:
Marja = $108, Stop Out 50% da
Stop Out triggeri = $108 × 50% = $54 equity
Pozitsiyadagi zarar = $946 ($1000 dan $54 qoldi)
→ Broker pozitsiyani majburiy yopadi
```

!!! danger "Barcha ochiq pozitsiyalar marjasini hisobning 20% idan oshirmang"
    Yuqoridagi misolda $1000 dan $108 band, ya'ni 10.8%: zaxira bor. 20 dan 50% gacha — yuklama
    allaqachon yuqori, 50% dan ko'pi — Stop Out ga to'g'ri yo'l. Lekin marja risk hisobining o'rnini bosmaydi:
    hajmni stop va bir savdoga 0.5% riskdan hisoblang. O'zingizni tekshiring — [marja kalkulyatori](../tools/margin-calculator.md).

---

## 7. Haqiqiy manfaatlar to'qnashuvi

### «B-kitob» va «A-kitob»

Har bir brokerda mijozlarning ichki bo'linishi bor:

**A-kitob** — foydali, tajribali treyderlar. Ularning orderlari haqiqiy bozorga chiqadi.
Broker komissiya/spreddan daromad oladi.

**B-kitob** — chakana treyderlarning aksariyati. Ularning orderlari **bozorga chiqmaydi** —
broker savdoni o'zi «oladi». Siz yutqazganingizda → broker daromad oladi.

```
Statistika: chakana treyderlarning 70–80% i pul yo'qotadi.
B-kitobli MM broker uchun bu degani:
Broker foydasi ≈ mijozlar zararlari (bozorga chiqmasdan)
```

!!! warning "Bu MM brokerlar «aldaydi» degani emas"
    Litsenziyalangan MM broker narxlarni o'z xohishicha siljita olmaydi —
    ular likvidlik provayderlarining kotirovkalarini ko'rsatadi. To'qnashuv **motivatsiyada**:
    MM uchun siz yutqazganingiz foydali. ECN sizning natijangizga befarq (hajmdan daromad oladi).

### Halol brokerni qanday ajratish mumkin

1. **Litsenziya** — FCA (Buyuk Britaniya), ASIC (Avstraliya), CySEC (Kipr), Rossiya va Qozog'iston
   markaziy banklari. Litsenziya yo'q = ofshor = pulni butunlay yo'qotish xavfi.
2. **Bajarish sifati hisobotlari** — FCA sirpanish statistikasini oshkor qilishni talab qiladi.
3. **Hisoblarning ajratilishi** — mijozlar puli broker mablag'idan alohida saqlanadi.
4. **Mustaqil sharhlar** — Trustpilot, WikiFX, treyderlar forumlari.

---

## 8. Brokerni obyektiv mezonlar bo'yicha qanday tanlash

| Mezon | Qizil bayroq | Yaxshi belgi |
|---|---|---|
| Litsenziya | Yo'q / ofshor Vanuatu/Beliz | FCA, ASIC, CySEC, FSA |
| EUR/USD spredi | Ish vaqtida > 2 pip | < 0,5 pip (ECN) yoki < 1 pip (MM) |
| Bajarish | Rekvotalar, spredni majburiy kengaytirish | Market Execution, shaffof statistika |
| To'ldirish/yechib olish | > 3% komissiya, > 3 kun kechikish | 0% komissiya, 24 soat ichida yechib olish |
| Minimal depozit | Sababsiz > $1000 | Standart $100–500 |
| Qo'llab-quvvatlash | Bosim o'tkazadigan «menejerlar», qo'ng'iroqlar | Neytral qo'llab-quvvatlash |
| Bonuslar | «Depozitga 100% bonus» (ko'pincha yechib bo'lmaydi) | Bonussiz yoki shaffof shartlar |

!!! success "O'zbekistonlik yangi boshlovchilar uchun tavsiya"
    [O'zbekiston uchun brokerlar](../uz/brokers-uz.uz.md) sahifasiga qarang — u yerda
    VISA/Mastercard UZS orqali qulay to'ldirish va Telegramda qo'llab-quvvatlash
    bor brokerlar tanlangan.

---


---

<div id="chapter-quiz" data-quiz-key="broker-mechanics-101"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Long EUR/USD ushlab turibsiz: EUR stavkasi 4.0%, USD stavkasi 5.5%. Tungi svop qanday bo'ladi?",
    "options": [
      "Musbat: stavkalar farqi hisobga qo'shiladi",
      "Manfiy: stavkalar farqi hisobdan yechiladi",
      "Nol: sotib olish va sotish bir-birini yopadi",
      "Har xil: uni broker spred orqali belgilaydi"
    ],
    "answer": 1,
    "explain": "Kichik stavkali valyutani (4.0%) ushlab, kattasini (5.5%) qarzga oldingiz — farqni siz to'laysiz. Short EUR/USD svopi musbat bo'lardi."
  },
  {
    "q": "Hisob $1000, kredit yelkasi 1:100, 0.1 lot EUR/USD (≈ $10 800) ochdingiz. Marjaga qancha pul bloklanadi?",
    "options": [
      "$10.80",
      "$108",
      "$1080",
      "Butun $1000 depozit"
    ],
    "answer": 1,
    "explain": "Marja = pozitsiya qiymati / kredit yelkasi = $10 800 / 100 = $108. Erkin marja — $892."
  },
  {
    "q": "Rekvotalar («narx o'zgardi, yangisini qabul qilasizmi?») — qaysi mexanika belgisi?",
    "options": [
      "ECN dagi Market Execution",
      "Har qanday tartibga solingan broker, istisnosiz",
      "Market-meykerdagi Instant Execution",
      "Swap-free hisoblar"
    ],
    "answer": 2,
    "explain": "Market Execution da rekvota yo'q — order har doim bozorda bajariladi. Rekvota — MM brokerdagi Instant Execution klassikasi."
  }
]
</script>

*← [Fundamental tahlil](fundamental-analysis-guide.uz.md) · [Order turlari →](order-types-mechanics.uz.md)*
