---
widgets: [pattern-trainer]
---

# 🕯️ Sham figuralari trenajyori — va ular aslida nima berdi

!!! abstract "Bu trenajyor nimasi bilan farq qiladi"
    Odatdagi trenajyor bitta narsani tekshiradi: figurani tanidingizmi. Bu esa
    xuddi shuni tekshiradi va keyin **darhol ko'rsatadi, bunday figuralar nima
    bilan tugagan** — o'sha arxiv shamlarida.

    Bu tanishning o'zidan muhimroq. Darslik ochiq aytadi: «hech qachon faqat
    figura bo'yicha savdo qilmang». Tanigani uchun maqtab, natija haqida jim
    turadigan trenajyor teskarisiga o'rgatadi.

!!! warning "O'quv materiali — moliyaviy maslahat emas"
    Quyidagi raqamlar — bitta arxiv tanlanmasidagi o'lchov, bozor qonuni emas.
    Mos kelish sabab degani emas.

<div id="pattern-trainer" data-src="../../../data/replay-episodes.json"></div>

---

## Bizning arxivda nima chiqdi

{{archive.episodes}} epizod, {{archive.candles}} ta haqiqiy sham, H1 va D1.
Juftliklar: {{archive.pairs}}.
Natija figuradan keyingi 5-shamda o'qiladi. Narx shu vaqt ichida siljimagan kam
sonli holatlar ulushga kirmaydi.

| Figura | Topilgan | Ishlagan | Ulush |
|---|---|---|---|
| Bolg'a | {{archive.hammer.found}} | {{archive.hammer.worked}} | **{{archive.hammer.rate}}** |
| Uchayotgan yulduz | {{archive.shooting_star.found}} | {{archive.shooting_star.worked}} | {{archive.shooting_star.rate}} |
| Buqali qamrab olish | {{archive.bullish_engulfing.found}} | {{archive.bullish_engulfing.worked}} | {{archive.bullish_engulfing.rate}} |
| Ayiqli qamrab olish | {{archive.bearish_engulfing.found}} | {{archive.bearish_engulfing.worked}} | {{archive.bearish_engulfing.rate}} |

Bolg'a — eng mashhur burilish figurasi — bu tanlanmada **deyarli tangadek**
ishladi. Qolgan uchtasi ham yarim atrofida. Bu figuralar foydasiz degani emas: bu
ular **yo'nalishni bashorat qilmaydi** degani.

## Yana bitta halol raqam

Standart qoida bo'yicha (tanasi sham diapazonining 10% idan kam) doji **{{archive.candles}} ta
shamdan {{archive.doji.all}} tasida** topildi, bu {{archive.doji.share}}.

Doji na o'sishni, na pasayishni va'da qiladi, shuning uchun unda tekshiradigan narsa
yo'q va u trenajyor savollariga kirmaydi. Statistikada esa qoladi — «figura topdim» va
«signal topdim» boshqa-boshqa narsa ekanini eslatib turish uchun.

## Unda ularni nega o'rganish kerak

Figura — bashorat emas, **joyning belgisi**. U «bu yerda xaridorlar va
sotuvchilar kurashgan, diqqat bilan qara» deydi, «bu yerdan yuqoriga ketadi»
emas.

Ustunlikni nima beradi, muhimlik tartibida:

1. **Kontekst** — figura qayerda. Uzoq harakatdan keyingi darajada u yon
   harakat o'rtasidagidan ko'proq narsani anglatadi.
2. **Tasdiq** — keyingi shamning kerakli tomonga yopilishi.
3. **Risk** — seriya natijasini pozitsiya hajmi va stop hal qiladi, kirish
   aniqligi emas. Buni [pozitsiya kalkulyatori](position-calculator.md) hisoblaydi.

Loyihada signallar ham, «robotlar» ham yo'qligining sababi aynan shu:
[bektest nega yolg'on gapiradi](../docs/strategy-details.md) va
[«mahorat yoki omad» tekshiruvi](monte-carlo.md).

## Keyingi qadam

- [Replay trenajyori](replay-trainer.md) — o'sha arxiv shamlari, lekin to'liq
  savdo bilan: kirish, stop, teyk va R dagi natija.
- [Texnik tahlil](../docs/technical-analysis.md) — sham figuralari bo'limi va
  ulardan foydalanish qoidalari.
- [Yakuniy imtihon](exam.md) — 45 tadan 20 ta savol, yarmidan ko'pi hisobga.

!!! danger "Moliyaviy maslahat emas"
    Yuqoridagi ulushlar {{archive.pairs_count}} ta juftlikning {{archive.candles}} shamida o'lchangan. Boshqa
    tanlanmada ular boshqacha bo'ladi — bu ham darsning bir qismi.
