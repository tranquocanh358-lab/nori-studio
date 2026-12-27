"""Six deterministic specialist agents. Each exposes run(ctx) and returns a Report; none calls an LLM."""
from dataclasses import asdict, dataclass, field


@dataclass
class Report:
    agent: str
    checks: list = field(default_factory=list)
    data: dict = field(default_factory=dict)

    def check(self, name, ok, detail=""):
        self.checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        return bool(ok)

    @property
    def ok(self):
        return bool(self.checks) and all(c["ok"] for c in self.checks)

    def dict(self):
        return {**asdict(self), "ok": self.ok}
