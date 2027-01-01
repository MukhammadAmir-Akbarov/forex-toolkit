"""Команды и файлы из документации существуют и принимают указанные параметры.

Повод: новичок копировал из инструкции ``news_scraper.py --date tomorrow``,
``pip install -r requirements.txt`` и ``cd`` в папку на компьютере автора — и
получал ошибку. Каждую команду ``python <скрипт>`` и ``forex-*`` разбирает
argparse самого скрипта: лишний параметр, неверное значение или пропущенный
обязательный параметр роняют тест. Дальше разбора скрипт не идёт.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import os
import re
import runpy
import shlex
import subprocess
import sys
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted(
    [
        *ROOT.glob("_mkdocs/**/*.md"),
        *ROOT.glob("HOW-TO-USE*.md"),
        ROOT / "README.md",
    ]
)
PYPROJECT = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
CLI = dict(re.findall(r'^(forex-[\w-]+) = "forex_toolkit\.cli:(\w+)"', PYPROJECT, re.M))

_FENCE = re.compile(r"^[ \t]*```[^\n]*\n(.*?)^[ \t]*```", re.M | re.S)
_INLINE = re.compile(r"`([^`\n]+)`")
# Команда — после python/streamlit run либо «папка/скрипт.py параметры».
# Кончается там, где оболочка начинает новое слово: | & ; > < ' #
_SCRIPT = re.compile(
    r"(?:\b(?:python3?|streamlit run)\s+|^(?=\S+/\S+\.py\s+[\w-]))"
    r"([\w./\\-]+\.py)([^|&;<>'#]*)"
)
_COMMAND = re.compile(r"^\s*(?:\S*[/\\])?(forex-[a-z-]+)(?=\s|$)([^|&;<>'#]*)")
_FILE = re.compile(
    r"(?<![\w/.:~-])((?:advanced|bot|docs|extras|growth|journal|practice|strategies"
    r"|tools|uz)/[\w./-]+\.(?:py|csv|md|json|png|mq5|txt))\b"
)
# Появляются у читателя после запуска команд, в репозитории их нет.
CREATED_BY_READER = re.compile(r"journal/(?:mt5-trades\.csv|my-trades\.csv|personal-)")


def _code(text: str) -> Iterator[tuple[str, bool]]:
    """Строки блоков кода (перенос через ``\\`` склеен) и код внутри текста.

    Второе значение — «это блок»: блок копируют в терминал целиком, а внутри
    текста команду могут назвать без параметров (``journal_cli.py add``).
    """
    for block in _FENCE.findall(text):
        for line in block.replace("\\\n", " ").splitlines():
            yield line, True
    for span in _INLINE.findall(_FENCE.sub("", text)):
        yield span, False


CODE = [
    (str(page.relative_to(ROOT)), line, is_block)
    for page in PAGES
    for line, is_block in _code(page.read_text(encoding="utf-8"))
]


class _ArgumentsAreFine(BaseException):
    """Параметры разобраны — дальше скрипт не пускаем: он пойдёт в сеть."""


def _rejected(script: Path, args: list[str], monkeypatch: pytest.MonkeyPatch) -> str:
    """Чем скрипту не понравились параметры; пустая строка — всё в порядке."""
    if "argparse" not in script.read_text(encoding="utf-8"):
        return "скрипт не принимает параметров" if args else ""
    parse = argparse.ArgumentParser.parse_args

    def parse_and_stop(self, *_, **__):
        parse(self, args)
        raise _ArgumentsAreFine

    errors = io.StringIO()
    with monkeypatch.context() as patch, contextlib.redirect_stderr(errors):
        patch.setattr(argparse.ArgumentParser, "parse_args", parse_and_stop)
        patch.setattr(sys, "argv", [str(script)])
        patch.syspath_prepend(str(script.parent))
        try:
            runpy.run_path(str(script), run_name="__main__")
        except _ArgumentsAreFine:
            return ""
        except SystemExit as stop:
            if not stop.code:  # --help
                return ""
            return errors.getvalue().strip().rsplit("\n", 1)[-1] or str(stop.code)
    return "скрипт не дошёл до разбора параметров"


def test_documented_commands_run(monkeypatch: pytest.MonkeyPatch) -> None:
    from forex_toolkit import cli

    # Команда forex-* — это скрипт из cli.py: берём его имя, не запуская.
    monkeypatch.setattr(cli, "_run", lambda name, *dirs: f"{dirs[0]}/{name}")

    commands: dict[tuple[str, str, bool], set[str]] = defaultdict(set)
    broken = []
    for page, line, is_block in CODE:
        for script, args in _SCRIPT.findall(line):
            if "streamlit run" in line:  # параметры читает сам Streamlit
                args = ""
            commands[script.replace("\\", "/"), args.strip(), is_block].add(page)
        for name, args in _COMMAND.findall(line):
            if name == "forex-toolkit":  # имя пакета и папки, не команда
                continue
            if name in CLI:
                commands[getattr(cli, CLI[name])(), args.strip(), is_block].add(page)
            else:
                broken.append(f"{page}: команды {name} нет")

    assert len(commands) > 30, "разбор документации перестал находить команды"
    for (script, args, is_block), pages in commands.items():
        if not (ROOT / script).is_file():
            broken.append(f"{sorted(pages)}: файла {script} нет")
            continue
        why = _rejected(ROOT / script, shlex.split(args), monkeypatch)
        if why and (is_block or "are required" not in why):
            broken.append(f"{sorted(pages)}: {script} {args} — {why}")
    assert not broken, "\n".join(broken)


def test_documented_installs_exist() -> None:
    groups = PYPROJECT.split("[project.optional-dependencies]")[1].split("\n[")[0]
    extras = set(re.findall(r"^(\w+) = \[", groups, re.M))
    broken = []
    for page, line, _ in CODE:
        for names in re.findall(r"pip install.*?\.\[([\w,]+)\]", line):
            if missing := set(names.split(",")) - extras:
                broken.append(f"{page}: в pyproject.toml нет группы {missing}")
        for name in re.findall(r"pip install.*? -r (\S+)", line):
            if not (ROOT / name).is_file():
                broken.append(f"{page}: файла {name} нет")
    assert not broken, "\n".join(broken)


def test_documented_files_exist() -> None:
    broken = {
        f"{page}: {name}"
        for page, line, _ in CODE
        for name in _FILE.findall(line)
        if not CREATED_BY_READER.match(name)
        and not (ROOT / name).is_file()
        and not (ROOT / "_mkdocs" / name).is_file()
    }
    assert not broken, "\n".join(sorted(broken))


def test_no_paths_from_author_computer() -> None:
    pages = [
        str(page.relative_to(ROOT))
        for page in PAGES
        if re.search(r"/Users/|[A-Z]:\\Users\\", page.read_text(encoding="utf-8"))
    ]
    assert not pages, f"личный путь вместо относительного: {pages}"


def test_server_guide_keeps_panel_private() -> None:
    """У панели нет пароля: на сервере она слушает только localhost."""
    for page in (ROOT / "_mkdocs" / "advanced").glob("SETUP-vps-deployment*.md"):
        text = page.read_text(encoding="utf-8")
        assert "--server.address 127.0.0.1" in text, page.name
        assert "0.0.0.0" not in text, page.name
        assert "ufw allow 8501" not in text, page.name


def test_backtest_sample_matches_program(tmp_path: Path) -> None:
    """«Что увидишь» в инструкции — то, что программа печатает сейчас."""
    printed = subprocess.run(
        [sys.executable, "bot/backtest.py", "--out", str(tmp_path / "curve.png")],
        cwd=ROOT,
        capture_output=True,
        check=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8", "MPLBACKEND": "Agg"},
    ).stdout
    lines = re.findall(r"(?:Win rate|Profit Factor|Expectancy): +\S+", printed)
    assert len(lines) == 3, printed
    samples = [*ROOT.glob("_mkdocs/КАК-ПОЛЬЗОВАТЬСЯ*.md"), ROOT / "HOW-TO-USE.md"]
    samples += ROOT.glob("_mkdocs/bot/README*.md")
    for page in samples:
        text = page.read_text(encoding="utf-8")
        for line in lines:
            assert line in text, f"{page.name}: программа печатает «{line}»"
