/*
 * Карточка «поделиться»: PNG 1200×630 с заголовком, плитками и адресом сайта.
 *
 * Общая для кабинета и «Проверь наставника». Страница объявляет её во front
 * matter рядом с виджетом: `widgets: [_share-card, dashboard]`. В глобальные не
 * кладём — она нужна двум страницам, а платили бы за неё все.
 */
(function () {
  "use strict";

  if (!window.FXW) return;
  var F = window.FXW;

  var T = F.pick({
    ru: {
      note: "Образовательный проект — не финансовый совет",
      saved: "Картинка скачана, текст скопирован — вставь их в Telegram.",
      done: "Готово — спасибо, что делишься!"
    },
    en: {
      note: "An educational project — not financial advice",
      saved: "Image downloaded and text copied — paste them into Telegram.",
      done: "Done — thanks for sharing!"
    },
    uz: {
      note: "O'quv loyihasi — moliyaviy maslahat emas",
      saved: "Rasm yuklab olindi, matn nusxalandi — ularni Telegramga joylang.",
      done: "Tayyor — ulashganingiz uchun rahmat!"
    }
  });

  function draw(sum, url, note) {
    var c = document.createElement("canvas");
    c.width = 1200;
    c.height = 630;
    var ctx = c.getContext("2d");
    var font = '-apple-system, "Segoe UI", Roboto, Arial, sans-serif';
    var g = ctx.createLinearGradient(0, 0, 1200, 630);
    g.addColorStop(0, "#0d1117");
    g.addColorStop(1, "#0f2a3d");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1200, 630);
    ctx.strokeStyle = "#2dd4bf";
    ctx.lineWidth = 6;
    ctx.strokeRect(24, 24, 1152, 582);

    ctx.fillStyle = "#5eead4";
    ctx.font = "bold 28px " + font;
    ctx.fillText("📈 Forex Toolkit", 70, 100);

    // Заголовок переносим по словам: «Экзамен … сдан на 90% 🔥» не влезает в строку на UZ.
    ctx.fillStyle = "#ffffff";
    ctx.font = "bold 52px " + font;
    var line = "", y = 180;
    sum.headline.split(" ").forEach(function (w) {
      var test = line ? line + " " + w : w;
      if (line && ctx.measureText(test).width > 1060) { ctx.fillText(line, 70, y); y += 62; line = w; }
      else line = test;
    });
    ctx.fillText(line, 70, y, 1060);

    var tw = 1060 / sum.rows.length;
    sum.rows.forEach(function (r, i) {
      var x = 70 + i * tw;
      ctx.fillStyle = "rgba(45,212,191,0.12)";
      ctx.fillRect(x, 300, tw - 16, 150);
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold 50px " + font;
      ctx.fillText(r[1], x + 20, 378, tw - 56);
      ctx.fillStyle = "rgba(230,237,243,0.75)";
      ctx.font = "22px " + font;
      ctx.fillText(r[0], x + 20, 422, tw - 56);
    });

    if (sum.icons) {
      ctx.font = "38px " + font;
      ctx.fillText(sum.icons, 70, 512, 1060);
    }
    ctx.fillStyle = "#5eead4";
    ctx.font = "bold 24px " + font;
    ctx.fillText(url.replace(/^https?:\/\//, "").replace(/\/$/, ""), 70, 560, 1060);
    ctx.fillStyle = "rgba(230,237,243,0.5)";
    ctx.font = "italic 18px " + font;
    ctx.fillText(note, 70, 590, 1060);
    return c;
  }

  // sum: { headline, rows: [[подпись, значение], …], icons?, text }
  // opts: { url, file, alt, note? } — note заменяет строку внизу карточки.
  F.shareCard = function (out, sum, opts) {
    var canvas = draw(sum, opts.url, opts.note || T.note);
    out.innerHTML = '<img class="fx-share-img" src="' + canvas.toDataURL("image/png") + '" alt="' + F.escape(opts.alt) + '">';
    F.shareCanvas(canvas, opts.file, sum.text + "\n" + opts.url).then(function (how) {
      // Пока открыто меню «Поделиться», карточку могли убрать.
      if (how === "cancelled" || !out.firstChild) return;
      out.insertAdjacentHTML("beforeend", "<p>" + F.escape(how === "shared" ? T.done : T.saved) + "</p>");
    });
  };
})();
