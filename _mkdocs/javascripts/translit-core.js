/* Транслитерация лотин → кирилл для узбекских страниц: таблицы и правила.

   Отдельным файлом, потому что нужна только тем, кто включил кириллицу:
   translit.js подгружает её по нажатию, а русские и английские страницы не
   качают. hooks/translit_cyrl.py повторяет эти правила при сборке /uz-cyrl/ и
   берёт отсюда список KEEP; расхождение ловит tests/test_translit_cyrl.py. */
(function () {
  "use strict";

  /* ----------------------------------------------------------------------
     Таблицы транслитерации лотин → кирилл.
     Многобуквенные сочетания обрабатываются раньше одиночных букв.
     o' / g' с любым видом апострофа сначала схлопываются в ў / ғ
     отдельным проходом, чтобы не конфликтовать с «yo», «ya» и т.п.
     ---------------------------------------------------------------------- */
  var MAP2 = {
    "sh": "ш", "ch": "ч",
    "yo": "ё", "yu": "ю", "ya": "я", "ye": "е"
  };
  var MAP1 = {
    "a": "а", "b": "б", "c": "с", "d": "д", "f": "ф", "g": "г",
    "h": "ҳ", "i": "и", "j": "ж", "k": "к", "l": "л", "m": "м",
    "n": "н", "o": "о", "p": "п", "q": "қ", "r": "р", "s": "с",
    "t": "т", "u": "у", "v": "в", "w": "в", "x": "х", "y": "й", "z": "з"
  };

  /* «ts» — это «ц» только в заимствованиях: litsenziya, matritsa, funktsiya. На
     стыке с узбекским окончанием это две буквы: ketsa → кетса, aytsin → айтсин,
     sifatsiz → сифатсиз, davlatshunos → давлатшунос. */
  var TSE = /(matri|shvey|\bpi)ts(?=a)|ts(?=[eouy]|i(?!z|n(?:lar|mi)?(?![a-z])))/gi;

  /* Все варианты апострофа (ASCII, модификаторы, типографские) → один ' */
  var APOS = /[ʻʼ‘’`´′']/g;

  /* Что остаётся латиницей: куски регулярки, один на строку смысла. Список
     читает и Python, поэтому это чистый JSON: двойные кавычки, без комментариев
     внутри и без обратных слэшей.
       1) коды валют и пары из них; 2) результат в R; 3) коды с цифрой (MT5, H1,
       EMA50, 6E); 4) сокращение с C (не CH) или W — таких букв в узбекском нет;
       5) остальные сокращения. Узбекские слова заглавными (KERAK, LOT, FRS)
       сюда не вносить: их перевод и есть смысл кириллицы. */
  var KEEP = [
    "(?:USDT|USDC|USD|EUR|JPY|GBP|CHF|AUD|CAD|NZD|UZS|RUB|KZT|CNY|TRY|ZAR|MXN|BRL|XAU|XAG|BTC|ETH){1,2}",
    "[0-9]+R", "(?:R|[0-9]+[A-Z])(?![a-z])",
    "[A-Z]+[0-9]+", "P2P", "2FA",
    "(?=[A-Z]{2})[A-Z]*(?:W|C(?!H))[A-Z]*(?![a-z])",
    "S&P", "P&L", "S/L", "T/P", "S/R", "CySEC", "BoE", "BoJ", "BoC", "PBoC",
    "ADP", "AI", "AMD", "AP", "API", "ARM", "ATAS", "ATM", "ATR", "BE", "BIS", "BND", "BUY", "BVI", "BY",
    "DD", "DFSA", "DOGE", "DOM", "DST", "DXY", "EA", "EBS", "EMA", "EN", "ESMA", "ETF", "EU", "EV",
    "FAQ", "FINMA", "FOMO", "FP", "FSA", "FTX", "FVG", "FX", "GDP", "HF", "HFT", "HH", "HL", "HODL", "HTML", "HTTP",
    "HUMO", "HVN", "HYIP", "IBKR", "ID", "IG", "IP", "JS", "JSON", "LH", "LL", "LMAX", "LP", "LVN",
    "MA", "MIT", "MLM", "MM", "MN", "MTF", "NASDAQ", "NFA", "NFP", "NY", "OANDA", "OBS", "OKX", "PAMM", "PDF", "PEPE", "PF",
    "PMI", "PNG", "PPI", "PPP", "PR", "QE", "QQQ", "RAM", "RBA", "RBNZ", "RDP", "README", "ROI", "RR", "RSI", "RU",
    "SELL", "SHIB", "SL", "SMA", "SNB", "SPX", "SPY", "SSD", "SSH", "STP", "SVG", "TF", "TP", "TV", "TXID",
    "UBS", "UK", "URL", "US", "UTC", "UZ", "VAH", "VAL", "VIP", "VISA", "VIX", "VOO", "VPN", "VPS", "VT", "VTI", "VXUS", "XM"
  ];
  /* После кода может идти только узбекский суффикс: MT5dagi, VPS'ga. Просмотр
     назад (?<!) не используем — его нет в старых Safari. */
  var LATIN = new RegExp(
    "(^|[^A-Za-z0-9'])(" + KEEP.join("|") + ")(?='?[a-z']*(?![A-Za-z0-9']))"
  );

  function isLatinLetter(ch) {
    return /[A-Za-z]/.test(ch);
  }

  /* Применяем регистр исходного латинского токена к кириллическому выводу. */
  function applyCase(src, out) {
    if (src === src.toLowerCase()) return out; // нет заглавных
    var allUpper = src === src.toUpperCase();
    if (allUpper && src.length > 1) return out.toUpperCase();
    return out.charAt(0).toUpperCase() + out.slice(1);
  }

  function toCyrillic(text) {
    if (!text) return text;

    // Куски идут тройками: текст, символ перед кодом, код. Код не трогаем.
    var parts = text.replace(APOS, "'").split(LATIN);
    var out = "";
    for (var i = 0; i < parts.length; i++) {
      out = i % 3 === 2 ? out + parts[i] : appendCyrillic(out, parts[i]);
    }
    return out;
  }
  window.__fxToCyrillic = toCyrillic;

  function appendCyrillic(out, text) {
    // 1) Схлопываем o'/g' в ў/ғ и заимствованное ts в ц с учётом регистра.
    var s = text.replace(/([OoGg])'/g, function (_m, l) {
      if (l === "o") return "ў";
      if (l === "O") return "Ў";
      if (l === "g") return "ғ";
      return "Ғ";
    }).replace(TSE, function (m, stem) {
      return (stem || "") + applyCase(m.slice(-2), "ц");
    });

    // 2) Токенайзер с приоритетом двухбуквенных сочетаний.
    var i = 0;
    var n = s.length;
    while (i < n) {
      var ch = s[i];

      if (!isLatinLetter(ch)) {
        // tutuq belgisi (одиночный апостроф) → ъ, но не перед суффиксом кода
        // (VPS'ga); прочие символы как есть.
        out += ch === "'" && !/[A-Za-z0-9]$/.test(out) ? "ъ" : ch;
        i += 1;
        continue;
      }

      var two = s.substr(i, 2);
      var twoLower = two.toLowerCase();
      if (two.length === 2 && MAP2[twoLower]) {
        out += applyCase(two, MAP2[twoLower]);
        i += 2;
        continue;
      }

      var lower = ch.toLowerCase();
      var cyr;
      if (lower === "e") {
        // e в начале слова → э, внутри слова → е.
        var prev = out.length ? out[out.length - 1] : "";
        var atWordStart = prev === "" || !/[А-Яа-яЎўҒғҚқҲҳ]/.test(prev);
        cyr = atWordStart ? "э" : "е";
      } else {
        cyr = MAP1[lower];
      }

      if (cyr) {
        out += applyCase(ch, cyr);
      } else {
        out += ch; // незнакомая латинская буква — оставляем
      }
      i += 1;
    }
    return out;
  }
})();
