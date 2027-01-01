---
widgets: [_pip-math, stop-trainer]
---

# 🛑 Stopni qo'ying: haqiqiy shamlardagi trenajyor

!!! abstract "Bu nima"
    Oldingizda arxivdan olingan soatlik grafik, savdo yo'nalishi va kirish narxi.
    Faqat stopni qo'yish qoldi. Javobdan keyin stop to'g'ri turgan-turmaganini, u
    necha pip ekanini, 0.5% xavfda qancha lot chiqishini va narx keyin nima
    qilganini ko'rasiz.

<div id="stop-trainer" data-src="../../../data/replay-episodes.json"></div>

---

## Baho qanday qo'yiladi

Uchala tekshiruvdan o'tgan stop to'g'ri hisoblanadi:

| Tekshiruv | Nima kerak | Nima uchun |
|---|---|---|
| Struktura orqasida | Stop eng yaqin minimumdan kamida 5 pip narida. Sotishda — eng yaqin maksimumdan narida | Narx shu joydan o'tsa, savdo g'oyasi ish bermagan bo'ladi |
| Shovqindan tashqarida | Kirishdan stopgacha kamida bitta ATR | ATR — shamning o'rtacha kengligi. Undan yaqin stopga oddiy sham ham tegadi |
| Ortiqchasi yo'q | Keragidan ko'pi bilan bitta ATR uzoqroq | Stop qancha uzoq bo'lsa, lot shuncha kichik, 1:2 maqsad esa shuncha uzoq bo'ladi |

**Eng yaqin minimum** — chapdagi ikkita va o'ngdagi ikkita qo'shnisidan pastga tushgan
oxirgi sham. Undan keyin narx yana ham pastga tushgan bo'lsa, yangi eng past nuqta
olinadi. Sotishda hammasi aksincha: eng yaqin maksimum.

5 pip zaxira [strategiya tahlilidan](../docs/strategy-details.md), «bitta ATRdan yaqin
emas» qoidasi esa [orderlar darsidan](../docs/order-types-mechanics.md) olingan.

## Misol

EUR/USD ni 1.0860 dan sotib olamiz. Eng yaqin minimum — 1.0842, ATR — 12 pip.

1. Minimumgacha 18 pip, zaxira bilan — **23 pip**. Bu bitta ATRdan ko'p.
2. Stopni **1.0837** ga qo'yamiz. Kirishdan 35 pipdan uzog'i — endi ortiqcha.
3. Depozit $1000, xavf 0.5% — bu $5. Lot: 5 ÷ (23 × 10) = 0.0217, pastga yaxlitlaymiz: **0.02**.
4. 1:2 maqsad — 46 pip, ya'ni 1.0906.

## Nega natija bahoga ta'sir qilmaydi

Bitta savdo stop to'g'ri turganini isbotlamaydi. Yaxshi stopni ham bozor urib ketadi,
tavakkal qo'yilgani esa ba'zan foyda keltiradi. Shuning uchun trenajyor avval stop joyini
baholaydi, keyin nima bo'lganini esa undan so'ng ko'rsatadi.

Stop noto'g'ri turgan bo'lsa, yonida qoida bo'yicha qo'yilgan stopning natijasi ham
chiqadi. Ba'zan u siznikidan yomonroq bo'ladi, bu normal holat. Qoidani faqat uzun
seriyada tekshirish mumkin: demo hisobda kamida 50 ta savdoda.

## Trenajyor nimani soddalashtiradi

- **Kirish oldindan tanlangan.** Trend bo'yicha, yon harakatda esa goh sotib olish, goh
  sotish. Bu signal ham, yaxshi kirish namunasi ham emas.
- **Qiyin joylar tashlab ketilgan.** To'g'ri stop 4 ATR dan uzoq bo'lsa, bunday grafik bu
  yerda yo'q. Hayotda bunday savdoni o'tkazib yuborgan ma'qul: stop juda uzoq.
- **Keyin faqat 15 ta sham.** Sham stopga ham, maqsadga ham tekkan bo'lsa, stop
  hisoblanadi: qaysi biri oldin bo'lganini soatlik shamdan bilib bo'lmaydi.
- **Spred va yangiliklar yo'q.** Haqiqiy savdoda muhim yangilikdan 30 daqiqa oldin va
  30 daqiqa keyin yangi savdo ochilmaydi.

## Qanday mashq qilish kerak

1. Ketma-ket 10 ta grafikni yeching. Maqsad — 8 ta to'g'ri javob.
2. Avval minimum yoki maksimumni ko'z bilan toping, stopni shundan keyingina suring.
3. Xato qilsangiz, qoida o'zi [kartochkalarga](flashcards.md) tushadi: «🔁 Mening xatolarim» filtri.

## Keyingi qadam

- [Pozitsiya kalkulyatori](position-calculator.md) — stopingiz va depozitingizga mos lot.
- [Replay mashqi](replay-trainer.md) — butun savdo: kirish, stop va maqsad.
- [Savdo ochiq turganda nima qilish kerak](position-management.md) — nega stop uzoqlashtirilmaydi.

!!! danger "Moliyaviy maslahat emas"
    Bu o'tgan narxlardagi o'quv mashqi. U bozor qayerga borishini aytmaydi.
