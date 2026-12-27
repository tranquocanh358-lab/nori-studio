"""Agent 4: risk. Position sizing, portfolio limits and the kill switch."""
import math

from ..config import read_json, write_json
from . import Report
from .market_data import now_ms

DAY = 86_400_000


class KillSwitch:
    """Latching: once tripped it stays on until a human resumes it with a reason."""

    def __init__(self, home, audit=None):
        self.path, self.audit = home / "KILL.json", audit

    @property
    def active(self):
        try:
            return bool(read_json(self.path, {"active": False})["active"])
        except Exception:  # an unreadable switch counts as tripped
            return True

    def reason(self):
        try:
            return read_json(self.path, {}).get("reason", "")
        except Exception:
            return "kill file unreadable"

    def trip(self, reason):
        if not self.active:
            write_json(self.path, {"active": True, "reason": reason, "ts": now_ms()})
            if self.audit:
                self.audit.append("risk", "kill_switch_on", reason=reason)

    def resume(self, reason):
        if not reason.strip():
            raise ValueError("a reason is required to resume")
        write_json(self.path, {"active": False, "reason": reason, "ts": now_ms()})
        if self.audit:
            self.audit.append("risk", "kill_switch_off", reason=reason)


def size(equity, stop_dist, price, spec, cfg):
    """Quantity that loses risk_per_trade at the stop, capped by leverage and rounded down. 0 means not tradable."""
    r = cfg["risk"]
    if min(equity, stop_dist, price) <= 0:
        return 0.0
    q = min(equity * r["risk_per_trade"] / stop_dist, equity * r["max_leverage"] / price)
    q = math.floor(q * 10 ** spec["qty_dp"] + 1e-9) / 10 ** spec["qty_dp"]
    return q if q >= spec["min_qty"] and q * price >= spec["min_notional"] else 0.0


def day_of(ts):
    return ts // DAY


def allow_entry(book, ts, killed, cfg):
    """book: equity, peak, day, day_start, open. Returns (allowed, reason)."""
    r = cfg["risk"]
    start = book["day_start"] if book["day"] == day_of(ts) else book["equity"]
    if killed:
        return False, "kill switch"
    if book["open"] >= r["max_open_positions"]:
        return False, "max open positions"
    if book["equity"] <= start * (1 - r["daily_loss_limit"]):
        return False, "daily loss limit"
    if book["equity"] <= book["peak"] * (1 - r["max_drawdown"]):
        return False, "max drawdown"
    return True, "ok"


def run(cfg, home, audit):
    rep, ks, r = Report("risk"), KillSwitch(home, audit), cfg["risk"]
    rep.check("live orders disabled", cfg["live_orders_enabled"] is False)
    rep.check("limits sane", 0 < r["risk_per_trade"] <= 0.02 and r["max_leverage"] <= 3 and r["daily_loss_limit"] <= 0.05,
              f"{r['risk_per_trade']:.1%} per trade, {r['max_leverage']}x, {r['daily_loss_limit']:.0%} daily stop")
    rep.check("kill switch off", not ks.active, ks.reason() if ks.active else "armed and ready")
    return rep
