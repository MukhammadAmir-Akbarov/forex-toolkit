---
widgets: [position-management]
---

# 🎚️ Savdo ochiq turganda nima qilish kerak

!!! abstract "Bu o'quv yo'lidagi bo'shliq edi"
    «Savdodan oldingi ekran» riskni hisoblaydi. Jurnal natijani tahlil qiladi. Qarorlar
    esa **ular orasida** qabul qilinadi — va keyin jurnal aynan shular uchun
    qoidabuzarlik qo'yadi: stopni ko'chirdi, erta yopdi, ortiqcha ushlab turdi.
    Sababini mashq qiladigan joy yo'q edi.

    Bu yerda savdo allaqachon ochiq. Stop — bitta ATR, maqsad — 2R, oldinda 15
    ta haqiqiy arxiv shami. Nima qilishingizni tanlang va ikkita raqamni
    ko'ring: shu savdoda nima chiqqani va o'sha reja arxivdagi {{archive.trades}} ta savdoda
    nima bergani.

<div id="position-management" data-src="../../../data/replay-episodes.json"></div>

---

## Arxiv nima ko'rsatdi

{{archive.episodes}} epizod ikki tomonga — {{archive.trades}} savdo. Bir xil kirish, bir xil stop, kirishdan
keyin turlicha xatti-harakat.

| Reja | Jami | «Shunchaki ushlash»ga nisbatan | Tasodifiy tebranish | Yordam berdi | Zarar qildi |
|---|---|---|---|---|---|
| Shunchaki ushlash | {{archive.hold}} | — | {{archive.hold.noise}} | — | — |
| +1R da zararsizlik | {{archive.be.total}} | **{{archive.be.gain}}** | {{archive.be.noise}} | {{archive.be.helped}} | {{archive.be.hurt}} |
| +1R da yarmini yopish | {{archive.half.total}} | **{{archive.half.gain}}** | {{archive.half.noise}} | {{archive.half.helped}} | {{archive.half.hurt}} |
| 1R trayl | {{archive.trail.total}} | **{{archive.trail.gain}}** | {{archive.trail.noise}} | {{archive.trail.helped}} | {{archive.trail.hurt}} |

«Tasodifiy tebranish» bunday son o'z-o'zidan qanchaga siljishini ko'rsatadi: reja hech
narsani o'zgartirmasa ham, o'n holatdan to'qqiztasida u noldan shundan uzoqqa ketmaydi.

## Uchta xulosa

**Hech bir reja ishonchli foyda bermadi.** Uchala farq ham o'zining tasodifiy
tebranishidan kichik. Boshqa shamlar to'plamida tartib osongina o'zgaradi, shuning
uchun bundan «zararsizlik yarmini yopishdan yomonroq» degan xulosa chiqmaydi.

**«Ko'proq yordam berdi» degani «ko'proq foyda keltirdi» degani emas.** Zararsizlik
zarar qilganidan ko'ra ko'proq yordam berdi ({{archive.be.helped}} ga qarshi {{archive.be.hurt}}), lekin shunchaki
ushlashdan yomonroq chiqdi: buzilgan savdolar qutqarilganlaridan qimmatroq turdi.
Yarmini yopishda esa aksincha: u ko'proq zarar qildi ({{archive.half.hurt}} ga qarshi {{archive.half.helped}}), lekin
shunchaki ushlashdan yaxshiroq chiqdi.
Holatlar sonini emas, R dagi yig'indini sanash kerak. Sahifadagi eng foydali narsa,
ehtimol, shu.

**Savdoni boshqarish kirishni tuzatmaydi.** Hech qanday rejasiz bu to'plam {{archive.hold}}
berdi va birorta reja uni foydaga olib chiqmadi. Lekin bu minus ham o'zining tasodifiy
tebranishidan kichik: arxiv bunday kirish doim zarar keltirishini isbotlamaydi.

## Halol izoh

«Stop bitta ATR, maqsad 2R, tahlilsiz ikkala tomonga kirish» sxemasining o'zi bu
arxivda pul keltirmadi. U hamma uchun bir xil o'lchov chizg'ichi sifatida olingan, ishlaydigan
tizim sifatida emas. Jadvaldan savdoni boshqarmaslik kerak degan xulosa
**chiqmaydi**. Undan boshqa narsa chiqadi: boshqaruv rejasini ko'r-ko'rona olmasdan,
**o'z savdolaringizda tekshiring**.

[Qayta o'qitish sahifasidagi](overfitting.md) kabi: bitta arxiv, bitta davr. Boshqa
to'plam boshqa raqamlarni beradi.

## Bu qanday hisoblanadi

Raqamlarni oshirib yubormaslik uchun kerak bo'lgan qoida: **agar sham stopga
ham, maqsadga ham tekkan bo'lsa, stop hisoblanadi.** Sham ichidagi harakat
tartibi noma'lum, shuning uchun yomonrog'i olinadi. Reja ishga tushishi
stopdan keyin tekshiriladi — aks holda bir vaqtda zararsizlikka ham, stopga
ham yetgan sham yutuqday ko'rinardi.

Agar sham stopdan narida ochilgan bo'lsa (bu gep, narx uzilishi), chiqish
ochilish narxi bo'yicha hisoblanadi. Bunday zarar 1R dan katta bo'ladi — haqiqiy
hisobda ham xuddi shunday.

R dastlabki riskdan hisoblanadi: qisman yopish hajmni kamaytiradi, lekin
bazani qayta hisoblamaydi.

## Keyingi qadam

- [Replay trenajyori](replay-trainer.md) — kirish va stop qo'yish.
- [Savdo jurnali](../journal/web-journal.md) — stop ko'chirilganda qoidabuzarlik
  qo'yadigan o'sha jurnal; endi sababini mashq qiladigan joy bor.
- [Mahorat yoki omad](monte-carlo.md) — nega bitta seriya bo'yicha hukm
  chiqarib bo'lmaydi.

!!! danger "Moliyaviy maslahat emas"
    Raqamlar {{archive.pairs_count}} ta juftlikning {{archive.candles}} shamida o'lchangan. Boshqa to'plamda ular
    boshqacha bo'ladi — bu darsning bir qismi, shunchaki rasmiyatchilik uchun
    izoh emas.
