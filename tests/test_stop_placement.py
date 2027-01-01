"""Правило тренажёра «Поставь стоп»: Python и браузер считают одинаково.

Сверка идёт на часовых эпизодах архива в обе стороны и на трёх расстояниях:
слишком близко, по правилу и слишком далеко.
"""

from __future__ import annotations

import json
import shutil

import pytest

from forex_toolkit.fx_math import PIP_VALUE_USD_PER_LOT, calc_lots
from forex_toolkit.position_management import simulate
from forex_toolkit.stop_placement import grade_stop, structure_level
from tests.test_widget_logic import ROOT, call


def _bars(lows: list[int], close: int) -> list[dict]:
    bars = [{"open": x + 5, "high": x + 10, "low": x, "close": x + 5} for x in lows]
    return [*bars[:-1], {**bars[-1], "close": close}]


def test_rule_on_a_chart_you_can_check_by_hand() -> None:
    # Минимум 10 виден по двум соседям с каждой стороны, вход по 32.
    candles = _bars([40, 30, 10, 20, 25, 27], close=32)
    assert structure_level(candles) == 10
    got = grade_stop(candles, stop=5, atr=12)
    assert (got.pips, got.behind, got.need, got.limit) == (27, 27, 27, 39)
    assert got.structure and got.noise and got.width
    assert not grade_stop(candles, stop=6, atr=12).structure  # запас 4 пипса из 5
    assert not grade_stop(candles, stop=21, atr=12).noise
    assert not grade_stop(candles, stop=-8, atr=12).width
    # Цена сходила ниже найденного минимума — считается новая нижняя точка.
    assert structure_level(_bars([40, 30, 10, 20, 25, 7], close=12)) == 7


@pytest.mark.skipif(shutil.which("node") is None, reason="нет node")
def test_browser_matches_python_on_the_archive() -> None:
    data = json.loads((ROOT / "_mkdocs/data/replay-episodes.json").read_text("utf-8"))
    hourly = [e for e in data["episodes"] if e["tf"] == "H1"]
    for number, episode in enumerate(hourly[::16]):
        direction = ("long", "short")[number % 2]
        sign = 1 if direction == "long" else -1
        keys = ("open", "high", "low", "close")
        candles = [dict(zip(keys, bar, strict=True)) for bar in episode["k"]]
        known = candles[: episode["ctx"]]
        entry, atr = known[-1]["close"], episode["atr"]
        need = grade_stop(known, entry, atr, direction).need
        for pips in (max(1, round(atr / 2)), need, need + 3 * round(atr)):
            stop = entry - sign * pips
            grade = grade_stop(known, stop, atr, direction)
            assert call(
                "stop-trainer", "__fxGradeStop", known, stop, atr, direction
            ) == pytest.approx(vars(grade))
            assert grade.good == (pips == need)

            played = call(
                "stop-trainer", "__fxStopPlay", candles, len(known) - 1, stop, direction
            )
            python = simulate(
                candles,
                entry_index=len(known) - 1,
                entry=entry,
                stop=stop,
                take=entry + sign * 2 * pips,
                direction=direction,
            )
            assert python is not None
            assert (played["reason"], played["bars"]) == (python.reason, python.bars)
            assert played["total_r"] == pytest.approx(python.total_r)

            value = PIP_VALUE_USD_PER_LOT[episode["pair"]]
            lots = call("stop-trainer", "__fxStopLots", 1000, pips, value)
            assert lots == calc_lots(1000 * 0.5 / 100, pips, value)
