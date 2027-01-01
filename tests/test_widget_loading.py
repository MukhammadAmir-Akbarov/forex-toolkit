"""Каждый виджет должен быть подключён ровно там, где он нужен.

Зачем: виджеты-калькуляторы висели в `extra_javascript` и грузились на всех
страницах — 38 KB gzip даже там, где не нужен ни один. Теперь страница
объявляет свои виджеты во front matter (`widgets: [pip]`), а глобально
остаются только общие: `_i18n.js` (определяет `window.FXW`), очередь
тренировок и тултипы глоссария (нужны на всех главах сразу — 40+ файлов,
поэтому front matter не подходит; сам решает по URL, есть ли его раздел).

Ошибиться здесь легко и тихо: страница без объявления просто перестанет
считать, сборка при этом пройдёт, `--strict` промолчит. Поэтому проверяем
связь напрямую — по якорю, которым виджет сам себя опознаёт.
"""

from __future__ import annotations

import gzip
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MKDOCS = ROOT / "mkdocs.yml"
OVERRIDES = ROOT / "overrides" / "main.html"
DOCS = ROOT / "_mkdocs"
JS = DOCS / "javascripts"
WIDGETS = JS / "widgets"

# Служебные файлы: не виджеты страницы, нужны нескольким и живут в глобальных.
# glossary-tooltips — виджет по форме, но глобальный по сути: подсвечивает
# термины глоссария на всех главах (docs/, practice/, growth/, uz/ × 3 локали),
# а front matter для 120+ файлов не масштабируется.
# _mistake-cards — хранилище карточек из ошибок: пишут экзамен и квизы глав
# (40+ страниц), читает тренажёр карточек.
SHARED = {"_i18n", "_training-queue", "_mistake-cards", "glossary-tooltips"}

# Бюджет на JS, который грузится на КАЖДОЙ странице, в килобайтах gzip.
# Сейчас ~21.5 KB; запас оставлен небольшой намеренно — самый лёгкий виджет
# весит около 2 KB, то есть гейт сработает раньше, чем одностраничный
# калькулятор снова уедет в глобальные. Поднимать число можно, но осознанно:
# аудитория проекта сидит на мобильном интернете.
#
# 2026-11: бюджет 20.0 → 22.0. Напоминания о повторении карточек
# (reminders.js, ~2.8 KB gzip) обязаны быть глобальными: баннер ловит
# пропущенный день на любой странице, иначе в напоминании нет смысла.
#
# 2026-11-10: бюджет 22.0 → 26.0. Тултипы глоссария (glossary-tooltips.js,
# ~3.1 KB gzip) нужны на всех главах всех локалей — постраничное объявление
# через `widgets:` означало бы правку 120+ файлов ради одного скрипта.
#
# 2026-11-23: бюджет 26.0 → 27.0. Карточки из ошибок (_mistake-cards.js,
# ~1.1 KB gzip) — хранилище, в которое пишут квизы 40+ глав во всех локалях;
# постранично это снова правка 120+ front matter.
#
# 2027-01-01: бюджет 27.0 → 27.5. Напоминания (reminders.js, +0.4 KB gzip) стали
# приходить на Android через service worker и считать дни по местному времени.
GLOBAL_JS_BUDGET_KB = 27.5


def global_widgets() -> set[str]:
    text = MKDOCS.read_text(encoding="utf-8")
    return set(re.findall(r"javascripts/widgets/([\w-]+)\.js", text))


def anchor_of(widget: Path) -> str | None:
    """Идентификатор, по которому виджет решает, что он на своей странице."""
    source = widget.read_text(encoding="utf-8")
    match = re.search(r'getElementById\(["\']([\w-]+)["\']\)', source)
    return match.group(1) if match else None


def declared_widgets(page: Path) -> set[str]:
    text = page.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return set()
    head = text[4 : text.index("\n---\n", 4)]
    match = re.search(r"widgets:\s*\[([^\]]*)\]", head)
    if not match:
        return set()
    return {name.strip() for name in match.group(1).split(",") if name.strip()}


WIDGET_FILES = sorted(w for w in WIDGETS.glob("*.js") if w.stem not in SHARED)
ALL_PAGES = sorted(DOCS.rglob("*.md"))


def test_shared_helpers_stay_global() -> None:
    """`window.FXW` должен существовать до того, как выполнится любой виджет."""
    assert SHARED <= global_widgets(), "общие хелперы пропали из extra_javascript"


def test_page_widgets_are_not_loaded_globally() -> None:
    """Одностраничный виджет в глобальных — это вес на всех 249 страницах."""
    leaked = {w.stem for w in WIDGET_FILES} & global_widgets()
    assert not leaked, (
        f"грузятся глобально, хотя нужны на одной странице: {sorted(leaked)}"
    )


@pytest.mark.parametrize("widget", WIDGET_FILES, ids=lambda w: w.stem)
def test_every_page_using_a_widget_declares_it(widget: Path) -> None:
    """Страница с якорем виджета обязана объявить его во front matter."""
    anchor = anchor_of(widget)
    if anchor is None:
        pytest.skip(f"{widget.stem}: не нашёл якорь — виджет без getElementById")

    marker = f'id="{anchor}"'
    missing = [
        page.relative_to(DOCS)
        for page in ALL_PAGES
        if marker in page.read_text(encoding="utf-8")
        and widget.stem not in declared_widgets(page)
    ]
    assert not missing, (
        f"{widget.stem}: страницы содержат {marker}, но не объявляют виджет — "
        f"считать будет нечем: {missing}"
    )


@pytest.mark.parametrize("widget", WIDGET_FILES, ids=lambda w: w.stem)
def test_declared_widgets_are_actually_needed(widget: Path) -> None:
    """Обратная сторона: объявили виджет там, где его якоря нет."""
    anchor = anchor_of(widget)
    if anchor is None:
        pytest.skip(f"{widget.stem}: не нашёл якорь")

    marker = f'id="{anchor}"'
    # trade-desk объявляет strategy-lab: два виджета делят одну страницу,
    # и якорь второго появляется только после его же отрисовки.
    extra = [
        page.relative_to(DOCS)
        for page in ALL_PAGES
        if widget.stem in declared_widgets(page)
        and marker not in page.read_text(encoding="utf-8")
        and widget.stem not in {"strategy-lab"}
    ]
    assert not extra, f"{widget.stem}: объявлен без надобности на {extra}"


def global_scripts() -> list[Path]:
    """Файлы, которые получает читатель любой страницы.

    Источников два: `extra_javascript` в mkdocs.yml и тема-override, куда
    постранично подставляются виджеты. Внешние `//gc.zgo.at/count.js` и
    подобные сюда не попадают — они не наш вес и не наша забота.
    """
    text = MKDOCS.read_text(encoding="utf-8")
    listed = re.findall(r"^\s*-\s+javascripts/([\w/-]+\.js)\s*$", text, re.MULTILINE)
    return [JS / name for name in dict.fromkeys(listed)]


def test_global_javascript_stays_under_budget() -> None:
    """Вес на каждой странице не должен расти незаметно.

    Прошлый заход срезал глобальный JS с 38 KB gzip, вынеся калькуляторы на
    свои страницы. Ничто не мешало приехать обратно: сборка не считает вес,
    а глазами разницу в пару килобайт не видно.
    """
    scripts = global_scripts()
    assert scripts, (
        "не нашёл ни одного глобального скрипта — сломался разбор mkdocs.yml"
    )

    sizes = {p.name: len(gzip.compress(p.read_bytes(), 9)) / 1024 for p in scripts}
    total = sum(sizes.values())
    breakdown = "\n".join(
        f"    {kb:6.2f} KB  {name}"
        for name, kb in sorted(sizes.items(), key=lambda kv: -kv[1])
    )
    assert total <= GLOBAL_JS_BUDGET_KB, (
        f"глобальный JS вырос до {total:.2f} KB gzip при бюджете "
        f"{GLOBAL_JS_BUDGET_KB} KB:\n{breakdown}\n"
        "Вынеси скрипт на свою страницу через `widgets:` во front matter "
        "или подними бюджет осознанно."
    )


def test_every_global_script_file_exists() -> None:
    """Опечатка в имени = молчаливый 404 на каждой странице."""
    missing = [p.name for p in global_scripts() if not p.exists()]
    assert missing == [], f"в mkdocs.yml перечислены несуществующие скрипты: {missing}"


def test_no_orphan_site_scripts() -> None:
    """Скрипт, который никто не грузит, — мёртвый код в каждой сборке.

    Так тихо перестала работать подсказка меню на телефоне: файл выпал из
    `extra_javascript`, CSS для неё продолжал ездить на всех страницах, а
    класс `.fx-menu-hint` ставить стало некому. Сборка при этом зелёная.
    """
    referenced = MKDOCS.read_text(encoding="utf-8") + OVERRIDES.read_text(
        encoding="utf-8"
    )
    scripts = sorted(JS.glob("*.js"))
    # Скрипт может подгружать другой по нажатию: translit.js → translit-core.js.
    code = "".join(p.read_text(encoding="utf-8") for p in scripts)
    orphans = [
        p.name
        for p in scripts
        if p.name not in referenced and f'"{p.name}"' not in code
    ]
    assert orphans == [], (
        f"скрипты не подключены ниоткуда: {orphans}. "
        "Либо добавь в extra_javascript, либо удали."
    )


def test_no_orphan_widget_files() -> None:
    """Виджет без страницы — тоже мёртвый код, только в другой папке."""
    used: set[str] = set()
    for page in ALL_PAGES:
        used |= declared_widgets(page)
    orphans = sorted({w.stem for w in WIDGET_FILES} - used)
    assert orphans == [], f"виджеты не объявлены ни одной страницей: {orphans}"


def test_all_locales_declare_the_same_widgets() -> None:
    """RU/EN/UZ должны получить одинаковый набор — иначе локаль не считает."""
    mismatched = []
    for page in ALL_PAGES:
        if page.name.endswith((".en.md", ".uz.md")):
            continue
        base = declared_widgets(page)
        for suffix in (".en.md", ".uz.md"):
            other = page.with_name(page.name[:-3] + suffix)
            if other.exists() and declared_widgets(other) != base:
                mismatched.append(
                    f"{page.relative_to(DOCS)}: {sorted(base)} != "
                    f"{other.name} {sorted(declared_widgets(other))}"
                )
    assert not mismatched, "\n".join(mismatched)


# Самый тяжёлый виджет сейчас — journal.js (~25.6 KB gzip). Бюджет с запасом
# ~10%: попageвый вес тоже не должен расти незаметно — Lighthouse платит за
# каждый килобайт на мобильных.
PER_WIDGET_BUDGET_KB = 28.0


def test_every_widget_stays_under_size_budget() -> None:
    """Постраничный виджет тяжелеет медленно и незаметно — ловим порогом."""
    over = []
    for path in sorted(WIDGET_FILES):
        kb = len(gzip.compress(path.read_bytes(), 9)) / 1024
        if kb > PER_WIDGET_BUDGET_KB:
            over.append(f"{path.name}: {kb:.2f} KB")
    assert over == [], (
        f"виджеты выше бюджета {PER_WIDGET_BUDGET_KB} KB gzip: {over}. "
        "Разбей на модули или подними бюджет осознанно."
    )
