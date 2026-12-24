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

  F.pip = {
    isGold: isGold,
    size: size,
    lotUnits: lotUnits,
    usdPerLot: usdPerLot,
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
})();
