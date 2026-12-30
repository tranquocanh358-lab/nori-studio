"""Strict comparison of structured supplier quotes; no fuzzy matching or AI calls.
Currency VND, exact SKU (case insensitive), all quoted VAT bases must match.
Shipping, discount and payment terms are out of scope; no purchasing recommendation.
"""
import argparse, csv, decimal, io, re
from collections import defaultdict
from pathlib import Path

D=decimal.Decimal
FIELDS=("supplier","sku","unit","qty","unit_price_vnd","reported_total_vnd","vat_basis","source")
OUT=("sku","supplier","unit","qty","unit_price_vnd","reported_total_vnd","calculated_total_vnd",
     "vat_basis","status","lowest_comparable_supplier","source","scope")

def norm(v): return " ".join(str(v or "").split())

def number(v):
    s=norm(v)
    # Reject mixed locale, exponent, negative, NaN and ambiguous separators.
    if not re.fullmatch(r"[0-9]{1,15}(?:\.[0-9]{1,4})?",s): raise ValueError("invalid decimal: use digits and '.' only")
    n=D(s)
    if not n.is_finite() or n<0: raise ValueError("invalid number")
    return n

def csv_rows(text):
    reader=csv.DictReader(io.StringIO(text))
    if reader.fieldnames is None or len(reader.fieldnames)!=len(FIELDS) or set(reader.fieldnames)!=set(FIELDS):
        raise ValueError("CSV fields must match required header exactly")
    output=[]
    for line,r in enumerate(reader,2):
        if None in r or any(r.get(k) is None for k in FIELDS): raise ValueError(f"invalid column count at line {line}")
        a={k:norm(r[k]) for k in FIELDS}
        if not all(a.values()): raise ValueError(f"empty field at line {line}")
        a["sku"]=a["sku"].upper()
        a["unit"]=a["unit"].lower()
        a["vat_basis"]=a["vat_basis"].lower()
        if a["vat_basis"] not in ("included","excluded","unknown"): raise ValueError("vat_basis must be included/excluded/unknown")
        qty,price,total=map(number,(a["qty"],a["unit_price_vnd"],a["reported_total_vnd"]))
        if qty<=0 or price<=0 or total!=total.to_integral_value(): raise ValueError("qty and price must be positive; total is integer VND")
        a["qty"],a["unit_price_vnd"],a["reported_total_vnd"]=qty,price,total
        a["calculated_total_vnd"]=(qty*price).quantize(D("1"),rounding=decimal.ROUND_HALF_UP)
        output.append(a)
    if len({r["supplier"] for r in output})<2: raise ValueError("at least two suppliers required")
    return output

def compare(rows):
    suppliers=sorted({r["supplier"] for r in rows})
    groups=defaultdict(list)
    for r in rows: groups[r["sku"]].append(r)
    out=[]
    for sku,group in sorted(groups.items()):
        by=defaultdict(list)
        for r in group: by[r["supplier"]].append(r)
        flags=[]
        if any(len(v)>1 for v in by.values()):flags.append("DUPLICATE")
        if set(by)!=set(suppliers):flags.append("MISSING")
        if len({r["unit"] for r in group})!=1:flags.append("UNIT_MISMATCH")
        if len({r["qty"] for r in group})!=1:flags.append("QTY_MISMATCH")
        if len({r["vat_basis"] for r in group})!=1 or any(r["vat_basis"]=="unknown" for r in group):flags.append("VAT_UNCLEAR")
        if any(r["reported_total_vnd"]!=r["calculated_total_vnd"] for r in group):flags.append("TOTAL_MISMATCH")
        lowest=""
        if not flags:
            minimum=min(r["calculated_total_vnd"] for r in group)
            lowest="; ".join(sorted(r["supplier"] for r in group if r["calculated_total_vnd"]==minimum))
        status="|".join(flags) if flags else "COMPARABLE"
        for s in suppliers:
            items=by.get(s) or [{"sku":sku,"supplier":s,"source":"not found"}]
            for r in items:
                out.append({**r,"status":status,"lowest_comparable_supplier":lowest,
                  "scope":"Line total only; excludes shipping, extra discounts and payment terms"})
    return out

def cell(v):
    s=format(v,"f") if isinstance(v,D) else str(v or "")
    # Prevent formula execution when untrusted text opens in spreadsheet applications.
    if s.lstrip().startswith(("=","+","-","@")) or s.startswith(("\t","\r","\n")):return "'"+s
    return s

def write_csv(rows):
    o=io.StringIO(newline="")
    w=csv.DictWriter(o,fieldnames=OUT,extrasaction="ignore")
    w.writeheader()
    for row in rows:w.writerow({k:cell(row.get(k,"")) for k in OUT})
    return o.getvalue()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    rows=compare(csv_rows(a.input.read_text(encoding="utf-8-sig")))
    a.output.write_text(write_csv(rows),encoding="utf-8-sig")
    print(f"{len(rows)} output rows, {sum(r['status']=='COMPARABLE' for r in rows)} comparable rows")

if __name__=="__main__":main()
