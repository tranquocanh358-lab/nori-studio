"""Append-only, hash-chained audit log. Editing or removing any earlier line breaks the chain."""
import fcntl
import hashlib
import json
import time
from pathlib import Path

GENESIS = "0" * 64


def _digest(prev, body):
    return hashlib.sha256((prev + json.dumps(body, sort_keys=True, separators=(",", ":"))).encode()).hexdigest()


class AuditLog:
    def __init__(self, path):
        self.path = Path(path)
        self.head = self.path.with_suffix(".head")

    def append(self, agent, event, **data):
        with open(self.path, "a+") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            last, n = GENESIS, 0
            for line in f:
                last, n = json.loads(line)["hash"], n + 1
            body = {"seq": n, "ts": int(time.time() * 1000), "agent": agent, "event": event, "data": data}
            h = _digest(last, body)
            f.write(json.dumps({**body, "prev": last, "hash": h}, separators=(",", ":")) + "\n")
            f.flush()
            self.head.write_text(f"{n} {h}")  # detects truncation of the tail
        return h

    def records(self):
        return [json.loads(x) for x in self.path.read_text().splitlines()] if self.path.exists() else []

    def verify(self):
        prev, rows = GENESIS, self.records()
        for i, r in enumerate(rows):
            body = {k: r[k] for k in ("seq", "ts", "agent", "event", "data")}
            if r["seq"] != i or r["prev"] != prev or r["hash"] != _digest(prev, body):
                return False, f"chain broken at line {i}"
            prev = r["hash"]
        if rows and self.head.exists() and self.head.read_text() != f"{rows[-1]['seq']} {prev}":
            return False, "log tail was truncated"
        return True, f"{len(rows)} records intact"
