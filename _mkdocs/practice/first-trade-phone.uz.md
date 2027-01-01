---
verified: 2027-01-01
---

# 📱 Demo hisob va telefonda birinchi savdo

!!! tip "Yangi boshlovchi yo'li — 4-qadam, jami 4 ta"
    [Dastlabki 15 daqiqa](../first-15.md) → [tayyorlik testi](../tools/risk-profile.md) → [o'quv yo'l xaritasi](../roadmap.md) → **telefonda birinchi demo savdo** (siz shu yerdasiz)

Yarim soatda MetaTrader 5 ni o'rnatasiz, demo hisob ochasiz va bitta o'quv savdosini
o'tkazasiz: stop, maqsad va jurnaldagi yozuv bilan. Pul kerak emas. Birinchi savdoning
vazifasi — pul ishlash emas, qadamlar tartibini eslab qolish.

!!! info "Boshlashdan oldin tekshiring"
    - **Bozor ochiq.** Forex dushanbadan jumagacha ishlaydi, dam olish kunlari savdo
      ochilmaydi. [Toshkent vaqti bilan soatlar](trading-sessions.md).
    - **Yaqinda muhim yangilik yo'q.** Yangi savdo undan 30 daqiqa oldin va 30 daqiqa
      keyin ochilmaydi. [Taqvimni qanday ko'rish kerak](news-trading-protocol.md).

## 1. Ilovani o'rnating

MetaTrader 5 ni faqat rasmiy do'kondan oling. U yerda ishlab chiquvchi —
**MetaQuotes Software Corp.**

- Android uchun [Google Play](https://play.google.com/store/apps/details?id=net.metaquotes.metatrader5) (Android 5.0 yoki yangiroq);
- iPhone uchun [App Store](https://apps.apple.com/uz/app/metatrader-5/id413251709) (iOS 15.0 yoki yangiroq).

!!! danger "Telegramdan kelgan fayl — ilova emas"
    Sizga fayl yoki do'kondan tashqari havola bilan «maxsus versiya» yuborishdimi?
    O'rnatmang. Soxta ilova orqali parol va pulni o'g'irlashadi.

## 2. Demo hisob oching

Tugma nomlari MetaQuotes qo'llanmasidagidek inglizcha berilgan. Ilovangiz boshqa tilda
bo'lsa, yozuvlar tarjima qilingan, tartibi esa o'sha.

=== "Android"

    1. Ilovani oching. Birinchi marta ochganda u demo hisobni o'zi taklif qiladi. Aks
       holda chap yuqoridagi yon panelni oching, hisobni, keyin **Open an account** ni bosing.
    2. Qidiruvga brokeringiz serverining nomini yozing, kamida uchta harf.
    3. Server qatorini, keyin **Demo account** ni bosing.
    4. Ism, familiya, mobil telefon va pochtani to'ldiring. Ro'yxatdan o'tish tugmasi pastda.
    5. Login va parolni saqlab qo'ying, **Ready** ni bosing.

=== "iPhone"

    1. Pastdagi **Settings** bo'limini oching, hisoblarga kiring va **New Account** ni bosing.
    2. Qidiruvga brokeringiz serverining nomini yozing, kamida uchta harf.
    3. Server qatorini, keyin **Demo account** ni bosing.
    4. Ism, familiya, mobil telefon va pochtani to'ldiring. Yuqoridagi **Register** ni bosing.
    5. Login va parolni **Copy to clipboard** tugmasi bilan nusxalab saqlang va **Start** ni bosing.

**Server nomini qayerdan olaman?** Brokerning saytidan. Biz aniq brokerni tavsiya
qilmaymiz. Avval uni o'zingiz tekshiring: [brokerni tekshirish](../tools/broker-check.md).

**Parol ikkita bo'ladi.** Asosiysi (master) bilan savdo qilish mumkin. Investor paroli
bilan faqat ko'rish mumkin. Ikkalasini ham hech kimga yubormang.

**Balans qancha bo'lsin?** Demo hatto $100 000 berishi mumkin. Sizda $1000 bordek
hisoblang: haqiqiysiga o'xshash summalarga o'rganasiz.

!!! warning "Ro'yxatdan o'tgach qo'ng'iroq qilishlari mumkin"
    Broker raqamingizni oldi va «hoziroq» pul kiritishga undashi mumkin. Rozi bo'lmang.
    Demo uchun pul o'tkazish ham, pasport rasmi ham kerak emas. So'rashyaptimi — ehtimol,
    sizga real hisob ochishyapti. [Nima va'da qilishayotganini tekshiring](../uz/scam-protection.md#mentor-check).

## 3. Juftlikni tanlang

Birinchi savdo uchun **EUR/USD** ni oling. Ilovada u `EURUSD` deb yoziladi, ba'zan
broker qo'shimchasi bilan, masalan `EURUSDm`.

- **Android:** **Quotes** ekrani → yuqorida **Add** → juftlikni toping.
- **iPhone:** **Quotes** bo'limi → qidiruv qatori → juftlikni bosing → **Done**.

## 4. Kirishdan oldin savdoni hisoblang

Stop, maqsad va lot tugmadan keyin emas, oldindan belgilanadi. $1000 depozit, 0.5% xavf
va 1.08500 narx uchun misol:

| | Sotib olish (Buy) | Sotish (Sell) |
|---|---|---|
| Kirish | 1.08500 | 1.08500 |
| Stop, 25 pips | 1.08250 **past** | 1.08750 **yuqori** |
| Maqsad, 50 pips | 1.09000 **yuqori** | 1.08000 **past** |
| Lot | 0.02 | 0.02 |
| Stopdagi zarar | $5 | $5 |
| Maqsaddagi foyda | $10 | $10 |

Eslab qoling: sotib olishda stop kirishdan past, sotishda — yuqori. Maqsad har doim
boshqa tomonda. Bu yerda foydaning xavfga nisbati — 2 ga 1. Agar 1.5 ga 1 dan kam
chiqsa, savdo ochilmaydi.

Endi o'zingizning narxingiz uchun ham shuni qiling:

1. Ilovada juftlik narxiga qarang. Pips — verguldan keyingi to'rtinchi raqam, beshinchisi —
   pipetka, pipsning o'ndan biri. 25 pips — bu 0.00250.
2. [Pozitsiya kalkulyatorini](../tools/position-calculator.md) oching, depozit 1000,
   xavf 0.5, stop 25 va EUR/USD ni kiriting. U **0.02** lotni ko'rsatadi.
3. [«Savdodan oldingi ekran»](../tools/trade-desk.md)ga o'sha raqamlarni kiriting va
   rejani saqlang. U jurnalga o'zi tushadi.

## 5. Savdoni oching

1. **Trade** ekraniga o'ting va **New order** ni bosing.
2. Juftlikni tekshiring: `EURUSD`.
3. Order turi — bozor orderi: brokerga qarab **Market Execution** yoki **Instant Execution**.
   Buy Limit, Sell Limit, Buy Stop va Sell Stop — kutiladigan orderlar, hozir ular kerak emas.
4. Hajmga **0.02** yozing. Ilova oldingi savdo hajmini eslab qoladi, shuning uchun uni
   har safar tekshiring.
5. **Stop Loss** va **Take Profit** ni narx bilan yozing, masalan 1.08250 va 1.09000.
   Androidda ular **Add Stop Levels** bandida. Nol yoki bo'sh maydon — himoya yo'q degani.
6. Ovoz chiqarib o'qing: demo, EURUSD, 0.02, stop, maqsad.
7. **Buy** yoki **Sell** ni bosing. Ilova order bajarilganini yoki rad etish sababini yozadi.

!!! tip "Kirgan zahoti kichik minus — bu spred"
    Sal qimmatroq sotib olasiz, sal arzonroq sotasiz. Shu farq — savdo uchun to'lov.

## 6. Himoyani tekshiring

**Trade** ekranida pozitsiyangizni toping. Unda stop ham, maqsad ham turishi kerak.
Biror narsa yetishmayaptimi? Darhol qo'shing:

- **Android:** pozitsiyani bosib turing → **Modify position**.
- **iPhone:** pozitsiyani bosing yoki o'ngdan chapga suring → **Modify position**.

Shundan keyin stopni uzoqlashtirmang. Savdo o'zi tugaydi: stopda yoki maqsadda.

## 7. Savdoni yoping

Odatda qo'lda yopilmaydi. Lekin tugma qayerdaligini bilish uchun bir marta sinab ko'ring:

- **Android:** pozitsiyani bosib turing → **Close position** → ekran pastidagi tugma.
- **iPhone:** pozitsiyani bosing yoki o'ngdan chapga suring → **Close position**.

## 8. Jurnalga yozing

**History** ni oching: Androidda u yon panelda, iPhoneda pastda. U yerda kirish narxi,
chiqish narxi va natija bor.

Keyin [veb-jurnalni](../journal/web-journal.md) oching. 4-qadamdagi reja allaqachon o'sha
yerda: uni ochiq deb belgilang, keyin yoping va natijani kiriting. Uch qator qo'shing:

- nega kirdingiz;
- hammasini reja bo'yicha qildingizmi;
- keyingi safar nimani boshqacha qilasiz.

## Ko'p uchraydigan xatolar

| Xato | Nima bilan tugaydi | Qanday qochish kerak |
|---|---|---|
| Demo o'rniga real hisob | O'z pulingizda o'rganasiz | 2-qadamda aynan **Demo account** ni bosing. Har savdodan oldin qaysi hisob ochiqligiga qarang |
| 0.02 o'rniga 1.00 lot | 25 pipslik stop $250 ni oladi — bu $1000 ning 25% i | Lotni har safar kalkulyator bilan solishtiring |
| «Sezilarli bo'lsin» deb 0.10 lot | O'sha stop $25, ya'ni 2.5% ni oladi | Xavf 0.5%, eng ko'pi 1% |
| Stop noto'g'ri tomonda | Order qabul qilinmaydi: «Invalid S/L or T/P» | Buy: stop narxdan past. Sell: stop narxdan yuqori |
| «Stopni keyin qo'yaman» | Narx bir siltanadi va zarar rejadan katta bo'ladi | Stop va maqsadni Buy yoki Sell dan oldin yozing |

## Keyin nima

Bitta savdo hech narsani isbotlamaydi. Bir xil qoidalar bo'yicha demoda **50 va undan
ko'p** savdo kerak, har biri jurnalda bo'lsin. [O'quv yo'l xaritasiga](../roadmap.md)
qayting: savdolar orasida nimani o'rganishni u aytadi. Savdolar yetarli bo'lgach,
[demo bo'yicha xulosa](../tools/demo-readiness.md) tayyormisiz yoki yo'qligini ko'rsatadi.

??? note "Tugma nomlari qayerdan olingan"
    Tugma nomlari MetaQuotesning inglizcha qo'llanmasidan olingan, lekin uning o'zi bizda
    to'liq ochilmadi: faqat qidiruvda chiqqan parchalarini ko'rganmiz. Qadamlarni telefonda
    tekshirmaganmiz, shuning uchun ilovangizda yozuvlar boshqacha bo'lishi mumkin.

    - Android: [demo hisob ochish](https://www.metatrader5.com/en/mobile-trading/android/help/settings_accounts/account_open), [pozitsiyani ochish va yopish](https://www.metatrader5.com/en/mobile-trading/android/help/trade/open_positions), [pozitsiyani o'zgartirish](https://www.metatrader5.com/en/mobile-trading/android/help/trade/change_positions), [tarix](https://www.metatrader5.com/en/mobile-trading/android/help/history)
    - iPhone: [demo hisob ochish](https://www.metatrader5.com/en/mobile-trading/iphone/help/settings_accounts/account_open), [pozitsiyani ochish va yopish](https://www.metatrader5.com/en/mobile-trading/iphone/help/trade/open_positions), [savdo](https://www.metatrader5.com/en/mobile-trading/iphone/help/trade), [tarix](https://www.metatrader5.com/en/mobile-trading/iphone/help/history)
