"""Đồ dùng chung cho các cảnh của "Té lần thứ 47". Giờ là giây thật của phim, 30 khung/giây.
De(): Bé Dê đặt vào sân (cỡ .58, cao 1,15 m tới đỉnh đầu). d.dien(ham, KHUNG) rồi d.khung(t). ham(t) trả thông số be_de, thêm 'goc4' (xem khung4) tính theo ĐƠN VỊ CỦA DÊ
tau(t): giây phim -> giây trên duong.duong_de. Muốn chậm hay nhanh đoạn nào thì sửa MOC, không sửa đường."""
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__));G=os.path.dirname(os.path.dirname(H))
for x in('san','nhan-vat'):sys.path.insert(0,os.path.join(G,x))
import bpy
from chung import *
from scipy.interpolate import PchipInterpolator
import san,tap2,do_san,duong,be_de as B,do_thu
FPS=30;CO=.58
MOC=[(33.70,0),(34.20,.36),(34.95,.80),(35.20,.93),(35.92,1.84),(36.12,1.92),(36.62,2.03),(36.95,2.25),(37.28,2.66),(37.45,2.765),(38.30,3.443),(41.70,4.085)]
_ta=PchipInterpolator(*zip(*MOC))
def tau(t):return float(_ta(min(max(t,33.7),41.7)))
def bz(a,b,t):return float(ss(a,b,t))                     # 0 -> 1 êm
def nay(t,t0,f=3.2,z=5.):                                   # rung tắt dần từ t0: lố đà
    u=t-t0;return math.exp(-z*u)*math.sin(2*PI*f*u) if u>0 else 0.
def phim(t,*K):                                             # nội suy êm qua các mốc (giây, giá trị)
    T,V=zip(*K);V=np.array(V,float);f=PchipInterpolator(T,V,axis=0);r=f(min(max(t,T[0]),T[-1]));return float(r) if r.ndim==0 else r
def tron(a,b,u):                                            # trộn hai bộ thông số (số và bộ số cùng cỡ)
    r=dict(b if u>.5 else a)
    for k in set(a)&set(b):
        if a[k] is None or b[k] is None or isinstance(a[k],str) or isinstance(b[k],str):continue
        try:
            x,y=np.asarray(a[k],float),np.asarray(b[k],float)
            if x.shape==y.shape:z=x+(y-x)*u;r[k]=float(z) if z.ndim==0 else tuple(z)
        except (ValueError,TypeError):pass
    return r
def khung4(p,mat,len_):
    """gốc 4x4 cho Bé Dê: p điểm chân (mét), mat hướng mặt, len_ hướng đỉnh đầu"""
    z=chuan(np.asarray(len_,float));y=-np.asarray(mat,float);y=chuan(y-(y@z)*z);M=np.eye(4);M[:3,0]=np.cross(y,z);M[:3,1]=y;M[:3,2]=z;M[:3,3]=np.asarray(p,float)/CO;return M
def cham(t):
    """(p, hướng chạy, pháp tuyến) ở giây phim t, đã vuốt êm chỗ gãy"""
    u=tau(t);Q=[duong.duong_de(u+i*.02) for i in range(-3,4)];w=np.array([1,3,5,6,5,3,1.]);n=chuan(w@np.array([q.n for q in Q]));h=w@np.array([q.h for q in Q]);h=chuan(h-(h@n)*n);return np.array(Q[3].p),h,n,Q[3].k
def tren_mam(t,quay_):
    """gốc của Dê đứng trên mâm. quay_: 0 đứng ngang như trượt ván, 1 quay mặt theo hướng chạy (rad = quay_*pi/2)"""
    p,h,n,k=cham(t);a=quay_*PI/2;return khung4(p+n*.006,math.cos(a)*np.cross(h,n)+math.sin(a)*h,n)
class De:
    def __init__(s,long=1):
        cu=set(bpy.data.objects);s.d=B.dung(long);s.E=bpy.data.objects.new('de',None);bpy.context.scene.collection.objects.link(s.E);s.E.scale=(CO,)*3
        for o in set(bpy.data.objects)-cu-{s.E}:
            if o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
            elif o.parent is None:o.parent=s.E
    def dien(s,ham,K):
        a,b=round(K[0]*FPS),round(K[1]*FPS);s.d.dien(lambda k:ham(k/FPS),a,b,FPS)
        for v in s.d.vang.values():                          # đường chạy rất nhanh: ghìm độ văng cho khỏi đứt tai
            for k in v:l=np.linalg.norm(v[k]);g=.40 if k.startswith('tai') else .16;v[k]=v[k]*(g*math.tanh(l/g)/max(l,1e-9))
    def khung(s,t):s.d.khung(round(t*FPS))
    def an(s,co):
        for o in s.E.children_recursive:
            if co:o.hide_render=True
    def diem(s,ten):return s.d.diem(ten)*CO                  # điểm trong sân, mét
    def dau(s):return ap(s.d.M['dau'],A(0,-.2,1.52)[None])[0]*CO
class Choi:
    """chổi dựng đứng dọc trục z, chân ở gốc, theo đơn vị của Dê; dat(M4 theo mét)"""
    def __init__(s,dai=1.22):cu=set(bpy.data.objects);do_thu.choi((0,0,.0),(0,0,dai));s.o=do_thu.cha('choi47',cu)
    def dat(s,goc4,vi,R=np.eye(3)):M=np.asarray(goc4)@ma(np.asarray(R,float),A(0,0,0),np.asarray(vi,float));K=np.diag([CO,CO,CO,1.])@M;s.o.matrix_world=Matrix(K.tolist())
def dat_vat(o,p,x,n):
    n=chuan(np.asarray(n,float));x=chuan(np.asarray(x,float)-(np.asarray(x,float)@n)*n);M=np.eye(4);M[:3,0]=x;M[:3,1]=np.cross(n,x);M[:3,2]=n;M[:3,3]=p;o.matrix_world=Matrix(M.tolist())
def may(vi,nhin,mm,nghieng=0.,net=None,f=2.8,len_=None):
    S=bpy.context.scene
    if S.camera is None:c=bpy.data.cameras.new('may');o=bpy.data.objects.new('may',c);S.collection.objects.link(o);S.camera=o
    o=S.camera;c=o.data;v=Vector([float(x) for x in vi]);q=(Vector([float(x) for x in nhin])-v).to_track_quat('-Z','Y');o.rotation_mode='QUATERNION';o.rotation_quaternion=q@Matrix.Rotation(nghieng,4,'Z').to_quaternion();o.location=v;c.lens=mm
    if len_ is not None:                                    # chọn hướng 'lên' của khung hình, vd pháp tuyến mặt cột
        z=chuan(np.asarray(vi,float)-np.asarray(nhin,float));x=chuan(np.cross(np.asarray(len_,float),z));o.rotation_quaternion=Matrix(np.stack([x,np.cross(z,x),z],1).tolist()).to_quaternion()
    c.dof.use_dof=net is not None
    if net is not None:c.dof.focus_distance=float(np.linalg.norm(np.asarray(net,float)-np.asarray(vi,float)));c.dof.aperture_fstop=f
def tre(f,t,lag=.12,t0=-1e9):
    """máy đuổi theo hơi trễ: trung bình có trọng số của f trong quá khứ"""
    w=0;r=0
    for i in range(14):u=i*lag*3/13;e=math.exp(-u/lag);r=r+e*np.asarray(f(max(t0,t-u)),float);w+=e
    return r/w
def xe(t,dinh,manh=.4):
    """đèn xe quét, sáng nhất ở giây dinh"""
    tap2.den_xe(max(0,(t-dinh)+tap2.CHU_KY*.36) if abs(t-dinh)<tap2.CHU_KY*.36 else 0)
    for i in(1,2):bpy.data.objects[f'cup-xe-{i}'].data.energy*=manh
def den_theo(vi,may_,cs=14,ngoc=0.,h=(0,0,-1)):
    """hai đèn đi theo Dê cho đọc được hình trong tối: trăng chàm từ phía máy, ngọc hắt từ vệt dưới chân"""
    for ten,mau,co in(('theo_trang','#b4c4ff',.7),('theo_vien','#6fa0ff',.4),('theo_ngoc','#3dffd8',.3)):
        if ten not in bpy.data.objects:den(ten,(0,0,0),(0,0,-1),1,co,mau)
    vi,may_=np.asarray(vi,float),np.asarray(may_,float);r=chuan(may_-vi);b=chuan(np.cross(r,A(0,0,1)))
    for ten,p,e in(('theo_trang',vi+r*1.25-b*.7+A(0,0,.75),cs),('theo_vien',vi-r*.9+b*.6+A(0,0,.9),cs*1.6),('theo_ngoc',vi+np.asarray(h,float)*1.05+r*.45,22*ngoc)):
        o=bpy.data.objects[ten];o.location=p;o.data.energy=e;o.rotation_euler=(Vector(vi.tolist())-Vector(p.tolist())).to_track_quat('-Z','Y').to_euler()
def dung_san():
    bpy.ops.wm.read_factory_settings(use_empty=True);san.dung('cup_dien',tap=2)
def hinh(ti=.25,mau=12):
    S=bpy.context.scene;R=S.render;R.engine='CYCLES';y=S.cycles;y.samples=mau;y.use_denoising=True;y.max_bounces=5;y.diffuse_bounces=3;y.sample_clamp_indirect=6;R.resolution_x=round(1080*ti);R.resolution_y=round(1920*ti);R.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.25
