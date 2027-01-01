"""Монте-Карло из командной строки: мало симуляций — не повод падать."""

import pytest
from monte_carlo import main


@pytest.mark.parametrize("count", ["1", "20"])
def test_fewer_than_a_hundred_simulations(tmp_path, monkeypatch, count):
    out = tmp_path / "mc.png"
    argv = ["monte_carlo.py", "-n", count, "-t", "10", "--seed", "1", "--out", str(out)]
    monkeypatch.setattr("sys.argv", argv)
    assert main() == 0
    assert out.stat().st_size > 0


def test_zero_simulations_is_explained(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["monte_carlo.py", "-n", "0"])
    with pytest.raises(SystemExit):
        main()
    assert "хотя бы одна" in capsys.readouterr().err
