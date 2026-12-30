"""Small native XLSX export; workbook contains literal strings and numeric cells only."""
import argparse, decimal, zipfile
from pathlib import Path
from xml.dom.minidom import parseString
from xml.sax.saxutils import escape
from compare import OUT,csv_rows,compare

NS="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG="http://schemas.openxmlformats.org/package/2006/relationships"
HEADERS=("Mã hàng","Nhà cung cấp","Đơn vị","SL","Đơn giá (đ)","Tổng báo (đ)","Tổng tính (đ)",
         "VAT","Trạng thái","Nhà cung cấp giá thấp","Nguồn","Phạm vi")
WIDTHS=(15,25,12,12,17,18,18,13,29,27,31,60)
NUM_FIELDS={"qty","unit_price_vnd","reported_total_vnd","calculated_total_vnd"}
STATUS_VI={"COMPARABLE":"So sánh được","MISSING":"Thiếu mặt hàng","DUPLICATE":"Trùng mã",
           "UNIT_MISMATCH":"Lệch đơn vị","QTY_MISMATCH":"Lệch số lượng","VAT_UNCLEAR":"VAT chưa rõ",
           "TOTAL_MISMATCH":"Sai tổng"}

def xmltext(value):
    s=str(value)
    # XML 1.0 disallows some control characters.
    return escape("".join(c for c in s if c in "\t\n\r" or (32<=ord(c)<=0xD7FF) or (0xE000<=ord(c)<=0xFFFD) or (0x10000<=ord(c)<=0x10FFFF)))

def col(i):
    s=""
    while i:
        i,r=divmod(i-1,26);s=chr(65+r)+s
    return s

def xc(ref,val,style=0,numeric=False):
    if numeric:
        n=decimal.Decimal(str(val))
        if not n.is_finite():raise ValueError("nonfinite numeric cell")
        return f'<c r="{ref}" s="{style}"><v>{format(n,"f")}</v></c>'
    # Inline string, never formula, even if starts '='.
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{xmltext(val)}</t></is></c>'

def sheet(headers,rows,widths,numeric_fields=(),fields=(),detail=False):
    cols="".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i,w in enumerate(widths,1))
    data=['<row r="1">'+''.join(xc(f"{col(c)}1",h,1) for c,h in enumerate(headers,1))+'</row>']
    for rn,values in enumerate(rows,2):
        cells=[]
        for c,v in enumerate(values,1):
            field=fields[c-1] if fields else ""
            numeric=field in numeric_fields and v not in (None,"")
            style=3 if numeric and field!="qty" else (4 if numeric else 0)
            if detail and field=="status" and v!="COMPARABLE":style=2
            if detail and field=="status":v=" | ".join(STATUS_VI.get(x,x) for x in str(v).split("|"))
            cells.append(xc(f"{col(c)}{rn}",v if v is not None else "",style,numeric))
        data.append(f'<row r="{rn}">'+''.join(cells)+'</row>')
    end=f"{col(len(headers))}{max(1,len(data))}"
    return f'<worksheet xmlns="{NS}"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>{cols}</cols><sheetData>{"".join(data)}</sheetData><autoFilter ref="A1:{end}"/></worksheet>'

STYLES=f"""<styleSheet xmlns="{NS}"><numFmts count="2"><numFmt numFmtId="164" formatCode="#,##0"/><numFmt numFmtId="165" formatCode="0.####"/></numFmts><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><color rgb="FFFFFFFF"/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF173B43"/><bgColor indexed="64"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFFDEDE"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="5"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFill="1" applyFont="1"/><xf numFmtId="0" fontId="0" fillId="3" borderId="0" xfId="0" applyFill="1"/><xf numFmtId="164" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/><xf numFmtId="165" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>"""

def export(rows,output):
    summary=[]
    for sku in sorted({r["sku"] for r in rows}):
        group=[r for r in rows if r["sku"]==sku];status=group[0]["status"]
        winner=group[0]["lowest_comparable_supplier"]
        summary.append((sku," | ".join(STATUS_VI.get(k,k) for k in status.split("|")),winner or "Cần kiểm tra"))
    notes=[("Phạm vi","Chỉ so sánh dòng có cùng mã, đơn vị, số lượng, VAT và tổng đúng."),
           ("Không so","Vận chuyển, chiết khấu ngoài bảng, thuế thực tế, chất lượng nhà cung cấp."),
           ("Nguồn","Kiểm lại báo giá gốc trước quyết định mua. Không tự sửa số nghi lỗi.")]
    types='<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'+''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in (1,2,3))+'</Types>'
    files={"[Content_Types].xml":types,
       "_rels/.rels":f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
       "xl/workbook.xml":f'<workbook xmlns="{NS}" xmlns:r="{REL}"><bookViews><workbookView/></bookViews><sheets><sheet name="Tong quan" sheetId="1" r:id="rId1"/><sheet name="Chi tiet" sheetId="2" r:id="rId2"/><sheet name="Ghi chu" sheetId="3" r:id="rId3"/></sheets></workbook>',
       "xl/_rels/workbook.xml.rels":f'<Relationships xmlns="{PKG}">'+''.join(f'<Relationship Id="rId{i}" Type="{REL}/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in (1,2,3))+f'<Relationship Id="rId4" Type="{REL}/styles" Target="styles.xml"/></Relationships>',
       "xl/styles.xml":STYLES,
       "xl/worksheets/sheet1.xml":sheet(("Mã hàng","Trạng thái","Giá thấp nhất trong nhóm hợp lệ"),summary,(18,48,35)),
       "xl/worksheets/sheet2.xml":sheet(HEADERS,[[r.get(f,"") for f in OUT] for r in rows],WIDTHS,NUM_FIELDS,OUT,True),
       "xl/worksheets/sheet3.xml":sheet(("Mục","Ghi chú"),notes,(20,100))}
    with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED) as z:
        for name,xml in files.items():
            parseString(xml.encode("utf-8"));z.writestr(name,xml.encode("utf-8"))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args();export(compare(csv_rows(a.input.read_text(encoding="utf-8-sig"))),a.output)
    print(f"Native XLSX written: {a.output.name}, {a.output.stat().st_size} bytes")

if __name__=="__main__":main()
