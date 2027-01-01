/*
 * Отчёты журнала: неделя или месяц, кривая результата по месяцам и «сколько
 * сберегли бы твои стоп-правила». Сделки и метрики берёт у журнала
 * (window.FXJournal), сам ничего не хранит.
 *
 * Расчёт стоп-правил — зеркало replay_stop_rules() из bot/backtest.py (там
 * решает RiskGuardian), равенство держит tests/test_widget_logic.py.
 */
(function () {
  if (!document.getElementById("journal-widget")) return;

  var F = window.FXW;
  var J = window.FXJournal;
  var esc = F.escape;
  var T = F.pick({
    ru: {
      week: "Неделя", month: "Месяц", kind: "Вид отчёта", period: "Период",
      title: { week: "Автоматический недельный отчёт", month: "Месячный отчёт" },
      previous: { week: "Предыдущая неделя", month: "Предыдущий месяц" },
      empty: "Для отчёта пока нет сделок.",
      trades: "Сделок", pnl: "P&L", totalR: "Итого R", winners: "Прибыльных",
      streak: "Убытков подряд, максимум", rules: "По правилам", change: "Изменение",
      best: "Лучшая стратегия", worst: "Слабейшая стратегия",
      ruleCost: "Цена нарушений", emotion: "Слабая эмоция", focus: "Следующая задача",
      export: "Скачать Markdown", print: "Распечатать",
      focusRules: "Брать только сделки, прошедшие чек-лист.",
      focusRisk: "Снизить риск и остановиться при достижении дневного лимита.",
      focusEmotion: "После сильной эмоции делать паузу минимум 15 минут.",
      focusKeep: "Не менять правила и собрать ещё 5 сделок по тому же процессу.",
      noRisk: function (n) { return "Сделок с неизвестным риском: " + n + ". В итог в R они не вошли."; },
      noMoney: function (n) { return "Сделок без суммы: " + n + ". В P&L они не вошли."; },
      curve: "Накопленный результат по месяцам",
      curveSoon: "Кривая по месяцам появится, когда в журнале будут сделки хотя бы за два месяца.",
      curveNote: "Точка — конец месяца: зелёная, если месяц закрыт в плюс, красная, если в минус. Месяцы без сделок пропущены.",
      numbers: "Числа по месяцам", result: "Результат", total: "Накоплено",
      stopTitle: "🛑 Сколько сберегли бы твои стоп-правила",
      stopIntro: "Журнал проходит твои сделки заново и пропускает те, что открыты после сигнала «на сегодня хватит». Назавтра торговля продолжается. Из фильтров учитывается только «Счёт»: правило смотрит на все сделки дня, а не на одну пару.",
      losses: "Стоп после стольких убытков подряд", limit: "Дневной лимит убытка, R",
      hint: "Серия убытков переходит на следующий день: два вчера и один сегодня — это три. Пустое поле выключает правило. Свои лимиты с экрана «Перед сделкой» подставляются сами.",
      was: "Как было", would: "С правилами", diff: "Разница",
      saved: "Пропущено убыточных", cut: "Пропущено прибыльных",
      off: "Включи хотя бы одно правило.",
      never: "Эти правила не сработали бы ни разу. Так бывает, если в день одна-две сделки: стоп действует только до конца дня.",
      better: "На этой истории правила сберегли бы больше, чем отняли.",
      worse: "На этой истории правила отняли бы больше, чем сберегли: после стопа были и прибыльные сделки.",
      same: "На этой истории правила ничего не изменили бы в итоге.",
      few: function (n) { return "Пропущенных сделок всего " + n + ". Меньше 30 — это может быть случайность, а не закономерность."; },
      blind: function (n) { return "Сделок с неизвестным риском: " + n + ". Дневной лимит в R их не видит, для них работает только счёт убытков подряд."; },
      mixed: "Здесь вместе сделки с разных счетов. Выбери один в фильтре «Счёт».",
      stopDays: "Дни, когда правило сработало", lastDays: function (n) { return "последние 10 из " + n; },
      day: "День", skipped: "Пропущено", effect: "Правило", kept: "уберегло", lost: "отрезало прибыль",
      note: "Прошлое не обещает будущего: на других сделках итог может быть обратным. Расчёт не знает, как ты торговал бы после паузы. Стоп-правило нужно, чтобы один плохой день не съел счёт, а не ради прибавки к результату."
    },
    en: {
      week: "Week", month: "Month", kind: "Report type", period: "Period",
      title: { week: "Automatic weekly report", month: "Monthly report" },
      previous: { week: "Previous week", month: "Previous month" },
      empty: "There are no trades for a report yet.",
      trades: "Trades", pnl: "P&L", totalR: "Total R", winners: "Winners",
      streak: "Losses in a row, maximum", rules: "By the rules", change: "Change",
      best: "Best strategy", worst: "Weakest strategy",
      ruleCost: "Rule violation cost", emotion: "Weak emotion", focus: "Next task",
      export: "Download Markdown", print: "Print",
      focusRules: "Take only trades that pass the checklist.",
      focusRisk: "Reduce risk and stop when the daily limit is reached.",
      focusEmotion: "Pause for at least 15 minutes after a strong emotion.",
      focusKeep: "Keep the rules unchanged and collect 5 more trades with the same process.",
      noRisk: function (n) { return "Trades with unknown risk: " + n + ". They are not in the R total."; },
      noMoney: function (n) { return "Trades with no amount: " + n + ". They are not in the P&L."; },
      curve: "Cumulative result by month",
      curveSoon: "The monthly curve will appear once the journal has trades from at least two months.",
      curveNote: "Each dot is a month end: green if the month closed in profit, red if at a loss. Months without trades are skipped.",
      numbers: "Numbers by month", result: "Result", total: "Cumulative",
      stopTitle: "🛑 How much your stop rules would have saved",
      stopIntro: "The journal replays your trades and skips the ones opened after the \"enough for today\" signal. Trading resumes the next day. Of the filters only \"Account\" counts: the rule looks at every trade of the day, not at one pair.",
      losses: "Stop after this many losses in a row", limit: "Daily loss limit, R",
      hint: "A losing streak carries over to the next day: two yesterday and one today make three. An empty field turns the rule off. Your own limits from the Pre-trade Desk are filled in automatically.",
      was: "As it was", would: "With the rules", diff: "Difference",
      saved: "Losing trades skipped", cut: "Winning trades skipped",
      off: "Turn on at least one rule.",
      never: "These rules would never have fired. That happens with one or two trades a day: the stop only lasts until the end of the day.",
      better: "On this history the rules would have saved more than they took away.",
      worse: "On this history the rules would have taken away more than they saved: there were winning trades after the stop too.",
      same: "On this history the rules would not have changed the total.",
      few: function (n) { return "Trades skipped: " + n + ". Fewer than 30 can be chance, not a pattern."; },
      blind: function (n) { return "Trades with unknown risk: " + n + ". The daily limit in R cannot see them; only the count of losses in a row works for them."; },
      mixed: "Trades from different accounts are counted together here. Pick one in the \"Account\" filter.",
      stopDays: "Days when the rule fired", lastDays: function (n) { return "last 10 of " + n; },
      day: "Day", skipped: "Skipped", effect: "Rule", kept: "saved you", lost: "cut a profit",
      note: "The past does not promise the future: on other trades the outcome can be the opposite. The calculation does not know how you would have traded after the break. A stop rule is there so that one bad day does not eat the account, not to add to the result."
    },
    uz: {
      week: "Hafta", month: "Oy", kind: "Hisobot turi", period: "Davr",
      title: { week: "Avtomatik haftalik hisobot", month: "Oylik hisobot" },
      previous: { week: "Oldingi hafta", month: "Oldingi oy" },
      empty: "Hisobot uchun hozircha savdo yo'q.",
      trades: "Savdolar", pnl: "P&L", totalR: "Jami R", winners: "Foydali",
      streak: "Ketma-ket zararlar, eng ko'pi", rules: "Qoida bo'yicha", change: "O'zgarish",
      best: "Eng yaxshi strategiya", worst: "Eng zaif strategiya",
      ruleCost: "Qoida buzilishi narxi", emotion: "Zaif hissiyot", focus: "Keyingi vazifa",
      export: "Markdown yuklash", print: "Chop etish",
      focusRules: "Faqat checklistdan o'tgan savdolarni olish.",
      focusRisk: "Riskni kamaytirish va kunlik limitga yetganda to'xtash.",
      focusEmotion: "Kuchli hissiyotdan keyin kamida 15 daqiqa tanaffus qilish.",
      focusKeep: "Qoidalarni o'zgartirmasdan shu jarayonda yana 5 savdo yig'ish.",
      noRisk: function (n) { return "Riski noma'lum savdolar: " + n + ". Ular R dagi yakunga kirmadi."; },
      noMoney: function (n) { return "Summasi yo'q savdolar: " + n + ". Ular P&L ga kirmadi."; },
      curve: "Oylar bo'yicha yig'ilgan natija",
      curveSoon: "Jurnalda kamida ikki oylik savdo bo'lgach, oylar bo'yicha chiziq shu yerda chiqadi.",
      curveNote: "Nuqta — oy oxiri: oy foyda bilan yopilsa yashil, zarar bilan yopilsa qizil. Savdosiz oylar tashlab o'tilgan.",
      numbers: "Oylar bo'yicha raqamlar", result: "Natija", total: "Yig'ilgan",
      stopTitle: "🛑 Stop-qoidalaringiz qancha asrab qolardi",
      stopIntro: "Jurnal savdolaringizni boshidan ko'rib chiqadi va «bugunga yetarli» signalidan keyin ochilganlarini o'tkazib yuboradi. Ertasiga savdo davom etadi. Filtrlardan faqat «Hisob» inobatga olinadi: qoida bitta juftlikka emas, kunning barcha savdolariga qaraydi.",
      losses: "Ketma-ket shuncha zarardan keyin to'xtash", limit: "Kunlik zarar limiti, R",
      hint: "Zararlar ketma-ketligi ertasi kunga o'tadi: kecha ikkita va bugun bitta — jami uchta. Bo'sh maydon qoidani o'chiradi. «Savdodan oldingi ekran»dagi limitlaringiz bu yerga o'zi qo'yiladi.",
      was: "Aslida", would: "Qoidalar bilan", diff: "Farq",
      saved: "O'tkazib yuborilgan zararli", cut: "O'tkazib yuborilgan foydali",
      off: "Kamida bitta qoidani yoqing.",
      never: "Bu qoidalar biror marta ham ishlamasdi. Kuniga bir-ikki savdo qilinsa shunday bo'ladi: to'xtash faqat kun oxirigacha amal qiladi.",
      better: "Bu tarixda qoidalar olib qo'yganidan ko'prog'ini asrab qolardi.",
      worse: "Bu tarixda qoidalar asrab qolganidan ko'prog'ini olib qo'yardi: to'xtashdan keyin foydali savdolar ham bo'lgan.",
      same: "Bu tarixda qoidalar yakuniy natijani o'zgartirmasdi.",
      few: function (n) { return "O'tkazib yuborilgan savdolar bor-yo'g'i " + n + " ta. 30 tadan kam bo'lsa, bu qonuniyat emas, tasodif bo'lishi mumkin."; },
      blind: function (n) { return "Riski noma'lum savdolar: " + n + ". R dagi kunlik limit ularni ko'rmaydi, ular uchun faqat ketma-ket zararlar sanog'i ishlaydi."; },
      mixed: "Bu yerda turli hisoblardagi savdolar birga hisoblangan. «Hisob» filtrida bittasini tanlang.",
      stopDays: "Qoida ishlagan kunlar", lastDays: function (n) { return n + " tadan oxirgi 10 tasi"; },
      day: "Kun", skipped: "O'tkazildi", effect: "Qoida", kept: "asrab qoldi", lost: "foydani kesdi",
      note: "O'tmish kelajakni va'da qilmaydi: boshqa savdolarda natija teskari chiqishi mumkin. Hisob-kitob tanaffusdan keyin qanday savdo qilishingizni bilmaydi. Stop-qoida natijani oshirish uchun emas, bitta yomon kun hisobingizni yeb qo'ymasligi uchun kerak."
    }
  });

  // ── Стоп-правила: расчёт ───────────────────────────────────────────────
  function num(value) {
    var result = Number(value);
    return isFinite(result) ? result : 0;
  }

  // Время закрытия неизвестно — считаем, что сделка закрылась до открытия следующей.
  function moments(row) {
    var time = String(row.time || "").match(/^(\d{1,2}):(\d{2})/);
    var opened = row.opened || row.date + (time ? " " + ("0" + time[1]).slice(-2) + ":" + time[2] : "");
    var closed = String(row.close_time || "").replace(/\./g, "-").replace("T", " ").slice(0, 16);
    var known = /^\d{4}-\d{2}-\d{2}( \d{2}:\d{2})?$/.test(closed) && closed > opened;
    return { opened: opened, closed: known ? closed : opened, row: row };
  }

  function by(key) {
    return function (a, b) { return a[key] < b[key] ? -1 : a[key] > b[key] ? 1 : 0; };
  }

  // rows — закрытые сделки с верной датой; пустое правило выключено.
  function replayStopRules(rows, maxLosses, dailyLimit) {
    maxLosses = maxLosses || Infinity;
    dailyLimit = Math.abs(dailyLimit || Infinity);
    var streak = 0, streakDay = "", daily = {}, held = [], days = [];
    var avoided = { trades: 0, r: 0, pnl: 0 }, missed = { trades: 0, r: 0, pnl: 0 };
    rows.map(moments).sort(by("opened")).forEach(function (trade) {
      // К моменту открытия известны только уже закрытые сделки.
      held.sort(by("closed"));
      while (held.length && held[0].closed <= trade.opened) {
        var done = held.shift(), closedDay = done.closed.slice(0, 10);
        daily[closedDay] = (daily[closedDay] || 0) + num(done.row.r);
        if (done.row.outcome === "loss") { streak++; streakDay = closedDay; }
        else if (done.row.outcome === "win") streak = 0;
      }
      var day = trade.opened.slice(0, 10), row = trade.row;
      if (streak >= maxLosses && day > streakDay) streak = 0;
      if (streak < maxLosses && (daily[day] || 0) > -dailyLimit) { held.push(trade); return; }

      var last = days[days.length - 1];
      if (!last || last.date !== day) days.push(last = { date: day, trades: 0, r: 0, pnl: 0 });
      last.trades++;
      if (row.outcome === "loss") avoided.trades++;
      if (row.outcome === "win") missed.trades++;
      ["r", "pnl"].forEach(function (key) {
        var value = num(row[key]);
        last[key] += value;
        avoided[key] += Math.max(0, -value);
        missed[key] += Math.max(0, value);
      });
    });
    return { days: days, avoided: avoided, missed: missed };
  }

  window.__fxStopRules = replayStopRules;
  if (!J) return; // в тестовой песочнице журнала нет, нужен только расчёт

  function settings() {
    try { return JSON.parse(localStorage.getItem("forex_tool_settings_v1") || "{}") || {}; } catch (e) { return {}; }
  }

  function signed(text, value) { return (value > 0 ? "+" : "") + text; }
  function inR(value) { return signed(value.toFixed(2) + "R", value); }

  function count(rows, test) { return rows.filter(test).length; }
  function noRisk(row) { return row.rValid === false; }
  function noMoney(row) { return row.pnl === null; }

  // R или деньги: в чём больше сделок с известным итогом. Поровну — в R.
  function unit(rows) {
    var risk = count(rows, noRisk), money = count(rows, noMoney);
    return risk > money
      ? { key: "pnl", note: money ? T.noMoney(money) : "", text: function (value) { return signed(F.money(value), value); } }
      : { key: "r", note: risk ? T.noRisk(risk) : "", text: inR };
  }

  function sum(rows, key) {
    return rows.reduce(function (total, row) { return total + num(row[key]); }, 0);
  }

  function table(head, rows) {
    return '<div class="journal-tax-scroll"><table class="journal-tax-table"><thead><tr>' + head.map(function (label) {
      return '<th scope="col">' + label + "</th>";
    }).join("") + "</tr></thead><tbody>" + rows.map(function (cells) {
      return "<tr>" + cells.map(function (cell, index) {
        return index ? "<td>" + esc(cell) + "</td>" : '<th scope="row">' + esc(cell) + "</th>";
      }).join("") + "</tr>";
    }).join("") + "</tbody></table></div>";
  }

  function stats(items) {
    return '<div class="journal-weekly__metrics">' + items.map(function (item) {
      return J.stat(item[0], item[1]);
    }).join("") + "</div>";
  }

  // ── Отчёт за неделю или месяц ──────────────────────────────────────────
  var kind = "week", picked = "", markdown = "";

  function shift(day, days) {
    var date = new Date(day + "T12:00:00");
    date.setDate(date.getDate() + days);
    return J.isoDate(date);
  }

  // Ключ периода: «2026-05» или понедельник недели.
  function periodOf(day) {
    return kind === "month" ? day.slice(0, 7) : shift(day, -((new Date(day + "T12:00:00").getDay() + 6) % 7));
  }

  function previousOf(period) {
    return kind === "month" ? shift(period + "-01", -1).slice(0, 7) : shift(period, -7);
  }

  function periodLabel(period) {
    return kind === "month" ? period : period + " — " + shift(period, 6);
  }

  function extreme(rows, key, best) {
    var groups = J.groups(rows, key).filter(function (group) { return group.label !== J.unknown; });
    groups.sort(function (a, b) { return a.metrics.totalR - b.metrics.totalR; });
    // Одна группа не может быть и лучшей, и слабейшей.
    return groups[best ? groups.length - 1 : groups.length > 1 ? 0 : -1];
  }

  function nextTask(rows, m) {
    if (m.discipline !== null && m.discipline < 95) return T.focusRules;
    var tense = rows.filter(function (row) {
      return ["anxious", "frustrated", "fomo", "angry"].indexOf(String(row.emotion).toLowerCase()) >= 0;
    });
    if (tense.length && J.metrics(tense).totalR < 0) return T.focusEmotion;
    return m.totalR < 0 || m.pnl < 0 ? T.focusRisk : T.focusKeep;
  }

  function curve(rows) {
    var u = unit(rows), months = {}, total = 0;
    rows.forEach(function (row) {
      var month = row.date.slice(0, 7);
      (months[month] = months[month] || []).push(row);
    });
    var points = Object.keys(months).sort().map(function (month) {
      var value = sum(months[month], u.key);
      total += value;
      return { month: month, trades: months[month].length, value: value, total: total };
    });
    if (points.length < 2) return "<p>" + T.curveSoon + "</p>";

    var totals = points.map(function (point) { return point.total; }).concat(0);
    var top = Math.max.apply(null, totals), span = top - Math.min.apply(null, totals) || 1;
    var x = function (index) { return (8 + index * 304 / points.length).toFixed(1); };
    var y = function (value) { return (8 + (top - value) * 104 / span).toFixed(1); };
    var line = points.map(function (point, index) { return x(index + 1) + "," + y(point.total); });
    return "<h4>" + T.curve + '</h4><svg class="journal-curve" viewBox="0 0 320 120" role="img" aria-label="' +
      esc(T.curve + ": " + points[0].month + " — " + points[points.length - 1].month + ", " + u.text(total)) + '">' +
      '<line x1="8" x2="312" y1="' + y(0) + '" y2="' + y(0) + '"/>' +
      '<polyline points="' + x(0) + "," + y(0) + " " + line.join(" ") + '"/>' +
      points.map(function (point, index) {
        return '<circle class="' + (point.value < 0 ? "is-minus" : "is-plus") + '" cx="' + x(index + 1) + '" cy="' +
          y(point.total) + '" r="' + (point.month === picked ? 5 : 3) + '"/>';
      }).join("") + '</svg><div class="journal-curve__ends"><span>' + points[0].month + "</span><span>" +
      points[points.length - 1].month + ": " + esc(u.text(total)) + "</span></div>" +
      '<p class="journal-tax-note">' + T.curveNote + " " + u.note + "</p><details><summary>" + T.numbers + "</summary>" +
      table([T.month, T.trades, T.result, T.total], points.reverse().map(function (point) {
        return [point.month, point.trades, u.text(point.value), u.text(point.total)];
      })) + "</details>";
  }

  function drawReport() {
    var rows = J.rows().filter(function (row) { return J.validDate(row.date); });
    var periods = {};
    rows.forEach(function (row) { periods[periodOf(row.date)] = true; });
    var keys = Object.keys(periods).sort().reverse();
    if (!periods[picked]) picked = keys[0] || "";

    report.querySelector("h3").textContent = T.title[kind];
    report.querySelector(".journal-actions").style.display = keys.length ? "" : "none";
    report.querySelectorAll("button[data-kind]").forEach(function (button) {
      var active = button.dataset.kind === kind;
      button.setAttribute("aria-pressed", String(active));
      button.classList.toggle("secondary", !active);
    });
    var select = report.querySelector("select");
    select.innerHTML = keys.map(function (key) {
      return '<option value="' + esc(key) + '">' + esc(periodLabel(key)) + "</option>";
    }).join("");
    select.value = picked;
    var body = report.querySelector("[data-report]");
    if (!keys.length) { body.innerHTML = "<p>" + T.empty + "</p>"; markdown = ""; return; }

    var of = function (period) {
      return rows.filter(function (row) { return periodOf(row.date) === period; });
    };
    var current = of(picked), previous = of(previousOf(picked));
    var m = J.metrics(current), before = J.metrics(previous);
    var known = current.filter(function (row) { return !noRisk(row); });
    var comparable = known.length && !previous.every(noRisk);
    var violations = known.filter(function (row) { return row.rules === "no"; });
    var emotion = extreme(known, "emotion");
    if (emotion) emotion.label = J.emotionLabel(emotion.label);
    var rate = Number((settings().tradeDesk || {}).usdUzs) || 12500;
    var groupText = function (group) {
      return group ? group.label + " (" + group.metrics.totalR.toFixed(2) + "R)" : "—";
    };
    var decisive = current.some(function (row) { return row.outcome === "win" || row.outcome === "loss"; });
    var withoutMoney = count(current, noMoney);
    var figures = [
      [T.trades, m.trades],
      [T.pnl, withoutMoney === current.length ? "—"
        : F.money(m.pnl) + " / " + Math.round(m.pnl * rate).toLocaleString(F.numLocale) + " UZS"],
      [T.totalR, known.length ? m.totalR.toFixed(2) + "R" : "—"],
      [T.winners, decisive ? F.pct(m.winRate, 1) : "—"],
      [T.streak, m.worstStreak],
      [T.rules, m.discipline === null ? "—" : F.pct(m.discipline, 1)],
      [T.previous[kind], previous.every(noRisk) ? "—" : before.totalR.toFixed(2) + "R"],
      [T.change, comparable ? inR(m.totalR - before.totalR) : "—"]
    ];
    var findings = [
      [T.best, groupText(extreme(known, "setup", true))],
      [T.worst, groupText(extreme(known, "setup"))],
      [T.ruleCost, violations.length ? J.metrics(violations).totalR.toFixed(2) + "R" : "—"],
      [T.emotion, groupText(emotion)]
    ];
    var notes = [];
    if (known.length < current.length) notes.push(T.noRisk(current.length - known.length));
    if (withoutMoney) notes.push(T.noMoney(withoutMoney));
    var task = nextTask(current, m);

    body.innerHTML = "<p><strong>" + T.period + ":</strong> " + esc(periodLabel(picked)) + "</p>" + stats(figures) +
      notes.map(function (note) { return "<p>" + note + "</p>"; }).join("") +
      '<div class="journal-weekly__findings">' + findings.map(function (item) {
        return "<p><strong>" + item[0] + ":</strong> " + esc(item[1]) + "</p>";
      }).join("") + '<p class="journal-weekly__focus"><strong>' + T.focus + ":</strong> " + task + "</p></div>" +
      (kind === "month" ? curve(rows) : "") +
      '<div class="journal-actions"><button class="journal-button secondary" type="button" data-weekly="markdown">' + T.export + "</button>" +
      '<button class="journal-button secondary" type="button" data-weekly="print">' + T.print + "</button></div>";
    markdown = ["# " + T.title[kind], "", "- " + T.period + ": " + periodLabel(picked)]
      .concat(figures.concat(findings).map(function (item) { return "- " + item[0] + ": " + item[1]; }))
      .concat(notes.length ? [""].concat(notes) : [], ["", "## " + T.focus, "", task, ""]).join("\n");
  }

  var training = document.getElementById("journal-training-queue");
  var report = document.createElement("section");
  report.id = "journal-weekly-report";
  report.className = "journal-weekly-report";
  report.innerHTML = '<h3></h3><div class="journal-actions"><span role="group" aria-label="' + T.kind + '">' +
    ["week", "month"].map(function (key) {
      return '<button class="journal-button" type="button" data-kind="' + key + '">' + T[key] + "</button>";
    }).join(" ") + "</span><label>" + T.period + " <select></select></label></div><div data-report></div>";
  training.parentNode.insertBefore(report, training);

  report.addEventListener("click", function (event) {
    var button = event.target.closest("button");
    if (!button) return;
    if (button.dataset.kind) {
      kind = button.dataset.kind;
      picked = "";
      drawReport();
    } else if (button.dataset.weekly === "markdown" && markdown) {
      J.download("forex-" + kind + "ly-report.md", markdown, "text/markdown;charset=utf-8");
      if (window.fxTrack) window.fxTrack("weekly_report_exported", { once: false });
    } else if (button.dataset.weekly === "print") {
      document.body.classList.add("journal-print-weekly");
      window.print();
      window.setTimeout(function () { document.body.classList.remove("journal-print-weekly"); }, 500);
    }
  });
  report.addEventListener("change", function (event) {
    picked = event.target.value;
    drawReport();
  });

  // ── Стоп-правила: блок ─────────────────────────────────────────────────
  var budget = settings().riskBudget || {};
  var rules = document.createElement("details");
  rules.id = "journal-stop-rules";
  rules.className = "journal-manual";
  rules.innerHTML = "<summary>" + T.stopTitle + "</summary><p>" + T.stopIntro + '</p><div class="journal-review-grid">' +
    "<label><span>" + T.losses + '</span><input name="losses" type="number" inputmode="numeric" min="1" step="1" value="' +
    (Math.floor(num(budget.streak)) || 3) + '"></label>' +
    "<label><span>" + T.limit + '</span><input name="limit" type="number" inputmode="decimal" min="0.1" step="0.1" value="' +
    (num(budget.daily) || 2) + '"></label></div><p class="journal-tax-note">' + T.hint + "</p><div data-rules></div>";
  training.parentNode.insertBefore(rules, training);

  function drawRules() {
    var account = document.getElementById("journal-account").value;
    var rows = J.all().filter(function (row) {
      return row.outcome !== "open" && J.validDate(row.date) && (!account || (row.account || "none") === account);
    });
    var losses = Math.floor(Math.abs(num(rules.querySelector('[name="losses"]').value)));
    var limit = Math.abs(num(rules.querySelector('[name="limit"]').value));
    var body = rules.querySelector("[data-rules]");
    if (!rows.length || !(losses || limit)) {
      body.innerHTML = "<p>" + (rows.length ? T.off : T.empty) + "</p>";
      return;
    }

    var result = replayStopRules(rows, losses, limit);
    var u = unit(rows), blind = count(rows, noRisk), days = result.days;
    var skipped = sum(days, "trades"), change = result.avoided[u.key] - result.missed[u.key];
    // Копейки округления — ещё не «сберегли» и не «отняли».
    var verdict = Math.abs(change) < 0.005 ? T.same : change > 0 ? T.better : T.worse;
    var was = sum(rows, u.key);
    var part = function (side) { return side.trades + " · " + u.text(side[u.key]).replace("+", ""); };
    var notes = [];
    if (skipped && skipped < 30) notes.push(T.few(skipped));
    if (limit && blind) notes.push(T.blind(blind));
    if (u.note) notes.push(u.note);
    if (rows.some(function (row) { return (row.account || "") !== (rows[0].account || ""); })) notes.push(T.mixed);
    notes.push(T.note);

    body.innerHTML = (skipped ? stats([
      [T.was, u.text(was)], [T.would, u.text(was + change)], [T.diff, u.text(change)],
      [T.saved, part(result.avoided)], [T.cut, part(result.missed)]
    ]) : "") + "<p><strong>" + (skipped ? verdict : T.never) + "</strong></p>" +
      notes.map(function (note) { return "<p>" + note + "</p>"; }).join("") +
      (skipped ? "<h4>" + T.stopDays + (days.length > 10 ? " (" + T.lastDays(days.length) + ")" : "") + "</h4>" +
        table([T.day, T.skipped, T.result, T.effect], days.slice(-10).reverse().map(function (day) {
          var value = day[u.key];
          return [day.date, day.trades, u.text(value), value < 0 ? T.kept : value > 0 ? T.lost : "—"];
        })) : "");
  }

  rules.addEventListener("input", drawRules);

  // journal.js зовёт после каждой отрисовки; первая прошла до загрузки этого файла.
  window.FXJournalReport = function () {
    drawReport();
    drawRules();
  };
  window.FXJournalReport();
})();
