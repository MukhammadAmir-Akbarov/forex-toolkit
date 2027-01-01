/*
 * Виджет торговых сессий + живые часы — общий для всех локалей.
 * Сессии заданы в местном времени биржи, переводит их Intl, поэтому летнее время
 * учитывается само; часы показываются в выбранном пользователем поясе.
 * Локаль из <html lang>.
 */
(function () {
  if (!document.getElementById("ts-widget")) return;
  var F = window.FXW;

  var T = F.pick({
    ru: {
      sydney: "🇦🇺 Сидней",
      tokyo: "🇯🇵 Токио",
      london: "🇬🇧 Лондон",
      newyork: "🇺🇸 Нью-Йорк",
      open: "🟢 открыта",
      closed: "⚪ закрыта",
      overlap: "🔥 Лондон + Нью-Йорк открыты одновременно — лучшее окно для мажоров (узкие спреды, максимум объёма).",
      weekend: "💤 Сейчас выходные — рынок forex закрыт. Откроется в понедельник (азиатская сессия).",
    },
    en: {
      sydney: "🇦🇺 Sydney",
      tokyo: "🇯🇵 Tokyo",
      london: "🇬🇧 London",
      newyork: "🇺🇸 New York",
      open: "🟢 open",
      closed: "⚪ closed",
      overlap: "🔥 London + New York are open at the same time — the best window for majors (tight spreads, peak volume).",
      weekend: "💤 It's the weekend — the forex market is closed. It reopens Monday (Asian session).",
    },
    uz: {
      sydney: "🇦🇺 Sidney",
      tokyo: "🇯🇵 Tokio",
      london: "🇬🇧 London",
      newyork: "🇺🇸 Nyu-York",
      open: "🟢 ochiq",
      closed: "⚪ yopiq",
      overlap: "🔥 London + Nyu-York bir vaqtda ochiq — majorlar uchun eng yaxshi oyna (tor spredlar, maksimal hajm).",
      weekend: "💤 Hozir dam olish kunlari — forex bozori yopiq. Dushanba (Osiyo sessiyasi) ochiladi.",
    },
  });

  // Часы работы — местные для каждой биржи.
  var SESSIONS = [
    { name: T.sydney, tz: "Australia/Sydney", open: 8, close: 17 },
    { name: T.tokyo, tz: "Asia/Tokyo", open: 9, close: 18 },
    { name: T.london, tz: "Europe/London", open: 8, close: 17 },
    { name: T.newyork, tz: "America/New_York", open: 8, close: 17 },
  ];

  // День недели и час (с долями) в заданном поясе.
  function local(tz, now) {
    var p = {};
    new Intl.DateTimeFormat("en-US", {
      timeZone: tz, weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23",
    }).formatToParts(now).forEach(function (x) { p[x.type] = x.value; });
    return { day: p.weekday, h: +p.hour + p.minute / 60 };
  }

  // Пояс браузера, если он есть в списке; иначе остаётся Ташкент из разметки.
  var select = document.getElementById("ts-tz");
  var mine = Intl.DateTimeFormat().resolvedOptions().timeZone;
  if (Array.prototype.some.call(select.options, function (o) { return o.value === mine; })) {
    select.value = mine;
  }

  function tick() {
    var tz = select.value;
    var now = new Date();

    // Часы в выбранном поясе.
    try {
      document.getElementById("ts-clock").textContent = new Intl.DateTimeFormat(F.numLocale, {
        timeZone: tz,
        weekday: "short",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
        hour12: false,
      }).format(now);
    } catch (e) {
      document.getElementById("ts-clock").textContent = now.toUTCString();
    }

    // Выходные: forex закрыт с пятницы 17:00 до воскресенья 17:00 по Нью-Йорку.
    var ny = local("America/New_York", now);
    var weekend =
      ny.day === "Sat" || (ny.day === "Sun" && ny.h < 17) || (ny.day === "Fri" && ny.h >= 17);
    var opened = SESSIONS.map(function (s) {
      var at = local(s.tz, now);
      return !weekend && at.day !== "Sat" && at.h >= s.open && at.h < s.close;
    });

    var grid = document.getElementById("ts-sessions");
    grid.innerHTML = SESSIONS.map(function (s, i) {
      return (
        '<div class="pc-result-row"><span>' +
        s.name +
        "</span><span>" +
        (opened[i] ? T.open : T.closed) +
        "</span></div>"
      );
    }).join("");

    var warnings = document.getElementById("ts-warnings");
    if (weekend) {
      warnings.innerHTML = '<div class="pc-warn pc-info">' + T.weekend + "</div>";
    } else if (opened[2] && opened[3]) {
      warnings.innerHTML = '<div class="pc-warn" style="background:rgba(34,197,94,0.1);border-left-color:#22c55e;">' + T.overlap + "</div>";
    } else {
      warnings.innerHTML = "";
    }
  }

  select.addEventListener("change", tick);
  tick();
  setInterval(tick, 1000);
})();
