"""Ответ в квизах не должен быть виден по длине или по месту.

В 48 вопросах глав из 63 верный вариант был самым длинным: квиз сдавался без
чтения главы. Проверка одна на все четыре банка — мини-квизы глав, диагностику
дорожной карты, экзамен и общий квиз — в каждом языке отдельно: перевод легко
возвращает перекос, которого нет в русском тексте.

Виджеты перемешивают варианты на каждой попытке, поэтому позиции проверяются
только как страховка на случай, если перемешивание уберут.
"""

from __future__ import annotations

import collections
import json
import re
from pathlib import Path

import pytest

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs"
SUFFIX = {"ru": "", "en": ".en", "uz": ".uz"}
BANKS = ("chapters", "roadmap", "exam", "quiz")

JSON_BANK = re.compile(
    r'<script type="application/json" id="[\w-]+-questions">(.*?)</script>', re.S
)
QUIZ_ITEM = re.compile(
    r'q: "(.*?)",\s*options: (\[.*?\]),\s*correct: (\d+),', re.S
)  # tools/quiz.md держит вопросы в JS, а не в JSON


def load(bank: str, locale: str) -> list[dict]:
    def read(page: str) -> str:
        return (DOCS / f"{page}{SUFFIX[locale]}.md").read_text(encoding="utf-8")

    if bank == "quiz":
        return [
            {"q": q, "options": json.loads(options), "answer": int(correct)}
            for q, options, correct in QUIZ_ITEM.findall(read("tools/quiz"))
        ]
    if bank == "chapters":
        pages = [
            str(path.relative_to(DOCS))[:-3]
            for path in sorted(DOCS.rglob("*.md"))
            if not path.name.endswith((".en.md", ".uz.md"))
            and 'id="chapter-quiz-questions"' in path.read_text(encoding="utf-8")
        ]
    else:
        pages = [{"roadmap": "roadmap", "exam": "tools/exam"}[bank]]
    return [
        item
        for page in pages
        for block in JSON_BANK.findall(read(page))
        for item in json.loads(block)
    ]


def lengths(item: dict) -> tuple[int, list[int]]:
    """Длина верного варианта и длины неверных."""
    sizes = [len(option) for option in item["options"]]
    return sizes.pop(item["answer"]), sizes


each_bank = pytest.mark.parametrize("bank", BANKS)
each_locale = pytest.mark.parametrize("locale", SUFFIX)


@each_bank
@each_locale
def test_length_does_not_reveal_the_answer(bank: str, locale: str) -> None:
    items = load(bank, locale)
    assert len(items) >= 18, f"{bank}/{locale}: банк не прочитан"
    pairs = [lengths(item) for item in items]
    longest = sum(right > max(wrong) for right, wrong in pairs) / len(items)
    shortest = sum(right < min(wrong) for right, wrong in pairs) / len(items)
    assert longest <= 0.4, f"{bank}/{locale}: верный — самый длинный в {longest:.0%}"
    assert shortest <= 0.4, f"{bank}/{locale}: верный — самый короткий в {shortest:.0%}"

    bloated = [
        item["q"]
        for item, (right, wrong) in zip(items, pairs, strict=True)
        if right > 1.5 * sum(wrong) / len(wrong)
    ]
    assert not bloated, (
        f"{bank}/{locale}: верный длиннее неверных в 1.5 раза: {bloated}"
    )


@each_bank
def test_answers_match_across_locales_and_positions_vary(bank: str) -> None:
    answers = {
        locale: [item["answer"] for item in load(bank, locale)] for locale in SUFFIX
    }
    assert answers["ru"] == answers["en"] == answers["uz"], f"{bank}: индексы разошлись"
    position, count = collections.Counter(answers["ru"]).most_common(1)[0]
    assert count <= len(answers["ru"]) * 0.5, (
        f"{bank}: в {count} из {len(answers['ru'])} вопросов верен вариант {position}"
    )
