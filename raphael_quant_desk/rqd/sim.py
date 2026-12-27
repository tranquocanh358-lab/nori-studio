"""One-symbol execution simulator, shared by the backtest and by paper trading so both fill identically.

Conservative rules: enter at the next open plus slippage; if a bar touches stop and target, the stop wins;
a gap through the stop fills at the open; taker fee on both sides; funding is always charged, never earned.
"""


SLIP = ("slippage_entry", "slippage_tp", "slippage_stop")


def costs_for(costs, sym):
    """Costs for one coin. Coins whose price tick is wide relative to price pay extra slippage."""
    x = costs.get("wide_tick_extra", {}).get(sym, 0)
    return {k: v + (x if k in SLIP else 0) for k, v in costs.items() if k != "wide_tick_extra"}


class SymbolSim:
    def __init__(self, costs, max_hold, state=None):
        self.k, self.max_hold = costs, max_hold
        self.pos, self.pending = (state or {}).get("pos"), (state or {}).get("pending")

    def state(self):
        return {"pos": self.pos, "pending": self.pending}

    def on_bar(self, bar, signal, next_open_ts, approve=None):
        """Process one closed bar; returns a finished trade or None. approve(pending, open) may veto an entry."""
        t, o, h, l, c, _ = bar
        k, done = self.k, None
        if self.pending:
            side, sd, td, sig_ts = self.pending
            self.pending = None
            qty = approve(side, sd, o, t) if approve else 1.0
            if qty:
                e = o * (1 + side * k["slippage_entry"])
                self.pos = {"side": side, "signal_ts": sig_ts, "entry_ts": t, "entry": e, "sl": e - side * sd, "tp": e + side * td,
                            "risk": sd, "qty": qty, "bars": 0}
        if self.pos:
            p = self.pos
            s = p["side"]
            p["bars"] += 1
            x = why = None
            if (l <= p["sl"]) if s > 0 else (h >= p["sl"]):
                raw = min(o, p["sl"]) if s > 0 else max(o, p["sl"])
                x, why = raw * (1 - s * k["slippage_stop"]), "stop"
            elif (h >= p["tp"]) if s > 0 else (l <= p["tp"]):
                x, why = p["tp"] * (1 - s * k["slippage_tp"]), "target"
            elif p["bars"] >= self.max_hold:
                x, why = c * (1 - s * k["slippage_entry"]), "time"
            if x is not None:
                done, self.pos = self._close(p, x, why, next_open_ts), None
        if self.pos is None and signal and done is None:
            self.pending = [*signal, t]
        return done

    def _close(self, p, x, why, ts):
        gross = p["side"] * (x - p["entry"])
        fee = self.k["taker_fee"] * (p["entry"] + x)
        fund = self.k["funding_per_8h"] * p["entry"] * (ts - p["entry_ts"]) / 28_800_000
        net = gross - fee - fund
        return {**p, "exit_ts": ts, "exit": x, "reason": why, "fee": fee * p["qty"], "funding": fund * p["qty"],
                "pnl": net * p["qty"], "r": net / p["risk"]}
