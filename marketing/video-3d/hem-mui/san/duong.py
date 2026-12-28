"""Đường chạy của tập "Té lần thứ 47", chỉ là toán, không cần Blender. python duong.py: in bảng số và tự kiểm.

duong_vit(t), duong_de(t): t tính bằng giây thật, trả về Cho(p, h, n, k)
  p: điểm chạm (đáy bánh ván hoặc đáy mâm) | h: hướng chạy | n: phương vuông góc với mặt đang trượt | k: tên đoạn
Muốn quay chậm thì cho t chạy chậm, không sửa đường."""
import math, bisect
from collections import namedtuple
Cho=namedtuple('Cho','p h n k'); g=9.81
# ----- chỗ đặt đồ của tập 2 (san.py đọc từ đây)
XV=.80                                                     # tim đường Vịt
BAT=dict(x=XV,rong=.95,mep=-5.0,cao=.45,goc=33.)           # ván bật: cung tròn, mép bay ở y=mep
BAT['R']=BAT['cao']/(1-math.cos(math.radians(BAT['goc']))); BAT['chan']=BAT['mep']-BAT['R']*math.sin(math.radians(BAT['goc']))
GHE=[(XV,-4.45),(XV,-3.90),(XV,-3.35)]; GHE_CAO,GHE_NUA=.42,.15
BIA=[(-.42,-1.55,8),(-.18,-2.05,-11),(-.40,-2.60,24)]      # bìa cứng dời khỏi đường Vịt
COT=(3.45,1.40,.62); THANH=dict(x=1.42,y0=-3.3,y1=-.3,z=.45); LOA=(2.35,3.41)     # mặt trước chồng loa phải
VAN_NUA,VAN_MUI,MAM=.131,.405,.275                         # nửa bề ngang ván kể cả bánh, từ tim ra mũi, bán kính mâm
QUAY=dict(x=2.52,y=-1.95,rong=1.14,sau=.52)                 # bàn tre bà Rùa, đứng chỗ bệ mài; tập 2 không có bệ mài
O_CAM,PHICH=(.44,-1.05),(.70,-1.36)                        # ổ cắm và phích văng ra lúc cúp điện
GHE_XANH,GHE_DO=(-2.25,1.30,-15),(3.78,2.62,30)             # hai ghế chơi, dời khỏi đường Vịt
DOC=dict(chan=-1.2,R=2.1,a=1.33,y0=-2.9,y1=.7)             # dốc cong có sẵn trong san.py
def mat_bat(y):
    """độ cao mặt ván bật tại y"""
    s=y-BAT['chan']; return 0. if s<=0 or y>BAT['mep'] else BAT['R']-math.sqrt(BAT['R']**2-s*s)
def _dv(v): l=math.sqrt(sum(c*c for c in v)) or 1; return tuple(c/l for c in v)
class Duong:
    """dãy mốc dày (giây, điểm, pháp tuyến, tên đoạn), nội suy ở giữa"""
    def __init__(s): s.t=[0.];s.p=[];s.n=[];s.k=[]
    def them(s,p,n,k,v=None,dt=None):
        if s.p: d=math.dist(p,s.p[-1]); s.t.append(s.t[-1]+(dt if dt is not None else d/max(v,.05)))
        s.p.append(p);s.n.append(_dv(n));s.k.append(k)
    def __call__(s,t):
        t=min(max(t,0),s.t[-1]);i=min(max(bisect.bisect_right(s.t,t)-1,0),len(s.t)-2);a=(t-s.t[i])/max(s.t[i+1]-s.t[i],1e-9);m=lambda u,v:tuple(x+(y-x)*a for x,y in zip(u,v))
        j=i
        while j+2<len(s.p) and math.dist(s.p[j],s.p[j+1])<1e-6:j+=1
        return Cho(m(s.p[i],s.p[i+1]),_dv(tuple(y-x for x,y in zip(s.p[j],s.p[j+1]))),_dv(m(s.n[i],s.n[i+1])),s.k[i])
    def moc(s,k): i=s.k.index(k);return s.t[i],s.p[i]
def _bz(P,u): a=1-u;return tuple(a**3*P[0][i]+3*a*a*u*P[1][i]+3*a*u*u*P[2][i]+u**3*P[3][i] for i in range(2))
def _vit():
    d=Duong();v0=5.83;up=(0,0,1);N=60
    for i in range(41): d.them((XV,-12+(BAT['chan']+12)*i/40,0),up,'lay_da',v0)
    for i in range(1,25):
        a=math.radians(BAT['goc'])*i/24;z=BAT['R']*(1-math.cos(a));d.them((XV,BAT['chan']+BAT['R']*math.sin(a),z),(0,-math.sin(a),math.cos(a)),'len_bat',math.sqrt(v0*v0-2*g*z))
    v=math.sqrt(v0*v0-2*g*BAT['cao']);a=math.radians(BAT['goc']);vy,vz=v*math.cos(a),v*math.sin(a);T=(vz+math.sqrt(vz*vz+2*g*BAT['cao']))/g
    for i in range(1,N+1):
        t=T*i/N;q=a*(1-min(1,i/N*1.25));d.them((XV,BAT['mep']+vy*t,max(0,BAT['cao']+vz*t-g*t*t/2)),(0,-math.sin(q),math.cos(q)),'bay',dt=T/N)
    y=d.p[-1][1];E=(LOA[0]-.05,LOA[1]-.2-VAN_MUI);P=((XV,y),(XV,y+3.3),(E[0]+.02,1.05),E);Q=[_bz(P,i/200)for i in range(201)];con=sum(math.dist(a,b)for a,b in zip(Q,Q[1:]))
    for a,b in zip(Q,Q[1:]): con-=math.dist(a,b);d.them((*b,0.),up,'lao_toi_loa' if con>1.2 else 'thang',min(vy,math.sqrt(2*7.35*max(con,1e-5))))
    d.T,d.v,d.vy,d.vz=T,v,vy,vz;return d
def _de():
    d=Duong();vd=8.7;y0=-.35                                # vd: tốc độ ở chân dốc. Dốc cao 1,6 m chỉ cho 5,6 m/s, phần thêm là cú đạp lúc nhảy lên mâm
    for i in range(41):
        a=DOC['a']*(1-i/40);z=DOC['R']*(1-math.cos(a));d.them((DOC['chan']-DOC['R']*math.sin(a),y0,z+.012),(math.sin(a),0,math.cos(a)),'xuong_doc',math.sqrt(max(4,vd*vd-2*g*z)))
    cx,cy,r=COT;f=MAM+.01                                    # f: bán kính cua lật từ sàn lên mặt cột
    P=((DOC['chan'],y0),(.4,y0),(1.5,cy-r-f),(cx-.55,cy-r-f))
    for i in range(1,61): d.them((*_bz(P,i/60),0.012),(0,0,1),'luot_san',vd)
    Z=2.75;N=300;A0=math.radians(270)-math.asin(.55/(r+f));A1=math.radians(1260);K=.09     # vào từ mặt trước cột, xoắn gần ba vòng, tới mặt trái ở điểm cao nhất thì đang hướng ra phía máy
    for i in range(1,N+1):
        u=i/N;th=A0+(A1-A0)*u;q=min(1,u/K);ph=math.pi/2*q*q*(3-2*q);rd=r+.012+f*(1-math.sin(ph));w=max(0,(u-.05)/.95);z=min(Z,.012+f*(1-math.cos(ph))*(1-w)+Z*(1-(1-w)**1.35))
        d.them((cx+rd*math.cos(th),cy+rd*math.sin(th),z),(math.cos(th)*math.sin(ph),math.sin(th)*math.sin(ph),math.cos(ph)),'len_cot',math.sqrt(max(2.6**2,vd*vd-2*g*z)))
    p0=d.p[-1];p1=(THANH['x'],-.55,THANH['z']);T=math.sqrt(2*(p0[2]-p1[2])/g);d.Tnhay=T
    for i in range(1,31): u=i/30;d.them((p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u,p0[2]-g*(T*u)**2/2),(-(1-u),0,u+.02),'roi_cot',dt=T/30)
    v=math.hypot(p1[1]-p0[1],p1[0]-p0[0])/T;ye=-2.75;n=40
    for i in range(1,n+1): d.them((THANH['x'],p1[1]+(ye-p1[1])*i/n,THANH['z']),(0,0,1),'nghien_thanh',v*(1-.22*i/n))
    q=(-.20,-2.30,.024);T2=.52;vz=(q[2]-THANH['z']+g*T2*T2/2)/T2
    for i in range(1,27): u=i/26;t=T2*u;d.them((THANH['x']+(q[0]-THANH['x'])*u,ye+(q[1]-ye)*u,THANH['z']+vz*t-g*t*t/2),(0,0,1),'nhay_xuong_bia',dt=T2/26)
    d.T2=T2
    for i in range(1,12): d.them(q,(0,0,1),'chong_tay',dt=.05)     # một tay trên bìa, chân xoay móc cổ áo Vịt đang lướt ngang (MOC)
    K=[(-.9,-3.0),q[:2],(.55,-1.2),(1.22,.40),(2.22,1.45),(2.88,2.70),(3.2,3.6)];Q=[]
    for j in range(1,5):
        a,b,c,e=K[j-1:j+3];Q+=[tuple(.5*(2*b[k]+(c[k]-a[k])*u+(2*a[k]-5*b[k]+4*c[k]-e[k])*u*u+(3*b[k]-a[k]-3*c[k]+e[k])*u**3)for k in(0,1))for u in(i/30 for i in range(30))]
    Q.append(K[5]);con=sum(math.dist(a,b)for a,b in zip(Q,Q[1:]))
    for a,b in zip(Q,Q[1:]): con-=math.dist(a,b);d.them((*b,.012),(0,0,1),'vot_toi_loa',min(6.,math.sqrt(2*14*max(con,1e-5))))
    return d
VIT,DE=_vit(),_de();duong_vit,duong_de=VIT,DE;HET_VIT,HET_DE=VIT.t[-1],DE.t[-1]
def _kc_hop(p,x0,x1,y0,y1): return math.hypot(max(x0-p[0],0,p[0]-x1),max(y0-p[1],0,p[1]-y1))
def kiem(noi=print):
    L=[];ok=lambda ten,gt,dat,dv='m':(L.append(dat),noi(f"{'ĐẠT ' if dat else 'HỎNG'} {ten}: {gt:.2f} {dv}"))
    bay=[p for p,k in zip(VIT.p,VIT.k)if k=='bay'];dinh=max(bay,key=lambda p:p[2]);ok('Vịt: đỉnh bay, đáy bánh',dinh[2],.7<dinh[2]<1.1);ok('  đỉnh nằm ở y',dinh[1],GHE[0][1]<dinh[1]<GHE[2][1])
    for i,(x,y)in enumerate(GHE):h=min(p[2]for p in bay if abs(p[1]-y)<=GHE_NUA+.21);ok(f'  hở trên ghế {i+1} (bánh tới mặt ghế)',h-GHE_CAO,h-GHE_CAO>.12)
    ok('  đà trước ván bật',BAT['chan']+12,True);ok('  tốc độ lúc bay',VIT.v,True,'m/s');ok('  bay trong',VIT.T,True,'giây');yd=bay[-1][1];ok('  chỗ đáp ở y',yd,True);ok('  từ ghế cuối tới chỗ đáp',yd-GHE[2][1]-GHE_NUA,yd-GHE[2][1]-GHE_NUA>.6)
    lao=[p for p,k in zip(VIT.p,VIT.k)if k in('lao_toi_loa','thang')];ok('  quãng lao tới loa',sum(math.dist(a,b)for a,b in zip(lao,lao[1:])),True);ok('  mũi ván dừng cách loa',LOA[1]-lao[-1][1]-VAN_MUI,True)
    for ten,h in(('thanh vàng',(1.39,1.45,-3.4,-.2)),('quầy trà',(1.93,3.12,-2.25,-1.0)),('bục DJ',(-1.82,1.80,2.12,4)),('bìa cứng',(-1.05,.25,-3.1,-1.1))):d=min(_kc_hop(p,*h)for p in lao)-VAN_NUA;ok(f'  hở với {ten}',d,d>.10)
    d=min(math.hypot(p[0]-COT[0],p[1]-COT[1])for p in lao)-COT[2]-VAN_NUA;ok('  hở với cột phải',d,d>.1)
    Z=max((p for p,k in zip(DE.p,DE.k)if k=='len_cot'),key=lambda p:p[2]);ok('Dê: điểm cao nhất trên cột',Z[2],Z[2]>=2.29);ok('  gấp mấy lần chiều cao Dê 1,15',Z[2]/1.15,Z[2]/1.15>=2,'lần')
    s=[p for p,k in zip(DE.p,DE.k)if k=='luot_san'];d=min(_kc_hop(p,1.93,3.12,-2.25,-1.0)for p in s)-MAM;ok('  lướt sàn, hở với quầy trà',d,d>.02);d=min(_kc_hop(p,1.39,1.45,-3.4,-.2)for p in s)-MAM;ok('  lướt sàn, hở với thanh vàng',d,d>.05)
    b=[p for p,k in zip(DE.p,DE.k)if k=='nghien_thanh'];ok('  nghiến thanh dài',math.dist(b[0],b[-1]),True);h=max(p[2]for p,k in zip(DE.p,DE.k)if k=='nhay_xuong_bia');ok('  nhún lên khi rời thanh',h-THANH['z'],True)
    m=min((p for p,k in zip(VIT.p,VIT.k)if k=='lao_toi_loa'),key=lambda p:math.dist(p,DE.moc('chong_tay')[1]));ok('  từ tay chống tới Vịt lướt ngang (với tới được)',math.dist(m,DE.moc('chong_tay')[1]),math.dist(m,DE.moc('chong_tay')[1])<1.15)
    w=[p for p,k in zip(DE.p,DE.k)if k=='vot_toi_loa']
    for ten,d in(('thanh vàng',min(_kc_hop(p,1.39,1.45,-3.4,-.2)for p in w)),('bục DJ',min(_kc_hop(p,-1.82,1.80,2.12,4)for p in w)),('quầy trà',min(_kc_hop(p,1.93,3.12,-2.25,-1.0)for p in w)),('cột phải',min(math.hypot(p[0]-COT[0],p[1]-COT[1])for p in w)-COT[2]),('Vịt lúc đã dừng',_kc_hop(w[-1],VIT.p[-1][0]-VAN_NUA,VIT.p[-1][0]+VAN_NUA,VIT.p[-1][1]-VAN_MUI,9)),('chồng loa',_kc_hop(w[-1],1.9,2.8,3.4,4.1))):ok(f'  vọt tới loa, hở với {ten}',d-MAM,d-MAM>.05)
    ok('  hở với tường loa/ghế đỏ',math.dist(w[-1][:2],GHE_DO[:2])-MAM-.21,math.dist(w[-1][:2],GHE_DO[:2])-MAM-.21>.05)
    nhay=max(math.dist(a,c)for a,c in zip(DE.p,DE.p[1:]));ok('  bước nhảy lớn nhất giữa hai mốc (đường liền)',nhay,nhay<.25)
    for ten,D in(('Vịt',VIT),('Dê',DE)):
        noi(ten+': '+'  '.join(f'{k} {D.moc(k)[0]:.2f}s'for k in dict.fromkeys(D.k))+f'  hết {D.t[-1]:.2f}s')
    return all(L)
if __name__=='__main__': print('TẤT CẢ ĐẠT' if kiem() else 'CÓ CHỖ HỎNG')
