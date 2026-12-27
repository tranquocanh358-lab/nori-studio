"""python -m rqd <command>. Every command is recorded in the audit log."""
import argparse
import json
import sys

from . import paper, tickets
from .account import reconcile
from .agents import auditor, backtest, market_data as md, risk, strategy, ui
from .audit import AuditLog
from .config import home as get_home, load, read_json, write_json
from .stats import summary


def save(home, audit, rep):
    write_json(home / "reports" / f"{rep.agent}.json", {**rep.dict(), "ts": md.now_ms()})
    audit.append(rep.agent, "report", ok=rep.ok, failed=[c["name"] for c in rep.checks if not c["ok"]])
    print(f"[{'PASS' if rep.ok else 'FAIL'}] {rep.agent}")
    for c in rep.checks:
        print("   ", "ok  " if c["ok"] else "FAIL", c["name"], "-", c["detail"])
    return rep.ok


def report(home, name):
    return read_json(home / "reports" / f"{name}.json", {"ok": False, "checks": [], "data": {}, "ts": 0})


def gates(cfg, home):
    """Current gate status, derived only from saved evidence."""
    g1 = report(home, "market_data")["ok"] and report(home, "account")["ok"]
    bt, fz = read_json(home / "reports" / "backtest_results.json", {}), paper.frozen()
    books = paper.ledgers(home, fz)
    audit_ok = report(home, "auditor")["ok"]
    st = {}
    for n in cfg["strategies"]:
        g3 = paper.gate3(books[n], fz, cfg) if n in books else ({"n": 0}, [])
        st[n] = {"gate2": bool(bt.get(n, {}).get("passed")) and audit_ok, "gate2_checks": bt.get(n, {}).get("gate2", []),
                 "gate3": bool(g3[1]) and all(c["ok"] for c in g3[1]), "gate3_checks": g3[1], "paper": g3[0]}
    ready = [n for n, v in st.items() if g1 and v["gate2"] and v["gate3"]]
    return {"gate1": g1, "gate2": any(v["gate2"] for v in st.values()), "gate3": any(v["gate3"] for v in st.values()),
            "gate4": bool(ready), "eligible": ready, "strategies": st}


def paper_cycle(cfg, home, audit):
    fz = paper.frozen()
    if not fz:
        sys.exit("paper trading is not frozen yet: run freeze first")
    keys = {(s, v["timeframe"]) for v in fz["strategies"].values() for s in v["symbols"]}
    series = {(s, tf): md.fetch(cfg, home, s, tf) for s, tf in sorted(keys)}
    spec = md.instruments(cfg, home, sorted({s for s, _ in keys}))
    for n, L in paper.cycle(cfg, home, audit, fz, series, spec).items():
        print(f"PAPER {n}: equity {L['equity']:.2f}, closed {len(L['trades'])}, open {sum(v['pos'] is not None for v in L['sims'].values())}, "
              f"pending {sum(v['pending'] is not None for v in L['sims'].values())}")


def make_tickets(cfg, home, audit):
    g, ks = gates(cfg, home), risk.KillSwitch(home, audit)
    if not g["eligible"]:
        audit.append("tickets", "refused", gates={k: g[k] for k in ("gate1", "gate2", "gate3")})
        print("No tickets: no strategy has passed gates 1 to 3.")
        return []
    acc, fz, out = read_json(home / "reports" / "account.json"), paper.frozen(), []
    now = md.now_ms()
    spec, tk = read_json(home / "instruments.json"), md.tickers(cfg, sorted({s for s, _ in md.universe(cfg)}))
    held = {p["symbol"][:-4] for p in acc["data"]["positions"]}
    fresh = now - acc["data"]["as_of"] <= cfg["stale"]["account_max_age_s"] * 1000
    for n in g["eligible"]:
        sc = fz["strategies"][n]
        for s in sc["symbols"]:
            rows = md.load(home, s, sc["timeframe"])
            md.assert_fresh(rows, sc["timeframe"], cfg)
            x = strategy.signals(n, rows, fz["params"][n])[-1]
            if x:
                ev = {"gate1": g["gate1"], "gate2": True, "gate3": True, "audit": audit.verify()[0], "kill_switch_off": not ks.active,
                      "data_fresh": True, "account_fresh": fresh, "no_live_position_in_symbol": s not in held}
                try:
                    out.append(tickets.ticket(n, s, *x, tk[s]["lastPrice"], acc["data"]["equity"], spec[s], ev, cfg, now))
                except tickets.GateClosed as e:
                    print(n, s, e)
    write_json(home / "reports" / "tickets.json", out)
    audit.append("tickets", "generated", count=len(out))
    print(json.dumps(out, indent=1))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="rqd")
    ap.add_argument("command", choices=["verify", "account", "strategy", "backtest", "audit", "risk", "freeze", "paper", "tickets", "status", "dashboard", "kill", "resume"])
    ap.add_argument("arg", nargs="?", default="")
    a = ap.parse_args(argv)
    cfg, home = load(), get_home()
    log = AuditLog(home / "audit.jsonl")
    ok, d = log.verify()
    if not ok:
        risk.KillSwitch(home).trip("audit log: " + d)
        if a.command not in ("status", "dashboard"):
            sys.exit("audit log failed verification: " + d)
    log.append("cli", "command", command=a.command)
    c = a.command
    if c == "verify":
        ok = save(home, log, md.run(cfg, home))
    elif c == "account":
        ok = save(home, log, reconcile(json.load(open(a.arg)), cfg))
    elif c == "strategy":
        ok = save(home, log, strategy.run(cfg, home))
    elif c == "backtest":
        ok = save(home, log, backtest.run(cfg, home))
        for n, v in read_json(home / "reports" / "backtest_results.json").items():
            print(f"{n}: {'PASSED' if v['passed'] else 'NOT PASSED'} gate 2")
            for x in v["gate2"]:
                print("   ", "ok  " if x["ok"] else "FAIL", x["name"], "-", x["detail"])
    elif c == "audit":
        ok = save(home, log, auditor.run(cfg, home, log))
    elif c == "risk":
        ok = save(home, log, risk.run(cfg, home, log))
    elif c == "freeze":
        paper.freeze({n: v["next_params"] for n, v in read_json(home / "reports" / "backtest_results.json").items()}, cfg, md.now_ms())
        log.append("paper", "frozen", sha256=paper.frozen()["sha256"])
    elif c == "paper":
        try:
            paper_cycle(cfg, home, log)
        except (md.StaleData, RuntimeError) as e:
            log.append("paper", "cycle_refused", error=str(e))
            sys.exit(f"paper cycle refused: {e}")
    elif c == "tickets":
        make_tickets(cfg, home, log)
    elif c == "status":
        g = gates(cfg, home)
        print({k: g[k] for k in ("gate1", "gate2", "gate3", "gate4")}, "kill switch:", risk.KillSwitch(home).active)
    elif c == "dashboard":
        print(ui.build(cfg, home, gates(cfg, home), log))
    elif c == "kill":
        risk.KillSwitch(home, log).trip(a.arg or "manual")
    elif c == "resume":
        risk.KillSwitch(home, log).resume(a.arg)
    return 0 if ok else 1
