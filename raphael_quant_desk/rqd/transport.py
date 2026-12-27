"""Public, unauthenticated, read-only market transport. Every call is checked against an allowlist."""
import json
import time
import urllib.request

READ_ALLOWLIST = frozenset({"getKlineCandlestick", "getKlineCandlestickHistory", "getTickers", "getInstruments"})


class ForbiddenCall(RuntimeError):
    pass


class MarketDataError(RuntimeError):
    pass


def read(endpoint, name, params, tries=4):
    if name not in READ_ALLOWLIST:
        raise ForbiddenCall(f"{name} is not an allowlisted market-data read")
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": "read", "arguments": {"name": name, "params": params}}}).encode()
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(endpoint, body, {"content-type": "application/json",
                                         "accept": "application/json, text/event-stream", "user-agent": "mcp-client/1.0"})
            raw = urllib.request.urlopen(req, timeout=30).read().decode()
            for line in raw.splitlines():
                if line.startswith("data:"):
                    raw = line[5:]
            out = json.loads(json.loads(raw)["result"]["content"][0]["text"])
            if out.get("success"):
                return out["data"]
            err = out.get("error")
        except Exception as e:  # network or parse failure: retry, then fail loudly
            err = repr(e)
        time.sleep(0.5 * 2 ** i)
    raise MarketDataError(f"{name}: {err}")
