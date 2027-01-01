/* Мелкие правки доступности поверх темы Material: чего в ней не хватает, то и
   дописано ниже, причина — рядом с каждой правкой. */
(function () {
  "use strict";

  var SEARCH_LABEL = {
    ru: "Поиск по сайту",
    en: "Search the site",
    uz: "Saytdan qidirish",
  };

  // role="dialog" без имени: axe-правило aria-dialog-name.
  function labelSearchDialog() {
    var search = document.querySelector(".md-search");
    if (!search) return;
    if (search.getAttribute("aria-label")) return;
    var lang = (document.documentElement.lang || "ru").slice(0, 2).toLowerCase();
    search.setAttribute("aria-label", SEARCH_LABEL[lang] || SEARCH_LABEL.ru);
  }

  // Тема ждёт keyup: вставленное и надиктованное слово не искалось.
  document.addEventListener("input", function (event) {
    if (!event.target.matches || !event.target.matches(".md-search__input")) return;
    event.target.dispatchEvent(new Event("keyup", { bubbles: true }));
  });

  // Material совместим с document$ (мгновенная навигация); поддержим и его.
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) {
    window.document$.subscribe(labelSearchDialog);
  } else if (document.readyState !== "loading") {
    labelSearchDialog();
  } else {
    document.addEventListener("DOMContentLoaded", labelSearchDialog);
  }
})();
