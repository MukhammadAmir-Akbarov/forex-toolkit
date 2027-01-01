"""Списки сразу под абзацем: пустая строка перед первым пунктом.

Страницы написаны как для GitHub, где «Это НЕ:\\n- раз\\n- два» — список.
Python-Markdown без пустой строки склеивал это в сплошной абзац: около 200 мест
на каждом языке.
"""

from __future__ import annotations

import re
from typing import Any

# Нумерованный список прерывает абзац, только если начат с 1 (правило CommonMark):
# иначе перенос строки перед «30. » превращал бы обычный текст в список.
START = re.compile(r"([ >]*)(?:[-*+]|1\.)\s+\S")
ITEM = re.compile(r"[ >]*(?:[-*+]|\d+\.)\s")
FENCE = re.compile(r"[ >]*(`{3,}|~{3,})")
# После заголовка список и так работает, внутри таблицы и HTML строку не трогаем.
NOT_TEXT = re.compile(r"[ >]*(?:#{1,6} |\||<|!!!|\?\?\?|===|\*\[|$)")


def add_gaps(text: str) -> str:
    out: list[str] = []
    fence = ""
    for line in text.split("\n"):
        mark = FENCE.match(line)
        if mark and not fence:
            fence = mark[1]
        elif mark and mark[1].startswith(fence):
            fence = ""
        elif not fence and out:
            start = START.match(line)
            before = out[-1]
            if (
                start
                and before.startswith(start[1])
                and not before[len(start[1]) :].startswith(" ")
                and not ITEM.match(before)
                and not NOT_TEXT.match(before)
            ):
                out.append(start[1].rstrip())
        out.append(line)
    return "\n".join(out)


def on_page_markdown(markdown: str, **_: Any) -> str:
    return add_gaps(markdown)
