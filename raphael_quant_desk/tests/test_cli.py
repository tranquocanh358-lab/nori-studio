import pytest
from conftest import walk

from rqd import cli, paper
from rqd.agents import market_data as md
from rqd.agents.risk import KillSwitch


@pytest.fixture
def desk(cfg, home, tmp_path, monkeypatch):
    for v in cfg["strategies"].values():
        v["symbols"] = ["A", "B"]
        for i, s in enumerate(v["symbols"]):
            ms = 3_600_000 if v["timeframe"] == "1H" else 14_400_000
            md.write_json(md.path(home, s, v["timeframe"]), walk(4000 if ms > 4e6 else 12000, i, ms))
    monkeypatch.setattr(cli, "load", lambda: cfg)
    monkeypatch.setattr(paper, "FROZEN", tmp_path / "frozen.json")
    monkeypatch.setattr(paper.frozen, "__defaults__", (tmp_path / "frozen.json",))
    return home


def test_backtest_audit_and_locked_gates(desk, cfg, capsys):
    assert cli.main(["backtest"]) == 0
    assert "gate 2" in capsys.readouterr().out
    assert cli.main(["audit"]) == 0
    g = cli.gates(cfg, desk)
    assert not (g["gate1"] or g["gate2"] or g["gate3"] or g["gate4"])
    cli.main(["tickets"])
    assert "No tickets" in capsys.readouterr().out


def test_kill_resume_and_tampered_log(desk):
    cli.main(["kill", "drill"])
    assert KillSwitch(desk).active
    cli.main(["resume", "drill over"])
    assert not KillSwitch(desk).active
    p = desk / "audit.jsonl"
    p.write_text(p.read_text().replace("drill over", "nothing"))
    with pytest.raises(SystemExit):
        cli.main(["paper"])
    assert KillSwitch(desk).active
