"""Agent 2: strategy. Pure functions: closed candles in, signals out.

A signal at index i uses rows[0..i] only and is executed at the open of i+1.
signals(name, rows, params) -> list aligned with rows; each item is None or (side, stop_dist, target_dist).
"""
import itertools
import math

from . import Report

WARMUP = 250


def ema(x, n):
    a, e, out = 2 / (n + 1), x[0], []
    for v in x:
        e += (v - e) * a
        out.append(e)
    return out


def atr(rows, n=14):
    a, out, prev = None, [], rows[0][4]
    for _, _, h, l, c, _ in rows:
        tr = max(h - l, abs(h - prev), abs(l - prev))
        a = tr if a is None else a + (tr - a) / n
        out.append(a)
        prev = c
    return out


def _pack(rows, sides, p):
    a = atr(rows)
    return [(s, p["sl_atr"] * a[i], p["rr"] * p["sl_atr"] * a[i]) if s and i >= WARMUP else None for i, s in enumerate(sides)]


def donchian_breakout(rows, p):
    """Close beyond the previous n-bar extreme, in the direction of the 200 EMA."""
    c, n = [r[4] for r in rows], p["n"]
    e, side = ema(c, 200), [0] * len(rows)
    for i in range(WARMUP, len(rows)):
        w = rows[i - n:i]
        if c[i] > e[i] and c[i] > max(r[2] for r in w):
            side[i] = 1
        elif c[i] < e[i] and c[i] < min(r[3] for r in w):
            side[i] = -1
    return _pack(rows, side, p)


def ema_trend(rows, p):
    """Fast EMA crosses slow EMA on the same side of the 200 EMA."""
    c = [r[4] for r in rows]
    f, s, e, side = ema(c, p["fast_slow"][0]), ema(c, p["fast_slow"][1]), ema(c, 200), [0] * len(rows)
    for i in range(WARMUP, len(rows)):
        if f[i] > s[i] and f[i - 1] <= s[i - 1] and c[i] > e[i]:
            side[i] = 1
        elif f[i] < s[i] and f[i - 1] >= s[i - 1] and c[i] < e[i]:
            side[i] = -1
    return _pack(rows, side, p)


def band_reversion(rows, p):
    """Close outside the 20-bar band against the 200 EMA trend: buy dips in uptrends, sell rallies in downtrends."""
    c = [r[4] for r in rows]
    e, side = ema(c, 200), [0] * len(rows)
    for i in range(WARMUP, len(rows)):
        w = c[i - 19:i + 1]
        m = sum(w) / 20
        sd = math.sqrt(sum((x - m) ** 2 for x in w) / 20)
        if c[i] > e[i] and c[i] < m - p["z"] * sd:
            side[i] = 1
        elif c[i] < e[i] and c[i] > m + p["z"] * sd:
            side[i] = -1
    return _pack(rows, side, p)


STRATEGIES = {f.__name__: f for f in (donchian_breakout, ema_trend, band_reversion)}


def signals(name, rows, params):
    return STRATEGIES[name](rows, params)


def grid(spec):
    return [dict(zip(spec, v)) for v in itertools.product(*spec.values())]


def run(cfg, home):
    from .market_data import load
    rep = Report("strategy")
    for name, sc in cfg["strategies"].items():
        rows = load(home, sc["symbols"][0], sc["timeframe"])
        sg = signals(name, rows, grid(sc["grid"])[0])
        n = sum(x is not None for x in sg)
        rep.check(name, len(sg) == len(rows) and n > 0 and all(x is None or (x[0] in (1, -1) and x[1] > 0 and x[2] > 0) for x in sg),
                  f"{len(grid(sc['grid']))} parameter sets, {n} sample signals on {sc['symbols'][0]}")
    return rep
