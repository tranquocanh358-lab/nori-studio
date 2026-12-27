"""Statistics on R multiples. Confidence intervals resample whole weeks because trades cluster in time."""
import random

WEEK = 7 * 86_400_000


def summary(trades, alpha=0.05, seed=7, n_boot=4000):
    r = [t["r"] for t in trades]
    if not r:
        return {"n": 0}
    win, loss = sum(x for x in r if x > 0), -sum(x for x in r if x < 0)
    eq = peak = dd = 0.0
    for t in sorted(trades, key=lambda t: (t["exit_ts"], t.get("symbol", ""))):
        eq += t["r"]
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    wk = {}
    for t in trades:
        a = wk.setdefault(t["entry_ts"] // WEEK, [0.0, 0])
        a[0] += t["r"]
        a[1] += 1
    b, rng = list(wk.values()), random.Random(seed)
    m = sorted((lambda s: sum(x[0] for x in s) / sum(x[1] for x in s))(rng.choices(b, k=len(b))) for _ in range(n_boot))
    return {"n": len(r), "mean_r": sum(r) / len(r), "total_r": eq, "win_rate": sum(x > 0 for x in r) / len(r),
            "profit_factor": win / loss if loss else None, "max_dd_r": dd,
            "ci_low": m[int(alpha / 2 * n_boot)], "ci_high": m[min(n_boot - 1, int((1 - alpha / 2) * n_boot))]}
