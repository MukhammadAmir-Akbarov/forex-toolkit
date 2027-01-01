/*
 * Ручная запись закрытой сделки и отметки «по правилам / эмоция / счёт».
 *
 * Данные не хранит: пишет через window.FXJournal (journal.js). Ручная сделка —
 * это закрытый план с source: "manual", поэтому её видят все отчёты журнала и
 * резервная копия кабинета. Отметки импортированных сделок лежат в самих
 * строках журнала и переезжают при повторном импорте (mergeImport в journal.js).
 */
(function () {
  var root = document.getElementById("journal-entry");
  if (!root) return;

  var F = window.FXW;
  var J = window.FXJournal;
  var esc = F.escape;
  var T = F.pick({
    ru: {
      title: "Записать сделку вручную",
      intro: "Для сделки, которая уже закрыта. Нужны пара, направление, дата и результат: в долларах, в R или оба. Остальное по желанию.",
      pair: "Пара", direction: "Направление", long: "Long (покупка)", short: "Short (продажа)", date: "Дата",
      usd: "Результат, USD (убыток с минусом)", r: "Результат, R (убыток с минусом)",
      rules: "По правилам?", yes: "По правилам", no: "С нарушениями", emotion: "Эмоция", account: "Счёт",
      note: "Заметка", save: "Записать сделку",
      errors: {
        pair: "Напиши пару, например EURUSD.", direction: "Выбери направление.",
        date: "Укажи дату: сегодня или раньше.", usd: "Впиши результат: в долларах, в R или оба.",
        r: "Знаки не сходятся: в долларах и в R должен быть либо плюс, либо минус."
      },
      saved: function (pair) { return "Записано: " + pair + ". Можно вносить следующую."; },
      list: function (n) { return "Записано вручную: " + n; },
      remove: "Удалить",
      confirmRemove: function (name) { return "Удалить запись «" + name + "»? Вернуть её можно будет только из резервной копии."; },
      marks: "Отметить правила и эмоции",
      left: function (n, all) { return "Без отметок: " + n + " из " + all + "."; },
      showAll: "Показать и уже отмеченные",
      back: "← Назад", next: "Дальше →", done: "Готово: у всех показанных сделок есть отметки.",
      bulk: function (n) { return "Счёт не указан у " + n + " показанных сделок. Отметить все сразу:"; },
      confirmBulk: function (n, label) { return "Поставить счёт «" + label + "» на " + n + " сделок? Если часть из них с другого счёта, сначала сузь список фильтром по датам."; }
    },
    en: {
      title: "Log a trade by hand",
      intro: "For a trade that is already closed. You need the pair, direction, date and result: in dollars, in R, or both. The rest is optional.",
      pair: "Pair", direction: "Direction", long: "Long (buy)", short: "Short (sell)", date: "Date",
      usd: "Result, USD (loss with a minus)", r: "Result, R (loss with a minus)",
      rules: "By the rules?", yes: "Followed rules", no: "Rule violations", emotion: "Emotion", account: "Account",
      note: "Note", save: "Save trade",
      errors: {
        pair: "Enter the pair, for example EURUSD.", direction: "Choose the direction.",
        date: "Set the date: today or earlier.", usd: "Enter the result: in dollars, in R, or both.",
        r: "The signs do not match: dollars and R must both be positive or both negative."
      },
      saved: function (pair) { return "Saved: " + pair + ". You can enter the next one."; },
      list: function (n) { return "Logged by hand: " + n; },
      remove: "Delete",
      confirmRemove: function (name) { return "Delete the entry “" + name + "”? The only way back is your own backup."; },
      marks: "Mark rules and emotions",
      left: function (n, all) { return "Not marked: " + n + " of " + all + "."; },
      showAll: "Show trades that are already marked",
      back: "← Back", next: "Next →", done: "Done: every trade shown has its marks.",
      bulk: function (n) { return n + " trades shown have no account set. Mark them all at once:"; },
      confirmBulk: function (n, label) { return "Set the account “" + label + "” on " + n + " trades? If some are from another account, narrow the list with the date filter first."; }
    },
    uz: {
      title: "Savdoni qo'lda yozish",
      intro: "Allaqachon yopilgan savdo uchun. Juftlik, yo'nalish, sana va natija kerak: dollarda, R da yoki ikkalasida. Qolgani ixtiyoriy.",
      pair: "Juftlik", direction: "Yo'nalish", long: "Long (sotib olish)", short: "Short (sotish)", date: "Sana",
      usd: "Natija, USD (zarar minus bilan)", r: "Natija, R (zarar minus bilan)",
      rules: "Qoida bo'yichami?", yes: "Qoidaga rioya", no: "Qoida buzilgan", emotion: "Hissiyot", account: "Hisob",
      note: "Izoh", save: "Savdoni yozish",
      errors: {
        pair: "Juftlikni yozing, masalan EURUSD.", direction: "Yo'nalishni tanlang.",
        date: "Sanani kiriting: bugun yoki undan oldin.", usd: "Natijani kiriting: dollarda, R da yoki ikkalasida.",
        r: "Ishoralar mos emas: dollarda ham, R da ham yo plyus, yo minus bo'lishi kerak."
      },
      saved: function (pair) { return "Yozildi: " + pair + ". Keyingisini kiritishingiz mumkin."; },
      list: function (n) { return "Qo'lda yozilgan: " + n; },
      remove: "O'chirish",
      confirmRemove: function (name) { return "«" + name + "» yozuvi o'chirilsinmi? Uni faqat zaxira nusxadan tiklash mumkin bo'ladi."; },
      marks: "Qoida va hissiyotni belgilash",
      left: function (n, all) { return "Belgilanmagan: " + all + " tadan " + n + " ta."; },
      showAll: "Belgilanganlarini ham ko'rsatish",
      back: "← Orqaga", next: "Keyingisi →", done: "Tayyor: ko'rsatilgan barcha savdolar belgilangan.",
      bulk: function (n) { return "Ko'rsatilgan " + n + " ta savdoda hisob belgilanmagan. Hammasini birdan belgilash:"; },
      confirmBulk: function (n, label) { return n + " ta savdoga «" + label + "» hisobi qo'yilsinmi? Bir qismi boshqa hisobdan bo'lsa, avval ro'yxatni sana filtri bilan qisqartiring."; }
    }
  });

  function optional(value) {
    var text = String(value == null ? "" : value).trim().replace(",", ".");
    return text && isFinite(Number(text)) ? Number(text) : null;
  }

  // Поля формы → запись для журнала или имя поля с ошибкой.
  function manualTrade(fields, today) {
    var pair = String(fields.pair || "").toUpperCase().replace(/[/\s]/g, "");
    var date = String(fields.date || "");
    var usd = optional(fields.usd), r = optional(fields.r);
    if (!/^[A-Z0-9._-]{3,12}$/.test(pair)) return { error: "pair" };
    if (["long", "short"].indexOf(fields.direction) < 0) return { error: "direction" };
    if (!/^20\d\d-\d\d-\d\d$/.test(date) || date > today) return { error: "date" };
    if (usd === null && r === null) return { error: "usd" };
    if (usd * r < 0) return { error: "r" };
    return {
      plan: {
        source: "manual", status: "closed", date: date, pair: pair, direction: fields.direction,
        result_usd: usd, result_r: r, commission_usd: 0,
        followed_rules: fields.rules === "yes" ? true : fields.rules === "no" ? false : null,
        emotion: fields.emotion || "", account: fields.account || "",
        review_lesson: String(fields.note || "").trim()
      }
    };
  }

  window.__fxManualTrade = manualTrade;
  if (!J) return; // в тестовой песочнице журнала нет, нужен только расчёт

  // ── Форма ──────────────────────────────────────────────────────────────
  function today() {
    var now = new Date();
    return new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }

  function field(label, control, wide) {
    return "<label" + (wide ? ' class="journal-review-wide"' : "") + "><span>" + label + "</span>" + control + "</label>";
  }

  root.innerHTML = '<details class="journal-manual"><summary>' + T.title + "</summary><p>" + T.intro + "</p>" +
    '<form novalidate><div class="journal-review-grid">' +
    field(T.pair, '<input name="pair" maxlength="12" autocomplete="off" autocapitalize="characters" placeholder="EURUSD">') +
    field(T.direction, '<select name="direction"><option value="">—</option>' + J.choices({ long: T.long, short: T.short }) + "</select>") +
    field(T.date, '<input name="date" type="date" min="2000-01-01" value="' + today() + '">') +
    field(T.usd, '<input name="usd" type="number" step="any">') +
    field(T.r, '<input name="r" type="number" step="any">') +
    field(T.rules, '<select name="rules">' + J.choices({ yes: T.yes, no: T.no }, true) + "</select>") +
    field(T.emotion, '<select name="emotion">' + J.choices(J.emotions, true) + "</select>") +
    field(T.account, '<select name="account">' + J.choices(J.accounts, true) + "</select>") +
    field(T.note, '<textarea name="note" rows="2" maxlength="500"></textarea>', true) +
    '</div><div class="journal-error" role="alert"></div>' +
    '<div class="journal-actions"><button class="journal-button" type="submit">' + T.save + "</button></div></form>" +
    '<p class="journal-status" role="status"></p><div data-manual-list></div></details>';

  var form = root.querySelector("form");
  var problem = root.querySelector(".journal-error");
  var saved = root.querySelector(".journal-status");
  var list = root.querySelector("[data-manual-list]");

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var fields = {};
    Array.prototype.forEach.call(form.elements, function (el) { if (el.name) fields[el.name] = el.value; });
    var result = manualTrade(fields, today());
    saved.textContent = "";
    problem.textContent = result.error ? T.errors[result.error] : "";
    problem.style.display = result.error ? "block" : "none";
    if (result.error) { form.elements[result.error].focus(); return; }
    var stamp = new Date().toISOString();
    if (!J.add(Object.assign(result.plan, {
      id: "manual-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 8),
      created_at: stamp, updated_at: stamp
    }))) return;
    // Пара, дата и счёт остаются: вечером обычно записывают несколько сделок подряд.
    ["direction", "usd", "r", "rules", "emotion", "note"].forEach(function (name) { form.elements[name].value = ""; });
    saved.textContent = T.saved(result.plan.pair);
  });

  function describe(plan) {
    return [plan.date, plan.pair, plan.direction].concat(
      optional(plan.result_usd) === null ? [] : F.money(plan.result_usd),
      optional(plan.result_r) === null ? [] : Number(plan.result_r).toFixed(2) + "R"
    ).join(" · ");
  }

  function drawList() {
    var plans = J.plans().filter(function (plan) { return plan.source === "manual"; });
    list.innerHTML = plans.length ? "<p><strong>" + T.list(plans.length) + "</strong></p><ul>" + plans.map(function (plan) {
      return "<li>" + esc(describe(plan)) + (plan.review_lesson ? "<br>" + esc(plan.review_lesson) : "") +
        '<br><button class="journal-button secondary" type="button" data-remove="' + esc(plan.id) + '" data-name="' +
        esc(describe(plan)) + '">' + T.remove + "</button></li>";
    }).join("") + "</ul>" : "";
  }

  list.addEventListener("click", function (event) {
    var button = event.target.closest("button[data-remove]");
    if (button && window.confirm(T.confirmRemove(button.dataset.name))) J.remove(button.dataset.remove);
  });

  // ── Отметки: по одной сделке, два касания — и следующая ────────────────
  var marks = document.getElementById("journal-marks");
  marks.className = "journal-tax-summary";
  var queue = [], index = 0, showAll = false, busy = false;

  function needs(row) { return !row.rules || !row.emotion; }

  function current() {
    return J.all().filter(function (row) { return J.ref(row) === queue[index]; })[0];
  }

  function group(name, label, options, value) {
    value = String(value || "").toLowerCase();
    return '<div class="journal-marks__group" role="group" aria-label="' + label + '"><span>' + label + "</span>" +
      Object.keys(options).map(function (key) {
        return '<button type="button" class="journal-button' + (key === value ? "" : " secondary") + '" aria-pressed="' +
          (key === value) + '" data-field="' + name + '" data-value="' + key + '">' + options[key] + "</button>";
      }).join("") + "</div>";
  }

  function card(row) {
    var name = [row.pair, row.direction, row.pnl === null ? row.r.toFixed(2) + "R" : F.money(row.pnl)].join(" · ");
    var emotion = String(row.emotion || "");
    var details = [row.date, row.time, row.setup, J.emotions[emotion.toLowerCase()] ? "" : emotion, row.note];
    return '<div class="journal-plan-card" role="group" aria-label="' + esc(name) + '"><strong>' + esc(name) + "</strong><p>" +
      esc(details.filter(Boolean).join(" · ")) + "</p>" +
      group("account", T.account, J.accounts, row.account) +
      group("rules", T.rules, { yes: T.yes, no: T.no }, row.rules) +
      group("emotion", T.emotion, J.emotions, row.emotion) + "</div>";
  }

  function step(delta, label, disabled) {
    return '<button type="button" class="journal-button secondary" data-step="' + delta + '"' + (disabled ? " disabled" : "") + ">" + label + "</button>";
  }

  function drawMarks(focus) {
    var rows = J.rows();
    var row = current();
    var noAccount = rows.filter(function (item) { return !item.account; }).length;
    marks.innerHTML = "<h3>" + T.marks + "</h3><p>" + T.left(rows.filter(needs).length, rows.length) +
      ' <label><input type="checkbox"' + (showAll ? " checked" : "") + "> " + T.showAll + "</label></p>" +
      (row ? card(row) : "<p>" + T.done + "</p>") +
      (queue.length ? '<div class="journal-actions">' + step(-1, T.back, index === 0) +
        "<span>" + Math.min(index + 1, queue.length) + " / " + queue.length + "</span>" +
        step(1, T.next, index >= queue.length) + "</div>" : "") +
      (noAccount ? "<p>" + T.bulk(noAccount) + '</p><div class="journal-actions">' + Object.keys(J.accounts).map(function (key) {
        return '<button type="button" class="journal-button secondary" data-bulk="' + key + '">' + J.accounts[key] + "</button>";
      }).join("") + "</div>" : "");
    // Разметка пересобрана: без этого клавиатура теряет место после каждого нажатия.
    var target = focus && (marks.querySelector(focus) || marks.querySelector("button:not([disabled])"));
    if (target) target.focus({ preventScroll: true });
  }

  // Пока читатель отмечает, очередь не пересобираем: иначе «Назад» вёл бы не туда.
  function apply(refs, patch) {
    busy = true;
    try { return J.mark(refs, patch); } finally { busy = false; }
  }

  function press(name, value) {
    var row = current(), patch = {};
    var unfinished = needs(row);
    patch[name] = String(row[name] || "").toLowerCase() === value ? "" : value; // второе касание снимает отметку
    if (!apply([queue[index]], patch)) return;
    var advance = unfinished && !needs(current());
    if (advance) index++;
    drawMarks(advance ? '[data-field="rules"]' : '[data-field="' + name + '"][data-value="' + value + '"]');
  }

  marks.addEventListener("click", function (event) {
    var button = event.target.closest("button");
    if (!button) return;
    var data = button.dataset;
    if (data.step) {
      index += Number(data.step);
      drawMarks('[data-step="' + data.step + '"]:not([disabled])');
    } else if (data.field) {
      press(data.field, data.value);
    } else if (data.bulk) {
      var refs = J.rows().filter(function (row) { return !row.account; }).map(J.ref);
      if (window.confirm(T.confirmBulk(refs.length, J.accounts[data.bulk])) && apply(refs, { account: data.bulk })) drawMarks("button");
    }
  });

  marks.addEventListener("change", function (event) {
    showAll = event.target.checked;
    refresh();
    marks.querySelector("input").focus({ preventScroll: true });
  });

  function refresh() {
    if (busy) return;
    drawList();
    queue = J.rows().reverse().filter(function (row) { return showAll || needs(row); }).map(J.ref);
    index = 0;
    drawMarks();
  }

  // journal.js зовёт после каждой отрисовки; первая прошла до загрузки этого файла.
  window.FXJournalEntry = refresh;
  refresh();
})();
