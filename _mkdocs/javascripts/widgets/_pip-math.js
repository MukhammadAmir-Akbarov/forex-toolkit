/*
 * Пипс, лот и цена пипса для калькуляторов — то же, что forex_toolkit/fx_math.py.
 * tests/test_pip_math.py сверяет оба файла по всем парам.
 */
(function () {
  "use strict";
  var F = window.FXW;

  var T = F.pick({
    ru: {
      gold: function (pips, pip, move) {
        return "🥇 1 пипс золота здесь — " + pip + " цены: " + pips + " × " + pip + " = " + move +
          " хода. Сверь с терминалом.";
      },
      broker: " Если у брокера пипс — " + F.money(0.01) + ", раздели его число пипсов на 10.",
      deposit: function (risk, sum) {
        return "Чтобы лот 0.01 укладывался в " + risk + "% риска, нужен депозит от " + sum + ".";
      },
      price: {
        title: "Знаешь только цены? Посчитать пипсы по входу и стопу",
        direction: "Направление", long: "Покупка (Long)", short: "Продажа (Short)",
        entry: "Цена входа", stop: "Цена стопа",
        ok: "Стоп в пипсах: ", done: ". Число уже стоит в поле стопа.",
        bad: function (pair) { return "Такие цены не подходят для " + pair + ". Проверь пару, точку в цене и лишние цифры."; },
        unknown: "Для этой пары размер пипса неизвестен. Введи стоп в пипсах.",
        same: "Вход и стоп на одной цене. Стоп ставят на расстоянии от входа.",
        side: "Стоп не с той стороны. При покупке он ниже входа, при продаже — выше."
      }
    },
    en: {
      gold: function (pips, pip, move) {
        return "🥇 One gold pip here is " + pip + " of price: " + pips + " × " + pip + " = a " + move +
          " move. Check it in your terminal.";
      },
      broker: " If your broker counts a pip as " + F.money(0.01) + ", divide its number of pips by 10.",
      deposit: function (risk, sum) {
        return "For 0.01 lot to fit within " + risk + "% risk you need a balance of at least " + sum + ".";
      },
      price: {
        title: "Only have prices? Work out the pips from entry and stop",
        direction: "Direction", long: "Buy (Long)", short: "Sell (Short)",
        entry: "Entry price", stop: "Stop price",
        ok: "Stop in pips: ", done: ". It is already in the stop field.",
        bad: function (pair) { return "These prices do not fit " + pair + ". Check the pair, the decimal point and extra digits."; },
        unknown: "The pip size of this pair is unknown. Enter the stop in pips.",
        same: "Entry and stop are at the same price. A stop sits some distance from the entry.",
        side: "The stop is on the wrong side. It goes below the entry for a buy and above it for a sell."
      }
    },
    uz: {
      gold: function (pips, pip, move) {
        return "🥇 Bu yerda oltinning 1 pipi — narxning " + pip + " ga o'zgarishi: " + pips + " × " + pip + " = " + move +
          " ga harakat. Terminal bilan solishtiring.";
      },
      broker: " Brokeringizda 1 pip " + F.money(0.01) + " bo'lsa, broker ko'rsatgan pip sonini 10 ga bo'ling.",
      deposit: function (risk, sum) {
        return "0.01 lot " + risk + "% xavfga sig'ishi uchun kamida " + sum + " depozit kerak.";
      },
      price: {
        title: "Faqat narxlar bormi? Pipni kirish va stop narxidan hisoblash",
        direction: "Yo'nalish", long: "Sotib olish (Long)", short: "Sotish (Short)",
        entry: "Kirish narxi", stop: "Stop narxi",
        ok: "Stop, pip: ", done: ". Bu son stop maydoniga yozildi.",
        bad: function (pair) { return "Bu narxlar " + pair + " uchun to'g'ri kelmaydi. Juftlikni, narxdagi nuqtani va ortiqcha raqamlarni tekshiring."; },
        unknown: "Bu juftlikning pip o'lchami noma'lum. Stopni pipda kiriting.",
        same: "Kirish va stop bir xil narxda. Stop kirishdan ma'lum masofada turadi.",
        side: "Stop noto'g'ri tomonda. Sotib olishda u kirishdan past, sotishda esa baland turadi."
      }
    }
  });

  // USD за 1 пипс на 1 лот. Копия PIP_VALUE_USD_PER_LOT из fx_math.py.
  var USD_PER_LOT = {
    EURUSD: 10, GBPUSD: 10, AUDUSD: 10, NZDUSD: 10, XAUUSD: 10,
    USDJPY: 6.7, USDCHF: 11.3, USDCAD: 7.3,
    EURJPY: 6.7, GBPJPY: 6.7, EURGBP: 12.7
  };

  function normalize(pair) {
    return String(pair || "").toUpperCase().replace(/[\s/-]/g, "");
  }

  function isGold(pair) {
    return normalize(pair).indexOf("XAU") === 0;
  }

  function size(pair) {
    if (isGold(pair)) return 0.1;
    return normalize(pair).indexOf("JPY") === -1 ? 0.0001 : 0.01;
  }

  // Лот золота — 100 унций, валюты — 100 000 единиц.
  function lotUnits(pair) {
    return isGold(pair) ? 100 : 100000;
  }

  // null — пары нет в таблице: цену пипса читатель берёт у брокера.
  function usdPerLot(pair) {
    // Первые шесть букв: брокеры дописывают к паре своё, например XAUUSDm.
    return USD_PER_LOT[normalize(pair).slice(0, 6)] || null;
  }

  // Наименьший депозит, при котором 0.01 лота не выходит за риск.
  function minDeposit(stopPips, pipValue, riskPct) {
    return Math.ceil(stopPips * pipValue / riskPct - 1e-9);
  }

  // Копия stop_pips из fx_math.py: минус — стоп не с той стороны, ноль — цены совпали.
  // pip — размер пипса, а не пара: у золота каждый брокер считает пипс по-своему.
  function stopPips(pip, direction, entry, stop) {
    var distance = direction === "short" ? stop - entry : entry - stop;
    return Math.round(distance / pip * 100) / 100;
  }

  // «1,0850» и «3,600.50» — так цены пишут на телефоне. Пусто и буквы — не цена.
  function parsePrice(text) {
    var clean = String(text).replace(/\s/g, "");
    return Number(clean.indexOf(".") < 0 ? clean.replace(",", ".") : clean.replace(/,/g, ""));
  }

  // Грубые границы цены. Курс от чужой пары (1.08 при выбранной иене) сжал бы стоп
  // в сто раз, и лот вышел бы огромным. null — размер пипса этой пары мы не знаем.
  function priceRange(pair) {
    if (isGold(pair)) return [500, 50000];
    var code = normalize(pair).slice(0, 6);
    if (!/^(?:EUR|USD|GBP|AUD|NZD|CAD|CHF|JPY){2}$/.test(code)) return null;
    return code.slice(3) === "JPY" ? [20, 1000] : [0.2, 5];
  }

  // Стоп ценой: считает пипсы и пишет их в обычное поле стопа, а дальше работает
  // сам калькулятор. options: pair() и size() — пара и размер пипса, direction —
  // готовое поле направления, если оно на странице есть, watch — поля, после
  // которых пересчитать.
  function priceStop(box, stopInput, options) {
    var id = stopInput.id;
    var P = T.price;
    function price(name, label) {
      return '<label><span>' + label + '</span><input type="text" inputmode="decimal" autocomplete="off" id="' +
        id + name + '"></label>';
    }
    box.innerHTML = '<details><summary>' + P.title + '</summary><div class="fx-price-stop__fields">' +
      (options.direction ? "" : '<label><span>' + P.direction + '</span><select id="' + id + '-direction">' +
        '<option value="long">' + P.long + '</option><option value="short">' + P.short + '</option></select></label>') +
      price("-entry", P.entry) + price("-price", P.stop) +
      '</div><p id="' + id + '-note" aria-live="polite"></p></details>';
    var direction = options.direction || document.getElementById(id + "-direction");
    var entryInput = document.getElementById(id + "-entry");
    var priceInput = document.getElementById(id + "-price");
    var note = document.getElementById(id + "-note");
    var writing = false;

    function sync() {
      note.textContent = "";
      if (!entryInput.value.trim() || !priceInput.value.trim()) return;
      var entry = parsePrice(entryInput.value);
      var stop = parsePrice(priceInput.value);
      var range = priceRange(options.pair());
      var fits = range && [entry, stop].every(function (v) { return v >= range[0] && v <= range[1]; });
      var pips = fits ? stopPips(options.size(), direction.value, entry, stop) : 0;
      if (!range) note.textContent = P.unknown;
      else if (!fits) note.textContent = P.bad(options.pair());
      else if (pips === 0) note.textContent = P.same;
      else if (pips < 0) note.textContent = P.side;
      else note.textContent = P.ok + pips + " (" + entry + " → " + stop + ")" + P.done;
      // При ошибке поле пустое: старый стоп рядом с новыми ценами соврал бы.
      stopInput.value = pips > 0 ? pips : "";
      writing = true;
      stopInput.dispatchEvent(new Event("input", { bubbles: true }));
      writing = false;
    }

    [entryInput, priceInput, direction].concat(options.watch).forEach(function (input) {
      input.addEventListener("input", sync);
    });
    // Стоп вписали руками — цены больше ни при чём.
    stopInput.addEventListener("input", function () {
      if (writing) return;
      entryInput.value = priceInput.value = note.textContent = "";
    });
  }

  F.pip = {
    isGold: isGold,
    size: size,
    lotUnits: lotUnits,
    usdPerLot: usdPerLot,
    priceStop: priceStop,
    // Ход цены в долларах: брокеры считают пипс золота по-разному, а доллары — одинаково.
    // Размер пипса берём из его цены. Кто уже ввёл цену пипса своего брокера, тому
    // делить нельзя: лот вышел бы в 10 раз больше.
    goldNote: function (pips, pipValue) {
      var pip = pipValue / lotUnits("XAUUSD");
      return T.gold(pips, F.money(pip, 4), F.money(pips * pip)) +
        (pipValue === USD_PER_LOT.XAUUSD ? T.broker : "");
    },
    depositNote: function (stopPips, pipValue, riskPct) {
      return T.deposit(riskPct, "$" + F.int(minDeposit(stopPips, pipValue, riskPct)));
    }
  };

  window.__fxPip = function (pair) {
    return { size: size(pair), units: lotUnits(pair), usd: usdPerLot(pair) };
  };
  window.__fxMinDeposit = minDeposit;
  window.__fxStopPips = function (pair, direction, entry, stop) {
    return stopPips(size(pair), direction, entry, stop);
  };
  window.__fxParsePrice = parsePrice;
  window.__fxPriceRange = priceRange;
})();
