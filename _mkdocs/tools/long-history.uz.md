# 🕰️ O'n yil va ikki inqiroz: strategiyaga nima bo'ldi

!!! abstract "Bu sahifa nega kerak"
    Saytdagi boshqa strategiya tekshiruvlari ikki yillik soatlik shamlarga tayanadi:
    manba ularni bundan uzoqroqqa bermaydi, ularda esa inqiroz yo'q. Bu yerda
    EUR/USD ning {{history.from}}–{{history.to}}-yillardagi kunlik shamlari. Ichida 2020-yil marti bor, o'shanda
    [pandemiya bozorlarni qulatgan edi](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/),
    va 2022-yil ham bor: yevro dollardan arzonlashgan yil.

    Sozlamalar tarixga moslanmagan: Breakout o'quv strategiyasi boricha olindi.

## Qisqa javob

- Savdolar soni — {{history.trades}}, natija — **{{history.total}}**. O'n yillik ish **nolga teng** chiqdi.
- Eng chuqur cho'kish — **{{history.drawdown}}**.
- Hisobning oxirgi cho'qqisi — {{history.no_high.from}}. Oradan {{history.no_high.years}} yil o'tdi, {{history.to}}-yil oxirigacha
  **yangi cho'qqi bo'lmadi**.
- Eng yomoni inqirozda bo'lmadi. **Eng yomon yil — 2019, eng tinch yil**.

R — bitta savdodagi risk. $5 risk qilsangiz, 1R — bu $5.

## Yillar bo'yicha

| Yil | Savdolar | Natija | Narxning kunlik yurishi, pips |
|---|---|---|---|
{{history.rows}}

Breakout kun oldingi yigirma kunning eng yuqori narxidan balandda yopilsa sotib
oladi, eng past narxidan pastda yopilsa sotadi. Stop — bir yarim
[ATR](../docs/technical-analysis.md), maqsad stopdan ikki barobar uzoq. Savdo qaysi
yilda yopilgan bo'lsa, o'sha yilga yozilgan.

Bir yilda {{history.year_min}}–{{history.year_max}} ta savdo chiqadi. Bunday bir yilga qarab strategiya yaxshi yoki
yomon deb bo'lmaydi: bunday natijani tasodif ham bemalol beradi.

## 2020-yil marti

Narx kuniga o'rtacha **{{history.march.range}} pips** yurdi, tinch 2019-yilda esa {{history.y2019.range}} pips edi.
Strategiya shu oyda {{history.march.trades}} ta savdoni yopdi, **jami nolga yaqin**.

Bu yerda stop ATR bo'yicha hisoblanadi: bozor tezlashsa, stop kengayadi, xuddi shu
riskda lot esa kichrayadi. Shuning uchun oyning eng yomon savdosi {{history.march.worst}} berdi, bu stop
bo'yicha oddiy zarar. Odatdagi 20 pipslik stopni bunday kunlarda narxning oddiy
harakati ham osongina urib ketadi.

Lekin stop kafolat emas. O'n yildagi eng yomon savdo **{{history.worst}}** berdi, bu inqirozda
emas, **2025-yil fevralida** bo'ldi: dam olish kunlaridan keyin narx birdan stopning
narigi tomonida ochildi.

## 2022-yil

Yevro {{history.fall.open}} dan {{history.fall.low}} gacha tushdi. Harakat katta va bir tomonga edi, Breakout esa aynan
davom etadigan harakatni tutadi. Lekin yil **{{history.y2022.r}}** bilan tugadi: yorib o'tishdan keyin
narx maqsadga yetishdan ko'ra stopga ko'proq qaytdi.

Yil qayoqqa ketishini topish bilan undan pul ishlash — boshqa-boshqa narsa.

## Eng chuqur cho'kish

Hisob {{history.drawdown.from}} dan {{history.drawdown.to}} gacha pasaydi — **to'rt yildan ortiq**. Savdoga 0.5% riskda bu
hisobning taxminan {{history.drawdown.half}} qismi, 1% riskda ikki barobar ko'p.

Pul bunday cho'kishga chidaydi. Savol sizga: to'rt yil davomida hisob kamayib
borayotganini ko'rib turib, qoidalarga amal qila olasizmi? Qaytish uchun qancha ishlash
kerakligini [cho'kish kalkulyatori](drawdown-recovery.md) ko'rsatadi.

## Bu raqamlarda nima hisobga olinmagan

- **Spred hisobga olingan, lekin u doim bir xil.** Har bir savdodan {{history.spread}} pips ayirilgan, jami {{history.cost}}.
  Bu kam, chunki stop bu yerda keng, odatda {{history.stop}} pips. Xuddi shu Breakout'dan soatlik
  shamlarda bunday spred ikki yilda {{strategies.breakout.cost}} oladi:
  [surgichni surib ko'ring](strategy-ranking.md). Inqirozda spred kengayadi, hisobda bu yo'q.
- **Svop hisobga olinmagan.** Savdo o'rtacha {{history.nights}} kecha ochiq turgan. Kechasiga sizga qarshi
  har yarim pips svop — o'n yilda yana {{history.swap_half}} zarar.
  [Svop nima](../docs/broker-mechanics-101.md#5-svop--pozitsiyani-kechasi-ushlab-turishning-narxi).
- **Kunlik variant soatlikka teng emas.** Shamlar boshqa, stoplar boshqa, savdolar
  boshqa. Soatlik strategiya 2020-yildan qanday o'tgan bo'lardi — buni bu yerdan
  bilib bo'lmaydi.
- **Kun yopilishi tiklangan.** Manbaning kunlik shamlarida yopilish narxi ochilishni
  takrorlaydi. Uning o'rniga keyingi shamning ochilishi olindi. Oxirgi ikki yilning
  soatlik shamlarida savdolar soni deyarli shuncha chiqdi, natija ham nolga yaqin.
- **Bitta juftlik va bitta strategiya.** Saytning asosiy strategiyasi bu yerga to'g'ri
  kelmadi: uning sozlamalari soatlik shamlar uchun pipsda berilgan. Breakout'da
  bunday sozlama yo'q.

Narxlarning o'zi
[Yevropa markaziy bankining rasmiy kursi](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html)
bilan solishtirildi: o'n yil ichida u shamlarimizning kunlik oralig'idan biror marta
ham 10 pipsdan ortiq chiqmagan.

## Bu bilan nima qilish kerak

1. **Yomon yillarni so'rang.** Sizga foydali grafik ko'rsatishsa, unda 2020 va 2022
   bormi va eng chuqur cho'kish qancha bo'lgan — shunga qarang.
2. **Faqat yakuniy raqamga qaramang.** Cho'kishni va yangi cho'qqisiz o'tgan vaqtni
   boshdan kechirishga to'g'ri keladi, yakun esa faqat oxirida ko'rinadi.
3. **Savdoga 0.5% risk qiling, eng ko'pi 1%.** Yillab cho'ziladigan yomon davr —
   odatiy hol, nosozlik emas.
4. **Foyda uchun inqiroz kutmang.** Muhim yangilikdan 30 daqiqa oldin va keyin yangi
   savdo ochmang: [yangilik paytida nima qilish kerak](../practice/news-trading-protocol.md).

## Keyingi qadam

- [Qaysi strategiya yaxshiroq](strategy-ranking.md) — spred va soatlik shamlarda oltita strategiya.
- [Bektest nega yolg'on gapiradi](overfitting.md) — sozlamalar baribir moslansa nima bo'ladi.
- [Mahorat yoki omad](monte-carlo.md) — o'z seriyangizni tekshirish.

!!! danger "Moliyaviy maslahat emas"
    Bu bitta o'quv strategiyasining bitta juftlikdagi o'lchovi. U bilan savdo qilishni
    tavsiya etmaymiz, o'tmish esa kelajakni va'da qilmaydi.
