---
widgets: [prop-challenge]
---

# 🎟️ Prop-firma: chellenjdan o'tish ehtimoli

!!! abstract "Qisqacha"
    Prop-firma sinov sotadi: badal to'laysiz, zarar limitlariga tegmay foyda
    ko'rsatasiz — «firma hisobi» va foydadan ulush olasiz. Reklama $100 000 lik hisob
    haqida gapiradi. Bu yerda siz **bitta muvaffaqiyatga qancha urinish va pul
    ketishini** hamda necha kishi pul olishgacha yetishini hisoblaysiz.

!!! warning "O'quv materiali — moliyaviy maslahat emas"
    Biz hech bir firmani tavsiya qilmaymiz. Nomlar faqat sud yoki regulyator ular
    haqida gapirgan joyda keltirilgan.

## Kalkulyator

<div id="prop-challenge-widget"></div>

**Xarajat** — spred va komissiyaning riskdagi ulushi: R — bitta savdodagi riskingiz. Stop 20 punkt bo'lganda ikki
punkt xarajat — bu 0.1R. O'zingiznikini
[savdo xarajati kalkulyatorida](cost-calculator.md) hisoblang. Chellenjda muddat
bo'lmasa, 250 kun yozing.

## Bu nima va brokerdan farqi nimada

| | Broker | Prop-firma |
|---|---|---|
| Nima to'laysiz | depozit kiritasiz, u sizniki bo'lib qoladi | har bir urinish uchun badal |
| Qayerda savdo qilasiz | o'z hisobingizda | o'quv hisobida, ko'pincha o'tgandan keyin ham |
| Nimani yo'qotishingiz mumkin | depozitni | badalni, va har urinishda shunday |
| Kim tekshiradi | brokerda litsenziya bo'lsa — regulyator | ko'pincha hech kim |
| Pulni qanday olasiz | o'z pulingizni yechasiz | firma o'z qoidasi bo'yicha qaror qiladi |

## Odatiy shartlar

2027-yil yanvar holatiga bir nechta yirik firmaning ochiq qoidalari bir-biriga
o'xshaydi. Aniq raqamlar har birida har xil va o'zgarib turadi.

| Shart | Odatda | Bu nimani anglatadi |
|---|---|---|
| Maqsad | 8–10%, ikkinchi bosqichda taxminan 5% | kuchli natija — oyiga 1–3% |
| Kunlik limit | 3–5% | bir kun uchun hisoblanadi, ko'pincha ochiq savdolar bilan birga |
| Umumiy limit | 6–10% | bir marta tegdingiz — urinish tugadi |
| Muddat | bir oy yoki muddatsiz | qisqa muddat riskni oshirishga undaydi |
| Badal | masalan, $10 000 lik hisob uchun $99 | o'tmasangiz, qaytarilmaydi |

Badal miqdori [AQSh sudining 2023-yilgi qaroridan](https://www.govinfo.gov/content/pkg/USCOURTS-njd-3_23-cv-11808/pdf/USCOURTS-njd-3_23-cv-11808-0.pdf)
olingan: shu ishdagi firmaning eng ommabop dasturida hisob shuncha turgan. Firma uni
faqat foydadan o'z ulushigacha yetganlarga qaytargan.

## Necha kishi o'tadi: model

Win rate 45%, risk va foyda nisbati 1:1.5, xarajat 0.1R, maqsad 10%, limitlar 5% va
10%. Har bir qator — 5000 ta urinish.

| Risk × kuniga savdolar | Kun | O'tdi | Pul olishgacha yetdi | Ustunliksiz o'tdi |
|---|---|---|---|---|
| 0.5% × 2 | 22 | 1.6% | 1.0% | 0.3% |
| 1% × 2 | 22 | 24.2% | 14.4% | 9.2% |
| 2% × 2 | 22 | 50.4% | 28.0% | 30.2% |
| 2% × 3 | 22 | 37.0% | 5.2% | 22.2% |
| 3% × 2 | 22 | 30.4% | 0.9% | 21.7% |
| 0.5% × 2 | 250 | 58.2% | 33.4% | 6.1% |

Bundan nima ko'rinadi:

- **Xotirjam risk bilan bir oyda deyarli o'tib bo'lmaydi.** 0.5% risk bilan 22 kunda
  10% maqsadga urinishlarning 1.6% i yetadi. Gap sizda emas: maqsad shunday qo'yilgan.
- **Chellenj tavakkalga undaydi.** 2% risk bilan ko'proq odam o'tadi, hatto tanga
  tashlash ham 30.2% hollarda o'tadi. Demak, o'tishning o'zi mahoratni isbotlamaydi.
- **Kunlik limit kutilmaganda uradi.** 2% riskka kuniga atigi bitta savdo qo'shing —
  pul olishgacha 28.0% emas, 5.2% yetadi: bir kunda uchta stop 5% dan oshib ketadi.
- **Muddat bo'lmasa, ehtimol boshqacha.** O'sha 0.5% risk 250 kunda 58.2% hollarda
  o'tadi — lekin faqat ustunlik haqiqiy bo'lsa. Usiz — 6.1%.

!!! danger "Chellenj uchun riskni oshirmang"
    Sayt qoidasi o'zgarmaydi: har savdoda 0.5%, ko'pi bilan 1%. Bunday risk bilan
    yetib bo'lmaydigan maqsad — yomon maqsad, tavakkal qilishga sabab emas.

O'rtacha raqam — va'da emas. Urinishlarning 24.2% i o'tsa, bitta muvaffaqiyatga
o'rtacha to'rtta badal ketadi. Lekin to'rtta muvaffaqiyatsizlikdan keyin beshinchi
urinish osonlashib qolmaydi.

## O'tish — hali pul olish emas

O'tgandan keyin ham o'sha limitlar amal qiladi, pul berishni esa firma tasdiqlaydi. Model
hayotdan yumshoqroq, shuning uchun uni ma'lumotlar bilan solishtiring:

- shunday firmalarga dastur yetkazib beruvchi kompaniya 10 ta firmadagi 300 000 hisobni
  o'rgangan: chellenjdan odamlarning **14%** i o'tgan, **7%** i kamida bir marta
  pul olgan, olingan pul o'rtacha hisob hajmining taxminan 4% iga teng. Bu regulyator emas, soha
  ma'lumoti ([Finance Magnates, 2024-yil 18-sentabr](https://www.financemagnates.com/forex/analysis/exclusive-only-7-of-300000-prop-trading-accounts-achieved-payouts/));
- AQShdagi sud ishida firma mijozlarining **92%** i o'quv hisobidan chiqa olmagani
  haqida hech kim bahslashmagan.

Kalkulyator bundan ancha ko'p ko'rsatsa, ehtimol, win rate oshirib yozilgan.

## Firma nimadan pul ishlaydi

Avvalo — o'ta olmaganlarning badallaridan. Eng batafsil rasmiy tahlil — My Forex Funds
ishi. AQSh sudi [2023-yil 14-noyabrda](https://www.govinfo.gov/content/pkg/USCOURTS-njd-3_23-cv-11808/pdf/USCOURTS-njd-3_23-cv-11808-0.pdf)
shunday yozgan:

- mijozlarning badallari firmaning yagona sezilarli daromadi bo'lgan: $310 milliondan
  ko'p;
- muvaffaqiyatli mijozlarga kamida $159 million berilgan, u ham shu badallardan
  olingan;
- «jonli» hisoblardagi savdolarning deyarli hammasi bozorga chiqmagan. Shunday hisobi
  bor taxminan 24 000 mijozdan ko'pi bilan 100 tasining savdosi haqiqiy bozorda
  bajarilgan.

!!! info "Ish nima bilan tugadi"
    Aldov isbotlanmagan. [2025-yil 13-mayda](https://complianceconcourse.willkie.com/app/uploads/2025/06/20250513-CFTC-Traders-Global-Order.pdf)
    sud ishni qayta ochib bo'lmaydigan qilib yopdi va jarayonni qanday olib borgani
    uchun regulyatorning o'zini (CFTC) jazoladi. Shuning uchun bu ish pul qayerdan
    kelishini ko'rsatadigan raqamlari bilan foydali, firmaga yoki butun sohaga hukm
    sifatida emas.

## Risklar va regulyatorlar nima deydi

- **Savdolar haqiqiy emas.** Belgiya regulyatori FSMA yozadi: mijoz demo hisobda savdo
  qiladi, qaysi savdoni bozorda takrorlashni esa firmaning o'zi hal qiladi. Shuning
  uchun sizga pul tegishlimi va qancha — bilish qiyin. Bunday firmalarda investitsiya
  xizmatlari uchun ruxsat yo'q ([2024-yil 7-mart](https://www.fsma.be/en/warnings/fsma-warns-consumers-against-shadow-investment-game)).
- **Pul to'lanmadi.** Italiyaning Consob idorasiga ishtirok uchun to'lab, va'da qilingan
  pulni ko'rmagan odamlardan shikoyat tushgan. U sinov oson o'tilmaydigan qilib
  tuzilganini, o'yin va ijtimoiy tarmoqlar esa hayajonni kuchaytirishini ham aytadi
  ([2024-yil 8-iyul](https://www.consob.it/web/area-pubblica/-/comunicazione-del-2024-07-08)).
- **Hisob o'rniga kurs.** Ispaniyaning CNMV idorasi ogohlantiradi: kurs uchun to'lagan
  bo'lsangiz-u, va'da qilingan hisob berilmasa, bu, ehtimol, firibgarlik
  ([2019-yil 6-iyun](https://www.cnmv.es/portal/verDoc.axd?t=%7B304c66da-fafb-4000-be53-0eee33017f3d%7D)).
- **Ruxsatsiz ish.** Britaniyaning FCA idorasi Funded Trader (funded-trader.net) saytini
  ogohlantirishlar ro'yxatiga kiritgan: firma moliyaviy xizmatlarni ruxsatsiz taklif
  qilayotgan bo'lishi mumkin ([2025-yil 12-avgust](https://www.fca.org.uk/news/warnings/funded-trader)).
- **Firma yopildi.** Soha nashri hisobiga ko'ra, 2024-yil boshidan 2025-yil oxirigacha
  100 tagacha prop-firma ishini to'xtatgan, bu bozorning taxminan 14% i
  ([Finance Magnates, 2026-yil 26-iyun](https://www.financemagnates.com/forex/prop-trading-slips-down-paris-agenda-as-the-us-steps-up/)).
  Badalingiz va olinmagan foyda firma bilan birga yo'qoladi.

## Baribir sinab ko'rmoqchi bo'lsangiz

1. **Avval bepul.** Demo oching va 50+ savdoni o'sha qoidalar bilan qiling: kunlik
   limit, maqsad va 1% dan oshmaydigan risk. Demoda o'tmadingizmi — to'lashga erta.
2. **Nechta badalni yo'qotishga tayyorligingizni oldindan hal qiling.** Raqamni yozib
   qo'ying va muvaffaqiyatsizlikdan keyin yangi urinish sotib olmang. Bu ham zararni
   quvishning o'zi.
3. **To'lashdan oldin qoidalarni o'qing.** Kunlik limit nimadan hisoblanadi? Ochiq
   savdoning zarari kiradimi? Umumiy limit foyda ortidan siljiydimi? Nima uchun pul
   berishmaydi?
4. **Yangiliklarni unutmang.** Firma ular atrofida nimaga ruxsat berishini bilib oling.
   Bizning qoida oddiy: muhim yangilikdan 30 daqiqa oldin va 30 daqiqa keyin yangi savdo
   ochilmaydi.
5. **Firmani tekshiring.** Uni regulyatorlarning ogohlantirish ro'yxatlaridan qidiring
   va [firibgarlikni qanday tanish](../uz/scam-protection.md) sahifasini o'qing.
6. **Pul yechish uchun to'lamang.** Pul berishdan oldin so'raladigan «soliq»,
   «verifikatsiya» yoki «sug'urta» — firibgarlar belgisi. Pulni o'tkazib bo'lgan bo'lsangiz,
   [darhol nima qilish kerakligini](../uz/money-sent.md) oching.

## Keyingi qadam

- [Barbodlik xavfi](risk-of-ruin.md) — o'sha matematika o'z hisobingiz uchun.
- [Haqiqiy hisobga tayyormanmi?](demo-readiness.md) — demodagi savdolaringiz bo'yicha
  tekshiruv.
- [Signallarga obuna qancha turadi](signal-cost.md) — avval qoplash kerak bo'lgan yana
  bitta xarajat.
- [Kopitreyding va PAMM](../practice/copy-trading.md) — siz uchun boshqa odam savdo
  qilganda.

*Manbalar 2027-yil 1-yanvarda tekshirilgan.*
