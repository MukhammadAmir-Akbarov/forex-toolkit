/*
 * Деньги в журнале: годовой итог для декларации и самые дорогие привычки месяца.
 * Вынесено из journal.js, чтобы журнал не перерос бюджет размера. Сделки берёт
 * у журнала (window.FXJournal), сам ничего не хранит.
 */
(function () {
  if (!document.getElementById("journal-widget")) return;

  var F = window.FXW;
  var J = window.FXJournal;
  var escapeHtml = F.escape;
  var SETTINGS_KEY = "forex_tool_settings_v1";
  var T = F.pick({
    ru: {
      habitsTitle: "💸 Три самые дорогие привычки за месяц",
      habitsMonth: "Месяц:",
      habitsNote: "Считается по всем сделкам журнала за выбранный месяц. Стоимость — это разница со своей же нормой: как ты торгуешь без этой привычки. Связь наблюдаемая, а не доказанная: на маленькой выборке разница может быть просто шумом, поэтому рядом стоит число сделок.",
      habitsNone: function (n) {
        return n < 6
          ? "За этот месяц " + n + " сделок — слишком мало, чтобы говорить о привычках."
          : "Дорогих привычек не видно: либо ни одна группа от 3 сделок не хуже остальных, либо сравнивать не с чем — остальных сделок меньше трёх.";
      },
      habitDetail: function (n, withAvg, withoutAvg) {
        return n + " сделок · в среднем " + withAvg + " против " + withoutAvg + " без этого";
      },
      habitNames: {
        broke_rules: "Вход не по плану",
        traded_tense: "Вход на эмоции (тревога, злость, FOMO)"
      },
      habitFields: { pair: "Пара", setup: "Сетап" },
      habitGroup: function (field, name) { return field + ": " + name; },
      withdrawHint: "Эта прибыль ещё не на карте: комиссия за вывод и конвертация её уменьшат.",
      withdrawLink: function (year) { return "Посчитать вывод " + year + " года"; },
      taxTitle: "🧾 Годовой итог для декларации",
      taxIntro: "Декларируется чистый годовой результат — прибыли минус убытки за календарный год, а не каждая сделка отдельно. Срок подачи — до 1 апреля следующего года.",
      taxYear: "Год", taxTrades: "Сделок", taxProfit: "Прибыли",
      taxLoss: "Убытки", taxNet: "Чистый результат", taxDue: "НДФЛ 12%",
      taxOpen: "Открыть в калькуляторе",
      taxSkipped: function (n) {
        return "Записей без суммы: " + n + ". Они не вошли в итог — проверь их в таблице ниже.";
      },
      taxNote: "Считается по всем сделкам журнала, кроме отмеченных как демо; фильтры выше не учитываются. Комиссии и свопы уже вычтены при закрытии сделки. Стоимость вывода денег сюда не входит. Это оценка, а не налоговая консультация — сверяйся с soliq.uz.",
    },
    en: {
      habitsTitle: "💸 The three most expensive habits this month",
      habitsMonth: "Month:",
      habitsNote: "Calculated over every journal trade in the chosen month. The cost is the gap against your own norm — how you trade without the habit. The link is observed, not proven: on a small sample the gap can be noise, which is why the trade count sits next to it.",
      habitsNone: function (n) {
        return n < 6
          ? "Only " + n + " trades this month — too few to talk about habits."
          : "No expensive habits found: either no group of 3+ trades did worse than the rest, or there is nothing to compare with — fewer than three other trades.";
      },
      habitDetail: function (n, withAvg, withoutAvg) {
        return n + " trades · " + withAvg + " on average against " + withoutAvg + " without it";
      },
      habitNames: {
        broke_rules: "Entering off-plan",
        traded_tense: "Entering while tense (anxious, angry, FOMO)"
      },
      habitFields: { pair: "Pair", setup: "Setup" },
      habitGroup: function (field, name) { return field + ": " + name; },
      withdrawHint: "This profit is not on your card yet: the withdrawal fee and conversion will cut it.",
      withdrawLink: function (year) { return "Work out the " + year + " withdrawal"; },
      taxTitle: "🧾 Annual total for the tax return",
      taxIntro: "What gets declared is the net annual result — profits minus losses over the calendar year, not each trade separately. The deadline is 1 April of the following year.",
      taxYear: "Year", taxTrades: "Trades", taxProfit: "Profits",
      taxLoss: "Losses", taxNet: "Net result", taxDue: "Tax at 12%",
      taxOpen: "Open in calculator",
      taxSkipped: function (n) {
        return "Entries with no amount: " + n + ". They are excluded from the total — check them in the table below.";
      },
      taxNote: "Calculated over every trade in the journal except those marked as demo; the filters above are ignored. Commission and swap are already deducted when the trade is closed. Withdrawal costs are not included. This is an estimate, not tax advice — check soliq.uz.",
    },
    uz: {
      habitsTitle: "💸 Oyning eng qimmat uchta odati",
      habitsMonth: "Oy:",
      habitsNote: "Tanlangan oydagi barcha jurnal savdolari bo'yicha hisoblanadi. Narx — bu o'z me'yoringizdan farq: bu odatsiz qanday savdo qilasiz. Bog'liqlik kuzatilgan, isbotlangan emas: kichik tanlanmada farq shunchaki shovqin bo'lishi mumkin, shuning uchun yonida savdolar soni turadi.",
      habitsNone: function (n) {
        return n < 6
          ? "Bu oyda " + n + " ta savdo — odatlar haqida gapirish uchun juda kam."
          : "Qimmat odatlar topilmadi: yo 3 va undan ko'p savdoli guruhlarning hech biri qolganlaridan yomon emas, yo solishtirish uchun savdo yetarli emas — qolgan savdolar uchtadan kam.";
      },
      habitDetail: function (n, withAvg, withoutAvg) {
        return n + " ta savdo · o'rtacha " + withAvg + ", busiz esa " + withoutAvg;
      },
      habitNames: {
        broke_rules: "Rejadan tashqari kirish",
        traded_tense: "Hissiyot bilan kirish (xavotir, jahl, FOMO)"
      },
      habitFields: { pair: "Juftlik", setup: "Setap" },
      habitGroup: function (field, name) { return field + ": " + name; },
      withdrawHint: "Bu foyda hali kartada emas: yechish komissiyasi va konvertatsiya uni kamaytiradi.",
      withdrawLink: function (year) { return year + " yil yechishini hisoblash"; },
      taxTitle: "🧾 Deklaratsiya uchun yillik yakun",
      taxIntro: "Deklaratsiya qilinadigan narsa — sof yillik natija, ya'ni taqvim yili davomidagi foyda minus zarar, har bir savdo alohida emas. Topshirish muddati — keyingi yilning 1-apreligacha.",
      taxYear: "Yil", taxTrades: "Savdolar", taxProfit: "Foyda",
      taxLoss: "Zarar", taxNet: "Sof natija", taxDue: "JShDS 12%",
      taxOpen: "Kalkulyatorda ochish",
      taxSkipped: function (n) {
        return "Summasi yo'q yozuvlar: " + n + ". Ular yakunga kirmadi — quyidagi jadvalda tekshiring.";
      },
      taxNote: "Jurnaldagi barcha savdolar bo'yicha hisoblanadi (demo deb belgilanganlari kirmaydi), yuqoridagi filtrlar hisobga olinmaydi. Komissiya va svop savdo yopilganda allaqachon ayirilgan. Pul yechish xarajati bunga kirmaydi. Bu baho, soliq maslahati emas — soliq.uz bilan solishtiring.",
    },
  });

  // ── Годовой итог для декларации ────────────────────────────────────────
  // Зеркало forex_toolkit/tax_summary.py: это число человек перепишет в
  // декларацию, поэтому браузер и Python не имеют права разойтись. Сверку
  // держит тест в tests_e2e. Ставка НДФЛ — там же, менять в обоих местах.
  var TAX_RATE = 0.12;

  function taxYearOf(value) {
    var text = String(value == null ? "" : value).trim();
    if (text.length < 4 || !/^\d{4}$/.test(text.slice(0, 4))) return null;
    var year = parseInt(text.slice(0, 4), 10);
    return year >= 1990 && year <= 2999 ? year : null;
  }

  // Доход получен в год закрытия: сделка с декабря на январь — это новый год.
  function taxYear(row) {
    return taxYearOf(row.close_time) || taxYearOf(row.date);
  }

  function taxAmountOf(value) {
    var amount = typeof value === "number" ? value : parseFloat(value);
    return isFinite(amount) ? amount : null;
  }

  function summarizeTaxYear(rows, year, rate) {
    var profit = 0, loss = 0, counted = 0, skipped = 0;
    rows.forEach(function (row) {
      if (taxYear(row) !== year) return;
      var amount = taxAmountOf(row.pnl);
      if (amount === null) { skipped++; return; }
      counted++;
      if (amount > 0) profit += amount; else loss += -amount;
    });
    var net = profit - loss;
    // Убыточный год не даёт отрицательного налога и не переносится вперёд.
    var taxable = Math.max(0, net);
    return {
      year: year, trades: counted, profit: profit, loss: loss,
      net: net, taxable: taxable, tax: taxable * rate, skipped: skipped
    };
  }

  function summarizeTaxYears(rows, rate) {
    var seen = {};
    rows.forEach(function (row) {
      var year = taxYear(row);
      if (year !== null) seen[year] = true;
    });
    return Object.keys(seen)
      .map(Number)
      .sort(function (a, b) { return b - a; })
      .map(function (year) { return summarizeTaxYear(rows, year, rate); });
  }

  window.__fxTaxSummary = function (rows) {
    return summarizeTaxYears(rows || [], TAX_RATE);
  };

  // ── Три самые дорогие привычки за месяц ────────────────────────────────
  // Зеркало forex_toolkit/habits.py. Журнал знал дисциплину и эмоцию по
  // отдельности, но никогда не отвечал, во что привычка обошлась в деньгах —
  // а именно доллары меняют поведение, а не проценты.
  var HABIT_MIN_TRADES = 3;
  var TENSE = ["anxious", "frustrated", "fomo", "angry"];

  function habitAmount(value) {
    var amount = typeof value === "number" ? value : parseFloat(value);
    return isFinite(amount) ? amount : null;
  }

  function habitCost(rows, matches) {
    var withHabit = [], without = [];
    rows.forEach(function (row) {
      var amount = habitAmount(row.pnl);
      if (amount === null) return;
      (matches(row) ? withHabit : without).push(amount);
    });
    // Норма из одной-двух сделок раздула бы цену привычки в разы.
    if (withHabit.length < HABIT_MIN_TRADES || without.length < HABIT_MIN_TRADES) return null;
    var sum = function (list) {
      return list.reduce(function (a, b) { return a + b; }, 0);
    };
    var avgWith = sum(withHabit) / withHabit.length;
    var avgWithout = sum(without) / without.length;
    return {
      key: "", trades: withHabit.length, total: sum(withHabit),
      avg_with: avgWith, avg_without: avgWithout,
      cost: (avgWith - avgWithout) * withHabit.length
    };
  }

  function worstGroup(rows, field) {
    var groups = {};
    rows.forEach(function (row) {
      var amount = habitAmount(row.pnl);
      var name = String(row[field] || "").trim();
      if (amount === null || !name) return;
      (groups[name] = groups[name] || []).push(amount);
    });
    var names = Object.keys(groups);
    var sum = function (list) {
      return list.reduce(function (a, b) { return a + b; }, 0);
    };
    // Худшая — по цене относительно остальных сделок, а не по сумме группы.
    var worst = null;
    names.forEach(function (name) {
      var inside = groups[name];
      var outside = [];
      names.forEach(function (n) { if (n !== name) outside = outside.concat(groups[n]); });
      if (inside.length < HABIT_MIN_TRADES || outside.length < HABIT_MIN_TRADES) return;
      var avgWith = sum(inside) / inside.length;
      var avgWithout = sum(outside) / outside.length;
      var cost = (avgWith - avgWithout) * inside.length;
      if (cost < (worst ? worst.cost : 0)) {
        worst = {
          key: field + ":" + name, trades: inside.length, total: sum(inside),
          avg_with: avgWith, avg_without: avgWithout, cost: cost
        };
      }
    });
    return worst;
  }

  function expensiveHabits(rows, limit) {
    var found = [];
    [
      ["broke_rules", function (row) { return String(row.rules || "").toLowerCase() === "no"; }],
      ["traded_tense", function (row) { return TENSE.indexOf(String(row.emotion || "").toLowerCase()) >= 0; }]
    ].forEach(function (entry) {
      var measured = habitCost(rows, entry[1]);
      if (measured && measured.cost < 0) {
        measured.key = entry[0];
        found.push(measured);
      }
    });
    ["pair", "setup"].forEach(function (field) {
      var worst = worstGroup(rows, field);
      if (worst) found.push(worst);
    });
    found.sort(function (a, b) { return a.cost - b.cost; });
    return found.slice(0, limit || 3);
  }

  function monthOf(value) {
    var text = String(value == null ? "" : value).trim();
    if (text.length < 7 || text.charAt(4) !== "-") return null;
    var year = text.slice(0, 4), month = text.slice(5, 7);
    if (!/^\d{4}$/.test(year) || !/^\d{2}$/.test(month)) return null;
    var n = parseInt(month, 10);
    return n >= 1 && n <= 12 ? year + "-" + month : null;
  }

  function monthsIn(rows) {
    var seen = {};
    rows.forEach(function (row) {
      var m = monthOf(row.date);
      if (m) seen[m] = true;
    });
    return Object.keys(seen).sort().reverse();
  }

  window.__fxHabits = function (rows, limit) {
    return expensiveHabits(rows || [], limit);
  };
  window.__fxMonths = function (rows) { return monthsIn(rows || []); };

  // Без журнала (в тестовой песочнице) остаются только расчёты.
  if (!J) return;

  var training = document.getElementById("journal-training-queue");
  var taxPanel = document.createElement("section");
  taxPanel.id = "journal-tax-summary";
  taxPanel.className = "journal-tax-summary";
  training.parentNode.insertBefore(taxPanel, training.nextSibling);

  var habitsPanel = document.createElement("section");
  habitsPanel.id = "journal-habits";
  habitsPanel.className = "journal-tax-summary journal-habits";
  taxPanel.parentNode.insertBefore(habitsPanel, taxPanel);
  var selectedMonth = null;

  function habitLabel(key) {
    if (T.habitNames[key]) return T.habitNames[key];
    var parts = key.split(":");
    return parts.length === 2 ? T.habitGroup(T.habitFields[parts[0]] || parts[0], parts[1]) : key;
  }

  function renderMonthlyHabits() {
    // По всем сделкам журнала: месяц выбирается здесь, а не фильтром страницы.
    var months = monthsIn(J.all());
    if (!months.length) {
      habitsPanel.innerHTML = "";
      habitsPanel.hidden = true;
      return;
    }
    habitsPanel.hidden = false;
    if (months.indexOf(selectedMonth) < 0) selectedMonth = months[0];

    var options = months.map(function (month) {
      return '<option value="' + escapeHtml(month) + '"' +
        (month === selectedMonth ? " selected" : "") + ">" + escapeHtml(month) + "</option>";
    }).join("");

    var inMonth = J.all().filter(function (row) { return monthOf(row.date) === selectedMonth; });
    var habits = expensiveHabits(inMonth, 3);

    var body;
    if (!habits.length) {
      body = "<p>" + escapeHtml(T.habitsNone(inMonth.length)) + "</p>";
    } else {
      body = '<ol class="journal-habits__list">' + habits.map(function (habit) {
        return "<li><strong>" + escapeHtml(habitLabel(habit.key)) + "</strong>" +
          '<span class="journal-habits__cost">' + F.money(habit.cost, 2) + "</span>" +
          "<br><small>" + escapeHtml(T.habitDetail(
            habit.trades, F.money(habit.avg_with, 2), F.money(habit.avg_without, 2)
          )) + "</small></li>";
      }).join("") + "</ol>";
    }

    habitsPanel.innerHTML =
      "<h3>" + escapeHtml(T.habitsTitle) + "</h3>" +
      '<label class="journal-habits__pick">' + escapeHtml(T.habitsMonth) +
      ' <select id="journal-habits-month">' + options + "</select></label>" +
      body +
      '<p class="journal-tax-note">' + escapeHtml(T.habitsNote) + "</p>";

    document.getElementById("journal-habits-month").addEventListener("change", function (event) {
      selectedMonth = event.target.value;
      renderMonthlyHabits();
    });
  }

  // Демо-деньги — не доход: сделки с отметкой «демо» в декларацию не идут.
  function taxable() {
    return J.all().filter(function (row) { return row.account !== "demo"; });
  }

  function renderTaxSummary() {
    // Считаем по ВСЕМ сделкам, а не по отфильтрованным: декларация не знает
    // про фильтр по паре и датам, который человек поставил для анализа.
    var years = summarizeTaxYears(taxable(), TAX_RATE);
    if (!years.length) {
      taxPanel.innerHTML = "";
      taxPanel.hidden = true;
      return;
    }
    taxPanel.hidden = false;

    var money = function (value) { return F.money(value, 2); };
    var rowsHtml = years.map(function (year) {
      return '<tr><th scope="row">' + year.year + "</th>" +
        "<td>" + year.trades + "</td>" +
        "<td>" + money(year.profit) + "</td>" +
        "<td>" + money(year.loss) + "</td>" +
        '<td class="' + (year.net >= 0 ? "is-plus" : "is-minus") + '">' + money(year.net) + "</td>" +
        "<td>" + money(year.tax) + "</td>" +
        '<td><button type="button" class="journal-button secondary journal-tax-open"' +
        ' data-year="' + year.year + '">' + escapeHtml(T.taxOpen) + "</button></td></tr>";
    }).join("");

    var skipped = years.reduce(function (sum, y) { return sum + y.skipped; }, 0);
    taxPanel.innerHTML =
      "<h3>" + escapeHtml(T.taxTitle) + "</h3>" +
      "<p>" + escapeHtml(T.taxIntro) + "</p>" +
      '<div class="journal-tax-scroll"><table class="journal-tax-table"><thead><tr>' +
      "<th>" + escapeHtml(T.taxYear) + "</th><th>" + escapeHtml(T.taxTrades) + "</th>" +
      "<th>" + escapeHtml(T.taxProfit) + "</th><th>" + escapeHtml(T.taxLoss) + "</th>" +
      "<th>" + escapeHtml(T.taxNet) + "</th><th>" + escapeHtml(T.taxDue) + "</th><th></th>" +
      "</tr></thead><tbody>" + rowsHtml + "</tbody></table></div>" +
      (skipped ? "<p><strong>" + escapeHtml(T.taxSkipped(skipped)) + "</strong></p>" : "") +
      withdrawalHint(years) +
      '<p class="journal-tax-note">' + escapeHtml(T.taxNote) + "</p>";

    taxPanel.querySelectorAll(".journal-tax-open").forEach(function (button) {
      button.addEventListener("click", function () {
        openTaxCalculator(parseInt(button.getAttribute("data-year"), 10));
      });
    });
  }

  // Журнал показывает прибыль, которой нет на карте: комиссия за вывод и
  // конвертация её уменьшают. Модель комиссий живёт в гиде по выводу — сюда её
  // не копируем, чтобы не завести две версии, а передаём сумму туда.
  function withdrawalHint(years) {
    var best = years.filter(function (year) { return year.net > 0; })[0];
    if (!best) return "";
    return "<p>" + escapeHtml(T.withdrawHint) +
      // После «#», а не «?»: параметры адреса видит счётчик посещений, а это прибыль читателя.
      ' <a class="journal-tax-link" href="../../uz/withdrawal-guide/#amount=' +
      Math.round(best.net) + '">' + escapeHtml(T.withdrawLink(best.year)) + "</a></p>";
  }

  function openTaxCalculator(year) {
    var summary = summarizeTaxYear(taxable(), year, TAX_RATE);
    try {
      var settings = JSON.parse(localStorage.getItem(SETTINGS_KEY) || "{}");
      settings.tax = {
        source: "journal",
        year: summary.year,
        profit: summary.profit,
        loss: summary.loss,
        trades: summary.trades,
        updatedAt: new Date().toISOString()
      };
      localStorage.setItem(SETTINGS_KEY, JSON.stringify(settings));
    } catch (e) {}
    if (window.fxTrack) window.fxTrack("journal_tax_summary_opened", { once: false });
    window.location.href = "../../uz/tax-calculator/?journal=1";
  }

  // journal.js зовёт после каждой отрисовки; первая прошла до загрузки этого файла.
  window.FXJournalMoney = function () {
    renderTaxSummary();
    renderMonthlyHabits();
  };
  window.FXJournalMoney();
})();
