/*
 * Локальный веб-анализатор торгового журнала.
 * Поддерживает расширенный CSV-шаблон и короткий формат journal_cli.py.
 * Файл читается через FileReader и никогда не отправляется в сеть.
 */
(function () {
  var root = document.getElementById("journal-widget");
  if (!root) return;

  var F = window.FXW;
  var escapeHtml = F.escape;
  var T = F.pick({
    ru: {
      fileReady: function (name, count) { return name + ": загружено строк " + count; },
      demo: "Демо-журнал",
      invalid: "Не удалось прочитать CSV или MT5 HTML. Проверь формат файла.",
      invalidHtml: "Это HTML-отчёт, но не формат MT5. В MT5: Терминал → История → правой кнопкой → «Отчёт» → сохранить как HTML. Отчёт MT4 и выгрузка из кабинета брокера пока не читаются — сохрани сделки в CSV с колонками date, pair, result_usd, risk_usd.",
      invalidCsv: "В файле не нашлось нужных колонок. Минимум: date, pair и результат (result_usd или result_r). Добавь risk_usd — без него сделка не попадёт в Monte Carlo. Разделитель — запятая или точка с запятой.",
      noRows: "В выбранном диапазоне нет закрытых сделок.",
      all: "Все",
      yes: "По правилам",
      no: "С нарушениями",
      unknown: "Не указано",
      trades: "Сделок",
      pnl: "P&L",
      rTotal: "Итого R",
      drawdown: "Макс. просадка",
      discipline: "Дисциплина",
      following: "По правилам",
      violating: "С нарушениями",
      n: "сделок",
      wr: "Win Rate",
      tableEmpty: "Нет сделок для показа.",
      full: "Не сохранено: в браузере закончилось место. Скачай резервную копию в «Кабинете» и удали старые данные.",
      saved: "Журнал сохранён на этом устройстве.",
      restored: "Восстановлен последний журнал",
      cleared: "Сохранённый журнал удалён.",
      confirmClear: function (n) {
        return (
          "Удалить импортированные сделки (" + n + ")?\n\n" +
          "Журнал хранится только в этом браузере — восстановить его можно " +
          "будет только из своего backup.\n\n" +
          "Планы из «Перед сделкой» и ручные записи останутся."
        );
      },
      noFile: "Файл ещё не выбран",
      exportReady: "Сводка экспортирована.",
      plansTitle: "Планы и открытые сделки",
      plansEmpty: "Планов пока нет. Создай первый на экране «Перед сделкой».",
      statusPlan: "План", statusOpen: "Открыта", statusClosed: "Закрыта",
      openTrade: "Отметить открытой", closeTrade: "Закрыть сделку", cancel: "Отмена",
      originalReason: "Исходная причина", resultUsd: "Результат до комиссии, USD",
      commission: "Комиссия, USD", emotion: "Эмоция", rulesKept: "Первоначальный план соблюдён?",
      stopMoved: "Стоп передвигался?", lesson: "Что повторить или исключить",
      answerYes: "Да", answerNo: "Нет",
      saveReview: "Сохранить разбор", nextFocus: "Задача на следующую неделю",
      focusStop: "Не передвигать стоп после входа ни при каких обстоятельствах.",
      focusRules: "Брать только сделки, прошедшие первоначальный чек-лист.",
      focusEmotion: "После сильной эмоции делать паузу минимум 15 минут.",
      focusProcess: "Сохранить тот же риск и собрать ещё 5 сделок по этому процессу.",
      simulate: "Смоделировать мои результаты",
      sampleWarning: function (count) { return "Для персональной модели пока мало данных: " + count + " из рекомендуемых 30 сделок."; },
      weekdays: ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
      insightSample: function (count) { return "Пока только " + count + " сделок. Для устойчивых выводов желательно 30+ в одной стратегии."; },
      insightExpectancy: function (value) { return "Средний результат на сделку: " + value + "R."; },
      insightEvening: function (count, value) { return "Вечером (после 18:00) " + count + " сделок дали " + value + "R. Проверь лимит на вечернюю торговлю."; },
      insightRules: function (count, value) { return count + " нарушений правил стоили " + value + "R. Это первая зона для исправления."; },
      insightWorst: function (label, value) { return "Слабейшая группа: " + label + " (" + value + "R). Временно сократи её или пересмотри условия входа."; },
      insightBest: function (label, value) { return "Сильнейшая группа: " + label + " (" + value + "R). Проверь, можно ли формализовать её условия."; },
      insightDiscipline: function (value) { return "Дисциплина " + value + "%. Цель перед увеличением риска — не ниже 95%."; },
      restoredName: "Сохранённый журнал",
      qualityTitle: "Проверка качества импорта", qualityFound: "Найдено", qualityValid: "Можно импортировать",
      qualityProblems: "Проблемных", qualityDuplicates: "Дубликатов", qualityMissingRisk: "Без надёжного R",
      qualityUnknown: "Неизвестные колонки", qualityPreview: "Первые 10 строк",
      qualityImportValid: "Исключить проблемы и импортировать", qualityImportAll: "Импортировать всё осознанно",
      qualityFix: "Вернуться и исправить файл", qualityIssues: "Проблемы", qualityNone: "Нет",
      issueDate: "неверная дата", issuePair: "не указан инструмент", issueResult: "нет результата",
      issueDuplicate: "дубликат", issueRisk: "нет risk_usd или result_r",
      trainingTitle: "Персональная очередь Replay", trainingEmpty: "Новых упражнений из журнала пока нет.",
      trainingOpen: "Открыть Replay", trainingStop: "10 постановок стопа до входа",
      trainingFomo: "10 осознанных пропусков без FOMO", trainingRules: "10 решений строго по процессу",
      trainingStructure: "10 упражнений по слабой структуре рынка",
      emotions: { calm: "спокойно", anxious: "тревога", frustrated: "раздражение", fomo: "FOMO (страх упустить)", angry: "злость" },
      account: "Счёт", accounts: { demo: "Демо", real: "Реальный" },
      accountFile: "С какого счёта эти сделки?",
      kept: function (n) { return "Прежних сделок осталось в журнале: " + n + "."; },
      confirmReplace: function (n) { return "Файл заменит прежний импорт этого счёта. Пропадут сделки с твоими отметками или из отчёта MT5, которых в файле нет: " + n + ". Продолжить?"; },
    },
    en: {
      fileReady: function (name, count) { return name + ": " + count + " rows loaded"; },
      demo: "Demo journal",
      invalid: "Could not read the CSV or MT5 HTML file. Check its format.",
      invalidHtml: "This is an HTML report, but not the MT5 format. In MT5: Terminal → History → right click → Report → save as HTML. MT4 reports and broker cabinet exports are not read yet — save your trades as CSV with date, pair, result_usd and risk_usd columns.",
      invalidCsv: "No usable columns found. Minimum: date, pair and a result (result_usd or result_r). Add risk_usd — without it the trade is excluded from Monte Carlo. Use a comma or semicolon as the separator.",
      noRows: "There are no closed trades in the selected range.",
      all: "All",
      yes: "Followed rules",
      no: "Rule violations",
      unknown: "Not specified",
      trades: "Trades",
      pnl: "P&L",
      rTotal: "Total R",
      drawdown: "Max drawdown",
      discipline: "Discipline",
      following: "Followed rules",
      violating: "Rule violations",
      n: "trades",
      wr: "Win Rate",
      tableEmpty: "No trades to display.",
      full: "Not saved: the browser is out of space. Download a backup in the Dashboard and delete old data.",
      saved: "Journal saved on this device.",
      restored: "Restored the latest journal",
      cleared: "Saved journal removed.",
      confirmClear: function (n) {
        return (
          "Delete the imported trades (" + n + ")?\n\n" +
          "The journal is stored in this browser only — the only way back is " +
          "your own backup.\n\n" +
          "Plans from Trade Desk and manual entries will stay."
        );
      },
      noFile: "No file selected",
      exportReady: "Summary exported.",
      plansTitle: "Plans and open trades",
      plansEmpty: "No plans yet. Create the first one on the Pre-trade Desk.",
      statusPlan: "Plan", statusOpen: "Open", statusClosed: "Closed",
      openTrade: "Mark as open", closeTrade: "Close trade", cancel: "Cancel",
      originalReason: "Original reason", resultUsd: "Result before commission, USD",
      commission: "Commission, USD", emotion: "Emotion", rulesKept: "Was the original plan followed?",
      stopMoved: "Was the stop moved?", lesson: "What to repeat or remove",
      answerYes: "Yes", answerNo: "No",
      saveReview: "Save review", nextFocus: "Task for next week",
      focusStop: "Do not move the stop after entry under any circumstances.",
      focusRules: "Take only trades that pass the original checklist.",
      focusEmotion: "Pause for at least 15 minutes after a strong emotion.",
      focusProcess: "Keep the same risk and collect 5 more trades with this process.",
      simulate: "Simulate my results",
      sampleWarning: function (count) { return "The personal model has only " + count + " of the recommended 30 trades."; },
      weekdays: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
      insightSample: function (count) { return "Only " + count + " trades so far. Aim for 30+ trades in one strategy for stable conclusions."; },
      insightExpectancy: function (value) { return "Average result per trade: " + value + "R."; },
      insightEvening: function (count, value) { return count + " evening trades (after 18:00) produced " + value + "R. Consider an evening trading limit."; },
      insightRules: function (count, value) { return count + " rule violations cost " + value + "R. This is the first area to fix."; },
      insightWorst: function (label, value) { return "Weakest group: " + label + " (" + value + "R). Reduce it temporarily or review its entry conditions."; },
      insightBest: function (label, value) { return "Strongest group: " + label + " (" + value + "R). Check whether its conditions can be formalized."; },
      insightDiscipline: function (value) { return "Discipline is " + value + "%. Target at least 95% before increasing risk."; },
      restoredName: "Saved journal",
      qualityTitle: "Import quality check", qualityFound: "Found", qualityValid: "Ready to import",
      qualityProblems: "Problem rows", qualityDuplicates: "Duplicates", qualityMissingRisk: "Without reliable R",
      qualityUnknown: "Unknown columns", qualityPreview: "First 10 rows",
      qualityImportValid: "Exclude problems and import", qualityImportAll: "Import everything explicitly",
      qualityFix: "Go back and fix the file", qualityIssues: "Issues", qualityNone: "None",
      issueDate: "invalid date", issuePair: "missing instrument", issueResult: "missing result",
      issueDuplicate: "duplicate", issueRisk: "missing risk_usd or result_r",
      trainingTitle: "Personal Replay queue", trainingEmpty: "No new journal-based exercises yet.",
      trainingOpen: "Open Replay", trainingStop: "10 stop placements before entry",
      trainingFomo: "10 intentional skips without FOMO", trainingRules: "10 decisions strictly by process",
      trainingStructure: "10 exercises on the weak market structure",
      emotions: { calm: "calm", anxious: "anxious", frustrated: "frustrated", fomo: "FOMO (fear of missing out)", angry: "angry" },
      account: "Account", accounts: { demo: "Demo", real: "Live" },
      accountFile: "Which account are these trades from?",
      kept: function (n) { return "Earlier trades kept in the journal: " + n + "."; },
      confirmReplace: function (n) { return "The file will replace the previous import of this account. Trades with your marks or from an MT5 report that are not in the file will be lost: " + n + ". Continue?"; },
    },
    uz: {
      fileReady: function (name, count) { return name + ": " + count + " qator yuklandi"; },
      demo: "Demo jurnal",
      invalid: "CSV yoki MT5 HTML faylni o'qib bo'lmadi. Formatni tekshiring.",
      invalidHtml: "Bu HTML hisobot, lekin MT5 formati emas. MT5 da: Terminal → History → o'ng tugma → Report → HTML sifatida saqlang. MT4 hisoboti va broker kabinetidan yuklamalar hozircha o'qilmaydi — savdolarni date, pair, result_usd va risk_usd ustunlari bilan CSV ga saqlang.",
      invalidCsv: "Faylda kerakli ustunlar topilmadi. Eng kami: date, pair va natija (result_usd yoki result_r). risk_usd qo'shing — usiz savdo Monte Carlo ga kirmaydi. Ajratgich — vergul yoki nuqtali vergul.",
      noRows: "Tanlangan oraliqda yopilgan savdolar yo'q.",
      all: "Barchasi",
      yes: "Qoidaga rioya",
      no: "Qoida buzilgan",
      unknown: "Ko'rsatilmagan",
      trades: "Savdolar",
      pnl: "P&L",
      rTotal: "Jami R",
      drawdown: "Maks. cho'kish",
      discipline: "Intizom",
      following: "Qoidaga rioya",
      violating: "Qoida buzilgan",
      n: "savdo",
      wr: "Win Rate",
      tableEmpty: "Ko'rsatish uchun savdo yo'q.",
      full: "Saqlanmadi: brauzerda joy tugadi. «Kabinet»da zaxira nusxani yuklab oling va eski ma'lumotlarni o'chiring.",
      saved: "Jurnal shu qurilmada saqlandi.",
      restored: "Oxirgi jurnal tiklandi",
      cleared: "Saqlangan jurnal o'chirildi.",
      confirmClear: function (n) {
        return (
          "Import qilingan savdolar (" + n + ") o'chirilsinmi?\n\n" +
          "Jurnal faqat shu brauzerda saqlanadi — uni tiklashning yagona yo'li " +
          "o'z backup faylingiz.\n\n" +
          "«Savdodan oldingi ekran» rejalari va qo'lda yozilganlar saqlanib qoladi."
        );
      },
      noFile: "Fayl tanlanmagan",
      exportReady: "Hisobot eksport qilindi.",
      plansTitle: "Rejalar va ochiq savdolar",
      plansEmpty: "Hozircha reja yo'q. Birinchi rejani «Savdodan oldingi ekran»da yarating.",
      statusPlan: "Reja", statusOpen: "Ochiq", statusClosed: "Yopiq",
      openTrade: "Ochiq deb belgilash", closeTrade: "Savdoni yopish", cancel: "Bekor qilish",
      originalReason: "Dastlabki sabab", resultUsd: "Komissiyadan oldingi natija, USD",
      commission: "Komissiya, USD", emotion: "Hissiyot", rulesKept: "Dastlabki rejaga amal qilindimi?",
      stopMoved: "Stop ko'chirildimi?", lesson: "Nimani takrorlash yoki chiqarish kerak",
      answerYes: "Ha", answerNo: "Yo'q",
      saveReview: "Tahlilni saqlash", nextFocus: "Keyingi hafta vazifasi",
      focusStop: "Kirishdan keyin stopni hech qanday holatda ko'chirmaslik.",
      focusRules: "Faqat dastlabki checklistdan o'tgan savdolarni olish.",
      focusEmotion: "Kuchli hissiyotdan keyin kamida 15 daqiqa tanaffus qilish.",
      focusProcess: "Riskni o'zgartirmasdan shu jarayon bo'yicha yana 5 savdo yig'ish.",
      simulate: "Natijalarimni modellashtirish",
      sampleWarning: function (count) { return "Shaxsiy model uchun hozircha " + count + "/30 savdo bor."; },
      weekdays: ["Du", "Se", "Cho", "Pa", "Ju", "Sha", "Ya"],
      insightSample: function (count) { return "Hozircha " + count + " ta savdo bor. Barqaror xulosa uchun bitta strategiyada 30+ savdo to'plang."; },
      insightExpectancy: function (value) { return "Har bir savdoning o'rtacha natijasi: " + value + "R."; },
      insightEvening: function (count, value) { return "Kechqurun (18:00 dan keyin) " + count + " ta savdo " + value + "R berdi. Kechki savdoga limit qo'yishni tekshiring."; },
      insightRules: function (count, value) { return count + " ta qoida buzilishi " + value + "R ga tushdi. Avval shu joyni tuzating."; },
      insightWorst: function (label, value) { return "Eng zaif guruh: " + label + " (" + value + "R). Uni vaqtincha kamaytiring yoki kirish shartlarini ko'rib chiqing."; },
      insightBest: function (label, value) { return "Eng kuchli guruh: " + label + " (" + value + "R). Uning shartlarini aniq qoidaga aylantirishni tekshiring."; },
      insightDiscipline: function (value) { return "Intizom " + value + "%. Riskni oshirishdan oldin maqsad kamida 95%."; },
      restoredName: "Saqlangan jurnal",
      qualityTitle: "Import sifatini tekshirish", qualityFound: "Topildi", qualityValid: "Importga tayyor",
      qualityProblems: "Muammoli", qualityDuplicates: "Dublikat", qualityMissingRisk: "Ishonchli R yo'q",
      qualityUnknown: "Noma'lum ustunlar", qualityPreview: "Dastlabki 10 qator",
      qualityImportValid: "Muammolarni chiqarib import qilish", qualityImportAll: "Hammasini ongli import qilish",
      qualityFix: "Faylni tuzatishga qaytish", qualityIssues: "Muammolar", qualityNone: "Yo'q",
      issueDate: "sana noto'g'ri", issuePair: "instrument yo'q", issueResult: "natija yo'q",
      issueDuplicate: "dublikat", issueRisk: "risk_usd yoki result_r yo'q",
      trainingTitle: "Shaxsiy Replay navbati", trainingEmpty: "Jurnaldan yangi mashq hozircha yo'q.",
      trainingOpen: "Replayni ochish", trainingStop: "Kirishdan oldin 10 marta stop qo'yish",
      trainingFomo: "FOMOsiz 10 ta ongli o'tkazish", trainingRules: "Jarayon bo'yicha 10 ta qaror",
      trainingStructure: "Zaif bozor tuzilmasi bo'yicha 10 mashq",
      emotions: { calm: "xotirjam", anxious: "xavotir", frustrated: "asabiylik", fomo: "FOMO (boy berish qo'rquvi)", angry: "jahl" },
      account: "Hisob", accounts: { demo: "Demo", real: "Real" },
      accountFile: "Bu savdolar qaysi hisobdan?",
      kept: function (n) { return "Jurnalda qolgan avvalgi savdolar: " + n + "."; },
      confirmReplace: function (n) { return "Fayl shu hisobning avvalgi importini almashtiradi. Siz belgilagan yoki MT5 hisobotidan olingan, lekin bu faylda yo'q savdolar o'chadi: " + n + " ta. Davom etasizmi?"; },
    },
  });

  var STORAGE_KEY = "forex_journal_data_v2";
  var PLANS_KEY = "forex_trade_drafts_v1";
  var SETTINGS_KEY = "forex_tool_settings_v1";
  var RISK_HISTORY_KEY = "forex_journal_risk_history_v1";
  var state = { rows: [], importedRows: [], sourceText: "", sourceName: "" };
  var pendingImport = null;
  var fileInput = document.getElementById("journal-file");
  var drop = document.getElementById("journal-drop");
  var demoButton = document.getElementById("journal-demo");
  var error = document.getElementById("journal-error");
  var dashboard = document.getElementById("journal-dashboard");
  var fileName = document.getElementById("journal-file-name");
  var status = document.getElementById("journal-status");
  var filters = ["journal-from", "journal-to", "journal-pair", "journal-direction", "journal-rules", "journal-account"];

  var plansPanel = document.createElement("section");
  plansPanel.id = "journal-plans";
  plansPanel.className = "journal-plans";
  dashboard.parentNode.insertBefore(plansPanel, dashboard);
  var monteCarloButton = document.createElement("button");
  monteCarloButton.id = "journal-monte-carlo";
  monteCarloButton.type = "button";
  monteCarloButton.className = "journal-button secondary";
  monteCarloButton.textContent = T.simulate;
  document.querySelector(".journal-toolbar").appendChild(monteCarloButton);

  var qualityPanel = document.createElement("section");
  qualityPanel.id = "journal-quality";
  qualityPanel.className = "journal-quality";
  qualityPanel.hidden = true;
  error.parentNode.insertBefore(qualityPanel, dashboard);

  var insightsPanel = document.querySelector(".journal-insights");
  var trainingPanel = document.createElement("section");
  trainingPanel.id = "journal-training-queue";
  trainingPanel.className = "journal-training-queue";
  insightsPanel.parentNode.insertBefore(trainingPanel, insightsPanel.nextSibling);

  window.__fxOutcome = normalizeOutcome;

  function detectDelimiter(line) {
    var options = [",", ";", "\t"];
    var best = ",", max = -1;
    options.forEach(function (delimiter) {
      var count = 0, quoted = false;
      for (var i = 0; i < line.length; i++) {
        if (line[i] === '"') quoted = !quoted;
        else if (!quoted && line[i] === delimiter) count++;
      }
      if (count > max) { max = count; best = delimiter; }
    });
    return best;
  }

  function parseCSV(text) {
    text = String(text || "").replace(/^\uFEFF/, "");
    var delimiter = detectDelimiter((text.split(/\r?\n/, 1)[0] || ""));
    var matrix = [], row = [], field = "", quoted = false;
    for (var i = 0; i < text.length; i++) {
      var ch = text[i];
      if (quoted) {
        if (ch === '"' && text[i + 1] === '"') { field += '"'; i++; }
        else if (ch === '"') quoted = false;
        else field += ch;
      } else if (ch === '"') quoted = true;
      else if (ch === delimiter) { row.push(field); field = ""; }
      else if (ch === "\n") {
        row.push(field.replace(/\r$/, ""));
        if (row.some(function (v) { return v.trim() !== ""; })) matrix.push(row);
        row = []; field = "";
      } else field += ch;
    }
    row.push(field.replace(/\r$/, ""));
    if (row.some(function (v) { return v.trim() !== ""; })) matrix.push(row);
    if (matrix.length < 2) return [];
    var headers = matrix.shift().map(function (h) { return h.trim().toLowerCase(); });
    return matrix.map(function (values) {
      var item = {};
      headers.forEach(function (h, index) { item[h] = (values[index] || "").trim(); });
      return item;
    });
  }

  function parseMT5HTML(text) {
    var documentNode = new DOMParser().parseFromString(String(text), "text/html");
    var aliases = {
      time: ["time", "время"],
      deal: ["deal", "сделка", "ticket", "тикет"],
      symbol: ["symbol", "символ", "инструмент"],
      type: ["type", "тип"],
      entry: ["direction", "entry", "направление", "вход"],
      volume: ["volume", "объем", "объём"],
      price: ["price", "цена"],
      commission: ["commission", "комиссия"],
      fee: ["fee", "сбор"],
      swap: ["swap", "своп"],
      profit: ["profit", "прибыль"],
      comment: ["comment", "комментарий"],
    };
    function canonical(value) {
      var label = String(value || "").trim().toLowerCase().replace(/:$/, "");
      var found = "";
      Object.keys(aliases).some(function (key) {
        if (aliases[key].indexOf(label) >= 0) { found = key; return true; }
        return false;
      });
      return found;
    }
    function side(value) {
      var label = String(value || "").trim().toLowerCase();
      if (label === "buy" || label === "покупка") return "buy";
      if (label === "sell" || label === "продажа") return "sell";
      return "";
    }
    function entryType(value) {
      var label = String(value || "").trim().toLowerCase().replace(/\s/g, "");
      if (label === "in" || label === "вход") return "in";
      if (["out", "outby", "closeby", "выход"].indexOf(label) >= 0) return "out";
      if (["in/out", "inout", "разворот"].indexOf(label) >= 0) return "inout";
      return "";
    }
    var deals = [];
    Array.prototype.forEach.call(documentNode.querySelectorAll("table"), function (table) {
      var rows = Array.prototype.slice.call(table.querySelectorAll("tr"));
      var headerIndex = -1, columns = {};
      rows.some(function (tr, index) {
        var labels = Array.prototype.map.call(tr.querySelectorAll("th,td"), function (cell) {
          return cell.textContent.trim();
        });
        var mapped = {};
        labels.forEach(function (label, position) {
          var key = canonical(label);
          if (key) mapped[key] = position;
        });
        var required = ["time", "deal", "symbol", "type", "entry", "volume", "price"];
        if (required.every(function (key) { return mapped[key] != null; })) {
          headerIndex = index; columns = mapped; return true;
        }
        return false;
      });
      if (headerIndex < 0) return;
      rows.slice(headerIndex + 1).forEach(function (tr) {
        var cells = Array.prototype.map.call(tr.querySelectorAll("th,td"), function (cell) {
          return cell.textContent.trim();
        });
        function get(key) { return columns[key] == null ? "" : (cells[columns[key]] || ""); }
        var dealSide = side(get("type"));
        var dealEntry = entryType(get("entry"));
        var symbol = get("symbol").toUpperCase().replace(/[^A-Z0-9._-]/g, "");
        if (!dealSide || !dealEntry || !symbol) return;
        deals.push({
          ticket: get("deal"),
          timestamp: get("time"),
          symbol: symbol,
          side: dealSide,
          entry: dealEntry,
          volume: Math.abs(number(get("volume"))),
          price: number(get("price")),
          costs: number(get("commission")) + number(get("fee")) + number(get("swap")),
          profit: number(get("profit")),
          comment: get("comment"),
        });
      });
    });
    if (!deals.length) return [];
    deals.sort(function (a, b) { return a.timestamp.localeCompare(b.timestamp); });
    var open = {}, output = [], epsilon = 1e-9;
    deals.forEach(function (deal) {
      if (!open[deal.symbol]) open[deal.symbol] = [];
      var queue = open[deal.symbol];
      if (deal.entry === "in") {
        queue.push({ deal: deal, remaining: deal.volume, costs: deal.costs });
        return;
      }
      var closeRemaining = deal.volume;
      // Разворот (in/out), как в forex_toolkit/mt5_statement.py: прибыль — только
      // за закрытую часть объёма, остаток открывает новую позицию.
      var closedVolume = deal.entry !== "inout" ? deal.volume : Math.min(deal.volume,
        queue.reduce(function (sum, lot) {
          return sum + (lot.deal.side === deal.side ? 0 : lot.remaining);
        }, 0));
      queue.forEach(function (lot) {
        if (closeRemaining <= epsilon || lot.deal.side === deal.side || lot.remaining <= epsilon) return;
        var matched = Math.min(closeRemaining, lot.remaining);
        var openRatio = matched / lot.remaining;
        var closeRatio = matched / deal.volume;
        var openCosts = lot.costs * openRatio;
        var result = openCosts + deal.profit * matched / closedVolume + deal.costs * closeRatio;
        var openParts = lot.deal.timestamp.split(/\s+/);
        output.push({
          id: deal.ticket || lot.deal.ticket,
          date: (openParts[0] || "").replace(/\./g, "-"),
          time: (openParts[1] || "").slice(0, 5),
          pair: deal.symbol,
          direction: lot.deal.side === "buy" ? "long" : "short",
          entry_price: lot.deal.price,
          lot_size: matched,
          close_price: deal.price,
          close_time: deal.timestamp,
          result_usd: result,
          outcome: result > 0 ? "win" : result < 0 ? "loss" : "be",
          lesson: deal.comment || lot.deal.comment,
        });
        lot.remaining -= matched;
        lot.costs -= openCosts;
        closeRemaining -= matched;
      });
      if (deal.entry === "inout" && closeRemaining > epsilon) {
        queue.push({ deal: deal, remaining: closeRemaining, costs: deal.costs * closeRemaining / deal.volume });
      }
      open[deal.symbol] = queue.filter(function (lot) { return lot.remaining > epsilon; });
    });
    return output;
  }

  function first(row, names) {
    for (var i = 0; i < names.length; i++) {
      if (row[names[i]] != null && row[names[i]] !== "") return row[names[i]];
    }
    return "";
  }

  function number(value) {
    var text = String(value == null ? "" : value).trim().replace(/\s/g, "");
    if (text.indexOf(",") >= 0 && text.indexOf(".") < 0) text = text.replace(",", ".");
    var result = parseFloat(text);
    return isFinite(result) ? result : 0;
  }

  function optionalNumber(value) {
    var text = String(value == null ? "" : value).trim().replace(/\s/g, "");
    if (!text) return null;
    if (text.indexOf(",") >= 0 && text.indexOf(".") < 0) text = text.replace(",", ".");
    var result = Number(text);
    return isFinite(result) ? result : null;
  }

  function validDate(value) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(String(value || ""))) return false;
    var parsed = new Date(value + "T12:00:00");
    return !isNaN(parsed.getTime()) && parsed.toISOString().slice(0, 10) === value;
  }

  // result = null — результата нет: сделка ещё открыта, а не закрыта в ноль.
  function normalizeOutcome(value, result) {
    var v = String(value || "").trim().toLowerCase();
    if (["win", "profit", "winner"].indexOf(v) >= 0) return "win";
    if (["loss", "lose", "loser"].indexOf(v) >= 0) return "loss";
    if (["be", "breakeven", "break-even"].indexOf(v) >= 0) return "be";
    if (result === null || ["open", "opened"].indexOf(v) >= 0) return "open";
    return result > 0 ? "win" : result < 0 ? "loss" : "be";
  }

  function normalizeRules(value) {
    var v = String(value || "").trim().toLowerCase();
    if (["yes", "y", "true", "1", "да", "ha"].indexOf(v) >= 0) return "yes";
    if (["no", "n", "false", "0", "нет", "yo'q", "yoq"].indexOf(v) >= 0) return "no";
    return "";
  }

  // Пусто = счёт неизвестен. Угадывать нельзя: сделка попала бы не в тот столбец.
  function normalizeAccount(value) {
    var v = String(value || "").trim().toLowerCase();
    if (["demo", "демо"].indexOf(v) >= 0) return "demo";
    return ["real", "live", "реал", "реальный"].indexOf(v) >= 0 ? "real" : "";
  }

  function normalize(rows) {
    return rows.map(function (row, index) {
      var rawPnl = first(row, ["result_usd", "pnl", "profit", "profit_usd"]);
      var rawRisk = first(row, ["risk_usd", "risk"]);
      var parsedPnl = optionalNumber(rawPnl);
      var parsedRisk = optionalNumber(rawRisk);
      var pnl = parsedPnl === null ? 0 : parsedPnl;
      var risk = parsedRisk === null ? 0 : parsedRisk;
      var rawR = first(row, ["result_r", "r_result", "pnl_r"]);
      var parsedR = optionalNumber(rawR);
      var date = first(row, ["date", "open_date"]);
      var time = first(row, ["time", "open_time"]);
      var pair = first(row, ["pair", "symbol"]).toUpperCase().replace("/", "");
      var hourMatch = String(time).match(/^(\d{1,2})/);
      var parsedDate = date ? new Date(date + "T12:00:00") : null;
      var issues = [];
      if (!validDate(date)) issues.push("date");
      if (!/^[A-Z0-9._-]{3,12}$/.test(pair)) issues.push("pair");
      if (parsedPnl === null && parsedR === null) issues.push("result");
      var rValid = parsedR !== null || (parsedRisk !== null && parsedRisk > 0 && parsedPnl !== null);
      return {
        id: first(row, ["id", "ticket"]) || String(index + 1),
        date: date,
        time: time,
        close_time: first(row, ["close_time"]),
        timestamp: Date.parse(date + "T" + (time || "00:00")) || index,
        pair: pair,
        direction: first(row, ["direction", "dir", "type"]).toLowerCase(),
        setup: first(row, ["setup", "strategy"]),
        emotion: first(row, ["emotions", "emotion", "mood"]),
        hour: hourMatch ? Math.min(23, parseInt(hourMatch[1], 10)) : null,
        weekday: parsedDate && !isNaN(parsedDate.getTime()) ? (parsedDate.getDay() + 6) % 7 : null,
        pnl: pnl,
        risk: risk,
        r: parsedR !== null ? parsedR : (risk > 0 ? pnl / risk : 0),
        rValid: rValid,
        qualityIssues: issues,
        sourceIndex: index + 1,
        outcome: normalizeOutcome(first(row, ["outcome", "result"]), parsedPnl === null ? parsedR : parsedPnl),
        rules: normalizeRules(first(row, ["followed_rules", "rules"])),
        account: normalizeAccount(row.account),
      };
    }).filter(function (row) {
      return row.date || row.pair || row.pnl || row.outcome;
    }).sort(function (a, b) { return a.timestamp - b.timestamp; });
  }

  var KNOWN_HEADERS = [
    "id", "ticket", "date", "open_date", "time", "open_time", "pair", "symbol",
    "direction", "dir", "type", "setup", "strategy", "emotions", "emotion", "mood",
    "result_usd", "pnl", "profit", "profit_usd", "risk_usd", "risk", "result_r",
    "r_result", "pnl_r", "outcome", "result", "followed_rules", "rules", "entry_price",
    "lot_size", "close_price", "close_time", "lesson", "account"
  ];

  function qualityReport(raw, rows) {
    var seen = {};
    var duplicates = 0;
    rows.forEach(function (row) {
      var fingerprint = [row.id, row.date, row.time, row.pair, row.pnl].join("|");
      row.duplicate = Boolean(seen[fingerprint]);
      if (row.duplicate) duplicates++;
      seen[fingerprint] = true;
    });
    var headers = raw.length ? Object.keys(raw[0]) : [];
    var unknown = headers.filter(function (header) { return KNOWN_HEADERS.indexOf(header) < 0; });
    var problems = rows.filter(function (row) { return row.qualityIssues.length || row.duplicate; }).length;
    return {
      found: rows.length,
      valid: rows.length - problems,
      problems: problems,
      duplicates: duplicates,
      missingRisk: rows.filter(function (row) { return !row.rValid; }).length,
      unknown: unknown
    };
  }

  // По этому ключу узнаём ту же сделку в новом файле. В MT5 это номер закрывшей
  // сделки. Номер строки CSV не годится: он меняется, когда сделку дописали сверху.
  function tradeKey(row) {
    if (row.source === "mt5") return row.id + "|" + row.pair;
    return [row.date, row.time, row.pair, row.direction,
      (Number(row.pnl) || Number(row.r) || 0).toFixed(2)].join("|");
  }

  // Старый журнал + новый файл. Отметки читателя переезжают на ту же сделку.
  // Отчёт MT5 дополняет прежние отчёты, CSV заменяет прежний импорт того же
  // счёта; сделки другого счёта остаются всегда.
  function mergeImport(old, rows, account) {
    var before = {}, fresh = {}, replaced = {};
    var mt5 = rows.some(function (row) { return row.source === "mt5"; });
    old.forEach(function (row) {
      var key = tradeKey(row);
      if (!before[key] || row.marked) before[key] = row;
    });
    rows = rows.map(function (row) {
      var key = tradeKey(row), same = before[key] || {};
      fresh[key] = true;
      var own = row.account || account || "";
      replaced[own] = true;
      row = Object.assign({}, row, { account: own || same.account || "" });
      return same.marked
        ? Object.assign(row, { marked: true, rules: same.rules || row.rules, emotion: same.emotion || row.emotion }) : row;
    });
    var kept = [], lost = 0;
    old.forEach(function (row) {
      if (fresh[tradeKey(row)]) return;
      if (!replaced[row.account || ""] || (mt5 && row.source === "mt5")) kept.push(row);
      else if (row.marked || row.source === "mt5") lost++;
    });
    return { rows: kept.concat(rows), kept: kept.length, lost: lost };
  }

  window.__fxMergeImport = mergeImport;

  function parseSource(text, kind) {
    return normalize(kind === "mt5" ? parseMT5HTML(text) : parseCSV(text));
  }

  // Сохранённые строки; у записей до января 2027 нет счёта и источника.
  function adoptRows(saved) {
    var kind = saved.kind || (/^\s*</.test(String(saved.text)) ? "mt5" : "csv");
    return (Array.isArray(saved.rows) ? saved.rows : parseSource(saved.text, kind)).map(function (row) {
      return Object.assign({}, row, {
        account: normalizeAccount(row.account), source: row.source === "mt5" || row.source === "csv" ? row.source : kind
      });
    });
  }

  function readSaved() {
    try {
      var saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
      return saved && saved.text ? saved : null;
    } catch (e) { return null; }
  }

  function issueLabels(row) {
    var labels = row.qualityIssues.map(function (issue) {
      return issue === "date" ? T.issueDate : issue === "pair" ? T.issuePair : T.issueResult;
    });
    if (row.duplicate) labels.push(T.issueDuplicate);
    if (!row.rValid) labels.push(T.issueRisk);
    return labels;
  }

  function readPlans() {
    try {
      var value = JSON.parse(localStorage.getItem(PLANS_KEY) || "[]");
      if (!Array.isArray(value)) return [];
      return value.map(function (plan, index) {
        var copy = Object.assign({}, plan);
        copy.id = copy.id || "legacy-plan-" + index + "-" + (copy.date || "unknown");
        copy.status = ["plan", "open", "closed"].indexOf(copy.status) >= 0 ? copy.status : "plan";
        if (copy.planned_reason == null) copy.planned_reason = copy.notes || "";
        return copy;
      });
    } catch (e) {
      return [];
    }
  }

  function writePlans(plans) {
    try {
      localStorage.setItem(PLANS_KEY, JSON.stringify(plans));
      error.style.display = "none";
      return true;
    } catch (e) { return storageFull(); }
  }

  function storageFull() {
    error.textContent = T.full;
    error.style.display = "block";
    error.scrollIntoView({ block: "center" }); // форма ниже, на телефоне ошибку не видно
    return false;
  }

  // «YYYY-MM-DD HH:MM» по часам читателя; пусто, если даты нет или она битая.
  function localMoment(value) {
    var date = value ? new Date(value) : null;
    return date && !isNaN(date.getTime()) ? isoDate(date) + " " + date.toTimeString().slice(0, 5) : "";
  }

  function planRows(plans) {
    return plans.filter(function (plan) { return plan.status === "closed"; }).map(function (plan, index) {
      // Ручную запись можно сделать и без суммы, только с R: тогда pnl = null,
      // и налоговый итог честно скажет, что суммы нет.
      var gross = optionalNumber(plan.result_usd);
      var pnl = gross === null ? null : gross - Math.abs(number(plan.commission_usd));
      var risk = number(plan.risk_usd);
      var r = optionalNumber(plan.result_r);
      if (r === null && risk > 0 && pnl !== null) r = pnl / risk;
      var result = pnl === null ? r : pnl;
      var closed = plan.closed_at ? new Date(plan.closed_at) : null;
      return {
        id: plan.id,
        date: plan.date || (closed && !isNaN(closed.getTime()) ? isoDate(closed) : ""),
        time: closed ? closed.toTimeString().slice(0, 5) : "",
        opened: localMoment(plan.opened_at),
        close_time: localMoment(plan.closed_at),
        timestamp: closed && !isNaN(closed.getTime()) ? closed.getTime() : Date.parse(plan.date + "T00:00") || index,
        pair: String(plan.pair || "").toUpperCase().replace("/", ""),
        direction: String(plan.direction || "").toLowerCase(),
        setup: plan.setup || "",
        emotion: plan.emotion || "",
        hour: closed && !isNaN(closed.getTime()) ? closed.getHours() : null,
        weekday: closed && !isNaN(closed.getTime()) ? (closed.getDay() + 6) % 7 : null,
        pnl: pnl,
        risk: risk,
        r: r === null ? 0 : r,
        rValid: r !== null,
        outcome: result > 0 ? "win" : result < 0 ? "loss" : "be",
        rules: plan.followed_rules === false ? "no" : plan.followed_rules === true ? "yes" : "",
        plannedReason: plan.planned_reason || "",
        reviewFocus: plan.review_focus || "",
        note: plan.review_lesson || "",
        account: normalizeAccount(plan.account),
        source: plan.source === "manual" ? "manual" : "plan",
        strategyId: plan.strategy && plan.strategy.id || "",
        strategyVersion: plan.strategy && plan.strategy.version || null
      };
    });
  }

  window.__fxPlanRows = planRows;

  function syncRows(plans) {
    plans = plans || readPlans();
    var lifecycle = planRows(plans);
    var lifecycleIds = {};
    lifecycle.forEach(function (row) { lifecycleIds[row.id] = true; });
    state.rows = state.importedRows.filter(function (row) { return !lifecycleIds[row.id]; })
      // Новые записи лежат первыми; у сделок одного дня без времени порядок — как записывали.
      .concat(lifecycle.reverse())
      .sort(function (a, b) { return a.timestamp - b.timestamp; });
  }

  function emotionLabel(value) {
    var key = String(value || "").trim();
    return T.emotions[key.toLowerCase()] || key || T.unknown;
  }

  function statusLabel(value) {
    return value === "open" ? T.statusOpen : value === "closed" ? T.statusClosed : T.statusPlan;
  }

  function reviewFocus(plan) {
    if (plan.moved_stop) return T.focusStop;
    if (plan.followed_rules === false) return T.focusRules;
    if (["anxious", "frustrated", "fomo", "angry"].indexOf(String(plan.emotion || "").toLowerCase()) >= 0) return T.focusEmotion;
    return T.focusProcess;
  }

  function choices(labels, empty) {
    return (empty ? '<option value="">' + T.unknown + '</option>' : "") + Object.keys(labels).map(function (key) {
      return '<option value="' + key + '">' + labels[key] + '</option>';
    }).join("");
  }

  function closeForm(plan) {
    return [
      '<form class="journal-review" data-plan-id="' + escapeHtml(plan.id) + '" hidden>',
      '<div class="journal-review-grid">',
      '<label><span>' + T.resultUsd + '</span><input name="result" type="number" step="0.01" required></label>',
      '<label><span>' + T.commission + '</span><input name="commission" type="number" min="0" step="0.01" value="0"></label>',
      '<label><span>' + T.emotion + '</span><select name="emotion">' + choices(T.emotions) + '</select></label>',
      '<label><span>' + T.account + '</span><select name="account">' + choices(T.accounts, true) + '</select></label>',
      '<label><span>' + T.rulesKept + '</span><select name="rules"><option value="yes">' + T.yes + '</option><option value="no">' + T.no + '</option></select></label>',
      '<label><span>' + T.stopMoved + '</span><select name="stop"><option value="no">' + T.answerNo + '</option><option value="yes">' + T.answerYes + '</option></select></label>',
      '<label class="journal-review-wide"><span>' + T.lesson + '</span><textarea name="lesson" rows="2"></textarea></label>',
      '</div>',
      '<div class="journal-actions"><button class="journal-button" type="submit">' + T.saveReview + '</button><button class="journal-button secondary" type="button" data-action="cancel-review" data-id="' + escapeHtml(plan.id) + '">' + T.cancel + '</button></div>',
      '</form>'
    ].join("");
  }

  function renderPlans() {
    var all = readPlans();
    // Ручные записи — не планы: их список живёт под формой (journal-entry.js).
    var plans = all.filter(function (plan) { return plan.source !== "manual"; });
    if (!plans.length) {
      plansPanel.innerHTML = '<h3>' + T.plansTitle + '</h3><p class="journal-plans-empty">' + T.plansEmpty + '</p>';
      return all;
    }
    plansPanel.innerHTML = '<h3>' + T.plansTitle + '</h3><div class="journal-plan-list">' + plans.filter(function (plan, index) {
      return index < 30 || plan.status !== "closed";
    }).map(function (plan) {
      var action = "";
      if (plan.status === "plan") {
        action = '<button class="journal-button" type="button" data-action="open" data-id="' + escapeHtml(plan.id) + '">' + T.openTrade + '</button>';
      } else if (plan.status === "open") {
        action = '<button class="journal-button" type="button" data-action="show-review" data-id="' + escapeHtml(plan.id) + '">' + T.closeTrade + '</button>' + closeForm(plan);
      }
      var focus = plan.review_focus ? '<p class="journal-plan-focus"><strong>' + T.nextFocus + ':</strong> ' + escapeHtml(plan.review_focus) + '</p>' : "";
      var closedSummary = plan.status === "closed"
        ? '<p><strong>' + T.pnl + ':</strong> ' + F.money(number(plan.result_usd) - Math.abs(number(plan.commission_usd))) + ' · ' + escapeHtml(emotionLabel(plan.emotion)) + '</p>'
        : "";
      return [
        '<article class="journal-plan-card" data-status="' + escapeHtml(plan.status) + '">',
        '<div class="journal-plan-head"><strong>' + escapeHtml(plan.pair || "-") + ' · ' + escapeHtml(plan.direction || "-") + '</strong><span>' + statusLabel(plan.status) + '</span></div>',
        '<p>' + escapeHtml(plan.date || "-") + ' · ' + escapeHtml(plan.setup || "-") + ' · ' + F.money(number(plan.risk_usd)) + '</p>',
        '<p><strong>' + T.originalReason + ':</strong> ' + escapeHtml(plan.planned_reason || "-") + '</p>',
        closedSummary,
        focus,
        '<div class="journal-plan-actions">' + action + '</div>',
        '</article>'
      ].join("");
    }).join("") + '</div>';
    return all;
  }

  function refreshFromPlans() {
    var plans = renderPlans();
    syncRows(plans);
    setOptions();
    if (state.rows.length) {
      dashboard.style.display = "block";
      render();
    } else {
      dashboard.style.display = "none";
      if (window.FXJournalEntry) window.FXJournalEntry();
    }
  }

  function setOptions() {
    var select = document.getElementById("journal-pair");
    var current = select.value;
    var pairs = {};
    state.rows.forEach(function (row) { if (row.pair) pairs[row.pair] = true; });
    select.innerHTML = '<option value="">' + T.all + "</option>";
    Object.keys(pairs).sort().forEach(function (pair) {
      var option = document.createElement("option");
      option.value = pair;
      option.textContent = pair.replace(/^(.{3})(.{3})$/, "$1/$2");
      select.appendChild(option);
    });
    select.value = current;
  }

  function filteredRows() {
    var from = document.getElementById("journal-from").value;
    var to = document.getElementById("journal-to").value;
    var pair = document.getElementById("journal-pair").value;
    var direction = document.getElementById("journal-direction").value;
    var rules = document.getElementById("journal-rules").value;
    var account = document.getElementById("journal-account").value;
    return state.rows.filter(function (row) {
      return row.outcome !== "open" &&
        (!from || row.date >= from) &&
        (!to || row.date <= to) &&
        (!pair || row.pair === pair) &&
        (!direction || row.direction === direction) &&
        (!rules || row.rules === rules) &&
        (!account || (row.account || "none") === account);
    });
  }

  function metrics(rows) {
    var wins = rows.filter(function (r) { return r.outcome === "win"; });
    var losses = rows.filter(function (r) { return r.outcome === "loss"; });
    var decisive = wins.length + losses.length;
    var grossWin = wins.reduce(function (s, r) { return s + Math.max(0, r.pnl); }, 0);
    var grossLoss = losses.reduce(function (s, r) { return s + Math.abs(Math.min(0, r.pnl)); }, 0);
    var pnl = rows.reduce(function (s, r) { return s + r.pnl; }, 0);
    var totalR = rows.reduce(function (s, r) { return s + r.r; }, 0);
    var equity = 0, peak = 0, maxDrawdown = 0, streak = 0, worstStreak = 0;
    rows.forEach(function (r) {
      equity += r.pnl;
      peak = Math.max(peak, equity);
      maxDrawdown = Math.max(maxDrawdown, peak - equity);
      // Безубыток серию не прерывает, как в RiskGuardian (bot/backtest.py).
      if (r.outcome === "loss") worstStreak = Math.max(worstStreak, ++streak);
      else if (r.outcome === "win") streak = 0;
    });
    var knownRules = rows.filter(function (r) { return r.rules; });
    var followed = knownRules.filter(function (r) { return r.rules === "yes"; });
    return {
      trades: rows.length,
      winRate: decisive ? wins.length / decisive * 100 : 0,
      pf: grossLoss ? grossWin / grossLoss : (grossWin ? Infinity : 0),
      pnl: pnl,
      totalR: totalR,
      maxDrawdown: maxDrawdown,
      worstStreak: worstStreak,
      // null = ни в одной сделке не отмечено, соблюдались ли правила (импорт из MT5)
      discipline: knownRules.length ? followed.length / knownRules.length * 100 : null,
    };
  }

  window.__fxMetrics = metrics;

  function disciplineText(m) {
    return m.discipline === null ? "—" : F.pct(m.discipline, 1);
  }

  function setMetric(id, value, signed) {
    var el = document.getElementById(id);
    el.textContent = value;
    el.classList.remove("journal-positive", "journal-negative");
    if (signed > 0) el.classList.add("journal-positive");
    if (signed < 0) el.classList.add("journal-negative");
  }

  function drawChart(rows) {
    var canvas = document.getElementById("journal-equity");
    var width = Math.max(320, canvas.clientWidth || 800);
    var height = 260;
    var ratio = window.devicePixelRatio || 1;
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    var ctx = canvas.getContext("2d");
    ctx.scale(ratio, ratio);
    ctx.clearRect(0, 0, width, height);
    if (!rows.length) return;
    var values = [0], total = 0;
    rows.forEach(function (row) { total += row.pnl; values.push(total); });
    var min = Math.min.apply(null, values), max = Math.max.apply(null, values);
    if (min === max) { min -= 1; max += 1; }
    var pad = 24;
    function x(i) { return pad + i * (width - pad * 2) / Math.max(1, values.length - 1); }
    function y(v) { return pad + (max - v) * (height - pad * 2) / (max - min); }
    ctx.strokeStyle = "rgba(148,163,184,.45)";
    ctx.setLineDash([4, 4]);
    ctx.beginPath(); ctx.moveTo(pad, y(0)); ctx.lineTo(width - pad, y(0)); ctx.stroke();
    ctx.setLineDash([]);
    ctx.strokeStyle = total >= 0 ? "#22c55e" : "#ef4444";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    values.forEach(function (v, i) { if (i) ctx.lineTo(x(i), y(v)); else ctx.moveTo(x(i), y(v)); });
    ctx.stroke();
  }

  function ruleStats(rows, rule) {
    var subset = rows.filter(function (r) { return r.rules === rule; });
    var m = metrics(subset);
    return '<strong>' + (rule === "yes" ? T.following : T.violating) + "</strong>" +
      '<span>' + m.trades + " " + T.n + " · " + T.wr + " " + F.pct(m.winRate, 1) +
      " · " + F.money(m.pnl) + " · " + m.totalR.toFixed(2) + "R</span>";
  }

  function renderTable(rows) {
    var body = document.getElementById("journal-table-body");
    body.innerHTML = "";
    if (!rows.length) {
      body.innerHTML = '<tr><td colspan="8" class="journal-empty">' + T.tableEmpty + "</td></tr>";
      return;
    }
    rows.slice().reverse().slice(0, 30).forEach(function (row) {
      var tr = document.createElement("tr");
      [row.date, row.time, row.pair.replace(/^(.{3})(.{3})$/, "$1/$2"),
        row.direction, row.setup || "—", row.outcome,
        row.pnl === null ? "" : F.money(row.pnl), row.r.toFixed(2) + "R"].forEach(function (value, index) {
        var td = document.createElement("td");
        td.textContent = value || "—";
        if (index === 6 || index === 7) {
          if (row.pnl > 0) td.className = "journal-positive";
          if (row.pnl < 0) td.className = "journal-negative";
        }
        tr.appendChild(td);
      });
      body.appendChild(tr);
    });
  }

  function groupRows(rows, field) {
    var groups = {};
    rows.forEach(function (row) {
      var key = String(row[field] || T.unknown).trim() || T.unknown;
      if (!groups[key]) groups[key] = [];
      groups[key].push(row);
    });
    return Object.keys(groups).map(function (label) {
      return { label: label, rows: groups[label], metrics: metrics(groups[label]) };
    }).sort(function (a, b) {
      return b.rows.length - a.rows.length || b.metrics.totalR - a.metrics.totalR;
    });
  }

  function renderBreakdown(id, groups) {
    var body = document.getElementById(id);
    body.innerHTML = "";
    groups.slice(0, 12).forEach(function (group) {
      var tr = document.createElement("tr");
      var values = [group.label, group.metrics.trades, F.pct(group.metrics.winRate, 1),
        F.money(group.metrics.pnl), group.metrics.totalR.toFixed(2) + "R"];
      values.forEach(function (value, index) {
        var td = document.createElement("td");
        td.textContent = value;
        if (index >= 3) {
          var signed = index === 3 ? group.metrics.pnl : group.metrics.totalR;
          if (signed > 0) td.className = "journal-positive";
          if (signed < 0) td.className = "journal-negative";
        }
        tr.appendChild(td);
      });
      body.appendChild(tr);
    });
  }

  function renderHeatmap(rows) {
    var grid = document.getElementById("journal-heatmap");
    grid.innerHTML = "";
    var values = {}, maxAbs = 0;
    rows.forEach(function (row) {
      if (row.weekday == null || row.hour == null) return;
      var key = row.weekday + "-" + row.hour;
      if (!values[key]) values[key] = { r: 0, count: 0 };
      values[key].r += row.r;
      values[key].count++;
      maxAbs = Math.max(maxAbs, Math.abs(values[key].r));
    });
    var corner = document.createElement("span");
    corner.className = "journal-heatmap-label";
    grid.appendChild(corner);
    for (var hour = 0; hour < 24; hour++) {
      var hourLabel = document.createElement("span");
      hourLabel.className = "journal-heatmap-hour";
      hourLabel.textContent = hour < 10 ? "0" + hour : String(hour);
      grid.appendChild(hourLabel);
    }
    T.weekdays.forEach(function (day, dayIndex) {
      var dayLabel = document.createElement("strong");
      dayLabel.className = "journal-heatmap-label";
      dayLabel.textContent = day;
      grid.appendChild(dayLabel);
      for (var h = 0; h < 24; h++) {
        var item = values[dayIndex + "-" + h];
        var cell = document.createElement("span");
        cell.className = "journal-heatmap-cell";
        if (item) {
          cell.classList.add(item.r >= 0 ? "is-positive" : "is-negative");
          cell.style.opacity = String(0.3 + 0.7 * Math.abs(item.r) / Math.max(maxAbs, 0.01));
          cell.textContent = item.count;
          cell.title = day + " " + (h < 10 ? "0" + h : h) + ":00 · " +
            item.r.toFixed(2) + "R · " + item.count + " " + T.n;
        }
        grid.appendChild(cell);
      }
    });
  }

  function renderInsights(rows) {
    var list = document.getElementById("journal-insights-list");
    list.innerHTML = "";
    if (!rows.length) return;
    var result = [];
    var m = metrics(rows);
    if (rows.length < 30) result.push(T.insightSample(rows.length));
    result.push(T.insightExpectancy((m.totalR / rows.length).toFixed(2)));
    var evening = rows.filter(function (row) { return row.hour != null && row.hour >= 18; });
    var eveningM = metrics(evening);
    if (evening.length >= 3 && eveningM.totalR < 0) {
      result.push(T.insightEvening(evening.length, eveningM.totalR.toFixed(2)));
    }
    var violations = rows.filter(function (row) { return row.rules === "no"; });
    var violationM = metrics(violations);
    if (violations.length >= 2 && violationM.totalR < 0) {
      result.push(T.insightRules(violations.length, violationM.totalR.toFixed(2)));
    }
    var pairGroups = groupRows(rows, "pair").filter(function (group) {
      return group.rows.length >= 2;
    });
    if (pairGroups.length) {
      var ranked = pairGroups.slice().sort(function (a, b) {
        return a.metrics.totalR - b.metrics.totalR;
      });
      if (ranked[0].metrics.totalR < 0) {
        result.push(T.insightWorst(ranked[0].label, ranked[0].metrics.totalR.toFixed(2)));
      }
      var best = ranked[ranked.length - 1];
      if (best.metrics.totalR > 0) {
        result.push(T.insightBest(best.label, best.metrics.totalR.toFixed(2)));
      }
    }
    if (m.discipline !== null && m.discipline < 95) result.push(T.insightDiscipline(m.discipline.toFixed(1)));
    result.slice(0, 5).forEach(function (message) {
      var li = document.createElement("li");
      li.textContent = message;
      list.appendChild(li);
    });
  }

  function isoDate(date) {
    var year = date.getFullYear();
    var month = String(date.getMonth() + 1).padStart(2, "0");
    var day = String(date.getDate()).padStart(2, "0");
    return year + "-" + month + "-" + day;
  }

  function trainingLabel(task) {
    if (task.type === "stop") return T.trainingStop;
    if (task.type === "fomo") return T.trainingFomo;
    if (task.type === "rules") return T.trainingRules;
    return T.trainingStructure + (task.category ? " (" + task.category.toUpperCase() + ")" : "");
  }

  function renderTrainingQueue() {
    if (!window.FXTrainingQueue) return;
    var replay = {};
    try { replay = JSON.parse(localStorage.getItem("forex_replay_stats") || "{}"); } catch (e) {}
    var tasks = window.FXTrainingQueue.sync(readPlans(), replay);
    var active = tasks.filter(function (task) { return task.progress < task.target; });
    trainingPanel.innerHTML = '<h3>' + T.trainingTitle + '</h3>' + (active.length
      ? '<div class="journal-training-list">' + active.map(function (task) {
        return '<div class="journal-training-card"><strong>' + escapeHtml(trainingLabel(task)) + '</strong>' +
          '<span>' + task.progress + ' / ' + task.target + '</span><progress max="' + task.target + '" value="' + task.progress + '"></progress></div>';
      }).join("") + '</div><a class="journal-button" href="../../tools/replay-trainer/?queue=1">' + T.trainingOpen + '</a>'
      : '<p>' + T.trainingEmpty + '</p>');
  }

  function summaryRows(rows) {
    var output = [["section", "group", "trades", "win_rate", "pnl", "total_r"]];
    var overall = metrics(rows);
    output.push(["overall", "all", overall.trades, overall.winRate.toFixed(1),
      overall.pnl.toFixed(2), overall.totalR.toFixed(2)]);
    [["pair", "pair"], ["setup", "setup"], ["direction", "direction"],
      ["emotion", "emotion"]].forEach(function (entry) {
      groupRows(rows, entry[1]).forEach(function (group) {
        output.push([entry[0], group.label, group.metrics.trades,
          group.metrics.winRate.toFixed(1), group.metrics.pnl.toFixed(2),
          group.metrics.totalR.toFixed(2)]);
      });
    });
    return output;
  }

  function csvCell(value) {
    var text = String(value == null ? "" : value);
    return /[",\n]/.test(text) ? '"' + text.replace(/"/g, '""') + '"' : text;
  }

  function download(name, content, type) {
    var blob = new Blob([content], { type: type });
    var link = document.createElement("a");
    var url = URL.createObjectURL(blob);
    link.href = url;
    link.download = name;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 0);
    status.textContent = T.exportReady;
  }

  function exportCsv() {
    var csv = summaryRows(filteredRows()).map(function (row) {
      return row.map(csvCell).join(",");
    }).join("\n");
    download("forex-journal-summary.csv", csv, "text/csv;charset=utf-8");
  }

  function exportHtml() {
    var rows = summaryRows(filteredRows());
    var body = rows.slice(1).map(function (row) {
      return "<tr>" + row.map(function (value) {
        return "<td>" + escapeHtml(value) + "</td>";
      }).join("") + "</tr>";
    }).join("");
    var head = rows[0].map(function (value) {
      return "<th>" + escapeHtml(value) + "</th>";
    }).join("");
    var html = '<!doctype html><meta charset="utf-8"><title>Forex journal summary</title>' +
      "<style>body{font:15px system-ui;max-width:1000px;margin:40px auto;padding:0 20px}" +
      "table{border-collapse:collapse;width:100%}th,td{border:1px solid #ccc;padding:8px;text-align:left}" +
      "th{background:#f3f4f6}</style><h1>Forex journal summary</h1><p>" +
      escapeHtml(new Date().toLocaleString()) + "</p><table><thead><tr>" + head +
      "</tr></thead><tbody>" + body + "</tbody></table>";
    download("forex-journal-summary.html", html, "text/html;charset=utf-8");
  }

  function render() {
    var rows = filteredRows();
    var m = metrics(rows);
    setMetric("journal-m-trades", String(m.trades), 0);
    setMetric("journal-m-winrate", F.pct(m.winRate, 1), m.winRate - 40);
    setMetric("journal-m-pf", isFinite(m.pf) ? m.pf.toFixed(2) : "∞", m.pf - 1);
    setMetric("journal-m-pnl", F.money(m.pnl), m.pnl);
    setMetric("journal-m-r", m.totalR.toFixed(2) + "R", m.totalR);
    setMetric("journal-m-dd", F.money(m.maxDrawdown), -m.maxDrawdown);
    setMetric("journal-m-discipline", disciplineText(m), m.discipline === null ? 0 : m.discipline - 95);
    document.getElementById("journal-m-filtered").textContent = rows.length + " / " + state.rows.length;
    document.getElementById("journal-rules-yes").innerHTML = ruleStats(rows, "yes");
    document.getElementById("journal-rules-no").innerHTML = ruleStats(rows, "no");
    document.getElementById("journal-empty").style.display = rows.length ? "none" : "block";
    document.getElementById("journal-empty").textContent = T.noRows;
    // Кабинет читает эти записи как настоящие: демо туда не пишем, фильтр не учитываем.
    if (!state.demo) try {
      var all = metrics(state.rows);
      localStorage.setItem("forex_journal_summary", JSON.stringify({
        trades: all.trades, winRate: all.winRate, pnl: all.pnl, totalR: all.totalR,
        avgR: all.trades ? all.totalR / all.trades : 0,
        maxDrawdown: all.maxDrawdown, discipline: all.discipline,
        accounts: window.__fxCompareAccounts && window.__fxCompareAccounts(state.rows),
        updated: new Date().toISOString().slice(0, 10)
      }));
      localStorage.setItem(RISK_HISTORY_KEY, JSON.stringify(state.rows.filter(function (row) {
        return row.outcome !== "open" && row.rValid !== false && validDate(row.date);
      }).slice(-1000).map(function (row) {
        return { id: row.id, date: row.date, r: row.r };
      })));
    } catch (e) {}
    drawChart(rows);
    renderHeatmap(rows);
    renderBreakdown("journal-by-pair", groupRows(rows, "pair"));
    renderBreakdown("journal-by-setup", groupRows(rows, "setup"));
    renderBreakdown("journal-by-direction", groupRows(rows, "direction"));
    renderBreakdown("journal-by-emotion", groupRows(rows.map(function (row) {
      return Object.assign({}, row, { emotion: emotionLabel(row.emotion) });
    }), "emotion"));
    renderInsights(rows);
    renderTrainingQueue();
    renderTable(rows);
    if (window.FXAccountCompare) window.FXAccountCompare(rows);
    if (window.FXJournalReport) window.FXJournalReport();
    if (window.FXJournalMoney) window.FXJournalMoney();
    if (window.FXJournalEntry) window.FXJournalEntry();
  }

  function saveSource(text, name, kind, acceptedRows) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        text: text,
        name: name,
        savedAt: new Date().toISOString(),
        kind: kind,
        rows: acceptedRows
      }));
      status.textContent = T.saved;
      return true;
    } catch (e) { return storageFull(); }
  }

  function activateRows(rows, text, name, persist, kind) {
    if (!rows.length) throw new Error("empty");
    state.importedRows = rows;
    state.demo = name === T.demo;
    syncRows(renderPlans());
    state.sourceText = String(text || "");
    state.sourceName = name;
    state.kind = kind;
    error.style.display = "none";
    qualityPanel.hidden = true;
    dashboard.style.display = "block";
    fileName.textContent = T.fileReady(name, rows.length);
    setOptions();
    render();
    if (persist !== false) saveSource(String(text), name, kind, rows);
    if (persist !== false && window.fxTrack) {
      window.fxTrack("journal_import_completed");
    }
  }

  // Открывает сохранённый журнал: при загрузке страницы и при выходе из демо.
  function restore() {
    var saved = readSaved();
    state = { rows: [], importedRows: [], sourceText: "", sourceName: "" };
    fileName.textContent = T.noFile;
    if (!saved) { refreshFromPlans(); return; }
    try {
      activateRows(adoptRows(saved), saved.text, saved.name || T.restoredName, false, saved.kind);
      status.textContent = T.restored + ": " + (saved.name || T.restoredName);
    } catch (e) {
      state.importedRows = [];
      refreshFromPlans();
      error.textContent = T.invalid;
      error.style.display = "block";
    }
  }

  function savedRows() {
    try { return adoptRows(readSaved()); } catch (e) { return []; }
  }

  function qualityStat(label, result) {
    return '<div><span>' + escapeHtml(label) + '</span><strong>' + escapeHtml(result) + '</strong></div>';
  }

  function renderQuality() {
    if (!pendingImport) return;
    var report = pendingImport.report;
    var unknown = report.unknown.length ? report.unknown.join(", ") : T.qualityNone;
    var preview = pendingImport.rows.slice(0, 10).map(function (row) {
      var issues = issueLabels(row);
      return '<tr class="' + (row.qualityIssues.length || row.duplicate ? "is-problem" : "") + '">' +
        '<td>' + row.sourceIndex + '</td><td>' + escapeHtml(row.date || "-") + '</td>' +
        '<td>' + escapeHtml(row.pair || "-") + '</td><td>' + F.money(row.pnl) + '</td>' +
        '<td>' + (row.rValid ? row.r.toFixed(2) + "R" : "-") + '</td>' +
        '<td>' + escapeHtml(issues.join(", ") || T.qualityNone) + '</td></tr>';
    }).join("");
    qualityPanel.innerHTML = '<h3>' + T.qualityTitle + '</h3>' +
      '<div class="journal-quality__metrics">' +
      qualityStat(T.qualityFound, report.found) + qualityStat(T.qualityValid, report.valid) +
      qualityStat(T.qualityProblems, report.problems) + qualityStat(T.qualityDuplicates, report.duplicates) +
      qualityStat(T.qualityMissingRisk, report.missingRisk) + '</div>' +
      '<p><strong>' + T.qualityUnknown + ':</strong> ' + escapeHtml(unknown) + '</p>' +
      '<h4>' + T.qualityPreview + '</h4><div class="journal-table-scroll"><table class="journal-table compact">' +
      '<thead><tr><th>#</th><th>Date</th><th>Pair</th><th>P&L</th><th>R</th><th>' + T.qualityIssues + '</th></tr></thead>' +
      '<tbody>' + preview + '</tbody></table></div>' +
      '<p><label>' + T.accountFile + ' <select name="account">' + choices(T.accounts, true) + '</select></label></p>' +
      '<div class="journal-actions">' +
      '<button class="journal-button" type="button" data-quality="valid">' + T.qualityImportValid + '</button>' +
      '<button class="journal-button secondary" type="button" data-quality="all">' + T.qualityImportAll + '</button>' +
      '<button class="journal-button secondary" type="button" data-quality="fix">' + T.qualityFix + '</button>' +
      '</div>';
    // Этот файл уже загружали — счёт известен.
    var known = {};
    savedRows().forEach(function (row) { known[tradeKey(row)] = row.account; });
    qualityPanel.querySelector("select").value = pendingImport.rows.map(function (row) {
      return known[tradeKey(row)];
    }).filter(Boolean)[0] || "";
    qualityPanel.hidden = false;
    dashboard.style.display = "none";
    qualityPanel.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function previewText(text, name, kind) {
    var isMT5 = kind === "mt5" || /^\s*(?:<!doctype\s+html|<html|<table)/i.test(String(text));
    try {
      var raw = isMT5 ? parseMT5HTML(text) : parseCSV(text);
      var rows = normalize(raw);
      rows.forEach(function (row) { row.source = isMT5 ? "mt5" : "csv"; });
      var report = qualityReport(raw, rows);
      // Ни одной пригодной строки — это чужой формат, а не грязные данные.
      // Экран качества со сплошными ошибками тут только запутывает.
      if (!rows.length || !report.valid) throw new Error("unreadable");
      pendingImport = {
        text: String(text), name: name, kind: isMT5 ? "mt5" : "csv", raw: raw,
        rows: rows, report: report
      };
      error.style.display = "none";
      renderQuality();
    } catch (e) {
      // Тупиковое «проверь формат» не помогает: чаще всего приходят отчёт MT4
      // или выгрузка из кабинета брокера. Говорим, что именно сделать.
      error.textContent = isMT5 ? T.invalidHtml : T.invalidCsv;
      error.style.display = "block";
    }
  }

  function commitPendingImport(mode) {
    if (!pendingImport) return;
    var rows = pendingImport.rows;
    if (mode === "valid") {
      rows = rows.filter(function (row) { return !row.qualityIssues.length && !row.duplicate; });
    }
    var data = pendingImport;
    var merged = mergeImport(savedRows(), rows, qualityPanel.querySelector("select").value);
    if (merged.lost && !window.confirm(T.confirmReplace(merged.lost))) return;
    pendingImport = null;
    activateRows(merged.rows, data.text, data.name, true, data.kind);
    fileName.textContent = T.fileReady(data.name, rows.length) + (merged.kept ? ". " + T.kept(merged.kept) : "");
    if (window.fxTrack) window.fxTrack("journal_quality_imported", { once: false });
  }

  function readFile(file) {
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function () {
      var isMT5 = /\.(?:html?|xls)$/i.test(file.name);
      previewText(reader.result, file.name, isMT5 ? "mt5" : "csv");
    };
    reader.onerror = function () {
      error.textContent = T.invalid;
      error.style.display = "block";
    };
    reader.readAsText(file);
  }

  function updatePlan(id, updater) {
    var plans = readPlans();
    var changed = false;
    plans = plans.map(function (plan) {
      if (plan.id !== id) return plan;
      changed = true;
      return updater(Object.assign({}, plan));
    });
    if (changed) {
      if (writePlans(plans)) refreshFromPlans();
    }
  }

  // ── Ручные записи и отметки: форма и карточка живут в journal-entry.js ──
  function rowRef(row) {
    return row.source === "plan" || row.source === "manual" ? "plan|" + row.id : tradeKey(row);
  }

  // patch: {rules: "yes"|"no"|"", emotion: "...", account: "demo"|"real"|""}, любые поля.
  function markTrades(refs, patch) {
    var wanted = {}, plans = readPlans(), plansChanged = false, rowsChanged = false;
    refs.forEach(function (ref) { wanted[ref] = true; });
    plans.forEach(function (plan) {
      if (!wanted["plan|" + plan.id]) return;
      plansChanged = true;
      if (patch.rules != null) plan.followed_rules = patch.rules ? patch.rules === "yes" : null;
      if (patch.emotion != null) plan.emotion = patch.emotion;
      if (patch.account != null) plan.account = patch.account;
      plan.updated_at = new Date().toISOString();
    });
    var rows = state.importedRows.map(function (row) {
      if (!wanted[tradeKey(row)]) return row;
      rowsChanged = true;
      return Object.assign({}, row, patch, { marked: true });
    });
    if (plansChanged && !writePlans(plans)) return false;
    if (rowsChanged) {
      if (!state.demo && !saveSource(state.sourceText, state.sourceName, state.kind, rows)) return false;
      state.importedRows = rows;
    }
    if (plansChanged) refreshFromPlans(); else { syncRows(plans); render(); }
    return true;
  }

  function addManual(plan) {
    if (!writePlans([plan].concat(readPlans()))) return false;
    if (state.demo) restore(); else refreshFromPlans();
    return true;
  }

  function removeManual(id) {
    if (!writePlans(readPlans().filter(function (plan) {
      return plan.id !== id || plan.source !== "manual";
    }))) return;
    forgetSummary();
    refreshFromPlans();
  }

  // Сделок может не остаться вовсе, тогда render() итог не перепишет.
  function forgetSummary() {
    try {
      localStorage.removeItem("forex_journal_summary");
      localStorage.removeItem(RISK_HISTORY_KEY);
    } catch (e) {}
  }

  window.FXJournal = {
    rows: filteredRows, all: function () { return state.rows; }, plans: readPlans, ref: rowRef,
    mark: markTrades, add: addManual, remove: removeManual,
    choices: choices, emotions: T.emotions, accounts: T.accounts,
    // Для отчётов (journal-report.js).
    metrics: metrics, groups: groupRows, unknown: T.unknown, emotionLabel: emotionLabel,
    validDate: validDate, isoDate: isoDate, stat: qualityStat, download: download
  };

  plansPanel.addEventListener("click", function (event) {
    var button = event.target.closest("button[data-action]");
    if (!button) return;
    var action = button.dataset.action;
    var id = button.dataset.id;
    if (action === "open") {
      updatePlan(id, function (plan) {
        plan.status = "open";
        plan.opened_at = new Date().toISOString();
        plan.updated_at = plan.opened_at;
        return plan;
      });
      if (window.fxTrack) window.fxTrack("trade_plan_opened", { once: false });
    } else if (action === "show-review") {
      var form = plansPanel.querySelector('.journal-review[data-plan-id="' + CSS.escape(id) + '"]');
      if (form) form.hidden = false;
    } else if (action === "cancel-review") {
      var cancelForm = button.closest("form");
      if (cancelForm) cancelForm.hidden = true;
    }
  });

  plansPanel.addEventListener("submit", function (event) {
    var form = event.target.closest("form.journal-review");
    if (!form) return;
    event.preventDefault();
    var result = Number(form.elements.result.value);
    if (!isFinite(result)) return;
    updatePlan(form.dataset.planId, function (plan) {
      plan.status = "closed";
      plan.result_usd = result;
      plan.commission_usd = Math.abs(Number(form.elements.commission.value) || 0);
      plan.emotion = form.elements.emotion.value;
      plan.account = form.elements.account.value;
      plan.followed_rules = form.elements.rules.value === "yes";
      plan.moved_stop = form.elements.stop.value === "yes";
      plan.review_lesson = form.elements.lesson.value.trim();
      plan.closed_at = new Date().toISOString();
      plan.updated_at = plan.closed_at;
      plan.review_focus = reviewFocus(plan);
      return plan;
    });
    if (window.fxTrack) window.fxTrack("trade_review_completed", { once: false });
  });

  function openPersonalMonteCarlo() {
    var rows = state.rows.filter(function (row) { return row.outcome !== "open" && row.rValid !== false; });
    if (!rows.length) return;
    var m = metrics(rows);
    var wins = rows.filter(function (row) { return row.r > 0; });
    var losses = rows.filter(function (row) { return row.r < 0; });
    var avgWin = wins.length ? wins.reduce(function (sum, row) { return sum + row.r; }, 0) / wins.length : 1;
    var avgLoss = losses.length ? Math.abs(losses.reduce(function (sum, row) { return sum + row.r; }, 0) / losses.length) : 1;
    try {
      var settings = JSON.parse(localStorage.getItem(SETTINGS_KEY) || "{}");
      settings.monteCarlo = {
        source: "journal",
        sampleSize: rows.length,
        trades: Math.max(10, rows.length),
        winRate: m.winRate,
        rewardRisk: Math.max(0.1, avgWin / Math.max(0.01, avgLoss)),
        // Для проверки «навык или везение»: фактический итог и профиль выплат.
        totalR: rows.reduce(function (sum, row) { return sum + row.r; }, 0),
        avgWinR: avgWin,
        avgLossR: avgLoss,
        updatedAt: new Date().toISOString()
      };
      localStorage.setItem(SETTINGS_KEY, JSON.stringify(settings));
    } catch (e) {}
    if (rows.length < 30) status.textContent = T.sampleWarning(rows.length);
    if (window.fxTrack) window.fxTrack("journal_monte_carlo_opened", { once: false });
    window.location.href = "../../tools/monte-carlo/?journal=1";
  }

  fileInput.addEventListener("change", function () { readFile(fileInput.files[0]); });
  qualityPanel.addEventListener("click", function (event) {
    var button = event.target.closest("button[data-quality]");
    if (!button) return;
    if (button.dataset.quality === "fix") {
      pendingImport = null;
      qualityPanel.hidden = true;
      fileInput.value = "";
      fileInput.click();
      return;
    }
    commitPendingImport(button.dataset.quality);
  });
  drop.addEventListener("dragover", function (event) {
    event.preventDefault(); drop.classList.add("is-dragging");
  });
  drop.addEventListener("dragleave", function () { drop.classList.remove("is-dragging"); });
  drop.addEventListener("drop", function (event) {
    event.preventDefault(); drop.classList.remove("is-dragging");
    readFile(event.dataTransfer.files[0]);
  });
  demoButton.addEventListener("click", function () {
    // Демо — всегда CSV: разбор HTML-отчёта MT5 ему не нужен.
    var demo = document.getElementById("journal-demo-data").textContent;
    activateRows(normalize(parseCSV(demo)), demo, T.demo, false, "csv");
    if (window.fxTrack) window.fxTrack("journal_demo_opened");
  });
  document.getElementById("journal-clear").addEventListener("click", function () {
    // Журнал лежит только в localStorage — после удаления восстановить его
    // нечем, кроме собственного backup. Сброс в кабинете подтверждение
    // спрашивает, здесь один клик стирал всё молча.
    // Из демо — назад к своему журналу: стирать его никто не просил.
    if (state.demo) { restore(); return; }
    var saved = state.importedRows.length;
    if (saved && !window.confirm(T.confirmClear(saved))) return;
    try { localStorage.removeItem(STORAGE_KEY); } catch (e) {}
    forgetSummary();
    restore();
    fileInput.value = "";
    status.textContent = T.cleared;
  });
  document.getElementById("journal-export-csv").addEventListener("click", exportCsv);
  document.getElementById("journal-export-html").addEventListener("click", exportHtml);
  monteCarloButton.addEventListener("click", openPersonalMonteCarlo);
  filters.forEach(function (id) {
    document.getElementById(id).addEventListener("change", render);
  });
  window.addEventListener("resize", function () {
    if (dashboard.style.display !== "none") drawChart(filteredRows());
  });
  restore();
})();
