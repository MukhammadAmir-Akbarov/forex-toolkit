/*
 * Демо и реальный счёт рядом: сделок, процент прибыльных, средний R, доля
 * сделок по правилам. Расчёт — зеркало compare_accounts() из
 * forex_toolkit/habits.py, равенство держит tests/test_widget_logic.py.
 *
 * На странице журнала таблицу обновляет journal.js, на странице «Демо и реал»
 * цифры берутся из сводки, которую журнал сохранил в этом браузере.
 */
(function () {
  var root = document.getElementById("account-compare");
  if (!root) return;

  var F = window.FXW;
  var MIN_TRADES = 30;
  var T = F.pick({
    ru: {
      title: "Демо и реальный счёт рядом",
      demo: "Демо", real: "Реальный",
      trades: "Сделок", winRate: "Прибыльных", avgR: "Средний R", rules: "По правилам",
      of: function (n) { return "отмечено: " + n; },
      ofR: function (n) { return "риск известен: " + n; },
      unassigned: function (n) { return "Сделок без отметки счёта: " + n + ". Они не вошли ни в один столбец."; },
      small: "В столбце меньше 30 сделок. Это первые наблюдения, а не вывод: рано решать, что реальный счёт даётся хуже или лучше.",
      noise: function (n) { return "При таком числе сделок процент прибыльных может разойтись на величину до " + n + " пунктов просто случайно."; },
      empty: "Здесь появятся твои цифры, когда у сделок в журнале будет отмечен счёт: демо или реальный.",
      journal: "Открыть веб-журнал", why: "Почему на реальном счёте бывает хуже"
    },
    en: {
      title: "Demo and live account side by side",
      demo: "Demo", real: "Live",
      trades: "Trades", winRate: "Winners", avgR: "Average R", rules: "By the rules",
      of: function (n) { return "marked: " + n; },
      ofR: function (n) { return "risk known: " + n; },
      unassigned: function (n) { return "Trades with no account set: " + n + ". They are in neither column."; },
      small: "A column has fewer than 30 trades. These are first observations, not a conclusion: too early to decide that live goes worse or better.",
      noise: function (n) { return "With this many trades the share of winners can differ by up to " + n + " points by pure chance."; },
      empty: "Your numbers will appear here once the trades in your journal have an account set: demo or live.",
      journal: "Open the web journal", why: "Why live results can be worse"
    },
    uz: {
      title: "Demo va real hisob yonma-yon",
      demo: "Demo", real: "Real",
      trades: "Savdolar", winRate: "Foydali", avgR: "O'rtacha R", rules: "Qoida bo'yicha",
      of: function (n) { return "belgilangan: " + n; },
      ofR: function (n) { return "riski ma'lum: " + n; },
      unassigned: function (n) { return "Hisobi belgilanmagan savdolar: " + n + ". Ular hech bir ustunga kirmadi."; },
      small: "Ustunda 30 tadan kam savdo bor. Bu birinchi kuzatuv, xulosa emas: real hisobda yomonroq yoki yaxshiroq deyishga hali erta.",
      noise: function (n) { return "Shuncha savdoda foydali savdolar foizi shunchaki tasodifan " + n + " punktgacha farq qilishi mumkin."; },
      empty: "Jurnaldagi savdolarda hisob (demo yoki real) belgilangach, raqamlaringiz shu yerda chiqadi.",
      journal: "Veb-jurnalni ochish", why: "Nega real hisobda yomonroq bo'ladi"
    }
  });

  function column(rows) {
    var count = function (test) { return rows.filter(test).length; };
    var wins = count(function (row) { return row.outcome === "win"; });
    var decisive = wins + count(function (row) { return row.outcome === "loss"; });
    var withR = rows.filter(function (row) { return row.rValid !== false; });
    var known = count(function (row) { return Boolean(row.rules); });
    return {
      trades: rows.length,
      decisive: decisive,
      win_rate: decisive ? wins / decisive * 100 : null,
      avg_r: withR.length
        ? withR.reduce(function (sum, row) { return sum + row.r; }, 0) / withR.length : null,
      r_trades: withR.length,
      rules_share: known
        ? count(function (row) { return row.rules === "yes"; }) / known * 100 : null,
      rules_trades: known
    };
  }

  function compare(rows) {
    var closed = rows.filter(function (row) { return row.outcome !== "open"; });
    var of = function (account) {
      return column(closed.filter(function (row) { return row.account === account; }));
    };
    var demo = of("demo"), real = of("real");
    return {
      demo: demo,
      real: real,
      unassigned: closed.length - demo.trades - real.trades,
      // 95%-й разброс разницы двух долей, худший случай — доля 50%.
      noise: demo.decisive && real.decisive
        ? Math.min(100, 98 * Math.sqrt(1 / demo.decisive + 1 / real.decisive)) : null,
      small: Math.min(demo.trades, real.trades) < MIN_TRADES
    };
  }

  // Сводка могла приехать из чужой резервной копии: в разметку идут только числа.
  function num(value, digits, suffix) {
    return typeof value === "number" && isFinite(value) ? value.toFixed(digits) + suffix : "—";
  }

  function draw(data) {
    var onJournal = Boolean(document.getElementById("journal-widget"));
    var demo = data && data.demo || {}, real = data && data.real || {};
    var link = '<p><a href="' +
      (onJournal ? "../demo-vs-real-comparison/" : "../web-journal/") + '">' +
      (onJournal ? T.why : T.journal) + "</a></p>";
    root.className = "journal-tax-summary";
    if (!(demo.trades > 0 || real.trades > 0)) {
      root.innerHTML = "<h3>" + T.title + "</h3><p>" + T.empty + "</p>" + link;
      return;
    }
    var row = function (label, cell) {
      return '<tr><th scope="row">' + label + "</th><td>" + cell(demo) + "</td><td>" + cell(real) + "</td></tr>";
    };
    root.innerHTML = "<h3>" + T.title + "</h3>" +
      '<div class="journal-tax-scroll"><table class="journal-tax-table"><thead><tr><th></th>' +
      '<th scope="col">' + T.demo + '</th><th scope="col">' + T.real + "</th></tr></thead><tbody>" +
      row(T.trades, function (c) { return num(c.trades, 0, ""); }) +
      row(T.winRate, function (c) { return num(c.win_rate, 1, "%"); }) +
      row(T.avgR, function (c) {
        return num(c.avg_r, 2, "R") + "<br><small>" + T.ofR(num(c.r_trades, 0, "")) + "</small>";
      }) +
      row(T.rules, function (c) {
        return num(c.rules_share, 1, "%") + "<br><small>" + T.of(num(c.rules_trades, 0, "")) + "</small>";
      }) +
      "</tbody></table></div>" +
      (data.small ? "<p><strong>" + T.small + "</strong></p>" : "") +
      (data.noise > 0 ? "<p>" + T.noise(num(data.noise, 0, "")) + "</p>" : "") +
      (data.unassigned > 0 ? "<p>" + T.unassigned(num(data.unassigned, 0, "")) + "</p>" : "") +
      link;
  }

  window.__fxCompareAccounts = compare;
  window.FXAccountCompare = function (rows) { draw(compare(rows)); };

  var summary = null;
  try { summary = JSON.parse(localStorage.getItem("forex_journal_summary") || "null"); } catch (e) {}
  draw(summary && summary.accounts);
})();
