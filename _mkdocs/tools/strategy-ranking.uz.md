---
widgets: [strategy-ranking]
---

# 🏁 Qaysi strategiya yaxshiroq — va bu javob turadimi

!!! abstract "O'sha oilaning uchinchi savoli"
    [Qayta o'qitish](overfitting.md) — sozlama vaqt bo'ylab ko'chadimi.
    [Boshqa juftliklarga ko'chirish](multipair.md) — u bozorlar orasida
    ko'chadimi. Bu yerda: **strategiyalarning o'z reytingi turadimi**.

    Repozitoriydagi oltita strategiya, haqiqiy EUR/USD H1 shamlari. Faqat
    tarixning birinchi 60% qismi ko'rsatilgan. Qolgan 40% da kim birinchi bo'lishini
    tanlang.

<div id="strategy-ranking" data-src="../../../data/strategies.json"></div>

---

## Nima chiqdi

| Strategiya | O'tmish | Kelajak | O'rin |
|---|---|---|---|
{{strategies.rows}}

Sirpanish hisobga olingan: narx stopdan narida ochilsa (gep), chiqish stop bo'yicha
emas, ochilish narxi bo'yicha hisoblanadi. Bitta sham ham stopga, ham maqsadga
tegsa, stop deb hisoblanadi. Bu jadvalda spred va komissiya ayirilmagan.

O'tmishdagi eng yaxshisi kelajakda **{{strategies.count}} tadan {{strategies.best_past_rank}}-o'rinni** oldi. Birinchi
o'ringa **o'tmishda oxiridan ikkinchi** bo'lgan strategiya chiqdi. Birorta ham
strategiya o'z o'rnini saqlab qolmadi. Tartib mosligi —
**{{strategies.correlation}}**.

## Endi spredni qo'shing

Sahifa boshida strategiyani tanlang — jadval tepasida surgich paydo bo'ladi. Uni
surib, natija va o'rinlar qanday o'zgarishini kuzating.

Quyida strategiyaning foydasi tugaydigan spred ko'rsatilgan. Chiziqcha — u spredsiz
ham zararda degani.

| Strategiya | O'tmish, pips | Kelajak, pips |
|---|---|---|
{{strategies.zero.rows}}

Spred {{strategies.spread}} pips bo'lsa, o'tmishda {{strategies.count}} tadan {{strategies.paid.past}} tasi foydada qoladi, **kelajakda esa
birortasi ham qolmaydi**. Komissiyasiz oddiy hisobda EUR/USD bemalol shuncha turishi
mumkin.

**Savdo qancha ko'p va stop qancha yaqin bo'lsa, spred shuncha qimmat.** Stop 15 pips
bo'lganda {{strategies.spread}} pipslik spred riskning o'ndan birini oladi: foydali savdodan ham, zararli
savdodan ham. Breakout **eng ko'p savdo** ochgan — {{strategies.breakout.trades}} ta, bunday spred undan
{{strategies.breakout.cost}} olgan bo'lardi. O'z spredingizni
[xarajatlar kalkulyatorida](cost-calculator.md) hisoblang.

Surgich hayotni soddalashtiradi: unda spred doim bir xil. Aslida u kechasi va
yangiliklar paytida kengayadi. Keng spred stopga ham ko'proq tegadi, hisobda bu yo'q.

## Bu nimani anglatadi va nimani anglatmaydi

**Anglatadi:** tarix asosida tuzilgan strategiyalar reytingi tanlash uchun asos
bermaydi. Na birinchi o'rin, na oxirgisi keyingi yil haqida hech narsa aytmadi.

**Anglatmaydi:** tartib doim teskari bo'ladi va eng yomonini tanlash kerak
degani emas. Oltita strategiya — kichik tanlanma, bu yerdagi manfiy bog'liqlik
osongina tasodif bo'lishi mumkin. Da'vo aniq bitta: **bunday reytingga
tayanib bo'lmaydi.**

Bu qayta o'qitish sahifasidagi o'sha tuzoq. Oltita strategiyadan eng yaxshisini
tanlash — 54 ta parametr to'plamidan eng yaxshisini tanlash bilan bir xil
saralash. Chiroyli natija ko'proq variant sinaganga tegadi.

## Nega «sintetikada solishtirish» emas

Repozitoriyda `strategies/compare.py` bor — u o'sha strategiyalarni
**yaratilgan** shamlarda solishtiradi. Mexanikani ko'rsatish uchun bu normal,
«bu strategiya yaxshiroq» degan da'vo uchun esa yo'q: raqamlar o'ylab
topilgan bo'lardi. Shuning uchun bu yerda haqiqiy arxiv, vaqt bo'yicha bo'linish
esa oshkora ko'rsatilgan.

## Men chop etishimga oz qolgan xato

Birinchi hisob London Open Range uchun ikkala qismda ham **nol savdo** berdi.
Bu uning xossasiga o'xshardi: «strategiya signal topmaydi».

Aslida `london_open.detect` avval ma'lumot indeksi vaqt indeksimi degan
tekshiruvni qiladi va aks holda jimgina bo'sh ro'yxat qaytaradi. Xato yo'q,
shunchaki «signal topilmadi». Endi strategiya {{strategies.london_past}} va {{strategies.london_future}} ta savdo beradi.

Bir kunda ikkinchi marta o'sha tuzoq: **nol natija — o'lchanayotgan narsaning
xossasidan ko'ra ko'proq o'lchovning buzilishi.**
`test_every_strategy_actually_traded` testi endi biror strategiya kerakli
ma'lumotni olmay qolsa yiqiladi.

## Men baribir chop etgan ikki xato

**Birinchisi — soatda.** London Open Range **Londonning birinchi soati** diapazoni yorib o'tilishini savdo
qiladi, kod esa 10:00 UTC ni olgan. London mahalliy vaqt bilan 08:00 da
ochiladi, demak bu qishda sessiyaning uchinchi, yozda to'rtinchi soati edi.
Noto'g'ri soat bilan strategiya o'tmishda eng yomon, kelajakda eng yaxshi bo'lib
chiqdi va sahifa uni asosiy misol qilib ko'rsatdi.

Endi soat London vaqti bo'yicha hisoblanadi:

| Londonning birinchi soati | UTC | Toshkent (UTC+5) |
|---|---|---|
| Qishda | 08:00–09:00 | 13:00–14:00 |
| Yozda | 07:00–08:00 | 12:00–13:00 |

To'g'ri soat bilan u ikkala qismda ham zararda: o'tmishda oxirgi, kelajakda
ikkinchi. Sahifaning xulosasi saqlanib qoldi, eng ta'sirli misoli esa soatdagi
xato bo'lib chiqdi.

**Ikkinchisi — simulyatorda.** Three Soldiers to'rtinchi sham ochilishida savdoga
kiradi, stop esa faqat beshinchi shamdan boshlab tekshirilgan. Kirish shamining
o'zida yuz bergan zararlar hisobdan tushib qolgan va strategiya kelajakda foydada
ko'ringan. Endi kirish shami ham hisobga olinadi, foyda esa zararga aylandi.

**Chiroyli natijani ham nol natija kabi qattiq tekshiring.**

## Bu bilan nima qilish kerak

1. **Strategiyani bitta bektest bo'yicha tanlamang.** Bitta hisob — bitta
   tanlanma.
2. **Yakuniy raqamga emas, mantiqqa qarang.** Savdo nega ishlashi kerakligining
   aniq sababi davr almashishiga chiroyli egri chiziqdan yaxshiroq bardosh
   beradi.
3. **Barqarorlikni tekshiring.** Turli davrlar, turli juftliklar, turli
   parametrlar. Faqat bitta birikmada turadigan natija — natija emas.

## Keyingi qadam

- [O'n yil va ikki inqiroz](long-history.md) — 2017-yildan beri kunlik shamlarda Breakout.
- [Bektest nega yolg'on gapiradi](overfitting.md) — parametrlardagi o'sha tuzoq.
- [Boshqa juftliklarga ko'chirish](multipair.md) — bozorlardagi o'shanisi.
- [Mahorat yoki omad](monte-carlo.md) — o'z seriyangizni tekshirish.

!!! danger "Moliyaviy maslahat emas"
    Raqamlar bitta juftlikda, bitta davrda o'lchangan. Oltita strategiyaning
    hech biri savdo uchun tavsiya etilmaydi — ular o'quv namunasi sifatida bor.
