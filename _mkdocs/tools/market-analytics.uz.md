---
widgets: [market-analytics]
---

# 📊 Bozor qachon harakatlanadi va nima birga yuradi

!!! abstract "Savdodan oldin hal qilinadigan ikki savol"
    **Terminalga qachon o'tirish kerak?** «Qulay paytda» emas — narx haqiqatan
    yurgan paytda. Aks holda yassi bozorda o'tirib, zerikkanlikdan savdolar
    o'ylab topasiz.

    **Aslida nechta pozitsiyam ochiq?** Uch xil juftlikdagi uchta bitim bitta
    garovning uch marta takrorlanishi bo'lib chiqishi mumkin.

    Ikkala xarita ham sakkiz juftlikning {{analytics.from}} → {{analytics.to}} davridagi
    soatlik shamlaridan hisoblangan — bu fikr emas, o'lchov.

<div id="market-analytics" data-src="../../../data/market-analytics.json"></div>

---

## Birinchi xaritada nima ko'rinadi

**Deyarli barcha juftliklarda cho'qqi 13:00–15:00 UTC ga to'g'ri keladi (Toshkentda 18:00–20:00).**
Bu London va Nyu-York kesishmasi: ikki yirik bozor bir vaqtda ochiq, cho'qqidagi
soatlik sham o'rtacha tungi shamdan {{analytics.night_min}}–{{analytics.night_max}} baravar katta.
Sessiyalarning to'liq jadvali — [Savdo sessiyalari](../practice/trading-sessions.md)
sahifasida.

**Iyena juftliklari ancha kengroq yuradi.** GBP/JPY cho'qqida bir shamda
{{analytics.peak.GBPJPY}} pips, EUR/USD da esa {{analytics.peak.EURUSD}}. Iyena juftligida pipsdagi xuddi shu stop
odatiy harakatning kichikroq qismi — va uni oddiy shovqin urib tashlaydi. Pozitsiya
hajmi stopdan hisoblanadi, shuning uchun
[pozitsiya kalkulyatori](position-calculator.md) bu yerda formalitas emas.

**Tun (22:00–06:00 UTC) hammasida ham tinch emas.** EUR/USD va GBP/USD tunda
tinch. Iyena juftliklari uchun esa bu paytda Tokio ochiq: USD/JPY 00:00 UTC da
{{analytics.midnight.USDJPY}} pips yuradi, bu deyarli cho'qqidagidek ({{analytics.peak.USDJPY}}). «Tunda bozor
uxlaydi» qoidasi har bir juftlikka to'g'ri kelmaydi: o'z juftligingiz qatoriga qarang.

## Ikkinchi xaritada nima ko'rinadi

**AUD/USD va NZD/USD {{analytics.corr.AUDUSD.NZDUSD}} bilan birga yuradi. EUR/JPY va GBP/JPY — {{analytics.corr.EURJPY.GBPJPY}}.**
Bunday korrelyatsiya shuni anglatadiki, ikkala juftlikni ochsangiz, bu ikki
pozitsiya emas — ikki baravar lotli deyarli bitta pozitsiya. Har bir bitimda risk
1% bo'lsa, bitta g'oyadagi haqiqiy risk deyarli 2%.

**AUD/USD va USD/CAD ning salbiy korrelyatsiyasi ({{analytics.corr.AUDUSD.USDCAD}}).** AUD/USD long va
USD/CAD long bir vaqtda bir-birini qisman o'chiradi: bitta instrumentdagi foyda
ikkinchisida zarar bo'lib tug'iladi, spred va svop esa ikkalasi uchun ham to'lanadi.

Ochiq bitimlarning umumiy riskini umumiy valyutalarni hisobga olgan holda
[ekspozitsiya kalkulyatori](risk-exposure-calculator.md) hisoblaydi — u
aynan shu haqda.

## Buning bilan nima qilish kerak

1. **Strategiyangiz soatlarida savdo qiling.** Daraja yorib o'tilishiga
   savdo sessiyalar ustma-ust tushganda ishlaydi, orqaga chekinishga savdo esa
   sokin soatlarda ham bo'ladi. Qaysi soat qanaqaligini xarita ko'rsatadi.
2. **Korrelyatsiyalashgan pozitsiyalarni bitta deb hisoblang.** EUR/USD +
   GBP/USD ({{analytics.corr.EURUSD.GBPUSD}}) — bu diversifikatsiya emas, ko'paytirish.
3. **Xaritaga qaytib turing.** Bu sahifadagi ma'lumot va raqamlarni skript har
   hafta yangi kotirovkalardan qayta hisoblaydi — matritsa suzadi va bu normal.

## Keyingi o'qish

- [Savdo sessiyalari](../practice/trading-sessions.md) — jadval va kesishmalar mexanikasi.
- [Portfel ekspozitsiyasi](risk-exposure-calculator.md) — qancha risk allaqachon ochiq.
- [Juftliklar orasida ko'chirish](multipair.md) — bitta sozlama sakkiz juftlikda nima berdi.

!!! danger "Moliyaviy maslahat emas"
    Korrelyatsiya va volatillik — aniq davr ({{analytics.from}} → {{analytics.to}})
    statistikasi. Inqirozlar va stavka o'zgarishlari atrofida matritsa
    o'zgaradi: birga yurgan juftliklar tarqalib ketishi mumkin. Bu mahalliy
    xarita, ob-havo bashorati emas.
