# QA bàn giao khách Trạm 0 Đồng — 29/12/2026 18:34 ICT

**Chưa duyệt lên main.** Source Claude `0b6d48cd` (frontend) và `db794c6d` (dung.py). Main frontend `c4cf8fc4` cũng dùng maxlength 16 và bỏ dòng Khu khi trống; lỗi giao dữ liệu tồn tại trong luồng dùng thật. Không có khách thật bị ghi nhận mất. Toàn bộ test dùng dữ liệu giả.

## Bằng chứng
- JS thực `tin()` xuất 6 mẫu tin (VM, mock đúng trường form, không gọi Messenger), chuyển thẳng vào Python `dung.py` thật. Trước 3/6; trống khu, 14 ký tự (Bình Chánh HCM), 16 ký tự (Thành phố Hà Nội) đều lỗi. Sau 6/6 HTML ra đúng, không có giá thì bỏ bảng; chuỗi HTML đặc biệt escape.
- Parser `doc()` thật: trước 17/20 vì `900000 đồng` và `900 nghìn đồng` bị NaN, `9đ00k` sai lại thành 900000. Sau 20/20. Chỉ cho bỏ hậu tố tiền ở cuối. Không chạy giao diện đầu cuối, không đánh đồng test parser với test Playwright.
- Khu hợp lệ 16 + tiền tố 12 = 28, trình dựng cũ giới hạn 24. Bản sửa nới 28; thiếu khu ghi trung tính "Khu vực: hỏi tiệm" chứ không bịa địa bàn, CSS cho tên/khu xuống dòng khi dài. So lại 320/390 và keyboard, không đổi luồng giá/CTA.

## Patch thử cục bộ (chưa merge)
```diff
--- a/marketing/trang-mau/don-nha/ban-nhap/dung.py
+++ b/marketing/trang-mau/don-nha/ban-nhap/dung.py
@@ -15,9 +15,9 @@
 def doc_tin(s):
     # tin khách chép từ trang tram-0d/thu/: mỗi dòng "Nhãn: nội dung"
     d={a.strip().lower():b.strip() for a,b in (x.split(':',1) for x in s.splitlines() if ':' in x)}
-    if not d.get('tên') or not d.get('khu'):loi('tin thiếu dòng "Tên:" hoặc "Khu:", hỏi lại khách')
+    if not d.get('tên'):loi('tin thiếu dòng "Tên:", hỏi lại khách')
     g=[(n,d[t]) for n,t in(('Căn hộ','căn hộ từ'),('Nhà 2 tầng','nhà 2 tầng từ')) if d.get(t)]
-    k={'ten':d['tên'],'khu_vuc':'Dọn nhà tại '+d['khu'],'tieu_de':['Nhà sạch đón Tết,','giá rõ từ đầu'],'mau':{'vàng':'vang','lá':'xanh','trời':'troi','hồng':'hong'}.get(d.get('màu','').lower(),'vang')}
+    k={'ten':d['tên'],'khu_vuc':('Dọn nhà tại '+d['khu']) if d.get('khu') else 'Khu vực: hỏi tiệm','tieu_de':['Nhà sạch đón Tết,','giá rõ từ đầu'],'mau':{'vàng':'vang','lá':'xanh','trời':'troi','hồng':'hong'}.get(d.get('màu','').lower(),'vang')}
     t=', '.join('%s từ %s'%(n if i==0 else n[0].lower()+n[1:],v) for i,(n,v) in enumerate(g))
     k['loi']=(t+'. ' if t else '')+'Chọn ngày, tụi mình gọi lại chốt giờ.'
     if g:k['gia']=[[n,'','từ '+v] for n,v in g]
@@ -26,7 +26,7 @@
     k=doc_tin(open(f,encoding='utf-8').read()) if f.endswith('.txt') else json.load(open(f,encoding='utf-8'))
     for x in('ten','khu_vuc','tieu_de','loi'):
         if not k.get(x):loi('thiếu "%s"'%x)
-    for x,n in(('ten',22),('khu_vuc',24),('loi',190)):
+    for x,n in(('ten',22),('khu_vuc',28),('loi',190)):
         if len(k[x])>n:loi('"%s" dài %d chữ cái, tối đa %d'%(x,len(k[x]),n))
     d=k['tieu_de'] if isinstance(k['tieu_de'],list) else [k['tieu_de']]
     if len(d)>2 or max(map(len,d))>20:loi('"tieu_de" tối đa 2 dòng, mỗi dòng 20 chữ cái')
@@ -38,7 +38,7 @@
     a,b,c,n=MAU[k.get('mau','vang')]
     s=re.sub(r':root\{[^}]*\}',':root{--nghe:%s;--bac:%s;--men:#FFFFFF;--dam:%s;--chu:%s;--do:%s;--vach:%s;--ngoc:%s}'%(a,n,b,b,c,c,c),s,count=1)
     s=s.replace('.nut:hover{background:#A9172B}','').replace('.khong{background:#A9182B','.khong{background:var(--dam)').replace('#CF6A76','rgba(255,255,255,.35)')
-    n=max(map(len,d));s=s.replace('</style>','%s</style>'%('.nut:hover{filter:brightness(.9)}.ten{flex-wrap:wrap;gap:2px 16px}.ten *{white-space:nowrap}.mo h1{--co:'+('%.2fvw'%(155/n) if n>15 else '9.7vw')+'}@media(min-width:1101px){.mo .hai img{border-radius:22px}}@media(max-width:640px){.mo .hai{padding-bottom:0}.mo h1{font-size:min(38px,var(--co))}}'),1)
+    n=max(map(len,d));s=s.replace('</style>','%s</style>'%('.nut:hover{filter:brightness(.9)}.ten{flex-wrap:wrap;gap:2px 16px}.ten *{white-space:normal;overflow-wrap:anywhere;max-width:100%}.mo h1{--co:'+('%.2fvw'%(155/n) if n>15 else '9.7vw')+'}@media(min-width:1101px){.mo .hai img{border-radius:22px}}@media(max-width:640px){.mo .hai{padding-bottom:0}.mo h1{font-size:min(38px,var(--co))}}'),1)
     ten,kv,nut=e(k['ten']),e(k['khu_vuc']),e(k.get('nut','Đặt lịch dọn nhà'))
     s=re.sub(r'<title>.*?</title>','<title>%s, %s</title>'%(ten,kv),s);s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+e(k['loi']),s)
     s=thay(s,'mo','''<section class="mo"><div class="khung"><div class="ten"><b>%s</b><span>%s</span></div><div class="hai"><div><h1>%s</h1><p class="loi">%s</p><a class="nut" href="#dat-lich">%s</a></div><img src="%s" alt="Nhà ống hai tầng cắt lớp, thấy từng phòng" width="1520" height="1330"></div></div></section>'''%(ten,kv,' <br>'.join(map(e,d)),e(k['loi']),nut,'nha.jpg' if k.get('mau','vang')=='vang' else 'nha.webp'))
--- a/marketing/trang-mau/ladipage/thu/index.html
+++ b/marketing/trang-mau/ladipage/thu/index.html
@@ -128,7 +128,7 @@
 const GOC=[[.34279,.05389],[.91964,.09337],[.91468,.21967],[.34544,.20605]];          // bốn góc tấm biển trong ảnh, do web.py tính ra
 let b=0,mau='',den=0;
 // đọc giá kiểu người Việt gõ: 1200000, 1.200.000, 1,2 triệu, 1tr2, 900k. Không hiểu thì trả NaN để hỏi lại, không tự đoán
-function doc(s){s=s.toLowerCase().normalize('NFC').replace(/\s|đ|vnđ|vnd|đồng/g,'');if(!s)return 0;let m;
+function doc(s){s=s.toLowerCase().normalize('NFC').replace(/\s/g,'').replace(/(đồng|vnđ|vnd|đ)$/,'');if(!s)return 0;let m;
  if(/^\d+$/.test(s)||/^\d{1,3}([.,]\d{3})+$/.test(s))return +s.replace(/\D/g,'');
  if(m=/^(\d+)[.,](\d{1,3})(tr|triệu|trieu|củ)$/.exec(s))return Math.round(+(m[1]+'.'+m[2])*1e6);
  if(m=/^(\d+)(tr|triệu|trieu|củ)(\d{0,3})$/.exec(s))return m[1]*1e6+(m[3]?Math.round(+('0.'+m[3])*1e6):0);
```

## Test tái tạo (ba file liên tiếp: check.cjs, assert.py, assert-price.cjs)
Cấu trúc scratch riêng: frontend.html từ nguồn, mau/don-nha/ban-nhap/dung.py và mau/don-nha/index.html, mau/ladipage/thu/nha.webp. Chạy node check.cjs, python assert.py, node assert-price.cjs. Kết quả trước/sau ở trên. Src thật và dữ liệu thử riêng, không gửi mạng.
```
const fs=require('fs'),vm=require('vm');
const src=fs.readFileSync(__dirname+'/frontend.html','utf8');
let parts=[
src.match(/const MAU=\{[^\n]+/)[0],
src.slice(src.indexOf('function doc(s)'),src.indexOf('// bẻ tấm chữ')),
src.match(/function tin\(\)\{[^\n]+/)[0]];
const cases=[
 ['normal','Tiệm Ví Dụ','Quận 7','1.200.000','2.300.000'],
 ['blank-area','Tiệm Ví Dụ','','1.200.000','2.300.000'],
 ['area-13','Tiệm Ví Dụ','Bình Chánh HCM','1.200.000','2.300.000'],
 ['area-16','Tiệm Ví Dụ','Thành phố Hà Nội','1.200.000','2.300.000'],
 ['no-price','Tiệm Ví Dụ','Quận 7','',''],
 ['escape','<b>A&B</b>','Quận 7','1.200.000',''],
];
let results=[];
for(const [id,ten,khu,g1,g2] of cases){
 const ctx={mau:'troi',$:i=>({value:{ten,khu,g1,g2}[i]||''})};
 vm.createContext(ctx);vm.runInContext(parts.join('\n'),ctx);
 let txt=vm.runInContext('tin()',ctx);
 results.push({id,khuLength:[...khu].length,txt});fs.writeFileSync(__dirname+'/'+id+'.txt',txt);
}
let ctx={mau:'troi',$:()=>({value:''})};vm.createContext(ctx);vm.runInContext(parts.join('\n'),ctx);
const price=['900000 đồng','900 nghìn đồng','1.200.000đ','1,2 triệu','2tr4','900k','1.2.3','-1200000'];
for(const p of price){ctx.p=p;const n=vm.runInContext('doc(p)',ctx);console.log('PRICE',p,Number.isNaN(n)?'NaN':n)}
console.log(JSON.stringify(results.map(({id,khuLength})=>({id,khuLength}))));
from pathlib import Path
import subprocess, tempfile
P=Path(__file__).resolve().parent; gen=P/'mau/don-nha/ban-nhap/dung.py'
cases={'normal':'Quận 7','blank-area':'Khu vực: hỏi tiệm','area-13':'Bình Chánh HCM','area-16':'Thành phố Hà Nội','no-price':'Quận 7','escape':'&lt;b&gt;A&amp;B&lt;/b&gt;'}
fail=[]
for name,expected in cases.items():
 out=Path(tempfile.mkdtemp(prefix='tram-qa-'))
 r=subprocess.run(['python3',str(gen),str(P/(name+'.txt')),str(out)],capture_output=True,text=True,timeout=20)
 t=(out/'index.html').read_text() if (out/'index.html').is_file() else ''
 ok=r.returncode==0 and expected in t and (name!='escape' or '<b>A&B</b>' not in t) and (name!='no-price' or 'class="gia"' not in t)
 print(('PASS' if ok else 'FAIL'),name)
 if not ok:fail.append(name)
print(f'{len(cases)-len(fail)}/{len(cases)}');
raise SystemExit(bool(fail))
const fs=require('fs'),vm=require('vm');
const src=fs.readFileSync(__dirname+'/frontend.html','utf8');
const ctx={};vm.createContext(ctx);vm.runInContext(src.slice(src.indexOf('function doc(s)'),src.indexOf('const dung=')),ctx);
const cases=[['1200000',1200000],['1.200.000',1200000],['1,200,000',1200000],['1,2 triệu',1200000],['1.5tr',1500000],['1tr2',1200000],['1tr250',1250000],['900k',900000],['900 nghìn',900000],['1200000đ',1200000],['900000 đồng',900000],['900 nghìn đồng',900000],['1,2 triệu VNĐ',1200000],['',0],['-1200000',NaN],['1,2',NaN],['12 triệu mấy',NaN],['abc',NaN],['1.2.3',NaN],['9đ00k',NaN]];
let bad=0;for(const [s,x] of cases){ctx.s=s;const a=vm.runInContext('doc(s)',ctx);let ok=Object.is(a,x);if(!ok){bad++;console.log('FAIL',s,a,x)}}console.log(cases.length-bad+'/'+cases.length);process.exitCode=bad?1:0;

```

## Codex kiểm trước khi trình chủ
Tách nhánh riêng từ Claude mới nhất, không chạm main hay X1. Áp patch nếu source còn đúng, bổ sung test thật vào bộ kiem.js/kiem-gia.js, kiểm thao tác nhập/xóa/quay lại, giá dạng đồng, bàn phím 320/390, form dài, chép thất bại, luồng `tin()` ra `dung.py` và 6 ảnh so sánh. Kiểm trang thật sau khi chủ duyệt triển khai bằng bản chính xác, không push main trước. Không hỏi khách lại chỉ vì giới hạn hệ thống. **Xem giá trang Trạm, tên nguồn và asset cần khi triển khai; không phát hành thiếu ảnh, không giả đã QA iPhone.**
