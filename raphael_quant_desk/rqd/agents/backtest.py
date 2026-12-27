"""Agent 3: backtesting. Rolling walk-forward: choose parameters on the past only, score on the next unseen window."""
from ..config import TF_MS, write_json
from ..sim import SymbolSim, costs_for
from ..stats import summary
from . import Report
from .market_data import load
from .strategy import grid, signals

DAY = 86_400_000


def simulate(rows, sig, costs, max_hold, tf):
    sim, out = SymbolSim(costs, max_hold), []
    for bar, s in zip(rows, sig):
        t = sim.on_bar(bar, s, bar[0] + TF_MS[tf])
        if t:
            out.append(t)
    return out


def stressed(costs, x):
    return {k: v * x for k, v in costs.items()}


def all_trades(name, sc, data, params, costs, x=1.0):
    out = []
    for sym, rows in data.items():
        for t in simulate(rows, signals(name, rows, params), stressed(costs_for(costs, sym), x), sc["max_hold_bars"], sc["timeframe"]):
            out.append({**t, "symbol": sym})
    return out


def pick(cands, lo, hi, min_n):
    """Best mean R among trades fully closed inside [lo, hi). Purges trades still open at the boundary."""
    best = None
    for i, tr in enumerate(cands):
        r = [t["r"] for t in tr if t["entry_ts"] >= lo and t["exit_ts"] <= hi]
        if len(r) >= min_n and (best is None or sum(r) / len(r) > best[1]):
            best = (i, sum(r) / len(r), len(r))
    return best


def walk_forward(name, sc, data, cfg):
    wf, costs, ps = cfg["walk_forward"], cfg["costs"], grid(sc["grid"])
    cands = [all_trades(name, sc, data, p, costs) for p in ps]
    hard = [all_trades(name, sc, data, p, costs, cfg["gate2"]["cost_stress"]) for p in ps]
    t0, t1 = min(r[0][0] for r in data.values()), max(r[-1][0] for r in data.values())
    folds, oos, oos_hard, start = [], [], [], t0 + wf["train_days"] * DAY
    busy = {}
    while start < t1:
        end = min(start + wf["test_days"] * DAY, t1 + 1)
        b = pick(cands, start - wf["train_days"] * DAY, start, wf["min_train_trades"])
        if b:
            test = []
            for t in sorted((t for t in cands[b[0]] if start <= t["entry_ts"] < end), key=lambda t: t["entry_ts"]):
                if t["entry_ts"] >= busy.get(t["symbol"], 0):  # no overlap across parameter switches
                    busy[t["symbol"]] = t["exit_ts"]
                    test.append({**t, "fold": len(folds), "params": ps[b[0]]})
            keys = {(t["symbol"], t["entry_ts"]) for t in test}
            oos += test
            oos_hard += [t for t in hard[b[0]] if (t["symbol"], t["entry_ts"]) in keys]
            folds.append({"start": start, "end": end, "params": ps[b[0]], "train_r": b[1], "train_n": b[2],
                          "test_n": len(test), "test_r": sum(t["r"] for t in test) / len(test) if test else None})
        start = end
    last = pick(cands, t1 - wf["train_days"] * DAY, t1 + TF_MS[sc["timeframe"]], wf["min_train_trades"])
    return {"folds": folds, "oos": oos, "oos_hard": oos_hard, "next_params": ps[last[0]] if last else ps[0], "trials": len(ps)}


def gate2(res, cfg):
    g, n = cfg["gate2"], len(cfg["strategies"])
    s = summary(res["oos"], g["family_alpha"] / n)  # Bonferroni across the strategies tested
    h = summary(res["oos_hard"])
    f = [x["test_r"] for x in res["folds"] if x["test_r"] is not None]
    by = {}
    for t in res["oos"]:
        by.setdefault(t["symbol"], []).append(t["r"])
    if not s["n"]:
        return s, h, [{"name": "out-of-sample trades", "ok": False, "detail": "0"}]
    pf, ps = sum(x > 0 for x in f) / len(f), sum(sum(v) > 0 for v in by.values()) / len(by)
    c = lambda name, ok, d: {"name": name, "ok": bool(ok), "detail": d}
    return s, h, [
        c("enough out-of-sample trades", s["n"] >= g["min_oos_trades"], f"{s['n']} (need {g['min_oos_trades']})"),
        c("mean R confidently above zero", s["ci_low"] > 0, f"{s['mean_r']:+.3f}R, interval {s['ci_low']:+.3f} to {s['ci_high']:+.3f}"),
        c("profit factor", (s["profit_factor"] or 0) >= g["min_profit_factor"], f"{s['profit_factor'] or 0:.2f} (need {g['min_profit_factor']})"),
        c("positive test windows", pf >= g["min_positive_fold_share"], f"{pf:.0%} of {len(f)}"),
        c("positive coins", ps >= g["min_positive_symbol_share"], f"{ps:.0%} of {len(by)}"),
        c("drawdown", s["max_dd_r"] <= g["max_drawdown_r"], f"{s['max_dd_r']:.1f}R (limit {g['max_drawdown_r']}R)"),
        c("survives higher costs", h["n"] and h["mean_r"] > 0, f"{h['mean_r']:+.3f}R at {g['cost_stress']}x costs" if h["n"] else "none")]


def run(cfg, home):
    rep, out = Report("backtest"), {}
    for name, sc in cfg["strategies"].items():
        data = {s: load(home, s, sc["timeframe"]) for s in sc["symbols"]}
        res = walk_forward(name, sc, data, cfg)
        s, h, checks = gate2(res, cfg)
        out[name] = {**res, "summary": s, "stress": h, "gate2": checks, "passed": all(c["ok"] for c in checks)}
        rep.check(f"{name} walk-forward ran", len(res["folds"]) >= 3, f"{len(res['folds'])} windows, {s['n']} out-of-sample trades")
    write_json(home / "reports" / "backtest_results.json", out)
    rep.data = {k: {"passed": v["passed"], "summary": v["summary"]} for k, v in out.items()}
    return rep
