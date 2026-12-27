import copy

import pytest
from conftest import H4, T0, walk

from rqd import paper
from rqd.account import reconcile
from rqd.agents import Report, auditor, backtest, market_data as md
from rqd.agents.strategy import STRATEGIES, grid, signals
from rqd.audit import AuditLog
from rqd.sim import SymbolSim, costs_for
from rqd.stats import summary

FREE = {"taker_fee": 0, "slippage_entry": 0, "slippage_tp": 0, "slippage_stop": 0, "funding_per_8h": 0}
SPEC = {"qty_dp": 3, "min_qty": 0.001, "min_notional": 5, "price_dp": 3}


def run(bars, sig, costs=FREE, hold=99):
    s, out = SymbolSim(costs, hold), []
    for i, b in enumerate(bars):
        out.append(s.on_bar(b, sig if i == 0 else None, b[0] + H4))
    return [t for t in out if t]


def bar(i, o, h, l, c):
    return [T0 + i * H4, o, h, l, c, 1]


def test_entry_is_next_open_and_target_pays_rr():
    t, = run([bar(0, 1, 101, 1, 100), bar(1, 100, 105, 99, 104), bar(2, 104, 121, 103, 120)], (1, 10, 20))
    assert t["entry"] == 100 and t["entry_ts"] == T0 + H4 and t["reason"] == "target" and t["r"] == pytest.approx(2)


def test_stop_wins_when_bar_touches_both():
    t, = run([bar(0, 1, 101, 1, 100), bar(1, 100, 130, 80, 100)], (1, 10, 20))
    assert t["reason"] == "stop" and t["r"] == pytest.approx(-1)


def test_gap_through_stop_fills_worse_than_stop():
    t, = run([bar(0, 1, 101, 1, 100), bar(1, 100, 101, 99, 100), bar(2, 80, 81, 79, 80)], (1, 10, 20))
    assert t["r"] == pytest.approx(-2)


def test_short_and_time_exit():
    t, = run([bar(0, 1, 101, 1, 100), bar(1, 100, 101, 99, 100), bar(2, 100, 101, 94, 95)], (-1, 10, 20), hold=2)
    assert t["reason"] == "time" and t["r"] == pytest.approx(0.5)


def test_costs_are_charged_exactly(cfg):
    k = cfg["costs"]
    t, = run([bar(0, 1, 101, 1, 100), bar(1, 100, 101, 99, 100), bar(2, 100, 121, 99, 120)], (1, 10, 20), k)
    e = 100 * (1 + k["slippage_entry"])
    x = (e + 20) * (1 - k["slippage_tp"])
    assert t["r"] == pytest.approx((x - e - k["taker_fee"] * (x + e) - k["funding_per_8h"] * e) / 10)


def test_wide_tick_coin_pays_more(cfg):
    a, b = costs_for(cfg["costs"], "ADA"), costs_for(cfg["costs"], "BTC")
    assert a["slippage_entry"] == pytest.approx(b["slippage_entry"] + 0.0004) and a["taker_fee"] == b["taker_fee"]


@pytest.mark.parametrize("name", list(STRATEGIES))
def test_signals_never_use_the_future(cfg, name):
    rows = walk(700, 3)
    for p in (grid(cfg["strategies"][name]["grid"])[0], grid(cfg["strategies"][name]["grid"])[-1]):
        full = signals(name, rows, p)
        for i in [k for k, x in enumerate(full) if x][:15] + [300, 450]:
            assert signals(name, rows[:i + 1], p)[-1] == full[i]


def wf(cfg, drift=0.0, seed=20):
    sc = {**cfg["strategies"]["donchian_breakout"], "symbols": ["A", "B", "C"]}
    data = {s: walk(4000, seed + i, drift=drift) for i, s in enumerate(sc["symbols"])}
    return sc, data, backtest.walk_forward("donchian_breakout", sc, data, cfg)


def test_random_walk_does_not_pass_gate2(cfg):
    _, _, res = wf(cfg)
    s, _, checks = backtest.gate2(res, cfg)
    assert s["n"] > 50 and not all(c["ok"] for c in checks)


def test_walk_forward_picks_from_the_past_only(cfg):
    sc, data, res = wf(cfg)
    cut = res["folds"][2]["start"]
    changed = {s: [r if r[0] < cut else [r[0]] + [x * 3 for x in r[1:5]] + [1] for r in rows] for s, rows in data.items()}
    again = backtest.walk_forward("donchian_breakout", sc, changed, cfg)
    assert [f["params"] for f in again["folds"][:3]] == [f["params"] for f in res["folds"][:3]]
    assert [f["train_r"] for f in again["folds"][:3]] == [f["train_r"] for f in res["folds"][:3]]


def test_auditor_agrees_then_catches_tampering(cfg, home):
    sc, data, res = wf(cfg)
    for s, rows in data.items():
        md.write_json(md.path(home, s, "4H"), rows)
    cfg["strategies"] = {"donchian_breakout": sc}
    res["summary"] = summary(res["oos"])
    r = Report("a")
    auditor.check_backtest(r, {"donchian_breakout": res}, cfg, home)
    assert r.ok, r.checks
    for field, delta in (("r", 0.01), ("entry", 1.0)):
        bad = copy.deepcopy(res)
        bad["oos"][5][field] += delta
        r = Report("a")
        auditor.check_backtest(r, {"donchian_breakout": bad}, cfg, home)
        assert not r.ok


def test_integrity_and_stale_guard(cfg):
    rows = walk(400, 1)
    now = rows[-1][0] + H4 + 600_000
    assert md.integrity(rows, "4H") == []
    md.assert_fresh(rows, "4H", cfg, now)
    with pytest.raises(md.StaleData):
        md.assert_fresh(rows[:-1], "4H", cfg, now)
    with pytest.raises(md.StaleData):
        md.assert_fresh([], "4H", cfg, now)
    assert md.integrity(rows[:100] + rows[120:], "4H")
    bad = copy.deepcopy(rows)
    bad[7][2] = 0.1
    assert md.integrity(bad, "4H")


def test_stale_ticker_is_refused(cfg, monkeypatch):
    t = {"symbol": "BTCUSDT", "ts": "1000", **dict.fromkeys(("lastPrice", "markPrice", "bid1Price", "ask1Price", "fundingRate"), "1")}
    monkeypatch.setattr(md, "read", lambda *a: [t])
    assert md.tickers(cfg, ["BTC"], now=30_000)
    with pytest.raises(md.StaleData):
        md.tickers(cfg, ["BTC"], now=90_000)


def paper_setup(cfg, home, tmp_path, n=900):
    sy = ["A", "B"]
    for v in cfg["strategies"].values():
        v["symbols"], v["timeframe"] = sy, "4H"
    rows = {(s, "4H"): walk(n, 40 + i, drift=0.0005) for i, s in enumerate(sy)}
    p = tmp_path / "frozen.json"
    paper.freeze({k: grid(v["grid"])[0] for k, v in cfg["strategies"].items()}, cfg, T0 + 400 * H4, p)
    return paper.frozen(p), rows, dict.fromkeys(sy, SPEC), p


def test_paper_is_the_same_in_one_go_or_step_by_step(cfg, home, tmp_path):
    fz, rows, spec, _ = paper_setup(cfg, home, tmp_path)
    log = AuditLog(home / "audit.jsonl")
    now = lambda n: T0 + n * H4 + 600_000
    one = paper.cycle(cfg, home, log, fz, rows, spec, now(900))
    for p in (home / "paper").glob("*.json"):
        p.unlink()
    for n in (420, 421, 600, 900):
        many = paper.cycle(cfg, home, log, fz, {k: v[:n] for k, v in rows.items()}, spec, now(n))
    drop = lambda b: {n: {k: v for k, v in L.items() if k != "updated"} for n, L in b.items()}
    assert sum(len(L["trades"]) for L in one.values()) > 10 and drop(one) == drop(many)
    r = Report("a")
    for L in one.values():
        auditor.check_paper(r, L)
    assert r.ok
    assert drop(paper.cycle(cfg, home, log, fz, rows, spec, now(900))) == drop(many)  # no new bars, no change


def test_paper_refuses_stale_data_and_obeys_kill_switch(cfg, home, tmp_path):
    from rqd.agents.risk import KillSwitch
    fz, rows, spec, _ = paper_setup(cfg, home, tmp_path)
    log = AuditLog(home / "audit.jsonl")
    with pytest.raises(md.StaleData):
        paper.cycle(cfg, home, log, fz, rows, spec, T0 + 905 * H4)
    assert not list((home / "paper").glob("*.json"))
    KillSwitch(home, log).trip("test")
    L = paper.cycle(cfg, home, log, fz, rows, spec, T0 + 900 * H4 + 600_000)
    assert all(b["trades"] == [] and b["equity"] == b["start_equity"] for b in L.values()) and sum(b["vetoed"] for b in L.values()) > 0


def test_frozen_file_cannot_be_changed(cfg, home, tmp_path):
    _, _, _, p = paper_setup(cfg, home, tmp_path)
    with pytest.raises(RuntimeError):
        paper.freeze({}, cfg, 0, p)
    p.write_text(p.read_text().replace('"start_equity":1000.0', '"start_equity":9000.0'))
    with pytest.raises(RuntimeError):
        paper.frozen(p)


def account_doc():
    fill = {"symbol": "XUSDT", "posSide": "short", "side": "sell", "cumExecQty": "2", "feeDetail": [{"fee": "0.12"}]}
    pos = {"symbol": "XUSDT", "posSide": "short", "total": "2", "avgPrice": "100", "markPrice": "99", "unrealisedPnl": "2", "positionBalance": "20",
           "openFeeTotal": "-0.12", "totalFunding": "0", "leverage": "10", "liquidationPrice": "109"}
    return {"snapshot": {"asOf": 1_000_000, "balance": {"usdtEquity": "101.88", "coins": [{"coin": "USDT", "equity": "79.88"}]}, "positions": [pos],
                         "strategyOrders": [{"symbol": "XUSDT", "posSide": "short", "qty": "2", "stopLoss": "105", "takeProfit": "90"}]},
            "orders": [fill], "transfers_usdt": [100]}


def test_account_reconciles_and_flags_problems(cfg):
    assert reconcile(account_doc(), cfg, 1_000_000).ok
    assert not reconcile(account_doc(), cfg, 1_000_000 + 3_600_000).ok
    for f in (lambda d: d["snapshot"]["strategyOrders"].clear(), lambda d: d["orders"].clear(), lambda d: d["transfers_usdt"].append(5),
              lambda d: d["snapshot"]["balance"].update(usdtEquity="150")):
        d = account_doc()
        f(d)
        assert not reconcile(d, cfg, 1_000_000).ok
