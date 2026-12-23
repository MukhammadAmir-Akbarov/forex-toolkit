"""Таблицы RU, EN и UZ обязаны нести одни и те же числа.

Повод — урок про золото: в русской таблице пипс стоил $0.10, в английской и
узбекской — в десять раз больше. Страницу перевели верно, потом поправили только
русскую. Сборка, ссылки и свежесть переводов при этом оставались зелёными.

Тест сравнивает таблицы по порядку: число таблиц, строк, столбцов и числа в
каждой ячейке. Слова и единицы не проверяет. Ошибку, одинаковую на всех трёх
языках, он не поймает — для этого есть ``test_money_math.py`` и токены
``{{multipair.spread}}`` (см. ``hooks/page_numbers.py``).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

DOCS = Path(__file__).resolve().parent.parent / "_mkdocs"

# Глоссарий отсортирован по алфавиту каждого языка: строки идут в разном порядке.
SKIP_PAGES = {"extras/glossary.md"}

# Число в переводе законно записано словом: (страница перевода, начало ячейки).
WORDS_INSTEAD_OF_DIGITS = {
    ("roadmap.en.md", "Zero knowledge"),  # RU: «0 знаний»
    ("tools/risk-of-ruin.en.md", "1 in every 20 traders"),  # RU: «Каждый 20-й»
}

# «1 000», «1,000» и «1000» — одно число; «0,5» и «0.5» — тоже.
_NUMBER = re.compile(
    r"(?P<sign>(?<![\w)%])[-−]\$?)?"
    r"(?P<num>\d{1,3}(?:[ ,\u00a0\u202f]\d{3})+(?!\d)(?:\.\d+)?|\d+(?:[.,]\d+)?)"
)


def numbers(cell: str, ordered: bool = False) -> list[float]:
    """Числа ячейки; без ``ordered`` — по возрастанию, порядок слов в языках разный."""
    found = []
    for match in _NUMBER.finditer(re.sub(r"\]\([^)]*\)", "]", cell)):
        raw = match["num"]
        if re.fullmatch(r"\d{1,3}(?:[ ,\u00a0\u202f]\d{3})+(?:\.\d+)?", raw):
            raw = re.sub(r"[ ,\u00a0\u202f]", "", raw)
        value = float(raw.replace(",", "."))
        found.append(-value if match["sign"] else value)
    return found if ordered else sorted(found)


def tables(path: Path) -> list[list[tuple[int, list[str]]]]:
    """Таблицы страницы: список строк (номер в файле, ячейки)."""
    result: list[list[tuple[int, list[str]]]] = []
    current: list[tuple[int, list[str]]] = []
    fenced = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        text = line.strip()
        if text.startswith(("```", "~~~")):
            fenced = not fenced
        if not fenced and text.startswith("|"):
            cells = re.split(r"(?<!\\)\|", text.strip("|"))
            current.append((number, [cell.strip() for cell in cells]))
        elif current:
            result.append(current)
            current = []
    if current:
        result.append(current)
    return result


def differences(page: Path, translated: Path) -> list[str]:
    ours, theirs = tables(page), tables(translated)
    name = translated.relative_to(DOCS).as_posix()
    if len(ours) != len(theirs):
        return [f"{name}: таблиц {len(theirs)}, а в русской странице {len(ours)}"]
    problems = []
    ordered = name.endswith(".en.md")  # в узбекском порядок слов другой
    for index, (left, right) in enumerate(zip(ours, theirs), 1):
        if len(left) != len(right):
            problems.append(
                f"{name}:{right[0][0]}: в таблице {index} строк {len(right)}, "
                f"а в русской {len(left)}"
            )
            continue
        for (ru_line, ru_cells), (line, cells) in zip(left, right):
            if len(ru_cells) != len(cells):
                problems.append(
                    f"{name}:{line}: столбцов {len(cells)}, а в русской {len(ru_cells)}"
                )
                continue
            for column, (ru, other) in enumerate(zip(ru_cells, cells), 1):
                if numbers(ru, ordered) == numbers(other, ordered):
                    continue
                if any(
                    name == page_name and other.startswith(start)
                    for page_name, start in WORDS_INSTEAD_OF_DIGITS
                ):
                    continue
                problems.append(
                    f"{name}:{line}, столбец {column}: «{other}», "
                    f"а в русской (строка {ru_line}): «{ru}»"
                )
    return problems


def _pages() -> list[tuple[Path, str]]:
    return [
        (page, language)
        for page in sorted(DOCS.rglob("*.md"))
        if not page.name.endswith((".en.md", ".uz.md"))
        and page.relative_to(DOCS).as_posix() not in SKIP_PAGES
        for language in ("en", "uz")
        if page.with_suffix(f".{language}.md").exists()
    ]


@pytest.mark.parametrize("language", ["en", "uz"])
def test_tables_carry_the_same_numbers(language: str) -> None:
    problems = [
        problem
        for page, page_language in _pages()
        if page_language == language
        for problem in differences(page, page.with_suffix(f".{language}.md"))
    ]
    assert not problems, "Таблицы разошлись:\n" + "\n".join(problems)


@pytest.mark.parametrize(
    "left,right",
    [
        ("$1 000", "$1,000"),
        ("0,5%", "0.5%"),
        ("**−$50**", "-$50"),
        ("34-е из 54", "54 tadan 34-o'rin"),
        ("Топ-1%", "Top 1%"),
        ("10-15 пипсов", "10–15 pips"),
        ("1:5 - 1:125", "1:5 – 1:125"),
        ("10–15 числа", "10th–15th"),
        ("[Глава 2](a-1.md)", "[Chapter 2](a-1.en.md)"),
    ],
)
def test_the_same_number_written_differently_is_equal(left: str, right: str) -> None:
    assert numbers(left) == numbers(right)


@pytest.mark.parametrize(
    "left,right", [("$0.10", "$1.00"), ("−1.5R", "+1.5R"), ("1000", "100")]
)
def test_different_numbers_are_not_equal(left: str, right: str) -> None:
    assert numbers(left) != numbers(right)
