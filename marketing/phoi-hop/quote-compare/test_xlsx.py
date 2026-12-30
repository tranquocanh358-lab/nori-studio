import tempfile,unittest,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
from compare import csv_rows,compare,FIELDS
from xlsx_export import export,NS

class WorkbookTests(unittest.TestCase):
    def test_xlsx_native_and_numbers_no_formula(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/"sample.xlsx"
            data=",".join(FIELDS)+"\n=evil,X,cai,2,100,200,excluded,@src\nB,X,cai,2,90,180,excluded,s2\n"
            export(compare(csv_rows(data)),target)
            with zipfile.ZipFile(target) as z:
                self.assertIsNone(z.testzip())
                self.assertIn("xl/worksheets/sheet3.xml",z.namelist())
                for f in z.namelist():ET.fromstring(z.read(f))
                ns={"m":NS}
                root=ET.fromstring(z.read("xl/worksheets/sheet2.xml"))
                self.assertEqual(root.findall(".//m:f",ns),[])
                self.assertTrue(any("=evil" in (t.text or "") for t in root.findall(".//m:t",ns)))
                self.assertTrue(any(c.find("m:v",ns) is not None for c in root.findall(".//m:c",ns)))

if __name__=="__main__":unittest.main()
