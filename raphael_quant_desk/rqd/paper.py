"""Paper trading. Own ledger, own balance, never touches or reads live-account data.

Deterministic: the ledger depends only on the frozen parameters, the start time and exchange candles,
so it can be rebuilt from paper_frozen.json if local state is lost.
"""
import hashlib
import json

from .agents import market_data as md
from .agents.risk import KillSwitch, allow_entry, day_of, size
from .agents.strategy import signals
from .config import ROOT, TF_MS, read_json, write_json
from .sim import SymbolSim, costs_for

FROZEN = ROOT / "paper_frozen.json"


def _sha(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True).encode()).hexdigest()


def freeze(params, cfg, start_ts, path=FROZEN):
    if path.exists():
        raise RuntimeError("paper parameters are already frozen; changing them would reset the out-of-sample clock")
    body = {"start_ts": start_ts, "params": params, "costs": cfg["costs"], "risk": cfg["risk"], "start_equity": cfg["paper"]["start_equity"],
            "strategies": {k: {x: v[x] for x in ("timeframe", "symbols", "max_hold_bars")} for k, v in cfg["strategies"].items()}}
    write_json(path, {**body, "sha256": _sha(body)})


def frozen(path=FROZEN):
    f = read_json(path)
    if f and f["sha256"] != _sha({k: v for k, v in f.items() if k != "sha256"}):
        raise RuntimeError("paper_frozen.json was modified after it was frozen")
    return f


def ledger_path(home, name):
    return home / "paper" / f"{name}.json"


def ledgers(home, fz):
    return {n: read_json(ledger_path(home, n)) for n in (fz or {}).get("strategies", {}) if ledger_path(home, n).exists()}


def new_ledger(fz, name):
    e = fz["start_equity"]
    return {"account": "PAPER", "strategy": name, "start_ts": fz["start_ts"], "start_equity": e, "equity": e, "peak": e, "day": 0, "day_start": e,
            "cursor": {}, "sims": {}, "trades": [], "vetoed": 0, "curve": [[fz["start_ts"], e]]}


def cycle(cfg, home, audit, fz, series, spec, now=None):
    """Advance every book over the candles closed since its last cycle. series: {(sym, tf): rows}.

    Each strategy has its own paper book, so one strategy cannot use up another's position slots.
    """
    now = now or md.now_ms()
    for (s, tf), rows in series.items():  # one stale series stops the whole cycle before anything changes
        md.assert_fresh(rows, tf, cfg, now)
    return {n: _advance(n, {**cfg, "risk": fz["risk"]}, home, audit, fz, series, spec, now) for n in sorted(fz["strategies"])}


def _advance(name, cfg, home, audit, fz, series, spec, now):
    ks, sc = KillSwitch(home, audit), fz["strategies"][name]
    path, tf = ledger_path(home, name), sc["timeframe"]
    L, events, sims, log = read_json(path) or new_ledger(fz, name), [], {}, []
    if L["account"] != "PAPER":
        raise RuntimeError("refusing to use a non-paper ledger")
    for s in sc["symbols"]:
        rows, cur = series[(s, tf)], L["cursor"].get(s, 0)
        sims[s] = SymbolSim(costs_for(fz["costs"], s), sc["max_hold_bars"], L["sims"].get(s))
        for b, x in zip(rows, signals(name, rows, fz["params"][name])):
            close = b[0] + TF_MS[tf]
            if close > fz["start_ts"] and b[0] > cur:  # only candles that closed after the freeze
                events.append((close, s, b, x))
    for close, s, b, x in sorted(events, key=lambda e: e[:2]):
        if L["day"] != day_of(close):
            L["day"], L["day_start"] = day_of(close), L["equity"]

        def approve(side, sd, price, ts):
            ok, why = allow_entry({**L, "open": sum(v.pos is not None for v in sims.values())}, ts, ks.active, cfg)
            q = size(L["equity"], sd, price, spec[s], cfg) if ok else 0
            if not q:
                L["vetoed"] += 1
                log.append(("entry_vetoed", {"strategy": name, "symbol": s, "bar": ts, "reason": why if not ok else "below minimum size"}))
            else:
                log.append(("paper_entry", {"strategy": name, "symbol": s, "bar": ts, "side": side, "qty": q}))
            return q

        t = sims[s].on_bar(b, x, close, approve)
        if t:
            L["equity"] += t["pnl"]
            L["peak"] = max(L["peak"], L["equity"])
            L["trades"].append({**t, "strategy": name, "symbol": s})
            L["curve"].append([close, L["equity"]])
            log.append(("paper_exit", {"strategy": name, "symbol": s, "bar": close, "reason": t["reason"], "pnl": t["pnl"], "r": t["r"]}))
        L["cursor"][s] = b[0]
    L["sims"] = {k: v.state() for k, v in sims.items()}
    L["updated"] = now
    write_json(path, L)
    for ev, d in log:
        audit.append("paper", ev, **d)
    audit.append("paper", "cycle", strategy=name, bars=len(events), equity=L["equity"], open=sum(v.pos is not None for v in sims.values()))
    return L


def gate3(L, fz, cfg, now=None):
    from .stats import summary
    g, now = cfg["gate3"], now or md.now_ms()
    s, days = summary(L["trades"]), (now - fz["start_ts"]) / 86_400_000
    c = lambda n, ok, d: {"name": n, "ok": bool(ok), "detail": d}
    return s, [c("days of paper trading", days >= g["min_days"], f"{days:.1f} of {g['min_days']}"),
               c("closed paper trades", s["n"] >= g["min_closed_trades"], f"{s['n']} of {g['min_closed_trades']}"),
               c("paper profit factor", s["n"] and (s["profit_factor"] or 0) >= g["min_profit_factor"],
                 f"{s['profit_factor'] or 0:.2f} (need {g['min_profit_factor']})" if s["n"] else "no trades yet")]
