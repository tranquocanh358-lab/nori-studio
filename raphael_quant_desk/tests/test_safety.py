import json
import re

import pytest

from rqd import config, tickets, transport
from rqd.agents import Report, auditor
from rqd.agents.risk import KillSwitch, allow_entry, day_of, size
from rqd.audit import AuditLog

SPEC = {"qty_dp": 4, "min_qty": 0.0001, "min_notional": 5, "price_dp": 1}


def test_config_refuses_live_orders(tmp_path):
    c = config.load()
    c["live_orders_enabled"] = True
    p = tmp_path / "c.json"
    p.write_text(json.dumps(c))
    with pytest.raises(config.LiveOrdersForbidden):
        config.load(p)


@pytest.mark.parametrize("name", ["placeOrder", "setLeverage", "getAccountSnapshot", "write"])
def test_transport_only_allows_public_reads(name, monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("network was reached"))
    with pytest.raises(transport.ForbiddenCall):
        transport.read("https://x", name, {})


def test_state_must_live_outside_repo(monkeypatch):
    monkeypatch.setenv("RQD_HOME", str(config.ROOT / "state"))
    with pytest.raises(RuntimeError):
        config.home()


def test_repo_scan_is_clean_and_detects_problems(tmp_path):
    r = Report("x")
    auditor.check_source(r)
    assert r.ok, r.checks
    (tmp_path / "a.py").write_text('api_key = "' + "a1" * 12 + '"\nx = "place' + 'Order"')
    r = Report("x")
    auditor.check_source(r, tmp_path)
    assert [c["ok"] for c in r.checks] == [False, False]


def test_audit_log_detects_edit_delete_and_truncation(tmp_path):
    log = AuditLog(tmp_path / "a.jsonl")
    for i in range(5):
        log.append("t", "e", i=i)
    assert log.verify()[0]
    good = log.path.read_text()
    log.path.write_text(good.replace('"i":2', '"i":9'))
    assert not log.verify()[0]
    lines = good.splitlines(True)
    log.path.write_text("".join(lines[:2] + lines[3:]))
    assert not log.verify()[0]
    log.path.write_text("".join(lines[:4]))
    assert not log.verify()[0]


def test_kill_switch_latches_and_needs_a_reason(home):
    k = KillSwitch(home, AuditLog(home / "a.jsonl"))
    assert not k.active
    k.trip("test")
    assert KillSwitch(home).active
    with pytest.raises(ValueError):
        k.resume(" ")
    k.resume("checked")
    assert not k.active
    k.path.write_text("{broken")
    assert k.active


def test_size_respects_risk_leverage_and_minimums(cfg):
    q = size(1000, 1000, 50000, SPEC, cfg)
    assert q == 0.01 and q * 1000 <= 10
    assert size(1000, 1, 50000, SPEC, cfg) * 50000 <= 3000
    assert size(10, 5000, 50000, SPEC, cfg) == 0
    assert size(1000, 0, 50000, SPEC, cfg) == 0


def test_portfolio_limits(cfg):
    ts = 1_800_000_000_000
    b = {"equity": 1000, "peak": 1000, "day": day_of(ts), "day_start": 1000, "open": 0}
    assert allow_entry(b, ts, False, cfg)[0]
    assert allow_entry(b, ts, True, cfg)[1] == "kill switch"
    assert allow_entry({**b, "open": 3}, ts, False, cfg)[1] == "max open positions"
    assert allow_entry({**b, "equity": 950}, ts, False, cfg)[1] == "daily loss limit"
    assert allow_entry({**b, "equity": 850, "day_start": 850}, ts, False, cfg)[1] == "max drawdown"


EV = dict.fromkeys(("gate1", "gate2", "gate3", "audit", "kill_switch_off", "data_fresh", "account_fresh", "no_live_position_in_symbol"), True)


@pytest.mark.parametrize("missing", list(EV))
def test_ticket_needs_every_piece_of_evidence(cfg, missing):
    with pytest.raises(tickets.GateClosed, match=missing):
        tickets.ticket("s", "BTC", 1, 1000, 2000, 50000, 1000, SPEC, {**EV, missing: False}, cfg, 0)


def test_ticket_is_for_human_review_only(cfg):
    t = tickets.ticket("s", "BTC", -1, 1000, 2000, 50000, 1000, SPEC, EV, cfg, 0)
    assert t["status"] == "REQUIRES_HUMAN_REVIEW" and t["submitted"] is False
    assert t["stop_loss"] == 51000 and t["take_profit"] == 48000 and t["loss_at_stop_usdt"] <= 10
    assert not [n for n in dir(tickets) if re.search("submit|send|place", n)]
