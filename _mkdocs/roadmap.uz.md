---
widgets: [roadmap-diag]
---

# 🗺️ O'qish yo'l xaritasi

!!! tip "Yangi boshlovchi yo'li — 3-qadam, jami 4 ta"
    [Dastlabki 15 daqiqa](first-15.md) → [tayyorlik testi](tools/risk-profile.md) → **o'quv yo'l xaritasi** (siz shu yerdasiz) → [telefonda birinchi demo savdo](practice/first-trade-phone.md)

!!! abstract "Ushbu sahifadan qanday foydalanish"
    Bu — forexni endi o'rganishni boshlagan yangi boshlovchi uchun **bosqichma-bosqich yo'l**. Har bir bosqichda:

    - 🎯 **Maqsad** — bosqichdan keyin nima qila olish kerak
    - ⏱️ **Muddat** — real baholash
    - 📚 **Nimani o'qish** — loyihaning aniq sahifalari
    - ✅ **Nazorat nuqtasi** — keyingi bosqichga o'tish mezoni

    Nazorat nuqtalarini yopmaguningizcha **keyingi bosqichga o'tmang**. Aks holda pulingizni behuda yo'qotasiz.

<div id="roadmap-diag"></div>

!!! tip "Allaqachon savdo qilasizmi? Yo'lingiz boshqacha"
    **Yuqoridagi daraja tekshiruvi** (siz shu yerdasiz) → savdolaringiz bilan [veb-jurnal](journal/web-journal.md) → [realga tayyormanmi](tools/demo-readiness.md) → [brokerni tekshirish](tools/broker-check.md)

<script type="application/json" id="diag-questions">
[
  {
    "level": 0,
    "q": "EUR/USD uchun pips nima?",
    "options": [
      "0.01 — verguldan keyingi ikkinchi belgi",
      "0.0001 — verguldan keyingi to'rtinchi belgi",
      "0.001 — verguldan keyingi uchinchi belgi",
      "0.00001 — verguldan keyingi beshinchi belgi"
    ],
    "answer": 1
  },
  {
    "level": 0,
    "q": "Spred — bu…",
    "options": [
      "savdo ochish uchun broker komissiyasi",
      "pozitsiyani tunda ushlab turish to'lovi",
      "Ask va Bid narxlari orasidagi farq",
      "kirish narxi va stop orasidagi masofa"
    ],
    "answer": 2
  },
  {
    "level": 0,
    "q": "Depozit $1000, kredit yelkasi 1:100. Broker qanday hajmli pozitsiya ochishga ruxsat beradi?",
    "options": [
      "$100 000 gacha",
      "$1 000 000 gacha",
      "$10 000 gacha",
      "$1000 gacha"
    ],
    "answer": 0
  },
  {
    "level": 0,
    "q": "Foreksdagi standart lot — bu…",
    "options": [
      "bazaviy valyutaning 1000 birligi",
      "bazaviy valyutaning 10 000 birligi",
      "har qanday juftlikda 100 000 dollar",
      "bazaviy valyutaning 100 000 birligi"
    ],
    "answer": 3
  },
  {
    "level": 1,
    "q": "Ko'tarilish trendi — bu … seriyasi",
    "options": [
      "pastroq maksimumlar va minimumlar",
      "birorta ham korreksiyasiz o'suvchi shamlar",
      "yuqoriroq maksimumlar va minimumlar",
      "yuqoriroq maksimumlar va pastroq minimumlar"
    ],
    "answer": 2
  },
  {
    "level": 1,
    "q": "Qo'llab-quvvatlash darajasi — narx ilgari … hudud",
    "options": [
      "to'xtab, yuqoriga burilgan",
      "to'xtab, pastga burilgan",
      "to'xtamasdan tez o'tib ketgan",
      "oldingi maksimumni yorib o'tib, tezlashgan"
    ],
    "answer": 0
  },
  {
    "level": 1,
    "q": "Narx o'sib borayotgan EMA 50 dan yuqorida. Bu odatda qanday o'qiladi?",
    "options": [
      "Ayiq foni: sotish ustuvor",
      "Buqa foni: sotib olish ustuvor",
      "Flet: narx o'rtacha chiziqqa qaytadi",
      "Qizib ketgan: EMA 50 dan sotish vaqti"
    ],
    "answer": 1
  },
  {
    "level": 1,
    "q": "Qo'llab-quvvatlash darajasida uzun pastki fitilli sham ko'pincha nimani bildiradi?",
    "options": [
      "bozorni sotuvchilar nazorat qilmoqda",
      "daraja yorib o'tildi, narx pastroqqa ketadi",
      "xaridorlar pasayishni to'xtatgan",
      "bozorda deyarli hajm qolmagan"
    ],
    "answer": 2
  },
  {
    "level": 2,
    "q": "Bitim uchun 1% riskda ketma-ket o'n ta zarar taxminan qanchasini oladi?",
    "options": [
      "hisobning taxminan 50% i",
      "hisobning taxminan 20% i",
      "hisobning taxminan 10% i",
      "hisobning taxminan 1% i"
    ],
    "answer": 2
  },
  {
    "level": 2,
    "q": "Ketma-ket uchta zararli bitim. Jarayon nima deydi?",
    "options": [
      "Lotni ikki baravar qilib, qaytarib olish",
      "To'xtash va bitimlarni jurnalda tahlil qilish",
      "Darhol strategiyani almashtirish",
      "«Seriya tugamagunicha» yana bitta bitim ochish"
    ],
    "answer": 1
  },
  {
    "level": 2,
    "q": "Treydingdagi FOMO — bu…",
    "options": [
      "harakatni o'tkazib yuborish qo'rquvi",
      "zararli savdoni yopish qo'rquvi",
      "zararni darhol qaytarib olish istagi",
      "foydani juda erta yopish odati"
    ],
    "answer": 0
  },
  {
    "level": 2,
    "q": "Savdo rejasi nima uchun kerak?",
    "options": [
      "Narx yo'nalishini aniqroq topish uchun",
      "Qarorni savdodan oldin qabul qilish uchun",
      "Har bir savdo foydada yopilishi uchun",
      "Foydadan keyin lotni dadilroq oshirish uchun"
    ],
    "answer": 1
  },
  {
    "level": 3,
    "q": "Bektest — bu…",
    "options": [
      "demo hisobda qoidalar bo'yicha savdo qilish",
      "qoidalarni tarixiy ma'lumotlarda tekshirish",
      "real hisobda mikrolot bilan savdo qilish",
      "parametrlarni eng yaxshi natijaga moslash"
    ],
    "answer": 1
  },
  {
    "level": 3,
    "q": "Nega bektestdagi «ideal» parametrlar xavfli?",
    "options": [
      "Broker ularni ko'rib, sizga qarshi savdo qiladi",
      "Ular o'tgan ma'lumotlarga moslangan",
      "Realda ular kattaroq depozit talab qiladi",
      "Ular aynan bir oyda eskiradi"
    ],
    "answer": 1
  },
  {
    "level": 3,
    "q": "Real hisobdan oldin nega 50+ demo bitim kerak?",
    "options": [
      "Strategiya bo'yicha statistika yig'ish uchun",
      "Broker real hisobga ruxsat berishi uchun",
      "Katta kredit yelkasiga ko'nikish uchun",
      "Birorta ham zarar bermaydigan sozlamani topish uchun"
    ],
    "answer": 0
  },
  {
    "level": 3,
    "q": "Qanday birinchi strategiya to'g'ri?",
    "options": [
      "Ishonchlilik uchun o'nta indikatorlisi",
      "Win rate'i yuqori pullik chatdan olingani",
      "Har zarardan keyin lotni ikki karra oshiradigani",
      "Kirish va chiqish qoidalari yozma bo'lgani"
    ],
    "answer": 3
  },
  {
    "level": 4,
    "q": "Savdo jurnali nima uchun yuritiladi?",
    "options": [
      "Takrorlanadigan xatolarni topish uchun",
      "Soliq idorasiga ko'rsatish uchun",
      "Yaxshi kirish nuqtalarini eslab qolish uchun",
      "Oylik umumiy foydani ko'rish uchun"
    ],
    "answer": 0
  },
  {
    "level": 4,
    "q": "WinRate 40%, o'rtacha RR 1:2. Bu qanday tizim?",
    "options": [
      "Zararli: bitimiga −0.2R",
      "Nolga teng: foyda zararga teng",
      "Zararli: g'alabalar yarmidan kam",
      "Foydali: bitimiga +0.2R"
    ],
    "answer": 3
  },
  {
    "level": 4,
    "q": "Nega o'rtacha R bitta bitim natijasidan muhimroq?",
    "options": [
      "Seriya tizimni ko'rsatadi, bitta bitim — shovqin",
      "O'rtacha R doim bitta bitimdan yuqori bo'ladi",
      "Broker marjangizni shu bo'yicha hisoblaydi",
      "U narx keyin qayerga borishini ko'rsatadi"
    ],
    "answer": 0
  },
  {
    "level": 4,
    "q": "Xuddi shu xato jurnalda uchinchi marta takrorlandi. Nimani o'zgartirish kerak?",
    "options": [
      "Riskni: zararni qaytarish uchun oshirish",
      "Valyuta juftligini: bunisida chiqmayapti",
      "Strategiyani: u endi ishlamayotgani aniq",
      "Chek-listni: shu xatoga tekshiruv qo'shish"
    ],
    "answer": 3
  }
]
</script>

## Umumiy ko'rinish

<div class="fx-rm">

  <!-- Boshlanish -->
  <div class="fx-rm__item">
    <div class="fx-rm__badge fx-rm__badge--start">🏁</div>
    <div class="fx-rm__card">
      <div class="fx-rm__header">
        <div class="fx-rm__title">Start: forexni o'rganmoqchiman</div>
      </div>
      <p class="fx-rm__goal">Birinchi qadam — noldan demo hisobda ishonchli treydergacha bo'lgan yo'l.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">Yangi boshlovchi</span>
        <a href="../" class="fx-rm__tag">Bosh sahifa →</a>
      </div>
    </div>
  </div>

  <!-- 1-faza -->
  <div class="fx-rm__phase fx-rm__phase--beginner">🌱 1-faza — Asoslar</div>

  <!-- 0-bosqich -->
  <div class="fx-rm__item" data-level="0">
    <div class="fx-rm__badge fx-rm__badge--phase1">0</div>
    <div class="fx-rm__card fx-rm__card--phase1">
      <div class="fx-rm__header">
        <div class="fx-rm__title">0-bosqich: Tayyorgarlik</div>
        <span class="fx-rm__time">~1 hafta</span>
      </div>
      <p class="fx-rm__goal">Foreks nima ekanini tushunish va u sizga to'g'ri kelishini tekshirish.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">Pips · Lot · Spred · Kredit yelkasi</span>
        <a href="../first-15/" class="fx-rm__tag">Dastlabki 15 daqiqa →</a>
      </div>
    </div>
  </div>

  <!-- 1-bosqich -->
  <div class="fx-rm__item" data-level="1">
    <div class="fx-rm__badge fx-rm__badge--phase1">1</div>
    <div class="fx-rm__card fx-rm__card--phase1">
      <div class="fx-rm__header">
        <div class="fx-rm__title">1-bosqich: Nazariya asoslari</div>
        <span class="fx-rm__time">2–4 hafta</span>
      </div>
      <p class="fx-rm__goal">Treyderning asosiy tilini o'zlashtirish: trendlar, qo'llab-quvvatlash/qarshilik, indikatorlar, shamlar.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">EMA · RSI · S/R</span>
        <a href="../forex-guide/" class="fx-rm__tag">Darslik →</a>
        <a href="../docs/technical-analysis/" class="fx-rm__tag">Texnik tahlil →</a>
      </div>
    </div>
  </div>

  <!-- 2-faza -->
  <div class="fx-rm__phase fx-rm__phase--middle">⚡ 2-faza — Psixologiya va strategiya</div>

  <!-- 2-bosqich -->
  <div class="fx-rm__item" data-level="2">
    <div class="fx-rm__badge fx-rm__badge--phase2">2</div>
    <div class="fx-rm__card fx-rm__card--phase2">
      <div class="fx-rm__header">
        <div class="fx-rm__title">2-bosqich: Psixologiya va xavf-menejment</div>
        <span class="fx-rm__time">1–2 hafta</span>
      </div>
      <p class="fx-rm__goal">Asosiy raqib — o'zingiz ekanini tushunish. Pozitsiya kalkulyatori, savdo rejasi.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">Anti-Tilt · Trading Plan</span>
        <a href="../extras/psychology/" class="fx-rm__tag">Psixologiya →</a>
        <a href="../tools/position-calculator/" class="fx-rm__tag">Kalkulyator →</a>
      </div>
    </div>
  </div>

  <!-- 3-bosqich -->
  <div class="fx-rm__item" data-level="3">
    <div class="fx-rm__badge fx-rm__badge--phase2">3</div>
    <div class="fx-rm__card fx-rm__card--phase2">
      <div class="fx-rm__header">
        <div class="fx-rm__title">3-bosqich: Birinchi strategiya</div>
        <span class="fx-rm__time">1–2 oy</span>
      </div>
      <p class="fx-rm__goal">Bitta strategiya tanlash, bektestni o'zlashtirish va demoda 50+ bitim qilish.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">50+ demo bitim</span>
        <a href="../docs/strategy-details/" class="fx-rm__tag">Strategiya →</a>
        <a href="../tools/replay-trainer/" class="fx-rm__tag">Replay →</a>
      </div>
    </div>
  </div>

  <!-- 3-faza -->
  <div class="fx-rm__phase fx-rm__phase--advanced">🚀 3-faza — Ilg'or</div>

  <!-- 4-bosqich -->
  <div class="fx-rm__item" data-level="4">
    <div class="fx-rm__badge fx-rm__badge--phase3">4</div>
    <div class="fx-rm__card fx-rm__card--phase3">
      <div class="fx-rm__header">
        <div class="fx-rm__title">4-bosqich: Tahlil va yaxshilash</div>
        <span class="fx-rm__time">~1 oy</span>
      </div>
      <p class="fx-rm__goal">Natijalarni tahlil qilish, savdo jurnalini yuritish, xatolarni takroriy tuzatish.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">Matematik kutilma 0 dan yuqori · RR ≥ 1.5</span>
        <a href="../journal/web-journal/" class="fx-rm__tag">Jurnal →</a>
        <a href="../tools/winrate-rr-calculator/" class="fx-rm__tag">WinRate × RR →</a>
      </div>
    </div>
  </div>

  <!-- Qaror nuqtasi -->
  <div class="fx-rm__item">
    <div class="fx-rm__badge" style="color:#ef4444;border-color:#ef4444;">?</div>
    <div class="fx-rm__card fx-rm__card--decision">
      <div class="fx-rm__header">
        <div class="fx-rm__title">Tekshiruv: real hisobga tayyormisiz?</div>
      </div>
      <p class="fx-rm__goal">Yakuniy imtihondan o'ting. Natija chegaradan past bo'lsa — 4-bosqichga qayting.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">❌ Yo'q → 4-bosqich</span>
        <a href="../tools/exam/" class="fx-rm__tag">🎓 Yakuniy imtihon →</a>
        <a href="../tools/quiz/" class="fx-rm__tag">Kviz →</a>
      </div>
    </div>
  </div>

  <!-- Real hisob fazasi -->
  <div class="fx-rm__phase fx-rm__phase--real">💵 Real hisob</div>

  <!-- 5-bosqich Real -->
  <div class="fx-rm__item">
    <div class="fx-rm__badge fx-rm__badge--accent">5</div>
    <div class="fx-rm__card fx-rm__card--accent">
      <div class="fx-rm__header">
        <div class="fx-rm__title">5-bosqich: Real hisob</div>
        <span class="fx-rm__time">sent hisobi yoki $500+</span>
      </div>
      <p class="fx-rm__goal">Sent hisobi yoki $500 dan oddiy hisob ochish. Bitimga 0.5% xavf, ko'pi bilan 1%. Pul kamroq bo'lsa — demoda davom etish.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">0.5% xavf · Mikro lotlar</span>
        <a href="../extras/brokers-comparison/" class="fx-rm__tag">Brokerlar →</a>
        <a href="../uz/brokers-uz/" class="fx-rm__tag">O'zbekiston uchun brokerlar →</a>
      </div>
    </div>
  </div>

  <!-- 6-bosqich -->
  <div class="fx-rm__item">
    <div class="fx-rm__badge fx-rm__badge--gold">6</div>
    <div class="fx-rm__card fx-rm__card--gold">
      <div class="fx-rm__header">
        <div class="fx-rm__title">6-bosqich: Bir yildan keyingi rivojlanish</div>
        <span class="fx-rm__time">12 oydan keyin</span>
      </div>
      <p class="fx-rm__goal">Instrumentlarni kengaytirish: Order Flow, kripto, aksiyalar, portfel tafakkuri.</p>
      <div class="fx-rm__tags">
        <span class="fx-rm__tag">Daromad > 0</span>
        <a href="../growth/order-flow-volume-profile/" class="fx-rm__tag">Order Flow →</a>
        <a href="../growth/crypto-trading-guide/" class="fx-rm__tag">Kripto →</a>
        <a href="../growth/stocks-basics/" class="fx-rm__tag">Aksiyalar →</a>
      </div>
    </div>
  </div>

</div>

---

## 0-bosqich: Tayyorgarlik

!!! info "Maqsad"
    **Forex nima ekanligini** tushunish va u sizga mosligini tekshirish.

⏱️ **Muddat**: ~1 hafta.

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. Ish tartibini bir marta, pulsiz sinab ko'rish | [Dastlabki 15 daqiqa](first-15.md) | 15 daq |
| 2. Dastlabki tushunchalar: forex nima va u qonuniymi | [Forex nima?](uz/forex-nima.md) | 15 daq |
| 3. 30 savolli tayyorlik testini topshirish | [Tayyorlik testi](tools/risk-profile.md) — brauzerda | 20 daq |
| 4. Python o'rnatish (shart emas: sayt usiz ham ishlaydi) | [Ko'rsatmaga](КАК-ПОЛЬЗОВАТЬСЯ.md) qarang | 30 daq |

### ✅ Nazorat nuqtasi

- [ ] Men **pips**, **lot**, **spred**, **kredit yelkasi** nima ekanini bilaman
- [ ] **Forexda 74-89% pul yo'qotishini** tushunaman
- [ ] Tayyorlik testi **> 50%** ko'rsatdi
- [ ] Python o'rnatgan bo'lsam: u **ishlaydi**, `pytest` o'tadi

!!! danger "Agar test < 50% bo'lsa"
    Forexga hali erta. Avval — moliyaviy yostiq va [omonat](uz/trading-vs-deposit.md), keyin **ETF / indeks investitsiyasi**: [Stocks basics](growth/stocks-basics.md) sahifasiga qarang. Bu ta'na emas — bu matematika.

---

## 1-bosqich: Nazariya asoslari

!!! info "Maqsad"
    Treyderning **asosiy lug'atini** o'rganish: trendlar, qo'llab-quvvatlash/qarshilik, indikatorlar, sham patternlari.

⏱️ **Muddat**: 2-4 hafta (kuniga 30-60 daqiqa).

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. **Asosiy qo'llanma** (to'liq) | [forex-guide.md](forex-guide.md) | ~5 soat |
| 2. Texnik tahlil grafiklar bilan | [docs/technical-analysis.md](docs/technical-analysis.md) | ~3 soat |
| 3. Lug'at — notanish atamalarni yozib oling | [extras/glossary.md](extras/glossary.md) | o'qish davomida |
| 4. FAQ — asosiy savollarga javob | [extras/faq.md](extras/faq.md) | 1 soat |
| 5. Tartibga solinadigan brokerda **demo-hisob** ochish | [Brokerlar taqqoslovi](extras/brokers-comparison.md) va [O'zbekiston uchun brokerlar](uz/brokers-uz.md) | 30 daq |
| 6. MetaTrader 5 ni o'zlashtirish va o'quv savdosini ochish | [Demo hisob va telefonda birinchi savdo](practice/first-trade-phone.md) | 2-3 soat |

### ✅ Nazorat nuqtasi

- [ ] EMA, RSI, trend nima ekanini **boshqasiga tushuntira olaman**
- [ ] Grafikda qo'llab-quvvatlash/qarshilik darajalarini **ko'rsata olaman**
- [ ] $1000+ virtual mablag' bilan **demo-hisobim ochiq**
- [ ] Terminalda savdo **ocha va yopa olaman** (to'g'ri stop va take bilan)
- [ ] Aniq sababsiz **savdo ochmayman**

---

## 2-bosqich: Psixologiya va xavf-menejment

!!! info "Maqsad"
    **Asosiy raqibingiz — o'zingiz** ekanligini tushunish va buni boshqarishni o'rganish.

⏱️ **Muddat**: 1-2 hafta (amaliyot bilan parallel o'qing).

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. **Psixologiya** bo'limi (to'liq) | [extras/psychology.md](extras/psychology.md) | ~2 soat |
| 2. **Anti-Tilt protokol** — o'zingizni yo'qotganda nima qilish | [extras/anti-tilt-protocol.md](extras/anti-tilt-protocol.md) | 30 daq |
| 3. Shaxsiy **savdo rejasini** to'ldirish | [extras/trading-plan-template.md](extras/trading-plan-template.md) | 1 soat |
| 4. **Pozitsiya kalkulyatorini** o'zlashtirish | [Kalkulyator](tools/position-calculator.md) | 15 daq |
| 5. **Kunlik tartib** — treyderning kun rejimi | [extras/daily-routine.md](extras/daily-routine.md) | 30 daq |
| 6. **Ma'lumotlar manbalari** — nimani kuzatish | [extras/market-data-sources.md](extras/market-data-sources.md) | 1 soat |

### ✅ Nazorat nuqtasi

- [ ] Trading Plan **to'ldirilgan va chop etilgan**
- [ ] **3 ketma-ket yo'qotishdan keyin** nima qilishni bilaman (anti-tilt)
- [ ] Pozitsiya kalkulyatoridan **foydalana olaman**
- [ ] **Xavfni hisoblamasdan** hech qachon pozitsiya ochmayman
- [ ] Kunlik tartibimni **yozganman** (qachon yangilik o'qiyman, qachon grafiklarga qarayman)

---

## 3-bosqich: Birinchi strategiya

!!! info "Maqsad"
    **Bitta strategiyani chuqur** o'zlashtirish, demoda 50+ savdo qilish, **jurnal yuritish**.

⏱️ **Muddat**: 1-2 oy. **Shoshilmang.**

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. **EMA50 Pullback** strategiyasini batafsil o'rganish | [docs/strategy-details.md](docs/strategy-details.md) | 1 soat |
| 2. Sintetikada **bektesterni** ishga tushirish | `python bot/backtest.py` | 30 daq |
| 3. EUR/USD uchun **real ma'lumotlarni** yuklab olish | `python advanced/data_downloader.py --symbol EURUSD --years 2` | 10 daq |
| 4. **Real spred** bilan bektest | `python bot/backtest.py --csv data/EURUSD_1h.csv --spread-pips 2 --max-consecutive-losses 3` | 30 daq |
| 5. **Savdo jurnalini** ochish | `python tools/journal_cli.py --help` | 5 daq |
| 6. EMA50 strategiyasi bo'yicha **demoda 50+ savdo** | Broker terminali | 1-2 oy |
| 7. **Har bir savdo** jurnalda, kirish sababi va his-tuyg'ular bilan | `journal_cli.py add` | 5 daq/savdo |

### ✅ Nazorat nuqtasi

- [ ] Jurnalda kirish tasvirlari bilan **50+ yozuv**
- [ ] `journal_dashboard.py` ni ishga tushirib o'z statistikamni **o'qiy olaman**
- [ ] Demoda win rate va Profit Factor **barqaror**
- [ ] So'nggi 10 ta savdoda Trading Plan ni **buzmadim**

---

## 4-bosqich: Tahlil va yaxshilash

!!! info "Maqsad"
    **O'z xatolarini** topish, nima ishlayotganini tushunish va strategiyani tuzatish.

⏱️ **Muddat**: ~1 oy.

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. **Jurnal analizatori** — AI insaytlar | `python tools/journal_analyzer.py` | 30 daq |
| 2. **Xatolar jurnali** — takrorlanadiganlarini yozish | [journal/mistakes-log.md](journal/mistakes-log.md) | 1 soat |
| 3. **Strategiyalar taqqoslash** | `python strategies/compare.py` | 1 soat |
| 4. **Walk-forward optimizatsiya** — barqarorlikni tekshirish | `python advanced/walk_forward.py` | 30 daq |
| 5. **Monte Carlo** — vayron bo'lish xavfini baholash | `python tools/monte_carlo.py --winrate 0.5 --rr 2` | 15 daq |
| 6. Tuzatishlar bilan **yana 30 demo savdo** | Terminal | 1 oy |

### ✅ Nazorat nuqtasi

- [ ] **3 ta asosiy xatomni** bilaman va yozganman
- [ ] Yangi savdolarda kamida bittasini **tuzatdim**
- [ ] Win rate **barqaror** (80% → 20% → 70% sakrash yo'q)
- [ ] Demoda **3 oy** o'tdi
- [ ] Real yo'qotishlarga **psixologik tayyorman**

---

## 5-bosqich: Real hisobga o'tish

!!! info "Maqsad"
    **Minimal depozit** bilan real pulga o'tish, xavf qoidalarini buzmasdan.

⏱️ **Muddat**: individual.

### Harakatlar

| Qadam | Qayerda | Vaqt |
|---|---|---|
| 1. **Demo vs Real** ni o'qish | [journal/demo-vs-real-comparison.md](journal/demo-vs-real-comparison.md) | 30 daq |
| 2. **Real hisob** ochish: $100-300 ga sent hisobi yoki $500 dan oddiy | Demo bilan bir xil brokerda | 1-2 kun (KYC) |
| 3. Oddiy hisobda — **faqat mikro-lot** (0.01) | Terminal | — |
| 4. Savdoga **0.5% xavf**, ko'pi bilan 1% — istisnosiz | Pozitsiya kalkulyatori | har savdo |
| 5. **Birinchi real savdo** alohida yoziladi | `journal_cli.py add` | — |
| 6. Jurnal bilan **30 real savdo** | 1-2 oy | 5 daq/savdo |

!!! warning "Nega oddiy hisobda $100–300 emas"
    Oddiy hisobdagi eng kichik savdo — 0.01 lot. EUR/USD da bu bir pips uchun $0.10. Xavfga sig'adigan eng keng stop mana shunday:

    | Depozit | 1% xavf | 0.01 lotda stop | 0.5% xavf | 0.01 lotda stop |
    |---|---|---|---|---|
    | $100 | $1 | 10 pips | $0.50 | 5 pips |
    | $300 | $3 | 30 pips | $1.50 | 15 pips |
    | $500 | $5 | 50 pips | $2.50 | 25 pips |
    | $1000 | $10 | 100 pips | $5 | 50 pips |

    Odatdagi stop — 30–50 pips, ya'ni har savdoga $3–5. $100 depozitda bu 3–5%: 1% qoidasi kirishdan oldinoq buziladi. $300 da — 1–1.7%: qoidaga shunday stoplarning faqat eng qisqasi sig'adi. Stopni 5–15 pipsgacha qisqartirish foyda bermaydi: narxning oddiy tebranishi uni urib ketadi.

    Qoidani ikki variant saqlaydi:

    - **Sent hisobi.** Undagi lot odatda 100 baravar kichik, shuning uchun $100 da ham 0.5% xavf sig'adi. [Kalkulyatorda](tools/position-calculator.md) hisob turi uchun «Sent hisobi»ni tanlang va balansni sentlarda yozing. Lotning aniq hajmi broker shartlarida ko'rsatilgan.
    - **$500 va undan ko'p yig'ilguncha demo.** $500 da 50 pips stop — roppa-rosa 1%. Shunday stop bilan 0.5% ni saqlash uchun $1000 kerak.

    Bu hisob-kitob, qancha pul kiritish haqidagi maslahat emas.

!!! danger "Real pulning asosiy qoidasi"
    **Yashashga, ijaraga, ovqatga kerakli pul bilan savdo qilmang.**

    Real yo'qotishlar demodagidan **kuchliroq ta'sir qiladi**. Bu normal. Buni qabul qiling.

### ✅ Nazorat nuqtasi

- [ ] Jurnalda **30+ real savdo**
- [ ] Hech bir savdoda **1% xavfdan oshmadim**, odatda 0.5% ni saqladim
- [ ] Balans **15% dan ortiq tushmadi**
- [ ] Hissiy qarorlarsiz **cho'kishga chiday olaman**

---

## 6-bosqich: Rivojlanish (1 yildan keyin)

!!! info "Maqsad"
    Chuqurroq o'rganish, asboblarni kengaytirish, ehtimol avtomatlashtirish.

⏱️ **Muddat**: cheksiz.

### Mumkin bo'lgan yo'nalishlar

```mermaid
graph LR
    A[📈 Real savdo ≥ 1 yil] --> B[📊 Volume Profile / Order Flow]
    A --> C[💱 Crypto / Stocks]
    A --> D[🤖 Avtomatlashtirish]
    A --> E[👥 Mentorlik / kontent]

    B --> B1[growth/order-flow-volume-profile.md]
    C --> C1[growth/crypto-trading-guide.md]
    C --> C2[growth/stocks-basics.md]
    D --> D1[MT5 EA — EMA50Pullback.mq5]
    D --> D2[Telegram alerts kengaytirish]
    D --> D3[Yangi strategiyalar bilan o'z bektesteringiz]
    E --> E1[O'z blogingiz / YouTube]
    E --> E2[Shu loyihada PR orqali boshqalarga yordam]
```

### Bu bosqichda NIMA QILMASLIK kerak

- ❌ Xavfni keskin **5-10% gacha oshirish**
- ❌ **Pulli signallarga** obuna bo'lish
- ❌ Jurnalni tashlab qo'yish — o'sishingizni ko'rish uchun u **yanada muhimroq** bo'ladi
- ❌ Boshqalarga o'rgatish, **o'zingiz 2+ yil barqaror** daromad ko'rsatmaguningizcha

---

## ⚠️ Asosiy qoidalar (har bosqichda)

!!! warning "O'tkazib yubormang"
    1. **Kerakli pul bilan savdo qilmang**
    2. Realga o'tishdan oldin **kamida 3 oy demo**
    3. **Doim stop-loss qo'ying**
    4. Savdoga **xavf ≤ 1%** (yangi boshlovchi 0.5%)
    5. Har savdoda **jurnal yuriting**
    6. Oson pul va'dalariga **ishonmang**
    7. Faqat g'alabalarni emas, **yo'qotishlarni ham tahlil qiling**
    8. «Gurular» dan **uzoq turing** — pulli signallarga obuna bo'lmang

## 📍 Hozir qaerdasiz?

| Hozir sizda... | Bu yerga boring |
|---|---|
| 0 bilim | [0-bosqich: Tayyorgarlik](#0-bosqich-tayyorgarlik) |
| Demo bor, indikatorlar tushunarsiz | [1-bosqich: Nazariya](#1-bosqich-nazariya-asoslari) |
| Nazariya bor, demoda yo'qotyapsiz | [2-bosqich: Psixologiya](#2-bosqich-psixologiya-va-xavf-menejment) |
| Jurnalsiz 10+ demo savdo | [3-bosqich: Birinchi strategiya](#3-bosqich-birinchi-strategiya) |
| 30+ savdo, win rate beqaror | [4-bosqich: Tahlil](#4-bosqich-tahlil-va-yaxshilash) |
| Demoda 3+ oy barqaror | [5-bosqich: Real](#5-bosqich-real-hisobga-otish) |
| Realda 1+ yil | [6-bosqich: Rivojlanish](#6-bosqich-rivojlanish-1-yildan-keyin) |

---

## ⚠️ Mas'uliyatdan ozod qilish

Bu — **o'quv** marshrut. Muddatlar — taxminiy. Har kim o'z tezligida o'rganadi. Tayyor emasligingizni his qilsangiz — **shoshilmang**. Depozit yo'qotgandan ko'ra qo'shimcha bir oy demoda qolish yaxshi.

**Hech qanday «yo'l xaritasi» foydani kafolatlamaydi.** Yakuniy natija faqat sizga bog'liq — intizom, xavf-menejment va psixologiya.
