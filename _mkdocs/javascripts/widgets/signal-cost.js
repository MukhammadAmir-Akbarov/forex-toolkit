/*
 * Сколько стоит подписка на сигналы и сколько каналов угадывают наугад.
 *
 * Два расчёта на одной странице tools/signal-cost:
 *   #signal-cost-widget — какой процент в месяц съедает цена подписки;
 *   #signal-luck-widget — сколько каналов из N не ошибутся K раз подряд.
 *
 * Математика — зеркало forex_toolkit/signal_cost.py, сверка в
 * tests/test_signal_cost.py.
 */
(function () {
  var costRoot = document.getElementById("signal-cost-widget");
  var luckRoot = document.getElementById("signal-luck-widget");
  if (!costRoot || !luckRoot || !window.FXW) return;

  var F = window.FXW;
  var STRONG_MONTH = 0.03, WEAK_MONTH = 0.01, BEGINNER_RISK = 0.005;
  var MAX_CHANNELS = 100000, MAX_STREAK = 20;

  var T = F.pick({
    ru: {
      price: "Цена подписки в месяц, $",
      deposit: "Твой депозит, $",
      rate: "Курс USD → UZS",
      calc: "Посчитать",
      sub: "в месяц надо заработать, только чтобы отбить подписку",
      strong: "Сильный месяц (1–3%) даёт",
      fee: "Подписка забирает",
      r: "Нужно прибыли при риске 0.5% на сделку",
      wins: function (n) { return "это прибыльных сделок 1:2 без единого убытка: " + n; },
      year: "Подписка за год",
      ofDeposit: function (p) { return p + " депозита"; },
      need: "Депозит, где её отбивает сильный месяц 3%",
      needWeak: "Депозит, где её отбивает месяц 1%",
      over: function (fee, month) {
        return "Подписка стоит " + fee + ", а сильный месяц в 3% даёт " + month + ". Даже после такого месяца ты в минусе: деньги зарабатывает продавец, а рискуешь ты.";
      },
      most: "Это как весь сильный месяц. Заработаешь 1–3% и отдашь их за подписку, а убыточные месяцы останутся тебе.",
      small: "Цена меньше 1% депозита. Это не значит, что сигналы хорошие: сначала проверь канал на демо, 50 сигналов или больше.",
      errPrice: "Укажи цену подписки больше нуля.",
      errDeposit: "Укажи депозит больше нуля.",
      errRate: "Курс должен быть больше нуля.",
      channels: "Сколько каналов",
      streak: "Сигналов подряд",
      chance: "Шанс угадать один сигнал, %",
      luckSub: "столько каналов в среднем не ошибутся ни разу, просто наугад",
      start: "Старт",
      after: function (n) { return "Сигнал " + n; },
      some: "Шанс, что найдётся хотя бы один такой канал",
      luckNote: "Ты увидишь только последнюю строку. Остальные каналы удалят или бросят, а скриншоты уцелевшего покажут как доказательство.",
      errChannels: "Каналов — от 1 до 100 000.",
      errStreak: "Сигналов подряд — от 1 до 20.",
      errChance: "Шанс — от 1% до 99%."
    },
    en: {
      price: "Subscription price per month, $",
      deposit: "Your deposit, $",
      rate: "USD → UZS rate",
      calc: "Calculate",
      sub: "a month is what you must earn just to cover the subscription",
      strong: "A strong month (1–3%) brings",
      fee: "The subscription takes",
      r: "Profit needed at 0.5% risk per trade",
      wins: function (n) { return "winning 1:2 trades without a single loss: " + n; },
      year: "Subscription per year",
      ofDeposit: function (p) { return p + " of the deposit"; },
      need: "Deposit where a strong 3% month covers it",
      needWeak: "Deposit where a 1% month covers it",
      over: function (fee, month) {
        return "The subscription costs " + fee + ", while a strong 3% month brings " + month + ". Even after a month like that you are down: the seller earns the money and you carry the risk.";
      },
      most: "That is a whole strong month. You would earn 1–3% and hand it over for the subscription, while the losing months stay with you.",
      small: "The price is below 1% of the deposit. That does not make the signals good: test the channel on demo first, for 50 signals or more.",
      errPrice: "Enter a subscription price above zero.",
      errDeposit: "Enter a deposit above zero.",
      errRate: "The rate must be above zero.",
      channels: "Number of channels",
      streak: "Signals in a row",
      chance: "Chance to get one signal right, %",
      luckSub: "channels on average never miss, by pure guessing",
      start: "Start",
      after: function (n) { return "Signal " + n; },
      some: "Chance that at least one such channel exists",
      luckNote: "You will only see the last row. The other channels get deleted or abandoned, and the survivor's screenshots are shown as proof.",
      errChannels: "Channels: from 1 to 100,000.",
      errStreak: "Signals in a row: from 1 to 20.",
      errChance: "Chance: from 1% to 99%."
    },
    uz: {
      price: "Obuna narxi oyiga, $",
      deposit: "Depozitingiz, $",
      rate: "USD → UZS kursi",
      calc: "Hisoblash",
      sub: "oyiga faqat obuna pulini qaytarish uchun ishlash kerak",
      strong: "Kuchli oy (1–3%) beradi",
      fee: "Obuna oladi",
      r: "Savdoga 0.5% riskda kerakli foyda",
      wins: function (n) { return "orada bitta ham zarar bo'lmasa, 1:2 foydali savdolar: " + n; },
      year: "Bir yillik obuna",
      ofDeposit: function (p) { return "depozitning " + p; },
      need: "3% lik kuchli oy uni qoplaydigan depozit",
      needWeak: "1% lik oy uni qoplaydigan depozit",
      over: function (fee, month) {
        return "Obuna " + fee + " turadi, 3% lik kuchli oy esa " + month + " beradi. Shunday oydan keyin ham minusdasiz: pulni sotuvchi ishlaydi, risk esa sizda.";
      },
      most: "Bu butun bir kuchli oyga teng. 1–3% ishlaysiz va uni obunaga berasiz, zararli oylar esa o'zingizga qoladi.",
      small: "Narx depozitning 1% idan kam. Bu signallar yaxshi degani emas: avval kanalni demoda kamida 50 ta signalda tekshiring.",
      errPrice: "Obuna narxini noldan katta kiriting.",
      errDeposit: "Depozitni noldan katta kiriting.",
      errRate: "Kurs noldan katta bo'lishi kerak.",
      channels: "Kanallar soni",
      streak: "Ketma-ket signallar",
      chance: "Bitta signalni topish ehtimoli, %",
      luckSub: "ta kanal o'rtacha hisobda tavakkal qilib ham biror marta adashmaydi",
      start: "Boshida",
      after: function (n) { return n + "-signal"; },
      some: "Kamida bitta shunday kanal topilish ehtimoli",
      luckNote: "Siz faqat oxirgi qatorni ko'rasiz. Qolgan kanallarni o'chirishadi yoki tashlab ketishadi, omon qolganining skrinshotlarini esa isbot qilib ko'rsatishadi.",
      errChannels: "Kanallar — 1 dan 100 000 gacha.",
      errStreak: "Ketma-ket signallar — 1 dan 20 gacha.",
      errChance: "Ehtimol — 1% dan 99% gacha."
    }
  });

  function subscriptionLoad(price, deposit) {
    return {
      percent: price / deposit * 100,
      r_needed: price / (deposit * BEGINNER_RISK),
      strong_low: deposit * WEAK_MONTH,
      strong_high: deposit * STRONG_MONTH,
      deposit_at_3: price / STRONG_MONTH,
      deposit_at_1: price / WEAK_MONTH,
      year: price * 12
    };
  }

  function luckyChannels(channels, streak, winRate) {
    var left = [];
    for (var step = 0; step <= streak; step++) left.push(channels * Math.pow(winRate, step));
    return {
      left: left,
      at_least_one: 1 - Math.pow(1 - Math.pow(winRate, streak), channels)
    };
  }

  window.__fxSubscriptionLoad = subscriptionLoad;
  window.__fxLuckyChannels = luckyChannels;

  function field(id, label, value, min, max, step) {
    return "<label>" + F.escape(label) + '<input type="number" id="' + id + '" value="' + value +
      '" min="' + min + '"' + (max ? ' max="' + max + '"' : "") + ' step="' + step +
      '" autocomplete="off"></label>';
  }

  function form(fields, buttonId, resultId) {
    return '<div class="pos-calc-widget"><form class="pos-calc-form" novalidate>' + fields +
      '<button type="submit" id="' + buttonId + '" class="pc-row-wide">' + F.escape(T.calc) +
      '</button></form><div id="' + resultId + '" role="status" aria-live="polite"></div></div>';
  }

  function row(label, value, extra) {
    return '<div class="pc-result-row"><span>' + F.escape(label) + "</span><span>" +
      value + (extra ? "<br><small>" + extra + "</small>" : "") + "</span></div>";
  }

  // До 100 показываем десятые, а совсем малое не превращаем в «0».
  function short(value) {
    if (value < 0.05) return "&lt;0.1";
    return value < 100 ? String(Number(value.toFixed(1))) : F.int(Math.round(value));
  }

  function whole(value) {
    return "$" + F.int(Math.round(value));
  }

  function number(id) {
    return parseFloat(document.getElementById(id).value);
  }

  function showErrors(box, errors) {
    box.className = "pc-result danger";
    box.innerHTML = '<div class="pc-warnings">' + errors.map(function (message) {
      return '<div class="pc-warn pc-danger">⛔ ' + F.escape(message) + "</div>";
    }).join("") + "</div>";
  }

  function renderCost() {
    var price = number("sg-price"), deposit = number("sg-deposit"), rate = number("sg-rate");
    var box = document.getElementById("sg-cost-result");
    var errors = [];
    if (!(price > 0)) errors.push(T.errPrice);
    if (!(deposit > 0)) errors.push(T.errDeposit);
    if (!(rate > 0)) errors.push(T.errRate);
    if (errors.length) return showErrors(box, errors);

    var load = subscriptionLoad(price, deposit);
    function uzs(value) { return F.int(Math.round(value * rate)) + " UZS"; }

    var level = load.percent > STRONG_MONTH * 100 ? "danger" : load.percent >= WEAK_MONTH * 100 ? "warn" : "";
    var verdict = level === "danger" ? T.over(F.money(price), F.money(load.strong_high))
      : level === "warn" ? T.most : T.small;

    box.className = "pc-result " + level;
    box.innerHTML = '<div class="pc-headline">' + short(load.percent) + "%</div>" +
      '<p class="signal-sub">' + F.escape(T.sub) + "</p>" +
      row(T.fee, F.money(price), uzs(price)) +
      row(T.strong, F.money(load.strong_low) + " – " + F.money(load.strong_high),
        uzs(load.strong_low) + " – " + uzs(load.strong_high)) +
      row(T.r, "+" + short(load.r_needed) + "R", F.escape(T.wins(Math.ceil(load.r_needed / 2)))) +
      row(T.year, F.money(load.year), T.ofDeposit(short(load.percent * 12) + "%")) +
      row(T.need, whole(load.deposit_at_3), uzs(load.deposit_at_3)) +
      row(T.needWeak, whole(load.deposit_at_1), uzs(load.deposit_at_1)) +
      "<p><strong>" + F.escape(verdict) + "</strong></p>";
  }

  function renderLuck() {
    var channels = number("sg-channels"), streak = number("sg-streak"), chance = number("sg-chance");
    var box = document.getElementById("sg-luck-result");
    var errors = [];
    if (!(channels >= 1 && channels <= MAX_CHANNELS)) errors.push(T.errChannels);
    if (!(streak >= 1 && streak <= MAX_STREAK)) errors.push(T.errStreak);
    if (!(chance >= 1 && chance <= 99)) errors.push(T.errChance);
    if (errors.length) return showErrors(box, errors);

    channels = Math.floor(channels);
    streak = Math.floor(streak);
    var luck = luckyChannels(channels, streak, chance / 100);

    box.className = "pc-result warn";
    box.innerHTML = '<div class="pc-headline">' + short(luck.left[streak]) + "</div>" +
      '<p class="signal-sub">' + F.escape(T.luckSub) + "</p>" +
      '<ol class="signal-steps">' + luck.left.map(function (left, step) {
        return "<li><span>" + F.escape(step ? T.after(step) : T.start) + "</span>" +
          '<span class="signal-bar" aria-hidden="true"><i style="width:' +
          (left / channels * 100).toFixed(2) + '%"></i></span><b>' + short(left) + "</b></li>";
      }).join("") + "</ol>" +
      row(T.some, luck.at_least_one > 0.99 ? "&gt;99%" : short(luck.at_least_one * 100) + "%") +
      "<p><strong>" + F.escape(T.luckNote) + "</strong></p>";
  }

  function wire(root, render) {
    root.addEventListener("change", render);
    root.addEventListener("submit", function (event) {
      event.preventDefault();
      render();
      if (window.fxTrack) window.fxTrack("calculator_completed");
    });
    render();
  }

  costRoot.innerHTML = form(
    field("sg-price", T.price, 30, 1, "", "any") +
    field("sg-deposit", T.deposit, 200, 1, "", "any") +
    field("sg-rate", T.rate, 12500, 1, "", "any"), "sg-cost-btn", "sg-cost-result");
  luckRoot.innerHTML = form(
    field("sg-channels", T.channels, 1000, 1, MAX_CHANNELS, 1) +
    field("sg-streak", T.streak, 10, 1, MAX_STREAK, 1) +
    field("sg-chance", T.chance, 50, 1, 99, "any"), "sg-luck-btn", "sg-luck-result");

  wire(costRoot, renderCost);
  wire(luckRoot, renderLuck);
})();
