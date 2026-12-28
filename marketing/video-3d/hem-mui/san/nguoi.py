"""Hình nhân thô để thử khung và bóng dáng, đúng chiều cao. Không dùng trong phim."""
import bpy,math
from mathutils import Vector,Matrix
from van import tron_xoay
import san as S
def _cau(g,p,s,m,r=(0,0,0)):
    n=12;return S.vat(tron_xoay('nv',[(max(math.sin(i/n*math.pi),1e-3),-math.cos(i/n*math.pi))for i in range(n+1)],m,24,'z'),p,r,s,cha=g)
def _dat(g,p,h,n):
    z=Vector(n).normalized();y=Vector(h);y=(y-z*y.dot(z)).normalized();x=y.cross(z);g.matrix_world=Matrix.Translation(p)@Matrix((x,y,z)).transposed().to_4x4();return g
def de(p,h=(0,-1,0),n=(0,0,1),mam=False,ta=0):
    """Dê 1,15 m, đầu to, sừng cong, tai cụp. ta: nghiêng người theo chiều ngang (độ)"""
    long=S.vl_nhua('nv-long','#f4ecdc',.8);ao=S.vl_nhua('nv-ao','#1b1a20',.8);jean=S.vl_nhua('nv-jean','#3d5578',.8);su=S.vl_nhua('nv-sung','#d79a2c',.5);g=S.nhom('nv-de')
    for s in(-1,1):
        _cau(g,(s*.13,s*.10,.17),(.085,.095,.19),jean);_cau(g,(s*.13,s*.12,.04),(.07,.10,.05),long);_cau(g,(s*.27,s*.09,.50),(.06,.07,.17),ao,(0,s*-38,0));_cau(g,(s*.36,s*.13,.36),(.05,.05,.055),long);_cau(g,(s*.27,0,.80),(.13,.05,.065),long,(0,s*24,0))
        S.ong('nv',[(s*(.09+.17*math.sin(a)),-.10*(1-math.cos(a)),.97+.15*math.sin(a*.8)+.02*a)for a in(i/14*2.6 for i in range(15))],.032,su).parent=g
    _cau(g,(0,0,.45),(.20,.16,.21),ao);_cau(g,(0,.02,.80),(.21,.19,.20),long);_cau(g,(0,.17,.74),(.10,.09,.08),long);_cau(g,(.09,.10,.86),(.09,.11,.08),S.vl_nhua('nv-cam','#d9772a',.8))
    if mam:S.vat(tron_xoay('nv-mam',[(.001,.004),(.24,.004),(.262,.03),(.275,.03),(.265,.024),(.245,0),(.001,0)],bpy.data.materials['thep-ong'],48,'z'),(0,0,.0),cha=g)
    _dat(g,p,h,n)
    if ta:g.matrix_world=g.matrix_world@Matrix.Rotation(math.radians(ta),4,'Y')
    return g
def vit(p,h=(0,1,0),n=(0,0,1),van=True):
    """Vịt 0,85 m, mũ tím, chân đứng ngang ván"""
    v=S.vl_nhua('nv-vang','#ffc61e',.8);mo=S.vl_nhua('nv-mo','#f07a18',.5);mu=S.vl_nhua('nv-mu','#7b3fd0',.35);g=S.nhom('nv-vit');z=.12 if van else 0
    for s in(-1,1):_cau(g,(0,s*.15,z+.08),(.04,.04,.09),mo);_cau(g,(-.03,s*.17,z+.02),(.10,.06,.022),mo);_cau(g,(0,s*.26,z+.44),(.06,.17,.045),v,(s*20,0,0))
    _cau(g,(0,0,z+.30),(.17,.18,.20),v);_cau(g,(0,0,z+.60),(.155,.155,.16),v);_cau(g,(0,.17,z+.56),(.09,.10,.035),mo);_cau(g,(0,-.01,z+.66),(.172,.172,.125),mu)
    if van:
        S.vat(S.hop('nv-van',.20,.55,.012,S.vl_nhua('nv-van','#7a4ad0',.5),.005),(0,0,.10),cha=g);S.vat(S.hop('nv-van',.19,.14,.012,bpy.data.materials['nv-van'],.005),(0,.335,.122),(17,0,0),cha=g);S.vat(S.hop('nv-van',.19,.14,.012,bpy.data.materials['nv-van'],.005),(0,-.335,.122),(-17,0,0),cha=g)
        for x in(-.1,.1):
            for y in(-.2,.2):_cau(g,(x,y,.03),(.018,.03,.03),mo)
    return _dat(g,p,h,n)
def _kieu(cao,than,dau,phu,them):
    """khối người đơn giản theo chiều cao, để giữ chỗ và bóng dáng"""
    def f(p,h=(0,-1,0),n=(0,0,1)):
        a=S.vl_nhua('nv-'+than,than,.8);b=S.vl_nhua('nv-'+dau,dau,.8);c=S.vl_nhua('nv-'+phu,phu,.6);g=S.nhom('nv');k=cao
        for s in(-1,1):_cau(g,(s*.12*k,0,.13*k),(.075*k,.08*k,.15*k),c);_cau(g,(s*.24*k,.03*k,.47*k),(.05*k,.055*k,.15*k),a,(0,s*-25,0))
        _cau(g,(0,0,.44*k),(.20*k,.17*k,.22*k),a);_cau(g,(0,.03*k,.80*k),(.14*k,.14*k,.15*k),b);_cau(g,(0,.17*k,.77*k),(.08*k,.09*k,.055*k),c);them(g,k,a,b,c);return _dat(g,p,h,n)
    return f
def _sung(g,k,a,b,c):
    for s in(-1,1):S.ong('nv',[(s*(.10+.24*math.sin(t))*k,0,(.88+.10*(1-math.cos(t)))*k)for t in(i/10*2.2 for i in range(11))],.026*k,c).parent=g
def _mao(g,k,a,b,c):
    m=S.vl_nhua('nv-mao','#e0242c',.7)
    for i in range(4):_cau(g,(0,(.10-.07*i)*k,(.97-.02*abs(i-1))*k),(.022*k,.045*k,.065*k),m)
    for i in range(5):_cau(g,(0,-.26*k,(.40+.07*i)*k),(.02*k,.16*k,.03*k),m,(-20-15*i,0,0))
def _mai(g,k,a,b,c):_cau(g,(0,-.13*k,.45*k),(.23*k,.13*k,.26*k),c);_cau(g,(0,-.04*k,.97*k),(.06*k,.06*k,.05*k),S.vl_nhua('nv-toc','#d8d6da',.8))
trau=_kieu(1.9,'#24513a','#5b5a66','#33323c',_sung);ga=_kieu(1.5,'#a52430','#d9702c','#f0a020',_mao);rua=_kieu(1.0,'#7a4a90','#8fae5c','#66703c',_mai)
