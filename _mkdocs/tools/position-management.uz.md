---
widgets: [position-management]
---

# 🎚️ Savdo ochiq turganda nima qilish kerak

!!! abstract "Bu o'quv yo'lidagi bo'shliq edi"
    «Savdodan oldin» riskni hisoblaydi. Jurnal natijani tahlil qiladi. Qarorlar
    esa **ular orasida** qabul qilinadi — va keyin jurnal aynan shular uchun
    qoidabuzarlik qo'yadi: stopni ko'chirdi, erta yopdi, ortiqcha ushlab turdi.
    Sababini mashq qiladigan joy yo'q edi.

    Bu yerda savdo allaqachon ochiq. Stop — bitta ATR, maqsad — 2R, oldinda 15
    ta haqiqiy arxiv shami. Nima qilishingizni tanlang va ikkita raqamni
    ko'ring: shu savdoda nima chiqqani va o'sha reja arxivdagi 320 ta savdoda
    nima bergani.

<div id="position-management" data-src="../../../data/replay-episodes.json"></div>

---

## Arxiv nima ko'rsatdi

160 epizod ikki tomonga — 320 savdo. Bir xil kirish, bir xil stop, kirishdan
keyin turlicha xatti-harakat.

| Reja | Jami | «Shunchaki ushlash»ga nisbatan | Yordam berdi | Zarar qildi |
|---|---|---|---|---|
| Shunchaki ushlash | −0.9R | — | — | — |
| +1R da zararsizlik | **−13.9R** | **−13.1R** | 45 | 34 |
| +1R da yarmini yopish | −1.4R | −0.6R | 56 | **101** |
| 1R trayl | −6.3R | −5.4R | 49 | 50 |

## Uchta xulosa, ikkitasi kutilmagan

**Zararsizlik — eng mashhur maslahat — eng yomoni bo'lib chiqdi.** U maqsadga
yetadigan savdolardan chiqarib yuboradi: narx +1R ga bordi, kirishga qaytdi va
faqat keyin kerakli tomonga ketdi. U 45 marta qutqardi, buzgani kamroq — 34,
lekin buzgani qutqarganidan qimmatroq turdi.

**Qisman yopish yordam berganidan deyarli ikki baravar ko'p zarar qildi — lekin
deyarli hech narsaga tushmadi.** 56 taga qarshi 101 ta, jami esa atigi −0.6R.
Shunday bo'ladi: ko'p mayda yo'qotishlarga qarshi kamdan-kam yirik qutqaruv.
Holatlar sonini emas, yig'indini sanash kerak. Sahifadagi eng foydali narsa,
ehtimol, shu.

**Trayl ham yordam bermadi.** 320 savdoda −5.4R: yordami va zarari
teng uchradi, lekin qirqilgan foyda saqlanganidan kattaroq edi.

## Halol izoh

Bu to'plamda «shunchaki ushlash» **−0.9R** beradi, deyarli nol. Ya'ni «stop bitta ATR,
maqsad 2R, ixtiyoriy tomonga kirish» sxemasining o'zi pul keltirmaydi — u hamma uchun
bir xil o'lchov chizg'ichi sifatida olingan, ishlaydigan tizim sifatida emas.
Jadvaldan savdoni umuman boshqarmaslik kerak degan xulosa **chiqmaydi**: undan faqat
**boshqaruv natijani kuchli o'zgartirishi** kelib chiqadi, qaysi tomonga esa
oldindan aniq emas.

[Qayta o'qitish sahifasidagi](overfitting.md) kabi: bitta arxiv, bitta davr.

## Bu qanday hisoblanadi

Raqamlarni oshirib yubormaslik uchun kerak bo'lgan qoida: **agar sham stopga
ham, maqsadga ham tekkan bo'lsa, stop hisoblanadi.** Sham ichidagi harakat
tartibi noma'lum, shuning uchun yomonrog'i olinadi. Reja ishga tushishi
stopdan keyin tekshiriladi — aks holda bir vaqtda zararsizlikka ham, stopga
ham yetgan sham yutuqday ko'rinardi.

R dastlabki riskdan hisoblanadi: qisman yopish hajmni kamaytiradi, lekin
bazani qayta hisoblamaydi.

## Keyingi qadam

- [Replay trenajyori](replay-trainer.md) — kirish va stop qo'yish.
- [Savdo jurnali](../journal/web-journal.md) — stop ko'chirilganda qoidabuzarlik
  qo'yadigan o'sha jurnal; endi sababini mashq qiladigan joy bor.
- [Mahorat yoki omad](monte-carlo.md) — nega bitta seriya bo'yicha hukm
  chiqarib bo'lmaydi.

!!! danger "Moliyaviy maslahat emas"
    Raqamlar sakkizta juftlikning 7200 shamida o'lchangan. Boshqa to'plamda ular
    boshqacha bo'ladi — bu darsning bir qismi, shunchaki rasmiyatchilik uchun
    izoh emas.
