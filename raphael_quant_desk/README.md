# Raphael Quant Desk

Research system for USDT perpetuals. It verifies data, backtests, paper trades and, only when the evidence
passes, writes trade tickets for a human to review. **It has no code that can submit a live order.**

Python 3.11+, standard library only. Tests: `python3 -m pytest -q`.

## Agents
Six deterministic modules in `rqd/agents`; none of them calls an LLM.

| Agent | Job |
| --- | --- |
| `market_data` | Download closed candles, contract specs and tickers; integrity and stale-data guards |
| `strategy` | Three pure signal functions: Donchian breakout 4H, EMA trend 1H, band reversion 4H |
| `backtest` | Walk-forward: pick parameters on 270 past days, score on the next 90 unseen days |
| `risk` | Sizing, position, daily-loss and drawdown limits, latching kill switch |
| `auditor` | Replays every trade from raw candles with separate code; look-ahead, ledger, log and source checks |
| `ui` | Renders saved evidence into one mobile page |

## Commands
```
python3 -m rqd verify               # gate 1: market data and contracts
python3 -m rqd account FILE.json    # gate 1: reconcile an exported read-only account snapshot
python3 -m rqd backtest             # gate 2
python3 -m rqd audit                # independent audit
python3 -m rqd freeze               # once: lock parameters and start the paper clock
python3 -m rqd paper                # paper cycle: run after each 4H close (late runs catch up)
python3 -m rqd status | tickets | dashboard
python3 -m rqd kill "reason"        # blocks all new paper entries and all tickets
python3 -m rqd resume "reason"
```

## Gates
1. Data and account reconcile.
2. Out-of-sample: 100+ trades, confidence interval above zero (Bonferroni across strategies, whole weeks resampled),
   profit factor 1.15+, most windows and coins positive, drawdown up to 25R, still positive at 1.5x costs, audit passes.
3. Paper: 28+ days, 30+ closed trades, profit factor 1.1+. A strategy that fails gate 2 is paper traded for observation only.
4. Tickets marked `REQUIRES_HUMAN_REVIEW`, which expire after 15 minutes.

Thresholds were set before results were seen. Do not loosen them to make a strategy pass.

## State and credentials
State lives in `RQD_HOME` (default `~/.rqd`), which must be outside the repository. No credentials are used: market data is
public, and the account snapshot is exported from a session that is already signed in. `paper_frozen.json` is committed so the
paper books can be rebuilt from exchange candles if local state is lost.

## Known limits
- Funding history is only available for 90 days, so funding is modelled as 0.01% per 8 hours, always charged.
- Fills are simulated from candles. If one bar touches stop and target, the stop is assumed to come first.
- Coins were chosen from those trading today, which favours survivors.
- About 15 months of out-of-sample data, from mostly one market regime.
