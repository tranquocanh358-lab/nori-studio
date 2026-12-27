"""Configuration. Contains no credentials: account data is imported from an already
authenticated read-only session and kept in RQD_HOME, outside the repository."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TF_MS = {"1H": 3_600_000, "4H": 14_400_000}


class LiveOrdersForbidden(RuntimeError):
    pass


def load(path=None):
    cfg = json.loads(Path(path or ROOT / "config.json").read_text())
    if cfg.get("live_orders_enabled") is not False:
        raise LiveOrdersForbidden("live_orders_enabled must be false: this system has no live execution path")
    return cfg


def home():
    p = Path(os.environ.get("RQD_HOME", Path.home() / ".rqd")).resolve()
    if p == ROOT or ROOT in p.parents:
        raise RuntimeError("RQD_HOME must be outside the repository")
    for d in ("candles", "live", "paper", "reports"):
        (p / d).mkdir(parents=True, exist_ok=True)
    os.chmod(p / "live", 0o700)
    return p


def write_json(path, obj):
    """Atomic write, so a crash never leaves a half-written state file."""
    path = Path(path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, separators=(",", ":"), sort_keys=True))
    os.replace(tmp, path)


def read_json(path, default=None):
    path = Path(path)
    return json.loads(path.read_text()) if path.exists() else default
