import unittest
from venture import monthly,opportunity,run
def item(i,amount,kind="receipt",status="confirmed",ref="receipt-confirmed",date="2026-12-20"):
    return {"id":i,"date":date,"amount_vnd":amount,"kind":kind,"status":status,"evidence_ref":ref}

class VentureTests(unittest.TestCase):
    def test_empty_not_income(self):
        self.assertEqual(monthly([],"2026-12")["verified_net_vnd"],0)
    def test_pending_not_income(self):
        r=monthly([item("a",6_000_000,status="pending")],"2026-12")
        self.assertEqual(r["verified_net_vnd"],0);self.assertEqual(r["unconfirmed_receipts_vnd"],6_000_000)
    def test_threshold_strict(self):
        self.assertFalse(monthly([item("a",5_000_000)],"2026-12")["over_5m_net"])
        self.assertTrue(monthly([item("b",5_000_001)],"2026-12")["over_5m_net"])
    def test_refunds_costs(self):
        r=monthly([item("a",6_000_000),item("b",500000,"refund"),item("c",1000000,"cost")],"2026-12")
        self.assertEqual(r["verified_net_vnd"],4_500_000);self.assertFalse(r["over_5m_net"])
    def test_month_and_spend(self):
        r=monthly([item("a",6_000_000),item("b",10_000_000,date="2026-11-01")],"2026-12")
        self.assertEqual(r["max_development_proposal_vnd"],1_200_000);self.assertFalse(r["spending_authorized"])
    def test_duplicate_and_bad_amount(self):
        with self.assertRaises(ValueError):monthly([item("a",1),item("a",2)],"2026-12")
        with self.assertRaises(ValueError):monthly([item("a",-2)],"2026-12")
    def test_no_verified_demand(self):
        o={"id":"test","price_vnd":149000,"estimated_cost_vnd":0}
        self.assertEqual(opportunity(o)["state"],"RESEARCH")
    def test_ready_still_requires_review(self):
        o={"id":"test","price_vnd":149000,"estimated_cost_vnd":0,"buyer_intent":"inbound_request","evidence_ref":"local-case-1","evidence_verified":True,"payout_verified":True,"qc_passed":True}
        self.assertEqual(opportunity(o)["state"],"OWNER_REVIEW")
        o["upfront_payment_required"]=True;self.assertEqual(opportunity(o)["state"],"REJECT")

if __name__=="__main__":unittest.main()
