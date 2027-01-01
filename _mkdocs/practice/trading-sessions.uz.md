---
widgets: [sessions, chapter-quiz]
---

# 🕐 Savdo sessiyalari va bozor soatlari

!!! abstract "Nima uchun buni bilish muhim"
    Forex haftada 5 kun, 24 soat ishlaydi, lekin **faollik hamma vaqt bir xil emas**.
    O'zgaruvchanlik, spred va narx harakatining xarakteri qaysi sessiya ochiq ekanligiga
    bog'liq. Sessiya soatlarini bilsangiz, juftligingiz haqiqatan harakat qiladigan vaqtni
    tanlay olasiz — va «o'lik» bozorda bekorga o'tirmasiz.

## To'rtta sessiya

| Sessiya | Qish, UTC | Qish, Toshkent | Yoz, UTC | Yoz, Toshkent | Xarakter |
|---|---|---|---|---|---|
| 🇦🇺 Sidney | 21:00–06:00 | 02:00–11:00 | 22:00–07:00 | 03:00–12:00 | Tinch, haftani ochadi |
| 🇯🇵 Tokio (Osiyo) | 00:00–09:00 | 05:00–14:00 | 00:00–09:00 | 05:00–14:00 | JPY, AUD; o'rtacha |
| 🇬🇧 London (Evropa) | 08:00–17:00 | 13:00–22:00 | 07:00–16:00 | 12:00–21:00 | Eng yuqori hajm, tor spredlar |
| 🇺🇸 Nyu-York (AQSh) | 13:00–22:00 | 18:00–03:00 | 12:00–21:00 | 17:00–02:00 | Yuqori o'zgaruvchanlik, AQSh yangiliklari |

!!! warning "Yozgi vaqt (DST)"
    Toshkent — yil bo'yi UTC+5. London va Nyu-York soatlarini o'zgartiradi, shuning uchun
    yozda ikkala sessiya ham Toshkent vaqti bilan **bir soat oldin** boshlanadi. Tokio
    soatini o'zgartirmaydi. Sidneyda yoz va qish teskari, shuning uchun u boshqa tomonga siljiydi.

    Soatlar turli kunlarda o'zgartiriladi: Nyu-York — martning ikkinchi yakshanbasi va noyabrning
    birinchi yakshanbasida, London — mart va oktabrning oxirgi yakshanbasida. Shu sanalar
    orasida Nyu-York yozgi jadvalda, London esa qishkisida ishlaydi.

---

<div class="calc-widget" id="ts-widget">

<form class="pos-calc-form" onsubmit="return false">
  <label>
    Sizning vaqt mintaqangiz
    <select id="ts-tz">
      <option value="Asia/Tashkent" selected>Toshkent (UTC+5)</option>
      <option value="Asia/Almaty">Olmaota / Ostona (UTC+5)</option>
      <option value="Europe/Moscow">Moskva (UTC+3)</option>
      <option value="Europe/London">London</option>
      <option value="America/New_York">Nyu-York</option>
      <option value="Asia/Tokyo">Tokio</option>
      <option value="UTC">UTC</option>
    </select>
  </label>
</form>

<div id="ts-result">
  <div class="pc-headline" id="ts-clock">—</div>
  <div class="pc-result-grid" id="ts-sessions"></div>
  <div class="pc-warnings" id="ts-warnings"></div>
</div>

</div>

---

## Kesishishlar — pul shu yerda

Eng kuchli harakatlar **ikki sessiya bir vaqtda ochiq** bo'lganda yuz beradi:

- **London + Nyu-York** — **asosiy oyna**: qishda 13:00–17:00 UTC = Toshkentda 18:00–22:00,
  yozda 12:00–16:00 UTC = Toshkentda 17:00–21:00.
  Maksimal hajm, eng tor spredlar, EUR/USD, GBP/USD bo'yicha eng yaxshi likvidlik.
- **Tokio + London** — qisqa oyna, Evropa ochilishini jonlantiradi: qishda 08:00–09:00 UTC =
  Toshkentda 13:00–14:00, yozda 07:00–09:00 UTC = Toshkentda 12:00–14:00.

Vaqtingiz cheklangan bo'lsa — **London/Nyu-York kesishishida** savdo qiling. Major
juftliklar bo'yicha kunlik o'zgaruvchanlikning asosiy qismi aynan shu vaqtga to'g'ri keladi.

## Qaysi juftliklar qachon faol

| Sessiya | Faol juftliklar |
|---|---|
| Tokio | USD/JPY, AUD/USD, NZD/USD, JPY bilan krosslar |
| London | EUR/USD, GBP/USD, EUR/GBP, USD/CHF |
| Nyu-York | EUR/USD, GBP/USD, USD/CAD, oltin (XAU/USD) |

## Amaliy xulosalar

1. **Osiyo sessiyasi EUR/GBP major juftliklari uchun tinch.** Flatni va soxta yorib o'tishlarni
   o'tkazib yuborishingiz mumkin.
2. **Juma yopilishida va Dushanba ochilishida savdo qilmang** — spredlar kengroq, geplar
   bo'ladi.
3. **AQSh yangiliklari Nyu-York sessiyasida chiqadi** — [taqvimni](news-trading-protocol.md#2-iqtisodiy-taqvim--oqish-usuli)
   tekshiring va relizdan 30 daqiqa oldin va 30 daqiqa keyin savdo ochmang.
4. **Tor spred = kam xarajat.** London/Nyu-York ga kirish tinch Osiyo sessiyasiga qaraganda
   arzonroq. Farqni [xarajat kalkulyatorida](../tools/cost-calculator.md) hisoblang.

---

!!! danger "Moliyaviy maslahat emas"
    Sessiya soatlari — yo'l-yo'riq. Haqiqiy faollik hafta kuniga, bayramlarga va yangiliklar
    foniga bog'liq. Har doim joriy bozorga qarang, faqat jadvalga emas.

---

<div id="chapter-quiz" data-quiz-key="trading-sessions"></div>
<script type="application/json" id="chapter-quiz-questions">
[
  {
    "q": "Qaysi sessiya kesishmasi hajm va volatillik bo'yicha asosiy oyna?",
    "options": [
      "Tokio + London",
      "London + Nyu-York",
      "Sidney + Tokio",
      "Nyu-York + Sidney"
    ],
    "answer": 1,
    "explain": "London/Nyu-York kesishmasi (qishda 13:00–17:00 UTC, yozda 12:00–16:00) — maksimal hajm, tor spredlar va EUR/USD, GBP/USD bo'yicha eng yaxshi likvidlik."
  },
  {
    "q": "Nega London va Nyu-York soatlari ±1 soatga «suzadi»?",
    "options": [
      "Brokerlar jadvalni o'zlari suradi",
      "Toshkent vaqt mintaqasi o'zgaradi",
      "Yozgi vaqtga o'tish tufayli",
      "Birjalar bayramlarga moslashadi"
    ],
    "answer": 2,
    "explain": "DST tufayli (O'zbekistonda u yo'q) sessiyalar Toshkentga nisbatan bir soatga siljiydi: London qishda 13:00 da, yozda 12:00 da ochiladi."
  },
  {
    "q": "Osiyo sessiyasi uchun nima xos?",
    "options": [
      "Bozor tinch, JPY va AUD juftliklari harakatda",
      "EUR/USD bo'yicha kunning eng yuqori volatilligi",
      "Bu paytda AQSHning asosiy yangiliklari chiqadi",
      "Barcha juftliklarda spred kun bo'yicha eng tor"
    ],
    "answer": 0,
    "explain": "Osiyo mo'tadil: JPY va AUD juftliklari harakatlanadi; yevropa valyutali majorlar ko'pincha joyida turadi."
  }
]
</script>
