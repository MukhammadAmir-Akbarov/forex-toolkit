/*
 * Риск разорения: 2000 прогонов одной стратегии с разным порядком сделок.
 * Раньше этот код лежал тремя копиями внутри страниц risk-of-ruin*.md.
 * runMC и id полей (mc-wr, mc-rr…) — часть разметки страницы, не переименовывать.
 */
(function () {
  if (!document.getElementById("mc-canvas-wrap")) return;
  var F = window.FXW;

  var T = F.pick({
    ru: {
      trade: "Номер сделки",
      median: "Медиана",
      invalid: "Заполни все поля корректно. Win Rate: 1–99%, RR > 0, Риск > 0, Сделок ≥ 20.",
      title: function (sims, trades) { return "Монте-Карло: " + sims + " симуляций × " + trades + " сделок"; },
      capital: "Финальный капитал (множитель)",
      capitalRows: ["Среднее", "Медиана", "Худший 5%", "Худший 1%", "Лучший 95%", "Лучший 99%"],
      drawdown: "Максимальная просадка",
      drawdownRows: ["Средняя", "Медианная", "В худших 5% случаев", "В худших 1% случаев"],
      drawdownOdds: "Вероятность просадки",
      ofCases: "случаев",
      outcome: "Вероятность итога",
      outcomeRows: ["Закончить ниже 1.0x (в минусе)", "Закончить ниже 0.5x (−50%)", "Закончить выше 1.5x (+50%)", "Закончить выше 2.0x (+100%)"],
      noEdge: {
        title: "Стратегия в нуле: преимущества нет",
        body: function () { return "Математическое ожидание около 0R на сделку, и это ещё без спреда и комиссии. С ними в среднем выйдет минус. Нужен другой Win Rate или RR, проверенный на своей статистике."; }
      },
      losing: {
        title: "Стратегия убыточна: в среднем ты теряешь на каждой сделке",
        body: function (d) { return "Математическое ожидание " + d.ev + "R на сделку. Чем дольше торговать, тем больше минус, и меньший риск его только растянет. Нужен другой Win Rate или RR, проверенный на своей статистике."; }
      },
      danger: {
        title: "ОПАСНО: больше половины сценариев — убыток",
        body: function (d) {
          return "При риске " + d.risk + "% за сделку и твоих параметрах " + d.loss + "% всех трейдеров заканчивают в минусе за " + d.trades + " сделок. " +
            "Это не невезение — это математика. " +
            (d.half ? "Вероятность потерять половину депозита: " + d.half + "%. " : "") +
            "Реши проблему до того, как торговать реальными деньгами: снизь риск на сделку или проверь стратегию на большем числе сделок.";
        }
      },
      warning: {
        title: "ПРЕДУПРЕЖДЕНИЕ: каждый третий сценарий — убыток",
        body: function (d) {
          return "Стратегия формально прибыльная (EV > 0), но " + d.loss + "% симуляций заканчиваются в минусе за " + d.trades + " сделок. " +
            "Даже с правильной системой риск " + d.risk + "% за сделку даёт просадку ≥30% в " + d.dd30 + "% случаев. " +
            "Рассмотри снижение риска до 0.5–1% — это сделает кривые намного ровнее.";
        }
      },
      fair: {
        title: "Стратегия рабочая, но просадки будут",
        body: function (d) {
          return "Большинство сценариев прибыльные (убыток только в " + d.loss + "% случаев). Медиана: " + d.median + "x. " +
            "Однако жди временные просадки: ≥20% встречается в " + d.dd20 + "% симуляций. " +
            "Психологически это тяжело. Планируй заранее и не паникуй на просадке.";
        }
      },
      good: {
        title: "Хорошие параметры — стратегия устойчива",
        body: function (d) {
          return "Только " + d.loss + "% симуляций закончились в минусе. Медиана капитала: " + d.median + "x за " + d.trades + " сделок. " +
            "Просадка ≥30% встречается лишь в " + d.dd30 + "% случаев. " +
            "Соблюдай дисциплину: эти цифры работают только если ты не нарушаешь правила.";
        }
      }
    },
    en: {
      trade: "Trade number",
      median: "Median",
      invalid: "Please fill all fields correctly. Win Rate: 1–99%, RR > 0, Risk > 0, Trades ≥ 20.",
      title: function (sims, trades) { return "Monte Carlo: " + sims + " simulations × " + trades + " trades"; },
      capital: "Final equity (multiplier)",
      capitalRows: ["Mean", "Median", "Worst 5%", "Worst 1%", "Best 95%", "Best 99%"],
      drawdown: "Maximum drawdown",
      drawdownRows: ["Mean", "Median", "Worst 5% of cases", "Worst 1% of cases"],
      drawdownOdds: "Drawdown probability",
      ofCases: "of cases",
      outcome: "Outcome probability",
      outcomeRows: ["Finish below 1.0x (in loss)", "Finish below 0.5x (−50%)", "Finish above 1.5x (+50%)", "Finish above 2.0x (+100%)"],
      noEdge: {
        title: "Break-even strategy: there is no edge",
        body: function () { return "Expected value is about 0R per trade, and that is before spread and commission. With them the average result is a loss. You need a different Win Rate or RR, proven on your own statistics."; }
      },
      losing: {
        title: "This strategy loses money: on average every trade costs you",
        body: function (d) { return "Expected value is " + d.ev + "R per trade. The longer you trade, the bigger the loss, and a smaller risk only stretches it out. You need a different Win Rate or RR, proven on your own statistics."; }
      },
      danger: {
        title: "DANGER: more than half of the scenarios end in a loss",
        body: function (d) {
          return "With a risk of " + d.risk + "% per trade and your parameters, " + d.loss + "% of all traders finish in the red over " + d.trades + " trades. " +
            "This is not bad luck — it is mathematics. " +
            (d.half ? "Probability of losing half your account: " + d.half + "%. " : "") +
            "Fix the problem before trading real money: reduce risk per trade or test the strategy on more trades.";
        }
      },
      warning: {
        title: "WARNING: one in three scenarios ends in a loss",
        body: function (d) {
          return "The strategy is technically profitable (EV > 0), but " + d.loss + "% of simulations finish in the red over " + d.trades + " trades. " +
            "Even with the right system, a risk of " + d.risk + "% per trade produces a drawdown ≥30% in " + d.dd30 + "% of cases. " +
            "Consider reducing risk to 0.5–1% — this makes the equity curves much smoother.";
        }
      },
      fair: {
        title: "Strategy works, but drawdowns will happen",
        body: function (d) {
          return "Most scenarios are profitable (only " + d.loss + "% of cases end in loss). Median: " + d.median + "x. " +
            "However, expect temporary drawdowns: ≥20% appears in " + d.dd20 + "% of simulations. " +
            "This is psychologically tough. Plan for it in advance and do not panic during a drawdown.";
        }
      },
      good: {
        title: "Good parameters — strategy is robust",
        body: function (d) {
          return "Only " + d.loss + "% of simulations ended in the red. Median equity: " + d.median + "x over " + d.trades + " trades. " +
            "A drawdown ≥30% occurs in only " + d.dd30 + "% of cases. " +
            "Stay disciplined: these numbers only hold if you follow the rules.";
        }
      }
    },
    uz: {
      trade: "Savdo raqami",
      median: "Mediana",
      invalid: "Barcha maydonlarni to'g'ri to'ldiring. Win Rate: 1–99%, RR > 0, Xavf > 0, Savdolar ≥ 20.",
      title: function (sims, trades) { return "Monte-Karlo: " + sims + " simulyatsiya × " + trades + " savdo"; },
      capital: "Yakuniy kapital (ko'paytuvchi)",
      capitalRows: ["O'rtacha", "Mediana", "Eng yomon 5%", "Eng yomon 1%", "Eng yaxshi 95%", "Eng yaxshi 99%"],
      drawdown: "Maksimal cho'kish (drawdown)",
      drawdownRows: ["O'rtacha", "Mediana", "Eng yomon 5% holatda", "Eng yomon 1% holatda"],
      drawdownOdds: "Cho'kish ehtimoli",
      ofCases: "holat",
      outcome: "Yakuniy natija ehtimoli",
      outcomeRows: ["1.0x dan past tugash (zarar)", "0.5x dan past tugash (−50%)", "1.5x dan yuqori tugash (+50%)", "2.0x dan yuqori tugash (+100%)"],
      noEdge: {
        title: "Strategiya nolga teng: ustunlik yo'q",
        body: function () { return "Matematik kutilma har savdoga taxminan 0R, bu hali spred va komissiyasiz. Ular bilan o'rtacha natija zarar bo'ladi. O'z statistikangizda tekshirilgan boshqa Win Rate yoki RR kerak."; }
      },
      losing: {
        title: "Strategiya zararli: o'rtacha har bir savdoda yo'qotasiz",
        body: function (d) { return "Matematik kutilma har savdoga " + d.ev + "R. Qancha ko'p savdo qilsangiz, zarar shuncha katta bo'ladi, kichik risk uni faqat cho'zadi. O'z statistikangizda tekshirilgan boshqa Win Rate yoki RR kerak."; }
      },
      danger: {
        title: "XAVFLI: ssenariylarning yarmidan ko'pi zarar bilan tugaydi",
        body: function (d) {
          return "Savdo boshiga " + d.risk + "% xavf va sizning parametrlaringiz bilan treyderlarning " + d.loss + "% qismi " + d.trades + " ta savdoni zarar bilan tugatadi. " +
            "Bu omadsizlik emas — bu matematika. " +
            (d.half ? "Depozitning yarmini yo'qotish ehtimoli: " + d.half + "%. " : "") +
            "Real pul bilan savdo qilishdan oldin muammoni hal qiling: savdo boshiga xavfni kamaytiring yoki strategiyani ko'proq savdoda sinang.";
        }
      },
      warning: {
        title: "OGOHLANTIRISH: har uchinchi ssenariy — zarar",
        body: function (d) {
          return "Strategiya rasman foydali (EV > 0), lekin simulyatsiyalarning " + d.loss + "% qismi " + d.trades + " ta savdoda zarar bilan tugaydi. " +
            "To'g'ri tizim bilan ham savdo boshiga " + d.risk + "% xavf " + d.dd30 + "% holatda ≥30% cho'kishga olib keladi. " +
            "Xavfni 0.5–1% gacha kamaytirish haqida o'ylab ko'ring — bu egri chiziqlarni ancha tekislaydi.";
        }
      },
      fair: {
        title: "Strategiya ishlayapti, lekin cho'kishlar bo'ladi",
        body: function (d) {
          return "Ko'pchilik ssenariylar foydali (faqat " + d.loss + "% holatda zarar). Mediana: " + d.median + "x. " +
            "Biroq vaqtinchalik cho'kishlarga tayyor bo'ling: ≥20% cho'kish simulyatsiyalarning " + d.dd20 + "% qismida uchraydi. " +
            "Ruhiy jihatdan bu og'ir. Oldindan rejalashtiring va cho'kishda vahimaga tushmang.";
        }
      },
      good: {
        title: "Yaxshi parametrlar — strategiya barqaror",
        body: function (d) {
          return "Simulyatsiyalarning faqat " + d.loss + "% qismi zarar bilan tugadi. Kapital medianasi: " + d.trades + " ta savdoda " + d.median + "x. " +
            "≥30% cho'kish faqat " + d.dd30 + "% holatda uchraydi. " +
            "Intizomni saqlang: bu raqamlar faqat qoidalarni buzmasangiz ishlaydi.";
        }
      }
    }
  });

  /* ─── Константы ─── */
  var N_SIM   = 2000;   // кол-во симуляций
  var N_FAN   = 50;     // кривых на canvas

  /* ─── Одна симуляция (точная копия monte_carlo.py: simulate_one) ─── */
  function simulateOne(nTrades, winRate, rr, risk) {
    var equity  = 1.0;
    var history = [equity];
    var peak    = equity;
    var maxDD   = 0.0;
    for (var i = 0; i < nTrades; i++) {
      if (Math.random() < winRate) {
        equity *= (1 + risk * rr);
      } else {
        equity *= (1 - risk);
      }
      history.push(equity);
      if (equity > peak) peak = equity;
      var dd = (peak - equity) / peak;
      if (dd > maxDD) maxDD = dd;
    }
    return { history: history, maxDD: maxDD };
  }

  /* ─── Перцентиль (линейная интерполяция) ─── */
  function percentile(sorted, p) {
    if (sorted.length === 0) return 0;
    var idx = p / 100 * (sorted.length - 1);
    var lo  = Math.floor(idx);
    var hi  = Math.ceil(idx);
    if (lo === hi) return sorted[lo];
    return sorted[lo] + (sorted[hi] - sorted[lo]) * (idx - lo);
  }

  /* ─── Медиана ─── */
  function median(sorted) { return percentile(sorted, 50); }

  /* ─── Рисуем equity-веер на canvas ─── */
  function drawFan(histories, nTrades) {
    var wrap   = document.getElementById('mc-canvas-wrap');
    var canvas = document.getElementById('mc-canvas');
    wrap.style.display = 'block';

    var W = wrap.clientWidth || 680;
    var H = Math.round(W * 0.42);
    canvas.width  = W;
    canvas.height = H;

    var ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, W, H);

    /* Определяем диапазон Y */
    var allVals = [];
    for (var i = 0; i < histories.length; i++) {
      var h = histories[i];
      for (var j = 0; j < h.length; j++) allVals.push(h[j]);
    }
    var yMin = Math.min.apply(null, allVals);
    var yMax = Math.max.apply(null, allVals);
    yMin = Math.max(0, yMin * 0.95);
    yMax = yMax * 1.05;

    var PAD = { top: 18, right: 18, bottom: 30, left: 46 };
    var plotW = W - PAD.left - PAD.right;
    var plotH = H - PAD.top  - PAD.bottom;

    function xPx(t) { return PAD.left + t / nTrades * plotW; }
    function yPx(v) { return PAD.top  + (1 - (v - yMin) / (yMax - yMin)) * plotH; }

    /* Сетка */
    ctx.strokeStyle = 'rgba(128,128,128,0.15)';
    ctx.lineWidth   = 1;
    for (var g = 0; g <= 4; g++) {
      var gy = PAD.top + g / 4 * plotH;
      ctx.beginPath(); ctx.moveTo(PAD.left, gy); ctx.lineTo(W - PAD.right, gy); ctx.stroke();
    }

    /* Линия y=1.0 (безубыток) */
    ctx.strokeStyle = 'rgba(220,38,38,0.55)';
    ctx.lineWidth   = 1.5;
    ctx.setLineDash([5, 4]);
    var y1 = yPx(1.0);
    ctx.beginPath(); ctx.moveTo(PAD.left, y1); ctx.lineTo(W - PAD.right, y1); ctx.stroke();
    ctx.setLineDash([]);

    /* Подпись безубытка */
    ctx.fillStyle   = 'rgba(220,38,38,0.75)';
    ctx.font        = '11px var(--md-text-font-family, sans-serif)';
    ctx.textAlign   = 'right';
    ctx.fillText('1.0x', PAD.left - 4, y1 + 4);

    /* Фановые кривые */
    ctx.lineWidth = 0.9;
    for (var s = 0; s < histories.length; s++) {
      var h2 = histories[s];
      var fe = h2[h2.length - 1];
      /* Цвет: зелёный если финал >1, красный иначе */
      if (fe >= 1.0) {
        ctx.strokeStyle = 'rgba(59,130,246,0.18)';
      } else {
        ctx.strokeStyle = 'rgba(239,68,68,0.25)';
      }
      ctx.beginPath();
      ctx.moveTo(xPx(0), yPx(h2[0]));
      for (var t = 1; t < h2.length; t++) {
        ctx.lineTo(xPx(t), yPx(h2[t]));
      }
      ctx.stroke();
    }

    /* Медианная кривая */
    var medianCurve = [];
    for (var t2 = 0; t2 <= nTrades; t2++) {
      var col = [];
      for (var si = 0; si < histories.length; si++) col.push(histories[si][t2]);
      col.sort(function(a,b){return a-b;});
      medianCurve.push(median(col));
    }
    ctx.strokeStyle = '#1e40af';
    ctx.lineWidth   = 2.5;
    ctx.beginPath();
    ctx.moveTo(xPx(0), yPx(medianCurve[0]));
    for (var t3 = 1; t3 <= nTrades; t3++) {
      ctx.lineTo(xPx(t3), yPx(medianCurve[t3]));
    }
    ctx.stroke();

    /* Подписи осей */
    ctx.fillStyle = 'rgba(128,128,128,0.8)';
    ctx.font      = '11px var(--md-text-font-family, sans-serif)';
    ctx.textAlign = 'center';
    ctx.fillText(T.trade, PAD.left + plotW / 2, H - 4);
    ctx.textAlign = 'right';
    var steps = 4;
    for (var step = 0; step <= steps; step++) {
      var val = yMin + (yMax - yMin) * step / steps;
      ctx.fillText(val.toFixed(2) + 'x', PAD.left - 6, yPx(val) + 4);
    }

    /* Легенда */
    ctx.font = '11px var(--md-text-font-family, sans-serif)';
    ctx.textAlign = 'left';
    var lx = PAD.left + 8, ly = PAD.top + 14;
    ctx.strokeStyle = '#1e40af'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(lx + 22, ly); ctx.stroke();
    ctx.fillStyle = 'rgba(128,128,128,0.9)';
    ctx.fillText(T.median, lx + 26, ly + 4);
  }

  /* ─── Основная функция ─── */
  window.runMC = function () {
    var wr    = parseFloat(document.getElementById('mc-wr').value)    / 100;
    var rr    = parseFloat(document.getElementById('mc-rr').value);
    var risk  = parseFloat(document.getElementById('mc-risk').value)  / 100;
    var nT    = parseInt(document.getElementById('mc-trades').value, 10);

    var errEl = document.getElementById('mc-result');
    if (isNaN(wr) || isNaN(rr) || isNaN(risk) || isNaN(nT) ||
        wr <= 0 || wr >= 1 || rr <= 0 || risk <= 0 || nT < 20) {
      errEl.style.display = 'block';
      errEl.innerHTML = '<div class="calc-warn">' + T.invalid + '</div>';
      document.getElementById('mc-verdict').style.display = 'none';
      document.getElementById('mc-canvas-wrap').style.display = 'none';
      return;
    }

    /* Прогресс */
    var pbWrap = document.getElementById('mc-pbwrap');
    var pb     = document.getElementById('mc-pb');
    var msg    = document.getElementById('mc-msg');
    pbWrap.style.display = 'block';
    msg.style.display    = 'block';
    pb.style.width       = '0%';

    /* Запускаем симуляцию асинхронно чтобы браузер успел перерисовать прогресс */
    setTimeout(function () {
      var finalEquities = [];
      var drawdowns     = [];
      var fanHistories  = [];      // N_FAN кривых для рисования
      var fanStep       = Math.floor(N_SIM / N_FAN);

      for (var s = 0; s < N_SIM; s++) {
        var res = simulateOne(nT, wr, rr, risk);
        finalEquities.push(res.history[res.history.length - 1]);
        drawdowns.push(res.maxDD);
        if (s % fanStep === 0) fanHistories.push(res.history);

        /* Обновляем прогресс каждые 200 симуляций */
        if (s % 200 === 0) pb.style.width = (s / N_SIM * 100).toFixed(0) + '%';
      }
      pb.style.width       = '100%';
      pbWrap.style.display = 'none';
      msg.style.display    = 'none';

      /* Сортируем для перцентилей */
      var feSort = finalEquities.slice().sort(function(a,b){return a-b;});
      var ddSort = drawdowns.slice().sort(function(a,b){return a-b;});

      var feMean  = finalEquities.reduce(function(a,b){return a+b;},0) / N_SIM;
      var feMed   = median(feSort);
      var feP5    = percentile(feSort, 5);
      var feP1    = percentile(feSort, 1);
      var feP95   = percentile(feSort, 95);
      var feP99   = percentile(feSort, 99);

      var ddMean  = drawdowns.reduce(function(a,b){return a+b;},0) / N_SIM;
      var ddMed   = median(ddSort);
      var ddP95   = percentile(ddSort, 95);
      var ddP99   = percentile(ddSort, 99);

      function pct(arr, fn) {
        var cnt = 0;
        for (var i = 0; i < arr.length; i++) if (fn(arr[i])) cnt++;
        return cnt / arr.length * 100;
      }

      var probLoss   = pct(finalEquities, function(v){return v < 1.0;});
      var probHalf   = pct(finalEquities, function(v){return v < 0.5;});
      var probPlus50 = pct(finalEquities, function(v){return v > 1.5;});
      var probDouble = pct(finalEquities, function(v){return v > 2.0;});

      var probDD10   = pct(drawdowns, function(v){return v >= 0.10;});
      var probDD20   = pct(drawdowns, function(v){return v >= 0.20;});
      var probDD30   = pct(drawdowns, function(v){return v >= 0.30;});
      var probDD50   = pct(drawdowns, function(v){return v >= 0.50;});

      /* Формат числа */
      function f2(v){ return v.toFixed(2); }
      function f1(v){ return v.toFixed(1); }
      function p1(v){ return v.toFixed(1) + '%'; }

      /* Цветовой класс финального результата */
      function resultClass(v) {
        if (v >= 1.5) return 'calc-ok';
        if (v >= 1.0) return 'calc-warn';
        return 'calc-error';
      }

      function head(text, first) {
        return '<tr><td colspan="2"' + (first ? '' : ' style="padding-top:0.7rem"') + '><strong>' + text + '</strong></td></tr>';
      }
      function rows(names, values) {
        return names.map(function (name, i) { return '<tr><td>' + name + '</td><td>' + values[i] + '</td></tr>'; }).join('');
      }

      var html = '<div class="' + resultClass(feMed) + '">'
        + '<h4>' + T.title(N_SIM, nT) + '</h4>'
        + '<table class="calc-table">'
        + head(T.capital, true)
        + rows(T.capitalRows, [feMean, feMed, feP5, feP1, feP95, feP99].map(function (v) { return f2(v) + 'x'; }))
        + head(T.drawdown)
        + rows(T.drawdownRows, [ddMean, ddMed, ddP95, ddP99].map(function (v) { return p1(v * 100); }))
        + head(T.drawdownOdds)
        + rows(['≥ 10%', '≥ 20%', '≥ 30%', '≥ 50%'], [probDD10, probDD20, probDD30, probDD50].map(function (v) { return p1(v) + ' ' + T.ofCases; }))
        + head(T.outcome)
        + rows(T.outcomeRows, [probLoss, probHalf, probPlus50, probDouble].map(p1))
        + '</table></div>';

      errEl.style.display = 'block';
      errEl.innerHTML     = html;

      /* Рисуем веер */
      drawFan(fanHistories, nT);

      /* ─── Вердикт ─── */
      var verdictEl = document.getElementById('mc-verdict');
      verdictEl.style.display = 'block';

      /* Матожидание в R: меньше нуля — стратегия теряет деньги при любом риске */
      var ev = wr * rr - (1 - wr);

      var verdictClass = ev < 0.005 || probLoss >= 50 ? 'bad' : probLoss >= 10 ? 'warn' : 'ok';
      var verdict = Math.abs(ev) < 0.005 ? T.noEdge
        : ev < 0 ? T.losing
        : probLoss >= 50 ? T.danger
        : probLoss >= 30 ? T.warning
        : probLoss >= 10 ? T.fair
        : T.good;

      verdictEl.className = 'mc-verdict ' + verdictClass;
      verdictEl.innerHTML = '<strong>' + verdict.title + '</strong>' + verdict.body({
        ev: ev.toFixed(2), risk: (risk * 100).toFixed(1), trades: nT,
        loss: f1(probLoss), half: probHalf > 10 ? f1(probHalf) : '',
        median: f2(feMed), dd20: f1(probDD20), dd30: f1(probDD30)
      });

      /* Сохраняем последний запрос в localStorage */
      try {
        localStorage.setItem('ftk-mc-last', JSON.stringify({
          wr: wr, rr: rr, risk: risk, nT: nT,
          probLoss: probLoss, feMed: feMed,
          ts: Date.now()
        }));
      } catch(e) {}

    }, 30); /* конец setTimeout */
  }; /* конец runMC */

  /* Сразу показываем результат для значений по умолчанию */
  window.runMC();

})();
