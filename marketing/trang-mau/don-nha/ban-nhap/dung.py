#!/usr/bin/env python3
"""Dựng trang nháp dọn nhà cho một khách, chỉ cần Python có sẵn.
python3 dung.py khach.json <thư mục ra>     (hoặc tin.txt: dán nguyên tin nhắn khách gửi từ trang "Gõ tên tiệm") ra index.html, ảnh, và man-dau.png nếu máy có Playwright.
Không có Playwright: mở index.html trong trình duyệt, cỡ 390x844, rồi chụp màn hình.
Chỉ ghi điều khách đã nói. Mục nào không có trong file khách thì trang tự bỏ mục đó, không điền thay."""
import argparse,unicodedata
from pathlib import Path
from string import Template
import html,json,os,re,shutil,subprocess,sys
G=os.path.dirname(os.path.abspath(__file__));GOC=os.path.dirname(G)
MAU={'vang':('#F7C643','#2B1916','#CB1F34','#CFE6E5'),'xanh':('#BFE3D6','#10312A','#0E6B52','#F6EBCB'),'troi':('#BBDDF2','#10283A','#0F5C96','#FBE9C6'),'hong':('#F8C9C4','#3A1418','#B3233F','#E3ECDD'),'kem':('#F1E4C8','#2C2116','#A4401C','#D9E6E0')}
e=lambda s:html.escape(str(s).strip(),quote=True)
def loi(s):sys.exit('CHƯA DỰNG: '+s)
def cat(s,lop):
    m=re.search(r'\n<section class="%s".*?</section>\n'%lop,s,re.S);return s.replace(m.group(0),'\n')
def thay(s,lop,moi):
    m=re.search(r'<section class="%s".*?</section>'%lop,s,re.S);return s.replace(m.group(0),moi)
# Chỉ kiểm trên bản chuẩn hóa. Khi dựng, giữ đúng cách ghi giá của tiệm.
GIA=re.compile(
    r'(?:từ[ \t]+)?(?:'
    r'[0-9]+|[0-9]{1,3}([., ])[0-9]{3}(?:\1[0-9]{3})*|'
    r'[0-9]+[ \t]*(?:k|nghìn|ngàn|nghin|ngan)|'
    r'[0-9]+[.,][0-9]{1,3}[ \t]*(?:tr|triệu|trieu|củ)|'
    r'[0-9]+[ \t]*(?:tr|triệu|trieu|củ)[0-9]{0,3}'
    r')(?:[ \t]*(?:đ|đồng|vnđ|vnd|₫))?',re.I)

def kiem_gia(value,label):
    amount,sep,unit=unicodedata.normalize('NFC',value.strip()).partition('/')
    if (not GIA.fullmatch(amount.rstrip()) or not re.search('[1-9]',amount)
            or (sep and not re.fullmatch(r'[^\W\d_][\w .²³-]*',unit.strip()))):
        loi(f'{label} cần giá dương, ví dụ 900.000đ hoặc từ 900.000đ')

def kiem_kenh(k,channel):
    patterns={'Zalo':r'\bzalo\b','Messenger':r'\b(?:messenger|m\.me)\b'}
    def check(text,field):
        if isinstance(text,list):
            for item in text:check(item,field)
        elif isinstance(text,str):
            for name,pattern in patterns.items():
                if name!=channel and re.search(pattern,text,re.I):
                    mode=channel or 'bản xem thử chưa nối kênh'
                    loi(f'"{field}" nhắc {name} nhưng đang dùng {mode}. Hãy kiểm lại nội dung hoặc chọn đúng kênh.')
    for field in ('loi','tieu_de','nut','cac_buoc','hoi','gom','them','gia','khong_nhan','viec'):
        check(k.get(field),field)

def doc_tin(s):
    # tin khách chép từ trang tram-0d/thu/: mỗi dòng "Nhãn: nội dung"
    d={a.strip().lower():b.strip() for a,b in (x.split(':',1) for x in s.splitlines() if ':' in x)}
    if not d.get('tên'):loi('tin thiếu dòng "Tên:", hỏi lại khách')
    g=[]
    for n,t in (('Căn hộ','căn hộ từ'),('Nhà 2 tầng','nhà 2 tầng từ')):
        if t in d:
            v=d[t]
            kiem_gia(v,t)
            g.append((n,v if re.match(r'từ\s',v,re.I) else 'từ '+v))
    k={'ten':d['tên'],'khu_vuc':('Dọn nhà tại '+d['khu']) if d.get('khu') else 'Khu vực: hỏi tiệm','tieu_de':['Nhà sạch đón Tết,','giá rõ từ đầu'],'mau':{'vàng':'vang','lá':'xanh','trời':'troi','hồng':'hong'}.get(d.get('màu','').lower(),'vang')}
    t=', '.join('%s %s'%(n if i==0 else n[0].lower()+n[1:],v) for i,(n,v) in enumerate(g))
    k['loi']=(t+'. ' if t else '')+'Chọn ngày để hỏi tiệm còn lịch và xác nhận giá.'
    if g:k['gia']=[[n,'',v] for n,v in g]
    return k
def destination(messenger, zalo):
    if messenger is not None:
        if not (re.fullmatch(r'[1-9][0-9]{13,19}',messenger) or
                re.fullmatch(r'(?=.{5,50}\Z)(?=.*[A-Za-z])[A-Za-z0-9]+(?:\.[A-Za-z0-9]+)*',messenger)):
            loi('cần ID hoặc tên người dùng của Trang Messenger')
        return 'Messenger', 'https://m.me/'+messenger
    if zalo is not None:
        if not re.fullmatch(r'[1-9][0-9]{14,19}',zalo):
            loi('cần ID Zalo Official Account, không nhập số điện thoại')
        return 'Zalo', 'https://zalo.me/'+zalo
    return '', ''

def main(f,ra,messenger=None,zalo=None):
    channel,url=destination(messenger,zalo)
    k=doc_tin(open(f,encoding='utf-8').read()) if f.endswith('.txt') else json.load(open(f,encoding='utf-8'))
    for x in('ten','khu_vuc','tieu_de','loi'):
        if not k.get(x):loi('thiếu "%s"'%x)
    for x,n in(('ten',22),('khu_vuc',28),('loi',190)):
        if len(k[x])>n:loi('"%s" dài %d chữ cái, tối đa %d'%(x,len(k[x]),n))
    # Không chuyển số liên hệ trong hồ sơ vào HTML, kể cả mô tả tự do.
    if re.search(r'(?<!\d)(?:0|\+?84)[ .()\-]*[35789](?:[ .()\-]*[0-9]){8}(?!\d)',json.dumps(k,ensure_ascii=False)):
        loi('hãy bỏ số liên hệ khỏi nội dung, chỉ cấu hình ID Trang hoặc OA')
    for key in ('ten','khu_vuc','loi'):
        if not isinstance(k[key],str) or not k[key].strip():loi('thiếu '+key)
    for field,size in (('gia',3),('them',2)):
        rows=k.get(field,[])
        if not isinstance(rows,list):loi('bảng giá không hợp lệ')
        for i,row in enumerate(rows,1):
            if not isinstance(row,list) or len(row)!=size or not all(isinstance(x,str) for x in row) or not row[0].strip():
                loi('thiếu tên mục hoặc giá')
            kiem_gia(row[-1],f'{field} dòng {i}')
    kiem_kenh(k,channel)
    d=k['tieu_de'] if isinstance(k['tieu_de'],list) else [k['tieu_de']]
    if len(d)>2 or not all(isinstance(x,str) and x.strip() for x in d) or max(map(len,d))>20:loi('"tieu_de" tối đa 2 dòng, mỗi dòng 20 chữ cái')
    if k.get('mau','vang') not in MAU:loi('"mau" chọn một trong: '+', '.join(MAU))
    r=os.path.abspath(ra)
    kho=os.path.abspath(os.path.join(GOC,'../../..'))
    if (r+os.sep).startswith(kho+os.sep) and '/rieng/' not in r+'/':loi('kho này công khai. Đặt thư mục ra ở ngoài kho, hoặc trong một thư mục tên "rieng"')
    s=open(os.path.join(GOC,'index.html'),encoding='utf-8').read()
    # Không tải font bên thứ ba từ trang nháp.
    s=re.sub(r'<link [^>]*fonts\.g[^>]+>', '', s)
    fonts={'be400':'Be Vietnam Pro','be600':'Be Vietnam Pro','be700':'Be Vietnam Pro','phudu700':'Phudu'}
    css=''.join('@font-face{font-family:"%s";font-weight:%s;src:url(font/%s.woff2)}'%(family,name[-3:],name)
                for name,family in fonts.items())
    css+=(Path(G)/'lich.css').read_text(encoding='utf8')
    s=s.replace('</style>',css+'</style>',1)
    a,b,c,n=MAU[k.get('mau','vang')]
    s=re.sub(r':root\{[^}]*\}',':root{--nghe:%s;--bac:%s;--men:#FFFFFF;--dam:%s;--chu:%s;--do:%s;--vach:%s;--ngoc:%s}'%(a,n,b,b,c,c,c),s,count=1)
    s=s.replace('.nut:hover{background:#A9172B}','').replace('.khong{background:#A9182B','.khong{background:var(--dam)').replace('#CF6A76','rgba(255,255,255,.35)')
    n=max(map(len,d));s=s.replace('</style>','%s</style>'%('.nut:hover{filter:brightness(.9)}.ten{flex-wrap:wrap;gap:2px 16px}.chan{overflow-wrap:anywhere}.ten *{white-space:normal;overflow-wrap:anywhere;max-width:100%}.mo h1{--co:'+('%.2fvw'%(155/n) if n>15 else '9.7vw')+'}@media(min-width:1101px){.mo .hai img{border-radius:22px}}@media(max-width:640px){.mo .hai{padding-bottom:0}.mo h1{font-size:min(38px,var(--co))}}'),1)
    ten,kv,nut=e(k['ten']),e(k['khu_vuc']),e(k.get('nut','Đặt lịch dọn nhà'))
    s=re.sub(r'<title>.*?</title>',lambda _: '<title>%s, %s</title>'%(ten,kv),s);s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+e(k['loi']),s)
    s=thay(s,'mo','''<section class="mo"><div class="khung"><div class="ten"><b>%s</b><span>%s</span></div><div class="hai"><div><h1>%s</h1><p class="loi">%s</p><a class="nut" href="#dat-lich">%s</a></div><img src="%s" alt="Nhà ống hai tầng cắt lớp, thấy từng phòng" width="1520" height="1330"></div></div></section>'''%(ten,kv,' <br>'.join(map(e,d)),e(k['loi']),nut,'nha.jpg' if k.get('mau','vang')=='vang' else 'nha.webp'))
    if k.get('gia'):
        h=''.join('<div class="hang"><b>%s</b><span class="cong">%s</span><span class="so">%s</span></div>'%tuple(map(e,x)) for x in k['gia'])
        t=''
        if k.get('gom'):t+='<div><h3>Đã nằm trong giá</h3><p>%s</p></div>'%e(k['gom'])
        if k.get('them'):t+='<div><h3>Tính thêm khi bạn đặt</h3><ul>%s</ul></div>'%''.join('<li><span>%s</span><b>%s</b></li>'%tuple(map(e,x)) for x in k['them'])
        s=thay(s,'gia','<section class="gia"><div class="khung"><h2>Bảng giá</h2><div class="bang">%s</div>%s<a class="nut" href="#dat-lich">%s</a></div></section>'%(h,'<div class="them">%s</div>'%t if t else '',nut))
    else:s=cat(s,'gia')
    for x in('xo','ngay','hua'):s=cat(s,x)
    if k.get('viec'):
        P={'bep':('bep-sau.jpg','Góc bếp sạch sau khi dọn'),'tam':('nha-tam.jpg','Phòng tắm ốp gạch hồng'),'khach':('phong-khach.jpg','Phòng khách lát gạch bông'),'ngu':('phong-ngu.jpg','Phòng ngủ sàn gỗ')};o=''
        for i,(ph,td,ds) in enumerate(k['viec']):
            if ph not in P:loi('phòng "%s" phải là: %s'%(ph,', '.join(P)))
            o+='<div class="khu a"><img class="o" src="%s" alt="%s" width="1300" height="1040"><div><h3>%s</h3><ul class="viec" style="--m:var(--do)">%s</ul></div></div>'%(P[ph][0],P[ph][1],e(td),''.join('<li><i></i>%s</li>'%e(v) for v in ds))
        s=thay(s,'phong','<section class="phong"><div class="khung"><h2>Từng phòng được làm những gì</h2>%s<p class="minh">Hình trong trang là hình dựng để minh họa.</p></div></section>'%o)
    else:s=cat(s,'phong')
    s=thay(s,'khong','<section class="khong"><div class="khung"><div><h2>Những việc tụi mình không nhận</h2></div><ul>%s</ul></div></section>'%''.join('<li>%s</li>'%e(x) for x in k['khong_nhan'])) if k.get('khong_nhan') else cat(s,'khong')
    b3=''.join('<li><span class="so">%d</span><span>%s</span></li>'%(i+1,e(x)) for i,x in enumerate(k.get('cac_buoc',[])))
    loai=''.join('<option data-price="%s">%s</option>'%(e(x[2]),e(x[0])) for x in k.get('gia',[]))
    chon='<label for="nha">Loại nhà</label><select id="nha" required><option value="" disabled selected>Chọn loại nhà</option>%s<option>Nhà khác</option></select>'%loai if loai else ''
    booking=Template((Path(G)/'lich.html').read_text(encoding='utf8')).substitute(
        ten=ten,kv=kv,choose=chon,url=url,channel=channel,steps='<ol>%s</ol>'%b3 if b3 else '',
        badge='Liên hệ qua '+channel if url else 'Bản xem thử · Chưa nhận lịch',
        guide=('Bạn tự dán và gửi tin. Lịch chỉ được giữ khi tiệm xác nhận.' if url else
               'Thử soạn tin với dữ liệu ví dụ. Trang chưa nối với tiệm.'),
        action='Chép tin và mở '+channel if url else 'Xem thử tin nhắn')
    s=thay(s,'dat',booking)
    s=thay(s,'hoi','<section class="hoi"><div class="khung"><h2>Hỏi trước cho yên tâm</h2><div class="ds">%s</div></div></section>'%''.join('<details><summary>%s</summary><p>%s</p></details>'%tuple(map(e,x)) for x in k['hoi'])) if k.get('hoi') else cat(s,'hoi')
    footer='<footer class="chan"><div class="khung"><p>%s, %s. Trang mẫu do Trạm 0 Đồng dựng.</p></div></footer>'%(ten,kv)
    s=re.sub(r'<footer.*?</footer>',lambda _:footer,s,flags=re.S)
    banner='Bản nháp · Mở '+channel+' của tiệm để hỏi lịch' if url else 'Bản nháp xem trước, chưa nhận lịch'
    s=s.replace('<body>','<body><div style="background:var(--dam);color:#fff;font-weight:700;font-size:15px;padding:9px 20px">'+banner+'</div>',1)
    if 'Ba Xô' in s or 'Đà Nẵng' in s and 'Đà Nẵng' not in json.dumps(k,ensure_ascii=False):loi('còn sót chữ của trang mẫu')
    os.makedirs(r,exist_ok=True)
    for i in set(re.findall(r'src="([\w-]+\.(?:jpg|webp))"',s)):shutil.copy(os.path.join(GOC,i) if i!='nha.webp' else os.path.join(GOC,'../ladipage/thu/nha.webp'),r)
    fontdir=Path(r)/'font'
    fontdir.mkdir(exist_ok=True)
    for name in [f+'.woff2' for f in fonts]+['bevietnampro-OFL.txt','phudu-OFL.txt']:
        shutil.copy(Path(GOC).parent/'qua-tet/thu/font'/name,fontdir)
    p=os.path.join(r,'index.html');open(p,'w',encoding='utf-8').write(s);print('XONG',p)
    if os.getenv("X3_NO_SHOT")=="1":return
    j="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:process.env.CHROMIUM||undefined}),p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});await p.goto('file://'+process.argv[1]);await p.waitForTimeout(900);const t=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(t>0)console.log('TRÀN NGANG',t);await p.screenshot({path:process.argv[2]});await p.screenshot({path:process.argv[2].replace('man-dau','ca-trang'),fullPage:true});await b.close()})()"
    try:
        q=subprocess.run(['node','-e',j,p,os.path.join(r,'man-dau.png')],capture_output=True,text=True,timeout=60);print(q.stdout.strip() or ('ẢNH '+os.path.join(r,'man-dau.png') if q.returncode==0 else 'Không chụp được, mở index.html rồi chụp tay'))
    except Exception:print('Không chụp được, mở index.html rồi chụp tay')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    parser.add_argument('f')
    parser.add_argument('ra')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--messenger',metavar='PAGE',help='ID hoặc tên người dùng của Trang do chủ tiệm chọn')
    group.add_argument('--zalo-oa',dest='zalo',metavar='OA_ID',help='ID chính thức do chủ tiệm chọn')
    main(**vars(parser.parse_args()))
