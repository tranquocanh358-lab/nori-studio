"""Agent 6: UI. Renders saved evidence into one self-contained mobile page. It computes no results of its own."""
import json

from ..config import ROOT, read_json
from .market_data import now_ms
from .risk import KillSwitch

AGENTS = ("market_data", "strategy", "backtest", "risk", "auditor", "account")


def collect(cfg, home, gates, audit):
    from .. import paper
    bt, fz = read_json(home / "reports" / "backtest_results.json", {}), paper.frozen()
    rep = {a: read_json(home / "reports" / f"{a}.json") for a in AGENTS}
    ks = KillSwitch(home)
    strat = {}
    for n, v in bt.items():
        c, cur = 0.0, []
        for t in sorted(v["oos"], key=lambda t: t["exit_ts"]):
            c += t["r"]
            cur.append([t["exit_ts"], round(c, 2)])
        strat[n] = {"summary": v["summary"], "curve": cur[::max(1, len(cur) // 150)] + cur[-1:], "checks": v["gate2"],
                    "passed": gates["strategies"][n]["gate2"], "gate3": gates["strategies"][n]["gate3_checks"], "timeframe": cfg["strategies"][n]["timeframe"]}
    books = {n: {"equity": L["equity"], "start": L["start_equity"], "closed": len(L["trades"]), "updated": L["updated"],
                 "open": [{"symbol": s, "side": x["pos"]["side"], "entry": x["pos"]["entry"], "sl": x["pos"]["sl"], "tp": x["pos"]["tp"]}
                          for s, x in L["sims"].items() if x["pos"]]} for n, L in paper.ledgers(home, fz).items()}
    return {"generated": now_ms(), "gates": {k: gates[k] for k in ("gate1", "gate2", "gate3", "gate4")}, "kill": {"active": ks.active, "reason": ks.reason()},
            "live_orders": cfg["live_orders_enabled"], "account": (rep["account"] or {}).get("data"), "strategies": strat, "paper": books,
            "paper_start": fz["start_ts"] if fz else None, "audit": {"ok": audit.verify()[0], "count": len(audit.records()),
            "last": [{k: r[k] for k in ("ts", "agent", "event")} for r in audit.records()[-8:]][::-1]},
            "agents": {a: {"ok": r["ok"], "ts": r["ts"], "n": len(r["checks"]), "failed": [c["name"] for c in r["checks"] if not c["ok"]]} for a, r in rep.items() if r}}


def build(cfg, home, gates, audit):
    data = json.dumps(collect(cfg, home, gates, audit)).replace("<", "\\u003c")
    out = home / "dashboard.html"
    out.write_text((ROOT / "rqd" / "dashboard.html").read_text().replace("__DATA__", data))
    return out
