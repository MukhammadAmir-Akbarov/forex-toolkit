/*
 * Тренажёр «Поставь стоп»: свечи, направление и вход даны, стоп ставит читатель.
 *
 * Оценка — по месту стопа, а не по исходу: за ближайшим минимумом (максимумом),
 * не ближе одной ATR и не дальше нужного больше чем на ATR. Что было дальше,
 * показываем отдельно и говорим прямо, что один исход ничего не доказывает.
 *
 * Правило — зеркало forex_toolkit/stop_placement.py, лот — calc_lots из
 * fx_math.py, исход — simulate из position_management.py без плана ведения.
 * Равенство сверяет tests/test_stop_placement.py. Все цены внутри — в пипсах
 * от base эпизода, в цену переводим только для показа.
 */
(function () {
  var root = document.getElementById("stop-trainer");
  if (!root || !window.FXW) return;

  var F = window.FXW;
  var WING = 2;         // соседних свечей с каждой стороны минимума
  var BUFFER = 5;       // запас за минимумом, пипсы
  var RISK_PCT = 0.5;
  var MAX_NEED_ATR = 4; // дальше верный стоп слишком далёк: такую сделку не берут
  var CHART_H = 300;

  var T = F.pick({
    ru: {
      loading: "Загружаю архивные свечи…",
      loadError: "Не удалось загрузить эпизоды. Обнови страницу.",
      side: { long: "покупка", short: "продажа" },
      setup: function (pair, side, price, atr) {
        return pair + ", H1: " + side + " по " + price + ". Обычный размах свечи (ATR) — " + atr + ".";
      },
      task: "Куда поставишь стоп?",
      hint: "Двигай ползунок, жми стрелки на клавиатуре или коснись графика.",
      stop: function (price, pips) { return "Стоп " + price + ", от входа " + pips; },
      pips: function (n) {
        var ten = n % 10, hundred = n % 100;
        if (n % 1) return n + " пипса";
        if (ten === 1 && hundred !== 11) return n + " пипс";
        return n + (ten >= 2 && ten <= 4 && (hundred < 12 || hundred > 14) ? " пипса" : " пипсов");
      },
      check: "Проверить стоп",
      next: "Следующий график →",
      score: function (right, total) { return "Верно: " + right + " из " + total; },
      good: "✅ Стоп на месте",
      bad: "❌ Стоп лучше переставить",
      level: { long: "Ближайший минимум", short: "Ближайший максимум" },
      structure: function (level, price, ok, need) {
        return level + " — " + price + ". " + (ok
          ? "Стоп за ним, запас есть."
          : "Стоп должен быть за ним с запасом в 5 пипсов: от входа это " + need + " или больше.");
      },
      noise: function (pips, share, ok) {
        return "До стопа " + pips + ", это " + share + " ATR. " + (ok
          ? "Дальше обычного шума."
          : "Слишком близко: его заденет и обычная свеча.");
      },
      width: function (ok, need) {
        return ok ? "Лишнего расстояния нет." : "Слишком далеко: по правилу здесь — " + need + ". Из-за лишнего расстояния лот меньше, а цель 1:2 дальше.";
      },
      zone: "Зелёная полоса на графике — место, где стоп прошёл бы все три проверки.",
      deposit: "Депозит, $",
      lot: function (lot, loss) {
        return "Лот при риске 0.5%: " + lot + ". Если стоп сработает, потеряешь около " + loss + ".";
      },
      cent: "Обычный счёт берут от $500, а с меньшей суммой — только центовый.",
      noDeposit: "Укажи депозит больше нуля — посчитаю лот.",
      after: "Что было дальше",
      outcome: {
        stop: function (bars, r) { return "стоп сработал на свече " + bars + ", итог " + r + "."; },
        take: function (bars, r) { return "цена дошла до цели 1:2 на свече " + bars + ", итог " + r + "."; },
        timeout: function (bars, r) { return "за " + bars + " свечей цена не задела ни стоп, ни цель, по последней цене итог " + r + "."; }
      },
      yours: "Твой стоп: ",
      rule: function (pips) { return "Стоп по правилу (" + pips + "): "; },
      lesson: "Один исход ничего не доказывает: верный стоп тоже выбивает, а случайный иногда приносит прибыль. Поэтому на оценку он не влияет.",
      mistakes: function (n) { return "🔁 Правила добавлены во флеш-карточки: " + n + "."; },
      mistakesLink: "Повторить →",
      table: "Свечи таблицей",
      candle: "Свеча", open: "Открытие", high: "Максимум", low: "Минимум", close: "Закрытие",
      entryLine: "Вход", stopLine: "Стоп", takeLine: "Цель",
      chart: "График",
      cards: {
        long: ["Покупка: где ставят стоп?", "За ближайшим минимумом, на 5 пипсов ниже него.", "Цена прошла этот минимум — причины покупать больше нет."],
        short: ["Продажа: где ставят стоп?", "За ближайшим максимумом, на 5 пипсов выше него.", "Цена прошла этот максимум — причины продавать больше нет."],
        noise: ["Стоп ближе одной ATR от входа. Что не так?", "Его выбьет обычный шум.", "ATR — средний размах свечи. От входа до стопа нужна хотя бы одна ATR."],
        width: ["Стоп стоит намного дальше, чем нужно. Чем это плохо?", "Лот меньше, а цель 1:2 дальше.", "Хватает расстояния за минимум или максимум плюс 5 пипсов, но не меньше одной ATR."]
      }
    },
    en: {
      loading: "Loading archive candles…",
      loadError: "Could not load the episodes. Refresh the page.",
      side: { long: "buy", short: "sell" },
      setup: function (pair, side, price, atr) {
        return pair + ", H1: " + side + " at " + price + ". The usual candle range (ATR) is " + atr + ".";
      },
      task: "Where do you put the stop?",
      hint: "Move the slider, press the arrow keys or tap the chart.",
      stop: function (price, pips) { return "Stop " + price + ", " + pips + " from entry"; },
      pips: function (n) { return n + (n === 1 ? " pip" : " pips"); },
      check: "Check the stop",
      next: "Next chart →",
      score: function (right, total) { return "Correct: " + right + " of " + total; },
      good: "✅ The stop is in place",
      bad: "❌ Better move the stop",
      level: { long: "The nearest low", short: "The nearest high" },
      structure: function (level, price, ok, need) {
        return level + " is " + price + ". " + (ok
          ? "The stop is behind it, with a buffer."
          : "The stop belongs behind it with a 5-pip buffer: at least " + need + " from entry.");
      },
      noise: function (pips, share, ok) {
        return "The stop is " + pips + " away, which is " + share + " ATR. " + (ok
          ? "That is beyond ordinary noise."
          : "Too close: an ordinary candle will touch it.");
      },
      width: function (ok, need) {
        return ok ? "No extra distance." : "Too far: by the rule it is " + need + " here. The extra distance makes the lot smaller and the 1:2 target further away.";
      },
      zone: "The green band on the chart is where a stop would pass all three checks.",
      deposit: "Balance, $",
      lot: function (lot, loss) {
        return "Lot at 0.5% risk: " + lot + ". If the stop is hit, you lose about " + loss + ".";
      },
      cent: "A standard account starts from $500; with less, use only a cent account.",
      noDeposit: "Enter a balance above zero and I will work out the lot.",
      after: "What happened next",
      outcome: {
        stop: function (bars, r) { return "the stop was hit on candle " + bars + ", result " + r + "."; },
        take: function (bars, r) { return "price reached the 1:2 target on candle " + bars + ", result " + r + "."; },
        timeout: function (bars, r) { return "in " + bars + " candles price touched neither the stop nor the target; at the last price the result is " + r + "."; }
      },
      yours: "Your stop: ",
      rule: function (pips) { return "The stop by the rule (" + pips + "): "; },
      lesson: "One outcome proves nothing: a correct stop gets hit too, and a random one sometimes makes money. That is why it does not affect the grade.",
      mistakes: function (n) { return "🔁 Rules added to your flashcards: " + n + "."; },
      mistakesLink: "Review them →",
      table: "Candles as a table",
      candle: "Candle", open: "Open", high: "High", low: "Low", close: "Close",
      entryLine: "Entry", stopLine: "Stop", takeLine: "Target",
      chart: "Chart",
      cards: {
        long: ["Buying: where does the stop go?", "Behind the nearest low, 5 pips below it.", "Once price breaks that low, the reason to buy is gone."],
        short: ["Selling: where does the stop go?", "Behind the nearest high, 5 pips above it.", "Once price breaks that high, the reason to sell is gone."],
        noise: ["The stop is closer than one ATR to the entry. What is wrong?", "Ordinary noise will hit it.", "ATR is the average candle range. Keep at least one ATR between the entry and the stop."],
        width: ["The stop is much further away than needed. Why is that bad?", "The lot is smaller and the 1:2 target is further away.", "Enough is the distance behind the low or high plus 5 pips, but no less than one ATR."]
      }
    },
    uz: {
      loading: "Arxiv shamlari yuklanmoqda…",
      loadError: "Epizodlarni yuklab bo'lmadi. Sahifani yangilang.",
      side: { long: "sotib olish", short: "sotish" },
      setup: function (pair, side, price, atr) {
        return pair + ", H1: " + side + ", narx " + price + ". Shamning odatiy kengligi (ATR) — " + atr + ".";
      },
      task: "Stopni qayerga qo'yasiz?",
      hint: "Surgichni suring, klaviaturadagi yo'nalish tugmalarini bosing yoki grafikka teging.",
      stop: function (price, pips) { return "Stop " + price + ", kirishdan " + pips + " narida"; },
      pips: function (n) { return n + " pip"; },
      check: "Stopni tekshirish",
      next: "Keyingi grafik →",
      score: function (right, total) { return "To'g'ri: " + total + " tadan " + right + " ta"; },
      good: "✅ Stop joyida",
      bad: "❌ Stopni boshqa joyga qo'ygan ma'qul",
      level: { long: "Eng yaqin minimum", short: "Eng yaqin maksimum" },
      structure: function (level, price, ok, need) {
        return level + " — " + price + ". " + (ok
          ? "Stop uning orqasida, zaxira ham bor."
          : "Stop uning orqasida, 5 pip zaxira bilan turishi kerak: kirishdan kamida " + need + ".");
      },
      noise: function (pips, share, ok) {
        return "Stopgacha " + pips + ", bu " + share + " ATR. " + (ok
          ? "Odatiy shovqindan uzoqroq."
          : "Juda yaqin: oddiy sham ham unga tegib ketadi.");
      },
      width: function (ok, need) {
        return ok ? "Ortiqcha masofa yo'q." : "Juda uzoq: qoida bo'yicha bu yerda — " + need + ". Ortiqcha masofa tufayli lot kichrayadi, 1:2 maqsad esa uzoqlashadi.";
      },
      zone: "Grafikdagi yashil yo'lak — stop uchala tekshiruvdan ham o'tadigan joy.",
      deposit: "Depozit, $",
      lot: function (lot, loss) {
        return "0.5% xavfda lot: " + lot + ". Stop ishlasa, taxminan " + loss + " yo'qotasiz.";
      },
      cent: "Oddiy hisob $500 dan ochiladi, bundan kam pul bilan — faqat sent hisobi.",
      noDeposit: "Noldan katta depozit kiriting — lotni hisoblab beraman.",
      after: "Keyin nima bo'ldi",
      outcome: {
        stop: function (bars, r) { return "stop " + bars + "-shamda ishladi, natija " + r + "."; },
        take: function (bars, r) { return "narx " + bars + "-shamda 1:2 maqsadga yetdi, natija " + r + "."; },
        timeout: function (bars, r) { return bars + " ta shamda narx stopga ham, maqsadga ham tegmadi, oxirgi narx bo'yicha natija " + r + "."; }
      },
      yours: "Sizning stopingiz: ",
      rule: function (pips) { return "Qoida bo'yicha stop (" + pips + "): "; },
      lesson: "Bitta natija hech narsani isbotlamaydi: to'g'ri qo'yilgan stopni ham narx urib ketadi, tavakkal qo'yilgani esa ba'zan foyda keltiradi. Shuning uchun u bahoga ta'sir qilmaydi.",
      mistakes: function (n) { return "🔁 Qoidalar flesh-kartochkalarga qo'shildi: " + n + " ta."; },
      mistakesLink: "Takrorlash →",
      table: "Shamlar jadvalda",
      candle: "Sham", open: "Ochilish", high: "Maksimum", low: "Minimum", close: "Yopilish",
      entryLine: "Kirish", stopLine: "Stop", takeLine: "Maqsad",
      chart: "Grafik",
      cards: {
        long: ["Sotib olish: stop qayerga qo'yiladi?", "Eng yaqin minimum orqasiga, undan 5 pip pastga.", "Narx shu minimumdan o'tsa, sotib olishga sabab qolmaydi."],
        short: ["Sotish: stop qayerga qo'yiladi?", "Eng yaqin maksimum orqasiga, undan 5 pip yuqoriga.", "Narx shu maksimumdan o'tsa, sotishga sabab qolmaydi."],
        noise: ["Stop kirishga bitta ATRdan ham yaqin. Nimasi noto'g'ri?", "Uni odatiy shovqin urib ketadi.", "ATR — shamning o'rtacha kengligi. Kirishdan stopgacha kamida bitta ATR kerak."],
        width: ["Stop keragidan ancha uzoqda. Buning nimasi yomon?", "Lot kichrayadi, 1:2 maqsad esa uzoqlashadi.", "Minimum yoki maksimum orqasigacha bo'lgan masofa va 5 pip yetarli, lekin bitta ATRdan kam emas."]
      }
    }
  });

  // ── Правило: зеркало forex_toolkit/stop_placement.py ─────────────────────

  function structureLevel(candles, direction) {
    var sign = direction === "long" ? 1 : -1;
    var depth = candles.map(function (c) { return sign * (direction === "long" ? c.low : c.high); });
    var start = 0;
    for (var i = depth.length - 1 - WING; i >= WING; i--) {
      var around = depth.slice(i - WING, i).concat(depth.slice(i + 1, i + 1 + WING));
      if (depth[i] < Math.min.apply(null, around)) { start = i; break; }
    }
    return sign * Math.min.apply(null, depth.slice(start));
  }

  function gradeStop(candles, stop, atr, direction) {
    var sign = direction === "long" ? 1 : -1;
    var entry = candles[candles.length - 1].close;
    var level = structureLevel(candles, direction);
    var behind = sign * (entry - level) + BUFFER;
    var need = Math.ceil(Math.max(behind, atr));
    var limit = Math.floor(need + atr);
    var pips = sign * (entry - stop);
    return {
      pips: pips, level: level, behind: behind, need: need, limit: limit,
      structure: pips >= behind, noise: pips >= atr, width: pips <= limit
    };
  }

  // Как calc_lots: только вниз, иначе риск больше планового.
  function lots(deposit, pips, pipValue) {
    return Math.floor(deposit * RISK_PCT / 100 / (pips * pipValue) * 100 + 1e-9) / 100;
  }

  // Свеча задела и стоп, и цель — засчитываем стоп: порядок внутри неё неизвестен.
  // Открылась за стопом (гэп) — выходим по открытию. Цель всегда 1:2.
  function play(candles, entryIndex, stop, direction) {
    var sign = direction === "long" ? 1 : -1;
    var entry = candles[entryIndex].close;
    var risk = sign * (entry - stop);
    for (var i = entryIndex + 1; i < candles.length; i++) {
      var c = candles[i];
      if (sign * ((sign > 0 ? c.low : c.high) - stop) <= 0) {
        var gap = Math.min(0, sign * (c.open - stop));
        return { reason: "stop", bars: i - entryIndex, total_r: (gap - risk) / risk };
      }
      if (sign * ((sign > 0 ? c.high : c.low) - entry) >= 2 * risk) {
        return { reason: "take", bars: i - entryIndex, total_r: 2 };
      }
    }
    return {
      reason: "timeout", bars: candles.length - 1 - entryIndex,
      total_r: sign * (candles[candles.length - 1].close - entry) / risk
    };
  }

  window.__fxGradeStop = gradeStop;
  window.__fxStopLots = lots;
  window.__fxStopPlay = play;

  // ── Страница ────────────────────────────────────────────────────────────

  var style = document.createElement("style");
  style.textContent = [
    "#stop-trainer{scroll-margin-top:4rem}",
    ".st-score{font-weight:600;color:var(--md-default-fg-color--light);margin:0}",
    ".st-chart svg{display:block;width:100%;height:auto;border-radius:9px;background:#0d1117;cursor:crosshair}",
    ".st-chart text{font:11px var(--md-code-font-family,monospace);paint-order:stroke;stroke:#0d1117;stroke-width:3px}",
    "#stop-trainer output{display:block;font-weight:700;font-variant-numeric:tabular-nums;margin:.7rem 0 0}",
    "#st-range{width:100%;height:44px;margin:0;accent-color:var(--fx-accent);touch-action:manipulation}",
    "#st-range:focus-visible{outline:2px solid var(--fx-accent);outline-offset:2px}",
    ".st-hint{font-size:.85rem;color:var(--md-default-fg-color--light);margin:.2rem 0 .8rem}",
    "#st-result:focus{outline:none}",
    "#stop-trainer .calc-result ul{list-style:none;margin:0;padding:0}",
    "#stop-trainer .calc-result li{margin:.4rem 0}"
  ].join("");
  document.head.appendChild(style);

  var rounds = [], current = 0, right = 0, total = 0, round = null, result = null;
  var deposit = "1000";

  root.innerHTML = "<p>" + F.escape(T.loading) + "</p>";

  fetch(root.getAttribute("data-src"))
    .then(function (response) {
      if (!response.ok) throw new Error("HTTP " + response.status);
      return response.json();
    })
    .then(function (data) {
      rounds = shuffled((data.episodes || []).map(toRound).filter(Boolean));
      if (!rounds.length) throw new Error("empty");
      start();
    })
    .catch(function () {
      root.innerHTML = '<p class="calc-result calc-error">' + F.escape(T.loadError) + "</p>";
    });

  function shuffled(list) {
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  // Только H1: правило «+5 пипсов» на сайте дано для часового графика.
  // Направление — по тренду, в боковике — через один.
  function toRound(episode, index) {
    if (episode.tf !== "H1") return null;
    var candles = episode.k.map(function (c) {
      return { open: c[0], high: c[1], low: c[2], close: c[3] };
    });
    var known = candles.slice(0, episode.ctx);
    var direction = episode.cat === "u" ? "long" : episode.cat === "d" ? "short"
      : index % 2 ? "short" : "long";
    if (gradeStop(known, 0, episode.atr, direction).need > MAX_NEED_ATR * episode.atr) return null;

    var sign = direction === "long" ? 1 : -1;
    var entry = known[known.length - 1].close;
    var far = Math.max.apply(null, known.map(function (c) {
      return sign * (entry - (sign > 0 ? c.low : c.high));
    }));
    return {
      pair: episode.pair, base: episode.base, pip: episode.pip, atr: episode.atr,
      candles: candles, known: known, direction: direction, sign: sign, entry: entry,
      max: Math.ceil(far + 2 * episode.atr) + BUFFER
    };
  }

  function price(pips) {
    return (round.base + pips * round.pip).toFixed(round.pip >= 0.01 ? 2 : 4);
  }

  function stopAt(pips) { return round.entry - round.sign * pips; }

  function start() {
    round = rounds[current % rounds.length];
    result = null;
    render();
  }

  function render() {
    root.innerHTML = '<div class="calc-widget">' +
      '<p class="st-score" id="st-score">' + F.escape(T.score(right, total)) + "</p>" +
      "<p>" + F.escape(T.setup(round.pair, T.side[round.direction], price(round.entry), T.pips(round.atr))) +
      " <strong>" + F.escape(T.task) + "</strong></p>" +
      '<div class="st-chart" id="st-chart"></div>' +
      // Старт — половина ATR: заведомо рано, и по нему не угадать ответ.
      '<output for="st-range" id="st-value"></output>' +
      '<input type="range" id="st-range" min="1" max="' + round.max + '" step="1" value="' +
      Math.max(1, Math.round(round.atr / 2)) + '" aria-label="' + F.escape(T.task) + '">' +
      '<p class="st-hint">' + F.escape(T.hint) + "</p>" +
      '<div class="calc-row"><label for="st-deposit">' + F.escape(T.deposit) + "</label>" +
      '<input type="number" id="st-deposit" min="1" inputmode="decimal" value="' + F.escape(deposit) + '"></div>' +
      '<button type="button" class="calc-button" id="st-check">' + F.escape(T.check) + "</button>" +
      '<div id="st-result" tabindex="-1"></div>' +
      "<details><summary>" + F.escape(T.table) + "</summary>" + table() + "</details></div>";

    var range = document.getElementById("st-range");
    range.addEventListener("input", draw);
    document.getElementById("st-chart").addEventListener("click", function (event) {
      var box = this.firstChild.getBoundingClientRect();
      if (result || !box.height) return;
      range.value = round.sign * (round.entry - scale().pipsAt((event.clientY - box.top) / box.height * CHART_H));
      draw();
    });
    document.getElementById("st-deposit").addEventListener("input", function () {
      deposit = this.value;
      if (result) document.getElementById("st-lot").textContent = lotText();
    });
    document.getElementById("st-check").addEventListener("click", check);
    draw();
  }

  function draw() {
    var pips = Number(document.getElementById("st-range").value);
    var text = T.stop(price(stopAt(pips)), T.pips(pips));
    document.getElementById("st-value").textContent = text;
    document.getElementById("st-range").setAttribute("aria-valuetext", text);
    document.getElementById("st-chart").innerHTML = chart(pips);
  }

  // До ответа в кадре всё, куда достаёт ползунок; после — ещё и будущие свечи.
  function scale() {
    var shown = result ? round.candles : round.known;
    var edge = stopAt(result ? Math.max(result.grade.pips, result.grade.limit) : round.max);
    var low = Math.min.apply(null, shown.map(function (c) { return c.low; }).concat(edge));
    var high = Math.max.apply(null, shown.map(function (c) { return c.high; }).concat(edge));
    var top = 16, span = CHART_H - 2 * top;
    return {
      shown: shown, low: low, high: high,
      y: function (pips) { return top + (high - pips) / (high - low) * span; },
      pipsAt: function (y) { return high - (y - top) / span * (high - low); }
    };
  }

  function chart(pips) {
    var s = scale();
    var width = Math.max(300, Math.min(760, document.getElementById("st-chart").clientWidth || 360));
    var left = 56, step = (width - left - 8) / round.candles.length;
    var out = [];

    function line(level, color, dash) {
      var y = s.y(level).toFixed(1);
      out.push('<line x1="' + left + '" x2="' + width + '" y1="' + y + '" y2="' + y +
        '" stroke="' + color + '" stroke-width="1.5" stroke-dasharray="' + dash + '"/>');
    }
    // side: 1 — подпись над линией, -1 — под ней.
    function label(text, level, color, side) {
      out.push('<text x="' + (width - 6) + '" text-anchor="end" y="' +
        (s.y(level) + (side > 0 ? -5 : 13)).toFixed(1) + '" fill="' + color + '">' + F.escape(text) + "</text>");
    }

    for (var g = 0; g <= 3; g++) {
      var mark = s.high - (s.high - s.low) * g / 3;
      out.push('<line x1="' + left + '" x2="' + width + '" y1="' + s.y(mark).toFixed(1) + '" y2="' +
        s.y(mark).toFixed(1) + '" stroke="#21262d"/><text x="4" y="' + (s.y(mark) + 4).toFixed(1) +
        '" fill="#9ca3af">' + price(mark) + "</text>");
    }
    if (result) {
      var a = s.y(stopAt(result.grade.need)), b = s.y(stopAt(result.grade.limit));
      out.push('<rect x="' + left + '" width="' + (width - left) + '" y="' + Math.min(a, b).toFixed(1) +
        '" height="' + Math.max(2, Math.abs(a - b)).toFixed(1) + '" fill="#22c55e" fill-opacity=".25"/>');
    }
    s.shown.forEach(function (c, i) {
      var x = left + (i + 0.5) * step, color = c.close >= c.open ? "#2dd4bf" : "#f87171";
      var bodyTop = s.y(Math.max(c.open, c.close)), body = Math.max(1, Math.abs(s.y(c.open) - s.y(c.close)));
      out.push('<g fill="' + color + '" stroke="' + color + '"' + (i >= round.known.length ? ' opacity=".6"' : "") +
        '><line x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + s.y(c.high).toFixed(1) +
        '" y2="' + s.y(c.low).toFixed(1) + '"/><rect stroke="none" x="' + (x - step * 0.35).toFixed(1) + '" width="' +
        (step * 0.7).toFixed(1) + '" y="' + bodyTop.toFixed(1) + '" height="' + body.toFixed(1) + '"/></g>');
    });
    line(round.entry, "#facc15", "6 3");
    label(T.entryLine, round.entry, "#facc15", round.sign);
    line(stopAt(pips), "#fca5a5", "3 2");
    label(T.stopLine, stopAt(pips), "#fca5a5", -round.sign);
    var take = round.entry + round.sign * 2 * pips;
    if (result && take <= s.high && take >= s.low) {
      line(take, "#2dd4bf", "3 2");
      label(T.takeLine, take, "#2dd4bf", -round.sign);
    }
    return '<svg viewBox="0 0 ' + width + " " + CHART_H + '" role="img" aria-label="' +
      F.escape(T.chart + ": " + round.pair + " H1. " + T.stop(price(stopAt(pips)), T.pips(pips))) + '">' +
      out.join("") + "</svg>";
  }

  function table() {
    return '<div class="pt-scroll"><table class="pt-table"><thead><tr>' +
      [T.candle, T.open, T.high, T.low, T.close].map(function (name) {
        return '<th scope="col">' + F.escape(name) + "</th>";
      }).join("") + "</tr></thead><tbody>" +
      round.known.map(function (c, i) {
        return '<tr><th scope="row">' + (i + 1) + "</th>" + [c.open, c.high, c.low, c.close].map(function (v) {
          return "<td>" + price(v) + "</td>";
        }).join("") + "</tr>";
      }).join("") + "</tbody></table></div>";
  }

  function lotText() {
    var money = Number(deposit), pips = result.grade.pips, pipValue = F.pip.usdPerLot(round.pair);
    if (!(money > 0)) return T.noDeposit;
    var lot = lots(money, pips, pipValue);
    return lot >= 0.01
      ? T.lot(lot.toFixed(2), F.money(lot * pips * pipValue))
      : F.pip.depositNote(pips, pipValue, RISK_PCT) + " " + T.cent;
  }

  function outcomeText(pips) {
    var end = play(round.candles, round.known.length - 1, stopAt(pips), round.direction);
    return T.outcome[end.reason](end.bars, (end.total_r > 0 ? "+" : "") + end.total_r.toFixed(2) + "R");
  }

  function check() {
    var pips = Number(document.getElementById("st-range").value);
    var g = gradeStop(round.known, stopAt(pips), round.atr, round.direction);
    var good = g.structure && g.noise && g.width;
    result = { grade: g };
    total++;
    if (good) right++;

    // Карточка — правило, а не этот график: график на карточке не показать.
    var missed = [!g.structure && round.direction, !g.noise && "noise", !g.width && "width"].filter(Boolean);
    var saved = missed.length && window.FXMistakes ? window.FXMistakes.add(missed.map(function (key) {
      var card = T.cards[key];
      return { q: card[0], a: card[1], explain: card[2], src: "stop" };
    })) : 0;
    if (window.fxActivity) window.fxActivity();

    var checks = [
      [g.structure, T.structure(T.level[round.direction], price(g.level), g.structure, T.pips(g.behind))],
      // Доля вниз: 0.98 ATR не должна читаться как «1.0 ATR».
      [g.noise, T.noise(T.pips(pips), (Math.floor(pips / round.atr * 100) / 100).toFixed(2), g.noise)],
      [g.width, T.width(g.width, T.pips(g.need))]
    ];
    document.getElementById("st-score").textContent = T.score(right, total);
    document.getElementById("st-range").disabled = true;
    document.getElementById("st-check").hidden = true;
    document.getElementById("st-result").innerHTML =
      '<div class="calc-result ' + (good ? "calc-ok" : "calc-error") + '"><h4>' + F.escape(good ? T.good : T.bad) + "</h4><ul>" +
      checks.map(function (item) {
        return "<li>" + (item[0] ? "✅ " : "❌ ") + F.escape(item[1]) + "</li>";
      }).join("") + "</ul><p>" + F.escape(T.zone) + '</p><p id="st-lot">' + F.escape(lotText()) + "</p>" +
      (saved ? "<p>" + F.escape(T.mistakes(saved)) + ' <a href="' + F.escape(window.FXMistakes.deckUrl()) + '">' +
        F.escape(T.mistakesLink) + "</a></p>" : "") + "</div>" +
      '<div class="calc-result"><h4>' + F.escape(T.after) + "</h4><p>" + F.escape(T.yours + outcomeText(pips)) + "</p>" +
      (good ? "" : "<p>" + F.escape(T.rule(T.pips(g.need)) + outcomeText(g.need)) + "</p>") +
      "<p>" + F.escape(T.lesson) + "</p></div>" +
      '<button type="button" class="calc-button" id="st-next">' + F.escape(T.next) + "</button>";
    draw();
    // Кнопка проверки исчезла — ставим фокус на разбор: скринридер его прочтёт,
    // а следующий Tab ведёт к «Дальше».
    document.getElementById("st-result").focus({ preventScroll: true });
    document.getElementById("st-next").addEventListener("click", function () {
      current++;
      start();
      root.scrollIntoView({ block: "start" });
      document.getElementById("st-range").focus({ preventScroll: true });
    });
  }
})();
