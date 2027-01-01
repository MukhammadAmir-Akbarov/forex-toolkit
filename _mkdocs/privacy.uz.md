# Maxfiylik

Sayt ro'yxatdan o'tmasdan ishlaydi. Progress, javoblar, jurnal va savdo qoralamalari
brauzeringiz xotirasida turadi. Lekin saytning o'zi bir nechta tashqi xizmatga murojaat
qiladi. Bu yerda to'liq ro'yxat: kimga, qachon va nima yuboriladi.

## Tashriflar statistikasi

Tashriflarni GoatCounter sanaydi. Skript `gc.zgo.at` saytidan yuklanadi, belgilar
`forex-toolkit.goatcounter.com` saytiga yuboriladi. Har bir belgi bilan birga ketadi:

- sahifa manzili va sarlavhasi yoki quyidagi jadvaldagi amal nomi;
- siz qaysi sahifadan kelganingiz;
- manzil parametrlari: `?` belgisidan keyingi hamma narsa;
- ekran kengligi va sahifani robot ochgan-ochmagani.

GoatCounter har qanday sayt kabi IP-manzil va brauzerni ham ko'radi.
[O'z tavsifiga](https://www.goatcounter.com/help/privacy) ko'ra, u IP-manzilni
saqlamaydi: statistikada mamlakat, til, brauzer va tizim qoladi. Hisoblagich cookie
qo'ymaydi.

Sayt ko'rishlardan tashqari tugallangan amallarni ham belgilaydi:

| Bo'lim | Qaysi amallar | Hisoblagichdagi nomlar |
|---|---|---|
| Kalkulyatorlar | hisobladingiz, umumiy riskni tekshirdingiz, Monte Carlo ishga tushirdingiz | `calculator_completed`, `risk_exposure_completed`, `monte_carlo_completed` |
| Savdoga tayyorgarlik | rejani saqladingiz yoki ochdingiz, risk limiti haqida ogohlantirish ko'rdingiz, strategiyani saqladingiz, brokerni tekshirdingiz | `trade_plan_saved`, `trade_plan_opened`, `risk_limit_warning_shown`, `strategy_version_saved`, `broker_check_completed` |
| Jurnal | namunani ochdingiz, savdolarni yukladingiz, savdoni tahlil qildingiz, Monte Carlo ochdingiz, haftani ko'rdingiz, hisobotni yuklab oldingiz, soliq hisobini ochdingiz | `journal_demo_opened`, `journal_import_completed`, `journal_quality_imported`, `trade_review_completed`, `journal_monte_carlo_opened`, `weekly_review_viewed`, `weekly_report_exported`, `journal_tax_summary_opened` |
| O'qish | «Dastlabki 15 daqiqa», Replay, imtihon, mashq, tayyorlik testi, bob kvizi, yo'l xaritasi diagnostikasi yoki yangiliklar simulyatorini tugatdingiz; pattern yoki pozitsiya trenajyorida javob berdingiz | `first15_completed`, `replay_completed`, `exam_completed`, `training_task_completed`, `risk_profile_completed`, `chapter_quiz_passed`, `roadmap_diag_done`, `news_sim_completed`, `pattern_trainer_answered`, `position_management_answered` |
| Bozor ma'lumotlari | juftliklar tahlilini ochdingiz; strategiyalar, juftliklar yoki overfitting haqidagi javobni ko'rdingiz | `market_analytics_viewed`, `strategy_ranking_revealed`, `multipair_answered`, `overfitting_revealed` |
| Kabinet | tavsiya bo'yicha o'tdingiz, nusxani yuklab oldingiz yoki tikladingiz, brauzerdan ma'lumotni asrashni so'radingiz | `dashboard_next_opened`, `backup_exported`, `backup_restored`, `storage_persistence_requested` |
| Sahifa bahosi | «ha» yoki «yo'q» tugmasini bosdingiz | `feedback_yes`, `feedback_no` |

Amal haqida faqat uning nomi yuboriladi. Unda summa, savdo, valyuta juftligi, test
javoblari va imtihon natijasi yo'q.

**Hisoblagichni qanday o'chirish mumkin.** Istalgan sahifa manzilining oxiriga
`#toggle-goatcounter` qo'shing va sahifani bir marta yangilang. `DISABLED` so'zi bor xabar
chiqadi: bu brauzer endi sanalmaydi. Odatda reklama bloklagichi ham yordam beradi.
Saytdagi qolgan hamma narsa ishlayveradi.

## Boshqa saytlarga so'rovlar

| Sayt | Qachon | Nima yuboriladi |
|---|---|---|
| `mukhammadamir-akbarov.github.io` | doim: saytning o'zi shu yerda (GitHub Pages) | sahifa manzili |
| `fonts.googleapis.com`, `fonts.gstatic.com` | har bir sahifada | Google shriftlari so'rovi |
| `api.github.com` | har bir sahifada, har varaqda bir marta | loyiha yulduzlari soni so'rovi |
| `open.er-api.com` | bosh sahifada: ochilganda va har 5 daqiqada | yevro kursi so'rovi, hamma uchun bir xil |
| `api.frankfurter.app` | pip va pozitsiya kalkulyatorlarida, joriy kurs belgisi qo'yilgan bo'lsa | tanlangan juftlikning ikki valyutasi |
| `unpkg.com` | sxemali sahifalarda, masalan yo'l xaritasida | sxemani chizadigan dastur so'rovi |
| `telegram.org` | faqat [mini-ilova](tools/mini-app.md) sahifasida | sahifani Telegram bilan bog'laydigan skript so'rovi |
| `giscus.app` | sahifa pastidagi izohlargacha tushganingizda | sahifa manzili |

Bu saytlarning har biri IP-manzilingiz va brauzeringizni ko'radi. Depozit, lot, risk va
o'zingiz yozgan kurs hech qayerga yuborilmaydi.

[Pip kalkulyatorida](tools/pip-calculator.md) joriy kurs belgisi boshidanoq qo'yilgan,
[pozitsiya kalkulyatorida](tools/position-calculator.md) uni o'zingiz qo'yasiz. Belgi
bo'lmasa, kurs sahifaning o'zidagi jadvaldan olinadi.

**Izohlar yoqilgan.** Ularni giscus ko'rsatadi, ular GitHub Discussions'da saqlanadi.
Yozish uchun GitHub orqali kirish kerak. Izohni hamma akkauntingiz nomi bilan ko'radi va
unga GitHub siyosati amal qiladi.

**Havolalar va «Ulashish».** Broker, regulyator va manba saytlari faqat havolani
bosganingizda ochiladi. Sahifa pastidagi «Telegramda yuborish» ham oddiy havola: u Telegramga
sahifa manzili va sarlavhasini beradi, kimga yuborishni o'zingiz tanlaysiz. Natija rasmini o'zingiz, o'zingiz tanlagan joyga yuborasiz.

## Internetsiz ishlash va eslatmalar

Birinchi tashrifda sayt asosiy sahifalar va kalkulyatorlarni brauzerga saqlaydi, keyin esa
har bir ochilgan sahifani. Shu tufayli u [tarmoqsiz](offline.md) ishlaydi. Bu nusxalar
qurilmangizda qoladi.

Kartochkalar eslatmasi uni [kartochkalar](tools/flashcards.md) sahifasida yoqmaguningizcha
o'chiq turadi. Uning serveri yo'q: saytni ochganingizda brauzer sanani o'zi tekshiradi.

## Brauzerda nima saqlanadi

Bu yozuvlarni brauzeringizdan foydalanadigan har bir kishi ko'ra oladi.

| Nima | Kalitlar |
|---|---|
| **O'qish**: o'qilgan sahifalar, mashg'ulot kunlari, kvizlar, imtihon, yo'l xaritasi diagnostikasi, «Mening progressim», trenajyor rekordlari | `fx-progress-v1`, `fx-activity-v1`, `fx-quiz-v1`, `forex_quiz_best`, `forex_exam_…`, `forex_first15_v1`, `forex_onboarding_v1`, `forex_challenge_v1`, `forex_replay_stats`, `ftk_roadmap_diag_v1`, `ftk-progress-…`, `ftk_…_best` |
| **Kartochkalar va xatolar**: nimani yodladingiz, kunlar seriyasi, testlardagi xatolar, mashqlar navbati | `ftk-flash-…`, `forex_mistake_cards_v1`, `forex_training_queue_v1` |
| **Savdolar**: to'liq jurnal, uning xulosasi, risk tarixi, rejalar, strategiyalar | `forex_journal_…`, `forex_trade_drafts_v1`, `forex_strategy_playbooks_v1` |
| **Hisob-kitob va tekshiruvlar**: kalkulyator sozlamalari va ular uchun jurnaldan olingan summalar, oxirgi vayron bo'lish xavfi, tayyorlik testi natijasi, realga tayyorlik tekshiruvi urinishlari va demo hisobning boshlang'ich depoziti, savdo oldidan tekshiruvlar soni | `forex_tool_settings_v1`, `ftk-mc-last`, `forex_risk_profile_v1`, `ftk-readiness-tries`, `ftk-pretrade-…` |
| **Xizmat ma'lumotlari**: oxirgi nusxa sanasi, o'zbek kirill yoki lotin yozuvi | `forex_data_meta_v1`, `fx-uz-script` |
| **Mayda belgilar**, nusxaga kirmaydi: eslatmalar, sahifa baholari, menyu maslahati, «Saytni brauzerda oching» eslatmasi, yorug' yoki qorong'i ko'rinish, o'chirilgan hisoblagich, izohlarga kirish | `ftk-remind-…`, `fx-feedback:…`, `fx_menu_seen_v1`, `ftk-tg-banner`, `__palette`, `skipgc`, `giscus-session` |

## Nusxani yuklab olish va ma'lumotlarni o'chirish

1. **Yuklab olish.** [O'quvchi kabinetida](extras/dashboard.md) «JSON eksport» tugmasini
   bosing. Faylga jadvaldagi hamma narsa kiradi, oxirgi qatordan tashqari. Fayl
   shifrlanmagan va unda butun jurnalingiz bor: uni hech qayerga joylamang.
2. **Tiklash.** O'sha yerda «JSON import» tugmasini bosing va shu faylni tanlang.
3. **O'quv ma'lumotlarini o'chirish.** O'sha yerda «Kabinet ma'lumotlarini tozalash»
   tugmasini bosing. Nusxaga kiradigan narsalarning o'zi o'chadi. Ularni faqat fayldan
   tiklash mumkin.
4. **Hammasini o'chirish.** Brauzer sozlamalarida saytlar ma'lumotlarini toping va
   `mukhammadamir-akbarov.github.io` uchun o'chiring. Yozuvlar bilan birga mayda belgilar
   va tarmoqsiz ishlash uchun saqlangan sahifalar ham yo'qoladi.

GitHub'dagi fikr va izohlar bu yo'l bilan o'chmaydi: ularni GitHub'ning o'zida o'chirish kerak.
