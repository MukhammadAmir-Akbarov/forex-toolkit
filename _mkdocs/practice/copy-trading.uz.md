---
verified: 2027-01-01
---

# 👥 Kopitreyding va PAMM: pul qo'yishdan oldin nimani tekshirish kerak

!!! abstract "Qisqacha"
    Kopitreyding va PAMMda qarorni boshqa odam qabul qiladi, pulni esa siz
    yo'qotasiz. Vositaning o'zi aldov emas, lekin chiroyli foyda grafigini xavfli
    yo'l bilan olish oson. Foydaga emas, cho'kish, muddat va savdolar soniga
    qarang.

!!! warning "O'quv materiali — moliyaviy maslahat emas"
    Biz platformalarni ham, boshqaruvchilarni ham tavsiya qilmaymiz.

## Bu qanday ishlaydi

| Usul | Savdoni kim ochadi | Pul qayerda | Nima uchun to'laysiz |
|---|---|---|---|
| Signallar | O'zingiz, birovning maslahati bilan | Sizning hisobingizda | Obuna |
| Kopitreyding | Dastur boshqa treyder savdolarini takrorlaydi | Sizning hisobingizda | Spred, komissiya, foyda ulushi |
| PAMM | Boshqaruvchi — hamma uchun bitta savdo bilan | Umumiy hisobda, ulushingiz qo'shgan pulingizga mutanosib | Foyda ulushi, spred, ba'zan kirish yoki chiqish to'lovi |
| «Menga ber, o'zim savdo qilaman» | Notanish odam | O'sha odamda | Ko'pincha hamma pulingiz bilan |

PAMM — foizlar bo'yicha taqsimlash degani: umumiy hisobning foyda va zarari
qatnashchilar ulushiga qarab bo'linadi. Bosh hisob va mijozlar ulushidan iborat
bunday sxema, masalan,
[AQSh regulyatori CFTC da'vosida](https://www.cftc.gov/sites/default/files/idc/groups/public/@lrenforcementactions/documents/legalpleading/enfparagoncomplaint103111.pdf)
tasvirlangan.

Jadvalning oxirgi qatori kopitreyding emas, eng ko'p uchraydigan aldov sxemasi.
Jismoniy shaxsning kartasi yoki hamyoniga pul o'tkazmang. O'zbekiston qonuni nima
deydi — [Qonun va forex](../uz/law-faq.md) bo'limida.

## Regulyatorlar nima deydi

- **Boshqaruv uchun litsenziya kerak.** Savdolar sizning tasdig'ingizsiz, o'zi
  nusxalansa, Britaniya regulyatori buni portfel boshqaruvi deb hisoblaydi va
  kompaniyadan ruxsatnoma talab qiladi. Siz qo'ygan limitlar buni o'zgartirmaydi
  ([FCA](https://www.fca.org.uk/firms/copy-trading)).
- **O'tgan foyda reklamada bosh o'rinda turmasligi kerak.** Yevropa regulyatori
  oxirgi 5 yil natijasini kutadi, xizmat yoshroq bo'lsa — butun davrini, lekin
  kamida to'liq 12 oyni. Risklar foyda kabi ko'zga tashlanadigan qilib aytilishi
  kerak
  ([ESMA, 2023](https://www.esma.europa.eu/sites/default/files/2023-03/ESMA35-42-1428_Supervisory_Briefing_on_Copy_Trading.pdf)).
- **Nusxalash riskka undaydi.** Tajribada odamlar birovning muvaffaqiyatini
  ko'rganda ko'proq risk qilgan, boshqalarni to'g'ridan-to'g'ri nusxalash imkoni
  bo'lganda esa undan ham ko'proq
  ([Management Science, 2020](https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622)).

Umumiy manzarani ham unutmang: ESMA ma'lumotiga ko'ra, CFD bo'yicha
[chakana hisoblarning 74–89% i](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
pul yo'qotadi. Siz nusxalayotgan odam ham xuddi shu bozorda savdo qiladi.

## Bu qancha turadi

- **Foyda ulushi.** Ishlangan pulning ma'lum foizi, uni boshqaruvchi belgilaydi. Zarar
  esa to'liq sizniki: boshqaruvchi uni bo'lishmaydi.
- **Spred va komissiya.** Ularni har bir nusxalangan savdo uchun to'laysiz.
  Boshqaruvchiga aylanma uchun pul to'lansa, unga tez-tez savdo qilish foydali.
- **Obuna, kirish yoki chiqish to'lovi.** Hamma joyda ham emas. Shartnomadan
  qidiring.

### High-water mark: nima uchun ikki marta to'lamaslik kerak

**High-water mark** — hisob yetgan eng yuqori nuqta. Foyda ulushi faqat undan
yuqorisidan olinadi
([ESMA uni shunday ta'riflaydi](https://www.esma.europa.eu/sites/default/files/library/esma34-39-992_guidelines_on_performance_fees_en.pdf)).
Bu qoidasiz siz o'z pulingiz qaytgani uchun ham to'laysiz.

Misol: $500, boshqaruvchi ulushi 30%.

| Oy | Natija | High-water mark bor hisob | U yo'q hisob |
|---|---|---|---|
| 1 | +20% | $570.00 (komissiya $30.00) | $570.00 (komissiya $30.00) |
| 2 | −20% | $456.00 | $456.00 |
| 3 | +20% | $547.20 (komissiya $0) | $519.84 (komissiya $27.36) |

Uchinchi oyda hisob hali $570 ga qaytmagan, demak haq oladigan narsa yo'q.
Shartlarda high-water mark bo'lmasa — o'tib keting.

## Nega martingeylda chiroyli grafik bo'ladi

Martingeyl — zarardan keyin lotni ikki barobar oshirish. Bitta foydali savdo butun
seriyani foyda bilan yopadi va grafik tekis zinapoyadek o'sadi. Birinchi uzun
zararlar seriyasigacha.

0.5% riskdan boshlansa, hisobda nima bo'ladi:

| Ketma-ket zararlar | Oxirgi savdo riski | Jami yo'qotildi |
|---|---|---|
| 1 | 0.5% | 0.5% |
| 3 | 2% | 3.5% |
| 5 | 8% | 15.5% |
| 7 | 32% | 63.5% |

Sakkizinchi savdoga depozitning 64% i kerak, qolgani esa 36.5%. Tamom.

Endi eng muhimi. Aytaylik, kirish tavakkal, maqsad stopga teng. Shunday
hisoblarning qanchasi benuqson ko'rinadi:

| Savdolar seriyasi | Grafik ko'rsatadi | Qulamagan hisoblar |
|---|---|---|
| 50 | +25% | 68% |
| 100 | +50% | 46% |
| 200 | +100% | 21% |

Bu yerda mahorat nol: qolgan hisoblar bitta seriyada 63.5% dan yo'qotgan. Lekin
reytingda siz faqat omon qolganlarni ko'rasiz. Bu
[signal kanallaridagi omon qolganlar xatosining](../tools/signal-cost.md) o'zi.

!!! danger "Martingeylni tarixdan qanday bilish mumkin"
    - Zarardan keyin lot o'sadi: 0.01 → 0.02 → 0.04.
    - Bir tomonga birdaniga ko'p savdo ochiq.
    - Savdolarning deyarli hammasi foydali, lekin har birining foydasi juda kichik.
    - Balans tekis o'sadi, equity esa keskin pastga sho'ng'iydi. Balans ochiq
      savdolar zararini ko'rsatmaydi, equity ko'rsatadi.

    Bu foydali pozitsiyaga qo'shishdan nimasi bilan farq qilishi
    [Qo'shimcha kirish](scaling-in.md) bobida yozilgan.

## Sizning nusxangiz asl nusxadan yomonroq

- **Eng kichik lot.** Treyderda $10 000 bor, u 0.10 lot ochadi. Sizning $200 ga
  0.002 lot to'g'ri keladi, lekin odatda 0.01 dan kamiga ruxsat yo'q. Riskingiz
  unikidan **5 barobar** katta.
- **Kechikish.** Sizning savdongiz keyinroq ochiladi. Yangiliklar paytida narx
  farqi katta bo'lishi mumkin: bu [sirpanish](../docs/order-types-mechanics.md).
- **Boshqa kirish.** Seriya o'rtasida ulansangiz, sizga uning faqat zararli oxiri
  tegadi.

Shuning uchun $100–300 depozit bilan nusxalashning deyarli ma'nosi yo'q: bunday
summaga sizda ham, nusxalanayotgan treyderda ham sent hisobi kerak.

## Nimaga qarash kerak

| Nima | Yaxshiroq | Ehtiyot bo'ling |
|---|---|---|
| Cho'kish | Equity bo'yicha ko'rinadi va yo'qotishga tayyor summangizdan kichik | Faqat balans ko'rsatilgan. 50% cho'kishdan qaytish uchun +100% kerak |
| Muddat | 12 oydan ko'p, yomon oylari ham bor | 12 oydan kam |
| Savdolar soni | Yuzlab | 100 dan kam: yutuqlar ulushi omad tufayli hali ±10 punktga o'zgaradi |
| Lot va kredit yelkasi | Zarardan keyin lot o'smaydi | Lot ikki barobar oshadi. Kredit yelkasi 1:30 dan yuqori — asosiy juftliklarda chakana mijozlar uchun Yevropa chegarasi shu |
| Eng yomon savdo | Odatdagi foyda bilan taqqoslasa bo'ladi | Bitta zarar oylab yig'ilgan foydani yeydi |
| Boshqaruvchining puli | Xuddi shu shartlarda qo'yilgan, summasi ko'rinadi | Yo'q yoki aytishmaydi |
| Daromad | Oyiga 1–3% ning o'zi kuchli | «Oyiga barqaror 10%», «zararsiz» |

Boshqaruvchining o'z puli borligi ham kam: u yonida shaxsiy hisobida savdo
qilmayaptimi, tekshiring. 2025-yilda AQSh sudi bir kompaniya va uning egasini
$2.8 mln dan ko'proq to'lashga majbur qildi: ular foydali savdolarni o'ziga,
zararlilarini mijozlarning umumiy hisobiga yozgan
([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9127-25)).

## Pul qo'yishdan oldin tekshiring

- [ ] Kompaniya regulyator reyestrida bor. Regulyatorning o'z saytidan qidiring,
      [brokerni tekshirish](../tools/broker-check.md) yordam beradi.
- [ ] Shartnomani o'qidim: foyda ulushi, high-water mark, spred, muddat va pul
      yechish shartlari.
- [ ] Pul birovning kartasi yoki hamyoniga emas, faqat reyestrdagi kompaniyaga
      o'tkaziladi.
- [ ] Hech kim hisob parolini yoki SMS-kodni so'ramadi.
- [ ] Faqat foydaga emas, equity va eng katta cho'kishga ham qaradim.
- [ ] Qaysi zararda uzilishimni bilaman va bu raqamni oldindan yozib qo'ydim.
- [ ] Avval demoda, keyin eng kam summada nusxalayman va pul yechishni sinab
      ko'rdim.
- [ ] Bu men to'liq yo'qotishim mumkin bo'lgan pul. Kredit ham, ro'zg'or puli ham
      emas.

Bitta band belgilanmagan bo'lsa ham, pul qo'ymang.

!!! tip "O'zingizga halol savol"
    Nusxalash savdo qilishni o'rgatmaydi. Boshqaruvchi qulaganda sizda na pul
    qoladi, na ko'nikma. Demodagi o'zingizning 50 ta savdongiz ko'proq foyda beradi
    va bepul.

## Keyingi qadam

- [Signallarga obuna aslida qancha turadi](../tools/signal-cost.md) — o'z
  depozitingizda hisoblab ko'ring.
- [Cho'kishdan tiklanish](../tools/drawdown-recovery.md) — nolga qaytish uchun
  qancha kerak.
- [Firibgarlikdan himoya](../uz/scam-protection.md) — aldov belgilari.
- [Pulni o'tkazib yubordim](../uz/money-sent.md) — pulni qaytarishmasa.
