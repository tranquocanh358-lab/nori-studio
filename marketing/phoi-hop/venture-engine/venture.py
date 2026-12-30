"""Venture Engine v0.1 — deterministic opportunity and monthly net-income gates.
No network, AI calls, banking actions, or automatic purchases. Private input files
must stay outside the public repository. Synthetic examples only in source.
"""
import argparse
import datetime as dt
import json
from pathlib import Path

MONTHLY_GOAL = 5_000_000  # VND, strictly greater than target
MAX_DEVELOPMENT_PERCENT = 20  # proposed cap, never permission to spend

def money(v, name):
    if isinstance(v, bool) or not isinstance(v,int) or v < 0:
        raise ValueError(f"{name} must be a non-negative integer VND")
    return v

def opportunity(o):
    price=money(o.get("price_vnd",0),"price")
    expense=money(o.get("estimated_cost_vnd",0),"cost")
    if o.get("prohibited") or o.get("upfront_payment_required"):
        return {"id":o["id"],"state":"REJECT","reason":"risk or upfront cost"}
    # Evidence is a pointer to an independently checked record, not permission to contact.
    has_evidence=(o.get("buyer_intent") in ("inbound_request","funded_contract")
                  and bool(o.get("evidence_ref")) and o.get("evidence_verified") is True
                  and o.get("payout_verified") is True)
    if not has_evidence or price <= expense:
        return {"id":o["id"],"state":"RESEARCH","reason":"no verified buyer/payout or positive estimated margin"}
    if o.get("qc_passed") is not True:
        return {"id":o["id"],"state":"PROTOTYPE","reason":"buyer/payout verified, quality not checked"}
    return {"id":o["id"],"state":"OWNER_REVIEW","expected_net_vnd":price-expense,
            "reason":"review scope, approval and actual payment separately"}

def monthly(entries, month):
    dt.date.fromisoformat(month+"-01")
    settled=refund=cost=unconfirmed=0
    ids=set()
    for row in entries:
        date=dt.date.fromisoformat(row["date"])
        x=money(row["amount_vnd"],"amount")
        ident=row["id"]
        if not ident or ident in ids: raise ValueError("duplicate or empty entry ID")
        ids.add(ident)
        kind=row["kind"]
        if kind not in ("receipt","refund","cost"): raise ValueError("invalid ledger kind")
        if date.isoformat()[:7]!=month: continue
        if row.get("status")!="confirmed" or not row.get("evidence_ref"):
            if kind=="receipt": unconfirmed+=x
            continue
        if kind=="receipt": settled+=x
        elif kind=="refund": refund+=x
        else: cost+=x
    net=settled-refund-cost
    return {"month":month,"verified_receipts_vnd":settled,"verified_refunds_vnd":refund,
            "verified_costs_vnd":cost,"verified_net_vnd":net,"unconfirmed_receipts_vnd":unconfirmed,
            "over_5m_net":net>MONTHLY_GOAL,
            "max_development_proposal_vnd":max(0,net)*MAX_DEVELOPMENT_PERCENT//100,
            "upgrade_state":"PROPOSE_OWNER_APPROVAL" if net>MONTHLY_GOAL else "WAIT",
            "spending_authorized":False}

def run(payload, month):
    return {"opportunities":[opportunity(o) for o in payload.get("opportunities",[])],
            "ledger":monthly(payload.get("ledger",[]),month),
            "note":"This is a decision aid. Evidence must be verified by the operator; no automatic contact, purchase, payment or deployment."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--private-input",type=Path,help="Local private JSON; never commit it")
    p.add_argument("--month",required=True,help="Vietnam local accounting month YYYY-MM")
    a=p.parse_args()
    data=json.loads(a.private_input.read_text()) if a.private_input else {"opportunities":[
       {"id":"DEMO-quote-compare","price_vnd":149000,"estimated_cost_vnd":0,
        "buyer_intent":"unverified","payout_verified":False}],"ledger":[]}
    print(json.dumps(run(data,a.month),indent=2,ensure_ascii=False))

if __name__=="__main__":main()
