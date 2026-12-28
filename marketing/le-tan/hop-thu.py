#!/usr/bin/env python3
"""Hộp thư Trang Mùi Aura cho agent lễ tân. Mã truy cập do proxy của môi trường tự gắn, file này không bao giờ thấy.

  hop-thu.py thu                       kiểm mã còn dùng được, in tên Trang
  hop-thu.py moi                       các khách đang chờ trả lời, kèm vài tin gần nhất
  hop-thu.py canh [phút]               đợi tới khi có tin mới thì in ra rồi thoát (mặc định 110 phút)
  hop-thu.py gui <mã khách> "chữ"      trả lời chữ
  hop-thu.py xem-thu <mã khách> <file> gửi bản xem thử (tên file kết thúc bằng "-mau")
  hop-thu.py giao <mã khách> <file> --da-nhan-tien   giao bản sạch, chỉ khi chủ kênh đã báo nhận tiền

Chỉ trả lời người đã nhắn trước, trong 24 giờ. Sổ riêng nằm ở rieng/, không đẩy lên kho.
"""
import sys,os,json,time,uuid,mimetypes,datetime as D,urllib.request,urllib.parse,urllib.error
G=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(G,'rieng'); os.makedirs(R,exist_ok=True)
GOC=os.environ.get('HOP_THU_GOC','https://graph.facebook.com/v23.0'); CHO=float(os.environ.get('HOP_THU_CHO','30'))
TRAN_GIO=12   # tối đa số tin gửi cho một khách trong một giờ

def goi(duong,q=None,than=None,kieu=None):
    u=GOC+duong+('?'+urllib.parse.urlencode(q) if q else '')
    y=urllib.request.Request(u,data=than,headers={'Content-Type':kieu} if kieu else {})
    try: return json.load(urllib.request.urlopen(y,timeout=90))
    except urllib.error.HTTPError as e:
        t=e.read().decode('utf8','replace')[:600]; sys.exit(f'LỖI {e.code}: {t}')
def gio(s): return D.datetime.strptime(s,'%Y-%m-%dT%H:%M:%S%z')
def nay(): return D.datetime.now(D.timezone.utc)
def trang():
    f=os.path.join(R,'trang.json')
    if os.path.exists(f): return json.load(open(f))
    t=goi('/me',{'fields':'id,name'}); json.dump(t,open(f,'w')); return t
def hoi_thoai():
    """[(mã khách, tên, tin mới nhất trước)]"""
    tid=trang()['id']; ra=[]
    d=goi('/me/conversations',{'platform':'messenger','limit':25,'fields':'updated_time,participants,messages.limit(12){id,message,from,created_time,attachments{mime_type,name}}'})
    for c in d.get('data',[]):
        k=[p for p in c.get('participants',{}).get('data',[]) if p['id']!=tid]; m=c.get('messages',{}).get('data',[])
        if k and m: ra.append((k[0]['id'],k[0].get('name','?'),m))
    return ra
def cho_tra_loi():
    tid=trang()['id']; return [h for h in hoi_thoai() if h[2][0]['from']['id']!=tid]
def in_ra(ds):
    tid=trang()['id']
    for ma,ten,m in ds:
        con=24-(nay()-max(gio(x['created_time']) for x in m if x['from']['id']==ma)).total_seconds()/3600
        print(f'\n=== KHÁCH {ma} · {ten} · '+(f'còn {con:.1f} giờ để trả lời' if con>0 else 'QUÁ 24 GIỜ, để chủ kênh trả lời tay'))
        for x in reversed(m[:12]):
            dk=x.get('attachments',{}).get('data',[]); ai='MÌNH ' if x['from']['id']==tid else 'KHÁCH'
            print(' ',gio(x['created_time']).astimezone(D.timezone(D.timedelta(hours=7))).strftime('%d/%m %H:%M'),ai,json.dumps(x.get('message',''),ensure_ascii=False),*(f"[đính kèm {a.get('mime_type','?')}]" for a in dk))
def duoc_gui(ma):
    h=[x for x in hoi_thoai() if x[0]==ma]
    if not h: sys.exit('KHÔNG GỬI: không thấy khách này trong hộp thư, chỉ trả lời người đã nhắn trước')
    tid=trang()['id']; v=[gio(x['created_time']) for x in h[0][2] if x['from']['id']!=tid]
    if not v or nay()-max(v)>D.timedelta(hours=24): sys.exit('KHÔNG GỬI: quá 24 giờ kể từ tin cuối của khách, nhờ chủ kênh trả lời tay')
    n=0
    if os.path.exists(SO): n=sum(1 for l in open(SO,encoding='utf8') for j in [json.loads(l)] if j['khach']==ma and time.time()-j['luc']<3600)
    if n>=TRAN_GIO: sys.exit(f'KHÔNG GỬI: đã gửi {n} tin cho khách này trong một giờ, báo chủ kênh xem')
SO=os.path.join(R,'da-gui.jsonl')
def ghi(ma,viec,nd): open(SO,'a',encoding='utf8').write(json.dumps({'luc':time.time(),'khach':ma,'viec':viec,'nd':nd},ensure_ascii=False)+'\n')
def gui_chu(ma,chu):
    if not chu.strip() or len(chu)>1900: sys.exit('KHÔNG GỬI: tin trống hoặc quá dài')
    duoc_gui(ma); goi('/me/messages',than=json.dumps({'recipient':{'id':ma},'messaging_type':'RESPONSE','message':{'text':chu}}).encode(),kieu='application/json'); ghi(ma,'chữ',chu); print('ĐÃ GỬI')
def gui_phim(ma,f,viec):
    if os.path.getsize(f)>24.5e6: sys.exit('KHÔNG GỬI: file quá 25 MB')
    duoc_gui(ma); b=uuid.uuid4().hex; loai='video' if f.lower().endswith('.mp4') else 'image'
    phan=lambda ten,gt:f'--{b}\r\nContent-Disposition: form-data; name="{ten}"\r\n\r\n{gt}\r\n'.encode()
    than=phan('recipient',json.dumps({'id':ma}))+phan('messaging_type','RESPONSE')+phan('message',json.dumps({'attachment':{'type':loai,'payload':{}}}))
    than+=f'--{b}\r\nContent-Disposition: form-data; name="filedata"; filename="be-de{os.path.splitext(f)[1]}"\r\nContent-Type: {mimetypes.guess_type(f)[0]}\r\n\r\n'.encode()+open(f,'rb').read()+f'\r\n--{b}--\r\n'.encode()
    goi('/me/messages',than=than,kieu='multipart/form-data; boundary='+b); ghi(ma,viec,os.path.basename(f)); print('ĐÃ GỬI',viec)

def main(a):
    if not a or a[0] not in('thu','moi','canh','gui','xem-thu','giao'): sys.exit(__doc__)
    if a[0]=='thu': f=os.path.join(R,'trang.json'); os.path.exists(f) and os.remove(f); print('Nối được Trang:',trang()['name'])
    elif a[0]=='moi': d=cho_tra_loi(); in_ra(d); print(f'\n{len(d)} khách đang chờ')
    elif a[0]=='canh':
        het=time.time()+60*float(a[1] if len(a)>1 else 110)
        f=os.path.join(R,'da-bao.json'); da=set(json.load(open(f))) if os.path.exists(f) else set()
        while time.time()<het:
            d=[h for h in cho_tra_loi() if h[2][0]['id'] not in da]
            if d:
                json.dump(sorted(da|{h[2][0]['id'] for h in d})[-500:],open(f,'w')); in_ra(d); print('\nCÓ TIN MỚI'); return
            time.sleep(CHO)
        print('HẾT CA, không có tin mới')
    elif a[0]=='gui': gui_chu(a[1],a[2])
    elif a[0]=='xem-thu':
        if not os.path.splitext(a[2])[0].endswith('-mau'): sys.exit('KHÔNG GỬI: bản xem thử phải là file có dấu mẫu, tên file kết thúc bằng "-mau"')
        gui_phim(a[1],a[2],'xem thử')
    elif a[0]=='giao':
        if '--da-nhan-tien' not in a: sys.exit('KHÔNG GIAO: chủ kênh chưa báo đã nhận tiền cho khách này')
        gui_phim(a[1],a[2],'giao bản sạch')
if __name__=='__main__': main(sys.argv[1:])
