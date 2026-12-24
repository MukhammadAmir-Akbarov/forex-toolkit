/*
 * Калькулятор размера позиции — общая логика для всех локалей.
 * compute() идентичен tools/position_calculator.py:
 *   lots = (balance * risk% / 100) / (stopPips * pipValue), округление вниз до 0.01.
 * pip value: статичная таблица либо live-курс (api.frankfurter.app / ECB).
 * Строки локализованы через таблицу T; математика и id-шники — единые.
 */
(function () {
  if (!document.getElementById("pc-calc-btn")) return;
  var F = window.FXW;
  // I21: риск в родной валюте отрезвляет сильнее лекций. Суффикс по локали.
  var SOUM = { ru: " сум", en: " so'm", uz: " so'm" }[F.lang] || " сум";

  var T = F.pick({
    ru: {
      errBalance: "Депозит должен быть больше 0.",
      errRisk: "Риск должен быть в диапазоне 0 < x ≤ 10%.",
      errStop: "Стоп-лосс должен быть больше 0 пипсов.",
      srcTable: "таблица",
      srcConstant: "константа",
      loading: "Загрузка курса…",
      liveFail: "⚠️ Не удалось получить актуальный курс — использую табличное значение.",
      pips: " пипсов",
      pipUnit: "/пипс",
      lot: " лот",
      move: function (m) { return " = " + m + " хода цены"; },
      riskHigh: function (p) {
        return "⛔ Риск " + p + " депозита — это очень много. По статистике, такие риски приводят к обнулению счёта в течение месяца.";
      },
      riskMed: function (p) {
        return "⚠️ Риск " + p + " депозита — выше рекомендованного для новичка (≤ 2%). Подумай о меньшем риске или большем стопе.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Для твоего риска нужно меньше 0.01 лота, а это минимум брокера. С 0.01 лота ты рискуешь " + actual + " вместо " + planned + ". Лучше пропустить сделку или найти вход с более близким стопом.";
      },
    },
    en: {
      errBalance: "Balance must be greater than 0.",
      errRisk: "Risk must be in 0 < x ≤ 10%.",
      errStop: "Stop-loss must be greater than 0 pips.",
      srcTable: "static table",
      srcConstant: "constant",
      loading: "Loading rate…",
      liveFail: "⚠️ Could not fetch live rate — using static table value.",
      pips: " pips",
      pipUnit: "/pip",
      lot: " lot",
      move: function (m) { return " = a " + m + " price move"; },
      riskHigh: function (p) {
        return "⛔ Risk of " + p + " is very high. Statistically this leads to account blowups within a month.";
      },
      riskMed: function (p) {
        return "⚠️ Risk of " + p + " is above the beginner-recommended ≤ 2%. Consider smaller risk or wider stop.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Your risk needs less than 0.01 lot, which is the broker minimum. With 0.01 lot you risk " + actual + " instead of " + planned + ". Better skip the trade or find an entry with a closer stop.";
      },
    },
    uz: {
      errBalance: "Balans 0 dan katta bo'lishi kerak.",
      errRisk: "Xavf 0 < x ≤ 10% oraliqda bo'lishi kerak.",
      errStop: "Stop-loss 0 dan katta pips bo'lishi kerak.",
      srcTable: "jadval",
      srcConstant: "doimiy",
      loading: "Kurs yuklanmoqda…",
      liveFail: "⚠️ Jonli kursni olib bo'lmadi — jadval qiymatidan foydalanildi.",
      pips: " pips",
      pipUnit: "/pip",
      lot: " lot",
      move: function (m) { return " = narxning " + m + " ga harakati"; },
      riskHigh: function (p) {
        return "⛔ " + p + " xavf — juda yuqori. Statistikaga ko'ra, bunday xavflar bir oy ichida hisobni nolga keltiradi.";
      },
      riskMed: function (p) {
        return "⚠️ " + p + " xavf yangi boshlovchi uchun tavsiya etilgan ≤ 2% dan yuqori. Kichikroq xavf yoki kengroq stop haqida o'ylab ko'ring.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Sizning xavfingiz uchun 0.01 lotdan kam kerak, bu esa broker minimumi. 0.01 lot bilan " + planned + " o'rniga " + actual + " xavf ostida bo'ladi. Savdoni o'tkazib yuboring yoki stop yaqinroq bo'lgan kirishni toping.";
      },
    },
  });

  var LIVE_SENSITIVE = new Set(["USDJPY", "USDCHF", "USDCAD", "EURJPY", "GBPJPY", "EURGBP"]);

  async function fetchRate(pair) {
    var base = pair.slice(0, 3);
    var quote = pair.slice(3, 6);
    try {
      var r = await fetch("https://api.frankfurter.app/latest?from=" + base + "&to=" + quote);
      if (!r.ok) return null;
      var d = await r.json();
      return d.rates && d.rates[quote] ? d.rates[quote] : null;
    } catch (e) {
      return null;
    }
  }

  async function livePipValue(pair) {
    var base = pair.slice(0, 3);
    var quote = pair.slice(3, 6);
    var pipSize = F.pip.size(pair);
    var lot = F.pip.lotUnits(pair);

    if (quote === "USD") {
      return { value: pipSize * lot, source: T.srcConstant };
    }
    if (base === "USD") {
      var rate = await fetchRate(pair);
      if (!rate) return null;
      return { value: (pipSize * lot) / rate, source: "ECB: 1 USD = " + rate.toFixed(4) + " " + quote };
    }
    var pipValueQuote = pipSize * lot;
    var quoteToUsd = await fetchRate(quote + "USD");
    if (!quoteToUsd) {
      var usdToQuote = await fetchRate("USD" + quote);
      if (!usdToQuote) return null;
      return { value: pipValueQuote / usdToQuote, source: "ECB: USD/" + quote + " = " + usdToQuote.toFixed(4) };
    }
    return { value: pipValueQuote * quoteToUsd, source: "ECB: " + quote + "/USD = " + quoteToUsd.toFixed(4) };
  }

  function compute(balance, riskPct, stopPips, pipValue) {
    var riskAmount = (balance * riskPct) / 100;
    var lots = riskAmount / (stopPips * pipValue);
    var lotsRounded = Math.floor(lots * 100 + 1e-9) / 100;
    if (lotsRounded < 0.01) lotsRounded = 0.01;
    var actualRisk = lotsRounded * stopPips * pipValue;
    var actualRiskPct = (actualRisk / balance) * 100;
    return { riskAmount: riskAmount, lots: lots, lotsRounded: lotsRounded, actualRisk: actualRisk, actualRiskPct: actualRiskPct };
  }

  var fmtPct = function (v) { return v.toFixed(2) + "%"; };
  var fmtLots = function (v) { return v.toFixed(4); };
  var fmtLotsR = function (v) { return v.toFixed(2); };

  var runs = 0;

  async function recalc(event) {
    // Курс приходит с задержкой: ответ по прошлой паре не должен затереть новую.
    var run = ++runs;
    var balance = parseFloat(document.getElementById("pc-balance").value);
    var riskPct = parseFloat(document.getElementById("pc-risk").value);
    var stopPips = parseFloat(document.getElementById("pc-stop").value);
    var pair = document.getElementById("pc-pair").value;
    var live = document.getElementById("pc-live").checked;

    var result = document.getElementById("pc-result");
    var warnings = document.getElementById("pc-warnings");
    warnings.innerHTML = "";

    var errors = [];
    if (!(balance > 0)) errors.push(T.errBalance);
    if (!(riskPct > 0 && riskPct <= 10)) errors.push(T.errRisk);
    if (!(stopPips > 0)) errors.push(T.errStop);
    if (errors.length) {
      result.style.display = "block";
      result.className = "danger";
      document.getElementById("pc-headline").textContent = "—";
      warnings.innerHTML = errors
        .map(function (e) {
          return '<div class="pc-warn pc-danger">⛔ ' + e + "</div>";
        })
        .join("");
      return;
    }

    var pipValue = F.pip.usdPerLot(pair);
    var pipSource = T.srcTable;
    if (live && LIVE_SENSITIVE.has(pair)) {
      document.getElementById("pc-headline").textContent = T.loading;
      result.style.display = "block";
      var live_pv = await livePipValue(pair);
      if (run !== runs) return;
      if (live_pv && live_pv.value > 0) {
        pipValue = live_pv.value;
        pipSource = live_pv.source;
      } else {
        warnings.innerHTML += '<div class="pc-warn">' + T.liveFail + "</div>";
      }
    }

    var r = compute(balance, riskPct, stopPips, pipValue);

    document.getElementById("pc-out-balance").textContent = F.money(balance);
    document.getElementById("pc-out-risk-plan").textContent = fmtPct(riskPct) + " = " + F.money(r.riskAmount);
    document.getElementById("pc-out-stop").textContent = stopPips + T.pips +
      (F.pip.isGold(pair) ? T.move(F.money(stopPips * F.pip.size(pair))) : "");
    document.getElementById("pc-out-pair").textContent = pair;
    document.getElementById("pc-out-pip").textContent = F.money(pipValue) + T.pipUnit + " (" + pipSource + ")";
    document.getElementById("pc-out-lots-exact").textContent = fmtLots(r.lots);
    document.getElementById("pc-out-lots-rounded").textContent = fmtLotsR(r.lotsRounded);
    document.getElementById("pc-out-actual").textContent = F.money(r.actualRisk) + " (" + fmtPct(r.actualRiskPct) + ")";

    // I21: показываем реальный риск в сумах, если задан курс USD→UZS.
    var uzs = parseFloat(document.getElementById("pc-uzs").value);
    var uzsRow = document.getElementById("pc-out-uzs-row");
    if (uzs > 0) {
      document.getElementById("pc-out-uzs").textContent =
        "≈ " + F.int(Math.round(r.actualRisk * uzs)) + SOUM;
      uzsRow.style.display = "";
    } else {
      uzsRow.style.display = "none";
    }
    document.getElementById("pc-headline").textContent = fmtLotsR(r.lotsRounded) + T.lot;
    result.style.display = "block";

    var cls = "ok";
    if (r.actualRiskPct > 5) {
      cls = "danger";
      warnings.innerHTML += '<div class="pc-warn pc-danger">' + T.riskHigh(fmtPct(r.actualRiskPct)) + "</div>";
    } else if (r.actualRiskPct > 2) {
      cls = "warn";
      warnings.innerHTML += '<div class="pc-warn">' + T.riskMed(fmtPct(r.actualRiskPct)) + "</div>";
    }
    if (r.lots < 0.01 - 1e-9) {
      cls = cls === "ok" ? "warn" : cls;
      warnings.innerHTML += '<div class="pc-warn">' + T.minLot(F.money(r.actualRisk), F.money(r.riskAmount)) + " " +
        F.pip.depositNote(stopPips, pipValue, riskPct) + "</div>";
    }
    if (F.pip.isGold(pair)) {
      warnings.innerHTML += '<div class="pc-warn pc-info">' + F.pip.goldNote(stopPips, pipValue) + "</div>";
    }
    result.className = cls === "ok" ? "" : cls;
    if (event && event.isTrusted) {
      try {
        var first15 = JSON.parse(localStorage.getItem("forex_first15_v1") || "{}");
        first15.position = true;
        first15.updatedAt = new Date().toISOString();
        localStorage.setItem("forex_first15_v1", JSON.stringify(first15));
      } catch (e) {}
    }
  }

  ["pc-balance", "pc-risk", "pc-stop", "pc-pair", "pc-live", "pc-uzs"].forEach(function (id) {
    var el = document.getElementById(id);
    el.addEventListener("input", recalc);
    el.addEventListener("change", recalc);
  });
  document.getElementById("pc-calc-btn").addEventListener("click", recalc);

  recalc();
})();
