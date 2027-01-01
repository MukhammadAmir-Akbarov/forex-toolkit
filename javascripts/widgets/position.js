/*
 * Калькулятор размера позиции — общая логика для всех локалей.
 * compute() идентичен tools/position_calculator.py:
 *   lots = (balance * risk% / 100) / (stopPips * pipValue), округление вниз до 0.01.
 * Центовый счёт: баланс и цена пипса в 100 раз меньше, формула та же.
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
        return "⚠️ Риск " + p + " депозита — выше рекомендованного для новичка (≤ 1%). Подумай о меньшем риске.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Для твоего риска нужно меньше 0.01 лота, а это минимум брокера. С 0.01 лота ты рискуешь " + actual + " вместо " + planned + ". Лучше пропустить сделку или найти вход с более близким стопом.";
      },
      tryCent: "На центовом счёте лот обычно в 100 раз меньше: выбери его в поле «Тип счёта» и сравни.",
      centBalance: "Депозит (центы, USC)",
      centUsd: function (usd) { return "В долларах это " + usd + "."; },
      centNote: function (lots, standard) {
        return "🪙 " + lots + " — это лот центового счёта. По деньгам он равен " + standard +
          " обычного лота. Расчёт верен, если у брокера пипс EUR/USD на 1 лот центового счёта стоит 10 центов. Сверь это и минимальный лот в условиях счёта.";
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
        return "⚠️ Risk of " + p + " is above the beginner-recommended ≤ 1%. Consider a smaller risk.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Your risk needs less than 0.01 lot, which is the broker minimum. With 0.01 lot you risk " + actual + " instead of " + planned + ". Better skip the trade or find an entry with a closer stop.";
      },
      tryCent: "On a cent account the lot is usually 100 times smaller: pick it under “Account type” and compare.",
      centBalance: "Account balance (cents, USC)",
      centUsd: function (usd) { return "In dollars that is " + usd + "."; },
      centNote: function (lots, standard) {
        return "🪙 " + lots + " is a cent-account lot. In money it equals " + standard +
          " of a standard lot. The result holds if one EUR/USD pip on 1 lot of your broker's cent account is worth 10 cents. Check that and the minimum lot in the account terms.";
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
        return "⚠️ " + p + " xavf yangi boshlovchi uchun tavsiya etilgan ≤ 1% dan yuqori. Kichikroq xavf haqida o'ylab ko'ring.";
      },
      minLot: function (actual, planned) {
        return "⚠️ Sizning xavfingiz uchun 0.01 lotdan kam kerak, bu esa broker minimumi. 0.01 lot bilan " + planned + " o'rniga " + actual + " xavf ostida bo'ladi. Savdoni o'tkazib yuboring yoki stop yaqinroq bo'lgan kirishni toping.";
      },
      tryCent: "Sent hisobida lot odatda 100 baravar kichik: uni «Hisob turi» maydonida tanlab, solishtiring.",
      centBalance: "Hisob balansi (sent, USC)",
      centUsd: function (usd) { return "Dollarda bu " + usd + "."; },
      centNote: function (lots, standard) {
        return "🪙 " + lots + " — bu sent hisobining loti. Pul hisobida u oddiy lotning " + standard +
          " qismiga teng. Brokeringizning sent hisobida 1 lot uchun EUR/USD pipi 10 sent tursa, hisob-kitob to'g'ri. Buni va eng kichik lotni hisob shartlaridan tekshiring.";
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

  // cent — баланс введён в центах, а лот в 100 раз меньше обычного. Всё, что
  // возвращаем, в долларах; лоты — того счёта, который выбран.
  function compute(balance, riskPct, stopPips, pipValue, cent) {
    if (cent) {
      balance /= 100;
      pipValue /= 100;
    }
    var riskAmount = (balance * riskPct) / 100;
    var lots = riskAmount / (stopPips * pipValue);
    var lotsRounded = Math.floor(lots * 100 + 1e-9) / 100;
    if (lotsRounded < 0.01) lotsRounded = 0.01;
    var actualRisk = lotsRounded * stopPips * pipValue;
    var actualRiskPct = (actualRisk / balance) * 100;
    return { balance: balance, pipValue: pipValue, riskAmount: riskAmount, lots: lots, lotsRounded: lotsRounded, actualRisk: actualRisk, actualRiskPct: actualRiskPct };
  }
  window.__fxPosition = compute;

  var fmtPct = function (v) { return v.toFixed(2) + "%"; };
  var fmtLots = function (v) { return v.toFixed(4); };
  var fmtLotsR = function (v) { return v.toFixed(2); };

  var account = document.getElementById("pc-account");
  var balanceInput = document.getElementById("pc-balance");
  var balanceLabel = document.getElementById("pc-balance-label");
  var usdLabel = balanceLabel.textContent;

  var runs = 0;

  async function recalc(event) {
    // Курс приходит с задержкой: ответ по прошлой паре не должен затереть новую.
    var run = ++runs;
    var balance = parseFloat(balanceInput.value);
    var cent = account.value === "cent";
    var riskPct = parseFloat(document.getElementById("pc-risk").value);
    var stopPips = parseFloat(document.getElementById("pc-stop").value);
    var pair = document.getElementById("pc-pair").value;
    var live = document.getElementById("pc-live").checked;

    var result = document.getElementById("pc-result");
    var warnings = document.getElementById("pc-warnings");
    warnings.innerHTML = "";
    balanceLabel.textContent = cent ? T.centBalance : usdLabel;
    document.getElementById("pc-balance-usd").textContent =
      cent && balance > 0 ? T.centUsd(F.money(balance / 100)) : "";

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

    var r = compute(balance, riskPct, stopPips, pipValue, cent);
    // Терминал центового счёта показывает центы, а человек думает в долларах — пишем оба.
    var sum = function (usd) {
      return cent ? F.int(Math.round(usd * 1e4) / 100) + "¢ (" + F.money(usd, 4) + ")" : F.money(usd);
    };

    document.getElementById("pc-out-balance").textContent = sum(r.balance);
    document.getElementById("pc-out-risk-plan").textContent = fmtPct(riskPct) + " = " + sum(r.riskAmount);
    document.getElementById("pc-out-stop").textContent = stopPips + T.pips +
      (F.pip.isGold(pair) ? T.move(F.money(stopPips * F.pip.size(pair))) : "");
    document.getElementById("pc-out-pair").textContent = pair;
    document.getElementById("pc-out-pip").textContent = sum(r.pipValue) + T.pipUnit + " (" + pipSource + ")";
    document.getElementById("pc-out-lots-exact").textContent = fmtLots(r.lots);
    document.getElementById("pc-out-lots-rounded").textContent = fmtLotsR(r.lotsRounded);
    document.getElementById("pc-out-actual").textContent = sum(r.actualRisk) + " (" + fmtPct(r.actualRiskPct) + ")";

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
    } else if (r.actualRiskPct > 1 + 1e-9) {
      cls = "warn";
      warnings.innerHTML += '<div class="pc-warn">' + T.riskMed(fmtPct(r.actualRiskPct)) + "</div>";
    }
    if (r.lots < 0.01 - 1e-9) {
      cls = cls === "ok" ? "warn" : cls;
      warnings.innerHTML += '<div class="pc-warn">' + T.minLot(sum(r.actualRisk), sum(r.riskAmount)) + " " +
        F.pip.depositNote(stopPips, r.pipValue, riskPct) + (cent ? "" : " " + T.tryCent) + "</div>";
    }
    if (cent) {
      warnings.innerHTML += '<div class="pc-warn pc-info">' +
        T.centNote(fmtLotsR(r.lotsRounded), fmtLots(r.lotsRounded / 100)) + "</div>";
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

  // Сумма остаётся той же: $100 становятся 10 000 центов и обратно.
  account.addEventListener("change", function () {
    if (!(balanceInput.value > 0)) return;
    balanceInput.value = account.value === "cent" ? Math.round(balanceInput.value * 10000) / 100 : balanceInput.value / 100;
  });
  ["pc-account", "pc-balance", "pc-risk", "pc-stop", "pc-pair", "pc-live", "pc-uzs"].forEach(function (id) {
    var el = document.getElementById(id);
    el.addEventListener("input", recalc);
    el.addEventListener("change", recalc);
  });
  var pairSelect = document.getElementById("pc-pair");
  F.pip.priceStop(document.getElementById("pc-price-stop"), document.getElementById("pc-stop"), {
    pair: function () { return pairSelect.value; },
    size: function () { return F.pip.size(pairSelect.value); },
    watch: [pairSelect]
  });
  document.getElementById("pc-calc-btn").addEventListener("click", recalc);

  recalc();
})();
