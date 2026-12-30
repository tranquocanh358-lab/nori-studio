import unittest
from compare import csv_rows,compare,write_csv,cell,FIELDS

HEADER=",".join(FIELDS)+"\n"
def row(s,sku="A",unit="cai",qty="2",price="100",total="200",vat="excluded",source="demo"):
    return ",".join((s,sku,unit,qty,price,total,vat,source))+"\n"
def data(*rows):return compare(csv_rows(HEADER+"".join(rows)))

class QuoteTests(unittest.TestCase):
    def test_lowest(self):
        r=data(row("S1"),row("S2",price="90",total="180"))
        self.assertEqual(r[0]["status"],"COMPARABLE")
        self.assertEqual(r[0]["lowest_comparable_supplier"],"S2")
    def test_tie(self):
        self.assertEqual(data(row("S1"),row("S2"))[0]["lowest_comparable_supplier"],"S1; S2")
    def test_missing(self):
        r=data(row("S1"),row("S2",sku="B"))
        self.assertEqual(len(r),4);self.assertTrue(all(x["status"]=="MISSING" for x in r))
    def test_unit_qty(self):
        r=data(row("S1"),row("S2",unit="hop",qty="1",total="100"))
        self.assertIn("UNIT_MISMATCH",r[0]["status"]);self.assertIn("QTY_MISMATCH",r[0]["status"]);self.assertEqual(r[0]["lowest_comparable_supplier"],"")
    def test_bad_total(self):
        self.assertIn("TOTAL_MISMATCH",data(row("S1"),row("S2",total="199"))[0]["status"])
    def test_vat(self):
        self.assertIn("VAT_UNCLEAR",data(row("S1"),row("S2",vat="included"))[0]["status"])
        self.assertIn("VAT_UNCLEAR",data(row("S1",vat="unknown"),row("S2",vat="unknown"))[0]["status"])
    def test_duplicate(self):
        self.assertIn("DUPLICATE",data(row("S1"),row("S1"),row("S2"))[0]["status"])
    def test_invalid_numeric(self):
        for bad in ("NaN","-1","1e4","1 000","0"):
            with self.subTest(bad=bad),self.assertRaises(ValueError):data(row("S1"),row("S2",qty=bad))
    def test_formula_safe_and_source(self):
        r=data(row("=X",source="@fake"),row("S2"))
        output=write_csv(r)
        self.assertIn("'=X",output);self.assertIn("'@fake",output)
        self.assertEqual(cell("  =1+1"),"'  =1+1")
    def test_decimal_rounding(self):
        r=data(row("S1",qty="1.25",price="10.1",total="13"),row("S2",qty="1.25",price="10.2",total="13"))
        self.assertEqual(r[0]["status"],"COMPARABLE")

if __name__=="__main__":unittest.main()
