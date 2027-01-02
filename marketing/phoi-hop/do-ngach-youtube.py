# python3 do-ngach-youtube.py <file từ khóa, mỗi dòng một từ> <ra.json>   đếm lượt xem 20 video đầu của mỗi từ khóa trên YouTube. Mỗi lần dưới 25 từ, cách nhau vài phút, hỏi nhanh quá bị chặn.
import sys,re,json,urllib.request,urllib.parse,concurrent.futures as F,statistics as st
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36','Accept-Language':'vi-VN,vi;q=0.9','Cookie':'CONSENT=YES+1; SOCS=CAI; PREF=hl=vi&gl=VN'}
def lay(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read().decode('utf8','ignore')
def dulieu(h):
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S);return json.loads(m.group(1)) if m else {}
def quet(o,k,ra):
    if isinstance(o,dict):
        if k in o:ra.append(o[k])
        for v in o.values():quet(v,k,ra)
    elif isinstance(o,list):
        for v in o:quet(v,k,ra)
    return ra
def so(s):
    s=(s or '').replace('\xa0',' ');m=re.search(r'([\d.,]+)\s*(N|Tr|T|K|M)?',s)
    if not m:return 0
    a,b=m.groups()
    if b:return int(float(a.replace('.','').replace(',','.') if ',' in a else a)*{'N':1e3,'K':1e3,'Tr':1e6,'M':1e6,'T':1e9}[b])
    return int(re.sub(r'\D','',a) or 0)
T=lambda x:(x or {}).get('simpleText') or ''.join(r.get('text','') for r in (x or {}).get('runs',[]))
def tim(q,sp='EgQIBRAB'):
    d=dulieu(lay('https://www.youtube.com/results?hl=vi&gl=VN&search_query='+urllib.parse.quote(q)+('&sp='+sp if sp else '')));ra=[]
    for v in quet(d,'videoRenderer',[]):
        ra.append(dict(id=v['videoId'],ten=T(v.get('title')),xem=so(T(v.get('viewCountText'))),luc=T(v.get('publishedTimeText')),dai=T(v.get('lengthText')),kenh=T(v.get('ownerText'))))
    return ra
if __name__=='__main__':
    Q=[l.strip() for l in open(sys.argv[1]) if l.strip()]
    with F.ThreadPoolExecutor(6) as P:R=dict(zip(Q,P.map(lambda q:(lambda:tim(q))() ,Q)))
    json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False)
    for q,r in R.items():
        x=sorted((v['xem'] for v in r),reverse=True);print(f"{q:46s} n={len(r):2d} giữa={int(st.median(x)) if x else 0:>9,} top3={[f'{a:,}' for a in x[:3]]}")
