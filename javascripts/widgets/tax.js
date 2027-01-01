/*
 * Калькулятор налога (НДФЛ 12% для резидентов УЗ) — общая логика для локалей.
 * Математика идентична uz/tax-calculator.py:calculate_tax:
 *   net = profit - loss;  tax = net * 0.12 (только если net > 0);  after = net - tax.
 * Строки и суффикс национальной валюты локализованы через таблицу T.
 */
(function () {
  if (!document.getElementById("tax-widget")) return;
  var F = window.FXW;
  var NDFL_RATE = 0.12;

  var T = F.pick({
    ru: {
      uzs: " сум",
      fromJournal: function (year, n) {
        return "🧾 Подставлено из журнала: " + year + " год, " + n + " сделок. Проверь числа перед подачей.";
      },
      errProfit: "Прибыль не может быть отрицательной.",
      errLoss: "Убыток укажи как положительное число.",
      errRate: "Укажи курс USD → UZS.",
      subheadLoss: "налога нет — убыток за год",
      subheadTax: "налог к уплате (НДФЛ 12%)",
      noteLoss: function (net) {
        return "✅ За год убыток (" + net + ") — НДФЛ платить не нужно. Сохрани отчёт брокера минимум 3 года на случай вопросов.";
      },
      noteDeclare: function (y) {
        return "📌 Чистую прибыль за " + y + " год задекларируй до <strong>1 апреля " + (y + 1) + "</strong> года в личном кабинете my.soliq.uz.";
      },
      noteLate: function (y) {
        return "⏰ Если это прибыль за " + y + " год, срок подачи — 1 апреля " + (y + 1) + " года — уже прошёл. Подай декларацию как можно скорее.";
      },
      noteAnnual: "💡 Декларируется итог за год (прибыли − убытки), а не каждая сделка отдельно.",
      noteVerify: "⚠️ Ставку и порядок уточни на soliq.uz — это образовательная оценка, не налоговая консультация.",
    },
    en: {
      uzs: " UZS",
      fromJournal: function (year, n) {
        return "🧾 Filled in from your journal: year " + year + ", " + n + " trades. Check the numbers before you file.";
      },
      errProfit: "Profit cannot be negative.",
      errLoss: "Enter the loss as a positive number.",
      errRate: "Please enter the USD → UZS rate.",
      subheadLoss: "no tax — net loss for the year",
      subheadTax: "tax due (NDFL 12%)",
      noteLoss: function (net) {
        return "✅ Net loss for the year (" + net + ") — no NDFL is due. Keep your broker statement for at least 3 years in case of an audit.";
      },
      noteDeclare: function (y) {
        return "📌 Declare your net profit for " + y + " by <strong>April 1, " + (y + 1) + "</strong> in your my.soliq.uz personal account.";
      },
      noteLate: function (y) {
        return "⏰ If this is your profit for " + y + ", the deadline — April 1, " + (y + 1) + " — has already passed. File the declaration as soon as you can.";
      },
      noteAnnual: "💡 You declare the annual net result (profits − losses), not each trade individually.",
      noteVerify: "⚠️ Verify the rate and procedure at soliq.uz — this is an educational estimate, not tax advice.",
    },
    uz: {
      uzs: " so'm",
      fromJournal: function (year, n) {
        return "🧾 Jurnaldan olindi: " + year + " yil, " + n + " ta savdo. Topshirishdan oldin raqamlarni tekshiring.";
      },
      errProfit: "Foyda manfiy bo'lishi mumkin emas.",
      errLoss: "Zararni musbat son sifatida kiriting.",
      errRate: "USD → UZS kursini kiriting.",
      subheadLoss: "soliq yo'q — yil davomida zarar",
      subheadTax: "to'lanadigan soliq (JShDS 12%)",
      noteLoss: function (net) {
        return "✅ Yil davomida zarar (" + net + ") — JShDS to'lash shart emas. Broker hisobotini kamida 3 yil saqlang.";
      },
      noteDeclare: function (y) {
        return "📌 " + y + "-yil sof foydasini <strong>" + (y + 1) + "-yil 1-aprelgacha</strong> my.soliq.uz shaxsiy kabinetida deklaratsiya qiling.";
      },
      noteLate: function (y) {
        return "⏰ Agar bu " + y + "-yil foydasi bo'lsa, topshirish muddati — " + (y + 1) + "-yil 1-aprel — o'tib ketgan. Deklaratsiyani imkon qadar tezroq topshiring.";
      },
      noteAnnual: "💡 Har bir bitim emas, balki yillik natija (foydalar − zararlar) deklaratsiya qilinadi.",
      noteVerify: "⚠️ Stavka va tartibni soliq.uz da tekshiring — bu o'quv bahosi, soliq maslahati emas.",
    },
  });

  // Ближайшее 1 апреля: в январе–марте подают за прошлый год, срок — в этом году.
  // Копия declaration_year() из uz/tax-calculator.py.
  function declarationYear(today) {
    var passed = today.getMonth() > 3 || (today.getMonth() === 3 && today.getDate() > 1);
    return today.getFullYear() + (passed ? 1 : 0);
  }
  window.__fxDeclarationYear = function (iso) { return declarationYear(new Date(iso + "T12:00:00")); };

  // За какие годы назвать срок. Год дохода известен, только если итог пришёл из
  // журнала. Иначе после 1 апреля называем оба: человек может считать и прошлый
  // год, по которому срок уже прошёл, а не только текущий.
  function deadlines(today, journalYear) {
    var open = declarationYear(today) - 1;
    if (journalYear) return [{ year: journalYear, late: journalYear < open }];
    var list = [{ year: open, late: false }];
    if (open === today.getFullYear()) list.push({ year: open - 1, late: true });
    return list;
  }
  window.__fxTaxDeadlines = function (iso, year) { return deadlines(new Date(iso + "T12:00:00"), year); };
  var journalYear = null;

  function fmtUZS(v) {
    return F.int(Math.round(v)) + T.uzs;
  }

  function calcTax(profit, loss, rate) {
    var net = profit - loss;
    if (net <= 0) {
      return { net: net, netUzs: net * rate, tax: 0, taxUzs: 0, after: net, afterUzs: net * rate, isLoss: true };
    }
    var tax = net * NDFL_RATE;
    return { net: net, netUzs: net * rate, tax: tax, taxUzs: tax * rate, after: net - tax, afterUzs: (net - tax) * rate, isLoss: false };
  }

  function recalc() {
    var profit = parseFloat(document.getElementById("tax-profit").value);
    var loss = parseFloat(document.getElementById("tax-loss").value);
    var rate = parseFloat(document.getElementById("tax-rate").value);

    var result = document.getElementById("tax-result");
    var warnings = document.getElementById("tax-warnings");
    warnings.innerHTML = "";

    var errors = [];
    if (!(profit >= 0)) errors.push(T.errProfit);
    if (!(loss >= 0)) errors.push(T.errLoss);
    if (!(rate > 0)) errors.push(T.errRate);
    if (errors.length) {
      result.style.display = "block";
      result.className = "";
      document.getElementById("tax-headline").textContent = "—";
      warnings.innerHTML = errors
        .map(function (e) {
          return '<div class="tax-note tax-danger">⛔ ' + e + "</div>";
        })
        .join("");
      return;
    }

    var r = calcTax(profit, loss, rate);

    document.getElementById("tax-out-net").textContent = F.money(r.net);
    document.getElementById("tax-out-net-uzs").textContent = fmtUZS(r.netUzs);
    document.getElementById("tax-out-tax").textContent = F.money(r.tax);
    document.getElementById("tax-out-tax-uzs").textContent = fmtUZS(r.taxUzs);
    document.getElementById("tax-out-after").textContent = F.money(r.after);
    document.getElementById("tax-out-after-uzs").textContent = fmtUZS(r.afterUzs);
    document.getElementById("tax-headline").textContent = F.money(r.tax);
    result.style.display = "block";
    result.className = r.isLoss ? "ok" : "";

    if (r.isLoss) {
      document.getElementById("tax-subhead").textContent = T.subheadLoss;
      warnings.innerHTML += '<div class="tax-note tax-ok">' + T.noteLoss(F.money(r.net)) + "</div>";
    } else {
      document.getElementById("tax-subhead").textContent = T.subheadTax;
      deadlines(new Date(), journalYear).forEach(function (item) {
        warnings.innerHTML += '<div class="tax-note">' + (item.late ? T.noteLate : T.noteDeclare)(item.year) + "</div>";
      });
      warnings.innerHTML += '<div class="tax-note">' + T.noteAnnual + "</div>";
    }
    warnings.innerHTML += '<div class="tax-note">' + T.noteVerify + "</div>";
  }

  ["tax-profit", "tax-loss", "tax-rate"].forEach(function (id) {
    var el = document.getElementById(id);
    el.addEventListener("input", recalc);
    el.addEventListener("change", recalc);
  });
  document.getElementById("tax-calc-btn").addEventListener("click", recalc);

  // Приём годового итога из журнала: он знает каждую сделку за год, а сюда
  // раньше цифры переносили руками по экспорту CSV. Тот же приём, что у
  // Monte Carlo: журнал кладёт профиль в настройки и уходит сюда с ?journal=1.
  function applyJournalSummary() {
    if (new URLSearchParams(window.location.search).get("journal") !== "1") return;
    var summary = null;
    try {
      summary = (JSON.parse(localStorage.getItem("forex_tool_settings_v1") || "{}")).tax;
    } catch (e) {}
    if (!summary || summary.source !== "journal") return;

    document.getElementById("tax-profit").value = Math.abs(summary.profit || 0).toFixed(2);
    document.getElementById("tax-loss").value = Math.abs(summary.loss || 0).toFixed(2);
    journalYear = Number(summary.year) || null;
    recalc();

    var note = document.createElement("p");
    note.id = "tax-from-journal";
    note.className = "tax-note tax-ok";
    note.setAttribute("role", "status");
    note.textContent = T.fromJournal(summary.year, summary.trades || 0);
    var widget = document.getElementById("tax-widget");
    widget.parentNode.insertBefore(note, widget);
  }

  recalc();
  applyJournalSummary();
})();
