"""Гард: каждый ключ прогресса попадает в бэкап кабинета.

Прогресс живёт в localStorage; если новый виджет или скрипт внутри страницы
заводит свой ключ и его забыли добавить в KEYS у dashboard.js, «Экспорт JSON»
молча его теряет.
"""

import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "_mkdocs"
JS = SITE / "javascripts"

# Служебные ключи UI/напоминаний — не прогресс пользователя.
NOT_PROGRESS = {"fx_menu_seen_v1"}


_SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script[^>]*>", re.S | re.I)


def _keys(src: str) -> set[str]:
    """Ключи, которые пишет скрипт. Для «ftk-flash-<номер>» — общее начало."""
    if "localStorage.setItem(" not in src:
        return set()
    keys = set(re.findall(r"localStorage\.setItem\(\s*[\"']([^\"']+)[\"']\s*,", src))
    # var SETTINGS_KEY = "…", KEY_RED = '…'
    keys.update(re.findall(r"\b[A-Z_]*KEY[A-Z_]*\s*=\s*[\"']([^\"']+)[\"']", src))
    # function stateKey(idx) { return 'ftk-flash-' + idx; }
    keys.update(re.findall(r"function \w*Key\(\w+\) \{\s*return '([^']+)' \+", src))
    # function ftkSet(key, val) { … setItem('ftk-' + key, val) } → ftkSet('streak')
    wrapper = r"function (\w+)\(key, \w+\) \{[^}]*setItem\('([^']+)' \+ key"
    for name, prefix in re.findall(wrapper, src):
        keys.update(prefix + key for key in re.findall(rf"{name}\('([^']+)'", src))
    return keys


def _storage_keys() -> set[str]:
    keys: set[str] = set()
    for path in JS.rglob("*.js"):
        keys |= _keys(path.read_text(encoding="utf-8"))
    for path in SITE.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        script = "\n".join(_SCRIPT.findall(text))
        found = _keys(script)
        assert found or "localStorage.setItem(" not in script, (
            f"{path.name}: тест не понял, под каким ключом страница пишет"
        )
        keys |= found
    return {k for k in keys if not k.startswith("ftk-remind") and k not in NOT_PROGRESS}


def test_all_progress_keys_are_backed_up() -> None:
    dash = (JS / "widgets" / "dashboard.js").read_text(encoding="utf-8")
    lists = [
        re.search(rf"var {name} = \[(.*?)\];", dash, re.S)
        for name in ("KEYS", "KEY_PREFIXES")
    ]
    backed, prefixes = (re.findall(r"\"([^\"]+)\"", found.group(1)) for found in lists)
    found = _storage_keys()
    # Ключи из скриптов внутри страниц: отметки «Моего прогресса» и карточки.
    assert {"ftk-progress-streak", "ftk-flash-", "forex_quiz_best"} <= found
    missing = {k for k in found - set(backed) if not k.startswith(tuple(prefixes))}
    assert not missing, f"добавь в KEYS dashboard.js: {sorted(missing)}"
