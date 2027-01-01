---
widgets: [broker-check]
verified: 2027-01-01
---

# Brokerni tekshirish

!!! abstract "Bu vosita nima qiladi"
    Rasmiy ogohlantirish ro'yxatlariga tugmalar va beshta regulyator reyestriga
    to'g'ridan-to'g'ri havolalar beradi, loyiha ma'lumotnomasidagi litsenziya
    tarixini ko'rsatadi va qizil bayroqlarni belgilashga yordam beradi. Qarorni
    siz qabul qilasiz — sayt hech kimni "tasdiqlamaydi".

!!! danger "Yangi boshlovchining eng qimmat xatosi — yomon savdo emas"
    Yomon savdo bitta risk turadi. Pulni yechib bo'lmaydigan kontora esa butun
    depozitni oladi. Litsenziyani birinchi to'lovdan **oldin** tekshiring,
    birinchi muammodan keyin emas.

<div id="broker-check-widget"></div>

## Avval — ogohlantirish ro'yxatlari {#warning-lists}

Regulyatorlar ruxsatsiz ishlaydigan yoki o'zini boshqa kompaniya qilib ko'rsatadigan
firmalar nomini e'lon qiladi. Bu eng tez tekshiruv, shundan boshlang.

| Ro'yxat | Unda kimlar bor | Vidjet orqali qanday qidiriladi |
|---|---|---|
| [IOSCO I-SCAN](https://www.iosco.org/i-scan/) | turli davlatlar regulyatorlarining ogohlantirishlari bir joyda | nom o'zi qo'yiladi |
| [FCA Warning List](https://www.fca.org.uk/consumers/warning-list-unauthorised-firms) | Britaniyada ruxsatsiz ishlaydigan firmalar va haqiqiylarining soxta nusxalari | nomni qidiruvga qo'ying |
| [CySEC](https://www.cysec.gov.cy/en-GB/investor-protection/non-approved-domains/) | ortida Kipr litsenziyasi bor firma turmagan saytlar | sayt manzilini qidiruvga qo'ying |
| [FSMA](https://www.fsma.be/en/warnings/companies-operating-unlawfully-in-belgium) | Belgiyada noqonuniy ishlayotgan firmalar | nom o'zi qo'yiladi |
| [CFTC RED List](https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm) | ro'yxatdan o'tmay AQSh mijozlarini chaqiradigan xorijiy firmalar | nom o'zi qo'yiladi |

Yevropa Ittifoqining har bir davlatida o'z regulyatori va o'z ro'yxati bor. Umumyevropa
regulyatori ESMA bunday firmalarni shu regulyatorlar saytlaridan va IOSCO portalidan
qidirishni [maslahat beradi](https://www.esma.europa.eu/investor-corner/is-the-firm-regulated).

!!! warning "Ro'yxatda yo'qligi hali xavfsiz degani emas"
    - Yangi firma ro'yxatga darrov tushmaydi, firibgarlar esa nomini tez almashtiradi.
    - Nomning turli yozilishlarini va sayt manzilini qidiring: IOSCO ham shunday maslahat beradi.
    - Nomni topsangiz, sayt manzilini solishtiring. Ro'yxatga halol firmalarning soxta nusxalari ham kiritiladi.
    - Ro'yxatlardan keyin ham litsenziyani reyestrda tekshiring.

**O'zbekiston.** NAPP (Istiqbolli loyihalar milliy agentligi) saytida insofsiz
forex-firmalar ro'yxatini topmadik: 2027-yil 1-yanvarda qaradik. U yerda ishlashga ruxsat olganlarning reyestrlari bor:
[qimmatli qog'ozlar bozori ishtirokchilari](https://napp.uz/oz/pages/qimmatli-qog-ozlar-bozori-professional-ishtirokchilarining-reestri)
va [kripto-provayderlar](https://napp.uz/oz/pages/erlsp). Mamlakatda forex litsenziyasi
bilan ahvol qandayligi — [qonun haqidagi savollarda](../uz/law-faq.md).

**Firma nomini kim ko'radi.** Havolani bosmaguningizcha — hech kim. Bosganingizdan keyin —
faqat sayti ochilgan regulyator.

## Nega bitta litsenziya yetarli emas

Yirik brokerlarda odatda bir necha yuridik shaxs bo'ladi:

| Yuridik shaxs | Kimlar uchun | Himoya |
|---|---|---|
| Yevropa / Britaniya | YeI va Buyuk Britaniya mijozlari | qat'iy: kompensatsiya fondlari, kredit yelkasi chegarasi |
| Ofshor | ko'pincha bizning mintaqa mijozlari | zaif: nizolar ofshor qonuni bo'yicha hal qilinadi |

Broker sayti FCA haqida gapirishi mumkin, hisobingiz esa ofshor kompaniyada
ochiladi. Shuning uchun asosiy savol "umuman litsenziya bormi" emas, balki
**"hisobim qaysi yuridik shaxsga ulanadi"**.

## Reyestrni qanday tekshirish kerak

1. Yuqoridagi vidjetdan regulyator havolasini oching.
2. Kompaniyani nomi bo'yicha toping — u shartnomadagi nom bilan mos kelishi
   kerak, saytdagi brend bilan emas.
3. Holatini tekshiring: litsenziya amaldami yoki bekor qilinganmi.
4. Manzil va litsenziya raqamini broker saytining pastki qismidagilar bilan
   solishtiring.

Agar kompaniya reyestrda bo'lmasa, broker esa tartibga solinishini da'vo qilsa —
bu to'liq javob.

## Yana nima o'qish kerak

- [Firibgarlikdan himoya](../uz/scam-protection.md) — sxemalar qanday ishlaydi va
  pul allaqachon chiqmayotgan bo'lsa nima qilish kerak.
- [O'zbekiston uchun brokerlar](../uz/brokers-uz.md) — tanlashda nimaga e'tibor berish.
- [Pulni yechish](../uz/withdrawal-guide.md) — yo'llar va komissiyalar.

Xuddi shu vosita terminalda ham bor: `forex-broker-check "IC Markets"` yoki
`python tools/broker_check.py "IC Markets"`.

!!! warning "Moliyaviy maslahat emas va brokerlar reytingi emas"
    Loyiha aniq brokerlarni tavsiya qilmaydi va ulardan haq olmaydi. Litsenziya
    ma'lumotlari tarixiy mo'ljal bo'lib, eskiradi; yagona haqiqat manbai —
    regulyatorning rasmiy reyestri.
