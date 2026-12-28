# Sinh index.html từ một bộ số duy nhất. python3 viet.py   Giá đổi thì sửa GIA và NGAY rồi chạy lại.
import math,json,os
NGAY='28/12/2026';D=os.path.dirname(os.path.abspath(__file__))
GIA={'Core':3360000,'Grow':5400000,'Max':7200000}
LINK='https://ladipage.vn/?ref=donghequan'
s=lambda n:f'{n:,}'.replace(',','.')
up=lambda a,b:-(-a//b)
hoa=''.join('<tr><th scope="row">%sđ</th>%s</tr>'%(s(c),''.join('<td><b>%s</b> <small>%s/tháng</small></td>'%(s(up(g,c)),s(up(g,12*c))) for g in GIA.values())) for c in(30000,50000,70000,100000,150000,200000))
BANG=[('Giá một năm','0đ',*[s(g)+'đ' for g in GIA.values()]),('Lượt xem mỗi tháng','1.000','100.000','500.000','Không giới hạn'),('Ổ khóa https cho tên miền riêng','Không','Có','Có','Có'),('Đơn đổ về','Email','Email, Google Sheet, Telegram...','Như Core','Như Core'),('Số trang','10','100','1.000','Không giới hạn'),('Số người cùng làm','1','1','3','5')]
gia=''.join('<tr><th scope="row">%s</th>%s</tr>'%(r[0],''.join(f'<td>{c}</td>' for c in r[1:])) for r in BANG)
MAU=[('banh-chung','Buổi học gói bánh chưng','Bán chỗ, có số lượng, có ngày'),('gia-von','Khóa học tính giá vốn','Bán khóa online trả một lần'),('don-nha','Dọn nhà đón Tết','Dịch vụ đặt lịch, giá theo nhà'),('qua-tet','Hộp quà Tết công ty','Đơn lớn, cần báo giá')]
mau=''.join(f'<li><a href="../{a}/"><img src="mau-{a}.jpg" width="520" height="933" alt="Màn đầu điện thoại của trang mẫu {b}"><b>{b}</b><span>{c}</span></a></li>' for a,b,c in MAU)
V=json.load(open(D+'/vi-tri.json'))
h=open(D+'/khung.html',encoding='utf8').read()
for a,b in{'@NGAY':NGAY,'@LINK':LINK,'@XE':V['xe'],'@VE':V['ve'],'@TAY':V['tay'],'@HOA':hoa,'@BANGGIA':gia,'@MAU':mau,'@GIA':json.dumps(GIA),'@GROW':s(GIA['Grow']),'@MAX':s(GIA['Max'])}.items():h=h.replace(a,b)
open(D+'/../index.html','w',encoding='utf8').write(h);print(len(h))
