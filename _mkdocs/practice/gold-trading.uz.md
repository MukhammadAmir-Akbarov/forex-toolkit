---
widgets: [chapter-quiz]
---

# 🥇 Oltin savdosi (XAUUSD) — bilish kerak bo'lgan narsalar

!!! abstract "Nega oltin uchun alohida bob?"
    O'zbek va Markaziy Osiyo savdo hamjamiyatlarida **oltin (XAUUSD) — 1-juftlik**, g'arbiy darsliklar kabi EUR/USD emas.

    Tajribali treyderning 2 yillik real arxivini tahlil qilish natijasi: **barcha signallarning ~75% — XAUUSD**. Shuning uchun bu yerda — aynan oltin bo'yicha aniq ma'lumotlar.

---

## 📊 XAUUSD nima

- **XAU** — oltin belgisi (lot. *aurum* dan)
- **USD** — AQSh dollari
- **XAUUSD** — 1 untsiya oltinning dollar narxi

**Misol:** XAUUSD = 2150.50 degani — «1 untsiya oltin 2150.50 dollarga teng».

### Standart brokerlardagi (Exness, IC Markets, FxPro) kontrak hajmi:

| Lot | Untsiya | 1 pip qiymati (pip = 0.10) | Narxning $1 ga harakati |
|---|---|---|---|
| 0.01 (mikro) | 1 | **$0.10** | $1 |
| 0.1 (mini) | 10 | **$1** | $10 |
| 1.0 (standart) | 100 | **$10** | $100 |

!!! warning "Oltindagi pip ≠ forexdagi pip"
    EURUSD da 1 pip = 0.0001
    XAUUSD da 1 pip = **0.10 (narxda o'n sent)**

    Ko'pchilik brokerlarda oltindagi spred 2-4 pip, yangiliklar vaqtida — 10-20 pipgacha.

---

## 🧠 Oltinning xarakteri — forex valyutasidan farqli

Treyderlar amaliyotida xavfli fikr ham uchraydi:

> *«Тилланинг характери ва ундан фойдаланган ҳолда FULL MARGIN да кириш точкалари берилади.»*
>
> (≈ «Oltinning xarakterini bilsang, to'liq marja bilan ham kirsa bo'ladi».)

!!! danger "«FULL MARGIN» / to'liq marja — bu strategiya emas, hisobni yo'qotish yo'li"
    «To'liq marja bilan» kirish bitta savdoda depozitning o'nlab foizini xavfga qo'yish degani.
    Oltinning kunlik diapazoni 150-500 pip bo'lgani uchun sizga qarshi **bitta** harakat
    hisobni nolga tushiradi. Hech qanday «xarakterni bilish» xavf matematikasini bekor qilmaydi.

    Loyiha qoidasi o'zgarmaydi: **har savdoda xavf ≤ depozitning 1%**, pozitsiya hajmi esa
    «ishonch»dan emas, stop-lossdan hisoblanadi. Qarang:
    [qo'llanmadagi risk-menejment](../forex-guide.md) va
    [pozitsiya kalkulyatori](../tools/position-calculator.md). Yuqoridagi iqtibos
    **qilish mumkin bo'lmagan** ishga misol sifatida keltirilgan.

### Oltinga xos xususiyatlar (EUR/USD da yo'q):

| Xususiyat | EUR/USD | XAUUSD (Oltin) |
|---|---|---|
| Kunlik diapazon | 60-100 pip | **150-500 pip** |
| Yangiliklarga reaksiya (NFP, CPI, FOMC) | o'rtacha | **juda kuchli** |
| Geopolitikaga ta'siri | zaif | **kuchli** (urushlar, inqirozlar) |
| DXY (USD indeksi) bilan aloqa | **teskari**, juda kuchli | **teskari**, kuchsizroq |
| Kuchli soatlar (UTC, qishda; yozda bir soat oldin) | 08:00–17:00 (London) | **13:00–22:00** (Nyu-York) |
| Aksiyalar bilan korrelyatsiya | past | inqirozlarda **teskari** |
| Mavsumiyligi | zaif | **kuchli** (qish/bahorda kuchliroq) |

---

## 📅 Oltin qachon ko'proq harakat qiladi

### Hafta kunlari bo'yicha

2024 yil kanal statistikasidan:
- **Dushanba** — sekin boshlanish, tuzoqlar
- **Seshanba-Payshanba** — asosiy harakatlar
- **Juma** — NY yopilishiga qarab yuqori volatillik

### Sutkaning vaqti bo'yicha (UTC)

```mermaid
gantt
    title XAUUSD kunlik faolligi (UTC, qish)
    dateFormat HH:mm
    axisFormat %H:%M

    section Sessiyalar
    Osiyo (past faollik) :00:00, 08:00
    London (boshlanish) :crit, 08:00, 13:00
    London + NY (cho'qqi) :crit, 13:00, 17:00
    NY (davom) :17:00, 22:00
    NY yopilgandan keyin :22:00, 24:00
```

**Eng yuqori faollik:** London va Nyu-York bir vaqtda ishlayotganda — qishda 13:00–17:00 UTC = Toshkentda 18:00–22:00, yozda 12:00–16:00 UTC = Toshkentda 17:00–21:00.

### Yangiliklar bo'yicha (oltinni nima harakatlantiradi)

| Yangilik | Ta'sir | Qachon |
|---|---|---|
| **NFP** (Non-Farm Payrolls) | 🔴 Ulkan | Oyning 1-juma, qishda 13:30 UTC (Toshkentda 18:30), yozda 12:30 UTC (17:30) |
| **CPI** (AQSh inflyatsiyasi) | 🔴 Ulkan | ~10-15-sana, qishda 13:30 UTC (Toshkentda 18:30), yozda 12:30 UTC (17:30) |
| **FOMC** (Fed majlisi) | 🔴 Ulkan | Yiliga 8 marta, qishda 19:00 UTC (Toshkentda 00:00), yozda 18:00 UTC (23:00) |
| **Fed raisining nutqi** | 🔴 Ulkan | jadvalga ko'ra |
| **GDP** (AQSh YaIM) | 🟠 Kuchli | choraklik, qishda 13:30 UTC (Toshkentda 18:30), yozda 12:30 UTC (17:30) |
| **PPI** (AQSh PPI) | 🟡 O'rtacha | ~12-15-sana |
| **Core PCE** | 🟡 O'rtacha | ~25-30-sana |
| **ADP** (bandlik) | 🟢 Zaif | NFP dan bir kun oldin |

!!! warning "Oltin yangiliklari qoidasi"
    Qizil yangiliklar (NFP, CPI, FOMC) **30 daqiqa oldin** va **30 daqiqa keyin** — **qo'lda pozitsiya ochma**. Spred 10x gacha o'sishi mumkin, narx keskin harakat qilib qaytadi va barcha stopllarni uradi.

---

## ⚙️ Oltinda SL/TP qanday qo'yiladi

Kanal amaliyotidan, **odatdagi o'lchamlar**:

| Savdo turi | Stop Loss | Take Profit | 0.01 lotdagi xavf | Bu 1% bo'lishi uchun depozit |
|---|---|---|---|---|
| **Skalping** (M5-M15 ichida) | 15-25 pip | 25-50 pip | $1.50-2.50 | $150-250 dan |
| **Kunlik** (H1) | 30-50 pip | 50-100 pip | $3-5 | $300-500 dan |
| **Swing** (H4-D1) | 100-200 pip | 200-500 pip | $10-20 | $1 000-2 000 dan |

O'z lotingizni [pozitsiya kalkulyatorida](../tools/position-calculator.md) hisoblang: XAU / USD ni tanlang.

!!! danger "$100 bilan oltin savdosiga hali erta"
    0.01 lot — broker minimumi, undan kam qo'yib bo'lmaydi. $100 depozitda 100-200 piplik
    stop bilan swing bitta savdoda 1% emas, **10-20%** xavf demakdir.
    Depozit kichik ekan, demo yoki sent hisobida mashq qiling.

!!! warning "Oltinda forexdagi kabi kichik stoplar qo'yib bo'lmaydi"
    Oltinda 5-10 pip stop = yangiliklar yoki shunchaki «shovqin» da **kafolatlangan** chiqarish. Minimum 20-25 pip.

---

## 🎯 Yangi boshlovchi uchun oltindagi asosiy strategiya

**Tamoyillar (amaliyotdan chiqarilgan):**

1. **Katta taymfreymdagi (H4) trendga qarshi savdo qilma**
2. **Tasdiqlashni kut** — «chiroyli pattern ko'ryapman» da kirma
3. **Stop har doim oxirgi muhim ekstremumdan yuqorida/pastda**, «yumaloq son» emas
4. **Risk-Reward minimum 1:1.5**, yaxshisi 1:2
5. **Yarmini 1-TP da yop**, ikkinchi TP — «bepul» pozitsiya
6. **SL ni zararsizlikka (seyf) ko'chirish** — 30+ pip foydaga harakat qilgandan keyin

📘 Batafsil protokol: [Seyf (move to BE)](breakeven-protocol.md) | [Qo'shimcha kirish](scaling-in.md)

---

## ⚠️ Yangi boshlovchilarning oltindagi asosiy xatolari

1. **«Katta lot = tez foyda»** — yo'q, bu tez depozit yo'qotish (qarang [LOT-disciplina](lot-discipline.md))
2. **Yangiliklar vaqtida qo'lda savdo** — stop chiqaradi, limit ishlamaydi
3. **DXY ni e'tiborsiz qoldirish** — dollar indeksi o'ssa, oltin odatda tushadi (teskari korrelyatsiya)
4. **«Tubini ushlash»** — oltin 3-5 kun ketma-ket tushishi mumkin. Pichoqni ushlama
5. **Emosiya bilan minusda yopish** — stop allaqachon turibdi, uni ishlatsin
6. **«Qayerga borishi kerakligini bilaman»** — hech kim bilmaydi. Qoidalar bo'yicha ishlang, prognozlar emas

---

## 📡 Oltin bilan savdo qilsang nima kuzatiladi

- **DXY** (US Dollar Index) — teskari korrelyatsiya, har doim qara
- **US 10Y Treasury yields** (10 yillik obligatsiyalar daromadi) — oltin bilan teskari bog'liqlik
- **ForexFactory calendar** — USD bo'yicha barcha qizil yangiliklar
- **CME FedWatch** — Fed stavkasi bo'yicha bozor kutishlari
- **Geopolitika** — Yaqin Sharq, Tayvan, Ukraina — oltin bu «himoya aktivi»

Batafsil: [Ma'lumot va signal manbalari](../extras/market-data-sources.md)

---

---

<div id="chapter-quiz" data-quiz-key="gold-trading"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "XAUUSDda 1 pips nechaga teng?",
    "options": [
      "0.0001",
      "0.01",
      "0.10",
      "1.00"
    ],
    "answer": 2,
    "explain": "Oltinda pips — narxda o'n sent (0.10), EUR/USDdagidek 0.0001 emas. Spred odatda 2–4 pips."
  },
  {
    "q": "Nega oltinda «full margin» bilan kirish — hisobni yo'q qilish yo'li?",
    "options": [
      "Sizga qarshi bitta kunlik harakat hisobni nolga tushiradi",
      "Tunda oltin savdo qilinmaydi va stop ishlamaydi",
      "Oltin spredi butun depozitni bir kunda yeb qo'yadi",
      "Brokerlar oltinni kredit yelkasi bilan ochishni taqiqlaydi"
    ],
    "answer": 0,
    "explain": "Oltinning kunlik yurishi — 150–500 pips. Hech qanday «instrument xarakterini bilish» matematikani bekor qilmaydi: risk ≤ depozitning 1%, hajm stop-lossdan hisoblanadi."
  },
  {
    "q": "Oltin qaysi soatlarda (UTC, qishda) eng faol?",
    "options": [
      "00:00–06:00 — Osiyo sessiyasi",
      "13:00–17:00 — London va Nyu-York",
      "07:00–11:00 — Londonda ertalab",
      "20:00–23:00 — Nyu-York yopilishi"
    ],
    "answer": 1,
    "explain": "Oltinning asosiy harakatlari Londonda va ayniqsa Nyu-York kesishmasida bo'ladi (yozda u bir soat oldin: 12:00–16:00 UTC)."
  }
]
</script>

## 📚 Endi nimani o'qish kerak

- [Pozitsiya kalkulyatori](../tools/position-calculator.md) — XAUUSD uchun o'z depozitingiz bo'yicha lot hisoblang
- [LOT-disciplina](lot-discipline.md) — asosiy risk tamoyili
- [Bozor sikllari](cycle-theory.md) — nega oltin sikllar bilan harakat qiladi
- [Seyf / zararsizlikka ko'chirish](breakeven-protocol.md) — pozitsiyani qachon va qanday himoyalash
- [Qo'shimcha kirish](scaling-in.md) — pozitsiyani qachon kattalashtirish

---

!!! info "Kuzatuvlar manbasi"
    Bob tajribali o'zbek treyderning 2 yillik signal tarixi va sharhlari tahlili asosida tuzilgan. Aniq kirish nuqtalari ko'rsatilmaydi — bu metodologiya, «mening yondashuvimni nusxala» emas.
