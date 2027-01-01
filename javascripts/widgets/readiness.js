/*
 * «Готов ли я к реалу?» — вердикт по демо-статистике, общая логика для локалей.
 *
 * Зачем: тест готовности (risk-profile) проверяет психологию и подушку, но не
 * результаты. Здесь пользователь вводит свою демо-статистику и получает
 * честный ответ по чек-листу journal/README.md#demo-real: что выполнено,
 * а что подтянуть. Ни одного «почти готов» — либо все пункты, либо рано.
 *
 * Profit Factor и матожидание считаются из winrate и среднего RR:
 *   PF = w·RR / (1 − w),  E = w·RR − (1 − w)  (в R на сделку).
 * Если в журнале этого браузера есть сделки демо-счёта, числа подставляются из
 * него, а каждая проверка остаётся в истории: видно, что изменилось с прошлой.
 *
 * Чистые функции — window.__fxReadiness*; сверка в tests/test_readiness_widget.py.
 */
(function () {
  // Пороги — из чек-листа «переход на реал» и раздела 6 гайда.
  var LIMITS = { months: 3, trades: 50, winrate: 40, pf: 1.5, maxDD: 20, violations: 5 };

  // s: { months, trades, winrate (%), rr, maxDD (%), violations (% сделок), journal, canLose }
  function verdict(s) {
    var w = s.winrate / 100;
    var pf = w >= 1 ? Infinity : (w * s.rr) / (1 - w);
    var checks = [
      { id: "months", ok: s.months >= LIMITS.months },
      { id: "trades", ok: s.trades >= LIMITS.trades },
      { id: "winrate", ok: s.winrate >= LIMITS.winrate },
      { id: "pf", ok: pf >= LIMITS.pf },
      { id: "maxDD", ok: s.maxDD <= LIMITS.maxDD },
      { id: "violations", ok: s.violations < LIMITS.violations },
      { id: "journal", ok: !!s.journal },
      { id: "canLose", ok: !!s.canLose },
    ];
    return {
      ready: checks.every(function (c) { return c.ok; }),
      pf: pf,
      expectancy: w * s.rr - (1 - w),
      checks: checks,
    };
  }
  window.__fxReadiness = verdict;

  function toNumber(value) {
    var text = String(value == null ? "" : value).replace(/\s/g, "").replace(",", ".");
    return text && isFinite(text) ? Number(text) : null;
  }

  function isDay(value) { return /^\d{4}-\d{2}-\d{2}$/.test(value || ""); }

  // Закрытые сделки журнала: импорт лежит готовыми строками, свои записи и планы —
  // черновиками, результат по ним считаем так же, как planRows() в journal.js.
  function journalRows(saved, plans) {
    var own = {};
    var rows = (Array.isArray(plans) ? plans : []).filter(function (plan) {
      return plan && plan.status === "closed";
    }).map(function (plan) {
      own[plan.id] = true;
      var gross = toNumber(plan.result_usd), risk = toNumber(plan.risk_usd);
      var pnl = gross === null ? null : gross - Math.abs(toNumber(plan.commission_usd) || 0);
      var r = toNumber(plan.result_r);
      if (r === null && risk > 0 && pnl !== null) r = pnl / risk;
      var result = pnl === null ? r : pnl;
      return {
        date: plan.date || String(plan.closed_at || "").slice(0, 10), pnl: pnl, r: r,
        timestamp: Date.parse(plan.closed_at) || Date.parse(plan.date) || 0,
        outcome: result > 0 ? "win" : result < 0 ? "loss" : "be",
        rules: plan.followed_rules === true ? "yes" : plan.followed_rules === false ? "no" : "",
        account: plan.account
      };
    });
    return (saved && Array.isArray(saved.rows) ? saved.rows : []).filter(function (row) {
      return row && !own[row.id] && row.outcome !== "open";
    }).concat(rows).sort(function (a, b) { return a.timestamp - b.timestamp; });
  }

  // Полных месяцев от первой сделки до последней.
  function monthsBetween(from, to) {
    var a = from.split("-").map(Number), b = to.split("-").map(Number);
    return (b[0] - a[0]) * 12 + b[1] - a[1] - (b[2] < a[2] ? 1 : 0);
  }

  // Числа для формы — только по демо-счёту. null: в журнале этого нет.
  function fromJournal(saved, plans) {
    var rows = journalRows(saved, plans);
    var of = function (key, value, list) {
      return (list || rows).filter(function (row) { return row[key] === value; });
    };
    var demo = of("account", "demo");
    var wins = of("outcome", "win", demo), losses = of("outcome", "loss", demo);
    var decisive = wins.concat(losses);
    var has = function (key) {
      return decisive.length > 0 && decisive.every(function (row) { return Number(row[key]); });
    };
    // В ручной записи суммы может не быть, только R. Смешивать их в одном среднем нельзя.
    var unit = has("pnl") ? "pnl" : has("r") ? "r" : null;
    var mean = function (list) {
      return list.reduce(function (sum, row) { return sum + Number(row[unit]); }, 0) / list.length;
    };
    var rr = unit && wins.length && losses.length ? mean(wins) / -mean(losses) : null;
    var followed = of("rules", "yes", demo).length, broken = of("rules", "no", demo).length;
    var days = demo.map(function (row) { return row.date; }).filter(isDay).sort();
    var real = of("account", "real").length;
    return {
      months: days.length ? monthsBetween(days[0], days[days.length - 1]) : null,
      trades: demo.length,
      winrate: decisive.length ? wins.length / decisive.length * 100 : null,
      rr: rr > 0 && isFinite(rr) ? rr : null,
      violations: followed + broken ? broken / (followed + broken) * 100 : null,
      marked: followed + broken,
      from: days[0], to: days[days.length - 1],
      pnl: unit === "pnl" ? demo.map(function (row) { return Number(row.pnl) || 0; }) : null,
      real: real,
      unassigned: rows.length - demo.length - real
    };
  }
  window.__fxReadinessJournal = fromJournal;

  // Самая глубокая просадка в процентах от пика счёта, по закрытым сделкам.
  function drawdownPct(pnl, deposit) {
    var equity = deposit, peak = deposit, worst = 0;
    pnl.forEach(function (value) {
      equity += value;
      peak = Math.max(peak, equity);
      worst = Math.max(worst, (peak - equity) / peak * 100);
    });
    return Math.min(100, worst);
  }
  window.__fxReadinessDrawdown = drawdownPct;

  if (!document.getElementById("rd-result")) return;
  var F = window.FXW;
  var L = LIMITS;

  var T = F.pick({
    ru: {
      bad: "Заполни все числа: winrate 0–100 %, RR больше 0, просадка и нарушения 0–100 %.",
      ready: "🟢 Готов к маленькому реалу",
      readyNote: "Все пункты выполнены. Начни с центового счёта на $100–300 и риска 0.5% на сделку, а первые недели сравнивай реал с демо — психология на живых деньгах другая.",
      early: "🔴 Рано. Подтяни пункты ниже",
      earlyNote: "Демо — бесплатная учёба. Каждый невыполненный пункт на реале стоит денег.",
      metrics: function (pf, e) { return "Profit Factor: <strong>" + pf + "</strong> · матожидание: <strong>" + e + " R</strong> на сделку"; },
      fields: ["Месяцев на демо", "Сделок", "Winrate, %", "Средний RR", "Просадка, %", "Нарушения правил, %"],
      source: "🧾 из журнала",
      sourceDays: function (a, b) { return "🧾 из журнала: сделки с " + a + " по " + b; },
      sourceRules: function (n) { return "🧾 из журнала: правила отмечены у сделок — " + n; },
      noSource: "В журнале этого нет — впиши сам",
      noDeposit: "Впиши депозит выше или саму просадку",
      filled: function (n) { return "🧾 Числа подставлены из твоего журнала. Закрытых сделок на демо: " + n + ". Любое число можно поправить. Две галочки внизу поставь сам."; },
      real: function (n) { return "Сделки реального счёта сюда не входят: " + n + ". Демо и реал здесь не смешиваются."; },
      unassigned: function (n) { return "Сделки без отметки счёта не учтены: " + n + ". Отметь в журнале «Демо» или «Реальный», и числа пересчитаются."; },
      noDemo: "В журнале нет сделок с отметкой «Демо», поэтому числа ниже — просто пример.",
      journal: "Открыть журнал",
      deposit: "Депозит демо-счёта на старте, $",
      depositNote: "Нужен, чтобы перевести просадку в проценты. Считаем по закрытым сделкам: пока сделка открыта, минус мог быть глубже.",
      changed: function (day) { return "Что изменилось с " + day; },
      was: "Было", now: "Стало", done: "Выполнено пунктов",
      history: "Твои попытки",
      items: {
        months: ["≥ " + L.months + " мес. на демо", "Торгуй на демо ещё — месяц удачи не отличить от системы."],
        trades: ["≥ " + L.trades + " сделок", "Мало сделок: статистика пока шум, а не результат."],
        winrate: ["Winrate ≥ " + L.winrate + "%", "Найди, где теряешь: вход раньше сигнала, слишком близкий стоп?"],
        pf: ["Profit Factor ≥ " + L.pf, "Прибыль едва перекрывает убытки — на реале спред и проскальзывание это съедят."],
        maxDD: ["Макс. просадка ≤ " + L.maxDD + "%", "Снизь риск на сделку: такая яма на реале ломает психику."],
        violations: ["Нарушения правил < " + L.violations + "% сделок", "Сначала дисциплина: правило, которое нарушают, — не правило."],
        journal: ["Журнал по каждой сделке", "Без журнала не видно, что чинить."],
        canLose: ["Сумму не жалко потерять полностью", "Не начинай реал на деньги, от которых зависит жизнь."],
      },
    },
    en: {
      bad: "Fill in every number: win rate 0–100%, RR above 0, drawdown and violations 0–100%.",
      ready: "🟢 Ready for a small live account",
      readyNote: "Every item is met. Start with a cent account of $100–300 and 0.5% risk per trade, and compare live to demo for the first weeks — psychology with real money is different.",
      early: "🔴 Too early. Work on the items below",
      earlyNote: "Demo is free tuition. Every unmet item costs real money on a live account.",
      metrics: function (pf, e) { return "Profit Factor: <strong>" + pf + "</strong> · expectancy: <strong>" + e + " R</strong> per trade"; },
      fields: ["Months on demo", "Trades", "Win rate, %", "Average RR", "Drawdown, %", "Rule violations, %"],
      source: "🧾 from the journal",
      sourceDays: function (a, b) { return "🧾 from the journal: trades from " + a + " to " + b; },
      sourceRules: function (n) { return "🧾 from the journal: trades with rules marked — " + n; },
      noSource: "Not in the journal — enter it yourself",
      noDeposit: "Enter the deposit above or the drawdown itself",
      filled: function (n) { return "🧾 The numbers come from your journal. Closed demo trades: " + n + ". You can correct any number. Tick the two boxes below yourself."; },
      real: function (n) { return "Live account trades are left out: " + n + ". Demo and live are not mixed here."; },
      unassigned: function (n) { return "Trades with no account set are not counted: " + n + ". Mark them “Demo” or “Live” in the journal and the numbers will update."; },
      noDemo: "The journal has no trades marked “Demo”, so the numbers below are just an example.",
      journal: "Open the journal",
      deposit: "Demo account deposit at the start, $",
      depositNote: "Needed to turn the drawdown into a percentage. We count closed trades only: while a trade was open, the loss could have been deeper.",
      changed: function (day) { return "What changed since " + day; },
      was: "Before", now: "Now", done: "Items met",
      history: "Your attempts",
      items: {
        months: ["≥ " + L.months + " months on demo", "Keep trading demo — one lucky month looks just like a system."],
        trades: ["≥ " + L.trades + " trades", "Too few trades: the stats are still noise, not a result."],
        winrate: ["Win rate ≥ " + L.winrate + "%", "Find where you lose: entering before the signal, stop too tight?"],
        pf: ["Profit Factor ≥ " + L.pf, "Profits barely cover losses — live spread and slippage will eat that."],
        maxDD: ["Max drawdown ≤ " + L.maxDD + "%", "Cut risk per trade: a hole like that breaks you on a live account."],
        violations: ["Rule violations < " + L.violations + "% of trades", "Discipline first: a rule you break is not a rule."],
        journal: ["Journal for every trade", "Without a journal you can't see what to fix."],
        canLose: ["You can afford to lose the whole amount", "Don't go live with money your life depends on."],
      },
    },
    uz: {
      bad: "Barcha raqamlarni kiriting: winrate 0–100%, RR 0 dan katta, cho'kish va buzilishlar 0–100%.",
      ready: "🟢 Kichik real hisobga tayyor",
      readyNote: "Barcha bandlar bajarilgan. Sent hisobida $100–300 va har savdoda 0.5% risk bilan boshlang, birinchi haftalarda realni demo bilan solishtiring — haqiqiy pulda psixologiya boshqacha.",
      early: "🔴 Hali erta. Quyidagi bandlarni yaxshilang",
      earlyNote: "Demo — bepul o'qish. Bajarilmagan har bir band realda pul turadi.",
      metrics: function (pf, e) { return "Profit Factor: <strong>" + pf + "</strong> · matematik kutilma: savdoga <strong>" + e + " R</strong>"; },
      fields: ["Demodagi oylar", "Savdolar", "Winrate, %", "O'rtacha RR", "Cho'kish, %", "Qoida buzilishi, %"],
      source: "🧾 jurnaldan",
      sourceDays: function (a, b) { return "🧾 jurnaldan: " + a + " dan " + b + " gacha bo'lgan savdolar"; },
      sourceRules: function (n) { return "🧾 jurnaldan: qoidasi belgilangan savdolar — " + n; },
      noSource: "Jurnalda bu yo'q — o'zingiz kiriting",
      noDeposit: "Yuqoriga depozitni yoki cho'kishning o'zini kiriting",
      filled: function (n) { return "🧾 Raqamlar jurnalingizdan olindi. Demoda yopilgan savdolar: " + n + ". Istalgan raqamni tuzatish mumkin. Pastdagi ikkita belgini o'zingiz qo'ying."; },
      real: function (n) { return "Real hisob savdolari bunga kirmaydi: " + n + ". Demo va real bu yerda aralashtirilmaydi."; },
      unassigned: function (n) { return "Hisobi belgilanmagan savdolar sanalmadi: " + n + ". Jurnalda «Demo» yoki «Real» deb belgilang, shunda raqamlar qayta hisoblanadi."; },
      noDemo: "Jurnalda «Demo» deb belgilangan savdo yo'q, shuning uchun quyidagi raqamlar — shunchaki misol.",
      journal: "Jurnalni ochish",
      deposit: "Demo hisobning boshlang'ich depoziti, $",
      depositNote: "Cho'kishni foizga o'tkazish uchun kerak. Yopilgan savdolar bo'yicha hisoblanadi: savdo ochiq turganda zarar chuqurroq bo'lgan bo'lishi mumkin.",
      changed: function (day) { return day + " dan beri nima o'zgardi"; },
      was: "Avval", now: "Hozir", done: "Bajarilgan bandlar",
      history: "Urinishlaringiz",
      items: {
        months: ["Demoda ≥ " + L.months + " oy", "Demoda davom eting — bir omadli oyni tizimdan ajratib bo'lmaydi."],
        trades: ["≥ " + L.trades + " savdo", "Savdolar kam: statistika hozircha natija emas, shovqin."],
        winrate: ["Winrate ≥ " + L.winrate + "%", "Qayerda yutqazayotganingizni toping: signaldan oldin kirish, juda yaqin stop?"],
        pf: ["Profit Factor ≥ " + L.pf, "Foyda zararni zo'rg'a qoplaydi — realda spred va slippage buni yeb qo'yadi."],
        maxDD: ["Maks. cho'kish ≤ " + L.maxDD + "%", "Savdo riskini kamaytiring: realda bunday chuqurlik psixikani buzadi."],
        violations: ["Qoida buzilishi < " + L.violations + "% savdolar", "Avval intizom: buziladigan qoida — qoida emas."],
        journal: ["Har bir savdo uchun jurnal", "Jurnalsiz nimani tuzatish kerakligi ko'rinmaydi."],
        canLose: ["Summani to'liq yo'qotishga tayyorman", "Hayotingiz bog'liq pul bilan realni boshlamang."],
      },
    },
  });

  var KEY = "ftk-readiness-tries";
  var KEEP = 12;
  // Порядок — как в T.fields и в сохранённых попытках.
  var INPUTS = ["rd-months", "rd-trades", "rd-winrate", "rd-rr", "rd-dd", "rd-viol"];
  // Пока читатель ничего не ввёл, в полях пример со страницы: его не сохраняем.
  var ownNumbers = false;

  function $(id) { return document.getElementById(id); }

  function stored(key) {
    try { return JSON.parse(localStorage.getItem(key) || "null"); } catch (e) { return null; }
  }

  // Запись могла приехать из чужой резервной копии: берём только даты и числа.
  // Попытка: { d: день, v: шесть чисел из INPUTS, ok: выполнено пунктов }.
  function readTries() {
    var data = stored(KEY) || {};
    return {
      deposit: toNumber(data.deposit),
      list: (Array.isArray(data.list) ? data.list : []).filter(function (t) {
        return t && isDay(t.d) && typeof t.ok === "number" && Array.isArray(t.v) &&
          t.v.length === INPUTS.length && t.v.every(function (n) { return typeof n === "number"; });
      })
    };
  }

  function writeTries(data) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) {}
  }

  function today() { return new Date().toLocaleDateString("sv-SE"); } // ГГГГ-ММ-ДД

  function showDay(day) { return new Date(day + "T12:00:00").toLocaleDateString(F.numLocale); }

  function round(value, digits) { return Number(value.toFixed(digits)); }

  function changesHtml(before, values, ok, all) {
    var row = function (name, was, now) {
      return "<tr><td>" + name + "</td><td>" + was + "</td><td><strong>" + now + "</strong></td></tr>";
    };
    return "<p><strong>" + T.changed(showDay(before.d)) + '</strong></p><table class="calc-table" style="font-size:.7rem"><thead><tr><th></th><th>' +
      T.was + "</th><th>" + T.now + "</th></tr></thead><tbody>" +
      row(T.done, before.ok + "/" + all, ok + "/" + all) +
      T.fields.map(function (name, i) { return row(name, before.v[i], values[i]); }).join("") +
      "</tbody></table>";
  }

  function historyHtml(list, all) {
    if (!list.length) return "";
    return "<details><summary>" + T.history + ": " + list.length + "</summary><ul>" +
      list.slice().reverse().map(function (t) {
        return "<li>" + showDay(t.d) + " — " + t.ok + "/" + all + "</li>";
      }).join("") + "</ul></details>";
  }

  function calc(save) {
    var values = INPUTS.map(function (id) { return parseFloat($(id).value); });
    var s = {
      months: values[0], trades: values[1], winrate: values[2],
      rr: values[3], maxDD: values[4], violations: values[5],
      journal: $("rd-journal").checked,
      canLose: $("rd-canlose").checked,
    };
    var out = $("rd-result");
    if (values.some(isNaN) || values.some(function (n) { return n < 0; }) ||
        s.winrate > 100 || s.rr <= 0 || s.maxDD > 100 || s.violations > 100) {
      out.innerHTML = '<div class="calc-warn">' + T.bad + "</div>";
      return;
    }
    var v = verdict(s);
    var list = v.checks.map(function (c) {
      var it = T.items[c.id];
      return "<li>" + (c.ok ? "✅ " + it[0] : "❌ <strong>" + it[0] + "</strong> — " + it[1]) + "</li>";
    }).join("");
    var pf = isFinite(v.pf) ? v.pf.toFixed(2) : "∞";
    var all = v.checks.length;
    var ok = v.checks.filter(function (c) { return c.ok; }).length;
    var tries = readTries();
    var earlier = tries.list.filter(function (t) { return t.d < today(); });
    if (save && ownNumbers) {
      // За день остаётся одна попытка — последняя.
      tries.list = earlier.concat({ d: today(), v: values, ok: ok }).slice(-KEEP);
      writeTries(tries);
    }
    var before = earlier[earlier.length - 1];
    out.innerHTML =
      '<div class="' + (v.ready ? "calc-ok" : "calc-error") + '"><h4>' +
      (v.ready ? T.ready : T.early) + "</h4><p>" + T.metrics(pf, v.expectancy.toFixed(2)) +
      "</p><ul>" + list + "</ul><p>" + (v.ready ? T.readyNote : T.earlyNote) + "</p>" +
      (ownNumbers && before ? changesHtml(before, values, ok, all) : "") +
      historyHtml(tries.list, all) + "</div>";
  }

  // Подпись под полем: откуда число. Правка руками её убирает.
  function setField(id, value, digits, note) {
    var input = $(id);
    input.value = value === null ? "" : round(value, digits);
    var source = input.parentNode.querySelector(".rd-source");
    if (!source) {
      source = document.createElement("span");
      source.className = "rd-source";
      source.id = id + "-source";
      input.parentNode.appendChild(source);
      input.setAttribute("aria-describedby", source.id);
      input.addEventListener("input", function () { source.textContent = ""; });
    }
    source.textContent = value === null ? T.noSource : note;
  }

  function fillFromJournal() {
    var j = fromJournal(stored("forex_journal_data_v2"), stored("forex_trade_drafts_v1"));
    if (!j.trades && !j.real && !j.unassigned) return;
    var box = document.createElement("div");
    box.id = "rd-from-journal";
    box.className = "calc-result";
    box.style.marginBottom = "1.2rem";
    box.innerHTML = "<p>" + (j.trades ? T.filled(j.trades) : T.noDemo) + "</p>" +
      (j.real ? "<p>" + T.real(j.real) + "</p>" : "") +
      (j.unassigned ? "<p>" + T.unassigned(j.unassigned) + "</p>" : "") +
      '<p><a href="../../journal/web-journal/">' + T.journal + "</a></p>";
    var firstRow = $(INPUTS[0]).parentNode;
    firstRow.parentNode.insertBefore(box, firstRow);
    if (!j.trades) return;

    ownNumbers = true;
    setField("rd-months", j.months, 0, j.from && T.sourceDays(showDay(j.from), showDay(j.to)));
    setField("rd-trades", j.trades, 0, T.source);
    setField("rd-winrate", j.winrate, 1, T.source);
    setField("rd-rr", j.rr, 2, T.source);
    setField("rd-viol", j.violations, 1, T.sourceRules(j.marked));
    setField("rd-dd", null);

    if (!j.pnl) return;
    var depositRow = document.createElement("div");
    depositRow.className = "calc-row";
    depositRow.innerHTML = '<label for="rd-deposit">' + T.deposit +
      '</label><input type="number" id="rd-deposit" min="1" step="any"><span>' + T.depositNote + "</span>";
    firstRow.parentNode.insertBefore(depositRow, firstRow);
    var deposit = $("rd-deposit");
    var applyDeposit = function () {
      var value = toNumber(deposit.value);
      setField("rd-dd", value > 0 ? drawdownPct(j.pnl, value) : null, 1, T.source);
      if (!(value > 0)) $("rd-dd-source").textContent = T.noDeposit;
    };
    deposit.value = readTries().deposit || "";
    applyDeposit();
    deposit.addEventListener("input", function () {
      var tries = readTries();
      tries.deposit = toNumber(deposit.value);
      writeTries(tries);
      applyDeposit();
      calc(false);
    });
  }

  INPUTS.forEach(function (id) {
    $(id).addEventListener("input", function () { ownNumbers = true; });
  });
  $("rd-calc-btn").addEventListener("click", function () { calc(true); });
  fillFromJournal();
  calc(false);
})();
