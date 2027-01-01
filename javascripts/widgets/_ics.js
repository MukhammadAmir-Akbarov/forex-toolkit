/*
 * Напоминания файлом календаря (.ics): сроки по налогу, недельный разбор, карточки.
 *
 * Зачем: сайт без сервера не умеет будить телефон, а календарь умеет. Кнопка —
 * любой элемент с data-ics="declaration | payment | week | cards": в разметке
 * страницы или внутри виджета. Страница подключает файл через `widgets: [_ics]`.
 *
 * В файле всегда одно событие: из нескольких часть календарей берёт только первое.
 * Формат (RFC 5545) проверяет tests/test_calendar_reminders.py.
 */
(function () {
  "use strict";

  if (!window.FXW) return;
  var F = window.FXW;

  var T = F.pick({
    ru: {
      declaration: function (y) { return ["Подать налоговую декларацию за " + y + " год", "Последний день — 1 апреля " + (y + 1) + " года, кабинет my.soliq.uz. Нужен итог за год: прибыли минус убытки. Сроки могут поменяться, сверь их на soliq.uz."]; },
      payment: function (y) { return ["Заплатить налог с дохода за " + y + " год", "Последний день — 1 июня " + (y + 1) + " года, кабинет my.soliq.uz. Сроки могут поменяться, сверь их на soliq.uz."]; },
      week: ["Разбор недели", "15 минут: что двигало рынок на прошлой неделе и что показал твой журнал сделок."],
      cards: ["Повторить карточки", "5 минут: карточки на сегодня."],
      done: "Файл календаря готов. Открой его: телефон предложит добавить событие. Потом проверь, что у события включено напоминание. Ничего не скачалось? Открой страницу в Safari или Chrome, а не внутри Telegram."
    },
    en: {
      declaration: function (y) { return ["File the tax return for " + y, "Last day: April 1, " + (y + 1) + ", at my.soliq.uz. You need the annual result: profits minus losses. Deadlines can change, check them at soliq.uz."]; },
      payment: function (y) { return ["Pay the tax on " + y + " income", "Last day: June 1, " + (y + 1) + ", at my.soliq.uz. Deadlines can change, check them at soliq.uz."]; },
      week: ["Weekly review", "15 minutes: what moved the market last week and what your trading journal showed."],
      cards: ["Review the flashcards", "5 minutes: today's cards."],
      done: "The calendar file is ready. Open it and your phone will offer to add the event. Then check that the event has an alert. Nothing downloaded? Open the page in Safari or Chrome, not inside Telegram."
    },
    uz: {
      declaration: function (y) { return [y + "-yil uchun soliq deklaratsiyasini topshirish", "Oxirgi kun — " + (y + 1) + "-yil 1-aprel, my.soliq.uz kabineti. Yillik yakun kerak: foydalar minus zararlar. Muddatlar o'zgarishi mumkin, soliq.uz saytida tekshiring."]; },
      payment: function (y) { return [y + "-yil daromadi uchun soliqni to'lash", "Oxirgi kun — " + (y + 1) + "-yil 1-iyun, my.soliq.uz kabineti. Muddatlar o'zgarishi mumkin, soliq.uz saytida tekshiring."]; },
      week: ["Hafta tahlili", "15 daqiqa: o'tgan hafta bozorni nima harakatlantirdi va savdo jurnalingiz nimani ko'rsatdi."],
      cards: ["Kartochkalarni takrorlash", "5 daqiqa: bugungi kartochkalar."],
      done: "Taqvim fayli tayyor. Uni oching: telefon hodisani qo'shishni taklif qiladi. Keyin hodisada eslatma yoqilganini tekshiring. Hech narsa yuklanmadimi? Sahifani Telegram ichida emas, Safari yoki Chrome'da oching."
    }
  });

  function pad(n) { return (n < 10 ? "0" : "") + n; }

  // Местное время без пояса: напоминание в 19:00 — это 19:00 на телефоне читателя.
  function stamp(d, withTime) {
    return d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate()) +
      (withTime ? "T" + pad(d.getHours()) + pad(d.getMinutes()) + "00" : "");
  }

  // Ближайшее первое число месяца. Сам день срока ещё не прошёл — как в tax.js.
  function nextFirst(today, month) {
    var late = today.getMonth() > month || (today.getMonth() === month && today.getDate() > 1);
    return new Date(today.getFullYear() + (late ? 1 : 0), month, 1);
  }

  function deadline(kind, due, page) {
    return {
      uid: kind + "-" + due.getFullYear(), text: T[kind](due.getFullYear() - 1), page: page,
      start: due, end: new Date(due.getFullYear(), due.getMonth(), 2),
      // За две недели и накануне, оба раза в 9 утра.
      alarms: ["-P13DT15H", "-PT15H"]
    };
  }

  function repeating(kind, today, daysAhead, hour, minutes, rule, page) {
    var at = function (min) {
      return new Date(today.getFullYear(), today.getMonth(), today.getDate() + daysAhead, hour, min);
    };
    return { uid: kind, text: T[kind], page: page, start: at(0), end: at(minutes), rule: rule, alarms: ["PT0S"] };
  }

  var KINDS = {
    declaration: function (today) { return deadline("declaration", nextFirst(today, 3), "uz/tax-calculator/"); },
    payment: function (today) { return deadline("payment", nextFirst(today, 5), "uz/tax-calculator/"); },
    // Вторник: «Неделя на рынке» пересчитывается в понедельник, часто поздно вечером.
    week: function (today) {
      return repeating("week", today, (9 - today.getDay()) % 7 || 7, 19, 15, "FREQ=WEEKLY;BYDAY=TU", "tools/weekly-review/");
    },
    cards: function (today) { return repeating("cards", today, 1, 20, 5, "FREQ=DAILY", "tools/flashcards/"); }
  };

  function escapeText(value) {
    return value.replace(/[\\;,]/g, "\\$&").replace(/\n/g, "\\n");
  }

  // Не длиннее 75 октетов в строке: кириллица занимает два, резать букву нельзя.
  function fold(line) {
    var out = "", size = 0;
    Array.from(line).forEach(function (ch) {
      var bytes = encodeURIComponent(ch).replace(/%../g, "x").length;
      if (size + bytes > 75) { out += "\r\n "; size = 1; }
      out += ch;
      size += bytes;
    });
    return out;
  }

  function build(kind, now, home) {
    var e = KINDS[kind](now);
    var type = e.rule ? ":" : ";VALUE=DATE:";
    var lines = [
      "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Forex Toolkit//Reminders//RU", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "BEGIN:VEVENT",
      "UID:" + e.uid + "@forex-toolkit",
      "DTSTAMP:" + now.toISOString().replace(/[-:]|\.\d+/g, ""),
      "DTSTART" + type + stamp(e.start, e.rule),
      "DTEND" + type + stamp(e.end, e.rule)
    ];
    if (e.rule) lines.push("RRULE:" + e.rule);
    lines.push("SUMMARY:" + escapeText(e.text[0]),
      "DESCRIPTION:" + escapeText(e.text[1] + "\n" + home + e.page), "URL:" + home + e.page);
    e.alarms.forEach(function (trigger) {
      lines.push("BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + escapeText(e.text[0]),
        "TRIGGER:" + trigger, "END:VALARM");
    });
    lines.push("END:VEVENT", "END:VCALENDAR");
    return lines.map(fold).join("\r\n") + "\r\n";
  }

  window.__fxIcs = function (kind, iso, home) { return build(kind, new Date(iso), home); };

  document.addEventListener("click", function (event) {
    var button = event.target.closest("[data-ics]");
    if (!button) return;
    var kind = button.getAttribute("data-ics");
    var link = document.createElement("a");
    // data:, а не blob: — на iPhone со старой iOS страница внутри другого приложения
    // не умеет скачивать blob: (bugs.webkit.org/show_bug.cgi?id=216918).
    link.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(build(kind, new Date(), F.siteUrl()));
    link.download = kind + ".ics";
    link.click();
    var note = button.parentNode.querySelector(".fx-ics-note");
    if (!note) {
      note = document.createElement("p");
      note.className = "fx-ics-note";
      note.setAttribute("role", "status");
      button.parentNode.appendChild(note);
    }
    note.textContent = T.done;
  });
})();
