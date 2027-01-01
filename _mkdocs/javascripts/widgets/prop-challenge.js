/*
 * «Шанс пройти челлендж проп-фирмы» — сколько попыток и денег уходит на успех.
 *
 * Математика — зеркало forex_toolkit/prop_challenge.py: те же правила и тот же
 * порядок обращений к генератору, поэтому на одном зерне числа совпадают до
 * последнего прогона. Сверка — в tests/test_widget_logic.py.
 */
(function () {
  var root = document.getElementById("prop-challenge-widget");
  if (!root || !window.FXW) return;

  var F = window.FXW;
  var SIMULATIONS = 5000;
  var SEED = 42;
  var PAYOUT_DAYS = 10;
  var EPS = 1e-9;

  var T = F.pick({
    ru: {
      wr: "Винрейт, %", rr: "Прибыль к риску", risk: "Риск на сделку, %", trades: "Сделок в день",
      cost: "Издержки на сделку, R", target: "Цель, %", daily: "Дневной лимит убытка, %",
      total: "Общий лимит убытка, %", days: "Срок, торговых дней", fee: "Плата за попытку, $",
      calc: "Посчитать",
      pass: "Пройти челлендж", payout: "Дойти до первой выплаты", attempts: "Попыток на одно прохождение",
      costPass: "Денег на одно прохождение", costPayout: "Денег на одну выплату",
      noEdge: "Без преимущества",
      ends: function (d) { return "Остальные попытки, в долях от всех: дневной лимит — " + d.daily + ", общий лимит — " + d.total + ", вышел срок — " + d.time + "."; },
      late: "Больше половины попыток упёрлись в срок. Если у фирмы срока нет, поставь 250 дней: шанс будет выше.",
      noEdgeNote: function (wr) { return "«Без преимущества» — та же прибыль к риску и те же издержки, но винрейт ровно безубыточный, " + wr + "%: монетка вместо стратегии."; },
      bad: function (ev) { return "После издержек в среднем " + ev + "R на сделку. Это лотерейный билет: кто-то проходит и так, но на счёте фирмы та же математика забирает результат."; },
      good: function (ev) { return "После издержек в среднем " + ev + "R на сделку. Проверь винрейт на 50+ сделках демо: взятый из головы почти всегда завышен."; },
      oneLoss: function (loss) { return "Одна убыточная сделка — это " + loss + "% вместе с издержками. Лимит задет, счёт закроют после первого же стопа."; },
      dayLoss: function (n) { return "Убыточных сделок в один день, чтобы задеть дневной лимит: " + n + ". Модель сама не останавливается — ты можешь."; },
      highRisk: "Риск выше 1% — это больше потолка для новичка. Шанс успеть к цели он иногда поднимает, но вместе с ним растёт шанс задеть лимит, а привычка остаётся и на своих деньгах.",
      model: "Модель добрее жизни: она не видит плавающий убыток, второй этап и отказ в выплате. Выплатой считается плюс после 10 торговых дней на счёте фирмы с теми же лимитами.",
      errors: {
        wr: "Винрейт — от 0 до 100%.", rr: "Прибыль к риску — больше нуля.", risk: "Риск на сделку — больше нуля.",
        trades: "Сделок в день — целое число от 1 до 10.", cost: "Издержки — от 0 до 1R.", target: "Цель — больше нуля.",
        daily: "Дневной лимит — больше нуля. Если его нет, поставь число общего лимита.", total: "Общий лимит — больше нуля.",
        days: "Срок — целое число от 1 до 250 дней. Если срока нет, поставь 250.", fee: "Плата — ноль или больше."
      }
    },
    en: {
      wr: "Win rate, %", rr: "Reward to risk", risk: "Risk per trade, %", trades: "Trades per day",
      cost: "Costs per trade, R", target: "Target, %", daily: "Daily loss limit, %",
      total: "Overall loss limit, %", days: "Time limit, trading days", fee: "Fee per attempt, $",
      calc: "Calculate",
      pass: "Pass the challenge", payout: "Reach the first payout", attempts: "Attempts per pass",
      costPass: "Fees per pass", costPayout: "Fees per payout",
      noEdge: "With no edge",
      ends: function (d) { return "The other attempts, as a share of all: daily limit — " + d.daily + ", overall limit — " + d.total + ", out of time — " + d.time + "."; },
      late: "More than half of the attempts ran out of time. If the firm has no time limit, enter 250 days: the odds will be higher.",
      noEdgeNote: function (wr) { return "“With no edge” means the same reward to risk and the same costs, but an exactly break-even win rate, " + wr + "%: a coin instead of a strategy."; },
      bad: function (ev) { return "After costs the average is " + ev + "R per trade. That is a lottery ticket: some people pass anyway, but on the firm's account the same math takes the result back."; },
      good: function (ev) { return "After costs the average is " + ev + "R per trade. Check the win rate on 50+ demo trades: one taken from memory is almost always too high."; },
      oneLoss: function (loss) { return "One losing trade is " + loss + "% with costs. That breaks the limit: the account is closed after the very first stop."; },
      dayLoss: function (n) { return "Losing trades in one day that break the daily limit: " + n + ". The model never stops by itself — you can."; },
      highRisk: "Risk above 1% is over the beginner's ceiling. It sometimes raises the chance of reaching the target in time, but the chance of breaking a limit grows with it, and the habit stays when the money is yours.",
      model: "The model is kinder than life: it does not see floating losses, a second phase or a refused payout. A payout here means being in profit after 10 trading days on the firm's account under the same limits.",
      errors: {
        wr: "Win rate must be 0 to 100%.", rr: "Reward to risk must be above zero.", risk: "Risk per trade must be above zero.",
        trades: "Trades per day: a whole number from 1 to 10.", cost: "Costs must be 0 to 1R.", target: "The target must be above zero.",
        daily: "The daily limit must be above zero. If there is none, enter the overall limit.", total: "The overall limit must be above zero.",
        days: "Time limit: a whole number from 1 to 250 days. If there is none, enter 250.", fee: "The fee must be zero or more."
      }
    },
    uz: {
      wr: "Win rate, %", rr: "Foydaning riskka nisbati", risk: "Har savdoda risk, %", trades: "Kuniga savdolar",
      cost: "Har savdo xarajati, R", target: "Maqsad, %", daily: "Kunlik zarar limiti, %",
      total: "Umumiy zarar limiti, %", days: "Muddat, savdo kunlari", fee: "Bir urinish uchun badal, $",
      calc: "Hisoblash",
      pass: "Chellenjdan o'tish", payout: "Birinchi pul olishgacha yetish", attempts: "Bitta o'tish uchun urinishlar",
      costPass: "Bitta o'tishga ketadigan badallar", costPayout: "Bitta pul olishga ketadigan badallar",
      noEdge: "Ustunliksiz",
      ends: function (d) { return "Qolgan urinishlar, hammasiga nisbatan: kunlik limit — " + d.daily + ", umumiy limit — " + d.total + ", muddat tugadi — " + d.time + "."; },
      late: "Urinishlarning yarmidan ko'pi muddatga yetib tugadi. Firmada muddat bo'lmasa, 250 kun yozing: ehtimol yuqoriroq bo'ladi.",
      noEdgeNote: function (wr) { return "«Ustunliksiz» — foydaning riskka nisbati va xarajatlar o'sha, lekin win rate aynan zararsiz nuqtada, " + wr + "%: strategiya o'rniga tanga tashlash."; },
      bad: function (ev) { return "Xarajatlardan keyin har savdoga o'rtacha " + ev + "R. Bu lotereya chiptasi: kimdir baribir o'tadi, lekin firma hisobida o'sha matematika natijani qaytarib oladi."; },
      good: function (ev) { return "Xarajatlardan keyin har savdoga o'rtacha " + ev + "R. Win rate ni demoda 50+ savdoda tekshiring: taxminan aytilgani deyarli doim oshirilgan bo'ladi."; },
      oneLoss: function (loss) { return "Bitta zararli savdo xarajatlar bilan " + loss + "% bo'ladi. Limit buziladi: hisob birinchi stopdan keyinoq yopiladi."; },
      dayLoss: function (n) { return "Kunlik limitni buzish uchun bir kunda yetadigan zararli savdolar: " + n + ". Model o'zi to'xtamaydi — siz to'xtay olasiz."; },
      highRisk: "1% dan yuqori risk — yangi boshlovchi uchun belgilangan chegaradan ortiq. U ba'zan maqsadga ulgurish ehtimolini oshiradi, lekin limitni buzish ehtimoli ham o'sadi, odat esa o'z pulingizda ham qoladi.",
      model: "Model hayotdan yumshoqroq: u ochiq savdoning suzuvchi zararini, ikkinchi bosqichni va firma pul bermasligini ko'rmaydi. Pul olish deb firma hisobida o'sha limitlar bilan 10 savdo kunidan keyin foydada bo'lish olingan.",
      errors: {
        wr: "Win rate 0 dan 100% gacha.", rr: "Foydaning riskka nisbati noldan katta bo'lsin.", risk: "Har savdoda risk noldan katta bo'lsin.",
        trades: "Kuniga savdolar: 1 dan 10 gacha butun son.", cost: "Xarajat 0 dan 1R gacha.", target: "Maqsad noldan katta bo'lsin.",
        daily: "Kunlik limit noldan katta bo'lsin. U yo'q bo'lsa, umumiy limitni yozing.", total: "Umumiy limit noldan katta bo'lsin.",
        days: "Muddat: 1 dan 250 kungacha butun son. Muddat yo'q bo'lsa, 250 yozing.", fee: "Badal nol yoki undan katta bo'lsin."
      }
    }
  });

  // Park–Miller, тот же, что ParkMiller в forex_toolkit/monte_carlo.py.
  function rng(seed) {
    var state = Math.floor(seed) % 2147483647;
    if (state <= 0) state = 1;
    return function () {
      state = state * 48271 % 2147483647;
      return (state - 1) / 2147483646;
    };
  }

  // Один этап. target === null — счёт фирмы: цели нет, важно дожить в плюсе.
  function stage(random, p, win, loss, days, target) {
    var balance = 0;
    for (var day = 0; day < days; day++) {
      var dayStart = balance;
      for (var i = 0; i < p.trades; i++) {
        balance += random() < p.winRate ? win : -loss;
        if (dayStart - balance >= p.daily - EPS) return { end: "daily", balance: balance };
        if (balance <= -p.total + EPS) return { end: "total", balance: balance };
        if (target !== null && balance >= target - EPS) return { end: "passed", balance: balance };
      }
    }
    return { end: "time", balance: balance };
  }

  function simulate(p, simulations, seed) {
    var random = rng(seed);
    var win = p.risk * (p.rr - p.cost);
    var loss = p.risk * (1 + p.cost);
    var ends = { passed: 0, daily: 0, total: 0, time: 0 };
    var payouts = 0;
    for (var s = 0; s < simulations; s++) {
      var end = stage(random, p, win, loss, p.days, p.target).end;
      ends[end]++;
      if (end === "passed") {
        var funded = stage(random, p, win, loss, PAYOUT_DAYS, null);
        if (funded.end === "time" && funded.balance > EPS) payouts++;
      }
    }
    return {
      pass_chance: ends.passed / simulations,
      daily_chance: ends.daily / simulations,
      total_chance: ends.total / simulations,
      time_chance: ends.time / simulations,
      payout_chance: payouts / simulations,
      attempts_per_pass: ends.passed ? simulations / ends.passed : null,
      cost_per_pass: ends.passed ? p.fee * simulations / ends.passed : null,
      cost_per_payout: payouts ? p.fee * simulations / payouts : null
    };
  }

  window.__fxPropChallenge = simulate;

  // Поле: ключ параметра, значение по умолчанию, границы, целое ли число.
  var FIELDS = [
    ["wr", 45, 0, 100], ["rr", 1.5, 0.01, 100], ["risk", 0.5, 0.01, 100], ["trades", 2, 1, 10, true],
    ["cost", 0.1, 0, 1], ["target", 10, 0.01, 1000], ["daily", 5, 0.01, 100], ["total", 10, 0.01, 100],
    ["days", 22, 1, 250, true], ["fee", 100, 0, 1e6]
  ];

  root.innerHTML = '<div class="fx-tool"><div class="fx-tool-grid">' + FIELDS.map(function (f) {
    return "<label><span>" + F.escape(T[f[0]]) + '</span><input type="number" id="pch-' + f[0] +
      '" value="' + f[1] + '" min="' + f[2] + '" max="' + f[3] + '" step="' + (f[4] ? "1" : "any") +
      '" inputmode="decimal" autocomplete="off"></label>';
  }).join("") + '</div><div class="fx-tool-actions"><button type="button" id="pch-run">' + F.escape(T.calc) +
    '</button></div><div id="pch-result" role="status" aria-live="polite"></div></div>';

  function pct(value) { return (value * 100).toFixed(1) + "%"; }
  // Один-два успеха на 5000 прогонов — это шум, а не цена: дальше 1000 попыток
  // (и когда успеха нет совсем) честнее сказать «больше тысячи».
  function rare(value, limit, show) {
    return value === null || value > limit ? "> " + show(limit) : show(value);
  }
  function times(value) { return rare(value, 1000, function (n) { return n < 1000 ? n.toFixed(1) : F.int(n); }); }
  function para(text) { return "<p>" + F.escape(text) + "</p>"; }

  function calculate(event) {
    var box = document.getElementById("pch-result");
    var v = {};
    var errors = [];
    FIELDS.forEach(function (f) {
      var value = parseFloat(document.getElementById("pch-" + f[0]).value);
      if (!(value >= f[2] && value <= f[3]) || (f[4] && value % 1 !== 0)) errors.push(T.errors[f[0]]);
      v[f[0]] = value;
    });
    if (errors.length) {
      box.className = "fx-result is-stop";
      box.innerHTML = errors.map(para).join("");
      return;
    }

    v.winRate = v.wr / 100;
    var flat = Object.assign({}, v, { winRate: 1 / (1 + v.rr) });
    var mine = simulate(v, SIMULATIONS, SEED);
    var coin = simulate(flat, SIMULATIONS, SEED);
    var ev = v.winRate * v.rr - (1 - v.winRate) - v.cost;
    var evText = (ev < 0 ? "−" : "+") + Math.abs(ev).toFixed(2);
    var loss = v.risk * (1 + v.cost);
    var lossesPerDay = Math.ceil(v.daily / loss - EPS);

    function dollars(value) {
      return rare(value, v.fee * 1000, function (sum) { return "$" + F.int(Math.round(sum)); });
    }

    var cards = [
      [T.pass, pct, "pass_chance"], [T.payout, pct, "payout_chance"], [T.attempts, times, "attempts_per_pass"],
      [T.costPass, dollars, "cost_per_pass"], [T.costPayout, dollars, "cost_per_payout"]
    ].map(function (c) {
      return "<div><span>" + F.escape(c[0]) + "</span><strong>" + F.escape(c[1](mine[c[2]])) + "</strong><small>" +
        F.escape(T.noEdge + ": " + c[1](coin[c[2]])) + "</small></div>";
    }).join("");

    var notes = [T.ends({ daily: pct(mine.daily_chance), total: pct(mine.total_chance), time: pct(mine.time_chance) })];
    if (mine.time_chance > 0.5 && v.days < 250) notes.push(T.late);
    notes.push(ev > EPS ? T.good(evText) : T.bad(evText));
    if (loss >= Math.min(v.daily, v.total) - EPS) notes.push(T.oneLoss(+loss.toFixed(2)));
    else if (lossesPerDay <= v.trades) notes.push(T.dayLoss(lossesPerDay));
    if (v.risk > 1) notes.push(T.highRisk);

    box.className = "fx-result " + (ev > EPS ? "is-check" : "is-stop");
    box.innerHTML = '<div class="fx-metrics">' + cards + "</div>" + notes.map(para).join("") +
      '<p class="fx-tool-note">' + F.escape(T.noEdgeNote(pct(flat.winRate).slice(0, -1))) + " " + F.escape(T.model) + "</p>";
    if (event && window.fxTrack) window.fxTrack("calculator_completed");
  }

  document.getElementById("pch-run").addEventListener("click", calculate);
  root.addEventListener("change", calculate);
  calculate();
})();
