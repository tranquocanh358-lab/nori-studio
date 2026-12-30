"""Public AI discovery spike: no credentials, no inference, no arbitrary URL fetch."""
import argparse, datetime as dt, json, math, re, sys, time
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen

HN = "https://hacker-news.firebaseio.com/v0"
GH = "https://api.github.com/search/repositories"
KEYWORDS = {"mcp": 4, "agent": 4, "llm": 4, "local model": 4, "inference": 4,
            "ocr": 5, "pdf": 4, "document": 4, "workflow": 3, "automation": 3,
            "coding": 3, "open source": 2, "ai": 2, "benchmark": 3, "token": 4}

def now():
    return dt.datetime.now(dt.timezone.utc)

def clean(value, n=200):
    return " ".join(str(value or "").split())[:n]

def canonical(url):
    if not isinstance(url, str): return ""
    try:
        p=urlsplit(url)
        if p.scheme not in ("http","https") or not p.hostname or p.username or p.password: return ""
        host=p.hostname.lower()
        if host=="www.github.com": host="github.com"
        path=p.path.rstrip("/") or "/"
        if host=="github.com": path="/".join(path.split("/")[:3]).lower()
        return urlunsplit(("https",host,path,p.query if host!="github.com" else "",""))
    except ValueError: return ""

def getjson(url, timeout=5):
    req=Request(url, headers={"User-Agent":"Raphael-AI-Lab-readonly/0.1",
        "Accept":"application/json"})
    with urlopen(req, timeout=timeout) as r:
        data=r.read(2_000_001)
        if len(data)>2_000_000: raise ValueError("payload exceeds limit")
        return json.loads(data)

def relevance(title, description=""):
    s=(title+" "+description).lower()
    return sum(w for k,w in KEYWORDS.items() if re.search(r"(?<![a-z0-9])"+re.escape(k)+r"(?![a-z0-9])",s))

def make_row(source, title, url, date, popularity, desc="", license_name=None, evidence=None):
    u=canonical(url)
    title=clean(title)
    if not u or not title or not date: return None
    score=relevance(title,clean(desc,300))
    if score<2: return None
    return {"source":source,"title":title,"url":u,"date":clean(date,25),
            "popularity":max(0,int(popularity or 0)), "score":score,
            "license":clean(license_name,70) or "unverified",
            "evidence":canonical(evidence or url)}

def hn_rows(get=getjson, limit=18):
    ids=get(HN+"/showstories.json")
    if not isinstance(ids,list): raise ValueError("unexpected HN feed")
    rows=[]
    for item_id in ids[:limit]:
        if not isinstance(item_id,int): continue
        item=get(f"{HN}/item/{item_id}.json")
        if not isinstance(item,dict) or item.get("dead") or item.get("deleted") or not item.get("time"): continue
        evidence=f"https://news.ycombinator.com/item?id={item_id}"
        date=dt.datetime.fromtimestamp(item["time"],dt.timezone.utc).isoformat()
        row=make_row("HN",item.get("title"),item.get("url") or evidence,date,item.get("score"),evidence=evidence)
        if row: rows.append(row)
    return rows

def github_rows(get=getjson):
    date=(now()-dt.timedelta(days=30)).date().isoformat()
    query=urlencode({"q":f"topic:mcp created:>={date} stars:>=3","sort":"stars","order":"desc","per_page":12})
    data=get(GH+"?"+query)
    if not isinstance(data,dict) or not isinstance(data.get("items"),list): raise ValueError("unexpected GitHub feed")
    rows=[]
    for item in data["items"]:
        if item.get("archived") or item.get("fork"): continue
        license_name=(item.get("license") or {}).get("spdx_id")
        row=make_row("GitHub",item.get("full_name"),item.get("html_url"),item.get("created_at"),
          item.get("stargazers_count"),item.get("description"),license_name)
        if row: rows.append(row)
    return rows

def select(rows,limit=5):
    groups={}
    for r in rows:
        if not r: continue
        key=r["url"]
        if key not in groups:
            groups[key]=dict(r,sources=[r["source"]],evidence_urls=[r["evidence"]])
            continue
        old=groups[key]
        if r["source"] not in old["sources"]: old["sources"].append(r["source"])
        if r["evidence"] not in old["evidence_urls"]: old["evidence_urls"].append(r["evidence"])
        old["score"]=max(old["score"],r["score"])
        old["popularity"]=max(old["popularity"],r["popularity"])
        if r["license"] not in ("unverified","NOASSERTION"): old["license"]=r["license"]
    def rank(r):
        return (r["score"]+min(3,int(math.log2(1+r["popularity"])/3))+len(r["sources"])-1,r["url"])
    return sorted(groups.values(),key=rank,reverse=True)[:limit]

def collect():
    rows=[]; status={}
    for name,source in [("HN",hn_rows),("GitHub",github_rows)]:
        try:
            found=source()
            rows.extend(found);status[name]={"status":"ok","matched":len(found)}
        except (OSError,ValueError,TypeError,KeyError) as e:
            # Do not retry or bypass missing credentials/rate-limit/access denials.
            status[name]={"status":"unavailable","reason":type(e).__name__,"detail":clean(str(e),130)}
    return {"checked_utc":now().isoformat(),"status":status,"signals":select(rows),
      "note":"Ranking is keyword relevance + capped public engagement, not demand, revenue or security approval."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,default=Path("radar-cache.json"))
    p.add_argument("--fresh",action="store_true")
    args=p.parse_args()
    cached=None
    if not args.fresh and args.cache.is_file():
        try:
            item=json.loads(args.cache.read_text())
            stamp=dt.datetime.fromisoformat(item["checked_utc"])
            if 0 <= (now()-stamp).total_seconds() < 21600 and all(v["status"]=="ok" for v in item["status"].values()):
                cached=item
        except (ValueError,OSError,KeyError,TypeError): pass
    out=cached or collect()
    if cached is None:
        args.cache.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return 0 if all(v["status"]=="ok" for v in out["status"].values()) else 2

if __name__=="__main__":
    sys.exit(main())
