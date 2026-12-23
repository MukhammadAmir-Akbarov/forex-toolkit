/* ==========================================================================
   Forex Toolkit — переключатель письма для узбекской локали: лотин ⇄ кирилл.

   Зачем: весь UZ-контент написан латиницей (o'zbek lotin). Но значительная
   часть аудитории — особенно старшего возраста и из регионов — читает и ищет
   кириллицей. Этот скрипт на лету транслитерирует видимый текст страницы
   лотин→кирилл (и обратно — простым восстановлением оригинала) и запоминает
   выбор в localStorage. Никаких дополнительных файлов контента: один источник
   (латиница), второе письмо генерируется в браузере.

   Важно: это вспомогательная авто-транслитерация, а не выверенная орфография.
   Тикеры, сокращения (ATR, MT5) и результат в R остаются латиницей. Правила —
   в translit-core.js, он грузится только при включении кириллицы.

   Работает только на страницах локали uz. Совместим с document$ (Material).
   ========================================================================== */

(function () {
  "use strict";

  var pageLang = (document.documentElement.lang || "").toLowerCase();

  // Статическая копия /uz-cyrl/: страница УЖЕ кириллица, переключать нечего.
  // Латиницей остаётся только то, что виджеты рисуют в браузере.
  var isCyrlCopy = pageLang === "uz-cyrl";

  // Смотрим на язык, а не на путь: /uz/scam-protection/ — русская страница
  // раздела «Узбекистан», переключатель «Lotin / Кирил» там ни к чему.
  var isUzLocale = pageLang === "uz";

  var STORAGE_KEY = "fx-uz-script"; // "latn" | "cyrl"
  var CORE_URL = new URL("translit-core.js", document.currentScript.src).href;

  /* ----------------------------------------------------------------------
     Обход DOM: собираем текстовые узлы статьи, кроме кода и служебных блоков.
     ---------------------------------------------------------------------- */
  var SKIP_TAGS = { CODE: 1, PRE: 1, SCRIPT: 1, STYLE: 1, KBD: 1, SAMP: 1 };
  var SKIP_CLASS = "fx-no-translit";

  // Список преобразованных узлов: { node, latn } — для восстановления латиницы.
  var converted = [];

  function collectTextNodes(root) {
    var nodes = [];
    var walker = document.createTreeWalker(
      root, NodeFilter.SHOW_TEXT,
      {
        acceptNode: function (node) {
          if (!node.nodeValue || !node.nodeValue.trim()) {
            return NodeFilter.FILTER_REJECT;
          }
          var el = node.parentNode;
          while (el && el !== root) {
            if (el.nodeType === 1) {
              if (SKIP_TAGS[el.tagName]) return NodeFilter.FILTER_REJECT;
              if (el.classList && el.classList.contains(SKIP_CLASS)) {
                return NodeFilter.FILTER_REJECT;
              }
            }
            el = el.parentNode;
          }
          return NodeFilter.FILTER_ACCEPT;
        }
      }
    );
    var n;
    while ((n = walker.nextNode())) nodes.push(n);
    return nodes;
  }

  // Поколение применения: на больших страницах конверсия идёт чанками через
  // requestIdleCallback; если пользователь переключил обратно или сменил
  // страницу, увеличиваем счётчик — незавершённые чанки прекращают работу.
  var applyGen = 0;
  var CHUNK = 400; // узлов за один проход (≈ страница >50 КБ обходится лениво)

  function schedule(fn) {
    if (typeof window.requestIdleCallback === "function") {
      window.requestIdleCallback(fn, { timeout: 200 });
    } else {
      window.setTimeout(fn, 0);
    }
  }

  function convertRange(nodes, start, end) {
    for (var i = start; i < end; i++) {
      var node = nodes[i];
      var latn = node.nodeValue;
      var cyr = window.__fxToCyrillic(latn);
      if (cyr !== latn) {
        converted.push({ node: node, latn: latn });
        node.nodeValue = cyr;
      }
    }
  }

  function applyCyrillic() {
    if (converted.length) return; // уже применено
    var gen = ++applyGen;
    if (window.__fxToCyrillic) return convertArticle(gen);
    var script = document.createElement("script");
    script.src = CORE_URL;
    script.onload = function () { convertArticle(gen); };
    document.head.appendChild(script);
  }

  // Виджеты дописывают текст после нажатий: без этого вывод «Проверь наставника»
  // появлялся бы латиницей среди кириллических подписей.
  var SKIP_SELECTOR = Object.keys(SKIP_TAGS).join(",") + ",." + SKIP_CLASS;
  var watcher = new MutationObserver(function (records) {
    converted = converted.filter(function (item) { return item.node.isConnected; });
    var added = new Set(); // узел может прийти и сам, и внутри родителя
    records.forEach(function (record) {
      if (record.target.closest(SKIP_SELECTOR)) return;
      record.addedNodes.forEach(function (node) {
        if (!node.isConnected) return;
        if (node.nodeType === 3) added.add(node);
        else if (node.nodeType === 1 && !node.matches(SKIP_SELECTOR)) {
          collectTextNodes(node).forEach(function (text) { added.add(text); });
        }
      });
    });
    convertRange(Array.from(added), 0, added.size);
  });

  function convertArticle(gen) {
    var article = document.querySelector(".md-content");
    if (!article || gen !== applyGen) return; // отменено, пока грузились правила
    watcher.observe(article, { childList: true, subtree: true });
    var nodes = collectTextNodes(article);
    if (nodes.length <= CHUNK) {
      convertRange(nodes, 0, nodes.length); // маленькая страница — сразу
      return;
    }
    var i = 0; // большая — лениво, чанками
    (function step() {
      if (gen !== applyGen) return; // отменено
      var end = Math.min(i + CHUNK, nodes.length);
      convertRange(nodes, i, end);
      i = end;
      if (i < nodes.length) schedule(step);
    })();
  }

  function restoreLatin() {
    applyGen++; // отменяем незавершённую ленивую конверсию, если она идёт
    watcher.disconnect();
    for (var i = 0; i < converted.length; i++) {
      converted[i].node.nodeValue = converted[i].latn;
    }
    converted = [];
  }

  function currentMode() {
    try {
      return localStorage.getItem(STORAGE_KEY) === "cyrl" ? "cyrl" : "latn";
    } catch (e) {
      return "latn";
    }
  }

  function setMode(mode) {
    try { localStorage.setItem(STORAGE_KEY, mode); } catch (e) { /* ignore */ }
    if (mode === "cyrl") applyCyrillic();
    else restoreLatin();
    updateToggleUI(mode);
  }

  /* ----------------------------------------------------------------------
     Плавающий переключатель [ Lotin | Кирил ].
     ---------------------------------------------------------------------- */
  var toggleEl = null;

  function buildToggle() {
    if (toggleEl && document.body.contains(toggleEl)) return;
    toggleEl = document.createElement("div");
    toggleEl.className = "fx-script-toggle fx-no-translit";
    toggleEl.setAttribute("role", "group");
    toggleEl.setAttribute("aria-label", "Yozuv: lotin yoki kirill");
    // Подсказка: это машинная транслитерация, а не выверенная орфография.
    var hint = "Avtomatik transliteratsiya — rasmiy imlo emas";
    toggleEl.setAttribute("title", hint);
    toggleEl.innerHTML =
      '<button type="button" data-mode="latn">Lotin</button>' +
      '<button type="button" data-mode="cyrl">Кирил</button>' +
      '<span class="fx-script-hint" aria-hidden="true" title="' + hint + '">ⓘ</span>';
    toggleEl.addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-mode]");
      if (!btn) return;
      setMode(btn.getAttribute("data-mode"));
    });
    document.body.appendChild(toggleEl);
  }

  function updateToggleUI(mode) {
    if (!toggleEl) return;
    var btns = toggleEl.querySelectorAll("button[data-mode]");
    for (var i = 0; i < btns.length; i++) {
      var active = btns[i].getAttribute("data-mode") === mode;
      btns[i].classList.toggle("fx-active", active);
      btns[i].setAttribute("aria-pressed", active ? "true" : "false");
    }
  }

  /* ----------------------------------------------------------------------
     Запуск (с поддержкой мгновенной навигации Material через document$).
     ---------------------------------------------------------------------- */
  function onPageReady() {
    // Сбрасываем состояние от предыдущей страницы (узлы уже заменены).
    converted = [];
    applyGen++;
    watcher.disconnect();
    if (isCyrlCopy) return applyCyrillic();
    if (!isUzLocale) {
      if (toggleEl) { toggleEl.remove(); toggleEl = null; }
      return;
    }
    buildToggle();
    var mode = currentMode();
    if (mode === "cyrl") applyCyrillic();
    updateToggleUI(mode);
  }

  if (typeof window.document$ !== "undefined" && window.document$.subscribe) {
    window.document$.subscribe(onPageReady);
  } else if (document.readyState !== "loading") {
    onPageReady();
  } else {
    document.addEventListener("DOMContentLoaded", onPageReady);
  }
})();
