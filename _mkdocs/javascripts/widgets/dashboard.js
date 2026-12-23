/*
 * Student dashboard: one local page that connects progress, exam, replay and journal.
 * Reads localStorage only; no network, no server state.
 */
(function () {
  var root = document.getElementById("student-dashboard");
  if (!root) return;

  var lang = (document.documentElement.lang || "ru").slice(0, 2).toLowerCase();
  if (lang !== "en" && lang !== "uz") lang = "ru";

  var T = {
    ru: {
      title: "Твой учебный цикл",
      subtitle: "Учусь -> тренируюсь -> веду журнал -> исправляю слабые места.",
      level: "Уровень",
      score: "Готовность",
      progress: "Обучение",
      exam: "Экзамен",
      replay: "Replay",
      journal: "Журнал",
      quizzes: "Квизы",
      quizzesMeta: "глав сдано на 3/3",
      streak: "Стрик обучения",
      streakDays: function (n) {
        var m = n % 10, h = n % 100;
        if (m === 1 && h !== 11) return "день";
        if (m >= 2 && m <= 4 && (h < 12 || h > 14)) return "дня";
        return "дней";
      },
      streakMeta: "всего активных дней",
      streakZero: "Отметь страницу прочитанной или сдай квиз — стрик начнётся.",
      weekGoal: "недельная цель",
      retakeTitle: "🔁 Пора повторить квизы",
      retakeMeta: "Прошло 3+ недели со сдачи — повторение закрепляет материал.",
      chTitle: "🏁 Челлендж 30 дней",
      chIntro: "Каждый день — одно мини-задание: глава, расчёт и карточки. 15–20 минут, 30 дней подряд — и привычка учиться готова.",
      chStart: "Начать челлендж",
      chDay: function (d, n) { return "День " + d + " из 30 · выполнено " + n; },
      chTask: "Задание дня",
      chRead: "Прочитай главу", chCalc: "Посчитай в калькуляторе", chFlash: "Повтори карточки",
      chMark: "Задание дня выполнено", chDoneToday: "✅ Сегодня засчитано — до завтра!",
      chFinished: function (n) { return "Челлендж завершён: " + n + " из 30 дней. " + (n >= 25 ? "Это уже привычка 🔥" : "Попробуй ещё раз — цель 25+."); },
      chRestart: "Начать заново",
      bdTitle: "🏆 Достижения",
      bdCount: function (n, t) { return "Открыто " + n + " из " + t + ". У закрытых значков написано, как их получить."; },
      bdGot: "✓ Получено",
      shBtn: "📤 Поделиться результатом",
      shExam: function (p) { return "Экзамен Forex Toolkit сдан на " + p + "% 🔥"; },
      shStreak: function (n) { return "🔥 " + n + " " + this.streakDays(n) + " учёбы подряд в Forex Toolkit"; },
      shDefault: "📚 Учу форекс с Forex Toolkit",
      shGuide: "Учебник", shQuiz: "Квизы", shExamLbl: "Экзамен", shBest: "Лучшая серия, дн.", shBadges: "Значки",
      shNote: "Образовательный проект — не финансовый совет",
      shSaved: "Картинка скачана, текст скопирован — вставь их в Telegram.",
      shDone: "Готово — спасибо, что делишься!",
      shAlt: "Карточка с твоим прогрессом",
      bd: {
        firstPage: ["Первая страница", "Прочитай любую страницу учебника"],
        halfGuide: ["Половина пути", "Прочитай 50% учебника"],
        fullGuide: ["Весь учебник", "Прочитай все страницы учебника"],
        firstQuiz: ["Первый квиз", "Сдай мини-квиз в конце главы"],
        allQuizzes: ["Все квизы", "Сдай мини-квизы всех глав"],
        exam: ["Экзамен сдан", "Сдай итоговый экзамен"],
        week: ["Неделя подряд", "Учись 7 дней без пропуска"],
        month: ["30 дней подряд", "Учись 30 дней без пропуска — пройди челлендж"],
        cards: ["50 карточек", "Выучи 50 флеш-карточек"],
        drill: ["Снайпер лота", "Набери 9+ из 10 в тренажёре размера позиции"],
        profile: ["Знаю свой риск", "Пройди тест готовности"],
        replay: ["50 сделок в replay", "Отыграй 50 сделок в replay-тренажёре"],
        journal: ["Первая запись", "Внеси сделку в веб-журнал"],
        discipline: ["Железная дисциплина", "20+ сделок в журнале и ≥ 95% по правилам"]
      },
      declTitle: "🧾 Скоро срок налоговой декларации",
      declBody: function (year, n) {
        return "За " + year + " год в журнале " + n + " сделок. Декларацию по итогам года подают до 1 апреля " +
          (year + 1) + " в кабинете my.soliq.uz. Годовой итог — прибыли минус убытки — журнал уже посчитал.";
      },
      declLink: "Открыть годовой итог в журнале",
      next: "Следующий шаг",
      profileTitle: "Тест готовности",
      profileMeta: "Отвечает на вопрос, стоит ли тебе торговать вообще.",
      profileBands: {
        excellent: "Отличный профиль", good: "Хороший профиль",
        borderline: "Пограничный профиль — сначала укрепи слабые зоны",
        high_risk: "Высокий риск — пока не начинай",
        critical: "Критический риск — торговать сейчас не стоит"
      },
      read: "Пройдено страниц",
      best: "Лучший результат",
      notPassed: "не сдан",
      passed: "сдан",
      trades: "сделок",
      noData: "нет данных",
      winrate: "Win Rate",
      avgR: "средний R",
      weak: "слабость",
      replayCats: { u: "восходящий тренд", d: "нисходящий тренд", s: "флэт" },
      discipline: "дисциплина",
      pnl: "P&L",
      export: "Экспорт JSON",
      import: "Импорт JSON",
      importReady: "Резервная копия восстановлена.",
      importBad: "Не удалось прочитать backup: файл повреждён или имеет неизвестную версию.",
      previewTitle: "Проверь перед восстановлением",
      previewVersion: "Версия backup",
      previewDate: "Дата экспорта",
      previewProgress: "Пройденные страницы",
      previewJournal: "Сделки в журнале",
      previewPlans: "Планы сделок",
      previewReplay: "Replay-сделки",
      previewSettings: "Настройки инструментов",
      previewStrategies: "Версии стратегий", previewTraining: "Упражнения Replay",
      present: "есть",
      absent: "нет",
      restore: "Восстановить данные",
      cancel: "Отмена",
      dataTitle: "Защита локальных данных", lastBackup: "Последний backup", never: "ещё не создавался",
      backupFresh: "Резервная копия свежая.", backupStale: "Сделай новый backup: прошло 30 дней или данные ещё не сохранялись.",
      storageStatus: "Хранилище браузера", storagePersistent: "постоянное", storageTemporary: "может быть очищено браузером",
      requestStorage: "Запросить постоянное хранение",
      reset: "Очистить данные кабинета",
      confirmReset: "Очистить прогресс, экзамен, Replay, полный журнал, планы и настройки в этом браузере?",
      beginner: "Beginner",
      demo: "Demo Ready",
      riskReady: "Risk Ready",
      liveCaution: "Live Caution",
      steps: {
        profile: "Пройди тест готовности — он отвечает, стоит ли тебе торговать вообще.",
        progress: "Прочитай базовые разделы и отмечай страницы как пройденные.",
        exam: "Пройди итоговый экзамен минимум на 80%.",
        replay: "Сделай Replay-тренировку и сохрани статистику.",
        journal: "Загрузи CSV в веб-журнал, чтобы увидеть дисциплину.",
        discipline: "Сначала исправь нарушения правил. Цель: дисциплина 95%+.",
        replayWeak: "Повтори ошибочные Replay-эпизоды в категории: {category}.",
        risk: "Переходи только через демо и маленький риск. Реал не должен быть первым тестом.",
        good: "Продолжай цикл: журнал -> вывод -> одно правило на следующую неделю."
      },
      links: {
        profile: "Пройти тест",
        progress: "Открыть прогресс",
        exam: "Открыть экзамен",
        replay: "Открыть Replay",
        journal: "Открыть веб-журнал",
        quizzes: "К главам"
      }
    },
    en: {
      title: "Your Learning Loop",
      subtitle: "Learn -> practise -> journal -> fix weak spots.",
      level: "Level",
      score: "Readiness",
      progress: "Learning",
      exam: "Exam",
      replay: "Replay",
      journal: "Journal",
      quizzes: "Quizzes",
      quizzesMeta: "chapters passed 3/3",
      streak: "Learning streak",
      streakDays: function (n) { return n === 1 ? "day" : "days"; },
      streakMeta: "total active days",
      streakZero: "Mark a page as read or pass a quiz to start your streak.",
      weekGoal: "weekly goal",
      retakeTitle: "🔁 Time to retake these quizzes",
      retakeMeta: "Passed 3+ weeks ago — spaced review locks the material in.",
      chTitle: "🏁 30-day challenge",
      chIntro: "One mini-task a day: a chapter, a calculation and flashcards. 15–20 minutes, 30 days in a row — and the study habit is built.",
      chStart: "Start the challenge",
      chDay: function (d, n) { return "Day " + d + " of 30 · done " + n; },
      chTask: "Today's task",
      chRead: "Read a chapter", chCalc: "Run a calculator", chFlash: "Review flashcards",
      chMark: "Today's task is done", chDoneToday: "✅ Counted for today — see you tomorrow!",
      chFinished: function (n) { return "Challenge complete: " + n + " of 30 days. " + (n >= 25 ? "That's a habit now 🔥" : "Try again — aim for 25+."); },
      chRestart: "Start over",
      bdTitle: "🏆 Achievements",
      bdCount: function (n, t) { return n + " of " + t + " unlocked. Locked badges tell you how to earn them."; },
      bdGot: "✓ Earned",
      shBtn: "📤 Share my progress",
      shExam: function (p) { return "Passed the Forex Toolkit exam with " + p + "% 🔥"; },
      shStreak: function (n) { return "🔥 " + n + " days of study in a row on Forex Toolkit"; },
      shDefault: "📚 Learning forex with Forex Toolkit",
      shGuide: "Guide", shQuiz: "Quizzes", shExamLbl: "Exam", shBest: "Best streak, days", shBadges: "Badges",
      shNote: "An educational project — not financial advice",
      shSaved: "Image downloaded and text copied — paste them into Telegram.",
      shDone: "Done — thanks for sharing!",
      shAlt: "Card with your progress",
      bd: {
        firstPage: ["First page", "Read any page of the guide"],
        halfGuide: ["Halfway there", "Read 50% of the guide"],
        fullGuide: ["Whole guide", "Read every page of the guide"],
        firstQuiz: ["First quiz", "Pass the mini-quiz at the end of a chapter"],
        allQuizzes: ["All quizzes", "Pass the mini-quizzes of every chapter"],
        exam: ["Exam passed", "Pass the final exam"],
        week: ["Week in a row", "Study 7 days without a break"],
        month: ["30 days in a row", "Study 30 days without a break — finish the challenge"],
        cards: ["50 flashcards", "Learn 50 flashcards"],
        drill: ["Lot sniper", "Score 9+ of 10 in the position-sizing drill"],
        profile: ["I know my risk", "Take the readiness test"],
        replay: ["50 replay trades", "Play 50 trades in the replay trainer"],
        journal: ["First entry", "Log a trade in the web journal"],
        discipline: ["Iron discipline", "20+ journal trades and ≥ 95% by the rules"]
      },
      declTitle: "🧾 The tax return deadline is close",
      declBody: function (year, n) {
        return "Your journal holds " + n + " trades from " + year + ". The annual return is filed by 1 April " +
          (year + 1) + " at my.soliq.uz. The journal has already worked out the annual total — profits minus losses.";
      },
      declLink: "Open the annual total in the journal",
      next: "Next step",
      profileTitle: "Readiness test",
      profileMeta: "Answers whether you should be trading at all.",
      profileBands: {
        excellent: "Excellent profile", good: "Good profile",
        borderline: "Borderline — close the weak areas first",
        high_risk: "High risk — do not start yet",
        critical: "Critical risk — trading now is a bad idea"
      },
      read: "Pages completed",
      best: "Best score",
      notPassed: "not passed",
      passed: "passed",
      trades: "trades",
      noData: "no data",
      winrate: "Win Rate",
      avgR: "avg R",
      weak: "weak spot",
      replayCats: { u: "uptrend", d: "downtrend", s: "sideways" },
      discipline: "discipline",
      pnl: "P&L",
      export: "Export JSON",
      import: "Import JSON",
      importReady: "Backup restored.",
      importBad: "Could not read the backup: the file is damaged or uses an unknown version.",
      previewTitle: "Review before restoring",
      previewVersion: "Backup version",
      previewDate: "Export date",
      previewProgress: "Completed pages",
      previewJournal: "Journal trades",
      previewPlans: "Trade plans",
      previewReplay: "Replay trades",
      previewSettings: "Tool settings",
      previewStrategies: "Strategy versions", previewTraining: "Replay exercises",
      present: "present",
      absent: "absent",
      restore: "Restore data",
      cancel: "Cancel",
      dataTitle: "Local data protection", lastBackup: "Last backup", never: "not created yet",
      backupFresh: "The backup is recent.", backupStale: "Create a new backup: 30 days passed or no backup exists.",
      storageStatus: "Browser storage", storagePersistent: "persistent", storageTemporary: "may be cleared by the browser",
      requestStorage: "Request persistent storage",
      reset: "Clear dashboard data",
      confirmReset: "Clear progress, exam, Replay, full journal, trade plans and settings in this browser?",
      beginner: "Beginner",
      demo: "Demo Ready",
      riskReady: "Risk Ready",
      liveCaution: "Live Caution",
      steps: {
        profile: "Take the readiness test — it answers whether you should be trading at all.",
        progress: "Read the core sections and mark pages as completed.",
        exam: "Pass the final exam with at least 80%.",
        replay: "Complete a Replay session and save the statistics.",
        journal: "Upload a CSV to the web journal to see discipline.",
        discipline: "Fix rule violations first. Target: 95%+ discipline.",
        replayWeak: "Repeat failed Replay episodes in: {category}.",
        risk: "Move through demo and tiny risk only. Live money must not be the first test.",
        good: "Keep the loop going: journal -> insight -> one rule for next week."
      },
      links: {
        profile: "Take the test",
        progress: "Open progress",
        exam: "Open exam",
        replay: "Open Replay",
        journal: "Open web journal",
        quizzes: "To the chapters"
      }
    },
    uz: {
      title: "Sizning o'quv siklingiz",
      subtitle: "O'rganish -> mashq -> jurnal -> zaif joylarni tuzatish.",
      level: "Daraja",
      score: "Tayyorlik",
      progress: "O'qish",
      exam: "Imtihon",
      replay: "Replay",
      journal: "Jurnal",
      quizzes: "Viktorinalar",
      quizzesMeta: "ta bob 3/3 ga topshirilgan",
      streak: "O'qish seriyasi",
      streakDays: function () { return "kun"; },
      streakMeta: "jami faol kunlar",
      streakZero: "Seriyani boshlash uchun sahifani o'qilgan deb belgilang yoki viktorina topshiring.",
      weekGoal: "haftalik maqsad",
      retakeTitle: "🔁 Bu viktorinalarni qayta topshiring",
      retakeMeta: "3+ hafta oldin topshirilgan — takrorlash materialni mustahkamlaydi.",
      chTitle: "🏁 30 kunlik challenge",
      chIntro: "Har kuni bitta mini-topshiriq: bob, hisob-kitob va kartochkalar. 15–20 daqiqa, ketma-ket 30 kun — va o'qish odati tayyor.",
      chStart: "Challengeni boshlash",
      chDay: function (d, n) { return "30 kundan " + d + "-kun · bajarildi " + n; },
      chTask: "Kun topshirig'i",
      chRead: "Bobni o'qing", chCalc: "Kalkulyatorda hisoblang", chFlash: "Kartochkalarni takrorlang",
      chMark: "Kun topshirig'i bajarildi", chDoneToday: "✅ Bugun hisoblandi — ertagacha!",
      chFinished: function (n) { return "Challenge tugadi: 30 kundan " + n + " kun. " + (n >= 25 ? "Bu endi odat 🔥" : "Yana urinib ko'ring — maqsad 25+."); },
      chRestart: "Qaytadan boshlash",
      bdTitle: "🏆 Yutuqlar",
      bdCount: function (n, t) { return t + " tadan " + n + " tasi ochildi. Yopiq nishonlarda ularni qanday olish yozilgan."; },
      bdGot: "✓ Olindi",
      shBtn: "📤 Natijani ulashish",
      shExam: function (p) { return "Forex Toolkit imtihoni " + p + "% bilan topshirildi 🔥"; },
      shStreak: function (n) { return "🔥 Forex Toolkit'da ketma-ket " + n + " kun o'qish"; },
      shDefault: "📚 Forex Toolkit bilan forexni o'rganyapman",
      shGuide: "Qo'llanma", shQuiz: "Kvizlar", shExamLbl: "Imtihon", shBest: "Eng uzun seriya, kun", shBadges: "Nishonlar",
      shNote: "O'quv loyihasi — moliyaviy maslahat emas",
      shSaved: "Rasm yuklab olindi, matn nusxalandi — ularni Telegramga joylang.",
      shDone: "Tayyor — ulashganingiz uchun rahmat!",
      shAlt: "Sizning natijangiz kartochkasi",
      bd: {
        firstPage: ["Birinchi sahifa", "Qo'llanmaning istalgan sahifasini o'qing"],
        halfGuide: ["Yo'lning yarmi", "Qo'llanmaning 50% ini o'qing"],
        fullGuide: ["Butun qo'llanma", "Qo'llanmaning barcha sahifalarini o'qing"],
        firstQuiz: ["Birinchi kviz", "Bob oxiridagi mini-kvizdan o'ting"],
        allQuizzes: ["Barcha kvizlar", "Barcha boblarning mini-kvizlaridan o'ting"],
        exam: ["Imtihon topshirildi", "Yakuniy imtihondan o'ting"],
        week: ["Ketma-ket hafta", "7 kun uzluksiz o'qing"],
        month: ["Ketma-ket 30 kun", "30 kun uzluksiz o'qing — challengeni yakunlang"],
        cards: ["50 ta kartochka", "50 ta flesh-kartochkani yodlang"],
        drill: ["Lot snayperi", "Pozitsiya hajmi trenajyorida 10 dan 9+ to'plang"],
        profile: ["Riskimni bilaman", "Tayyorlik testidan o'ting"],
        replay: ["Replayda 50 savdo", "Replay-trenajyorda 50 savdo o'ynang"],
        journal: ["Birinchi yozuv", "Veb-jurnalga savdo kiriting"],
        discipline: ["Temir intizom", "Jurnalda 20+ savdo va ≥ 95% qoida bo'yicha"]
      },
      declTitle: "🧾 Soliq deklaratsiyasi muddati yaqin",
      declBody: function (year, n) {
        return year + " yil uchun jurnalda " + n + " ta savdo bor. Yillik deklaratsiya " + (year + 1) +
          "-yil 1-aprelgacha my.soliq.uz kabinetida topshiriladi. Yillik yakunni — foyda minus zarar — jurnal allaqachon hisoblagan.";
      },
      declLink: "Jurnalda yillik yakunni ochish",
      next: "Keyingi qadam",
      profileTitle: "Tayyorlik testi",
      profileMeta: "Umuman savdo qilish kerakmi degan savolga javob beradi.",
      profileBands: {
        excellent: "A'lo profil", good: "Yaxshi profil",
        borderline: "Chegarada — avval zaif tomonlarni yoping",
        high_risk: "Yuqori risk — hozircha boshlamang",
        critical: "Kritik risk — hozir savdo qilish yaxshi fikr emas"
      },
      read: "O'qilgan sahifalar",
      best: "Eng yaxshi natija",
      notPassed: "topshirilmagan",
      passed: "topshirildi",
      trades: "savdo",
      noData: "ma'lumot yo'q",
      winrate: "Win Rate",
      avgR: "o'rtacha R",
      weak: "zaiflik",
      replayCats: { u: "ko'tarilish trendi", d: "pasayish trendi", s: "flet" },
      discipline: "intizom",
      pnl: "P&L",
      export: "JSON eksport",
      import: "JSON import",
      importReady: "Zaxira nusxasi tiklandi.",
      importBad: "Backup o'qilmadi: fayl buzilgan yoki versiyasi noma'lum.",
      previewTitle: "Tiklashdan oldin tekshiring",
      previewVersion: "Backup versiyasi",
      previewDate: "Eksport sanasi",
      previewProgress: "O'qilgan sahifalar",
      previewJournal: "Jurnaldagi savdolar",
      previewPlans: "Savdo rejalari",
      previewReplay: "Replay savdolari",
      previewSettings: "Asbob sozlamalari",
      previewStrategies: "Strategiya versiyalari", previewTraining: "Replay mashqlari",
      present: "bor",
      absent: "yo'q",
      restore: "Ma'lumotlarni tiklash",
      cancel: "Bekor qilish",
      dataTitle: "Mahalliy ma'lumotlarni himoyalash", lastBackup: "Oxirgi backup", never: "hali yaratilmagan",
      backupFresh: "Zaxira nusxasi yangi.", backupStale: "Yangi backup yarating: 30 kun o'tdi yoki backup yo'q.",
      storageStatus: "Brauzer xotirasi", storagePersistent: "doimiy", storageTemporary: "brauzer tomonidan tozalanishi mumkin",
      requestStorage: "Doimiy saqlashni so'rash",
      reset: "Kabinet ma'lumotlarini tozalash",
      confirmReset: "Bu brauzerdagi progress, imtihon, Replay, to'liq jurnal, rejalar va sozlamalar tozalansinmi?",
      beginner: "Beginner",
      demo: "Demo Ready",
      riskReady: "Risk Ready",
      liveCaution: "Live Caution",
      steps: {
        profile: "Tayyorlik testini topshiring — u umuman savdo qilish kerakmi degan savolga javob beradi.",
        progress: "Asosiy bo'limlarni o'qing va sahifalarni o'qilgan deb belgilang.",
        exam: "Yakuniy imtihonni kamida 80% bilan topshiring.",
        replay: "Replay mashqini bajaring va statistikani saqlang.",
        journal: "Intizomni ko'rish uchun veb-jurnalga CSV yuklang.",
        discipline: "Avval qoidabuzarliklarni tuzating. Maqsad: 95%+ intizom.",
        replayWeak: "Replaydagi xato epizodlarni takrorlang: {category}.",
        risk: "Faqat demo va kichik risk orqali o'ting. Real pul birinchi test bo'lmasin.",
        good: "Siklni davom ettiring: jurnal -> xulosa -> keyingi hafta uchun bitta qoida."
      },
      links: {
        profile: "Testni topshirish",
        progress: "Progressni ochish",
        exam: "Imtihonni ochish",
        replay: "Replayni ochish",
        journal: "Veb-jurnalni ochish",
        quizzes: "Boblarga"
      }
    }
  }[lang];

  var BACKUP_VERSION = 4;
  // Глав гайда с мини-квизами (#chapter-quiz). Синхронно держит unit-тест
  // tests/test_chapter_quiz_bank.py — добавил главу с квизом, подними и тут.
  var QUIZ_CHAPTERS = 21;
  var KEYS = [
    "fx-progress-v1",
    "fx-quiz-v1",
    "fx-activity-v1",
    "forex_exam_passed",
    "forex_exam_best",
    "forex_replay_stats",
    "forex_journal_summary",
    "forex_journal_data_v2",
    "forex_trade_drafts_v1",
    "forex_tool_settings_v1",
    "forex_first15_v1",
    "forex_journal_risk_history_v1",
    "forex_strategy_playbooks_v1",
    "forex_training_queue_v1",
    "forex_data_meta_v1",
    "fx-uz-script",
    "forex_quiz_best",
    "ftk-mc-last",
    "ftk-flash-session",
    "ftk-flash-streak",
    "ftk-flash-lastday",
    "forex_risk_profile_v1",
    "ftk_roadmap_diag_v1",
    "ftk_dom_best",
    "ftk_drill_best",
    "forex_onboarding_v1",
    "forex_challenge_v1",
    "forex_mistake_cards_v1",
    "ftk_news_best"
  ];
  // Динамические ключи: состояние каждой из 104 карточек (ftk-flash-<idx>).
  // Захардкодить их все нельзя — колода растёт; собираем по префиксу.
  var KEY_PREFIXES = ["ftk-flash-"];
  var JSON_KEYS = {
    "fx-progress-v1": "array",
    "fx-quiz-v1": "object",
    "fx-activity-v1": "array",
    "forex_replay_stats": "object",
    "forex_journal_summary": "object",
    "forex_journal_data_v2": "object",
    "forex_trade_drafts_v1": "array",
    "forex_tool_settings_v1": "object",
    "forex_first15_v1": "object",
    "forex_journal_risk_history_v1": "array",
    "forex_strategy_playbooks_v1": "array",
    "forex_training_queue_v1": "array",
    "forex_data_meta_v1": "object",
    "forex_risk_profile_v1": "object",
    "ftk_roadmap_diag_v1": "object",
    "forex_onboarding_v1": "object",
    "forex_challenge_v1": "object",
    "forex_mistake_cards_v1": "array"
  };
  var pendingRestore = null;

  function readJSON(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }

  function readNumber(key) {
    try {
      var n = parseFloat(localStorage.getItem(key) || "0");
      return isFinite(n) ? n : 0;
    } catch (e) {
      return 0;
    }
  }

  function safeText(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  function page(path) {
    var sameSection = path.indexOf("extras/") === 0;
    return sameSection ? "../" + path.replace(/^extras\//, "") : "../../" + path;
  }

  function navTotal() {
    var paths = {};
    Array.prototype.slice.call(document.querySelectorAll(".md-nav--primary .md-nav__link[href]")).forEach(function (a) {
      try {
        var url = new URL(a.getAttribute("href"), location.href);
        if (url.host === location.host) paths[url.pathname] = true;
      } catch (e) {}
    });
    return Math.max(1, Object.keys(paths).length);
  }

  function pct(value, digits) {
    return (value || 0).toFixed(digits == null ? 0 : digits) + "%";
  }

  function money(value) {
    var n = parseFloat(value || 0);
    var sign = n > 0 ? "+" : "";
    return sign + "$" + n.toFixed(2);
  }

  function collect() {
    var done = readJSON("fx-progress-v1", []);
    if (!Array.isArray(done)) done = [];
    var quizzes = readJSON("fx-quiz-v1", {});
    if (!quizzes || typeof quizzes !== "object" || Array.isArray(quizzes)) quizzes = {};
    var quizPassed = Object.keys(quizzes).filter(function (key) {
      return quizzes[key] && quizzes[key].passed;
    }).length;
    var total = navTotal();
    var progressPct = Math.min(100, done.length / total * 100);
    var examBest = readNumber("forex_exam_best");
    var examPassed = false;
    try { examPassed = localStorage.getItem("forex_exam_passed") === "1"; } catch (e) {}
    var replay = readJSON("forex_replay_stats", null);
    var journal = readJSON("forex_journal_summary", null);
    var profile = readJSON("forex_risk_profile_v1", null);
    if (profile && typeof profile.percent !== "number") profile = null;

    var readiness = 0;
    readiness += Math.min(35, progressPct * 0.35);
    readiness += examPassed ? 25 : Math.min(20, examBest * 0.2);
    readiness += replay && replay.trades ? 20 : 0;
    readiness += journal && journal.trades ? 20 : 0;
    readiness = Math.round(Math.min(100, readiness));

    var discipline = journal && isFinite(parseFloat(journal.discipline)) ? parseFloat(journal.discipline) : 0;
    var level = T.beginner;
    if (readiness >= 35 && examPassed) level = T.demo;
    if (readiness >= 70 && examPassed && replay && replay.trades && journal && journal.trades) level = T.riskReady;
    if (readiness >= 85 && discipline >= 95) level = T.liveCaution;

    var next = T.steps.good;
    // Тест готовности — первый шаг для новичка. У того, кто уже ведёт журнал,
    // конкретный совет полезнее; непройденный тест всё равно виден карточкой.
    if (!profile && !(journal && journal.trades)) next = T.steps.profile;
    else if (progressPct < 20) next = T.steps.progress;
    else if (!examPassed) next = T.steps.exam;
    else if (!replay || !replay.trades) next = T.steps.replay;
    else if (!journal || !journal.trades) next = T.steps.journal;
    else if (discipline && discipline < 95) next = T.steps.discipline;
    else if (replay && replay.weakCategory) {
      next = T.steps.replayWeak.replace(
        "{category}",
        T.replayCats[replay.weakCategory] || replay.weakCategory
      );
    }
    else if (level === T.liveCaution || level === T.riskReady) next = T.steps.risk;

    var activity = readJSON("fx-activity-v1", []);
    if (!Array.isArray(activity)) activity = [];

    return { done: done, total: total, progressPct: progressPct, examBest: examBest, examPassed: examPassed, replay: replay, journal: journal, profile: profile, readiness: readiness, level: level, next: next, quizPassed: quizPassed, quizTotal: QUIZ_CHAPTERS, streak: streakFromDays(activity, new Date()), activeDays: activity.length, weekActive: weekActiveDays(activity, new Date()) };
  }

  function card(title, value, meta, href, linkText, status) {
    return [
      '<section class="sd-card sd-card--' + status + '">',
      '  <div class="sd-card__title">' + safeText(title) + '</div>',
      '  <div class="sd-card__value">' + safeText(value) + '</div>',
      '  <div class="sd-card__meta">' + safeText(meta) + '</div>',
      href ? '  <a class="sd-card__link" href="' + href + '">' + safeText(linkText) + '</a>' : '',
      '</section>'
    ].join("");
  }

  // Декларация подаётся до 1 апреля за прошедший год, а узнаёт человек об этом
  // из статьи, прочитанной полгода назад. Напоминание живёт только с января по
  // март: в остальное время это шум, а не помощь. Логика вынесена и принимает
  // дату, иначе тест зависел бы от того, в каком месяце его запустили.
  function declarationDue(today, rows) {
    var month = today.getMonth() + 1;
    var year = today.getFullYear() - 1;
    var counted = 0;
    (rows || []).forEach(function (row) {
      if (String(row && row.date ? row.date : "").slice(0, 4) === String(year)) counted++;
    });
    // Нет сделок за прошлый год — декларировать нечего, молчим.
    return { due: month <= 3 && counted > 0, year: year, trades: counted };
  }

  window.__fxDeclarationDue = function (isoDate, rows) {
    return declarationDue(new Date(isoDate), rows);
  };

  function dayStamp(d) {
    return (
      d.getFullYear() + "-" +
      String(d.getMonth() + 1).padStart(2, "0") + "-" +
      String(d.getDate()).padStart(2, "0")
    );
  }

  // Дни подряд, заканчивающиеся сегодням или вчера: если сегодня активности
  // ещё не было, стрик не обрывается — он просто ждёт первого действия дня.
  function streakFromDays(days, today) {
    var set = {};
    (days || []).forEach(function (d) {
      if (typeof d === "string" && /^\d{4}-\d{2}-\d{2}$/.test(d)) set[d] = true;
    });
    var cursor = new Date(today.getFullYear(), today.getMonth(), today.getDate());
    if (!set[dayStamp(cursor)]) cursor.setDate(cursor.getDate() - 1);
    var n = 0;
    while (set[dayStamp(cursor)]) {
      n++;
      cursor.setDate(cursor.getDate() - 1);
    }
    return n;
  }

  window.__fxStreakFromDays = function (days, isoDate) {
    return streakFromDays(days, new Date(isoDate));
  };

  var WEEK_GOAL = 5;
  var DAY_MS = 24 * 60 * 60 * 1000;

  function mondayOf(d) {
    var c = new Date(d.getFullYear(), d.getMonth(), d.getDate());
    c.setDate(c.getDate() - ((c.getDay() + 6) % 7)); // неделя начинается с пн
    return c;
  }

  function weekActiveDays(days, today) {
    var monday = dayStamp(mondayOf(today));
    var todayStamp = dayStamp(today);
    var seen = {};
    (days || []).forEach(function (d) {
      if (typeof d === "string" && d >= monday && d <= todayStamp) seen[d] = true;
    });
    return Object.keys(seen).length;
  }

  window.__fxWeekActiveDays = function (days, isoDate) {
    return weekActiveDays(days, new Date(isoDate));
  };

  // Ключ квиза → путь главы от корня локали. Заголовки не дублируем: берём
  // локализованный текст ссылки из левой навигации (unit-тест сверяет ключи).
  var CHAPTER_PATHS = {
    "technical-analysis": "docs/technical-analysis/",
    "strategy-details": "docs/strategy-details/",
    "real-analysis": "docs/real-analysis/",
    "order-types-mechanics": "docs/order-types-mechanics/",
    "fundamental-analysis-guide": "docs/fundamental-analysis-guide/",
    "broker-mechanics-101": "docs/broker-mechanics-101/",
    "crypto-trading-guide": "growth/crypto-trading-guide/",
    "order-flow-volume-profile": "growth/order-flow-volume-profile/",
    "stocks-basics": "growth/stocks-basics/",
    "breakeven-protocol": "practice/breakeven-protocol/",
    "cycle-theory": "practice/cycle-theory/",
    "gold-trading": "practice/gold-trading/",
    "lot-discipline": "practice/lot-discipline/",
    "market-structure": "practice/market-structure/",
    "news-trading-protocol": "practice/news-trading-protocol/",
    "scaling-in": "practice/scaling-in/",
    "trading-sessions": "practice/trading-sessions/",
    "scam-protection": "uz/scam-protection/",
    "withdrawal-guide": "uz/withdrawal-guide/",
    "swap-free": "uz/swap-free/",
    "law-faq": "uz/law-faq/"
  };

  var RETAKE_AFTER_DAYS = 21;

  function navLink(path) {
    var plain = path.replace(/\/+$/, "");
    var anchors = document.querySelectorAll(".md-nav--primary .md-nav__link[href]");
    for (var i = 0; i < anchors.length; i++) {
      try {
        var url = new URL(anchors[i].getAttribute("href"), location.href);
        if (url.host === location.host &&
            url.pathname.replace(/\/+$/, "").slice(-plain.length) === plain) {
          return { href: url.pathname, title: anchors[i].textContent.trim() };
        }
      } catch (e) {}
    }
    return { href: page(path), title: plain };
  }

  // Сданные 3+ недели назад квизы: интервальное повторение закрепляет материал.
  function staleQuizzes(now) {
    var quiz = readJSON("fx-quiz-v1", {});
    var out = [];
    Object.keys(CHAPTER_PATHS).forEach(function (key) {
      var r = quiz[key];
      if (!r || !r.passed || !r.updatedAt) return;
      var when = new Date(r.updatedAt).getTime();
      if (isFinite(when) && now - when > RETAKE_AFTER_DAYS * DAY_MS) out.push(key);
    });
    return out;
  }

  window.__fxStaleQuizzes = function (isoDate) {
    return staleQuizzes(new Date(isoDate).getTime());
  };

  function retakeBlock() {
    var keys = staleQuizzes(Date.now());
    if (!keys.length) return "";
    var items = keys
      .map(function (key) {
        var link = navLink(CHAPTER_PATHS[key]);
        return '<li><a href="' + link.href + '">' + safeText(link.title) + "</a></li>";
      })
      .join("");
    return [
      '<section class="sd-data-health" id="sd-retake">',
      "<h3>" + safeText(T.retakeTitle) + "</h3>",
      "<p>" + safeText(T.retakeMeta) + "</p>",
      "<ul>" + items + "</ul>",
      "</section>"
    ].join("");
  }

  // Челлендж 30 дней: старт — дата в forex_challenge_v1, день засчитан, если в
  // fx-activity-v1 есть эта дата (любое учебное действие или кнопка «выполнено»).
  // ponytail: задание дня не проверяет, что сделаны именно глава+расчёт+карточки —
  // калькуляторы активность не пишут; честность на пользователе.
  var CHALLENGE_DAYS = 30;
  var CHALLENGE_CALCS = [
    "tools/position-calculator/", "tools/margin-calculator/", "tools/pip-calculator/",
    "tools/winrate-rr-calculator/", "tools/cost-calculator/", "tools/risk-exposure-calculator/",
    "tools/drawdown-recovery/", "tools/compound-calculator/", "tools/sizing-drill/",
    "tools/risk-of-ruin/"
  ];

  function challengeState(start, days, today) {
    var s = new Date(start + "T00:00:00");
    var t = new Date(today.getFullYear(), today.getMonth(), today.getDate());
    var day = Math.round((t - s) / DAY_MS) + 1;
    var set = {};
    (days || []).forEach(function (d) { set[d] = true; });
    var cells = [];
    var done = 0;
    for (var i = 0; i < CHALLENGE_DAYS; i++) {
      var c = new Date(s.getFullYear(), s.getMonth(), s.getDate() + i);
      var st = set[dayStamp(c)] ? "done" : i < day - 1 ? "missed" : i === day - 1 ? "today" : "future";
      if (st === "done") done++;
      cells.push(st);
    }
    return { day: day, done: done, cells: cells, finished: day > CHALLENGE_DAYS };
  }

  window.__fxChallenge = function (start, days, isoDate) {
    return challengeState(start, days, new Date(isoDate + "T12:00:00"));
  };

  function challengeBlock() {
    var saved = readJSON("forex_challenge_v1", null);
    var head = '<section class="sd-data-health" id="sd-challenge"><h3>' + safeText(T.chTitle) + "</h3>";
    if (!saved || !/^\d{4}-\d{2}-\d{2}$/.test(saved.start || "")) {
      return head + "<p>" + safeText(T.chIntro) + '</p><div class="sd-actions"><button type="button" id="sd-ch-start">' +
        safeText(T.chStart) + "</button></div></section>";
    }
    var st = challengeState(saved.start, readJSON("fx-activity-v1", []), new Date());
    var icons = { done: "✅", missed: "▫️", today: "🔸", future: "⬜" };
    var grid = '<p class="sd-ch-grid" aria-hidden="true">' + st.cells.map(function (c) { return icons[c]; }).join("") + "</p>";
    if (st.finished) {
      return head + grid + "<p><strong>" + safeText(T.chFinished(st.done)) + '</strong></p><div class="sd-actions">' +
        '<button type="button" id="sd-ch-start">' + safeText(T.chRestart) + "</button></div></section>";
    }
    var keys = Object.keys(CHAPTER_PATHS);
    var chapter = navLink(CHAPTER_PATHS[keys[(st.day - 1) % keys.length]]);
    var calc = navLink(CHALLENGE_CALCS[(st.day - 1) % CHALLENGE_CALCS.length]);
    var todayDone = st.cells[st.day - 1] === "done";
    return head + "<p><strong>" + safeText(T.chDay(st.day, st.done)) + "</strong></p>" + grid +
      "<p>" + safeText(T.chTask) + ":</p><ol>" +
      "<li>" + safeText(T.chRead) + ': <a href="' + chapter.href + '">' + safeText(chapter.title) + "</a></li>" +
      "<li>" + safeText(T.chCalc) + ': <a href="' + calc.href + '">' + safeText(calc.title) + "</a></li>" +
      '<li><a href="' + page("tools/flashcards/") + '">' + safeText(T.chFlash) + "</a></li></ol>" +
      (todayDone
        ? "<p>" + safeText(T.chDoneToday) + "</p>"
        : '<div class="sd-actions"><button type="button" id="sd-ch-mark">' + safeText(T.chMark) + "</button></div>") +
      "</section>";
  }

  // Самая длинная серия дней подряд за всю историю: значок за неделю не должен
  // пропадать, когда текущая серия оборвалась.
  function longestStreak(days) {
    var uniq = {};
    (days || []).forEach(function (d) { if (/^\d{4}-\d{2}-\d{2}$/.test(d)) uniq[d] = true; });
    var best = 0, run = 0, prev = null;
    Object.keys(uniq).sort().forEach(function (d) {
      var t = new Date(d + "T12:00:00").getTime();
      run = prev !== null && Math.round((t - prev) / DAY_MS) === 1 ? run + 1 : 1;
      if (run > best) best = run;
      prev = t;
    });
    return best;
  }

  window.__fxLongestStreak = longestStreak;

  // Достижения — чистая функция от уже сохранённого прогресса: своего ключа у них
  // нет, бэкапить нечего, разойтись с реальным прогрессом они не могут.
  // Значков за прибыль нет намеренно: награждаем учёбу и дисциплину, а не риск.
  function badgeList(b) {
    return [
      ["firstPage", "📖", b.pages >= 1],
      ["halfGuide", "📚", b.progressPct >= 50],
      ["fullGuide", "🎓", b.progressPct >= 100],
      ["firstQuiz", "✏️", b.quizPassed >= 1],
      ["allQuizzes", "🧠", b.quizPassed >= b.quizTotal],
      ["exam", "🏅", !!b.examPassed],
      ["week", "🔥", b.maxStreak >= 7],
      ["month", "🏁", b.maxStreak >= 30],
      ["cards", "🃏", b.flashLearned >= 50],
      ["drill", "🎯", b.drillBest >= 9],
      ["profile", "🛡️", !!b.profile],
      ["replay", "⏪", b.replayTrades >= 50],
      ["journal", "📒", b.journalTrades >= 1],
      ["discipline", "🧘", b.journalTrades >= 20 && b.discipline >= 95]
    ].map(function (r) { return { id: r[0], icon: r[1], ok: !!r[2] }; });
  }

  window.__fxBadges = badgeList;

  // Карточка выучена при streak ≥ 3 (LEARNED_THRESHOLD в tools/flashcards.md).
  function flashLearned() {
    var cards = {};
    collectDynamicKeys(cards);
    return Object.keys(cards).filter(function (k) {
      if (!/^ftk-flash-\d+$/.test(k)) return false;
      try { return (JSON.parse(cards[k]) || {}).streak >= 3; } catch (e) { return false; }
    }).length;
  }

  function badgeStats(s) {
    return {
      pages: s.done.length,
      progressPct: s.progressPct,
      quizPassed: s.quizPassed,
      quizTotal: s.quizTotal,
      examPassed: s.examPassed,
      examBest: s.examBest,
      maxStreak: longestStreak(readJSON("fx-activity-v1", [])),
      flashLearned: flashLearned(),
      drillBest: readNumber("ftk_drill_best"),
      profile: s.profile,
      replayTrades: (s.replay && s.replay.trades) || 0,
      journalTrades: (s.journal && s.journal.trades) || 0,
      discipline: (s.journal && parseFloat(s.journal.discipline)) || 0
    };
  }

  function badgesBlock(list) {
    var got = list.filter(function (b) { return b.ok; }).length;
    return '<section class="sd-data-health" id="sd-badges"><h3>' + safeText(T.bdTitle) + "</h3><p>" +
      safeText(T.bdCount(got, list.length)) + '</p><ul class="sd-badges">' +
      list.map(function (b) {
        var t = T.bd[b.id];
        return '<li class="sd-badge' + (b.ok ? " is-on" : "") + '"><span class="sd-badge__icon" aria-hidden="true">' +
          b.icon + "</span><strong>" + safeText(t[0]) + "</strong><small>" + safeText(b.ok ? T.bdGot : t[1]) + "</small></li>";
      }).join("") + "</ul>" +
      '<div class="sd-actions"><button type="button" id="sd-share">' + safeText(T.shBtn) + "</button></div>" +
      '<div id="sd-share-out" aria-live="polite"></div></section>';
  }

  // Карточка «поделиться»: только учёба — без денег и P&L журнала. Делимся
  // привычкой и знаниями, а не прибылью: хвастовство сделками толкает к риску.
  function shareSummary(b, badges) {
    var headline = b.examPassed ? T.shExam(Math.round(b.examBest))
      : b.maxStreak >= 7 ? T.shStreak(b.maxStreak)
      : T.shDefault;
    var earned = badges.filter(function (x) { return x.ok; });
    var rows = [
      [T.shGuide, Math.round(b.progressPct) + "%"],
      [T.shQuiz, b.quizPassed + "/" + b.quizTotal],
      [T.shExamLbl, b.examBest > 0 ? Math.round(b.examBest) + "%" : "—"],
      [T.shBest, String(b.maxStreak)],
      [T.shBadges, earned.length + "/" + badges.length]
    ];
    return {
      headline: headline,
      rows: rows,
      icons: earned.map(function (x) { return x.icon; }).join(" "),
      text: headline + "\n" + rows.map(function (r) { return r[0] + ": " + r[1]; }).join(" · ")
    };
  }

  window.__fxShareSummary = shareSummary;

  function drawShareCard(sum, url) {
    var c = document.createElement("canvas");
    c.width = 1200;
    c.height = 630;
    var ctx = c.getContext("2d");
    var font = '-apple-system, "Segoe UI", Roboto, Arial, sans-serif';
    var g = ctx.createLinearGradient(0, 0, 1200, 630);
    g.addColorStop(0, "#0d1117");
    g.addColorStop(1, "#0f2a3d");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1200, 630);
    ctx.strokeStyle = "#2dd4bf";
    ctx.lineWidth = 6;
    ctx.strokeRect(24, 24, 1152, 582);

    ctx.fillStyle = "#5eead4";
    ctx.font = "bold 28px " + font;
    ctx.fillText("📈 Forex Toolkit", 70, 100);

    // Заголовок переносим по словам: «Экзамен … сдан на 90% 🔥» не влезает в строку на UZ.
    ctx.fillStyle = "#ffffff";
    ctx.font = "bold 52px " + font;
    var line = "", y = 180;
    sum.headline.split(" ").forEach(function (w) {
      var test = line ? line + " " + w : w;
      if (line && ctx.measureText(test).width > 1060) { ctx.fillText(line, 70, y); y += 62; line = w; }
      else line = test;
    });
    ctx.fillText(line, 70, y, 1060);

    var tw = 1060 / sum.rows.length;
    sum.rows.forEach(function (r, i) {
      var x = 70 + i * tw;
      ctx.fillStyle = "rgba(45,212,191,0.12)";
      ctx.fillRect(x, 300, tw - 16, 150);
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold 50px " + font;
      ctx.fillText(r[1], x + 20, 378, tw - 56);
      ctx.fillStyle = "rgba(230,237,243,0.75)";
      ctx.font = "22px " + font;
      ctx.fillText(r[0], x + 20, 422, tw - 56);
    });

    if (sum.icons) {
      ctx.font = "38px " + font;
      ctx.fillText(sum.icons, 70, 512, 1060);
    }
    ctx.fillStyle = "#5eead4";
    ctx.font = "bold 24px " + font;
    ctx.fillText(url.replace(/^https?:\/\//, "").replace(/\/$/, ""), 70, 560, 1060);
    ctx.fillStyle = "rgba(230,237,243,0.5)";
    ctx.font = "italic 18px " + font;
    ctx.fillText(T.shNote, 70, 590, 1060);
    return c;
  }

  function shareResult() {
    var s = collect();
    var b = badgeStats(s);
    var sum = shareSummary(b, badgeList(b));
    var url = window.FXW ? window.FXW.siteUrl() : location.origin + "/";
    var canvas = drawShareCard(sum, url);
    var out = document.getElementById("sd-share-out");
    out.innerHTML = '<img class="sd-share-img" src="' + canvas.toDataURL("image/png") + '" alt="' + safeText(T.shAlt) + '">';
    if (!window.FXW || !window.FXW.shareCanvas) return;
    window.FXW.shareCanvas(canvas, "forex-toolkit-progress.png", sum.text + "\n" + url).then(function (how) {
      if (how === "cancelled") return;
      out.insertAdjacentHTML("beforeend", "<p>" + safeText(how === "shared" ? T.shDone : T.shSaved) + "</p>");
    });
  }

  function declarationBlock() {
    var data = readJSON("forex_journal_data_v2", {});
    var state = declarationDue(new Date(), (data && data.rows) || []);
    if (!state.due) return "";
    return [
      '<section class="sd-data-health is-warning" id="sd-declaration">',
      '<h3>' + safeText(T.declTitle) + "</h3>",
      "<p>" + safeText(T.declBody(state.year, state.trades)) + "</p>",
      '<a class="sd-card__link" href="' + page("journal/web-journal/") + '">' +
        safeText(T.declLink) + "</a>",
      "</section>"
    ].join("");
  }

  function render() {
    var s = collect();
    var meta = readJSON("forex_data_meta_v1", {});
    var lastBackup = meta && meta.lastBackupAt ? new Date(meta.lastBackupAt) : null;
    var backupAge = lastBackup && !isNaN(lastBackup.getTime()) ? Date.now() - lastBackup.getTime() : Infinity;
    var backupStale = backupAge > 30 * 24 * 60 * 60 * 1000;
    var replayMeta = s.replay && s.replay.trades
      ? s.replay.trades + " " + T.trades + " · " + T.winrate + " " + (s.replay.wr || 0) + "% · " + T.avgR + " " + (s.replay.avgR || "0.00") + "R"
      : T.noData;
    if (s.replay && s.replay.weakCategory) {
      replayMeta += " · " + T.weak + ": " +
        (T.replayCats[s.replay.weakCategory] || s.replay.weakCategory);
    }
    var journalMeta = s.journal && s.journal.trades
      ? s.journal.trades + " " + T.trades + " · " + T.discipline + " " + (s.journal.discipline == null ? "—" : pct(parseFloat(s.journal.discipline), 1)) + " · " + T.pnl + " " + money(s.journal.pnl || 0)
      : T.noData;

    root.innerHTML = [
      '<style>',
      '.student-dashboard{margin:1.4rem 0}.sd-hero{padding:1.2rem 1.4rem;border:1px solid var(--md-default-fg-color--lightest);border-radius:14px;background:linear-gradient(135deg,rgba(59,130,246,.16),rgba(45,212,191,.08));margin-bottom:1rem}.sd-hero h2{margin:.1rem 0 .3rem}.sd-hero p{margin:.2rem 0;color:var(--md-default-fg-color--light)}.sd-level{display:flex;gap:1rem;flex-wrap:wrap;margin-top:1rem}.sd-pill{background:var(--md-default-bg-color);border:1px solid var(--md-default-fg-color--lightest);border-radius:999px;padding:.45rem .8rem;font-weight:700}.sd-bar{height:12px;background:var(--md-default-fg-color--lightest);border-radius:99px;overflow:hidden;margin-top:.8rem}.sd-fill{height:100%;background:linear-gradient(90deg,#3b82f6,#22c55e);border-radius:99px}.sd-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.85rem;margin:1rem 0}@media(max-width:700px){.sd-grid{grid-template-columns:1fr}}.sd-card{background:var(--md-code-bg-color);border:1px solid var(--md-default-fg-color--lightest);border-radius:12px;padding:1rem}.sd-card--ok{border-left:4px solid #22c55e}.sd-card--warn{border-left:4px solid #f59e0b}.sd-card__title{font-size:.82rem;text-transform:uppercase;letter-spacing:.04em;color:var(--md-default-fg-color--light);font-weight:700}.sd-card__value{font-size:1.55rem;font-weight:800;margin:.25rem 0;color:var(--md-primary-fg-color)}.sd-card__meta{font-size:.86rem;color:var(--md-default-fg-color--light);min-height:2.1em}.sd-card__link{display:inline-block;margin-top:.65rem;font-weight:700}.sd-next{border:1px solid rgba(45,212,191,.45);background:rgba(45,212,191,.08);border-radius:12px;padding:1rem 1.2rem;margin-top:1rem}.sd-actions{display:flex;gap:.6rem;flex-wrap:wrap;margin-top:1rem}.sd-actions button,.sd-actions label{display:inline-flex;align-items:center;gap:.35rem;border:0;border-radius:7px;padding:.58rem .9rem;background:var(--md-primary-fg-color);color:var(--md-primary-bg-color);font-weight:700;cursor:pointer;font:inherit}.sd-actions .sd-secondary{background:var(--md-code-bg-color);color:var(--md-default-fg-color);border:1px solid var(--md-default-fg-color--lightest)}.sd-actions input{display:none}.sd-note{font-size:.82rem;color:var(--md-default-fg-color--light);margin-top:.7rem}.sd-restore,.sd-data-health{margin-top:1rem;padding:1rem 1.1rem;border:1px solid rgba(59,130,246,.45);border-radius:12px;background:rgba(59,130,246,.07)}.sd-data-health.is-warning{border-color:#f59e0b;background:rgba(245,158,11,.08)}.sd-data-health h3,.sd-restore h3{margin:0 0 .65rem}.sd-preview{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.4rem 1rem;margin:.6rem 0 1rem;padding:0;list-style:none}.sd-ch-grid{font-size:1.15rem;letter-spacing:.1rem;line-height:1.6;word-break:break-all}#student-dashboard .sd-badges{display:grid;grid-template-columns:repeat(auto-fill,minmax(6rem,1fr));gap:.6rem;list-style:none;margin:.6rem 0 0;padding:0}#student-dashboard .sd-badge{display:flex;flex-direction:column;align-items:center;gap:.15rem;margin:0;padding:.7rem .5rem;text-align:center;border:1px dashed var(--md-default-fg-color--lighter);border-radius:10px;background:var(--md-default-bg-color)}#student-dashboard .sd-badge.is-on{border:1px solid #22c55e;background:rgba(34,197,94,.08)}.sd-badge__icon{font-size:1.8rem;line-height:1.2;filter:grayscale(1);opacity:.45}.sd-badge.is-on .sd-badge__icon{filter:none;opacity:1}.sd-share-img{display:block;max-width:100%;height:auto;margin-top:.8rem;border-radius:10px}.sd-badge small{font-size:.75rem;line-height:1.3;color:var(--md-default-fg-color--light)}.sd-preview li{padding:.35rem 0;border-bottom:1px solid var(--md-default-fg-color--lightest)}@media(max-width:600px){.sd-preview{grid-template-columns:1fr}}',
      '</style>',
      '<div class="sd-hero">',
      '  <h2>' + safeText(T.title) + '</h2>',
      '  <p>' + safeText(T.subtitle) + '</p>',
      '  <div class="sd-level"><span class="sd-pill">' + safeText(T.level) + ': ' + safeText(s.level) + '</span><span class="sd-pill">' + safeText(T.score) + ': ' + s.readiness + '%</span></div>',
      '  <div class="sd-bar" aria-hidden="true"><div class="sd-fill" style="width:' + s.readiness + '%"></div></div>',
      '</div>',
      '<div class="sd-grid">',
      card(T.profileTitle,
        s.profile ? s.profile.percent.toFixed(1) + '%' : T.noData,
        s.profile ? T.profileBands[s.profile.band] || '' : T.profileMeta,
        page('tools/risk-profile/'), T.links.profile,
        s.profile && s.profile.percent >= 50 ? 'ok' : 'warn'),
      card(T.progress, Math.round(s.progressPct) + '%', T.read + ': ' + s.done.length + ' / ' + s.total, page('extras/progress/'), T.links.progress, s.progressPct >= 20 ? 'ok' : 'warn'),
      card(T.exam, s.examPassed ? T.passed : T.notPassed, T.best + ': ' + s.examBest + '%', page('tools/exam/'), T.links.exam, s.examPassed ? 'ok' : 'warn'),
      card(T.replay, s.replay && s.replay.trades ? s.replay.trades + ' ' + T.trades : T.noData, replayMeta, page('tools/replay-trainer/'), T.links.replay, s.replay && s.replay.trades ? 'ok' : 'warn'),
      card(T.journal, s.journal && s.journal.trades ? s.journal.trades + ' ' + T.trades : T.noData, journalMeta, page('journal/web-journal/'), T.links.journal, s.journal && s.journal.trades ? 'ok' : 'warn'),
      card(T.quizzes, s.quizPassed + ' / ' + s.quizTotal, T.quizzesMeta, page('forex-guide/'), T.links.quizzes, s.quizPassed * 2 >= s.quizTotal ? 'ok' : 'warn'),
      card(T.streak,
        '🔥 ' + s.streak + ' ' + T.streakDays(s.streak),
        s.streak > 0
          ? T.streakMeta + ': ' + s.activeDays + ' · ' + T.weekGoal + ': ' + Math.min(s.weekActive, WEEK_GOAL) + '/' + WEEK_GOAL
          : T.streakZero,
        null, null,
        s.streak > 0 ? 'ok' : 'warn'),
      '</div>',
      challengeBlock(),
      declarationBlock(),
      retakeBlock(),
      badgesBlock(badgeList(badgeStats(s))),
      '<div class="sd-next"><strong>' + safeText(T.next) + ':</strong> <span id="sd-next-text">' + safeText(s.next) + '</span></div>',
      '<div class="sd-actions">',
      '  <button type="button" id="sd-export">' + safeText(T.export) + '</button>',
      '  <label class="sd-secondary">' + safeText(T.import) + '<input type="file" id="sd-import" accept="application/json,.json"></label>',
      '  <button type="button" id="sd-reset" class="sd-secondary">' + safeText(T.reset) + '</button>',
      '</div>',
      '<section class="sd-data-health ' + (backupStale ? 'is-warning' : '') + '">',
      '<h3>' + safeText(T.dataTitle) + '</h3>',
      '<p><strong>' + safeText(T.lastBackup) + ':</strong> ' + safeText(lastBackup && !isNaN(lastBackup.getTime()) ? lastBackup.toLocaleDateString() : T.never) + '</p>',
      '<p>' + safeText(backupStale ? T.backupStale : T.backupFresh) + '</p>',
      '<p><strong>' + safeText(T.storageStatus) + ':</strong> <span id="sd-storage-status">...</span></p>',
      '<div class="sd-actions"><button type="button" id="sd-persist" class="sd-secondary">' + safeText(T.requestStorage) + '</button></div>',
      '</section>',
      '<section class="sd-restore" id="sd-restore" hidden></section>',
      '<div class="sd-note" id="sd-note"></div>'
    ].join("");

    document.getElementById("sd-export").addEventListener("click", exportData);
    document.getElementById("sd-import").addEventListener("change", importData);
    document.getElementById("sd-reset").addEventListener("click", resetData);
    document.getElementById("sd-persist").addEventListener("click", requestPersistentStorage);
    var chStart = document.getElementById("sd-ch-start");
    if (chStart) chStart.addEventListener("click", function () {
      try { localStorage.setItem("forex_challenge_v1", JSON.stringify({ start: dayStamp(new Date()) })); } catch (e) {}
      render();
    });
    document.getElementById("sd-share").addEventListener("click", shareResult);
    var chMark = document.getElementById("sd-ch-mark");
    if (chMark) chMark.addEventListener("click", function () {
      if (window.fxActivity) window.fxActivity();
      render();
    });
    updateStorageStatus();
  }

  function updateStorageStatus() {
    var target = document.getElementById("sd-storage-status");
    if (!target || !navigator.storage || !navigator.storage.persisted) {
      if (target) target.textContent = T.storageTemporary;
      return;
    }
    navigator.storage.persisted().then(function (persistent) {
      target.textContent = persistent ? T.storagePersistent : T.storageTemporary;
    });
  }

  function requestPersistentStorage() {
    if (!navigator.storage || !navigator.storage.persist) return updateStorageStatus();
    navigator.storage.persist().then(updateStorageStatus);
    if (window.fxTrack) window.fxTrack("storage_persistence_requested");
  }

  function collectDynamicKeys(data) {
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var key = localStorage.key(i);
        if (!key || Object.prototype.hasOwnProperty.call(data, key)) continue;
        for (var p = 0; p < KEY_PREFIXES.length; p++) {
          if (key.indexOf(KEY_PREFIXES[p]) === 0) {
            data[key] = localStorage.getItem(key);
            break;
          }
        }
      }
    } catch (e) {}
  }

  function isBackupKey(key) {
    if (KEYS.indexOf(key) !== -1) return true;
    for (var p = 0; p < KEY_PREFIXES.length; p++) {
      if (key.indexOf(KEY_PREFIXES[p]) === 0) return true;
    }
    return false;
  }

  function exportData() {
    var exportedAt = new Date().toISOString();
    try {
      var meta = readJSON("forex_data_meta_v1", {});
      meta.lastBackupAt = exportedAt;
      localStorage.setItem("forex_data_meta_v1", JSON.stringify(meta));
    } catch (e) {}
    var data = {};
    KEYS.forEach(function (key) {
      try { data[key] = localStorage.getItem(key); } catch (e) { data[key] = null; }
    });
    collectDynamicKeys(data);
    var blob = new Blob([JSON.stringify({ schema: "forex-toolkit-backup", version: BACKUP_VERSION, exported_at: exportedAt, localStorage: data }, null, 2)], { type: "application/json" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = "forex-dashboard-backup.json";
    a.click();
    URL.revokeObjectURL(url);
    if (window.fxTrack) window.fxTrack("backup_exported", { once: false });
    render();
  }

  function parsedValue(data, key, fallback) {
    if (!Object.prototype.hasOwnProperty.call(data, key) || data[key] == null) return fallback;
    try { return JSON.parse(String(data[key])); } catch (e) { return fallback; }
  }

  function validatePayload(payload) {
    if (!payload || typeof payload !== "object" || Array.isArray(payload)) throw new Error("invalid payload");
    var version = payload.version == null ? 1 : Number(payload.version);
    if (!Number.isInteger(version) || version < 1 || version > BACKUP_VERSION) throw new Error("unsupported version");
    if (payload.schema && payload.schema !== "forex-toolkit-backup") throw new Error("invalid schema");
    var data = payload.localStorage || payload;
    if (!data || typeof data !== "object" || Array.isArray(data)) throw new Error("invalid storage");
    KEYS.forEach(function (key) {
      if (!Object.prototype.hasOwnProperty.call(data, key) || data[key] == null || !JSON_KEYS[key]) return;
      var value = JSON.parse(String(data[key]));
      var expected = JSON_KEYS[key];
      if (expected === "array" && !Array.isArray(value)) throw new Error("invalid " + key);
      if (expected === "object" && (!value || typeof value !== "object" || Array.isArray(value))) throw new Error("invalid " + key);
    });
    // Динамические ключи карточек: обязаны быть валидным JSON-объектом.
    Object.keys(data).forEach(function (key) {
      if (!isBackupKey(key) || KEYS.indexOf(key) !== -1 || data[key] == null) return;
      var value = JSON.parse(String(data[key]));
      if (!value || typeof value !== "object") throw new Error("invalid " + key);
    });
    return { version: version, exportedAt: payload.exported_at || "-", data: data };
  }

  function showPreview(backup) {
    pendingRestore = backup;
    var data = backup.data;
    var progress = parsedValue(data, "fx-progress-v1", []);
    var replay = parsedValue(data, "forex_replay_stats", {});
    var journalSummary = parsedValue(data, "forex_journal_summary", {});
    var journalData = parsedValue(data, "forex_journal_data_v2", {});
    var plans = parsedValue(data, "forex_trade_drafts_v1", []);
    var settings = parsedValue(data, "forex_tool_settings_v1", null);
    var strategies = parsedValue(data, "forex_strategy_playbooks_v1", []);
    var training = parsedValue(data, "forex_training_queue_v1", []);
    var journalCount = Number(journalSummary.trades || 0);
    if (!journalCount && journalData && Array.isArray(journalData.rows)) journalCount = journalData.rows.length;
    var panel = document.getElementById("sd-restore");
    panel.innerHTML = [
      '<h3>' + safeText(T.previewTitle) + '</h3>',
      '<ul class="sd-preview">',
      '<li><strong>' + safeText(T.previewVersion) + ':</strong> ' + backup.version + '</li>',
      '<li><strong>' + safeText(T.previewDate) + ':</strong> ' + safeText(backup.exportedAt) + '</li>',
      '<li><strong>' + safeText(T.previewProgress) + ':</strong> ' + (Array.isArray(progress) ? progress.length : 0) + '</li>',
      '<li><strong>' + safeText(T.previewJournal) + ':</strong> ' + journalCount + '</li>',
      '<li><strong>' + safeText(T.previewPlans) + ':</strong> ' + (Array.isArray(plans) ? plans.length : 0) + '</li>',
      '<li><strong>' + safeText(T.previewReplay) + ':</strong> ' + Number(replay.trades || 0) + '</li>',
      '<li><strong>' + safeText(T.previewSettings) + ':</strong> ' + safeText(settings ? T.present : T.absent) + '</li>',
      '<li><strong>' + safeText(T.previewStrategies) + ':</strong> ' + (Array.isArray(strategies) ? strategies.length : 0) + '</li>',
      '<li><strong>' + safeText(T.previewTraining) + ':</strong> ' + (Array.isArray(training) ? training.length : 0) + '</li>',
      '</ul>',
      '<div class="sd-actions">',
      '<button type="button" id="sd-confirm-restore">' + safeText(T.restore) + '</button>',
      '<button type="button" id="sd-cancel-restore" class="sd-secondary">' + safeText(T.cancel) + '</button>',
      '</div>'
    ].join("");
    panel.hidden = false;
    document.getElementById("sd-confirm-restore").addEventListener("click", restoreData);
    document.getElementById("sd-cancel-restore").addEventListener("click", function () {
      pendingRestore = null;
      panel.hidden = true;
      document.getElementById("sd-import").value = "";
    });
  }

  function importData(event) {
    var file = event.target.files && event.target.files[0];
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function () {
      try {
        showPreview(validatePayload(JSON.parse(reader.result)));
      } catch (e) {
        pendingRestore = null;
        document.getElementById("sd-note").textContent = T.importBad;
      }
    };
    reader.readAsText(file);
  }

  function restoreData() {
    if (!pendingRestore) return;
    var data = pendingRestore.data;
    Object.keys(data).forEach(function (key) {
      if (!isBackupKey(key)) return;
      try {
        if (data[key] == null) localStorage.removeItem(key);
        else localStorage.setItem(key, String(data[key]));
      } catch (e) {}
    });
    pendingRestore = null;
    render();
    document.getElementById("sd-note").textContent = T.importReady;
    if (window.fxTrack) window.fxTrack("backup_restored", { once: false });
  }

  function resetData() {
    if (!window.confirm(T.confirmReset)) return;
    var doomed = KEYS.slice();
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var key = localStorage.key(i);
        if (key && isBackupKey(key) && doomed.indexOf(key) === -1) doomed.push(key);
      }
    } catch (e) {}
    doomed.forEach(function (key) {
      try { localStorage.removeItem(key); } catch (e) {}
    });
    render();
  }

  render();
})();
