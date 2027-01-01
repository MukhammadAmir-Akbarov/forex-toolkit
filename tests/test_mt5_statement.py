from __future__ import annotations

import csv
from argparse import Namespace
from pathlib import Path

import pytest

from forex_toolkit.mt5_statement import (
    MT5StatementError,
    parse_mt5_html,
    write_journal_csv,
)

FIXTURE = Path(__file__).parent / "fixtures" / "mt5-statement.html"


def test_parse_mt5_html_matches_partial_closes_and_costs():
    result = parse_mt5_html(FIXTURE)

    assert len(result.trades) == 3
    assert result.warnings == []

    first, second, third = result.trades
    assert first["pair"] == "EURUSD"
    assert first["direction"] == "long"
    assert float(first["lot_size"]) == pytest.approx(0.04)
    assert float(first["result_pips"]) == pytest.approx(20)
    assert float(first["result_usd"]) == pytest.approx(7.5)
    assert first["outcome"] == "win"

    assert float(second["lot_size"]) == pytest.approx(0.06)
    assert float(second["result_usd"]) == pytest.approx(-3.6)
    assert second["outcome"] == "loss"

    assert third["pair"] == "GBPUSD"
    assert third["direction"] == "short"
    assert float(third["result_pips"]) == pytest.approx(10)
    assert float(third["result_usd"]) == pytest.approx(17.5)


def test_write_journal_csv_is_compatible(tmp_path):
    result = parse_mt5_html(FIXTURE)
    output = write_journal_csv(result.trades, tmp_path / "imported.csv")

    with output.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 3
    assert rows[0]["entry_price"] == "1.1"
    assert rows[0]["close_price"] == "1.102"
    assert rows[0]["close_time"] == "2026-06-01 10:15"


def test_repeated_import_keeps_the_readers_notes(tmp_path):
    """Правила и эмоции вписывают руками: второй импорт не должен их стереть."""
    trades = parse_mt5_html(FIXTURE).trades
    output = write_journal_csv(
        [{**trades[0], "followed_rules": "no", "emotions": "fomo"}, trades[1]],
        tmp_path / "journal.csv",
    )
    write_journal_csv([trades[0], trades[2]], output)

    with output.open(encoding="utf-8") as file:
        rows = {row["id"]: row for row in csv.DictReader(file)}
    assert len(rows) == 3
    assert rows[trades[0]["id"]]["followed_rules"] == "no"
    assert rows[trades[0]["id"]]["emotions"] == "fomo"


def test_repeated_import_reads_a_journal_saved_by_excel(tmp_path):
    """Excel с русской локалью пишет CSV через «;»: отметки не должны пропасть."""
    trades = parse_mt5_html(FIXTURE).trades
    output = tmp_path / "journal.csv"
    with output.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(trades[0]), delimiter=";")
        writer.writeheader()
        writer.writerows({**trade, "followed_rules": "no"} for trade in trades)
    write_journal_csv(trades, output)

    with output.open(encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    assert [row["followed_rules"] for row in rows] == ["no"] * len(trades)


def test_import_does_not_overwrite_a_foreign_file(tmp_path):
    other = tmp_path / "expenses.csv"
    other.write_text("date,sum\n2026-01-01,5\n", encoding="utf-8")
    with pytest.raises(MT5StatementError, match="--out"):
        write_journal_csv(parse_mt5_html(FIXTURE).trades, other)
    assert other.read_text("utf-8").startswith("date,sum")


def test_parse_mt5_html_rejects_unknown_report():
    with pytest.raises(MT5StatementError, match="No MT5 deals table"):
        parse_mt5_html("<html><table><tr><td>Orders</td></tr></table></html>")


def test_journal_cli_import_mt5(tmp_path):
    import journal_cli

    output = tmp_path / "from-cli.csv"
    code = journal_cli.cmd_import_mt5(Namespace(report=str(FIXTURE), out=output))

    assert code == 0
    with output.open(encoding="utf-8") as file:
        assert len(list(csv.DictReader(file))) == 3


# ─────────────── Разбор недоверенного ввода: чужие отчёты ───────────────
# Отчёт приходит от постороннего брокера, поэтому ветки разбора чисел, дат и
# направления — прямой риск исказить сумму сделки. До этих тестов они не были
# покрыты: модуль показывал 89%.


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        # Американский формат: запятая — разделитель тысяч.
        ("1,234.56", 1234.56),
        # Европейский: наоборот. Перепутать их — ошибиться в 1000 раз.
        ("1.234,56", 1234.56),
        ("1234,56", 1234.56),
        # Разделители тысяч, которые ставят разные терминалы.
        ("1 234,56", 1234.56),
        ("1'234.56", 1234.56),
        ("12 345.67", 12345.67),
        ("0,5", 0.5),
        # Убыток в скобках — так пишут в бухгалтерских выгрузках.
        ("(45.20)", -45.2),
        # Пустое и нечисловое не должно ронять импорт всего отчёта.
        ("", 0.0),
        ("   ", 0.0),
        ("n/a", 0.0),
        ("-", 0.0),
    ],
)
def test_number_understands_both_decimal_conventions(raw, expected):
    from forex_toolkit.mt5_statement import _number

    assert _number(raw) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("in", "in"),
        ("вход", "in"),
        ("out", "out"),
        ("выход", "out"),
        # Закрытие встречным ордером — тоже выход, иначе сделка не сойдётся.
        ("out by", "out"),
        ("close by", "out"),
        ("выход встречным", "out"),
        ("in/out", "inout"),
        ("разворот", "inout"),
        ("мусор", ""),
    ],
)
def test_entry_direction_covers_localised_and_close_by_deals(raw, expected):
    from forex_toolkit.mt5_statement import _entry

    assert _entry(raw) == expected


def test_unsupported_time_names_the_offending_value():
    from forex_toolkit.mt5_statement import _timestamp

    with pytest.raises(MT5StatementError, match="не дата"):
        _timestamp("не дата")


def _deals_table(rows: str) -> str:
    header = (
        "<tr><th colspan='14'>Deals</th></tr>"
        "<tr><th>Time</th><th>Deal</th><th>Symbol</th><th>Type</th>"
        "<th>Direction</th><th>Volume</th><th>Price</th><th>Order</th>"
        "<th>Commission</th><th>Fee</th><th>Swap</th><th>Profit</th>"
        "<th>Balance</th><th>Comment</th></tr>"
    )
    return f"<html><body><table>{header}{rows}</table></body></html>"


def test_open_position_is_reported_as_a_warning_not_a_silent_drop():
    """Незакрытая позиция не попадает в журнал — про неё надо сказать вслух."""
    html = _deals_table(
        "<tr><td>2026.06.01 09:10:00</td><td>1</td><td>EURUSD</td><td>buy</td>"
        "<td>in</td><td>0.10</td><td>1.10000</td><td>1</td><td>0</td><td>0</td>"
        "<td>0</td><td>0</td><td></td><td></td></tr>"
        "<tr><td>2026.06.01 10:00:00</td><td>2</td><td>EURUSD</td><td>sell</td>"
        "<td>out</td><td>0.04</td><td>1.10200</td><td>2</td><td>0</td><td>0</td>"
        "<td>0</td><td>8.00</td><td></td><td></td></tr>"
    )

    result = parse_mt5_html(html)

    assert len(result.trades) == 1
    assert any("open position" in w for w in result.warnings), result.warnings


def test_report_without_a_single_closed_trade_is_rejected():
    """Открытых позиций мало — импортировать нечего, и это ошибка, не тишина."""
    html = _deals_table(
        "<tr><td>2026.06.01 09:10:00</td><td>1</td><td>EURUSD</td><td>buy</td>"
        "<td>in</td><td>0.10</td><td>1.10000</td><td>1</td><td>0</td><td>0</td>"
        "<td>0</td><td>0</td><td></td><td></td></tr>"
    )

    with pytest.raises(MT5StatementError, match="No completed trades"):
        parse_mt5_html(html)


def test_path_and_html_string_give_the_same_result():
    from_path = parse_mt5_html(FIXTURE)
    from_text = parse_mt5_html(FIXTURE.read_text(encoding="utf-8"))

    assert from_path.trades == from_text.trades


@pytest.mark.parametrize("encoding", ["utf-16", "utf-8-sig"])
def test_report_saved_by_the_terminal_is_readable(tmp_path, encoding):
    """MT5 пишет отчёт в UTF-16: раньше команда отвечала «сделок нет»."""
    report = tmp_path / "report.html"
    report.write_text(FIXTURE.read_text(encoding="utf-8"), encoding=encoding)

    expected = parse_mt5_html(FIXTURE).trades
    assert parse_mt5_html(report).trades == expected
    assert parse_mt5_html(str(report)).trades == expected
