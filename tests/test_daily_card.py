"""Карточка дня в Telegram: парсинг банка, детерминизм выбора, спойлер."""

from __future__ import annotations

import datetime as dt
import re
import sys
import traceback
from pathlib import Path

import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import daily_card  # noqa: E402
from daily_card import LANGS, build_message, load_cards, pick_card  # noqa: E402


def test_cards_are_parsed_from_the_flashcards_page():
    cards = load_cards()
    assert len(cards) >= 100, (
        f"нашлось только {len(cards)} карточек — формат CARDS на странице изменился?"
    )
    for card in cards:
        assert card["front"].strip() and card["back"].strip()
        assert card["tags"], f"у карточки {card['front']!r} нет тегов"


def test_pick_is_deterministic_and_covers_the_year():
    cards = load_cards()
    day = dt.date(2026, 11, 3)
    first = pick_card(cards, day)
    second = pick_card(cards, day)
    assert first == second, "выбор дня обязан быть воспроизводимым"
    # Разные дни — разные карточки (иначе подписчик неделю видит одно).
    picks = {pick_card(cards, day + dt.timedelta(days=i))[0] for i in range(30)}
    assert len(picks) >= 25


def test_message_hides_the_answer_under_a_spoiler():
    cards = load_cards()
    index, card = pick_card(cards, dt.date(2026, 11, 3))
    message = build_message(index, len(cards), card)

    assert "<tg-spoiler>" in message, "ответ обязан быть скрыт спойлером"
    assert card["back"] in message
    assert f"#{index + 1}" in message
    assert "flashcards" in message, "нет ссылки обратно в тренажёр"


def test_message_escapes_html():
    card = {"front": "<b>атака</b>", "back": "a & <b>"}
    message = build_message(0, 1, card)
    assert "<b>атака</b>" not in message
    assert "&lt;b&gt;атака&lt;/b&gt;" in message
    assert "a &amp; &lt;b&gt;" in message


def test_uzbek_card_is_uzbek_and_links_to_the_uzbek_trainer():
    cards = load_cards(LANGS["uz"]["page"])
    assert len(cards) == len(load_cards()), "банки RU и UZ разошлись"
    for index, card in enumerate(cards):
        message = build_message(index, len(cards), card, "uz")
        assert not re.search("[а-яё]", message, re.I), f"русские буквы: {card}"
        assert "/uz/tools/flashcards/" in message
    assert "o'rtacha" in build_message(38, len(cards), cards[38], "uz")


@pytest.mark.parametrize("module", ["daily_card", "telegram_alerts"])
def test_network_error_does_not_print_the_token(module, monkeypatch, capsys):
    """requests кладёт в текст ошибки адрес с токеном, а логи Actions открыты."""
    token = "123456:SECRET"

    def post(url, **_):
        raise requests.ConnectionError(f"Max retries exceeded with url: {url}")

    monkeypatch.setattr(requests, "post", post)
    if module == "daily_card":
        monkeypatch.setenv("TELEGRAM_BOT_TOKEN", token)
        monkeypatch.setenv("TELEGRAM_CHAT_ID", "@kanal")
        monkeypatch.setattr(sys, "argv", ["daily_card.py", "--lang", "uz"])
        with pytest.raises(SystemExit) as stopped:
            daily_card.main()
        text = str(stopped.value)
        with pytest.raises(RuntimeError) as failed:
            daily_card.send_message("привет", token, "@kanal")
        text += "".join(traceback.format_exception(failed.value))
    else:
        alerts = pytest.importorskip("telegram_alerts")
        assert alerts.send_telegram("привет", token, "@kanal") is False
        text = capsys.readouterr().err
    assert "ConnectionError" in text
    assert "SECRET" not in text


def test_card_rejected_by_telegram_is_an_error(monkeypatch):
    """Бот не админ канала — красный запуск, а не «отправлено» и отметка дня."""
    answer = requests.Response()
    answer.status_code = 403
    monkeypatch.setattr(requests, "post", lambda *_, **__: answer)
    with pytest.raises(RuntimeError, match="403"):
        daily_card.send_message("привет", "t", "@kanal")


def test_schedule_survives_github_delays() -> None:
    """Опоздание до 9 часов не должно уносить карточку на вторую половину дня."""
    root = Path(__file__).resolve().parent.parent
    workflow = (root / ".github" / "workflows" / "daily-card.yml").read_text(
        encoding="utf-8"
    )
    minute, hours = re.search(r'cron: "(\d+) ([\d,]+) \* \* \*"', workflow).groups()
    for delay in range(10):
        local = sorted((int(hour) + delay + 5) % 24 for hour in hours.split(","))
        first = next(hour for hour in local if hour >= 8)
        assert first <= 10, (
            f"при опоздании {delay} ч карточка придёт в {first}:{minute}"
        )
