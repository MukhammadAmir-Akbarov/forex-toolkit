/*
 * «Проверь наставника»: 11 признаков, вердикт сразу при отметке.
 *
 * Зачем: деньги новичков уходят не на плохих сделках, а людям, которые обещают
 * научить или поторговать за них. Виджет помогает остановиться до перевода.
 *
 * Чего здесь нет намеренно:
 *   - поля для имени: оцениваем обещания, а не человека;
 *   - сохранения ответов: после перезагрузки все отметки пустые;
 *   - кнопки «Поделиться» без отметок: картинку «признаков нет» показывали бы
 *     ученикам как знак качества.
 */
(function () {
  "use strict";

  var root = document.getElementById("mentor-check-widget");
  if (!root || !window.FXW) return;

  var F = window.FXW;

  // 3 — решает в одиночку, 2 — сильный, 1 — слабый. Шесть решающих подтвердил
  // владелец проекта. «Карта» — только про деньги для торговли: за уроки
  // честный репетитор тоже берёт на свою карту.
  var WEIGHTS = {
    guarantee: 3, manage: 3, card: 3, payout: 3, registry: 3, complaints: 3,
    referral: 2, deposit: 2,
    rush: 1, showoff: 1, nodemo: 1
  };
  var IDS = Object.keys(WEIGHTS);

  function assess(ids) {
    var score = ids.reduce(function (sum, id) { return sum + WEIGHTS[id]; }, 0);
    return {
      count: ids.length,
      score: score,
      level: score >= 3 ? "stop" : score > 0 ? "check" : "none"
    };
  }

  window.__fxMentorAssess = assess;

  var T = F.pick({
    ru: {
      legend: "Отметь всё, что узнаёшь",
      flags: {
        guarantee: "Гарантирует доход",
        manage: "Просит деньги или пароль от счёта, чтобы торговать за тебя",
        card: "Просит перевести деньги для торговли на карту или криптокошелёк человека",
        payout: "Чтобы вывести деньги, нужно сначала заплатить",
        registry: "Брокера, к которому он ведёт, нет в реестре регулятора",
        complaints: "Есть свежие жалобы «не выводит деньги»",
        referral: "Предлагает зарабатывать на «приведи друзей»",
        deposit: "Начинает учить только после пополнения счёта у брокера",
        rush: "Торопит: «только сегодня», «места заканчиваются»",
        showoff: "Хвастается скриншотами прибыли и дорогими машинами",
        nodemo: "Отговаривает от демо-счёта"
      },
      none: ["Ничего не отмечено, но это не гарантия", "Всё равно найди брокера в реестре регулятора и начни с демо-счёта."],
      check: ["Сначала проверь", "Найди брокера в реестре и прочитай отзывы о выводе денег. До этого ничего не переводи."],
      stop: ["Не переводи деньги", "Так работают схемы по отъёму денег. Уже перевёл? Что делать, написано ниже."],
      about: "Это оценка обещаний, а не человека.",
      privacy: "Ответы нигде не сохраняются.",
      share: "📤 Поделиться",
      signs: "Проверка наставника: тревожных признаков",
      of: function (n, total) { return n + " из " + total; },
      alt: "Карточка с результатом проверки"
    },
    en: {
      legend: "Tick everything you recognise",
      flags: {
        guarantee: "Guarantees income",
        manage: "Asks for your money or account password to trade for you",
        card: "Asks you to send trading money to a person's card or crypto wallet",
        payout: "You have to pay first before you can withdraw",
        registry: "The broker they send you to is not in a regulator's registry",
        complaints: "There are recent complaints that withdrawals are not paid",
        referral: "Offers you money for bringing in friends",
        deposit: "Starts teaching only after you put money into a broker account",
        rush: "Rushes you: \"today only\", \"places are running out\"",
        showoff: "Shows off profit screenshots and expensive cars",
        nodemo: "Talks you out of a demo account"
      },
      none: ["Nothing ticked, but that is no guarantee", "Still look the broker up in a regulator's registry and start on a demo account."],
      check: ["Check first", "Find the broker in a registry and read reviews about withdrawals. Send nothing until then."],
      stop: ["Do not send money", "This is how schemes that take people's money work. Already sent some? What to do is written below."],
      about: "This rates the promises, not the person.",
      privacy: "Your answers are not saved anywhere.",
      share: "📤 Share",
      signs: "Mentor check: warning signs",
      of: function (n, total) { return n + " of " + total; },
      alt: "Card with the result of the check"
    },
    uz: {
      legend: "Sizga tanish bo'lganlarining hammasini belgilang",
      flags: {
        guarantee: "Daromadni kafolatlaydi",
        manage: "Sizning o'rningizga savdo qilish uchun pul yoki hisob parolini so'raydi",
        card: "Savdo uchun pulni jismoniy shaxsning kartasiga yoki kriptohamyoniga o'tkazishni so'raydi",
        payout: "Pulni yechib olish uchun avval to'lov talab qiladi",
        registry: "U tavsiya qilgan broker regulyator reyestrida yo'q",
        complaints: "«Pulni yechib bermayapti» degan yangi shikoyatlar bor",
        referral: "«Do'stlaringni olib kel» orqali pul ishlashni taklif qiladi",
        deposit: "Faqat broker hisobiga pul kiritilgandan keyin o'qitishni boshlaydi",
        rush: "Shoshiradi: «faqat bugun», «joylar tugayapti»",
        showoff: "Foyda skrinshotlari va qimmat mashinalar bilan maqtanadi",
        nodemo: "Demo hisobdan voz kechishga undaydi"
      },
      none: ["Hech narsa belgilanmagan, lekin bu kafolat emas", "Baribir brokerni regulyator reyestridan toping va demo hisobdan boshlang."],
      check: ["Avval tekshiring", "Brokerni reyestrdan toping va pul yechish haqidagi sharhlarni o'qing. Ungacha hech narsa o'tkazmang."],
      stop: ["Pul o'tkazmang", "Pulni tortib olish sxemalari shunday ishlaydi. Allaqachon o'tkazdingizmi? Nima qilish kerakligi pastda yozilgan."],
      about: "Bu odamga emas, va'dalarga berilgan baho.",
      privacy: "Javoblar hech qayerda saqlanmaydi.",
      share: "📤 Ulashish",
      signs: "Ustozni tekshirish: xavotirli belgilar",
      of: function (n, total) { return total + " tadan " + n + " tasi"; },
      alt: "Tekshiruv xulosasi yozilgan kartochka"
    }
  });

  // autocomplete="off": иначе Firefox возвращает галочки после перезагрузки.
  root.innerHTML = '<div class="fx-tool"><fieldset class="risk-profile__question">' +
    "<legend>" + F.escape(T.legend) + '</legend>' +
    IDS.map(function (id) {
      return '<label class="risk-profile__option"><input type="checkbox" class="mc-flag" autocomplete="off" value="' +
        id + '"> <span>' + F.escape(T.flags[id]) + "</span></label>";
    }).join("") +
    '</fieldset><div id="mc-verdict" role="status"></div>' +
    '<div class="fx-tool-actions"><button type="button" id="mc-share" hidden>' + F.escape(T.share) + "</button></div>" +
    '<div id="mc-share-out" aria-live="polite"></div>' +
    '<p class="fx-tool-note">' + F.escape(T.about + " " + T.privacy) + "</p></div>";

  var verdictBox = document.getElementById("mc-verdict");
  var shareButton = document.getElementById("mc-share");
  var shareOut = document.getElementById("mc-share-out");

  function current() {
    return assess(Array.prototype.map.call(root.querySelectorAll(".mc-flag:checked"), function (input) {
      return input.value;
    }));
  }

  function render() {
    var result = current();
    var text = T[result.level];
    verdictBox.className = "fx-result is-" + result.level;
    verdictBox.innerHTML = "<strong>" + F.escape(text[0]) + "</strong><br>" + F.escape(text[1]);
    shareButton.hidden = result.level === "none" || !F.shareCard;
    shareOut.innerHTML = ""; // старая карточка больше не про эти отметки
  }

  shareButton.addEventListener("click", function () {
    var result = current();
    var headline = (result.level === "stop" ? "🛑 " : "⚠️ ") + T[result.level][0];
    var count = T.of(result.count, IDS.length);
    F.shareCard(shareOut, {
      headline: headline,
      rows: [[T.signs, count]],
      text: headline + "\n" + T.signs + ": " + count
    }, {
      url: location.href.split(/[?#]/)[0] + "#mentor-check",
      file: "mentor-check.png",
      alt: T.alt,
      note: T.about
    });
  });

  root.addEventListener("change", render);
  render();
})();
