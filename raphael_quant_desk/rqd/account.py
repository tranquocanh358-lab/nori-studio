"""Live-account reconciliation. Input is a JSON file exported from the existing authenticated
read-only session: {"snapshot": ..., "orders": [...], "transfers_usdt": [...]}. Nothing here logs in or writes."""
from .agents import Report
from .agents.market_data import now_ms


def reconcile(doc, cfg, now=None):
    rep, now = Report("account"), now or now_ms()
    s, orders = doc["snapshot"], doc.get("orders", [])
    age = (now - int(s["asOf"])) / 1000
    rep.check("snapshot fresh", age <= cfg["stale"]["account_max_age_s"], f"{age:.0f}s old")
    pos, bal = s.get("positions", []), s["balance"]
    cash = sum(float(c["equity"]) for c in bal["coins"] if c["coin"] == "USDT")
    margin = sum(float(p["positionBalance"]) for p in pos)
    upnl = sum(float(p["unrealisedPnl"]) for p in pos)
    eq = float(bal["usdtEquity"])
    rep.check("equity = cash + margin + uPnL", abs(cash + margin + upnl - eq) < max(0.05, eq * 1e-3), f"{cash + margin + upnl:.4f} vs {eq:.4f}")
    for p in pos:
        q, side = float(p["total"]), -1 if p["posSide"] == "short" else 1
        calc = side * (float(p["markPrice"]) - float(p["avgPrice"])) * q
        rep.check(f"{p['symbol']} uPnL", abs(calc - float(p["unrealisedPnl"])) < 0.05 + q * float(p["markPrice"]) * 1e-4, f"{calc:.4f}")
        mine = [o for o in orders if o["symbol"] == p["symbol"] and o["posSide"] == p["posSide"]]
        opened = "sell" if side < 0 else "buy"
        net = sum(float(o["cumExecQty"]) * (1 if o["side"] == opened else -1) for o in mine)
        rep.check(f"{p['symbol']} fills = position", abs(net - q) < 1e-9, f"{net:g} vs {q:g}")
        fee = sum(abs(float(f["fee"])) for o in mine if o["side"] == opened for f in o["feeDetail"])
        rep.check(f"{p['symbol']} fees", abs(fee - abs(float(p["openFeeTotal"]))) < 1e-6, f"{fee:.6f}")
        sl = sum(float(o["qty"]) for o in s.get("strategyOrders", []) if o["symbol"] == p["symbol"] and o["posSide"] == p["posSide"] and o.get("stopLoss"))
        rep.check(f"{p['symbol']} stop covers position", sl >= q - 1e-9, f"{sl:g} of {q:g}")
    if doc.get("transfers_usdt"):
        dep = sum(doc["transfers_usdt"])
        fees = sum(abs(float(f["fee"])) for o in orders for f in o["feeDetail"])
        fund = sum(float(p["totalFunding"]) for p in pos)
        exp = dep - fees + fund + upnl + float(doc.get("closed_pnl_usdt", 0))
        rep.check("deposits - fees + PnL = equity", abs(exp - eq) < 0.05, f"{exp:.4f} vs {eq:.4f}")
        rep.data["deposits"] = dep
    rep.data.update(as_of=int(s["asOf"]), equity=eq, cash=cash, upnl=upnl, positions=[
        {"symbol": p["symbol"], "side": p["posSide"], "qty": float(p["total"]), "entry": float(p["avgPrice"]), "mark": float(p["markPrice"]),
         "leverage": float(p["leverage"]), "upnl": float(p["unrealisedPnl"]), "liq": float(p["liquidationPrice"]),
         "sl": next((float(o["stopLoss"]) for o in s["strategyOrders"] if o["symbol"] == p["symbol"] and o.get("stopLoss")), None),
         "tp": next((float(o["takeProfit"]) for o in s["strategyOrders"] if o["symbol"] == p["symbol"] and o.get("takeProfit")), None)} for p in pos])
    return rep
