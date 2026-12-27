"""Gate 4. Produces tickets for a human to read. There is deliberately no code path that submits them."""
from .agents.risk import size


class GateClosed(RuntimeError):
    pass


def ticket(strategy, symbol, side, stop_dist, target_dist, price, live_equity, spec, evidence, cfg, now):
    need = ("gate1", "gate2", "gate3", "audit", "kill_switch_off", "data_fresh", "account_fresh", "no_live_position_in_symbol")
    missing = [k for k in need if evidence.get(k) is not True]
    if missing:
        raise GateClosed("no ticket: " + ", ".join(missing))
    q = size(live_equity, stop_dist, price, spec, cfg)
    if not q:
        raise GateClosed("no ticket: size below exchange minimum")
    dp = spec["price_dp"]
    return {"status": "REQUIRES_HUMAN_REVIEW", "submitted": False, "created": now, "expires": now + 15 * 60_000, "strategy": strategy, "symbol": symbol,
            "side": "long" if side > 0 else "short", "qty": q, "reference_price": price, "stop_loss": round(price - side * stop_dist, dp),
            "take_profit": round(price + side * target_dist, dp), "max_leverage": cfg["risk"]["max_leverage"],
            "loss_at_stop_usdt": round(q * stop_dist, 4), "evidence": evidence}
