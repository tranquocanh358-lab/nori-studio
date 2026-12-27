import random

import pytest

from rqd import config

H4 = 14_400_000
T0 = 1_700_006_400_000 // H4 * H4


@pytest.fixture
def cfg():
    return config.load()


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("RQD_HOME", str(tmp_path))
    return config.home()


def walk(n, seed, ms=H4, t0=T0, vol=0.01, drift=0.0):
    rng, p, out = random.Random(seed), 100.0, []
    for i in range(n):
        o, pts = p, [p]
        for _ in range(12):
            p *= 1 + rng.gauss(drift / 12, vol / 12 ** 0.5)
            pts.append(p)
        out.append([t0 + i * ms, o, max(pts), min(pts), p, 1.0])
    return out
