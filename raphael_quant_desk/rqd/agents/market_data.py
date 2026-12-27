"""Agent 1: market data. Downloads candles, checks their integrity and refuses stale data."""
import time
from concurrent.futures import ThreadPoolExecutor

from ..config import TF_MS, read_json, write_json
from ..sim import costs_for
from ..transport import read
from . import Report


class StaleData(RuntimeError):
    pass


def now_ms():
    return int(time.time() * 1000)


def last_closed_open(tf, now):
    return now // TF_MS[tf] * TF_MS[tf] - TF_MS[tf]


def path(home, sym, tf):
    return home / "candles" / f"{sym}_{tf}.json"


def load(home, sym, tf):
    return read_json(path(home, sym, tf), [])


def _rows(raw):
    return [[int(k[0])] + [float(x) for x in k[1:6]] for k in raw]


def fetch(cfg, home, sym, tf, now=None):
    """Update one series. Only closed candles are ever stored."""
    now, ms = now or now_ms(), TF_MS[tf]
    have = {r[0]: r for r in load(home, sym, tf)}
    end = last_closed_open(tf, now)
    base = {"category": "USDT-FUTURES", "symbol": sym + "USDT", "interval": tf}
    new = _rows(read(cfg["endpoint"], "getKlineCandlestick", {**base, "limit": "200"}))
    start = now - cfg["history_days"] * 86_400_000
    meta = read_json(home / "candles" / "meta.json", {})  # first request time, so late listings are not re-downloaded
    seen = meta.get(f"{sym}_{tf}", now)
    if not have or seen > start + 2 * ms or max(have) < end - 190 * ms:
        stop, step = min([r[0] for r in new]), 100 * ms
        lo = max(have) if have and max(have) < stop and seen <= start + 2 * ms else start
        ends = list(range(stop, lo, -step))
        q = lambda e: _rows(read(cfg["endpoint"], "getKlineCandlestickHistory",
                                 {**base, "limit": "100", "startTime": str(e - step), "endTime": str(e)}))
        with ThreadPoolExecutor(6) as p:
            for rows in p.map(q, ends):
                new += rows
    for r in new:
        if r[0] <= end:
            have[r[0]] = r
        write_json(home / "candles" / "meta.json", {**meta, f"{sym}_{tf}": min(seen, start)})
    rows = [have[t] for t in sorted(have)]
    write_json(path(home, sym, tf), rows)
    return rows


def integrity(rows, tf):
    """Return a list of problems; an empty list means the series is usable."""
    if len(rows) < 2:
        return ["no data"]
    bad, ms = [], TF_MS[tf]
    ts = [r[0] for r in rows]
    if any(b <= a for a, b in zip(ts, ts[1:])):
        bad.append("timestamps not strictly increasing")
    if any(t % ms for t in ts):
        bad.append("timestamp off the grid")
    if any(not (0 < l <= min(o, c) and max(o, c) <= h and v >= 0) for _, o, h, l, c, v in rows):
        bad.append("impossible OHLCV row")
    full = len(rows) / ((ts[-1] - ts[0]) / ms + 1)
    if full < 0.995:
        bad.append(f"only {full:.2%} of candles present")
    if any(abs(b[1] / a[4] - 1) > 0.05 for a, b in zip(rows, rows[1:]) if b[0] - a[0] == ms):
        bad.append("open differs from previous close by more than 5%")
    return bad


def assert_fresh(rows, tf, cfg, now=None):
    now = now or now_ms()
    want = last_closed_open(tf, now - cfg["stale"]["candle_grace_s"] * 1000)
    if not rows or rows[-1][0] < want:
        raise StaleData(f"{tf} data ends at {rows[-1][0] if rows else None}, expected {want}")


def tickers(cfg, syms, now=None):
    raw = read(cfg["endpoint"], "getTickers", {"category": "USDT-FUTURES", "symbols": ",".join(s + "USDT" for s in syms)})
    now = now or now_ms()
    out = {}
    for t in raw:
        if now - int(t["ts"]) > cfg["stale"]["ticker_max_age_s"] * 1000:
            raise StaleData(f"ticker {t['symbol']} is {(now - int(t['ts'])) / 1000:.0f}s old")
        out[t["symbol"][:-4]] = {k: float(t[k]) for k in ("lastPrice", "markPrice", "bid1Price", "ask1Price", "fundingRate")}
    return out


def instruments(cfg, home, syms):
    raw = read(cfg["endpoint"], "getInstruments", {"category": "USDT-FUTURES", "symbols": ",".join(s + "USDT" for s in syms)})
    out = {r["baseCoin"]: {"status": r["status"], "taker": float(r["takerFeeRate"]), "maker": float(r["makerFeeRate"]),
                           "min_qty": float(r["minOrderQty"]), "min_notional": float(r["minOrderAmount"]),
                           "qty_dp": int(r["quantityPrecision"]), "price_dp": int(r["pricePrecision"]),
                           "max_leverage": float(r["maxLeverage"])} for r in raw}
    write_json(home / "instruments.json", out)
    return out


def universe(cfg):
    return sorted({(s, c["timeframe"]) for c in cfg["strategies"].values() for s in c["symbols"]})


def run(cfg, home):
    rep, series = Report("market_data"), universe(cfg)
    syms = sorted({s for s, _ in series})
    for s, tf in series:
        rows = fetch(cfg, home, s, tf)
        bad = integrity(rows, tf)
        try:
            assert_fresh(rows, tf, cfg)
        except StaleData as e:
            bad.append(str(e))
        rep.check(f"{s} {tf}", not bad, "; ".join(bad) or f"{len(rows)} candles, {(rows[-1][0] - rows[0][0]) / 86_400_000:.0f} days")
    spec = instruments(cfg, home, syms)
    rep.check("contracts online", all(s in spec and spec[s]["status"] == "online" for s in syms), f"{len(spec)} contracts")
    fee = cfg["costs"]["taker_fee"]
    rep.check("taker fee matches model", all(spec[s]["taker"] <= fee for s in spec), f"model {fee}")
    tk = tickers(cfg, syms)
    rep.check("tickers fresh", len(tk) == len(syms), f"{len(tk)} tickers")
    half = {s: (t["ask1Price"] / t["bid1Price"] - 1) / 2 for s, t in tk.items()}
    over = [s for s in half if half[s] > costs_for(cfg["costs"], s)["slippage_entry"]]
    w = max(half, key=half.get)
    rep.check("half spread within slippage model", not over, ", ".join(over) or f"widest {w} {half[w]:.4%}")
    last = {s: load(home, s, tf)[-1][4] for s, tf in series}
    rep.check("candles agree with tickers", all(abs(last[s] / tk[s]["lastPrice"] - 1) < 0.1 for s in tk), "within 10% of last closed candle")
    rep.data = {"tickers": tk}
    return rep
