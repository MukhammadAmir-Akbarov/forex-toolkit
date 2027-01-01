const CACHE = "fx-toolkit-v8";
const CORE = [
  "./",
  "./en/",
  "./uz/",
  "./offline/",
  "./en/offline/",
  "./uz/offline/",
  "./forex-guide/",
  "./tools/position-calculator/",
  "./tools/risk-exposure-calculator/",
  "./tools/trade-desk/",
  "./tools/monte-carlo/",
  "./journal/web-journal/",
  "./en/forex-guide/",
  "./en/tools/position-calculator/",
  "./en/tools/risk-exposure-calculator/",
  "./en/tools/trade-desk/",
  "./en/tools/monte-carlo/",
  "./en/journal/web-journal/",
  "./uz/forex-guide/",
  "./uz/tools/position-calculator/",
  "./uz/tools/risk-exposure-calculator/",
  "./uz/tools/trade-desk/",
  "./uz/tools/monte-carlo/",
  "./uz/journal/web-journal/",
  "./stylesheets/extra.css",
  "./stylesheets/calculators.css",
  "./javascripts/widgets/_i18n.js",
  "./javascripts/widgets/_training-queue.js",
  "./javascripts/widgets/_pip-math.js",
  "./javascripts/widgets/position.js",
  "./javascripts/widgets/risk-exposure.js",
  "./javascripts/widgets/trade-desk.js",
  "./javascripts/widgets/strategy-lab.js",
  "./javascripts/widgets/monte-carlo.js",
  "./javascripts/widgets/risk-of-ruin.js",
  "./javascripts/widgets/journal.js",
  "./javascripts/widgets/journal-money.js",
  "./javascripts/widgets/journal-entry.js",
  "./javascripts/widgets/journal-report.js",
  "./javascripts/widgets/account-compare.js",
  "./javascripts/widgets/plan-limits.js",
  "./javascripts/widgets/replay.js",
  "./javascripts/widgets/_share-card.js",
  "./javascripts/widgets/dashboard.js",
  "./javascripts/widgets/_ics.js",
  "./javascripts/widgets/risk-profile.js",
  "./javascripts/widgets/broker-check.js"
];

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(CACHE).then(function (cache) { return cache.addAll(CORE); }));
});

self.addEventListener("message", function (event) {
  if (event.data && event.data.type === "SKIP_WAITING") self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (key) { return key !== CACHE; }).map(function (key) { return caches.delete(key); }));
  }));
  self.clients.claim();
});

// Нажатие на напоминание (javascripts/reminders.js) открывает карточки.
self.addEventListener("notificationclick", function (event) {
  event.notification.close();
  var data = event.notification.data;
  if (data && data.url) event.waitUntil(self.clients.openWindow(data.url));
});

function offlinePage(url) {
  var scope = new URL(self.registration.scope).pathname;
  var relative = url.pathname.slice(scope.length);
  if (relative.indexOf("en/") === 0) return "./en/offline/";
  if (relative.indexOf("uz/") === 0) return "./uz/offline/";
  return "./offline/";
}

self.addEventListener("fetch", function (event) {
  if (event.request.method !== "GET") return;
  var url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;
  if (event.request.mode === "navigate") {
    event.respondWith(fetch(event.request).then(function (response) {
      // Страницу ошибки не запоминаем: без сети она заменила бы рабочую копию.
      if (response.ok) {
        var copy = response.clone();
        caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
      }
      return response;
    }).catch(function () {
      return caches.match(event.request).then(function (cached) {
        return cached || caches.match(offlinePage(url));
      });
    }));
    return;
  }
  event.respondWith(caches.match(event.request).then(function (cached) {
    var update = fetch(event.request).then(function (response) {
      if (response.ok) {
        var copy = response.clone();
        caches.open(CACHE).then(function (cache) { cache.put(event.request, copy); });
      }
      return response;
    }).catch(function () {
      // Скрипты виджетов просят с ?v=<время сборки>, а в CORE они лежат без метки.
      return cached || caches.match(event.request, { ignoreSearch: true });
    });
    return cached || update;
  }));
});
