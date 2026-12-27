"""Agent 5: independent auditor. Recomputes results from raw candles with its own code.

It does not import the simulator, the statistics module or the risk module; agreement is therefore evidence.
"""
import bisect
import random
import re

from ..config import ROOT, TF_MS, read_json
from . import Report
from .market_data import load


def replay(t, rows, k, max_hold, tf):
    """Re-derive one trade. Returns R, or raises AssertionError naming what does not match."""
    ts = [r[0] for r in rows]
    i, j = bisect.bisect_left(ts, t["entry_ts"]), bisect.bisect_left(ts, t["exit_ts"] - TF_MS[tf])
    d = t["side"]
    assert ts[i] == t["entry_ts"] and ts[i - 1] == t["signal_ts"], "entry is not the bar after the signal"
    fill = rows[i][1] * (1 + d * k["slippage_entry"])
    assert abs(fill / t["entry"] - 1) < 1e-9, "entry fill"
    stop, goal = t["sl"], t["tp"]
    assert abs((fill - stop) * d - t["risk"]) < 1e-6 * fill, "risk distance"
    adverse = lambda r: (r[3] - stop if d == 1 else stop - r[2]) <= 0
    reached = lambda r: (r[2] - goal if d == 1 else goal - r[3]) >= 0
    assert not any(adverse(r) or reached(r) for r in rows[i:j]), "an earlier bar already hit an exit"
    last = rows[j]
    if adverse(last):
        out = (stop if (last[1] - stop) * d > 0 else last[1]) * (1 - d * k["slippage_stop"])
        why = "stop"
    elif reached(last):
        out, why = goal * (1 - d * k["slippage_tp"]), "target"
    else:
        assert j - i + 1 == max_hold, "time exit at the wrong bar"
        out, why = last[4] * (1 - d * k["slippage_entry"]), "time"
    assert why == t["reason"], f"exit reason {t['reason']} should be {why}"
    cost = k["taker_fee"] * (fill + out) + k["funding_per_8h"] * fill * (t["exit_ts"] - t["entry_ts"]) / (8 * 3_600_000)
    return ((out - fill) * d - cost) / t["risk"]


def coin_costs(c, sym):
    extra = c.get("wide_tick_extra", {}).get(sym, 0)
    return {k: (v + extra if k.startswith("slippage") else v) for k, v in c.items() if not isinstance(v, dict)}


def check_backtest(rep, bt, cfg, home):
    from .strategy import WARMUP, signals  # used only as a black box for the look-ahead test
    rng = random.Random(11)
    for name, res in bt.items():
        sc = cfg["strategies"][name]
        tf, bad, rs = sc["timeframe"], [], []
        data = {s: load(home, s, tf) for s in sc["symbols"]}
        for t in res["oos"]:
            try:
                r = replay(t, data[t["symbol"]], coin_costs(cfg["costs"], t["symbol"]), sc["max_hold_bars"], tf)
                rs.append(r)
                if abs(r - t["r"]) > 1e-6:
                    bad.append(f"{t['symbol']} R {t['r']:.4f} vs {r:.4f}")
            except (AssertionError, IndexError) as e:
                bad.append(f"{t['symbol']} {t['entry_ts']}: {e}")
        rep.check(f"{name}: trades replay from raw candles", not bad, bad[0] if bad else f"{len(rs)} of {len(res['oos'])} match")
        m = sum(rs) / len(rs) if rs else 0
        rep.check(f"{name}: reported mean", rs and abs(m - res["summary"]["mean_r"]) < 1e-6, f"{m:+.4f}R")
        leak = 0
        for t in rng.sample(res["oos"], min(12, len(res["oos"]))):
            rows = data[t["symbol"]]
            i = next(n for n, r in enumerate(rows) if r[0] == t["signal_ts"])
            sg = signals(name, rows[:i + 1], t["params"])[-1] if i >= WARMUP else None
            leak += sg is None or sg[0] != t["side"] or abs(sg[1] - t["risk"]) > 1e-9 * t["entry"]
        rep.check(f"{name}: no look-ahead", leak == 0, "signals unchanged when the future is removed" if not leak else f"{leak} signals changed")
        f = res["folds"]
        rep.check(f"{name}: windows do not overlap", all(a["end"] <= b["start"] for a, b in zip(f, f[1:])) and
                  all(f[t["fold"]]["start"] <= t["entry_ts"] < f[t["fold"]]["end"] for t in res["oos"]), f"{len(f)} windows")
        seen = {}
        for t in sorted(res["oos"], key=lambda t: t["entry_ts"]):
            seen.setdefault(t["symbol"], []).append(t)
        rep.check(f"{name}: one position per coin", all(a["exit_ts"] <= b["entry_ts"] for v in seen.values() for a, b in zip(v, v[1:])))


SECRET = re.compile(r"(api[_-]?(key|secret)|passphrase|access[_-]?token|private[_-]?key)\W{1,4}[A-Za-z0-9_\-]{12,}", re.I)
WRITE_CALL = re.compile(r"placeOrder|modifyOrder|setLeverage|\"name\":\s*\"write\"|transfer\(|withdraw", re.I)


def check_source(rep, root=ROOT):
    files = [p for p in root.rglob("*") if p.suffix in (".py", ".json", ".md", ".toml") and p.is_file()]
    src = [p for p in files if p.suffix == ".py" and p.name != "auditor.py" and "tests" not in p.parts]
    a = [p.name for p in files if SECRET.search(p.read_text())]
    b = [p.name for p in src if WRITE_CALL.search(p.read_text())]
    rep.check("no credentials in the repository", not a, ", ".join(a) or f"{len(files)} files scanned")
    rep.check("no live order code", not b, ", ".join(b) or f"{len(src)} modules scanned")


def check_paper(rep, L):
    tot = L["start_equity"] + sum(t["pnl"] for t in L["trades"])
    n = L["strategy"]
    rep.check(f"{n}: paper ledger adds up", abs(tot - L["equity"]) < 1e-6 and L["account"] == "PAPER", f"{tot:.2f} paper USDT")
    rep.check(f"{n}: paper trades start after the freeze", all(t["entry_ts"] >= L["start_ts"] - 14_400_000 and t["exit_ts"] > L["start_ts"] for t in L["trades"]), f"{len(L['trades'])} closed trades")


def run(cfg, home, audit):
    rep = Report("auditor")
    bt = read_json(home / "reports" / "backtest_results.json")
    if bt:
        check_backtest(rep, bt, cfg, home)
    else:
        rep.check("backtest present", False, "run the backtest first")
    books = sorted((home / "paper").glob("*.json"))
    for p in books:
        check_paper(rep, read_json(p))
    if not books:
        rep.check("paper ledger", True, "not started")
    ok, d = audit.verify()
    rep.check("audit log chain", ok, d)
    check_source(rep)
    return rep
