import pytest

from forex_toolkit.risk_exposure import (
    Position,
    allocate_risk,
    currency_exposure,
    effective_risk,
    risk_summary,
)


def test_correlated_positions_raise_effective_risk() -> None:
    positions = [Position("EUR/USD", "long", 10), Position("GBPUSD", "long", 10)]
    assert effective_risk(positions) == pytest.approx(19.235384, rel=1e-6)


def test_opposite_direction_reduces_correlated_risk() -> None:
    positions = [Position("EURUSD", "long", 10), Position("GBPUSD", "short", 10)]
    assert effective_risk(positions) == pytest.approx(5.477226, rel=1e-6)


@pytest.mark.parametrize("written", ["EUR/USD", "eur-usd", "EUR USD"])
def test_pair_is_read_like_in_other_calculators(written: str) -> None:
    """«EUR-USD» понимали все расчёты, кроме совокупного риска."""
    assert Position(written, "long", 10).pair == "EURUSD"


def test_currency_exposure_respects_base_quote_and_direction() -> None:
    result = currency_exposure(
        [
            Position("EURUSD", "long", 10),
            Position("USDJPY", "short", 5),
        ]
    )
    assert result == {"EUR": 10, "USD": -15, "JPY": 5}


def test_allocation_and_summary() -> None:
    allocations = allocate_risk(20, [20, 40])
    assert allocations == [10, 10]
    summary = risk_summary(1000, 2, [Position("EURUSD", "long", 10)])
    assert summary["remaining_usd"] == 10
    assert summary["nominal_percent"] == 1


@pytest.mark.parametrize(
    "position",
    [
        ("EUR", "long", 1),
        ("EURUSD", "buy", 1),
        ("EURUSD", "long", -1),
    ],
)
def test_invalid_position(position: tuple[str, str, float]) -> None:
    with pytest.raises(ValueError):
        Position(*position)


def test_unknown_relationship_is_the_worst_case() -> None:
    """Пары без данных считались независимыми — оценка риска занижалась."""
    for direction in ("long", "short"):
        positions = [Position("XAUUSD", "long", 10), Position("EURUSD", direction, 10)]
        assert effective_risk(positions) == pytest.approx(20)
