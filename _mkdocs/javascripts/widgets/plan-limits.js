/*
 * «Мои лимиты» на страницах торгового плана и предторгового чек-листа.
 *
 * Хранилище одно — riskBudget в forex_tool_settings_v1: его же читает и пишет
 * «Перед сделкой» (trade-desk.js). Пустое поле — своего лимита нет, действует
 * общее правило сайта.
 */
(function () {
  "use strict";

  var root = document.getElementById("plan-limits");
  if (!root || !window.FXW) return;

  var F = window.FXW;
  var KEY = "forex_tool_settings_v1";
  var T = F.pick({
    ru: {
      title: "Мои лимиты",
      intro: 'Впиши числа из своего торгового плана. Они подставятся в <a href="../pre-trade-check/">чек-лист</a> и в <a href="../../tools/trade-desk/">«Перед сделкой»</a>. Пустое поле — общее правило сайта.',
      perTrade: "Риск на сделку, % (новичку 0.5)",
      daily: "Дневной лимит убытка, R",
      maxTrades: "Сделок в день, не больше",
      unit: "1R — твой риск на одну сделку.",
      day: function (r, risk, total) { return "1R — твой риск на одну сделку. " + r + "R при риске " + risk + "% — это " + total + "% депозита за день."; },
      ceiling: function (risk) { return "⚠️ Риск " + risk + "% выше 1%. Для новичка это потолок, а обычный риск — 0.5%."; },
      bad: "Не сохранено. Риск — от 0.01 до 10%, дневной лимит — больше нуля, сделки — целое число от 1.",
      saved: "Сохранено в этом браузере.",
      full: "Не сохранено: браузер запретил запись или в нём кончилось место.",
      checkRisk: function (risk) { return "💰 Риск ≤ " + risk + "% от депозита — лимит из моего плана"; },
      checkDay: function (parts) { return "🔢 Дневной лимит из моего плана не исчерпан: " + parts.join(", "); },
      checkTrades: function (n) { return "сделок сегодня меньше " + n; },
      checkLoss: function (r) { return "убыток за день меньше " + r + "R"; }
    },
    en: {
      title: "My limits",
      intro: 'Enter the numbers from your trading plan. They go into the <a href="../pre-trade-check/">checklist</a> and the <a href="../../tools/trade-desk/">Pre-trade Desk</a>. An empty field means the general rule of this site.',
      perTrade: "Risk per trade, % (beginner: 0.5)",
      daily: "Daily loss limit, R",
      maxTrades: "Trades per day, at most",
      unit: "1R is your risk on one trade.",
      day: function (r, risk, total) { return "1R is your risk on one trade. " + r + "R at " + risk + "% risk is " + total + "% of the balance in a day."; },
      ceiling: function (risk) { return "⚠️ Risk of " + risk + "% is above 1%. That is the ceiling for a beginner; the usual risk is 0.5%."; },
      bad: "Not saved. Risk goes from 0.01 to 10%, the daily limit is above zero, trades are a whole number from 1.",
      saved: "Saved in this browser.",
      full: "Not saved: the browser blocked writing or ran out of space.",
      checkRisk: function (risk) { return "💰 Risk ≤ " + risk + "% of account balance — the limit from my plan"; },
      checkDay: function (parts) { return "🔢 The daily limit from my plan is not used up: " + parts.join(", "); },
      checkTrades: function (n) { return "fewer than " + n + " trades today"; },
      checkLoss: function (r) { return "today's loss is under " + r + "R"; }
    },
    uz: {
      title: "Mening limitlarim",
      intro: 'Savdo rejangizdagi sonlarni yozing. Ular <a href="../pre-trade-check/">tekshiruv ro\'yxatiga</a> va <a href="../../tools/trade-desk/">«Savdodan oldingi ekran»ga</a> qo\'yiladi. Bo\'sh maydon — saytning umumiy qoidasi.',
      perTrade: "Bitta savdoga xavf, % (yangi boshlovchiga 0.5)",
      daily: "Kunlik zarar limiti, R",
      maxTrades: "Kuniga savdolar, ko'pi bilan",
      unit: "1R — bitta savdodagi xavfingiz.",
      day: function (r, risk, total) { return "1R — bitta savdodagi xavfingiz. Xavf " + risk + "% bo'lsa, " + r + "R — bu bir kunda depozitning " + total + "% i."; },
      ceiling: function (risk) { return "⚠️ " + risk + "% xavf 1% dan yuqori. Yangi boshlovchi uchun bu eng yuqori chegara, odatdagi xavf — 0.5%."; },
      bad: "Saqlanmadi. Xavf — 0.01 dan 10% gacha, kunlik limit — noldan katta, savdolar — 1 dan boshlab butun son.",
      saved: "Shu brauzerda saqlandi.",
      full: "Saqlanmadi: brauzer yozishni taqiqladi yoki joy tugadi.",
      checkRisk: function (risk) { return "💰 Xavf ≤ depozitning " + risk + "% — rejamdagi limit"; },
      checkDay: function (parts) { return "🔢 Rejamdagi kunlik limit tugamagan: " + parts.join(", "); },
      checkTrades: function (n) { return "bugungi savdolar " + n + " tadan kam"; },
      checkLoss: function (r) { return "kunlik zarar " + r + "R dan kam"; }
    }
  });

  var ATTRS = {
    perTrade: 'min="0.01" max="10" step="any" placeholder="0.5"',
    daily: 'min="0.1" step="any" placeholder="2"',
    maxTrades: 'min="1" step="1" placeholder="3"'
  };
  var NAMES = Object.keys(ATTRS);

  function readSettings() {
    try {
      var value = JSON.parse(localStorage.getItem(KEY) || "{}");
      return value && typeof value === "object" && !Array.isArray(value) ? value : {};
    } catch (error) {
      return {};
    }
  }

  // Копию кабинета мог собрать кто угодно: в страницу пускаем только числа.
  function readLimits() {
    var saved = readSettings().riskBudget || {};
    var limits = {};
    NAMES.forEach(function (name) {
      if (Number(saved[name]) > 0) limits[name] = Number(saved[name]);
    });
    return limits;
  }

  root.className = "fx-tool";
  root.innerHTML = '<p><strong>' + T.title + '.</strong> ' + T.intro + '</p><div class="fx-tool-grid">' +
    NAMES.map(function (name) {
      return '<label><span>' + T[name] + '</span><input type="number" autocomplete="off" id="pl-' + name + '" ' +
        ATTRS[name] + '></label>';
    }).join("") +
    '</div><p id="pl-note" class="fx-tool-note" aria-live="polite"></p>';

  var note = document.getElementById("pl-note");
  var riskTitle = document.getElementById("pt-title-1");
  var dayTitle = document.getElementById("pt-title-7");
  var general = riskTitle && dayTitle ? [riskTitle.textContent, dayTitle.textContent] : null;

  function input(name) { return document.getElementById("pl-" + name); }

  function show(limits, status) {
    var lines = [];
    if (limits.perTrade > 1) lines.push(T.ceiling(limits.perTrade));
    lines.push(limits.perTrade && limits.daily
      ? T.day(limits.daily, limits.perTrade, Math.round(limits.daily * limits.perTrade * 100) / 100)
      : T.unit);
    if (status) lines.push(status);
    note.textContent = lines.join(" ");
    if (!general) return;
    var parts = [];
    if (limits.maxTrades) parts.push(T.checkTrades(limits.maxTrades));
    if (limits.daily) parts.push(T.checkLoss(limits.daily));
    // Лимит выше потолка пункт не смягчает: остаётся общее «не больше 1%».
    riskTitle.textContent = limits.perTrade && limits.perTrade <= 1 ? T.checkRisk(limits.perTrade) : general[0];
    // Дневной убыток «Перед сделкой» пишет и по умолчанию, «моим» его делает план.
    dayTitle.textContent = limits.maxTrades ? T.checkDay(parts) : general[1];
  }

  function save() {
    if (!NAMES.every(function (name) { return input(name).validity.valid; })) {
      note.textContent = T.bad;
      return;
    }
    var settings = readSettings();
    var budget = Object.assign({}, settings.riskBudget);
    NAMES.forEach(function (name) {
      if (input(name).value) budget[name] = Number(input(name).value);
      else delete budget[name];
    });
    settings.riskBudget = budget;
    try {
      localStorage.setItem(KEY, JSON.stringify(settings));
    } catch (error) {
      show(readLimits(), T.full);
      return;
    }
    show(readLimits(), T.saved);
  }

  var saved = readLimits();
  NAMES.forEach(function (name) {
    if (saved[name]) input(name).value = saved[name];
    input(name).addEventListener("change", save);
  });
  show(saved);
})();
