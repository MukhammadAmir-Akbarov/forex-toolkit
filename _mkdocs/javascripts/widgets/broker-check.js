/*
 * Проверка брокера — веб-версия tools/broker_check.py.
 *
 * Зачем: аудитория теряет деньги не на плохих сделках, а на конторах, из
 * которых нельзя вывести средства. CLI-версия умела строить ссылки на реестры
 * регуляторов, но жила за установкой Python.
 *
 * Ссылки на списки предупреждений, реестры и историческая база лицензий обязаны совпадать с
 * tools/broker_check.py — это проверяет tests/test_broker_check_widget.py.
 * Сам HTTP-запрос к регулятору из браузера невозможен (CORS) и не нужен:
 * решение принимает человек, открыв официальный реестр.
 */
(function () {
  "use strict";

  var root = document.getElementById("broker-check-widget");
  if (!root || !window.FXW) return;

  var F = window.FXW;

  // Ключи и URL — копия REGULATORS из tools/broker_check.py.
  var REGULATORS = [
    { id: "FCA", flag: "🇬🇧", search: "https://register.fca.org.uk/s/search?q={name}&type=Companies" },
    { id: "CySEC", flag: "🇨🇾", search: "https://www.cysec.gov.cy/en-GB/entities/investment-firms/cypriot/" },
    { id: "ASIC", flag: "🇦🇺", search: "https://connectonline.asic.gov.au/RegistrySearch/faces/landing/SearchRegisters.jspx?searchText={name}" },
    { id: "NFA", flag: "🇺🇸", search: "https://www.nfa.futures.org/BasicNet/" },
    { id: "FINMA", flag: "🇨🇭", search: "https://www.finma.ch/en/finma-public/authorised-institutions-individuals-and-products/" }
  ];

  // Копия WARNING_LISTS. {name} стоит только там, где сайт ищет по имени из адреса.
  var WARNINGS = [
    { id: "IOSCO I-SCAN", flag: "🌍", search: "https://www.iosco.org/i-scan/?Keywords={name}" },
    { id: "FCA Warning List", flag: "🇬🇧", search: "https://www.fca.org.uk/consumers/warning-list-unauthorised-firms" },
    { id: "CySEC Non Approved Domains", flag: "🇨🇾", search: "https://www.cysec.gov.cy/en-GB/investor-protection/non-approved-domains/" },
    { id: "FSMA Warnings", flag: "🇧🇪", search: "https://www.fsma.be/en/warnings/companies-operating-unlawfully-in-belgium?field_ct_company_name_value={name}" },
    { id: "CFTC RED List", flag: "🇺🇸", search: "https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm?combine={name}" }
  ];

  // Копия KNOWN_BROKERS: исторические ориентиры, а не текущий статус.
  var KNOWN = {
    "exness": ["FCA: Exness (UK) Ltd — №730729", "CySEC: Exness (Cy) Ltd — №178/12", "FSA Seychelles — менее жёсткий регулятор"],
    "ic markets": ["ASIC: IC Markets Ltd — №335692", "CySEC: IC Markets EU — №362/18"],
    "pepperstone": ["FCA: Pepperstone Ltd — №684312", "ASIC: Pepperstone Group Ltd — №414530", "CySEC: Pepperstone EU — №388/20"],
    "fxpro": ["FCA: FxPro UK Ltd — №509956", "CySEC: FxPro Financial Services — №078/07"],
    "tickmill": ["FCA: Tickmill UK Ltd — №717270", "CySEC: Tickmill Europe — №278/15", "FSCA: Tickmill SA — FSP 49464"],
    "fp markets": ["ASIC: First Prudential Markets — №286354", "CySEC: FP Markets EU — №371/18"]
  };

  var T = F.pick({
    ru: {
      label: "Название брокера", placeholder: "например, IC Markets",
      check: "Проверить", need: "Введи название брокера.",
      warnTitle: "Сначала — списки предупреждений",
      warnIntro: "Сюда регуляторы вносят фирмы, которые работают без разрешения или притворяются другими. Нажми кнопку — откроется официальный сайт.",
      warnPaste: "FCA и CySEC не берут название из ссылки: скопируй его и вставь в поиск на странице. У CySEC в списке адреса сайтов, а не названия.",
      copy: "Скопировать название", copied: "Скопировано", copyFail: "Не вышло. Введи название сам",
      warnFound: "Нашёл фирму — сверь адрес сайта: в списки попадают и подделки под честные компании. Адрес совпал — деньги не вноси.",
      warnAbsent: "Нет в списке — ещё не значит безопасно. Мошенники меняют имена быстрее, чем списки обновляются. Попробуй другие написания и адрес сайта, потом проверь лицензию ниже.",
      warnPrivate: "Название остаётся на этой странице. Регулятор увидит его, только когда ты откроешь ссылку.",
      registries: "Теперь открой реестры и найди брокера сам",
      typeName: " — название введи в поиск на странице",
      knownTitle: "Есть в справочнике проекта",
      knownNote: "Это исторические ориентиры, а не текущий статус. Лицензию могли отозвать — проверь по ссылкам выше.",
      unknownTitle: "Брокера нет в справочнике",
      unknownNote: "Это ничего не говорит о его честности — справочник маленький. Проверь по реестрам сами.",
      likeTitle: function (name) { return "Похоже на «" + name + "», но название не совпадает"; },
      likeNote: "Мошенники копируют имена известных брокеров. Сверь в реестре точное название, номер лицензии и адрес сайта.",
      flagsTitle: "Красные флаги — отметь всё, что узнаёшь",
      flags: [
        "Обещают гарантированную прибыль или «доход без риска»",
        "Торопят внести деньги сегодня, дают бонус за срочность",
        "Не отвечают прямо, к какому юрлицу подключается мой счёт",
        "Вывод средств откладывают или просят внести ещё для вывода",
        "Нашёл их через рекламу с дорогими машинами или «сигналами»",
        "Менеджер сам предлагает сделки или доступ к моему счёту",
        "Лицензия только офшорная, а сайт говорит о европейском регуляторе"
      ],
      verdictNone: "Явных красных флагов нет. Всё равно проверь лицензию в реестре и начни с минимальной суммы.",
      verdictSome: "Есть тревожные признаки. Не вноси деньги, пока не проверишь лицензию в официальном реестре.",
      verdictMany: "Очень похоже на схему по отъёму денег. Настоятельно не вноси средства.",
      swapTitle: "Исламский (своп-фри) счёт",
      swapNeed: "Мне нужен счёт без свопа",
      swapIntro: "«Своп-фри» не значит «бесплатно»: брокер убирает своп, но обычно возвращает издержку через спред, разовую плату за статус или потолок дней. Это перераспределение расходов, а не их исчезновение. Проверь всё до открытия счёта:",
      swapItems: [
        "Прочитал условия своп-фри на сайте брокера: с какого дня и какая плата",
        "Сравнил спред обычного и исламского счёта по своим парам",
        "Проверил, нет ли «потолка дней», после которого своп всё-таки начислят",
        "Убедился, что нет разовой комиссии за статус или повышенной комиссии за лот",
        "Сначала выбрал регулируемого брокера (FCA/CySEC/ASIC), и только потом исламский счёт у него"
      ],
      swapDone: "Все пункты проверены — теперь ты знаешь реальную цену этого счёта.",
      swapLeft: function (n) {
        return "Осталось проверить пунктов: " + n + ". Без этого настоящую стоимость счёта не увидеть.";
      },
      askTitle: "Спроси у брокера один вопрос",
      ask: "«К какому юрлицу подключается мой счёт и какой у него регулятор?» Уклончивый ответ — сам по себе красный флаг: у крупных брокеров обычно несколько компаний, и клиентов из СНГ часто подключают к офшорной, где защиты почти нет."
    },
    en: {
      label: "Broker name", placeholder: "for example, IC Markets",
      check: "Check", need: "Enter the broker name.",
      warnTitle: "First, the warning lists",
      warnIntro: "Regulators put firms here that work without permission or pretend to be someone else. Press a button to open the official site.",
      warnPaste: "FCA and CySEC do not take the name from the link: copy it and paste it into the search on the page. CySEC lists website addresses, not names.",
      copy: "Copy the name", copied: "Copied", copyFail: "That failed. Type the name yourself",
      warnFound: "Found the firm? Compare the website address: the lists also contain fakes of honest companies. If the address matches, do not deposit.",
      warnAbsent: "Not on a list does not mean safe. Scammers change names faster than the lists are updated. Try other spellings and the website address, then check the licence below.",
      warnPrivate: "The name stays on this page. A regulator sees it only when you open the link.",
      registries: "Now open the registries and look the broker up yourself",
      typeName: " — type the name into the search on the page",
      knownTitle: "Listed in the project reference",
      knownNote: "These are historical reference points, not current status. A licence can be withdrawn — check the links above.",
      unknownTitle: "Not in the reference list",
      unknownNote: "That says nothing about honesty — the list is small. Check the registries yourself.",
      likeTitle: function (name) { return "Looks like “" + name + "”, but the name does not match"; },
      likeNote: "Scammers copy the names of well-known brokers. Compare the exact name, licence number and website address in the registry.",
      flagsTitle: "Red flags — tick everything you recognise",
      flags: [
        "They promise guaranteed profit or income without risk",
        "They rush you to deposit today, with a bonus for hurrying",
        "They will not say plainly which legal entity holds my account",
        "Withdrawals get delayed, or they ask for another deposit to release one",
        "I found them through adverts with expensive cars or paid signals",
        "A manager offers to trade for me or wants access to my account",
        "The licence is offshore only, while the site talks about an EU regulator"
      ],
      verdictNone: "No obvious red flags. Still verify the licence in a registry and start with a minimal amount.",
      verdictSome: "There are warning signs. Do not deposit until you have verified the licence in an official registry.",
      verdictMany: "This looks a lot like a scheme to take your money. Strongly do not deposit.",
      swapTitle: "Islamic (swap-free) account",
      swapNeed: "I need an account without swap",
      swapIntro: "\"Swap-free\" does not mean free: the broker removes the swap but usually recovers the cost through the spread, a one-off status fee or a day cap. It redistributes the cost rather than removing it. Check all of this before opening the account:",
      swapItems: [
        "I read the swap-free terms on the broker site: from which day and at what fee",
        "I compared the spread on the regular and the Islamic account for my pairs",
        "I checked for a day cap after which swap is charged anyway",
        "I confirmed there is no one-off status fee or higher commission per lot",
        "I picked a regulated broker first (FCA/CySEC/ASIC), and only then its Islamic account"
      ],
      swapDone: "Everything checked — you now know what this account really costs.",
      swapLeft: function (n) {
        return "Still to check: " + n + ". Without it the real cost of the account stays hidden.";
      },
      askTitle: "Ask the broker one question",
      ask: "\"Which legal entity holds my account and who regulates it?\" An evasive answer is itself a red flag: large brokers usually have several companies, and clients from our region are often attached to an offshore one with almost no protection."
    },
    uz: {
      label: "Broker nomi", placeholder: "masalan, IC Markets",
      check: "Tekshirish", need: "Broker nomini kiriting.",
      warnTitle: "Avval — ogohlantirish ro'yxatlari",
      warnIntro: "Regulyatorlar bu yerga ruxsatsiz ishlaydigan yoki o'zini boshqa kompaniya qilib ko'rsatadigan firmalarni kiritadi. Tugmani bossangiz, rasmiy sayt ochiladi.",
      warnPaste: "FCA va CySEC nomni havoladan olmaydi: uni nusxalab, sahifadagi qidiruvga qo'ying. CySEC ro'yxatida nomlar emas, sayt manzillari turadi.",
      copy: "Nomni nusxalash", copied: "Nusxalandi", copyFail: "Bo'lmadi. Nomni o'zingiz yozing",
      warnFound: "Firmani topdingizmi? Sayt manzilini solishtiring: ro'yxatlarda halol kompaniyalarning soxta nusxalari ham bor. Manzil mos kelsa, pul kiritmang.",
      warnAbsent: "Ro'yxatda yo'qligi hali xavfsiz degani emas. Firibgarlar nomini ro'yxatlar yangilanishidan tezroq almashtiradi. Boshqa yozilishlarini va sayt manzilini ham qidirib ko'ring, keyin quyida litsenziyani tekshiring.",
      warnPrivate: "Nom shu sahifada qoladi. Regulyator uni faqat havolani ochganingizda ko'radi.",
      registries: "Endi reyestrlarni oching va brokerni o'zingiz qidiring",
      typeName: " — nomni sahifadagi qidiruvga kiriting",
      knownTitle: "Loyiha ma'lumotnomasida bor",
      knownNote: "Bu tarixiy ma'lumot, hozirgi holat emas. Litsenziya bekor qilingan bo'lishi mumkin — yuqoridagi havolalar orqali tekshiring.",
      unknownTitle: "Ma'lumotnomada yo'q",
      unknownNote: "Bu uning halolligi haqida hech nima demaydi — ro'yxat kichik. Reyestrlardan o'zingiz tekshiring.",
      likeTitle: function (name) { return "«" + name + "» nomiga o'xshaydi, lekin aynan o'zi emas"; },
      likeNote: "Firibgarlar taniqli brokerlar nomidan nusxa oladi. Reyestrdan aniq nomni, litsenziya raqamini va sayt manzilini solishtiring.",
      flagsTitle: "Qizil bayroqlar — tanish bo'lganini belgilang",
      flags: [
        "Kafolatlangan foyda yoki \"risksiz daromad\" va'da qilishadi",
        "Bugun pul kiritishga shoshirishadi, tezkorlik uchun bonus berishadi",
        "Hisobim qaysi yuridik shaxsga ulanishini aniq aytishmaydi",
        "Pul yechishni kechiktirishadi yoki yechish uchun yana pul so'rashadi",
        "Ularni qimmat mashinali yoki \"signal\" sotadigan reklama orqali topdim",
        "Menejer o'zi savdo taklif qiladi yoki hisobimga kirish so'raydi",
        "Litsenziya faqat ofshor, sayt esa Yevropa regulyatori haqida gapiradi"
      ],
      verdictNone: "Aniq qizil bayroqlar yo'q. Baribir litsenziyani reyestrda tekshiring va eng kichik summadan boshlang.",
      verdictSome: "Xavotirli belgilar bor. Litsenziyani rasmiy reyestrda tekshirmaguningizcha pul kiritmang.",
      verdictMany: "Bu pulni olib qo'yish sxemasiga juda o'xshaydi. Pul kiritmang.",
      swapTitle: "Islomiy (svopsiz) hisob",
      swapNeed: "Menga svopsiz hisob kerak",
      swapIntro: "«Svopsiz» — «bepul» degani emas: broker svopni olib tashlaydi, lekin xarajatni odatda spred, holat uchun bir martalik to'lov yoki kunlar chegarasi orqali qaytaradi. Bu xarajatning yo'qolishi emas, qayta taqsimlanishi. Hisob ochishdan oldin hammasini tekshiring:",
      swapItems: [
        "Broker saytida svopsiz shartlarini o'qidim: qaysi kundan va qanday to'lov",
        "O'z juftliklarim bo'yicha oddiy va islomiy hisob spredini solishtirdim",
        "Kunlar chegarasi bor-yo'qligini tekshirdim — undan keyin svop baribir hisoblanadi",
        "Holat uchun bir martalik komissiya yoki lotga oshirilgan komissiya yo'qligiga ishonch hosil qildim",
        "Avval tartibga solinadigan brokerni tanladim (FCA/CySEC/ASIC), keyin undagi islomiy hisobni"
      ],
      swapDone: "Hammasi tekshirildi — endi bu hisobning haqiqiy narxini bilasiz.",
      swapLeft: function (n) {
        return "Tekshirish qoldi: " + n + " ta. Busiz hisobning haqiqiy narxi ko'rinmaydi.";
      },
      askTitle: "Brokerdan bitta savol so'rang",
      ask: "\"Hisobim qaysi yuridik shaxsga ulanadi va uni kim tartibga soladi?\" Aylanma javobning o'zi qizil bayroq: yirik brokerlarda odatda bir necha kompaniya bo'ladi va bizning mintaqa mijozlari ko'pincha himoyasi deyarli yo'q ofshor kompaniyaga ulanadi."
    }
  });

  root.innerHTML = '<div class="fx-tool">' +
    '<label for="bc-name">' + F.escape(T.label) + '</label>' +
    '<input id="bc-name" type="text" autocomplete="off" placeholder="' + F.escape(T.placeholder) + '">' +
    '<div class="fx-tool-actions"><button type="button" id="bc-check">' + F.escape(T.check) + '</button></div>' +
    '<div id="bc-result" role="status" aria-live="polite" hidden></div></div>';

  // Лицензии показываем только при полном совпадении имени. «Exness-Invest Pro»
  // содержит «exness», но это другая контора — про неё предупреждаем.
  function match(name) {
    var squeeze = function (text) { return text.toLowerCase().replace(/[\s._-]+/g, ""); };
    var key = squeeze(name);
    var names = Object.keys(KNOWN);
    var exact = names.filter(function (item) { return squeeze(item) === key; })[0];
    var like = names.filter(function (item) { return key.indexOf(squeeze(item)) >= 0; })[0];
    return { exact: exact || null, like: exact ? null : like || null };
  }

  // Веса те же, что в «Проверь наставника»: 3 решает в одиночку. Порядок — как в T.flags.
  var WEIGHTS = [3, 1, 2, 3, 1, 3, 2];

  function level(indexes) {
    var score = indexes.reduce(function (sum, index) { return sum + WEIGHTS[index]; }, 0);
    return score >= 3 ? "many" : score > 0 ? "some" : "none";
  }

  window.__fxBrokerMatch = match;
  window.__fxBrokerLevel = level;

  function render() {
    var name = document.getElementById("bc-name").value.trim();
    var box = document.getElementById("bc-result");
    if (!name) {
      box.hidden = false;
      box.className = "broker-check__result is-warning";
      box.innerHTML = "<p>" + F.escape(T.need) + "</p>";
      return;
    }
    var encoded = encodeURIComponent(name);
    var warnings = WARNINGS.map(function (list) {
      return '<a class="md-button" href="' + F.escape(list.search.replace("{name}", encoded)) +
        '" target="_blank" rel="noopener noreferrer">' + list.flag + " " + F.escape(list.id) + "</a>";
    }).join("");
    var links = REGULATORS.map(function (regulator) {
      var url = regulator.search.replace("{name}", encoded);
      return '<li>' + regulator.flag + ' <a href="' + F.escape(url) +
        '" target="_blank" rel="noopener noreferrer">' + F.escape(regulator.id) + '</a>' +
        // CySEC, NFA и FINMA не берут название из ссылки.
        (regulator.search.indexOf("{name}") < 0 ? F.escape(T.typeName) : "") + '</li>';
    }).join("");

    var known = match(name);
    var knownBlock = known.exact
      ? '<h4>' + F.escape(T.knownTitle) + '</h4><ul class="fx-no-translit">' + KNOWN[known.exact].map(function (entry) {
        return "<li>" + F.escape(entry) + "</li>";
      }).join("") + '</ul><p>' + F.escape(T.knownNote) + '</p>'
      : known.like
      ? '<h4>⚠️ ' + F.escape(T.likeTitle("{name}")).replace("{name}", '<span class="fx-no-translit">' + F.escape(known.like) + "</span>") + '</h4><p>' + F.escape(T.likeNote) + '</p>'
      : '<h4>' + F.escape(T.unknownTitle) + '</h4><p>' + F.escape(T.unknownNote) + '</p>';

    var flags = T.flags.map(function (flag, index) {
      return '<label class="risk-profile__option"><input type="checkbox" class="bc-flag" value="' +
        index + '"> <span>' + F.escape(flag) + '</span></label>';
    }).join("");

    box.hidden = false;
    box.className = "broker-check__result";
    box.innerHTML = '<h4>' + F.escape(T.warnTitle) + '</h4><p>' + F.escape(T.warnIntro) + '</p>' +
      '<div class="broker-check__warnings fx-tool-actions fx-no-translit">' + warnings + '</div>' +
      '<p>' + F.escape(T.warnPaste) + '</p>' +
      '<button type="button" class="fx-secondary" id="bc-copy" aria-live="polite">' + F.escape(T.copy) + '</button>' +
      '<p>' + F.escape(T.warnFound) + '</p><p><strong>' + F.escape(T.warnAbsent) + '</strong></p>' +
      '<p class="fx-tool-note">' + F.escape(T.warnPrivate) + '</p>' +
      '<h4>' + F.escape(T.registries) + '</h4>' +
      '<ul class="broker-check__registries">' + links + '</ul>' +
      knownBlock +
      '<h4>' + F.escape(T.flagsTitle) + '</h4>' +
      '<div class="broker-check__flags">' + flags + '</div>' +
      '<p id="bc-verdict" aria-live="polite"></p>' +
      swapBlock() +
      '<h4>' + F.escape(T.askTitle) + '</h4><p>' + F.escape(T.ask) + '</p>';

    document.getElementById("bc-copy").addEventListener("click", function () {
      var button = this;
      function say(text) { button.textContent = text; }
      try {
        navigator.clipboard.writeText(name).then(
          function () { say(T.copied); }, function () { say(T.copyFail); });
      } catch (error) { say(T.copyFail); }
    });
    box.querySelectorAll(".bc-flag").forEach(function (input) {
      input.addEventListener("change", verdict);
    });
    var swapToggle = document.getElementById("bc-swap-need");
    swapToggle.addEventListener("change", function () {
      document.getElementById("bc-swap-body").hidden = !swapToggle.checked;
    });
    box.querySelectorAll(".bc-swap-item").forEach(function (input) {
      input.addEventListener("change", swapVerdict);
    });
    verdict();
    if (window.fxTrack) window.fxTrack("broker_check_completed");
  }

  // Исламский счёт — первый вопрос значительной части аудитории, а не
  // последний. Список брокеров со своп-фри здесь сознательно не хранится:
  // такие условия меняются молча, и устаревшее «да, у него есть» опаснее
  // отсутствия ответа. Вместо этого — вопросы, которые надо задать самому.
  function swapBlock() {
    var items = T.swapItems.map(function (item, index) {
      return '<label class="risk-profile__option"><input type="checkbox" class="bc-swap-item" value="' +
        index + '"> <span>' + F.escape(item) + "</span></label>";
    }).join("");
    return '<h4>' + F.escape(T.swapTitle) + "</h4>" +
      '<label class="risk-profile__option"><input type="checkbox" id="bc-swap-need"> <span>' +
      F.escape(T.swapNeed) + "</span></label>" +
      '<div id="bc-swap-body" hidden>' +
      "<p>" + F.escape(T.swapIntro) + "</p>" +
      '<div class="broker-check__flags">' + items + "</div>" +
      '<p id="bc-swap-verdict" aria-live="polite"></p></div>';
  }

  function swapVerdict() {
    var total = T.swapItems.length;
    var checked = document.querySelectorAll(".bc-swap-item:checked").length;
    document.getElementById("bc-swap-verdict").innerHTML =
      "<strong>" + F.escape(checked === total ? T.swapDone : T.swapLeft(total - checked)) +
      "</strong>";
  }

  function verdict() {
    var checked = [].map.call(document.querySelectorAll(".bc-flag:checked"), function (input) {
      return Number(input.value);
    });
    var box = document.getElementById("bc-result");
    var text = { none: T.verdictNone, some: T.verdictSome, many: T.verdictMany }[level(checked)];
    box.className = "broker-check__result" + (checked.length ? " is-warning" : "");
    document.getElementById("bc-verdict").innerHTML = "<strong>" + F.escape(text) + "</strong>";
  }

  document.getElementById("bc-check").addEventListener("click", render);
  document.getElementById("bc-name").addEventListener("keydown", function (event) {
    if (event.key === "Enter") render();
  });
})();
