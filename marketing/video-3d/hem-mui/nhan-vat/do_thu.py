# Đồ cầm tạm để thử dáng: chổi chà và mâm nhôm. Vào phim dùng đồ thật ở san/ và do-vat/
from chung import *
def choi(a,b):
    """trả vật cha để dời cả cây theo dời_choi"""
    a,b=np.asarray(a,float),np.asarray(b,float);x=chuan(b-a);c=a+x*.34;u,w=np.cross(x,A(0,1,0)),A(0,1,0);m=vl('can',mau='#a9743f',nham=.6)[0];Luoi('can',*ong_cong(np.linspace(c-x*.10,b,30),.021,14),m);r=np.random.default_rng(3);Vs,Fs,k=[],[],0
    for i in range(420):
        g=r.random()*6.28;R=r.random()**.5;p=u*math.cos(g)*R+w*math.sin(g)*R*.45;D=duong([c+p*.035,c+p*.06-x*.10,a+p*.17+x*r.random()*.05],7);V,F=ong_cong(D,.0034,5);Vs.append(V);Fs.append(F+k);k+=len(V)
    Luoi('ngon',np.concatenate(Vs),np.concatenate(Fs),vl('rom',mau='#c79a55',nham=.8)[0])
    for t in(.0,.05):Luoi('buoc',*ong_cong(np.stack([c-x*t+u*math.cos(g)*.045+w*math.sin(g)*.036 for g in np.linspace(0,6.29,40)]),.006,8),vl('day',mau='#b5442c',nham=.6)[0])
def mam(tam,R=np.eye(3),to=1.):
    P=[(.001,-.030),(.28,-.030),(.315,.006),(.335,.008),(.335,-.002),(.318,-.004),(.285,-.040),(.001,-.040)];n=72;g=np.arange(n)/n*2*PI;V=np.concatenate([np.c_[r*np.cos(g),r*np.sin(g),np.full(n,z)] for r,z in P]);m,b,nt=vl('nhom',mau='#c9ccd0',kim=1.,nham=.3);Luoi('mam',V*to@np.asarray(R).T+np.asarray(tam),luoi_o(len(P),n),m)
def cha(ten,truoc):
    o=bpy.data.objects.new(ten,None);bpy.context.scene.collection.objects.link(o)
    for x in set(bpy.data.objects)-truoc-{o}:x.parent=o
    return o
def dat_choi(o,a0,b0,a,b):
    a0,b0,a,b=(np.asarray(x,float) for x in(a0,b0,a,b));F=lambda x:(lambda e:np.stack([e,chuan(np.cross(A(0,1,0),e)),np.cross(e,chuan(np.cross(A(0,1,0),e)))],1))(chuan(x));M=ma(F(b-a)@F(b0-a0).T,b0,b);o.matrix_world=Matrix(M.tolist())
