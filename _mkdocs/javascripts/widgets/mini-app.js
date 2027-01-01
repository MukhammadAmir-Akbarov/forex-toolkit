/*
 * Мини-приложение (tools/mini-app): помнит поля калькулятора, следит за
 * галочками «Перед сделкой» и подстраивается под Telegram. Лот считает
 * position.js, цену пипса — _pip-math.js.
 *
 * Стоит в `widgets:` первым: сохранённые поля должны встать до первого расчёта.
 * initData (имя и номер человека в Telegram) не читаем: он здесь не нужен.
 */
(function () {
  "use strict";

  var root = document.getElementById("mini-app");
  if (!root || !window.FXW) return;

  var KEY = "forex_tool_settings_v1";
  var FIELDS = ["pc-account", "pc-balance", "pc-risk", "pc-pair", "pc-uzs"];
  var T = window.FXW.pick({
    ru: {
      stop: function () { return "⛔ В расчёте выше есть предупреждение. Сначала исправь его или пропусти сделку."; },
      check: function (done, total) { return "Отмечено " + done + " из " + total + ". Пока пусто хоть в одном пункте, сделку не открывай."; },
      ok: function () { return "✅ Все пункты отмечены. Ставь лот и стоп ровно из расчёта. Прибыль это не обещает: чек-лист только держит риск под контролем."; }
    },
    en: {
      stop: function () { return "⛔ The calculation above has a warning. Fix it first or skip the trade."; },
      check: function (done, total) { return done + " of " + total + " ticked. Do not open the trade while any box is empty."; },
      ok: function () { return "✅ Every box is ticked. Use exactly the lot and stop from the calculation. This does not promise a profit: the checklist only keeps the risk under control."; }
    },
    uz: {
      stop: function () { return "⛔ Yuqoridagi hisobda ogohlantirish bor. Avval uni tuzating yoki savdoni o'tkazib yuboring."; },
      check: function (done, total) { return total + " banddan " + done + " tasi belgilandi. Bitta band bo'sh bo'lsa ham, savdoni ochmang."; },
      ok: function () { return "✅ Hamma bandlar belgilandi. Lot va stopni aynan hisobdagidek qo'ying. Bu foyda va'da qilmaydi: ro'yxat faqat xavfni nazoratda ushlab turadi."; }
    }
  });

  // calc — класс блока с результатом: position.js оставляет его пустым, только
  // когда в расчёте нет ни ошибок, ни предупреждений.
  function status(done, total, calc) {
    if (calc) return "stop";
    return done < total ? "check" : "ok";
  }
  window.__fxMiniStatus = status;

  var form = document.getElementById("ma-form");
  var result = document.getElementById("pc-result");
  var verdict = document.getElementById("ma-verdict");
  var checks = document.getElementById("ma-checks");
  var boxes = Array.prototype.slice.call(checks.querySelectorAll("input"));

  function settings() {
    try {
      var value = JSON.parse(localStorage.getItem(KEY) || "{}");
      return value && typeof value === "object" && !Array.isArray(value) ? value : {};
    } catch (error) {
      return {};
    }
  }

  function restore() {
    var saved = settings().miniApp || {};
    FIELDS.forEach(function (id) {
      if (typeof saved[id] !== "string") return;
      var field = document.getElementById(id);
      var usual = field.value;
      field.value = saved[id];
      // Чужая копия или старая запись: неподходящее значение поле не примет.
      if (!field.validity.valid || (saved[id] && !field.value)) field.value = usual;
    });
  }

  function save() {
    if (!form.checkValidity()) return;
    var all = settings();
    all.miniApp = {};
    FIELDS.forEach(function (id) { all.miniApp[id] = document.getElementById(id).value; });
    try {
      localStorage.setItem(KEY, JSON.stringify(all));
    } catch (error) { /* памяти нет — калькулятор работает и без неё */ }
  }

  function show() {
    var done = boxes.filter(function (box) { return box.checked; }).length;
    var kind = status(done, boxes.length, result.className);
    verdict.className = "fx-result" + (kind === "ok" ? "" : " is-" + kind);
    verdict.textContent = T[kind](done, boxes.length);
  }

  // Другие числа — другая сделка: галочки ставим заново.
  form.addEventListener("input", function () {
    boxes.forEach(function (box) { box.checked = false; });
    save();
    show();
  });
  // При смене типа счёта position.js пересчитывает депозит в «change», уже после «input».
  form.addEventListener("change", save);
  checks.addEventListener("change", show);
  // Курс с сети приходит позже клика, поэтому следим за самим результатом.
  if (window.MutationObserver) {
    new window.MutationObserver(show).observe(result, { attributes: true, attributeFilter: ["class"] });
  }

  function telegram() {
    var app = window.Telegram && window.Telegram.WebApp;
    // Скрипт Telegram загружается и в обычном браузере, там platform — «unknown».
    if (!app || app.platform === "unknown") return;
    function theme() {
      document.body.setAttribute("data-md-color-scheme", app.colorScheme === "dark" ? "slate" : "default");
    }
    theme();
    app.onEvent("themeChanged", theme);
    var close = document.getElementById("ma-close");
    close.hidden = false;
    close.querySelector("button").onclick = function () { app.close(); };
    app.expand();
    app.ready();
  }

  restore();
  show();
  telegram();
  document.getElementById("tg-sdk").addEventListener("load", telegram);
})();
