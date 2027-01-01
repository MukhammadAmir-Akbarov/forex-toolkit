---
widgets: [overfitting]
---

# 🎣 Nega chiroyli bektest hech narsa va'da qilmaydi

!!! abstract "Bu shior emas, o'lchov"
    Quyida bitta strategiyaning 54 ta parametr birikmasi **haqiqiy** EUR/USD H1
    shamlarida hisoblangan: ikki yil ichidagi {{overfitting.bars}} ta soatlik sham. Tarix
    vaqt bo'yicha bo'lingan: parametrlar birinchi 60% da tanlanadi, qolgan
    40% da tekshiriladi. «Robot» sotuvchisi ham xuddi shunday qiladi —
    faqat u birinchi qismini ko'rsatadi va ikkinchisi haqida jim turadi.

    Avval qatorni o'zingiz tanlang. Keyin nima bo'lganini ko'ring.

<div id="overfitting" data-src="../../../data/overfitting.json"></div>

---

## Bu tanlanmada nima chiqdi

| Savol | Javob |
|---|---|
| O'tmishdagi eng yaxshi birikma | **{{overfitting.past_r}}**, {{overfitting.past_trades}} savdo |
| O'sha birikma kelajakda | **{{overfitting.future_r}}**, {{overfitting.future_trades}} savdo |
| Uning kelajakdagi o'rni | **{{overfitting.count}} tadan {{overfitting.rank}}-o'rin** |
| Barcha birikmalarning kelajakdagi medianasi | {{overfitting.median}} |
| O'tmish va kelajak bog'liqligi | **{{overfitting.correlation}}** |

Oxirgi qator eng muhimi. Nolga yaqin bog'liqlik shuni bildiradi: tarixdagi
natija kelajakdagi natija haqida **hech narsa** aytmaydi. «Kam» emas — bu
tanlanma doirasida umuman hech narsa.

Eng yaxshi ko'ringan birikma boshqa {{overfitting.worse_than}} tasidan yomonroq chiqdi. «Bektest bo'yicha»
tanlash bu yerda tasodifiy tanlashdan ham **yomonroq** ishladi.

## Halol izoh

Kelajakdagi mediana ham manfiy: {{overfitting.median}}. Ya'ni bu davrda strategiya faqat «eng
yaxshi» emas, deyarli har qanday parametrda zarar keltirgan. Bundan strategiya
yomon degan xulosa **chiqmaydi**, yaxshi degan ham chiqmaydi — davr qisqa,
juftlik bitta.

Spred va komissiya ayirilmagan — ular bilan barcha birikmalar natijasi yomonroq
bo'ladi.

Sahifaning xulosasi boshqa va u davrga bog'liq emas: **parametrlarni saralash
natijani yaxshilamadi.** O'tmishdagi eng yaxshisi kelajakdagi eng yaxshisi
bo'lmadi.

## Nega shunday bo'ladi

54 ta birikmani sinash — bu tangani 54 marta tashlab, eng yaxshi tashlashni
saqlab qolish. U a'lo ko'rinadi — lekin a'lo ko'rinish va yaxshi bo'lish har xil
narsa.

Esda qoladigan qoida:

> Qancha ko'p birikma sinasangiz, g'olib shuncha chiroyli ko'rinadi va shuncha
> kam ma'no anglatadi.

Shuning uchun «tarixda 300% bergan robot» — yutuq emas, saralash tartibining
tavsifi. Buni bitta savol tekshiradi: **buni topguncha nechta variantni
sinadingiz?**

## Bu bilan nima qilish kerak

1. **Tarixni bo'lish.** Parametrlarni bir qismda tanlash, ko'rmagan boshqasida
   tekshirish. Yuqorida aynan shu qilingan.
2. **Cho'qqiga emas, barqarorlikka qarash.** Agar to'rdagi qo'shni parametrlar
   butunlay boshqa natija bersa — siz qonuniyatni emas, tasodifni topgansiz.
3. **Urinishlarni sanash.** 54 urinishdan bitta yaxshi natija — oddiy omad.
4. **«Mahorat yoki omad» tekshiruvi.** Loyihada buning uchun
   [Monte-Karlo tekshiruvi](monte-carlo.md) bor.

## O'zingiz qayta hisoblash

Kotirovkalar repozitoriyda yo'q (ular katta va bizniki emas), shuning uchun
to'plam bir marta hisoblanib qotirilgan. Agar o'z CSV faylingiz bo'lsa:

```bash
python tools/overfit_scan.py --csv data/EURUSD_1h.csv --out _mkdocs/data/overfitting.json
```

Sahifadagi raqamlarni test ushlab turadi: qayta hisoblash xulosani o'zgartirsa,
u yiqiladi va saytda eskirgan da'vo qolmaydi.

## Keyingi qadam

- [Mahorat yoki omad](monte-carlo.md) — tasodif haqidagi o'sha fikr, lekin
  sizning shaxsiy savdolar seriyangizga nisbatan.
- [Bektest nega yolg'on gapiradi](../docs/strategy-details.md) — tarix bilan
  o'zini aldashning boshqa usullari.
- [Figuralar trenajyori](pattern-trainer.md) — figuralar aslida nima bergani.

!!! danger "Moliyaviy maslahat emas"
    Bu yerdagi har bir raqam bitta juftlikda, bitta davrda o'lchangan. Boshqa
    tanlanmada ular boshqacha bo'ladi — sahifa aynan shu haqda.
