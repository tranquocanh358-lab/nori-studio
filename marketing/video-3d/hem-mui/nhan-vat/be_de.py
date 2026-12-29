# Bé Dê: đầu to má phính, mảng cam quanh mắt trái của nó, sừng vàng đất có khía, áo đen GOAT, quần bò rộng, tai nghe quàng cổ, dây chuyền.
# import be_de; d=be_de.dung(long=1); d.dat(1,mieng=SAU_HINH['A'],miT=.4,miP=.4)
import os;from chung import *
KEM,CAM,HONG,NAU,MONG=lin('#ffeacf'),lin('#cd7c34'),lin('#e58a86'),lin('#4a2c1c'),lin('#4b3224')
CHU=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','src','phong','dela.ttf')
MAT_=[]
T_=A(0,-.03,1.47)   # tâm đầu
RM=.150   # bán kính nhãn cầu
def dau_sdf(P):
    # sọ tròn, má phính, mõm nhỏ nhô ra, cằm gọn
    f=gop(cau(P,(0,.03,1.595),(.430,.400,.360)),cau(P,(.185,-.130,1.405),(.215,.235,.175)),cau(P,(-.185,-.130,1.405),(.215,.235,.175)),k=.15)
    f=gop(f,cau(P,(0,-.345,1.350),(.158,.165,.108)),cau(P,(0,-.290,1.280),(.125,.160,.075)),k=.075);f=gop(f,ong(P,(0,-.24,1.55),(0,-.425,1.405),.078,.050),k=.08)
    if MAT_:
        for E in MAT_:f=gop(f,cau(P,E,RM*1.075),k=.060)
    return f
def mui_sdf(P):
    # mũi tim nhỏ, nằm thấp sát miệng
    f=gop(cau(P,(.026,-.494,1.410),(.038,.030,.024)),cau(P,(-.026,-.494,1.410),(.038,.030,.024)),cau(P,(0,-.502,1.388),(.021,.028,.024)),k=.022)
    for q in(1,-1):f=khoet(f,cau(P,(q*.030,-.526,1.398),(.011,.018,.006)),k=.008)
    return f
def tren_dau(x,z,lui=0.):
    """điểm trên mặt trước của đầu tại (x,z)"""
    P=np.stack([np.full(300,x),np.linspace(-.75,0,300),np.full(300,z)],1);i=np.argmax(dau_sdf(P)<0);return P[i]+A(0,lui,0)
def ao_sdf(P):
    f=gop(cau(P,(0,.0,.92),(.315,.240,.235)),cau(P,(0,-.015,.725),(.365,.300,.150)),k=.12)
    for s in(1,-1):f=gop(f,ong(P,A(s*.20,.0,1.0),A(s*.395,.02,.825),.145,.136),k=.07);f=gop(f,ong(P,A(s*.395,.02,.825),A(s*.490,-.032,.675),.136,.108),k=.05)
    f=gop(f,ong(P,(0,.0,1.08),(0,.0,1.13),.165,.150),k=.05);return f
def nep_ao(V):
    # tay: cuộn dồn ở khuỷu và trên cổ tay; thân: dồn trên bo gấu, kéo chéo từ nách
    w=np.zeros(len(V))
    for s in(1,-1):
        h=(s>0);k=ss(.27,.35,V[:,0]*s);w+=k*cuon(V,A(s*.24,.0,.97),A(s*.500,-.040,.655),A(s*.2,-1,.2),[(.30,.6,2.0,.05,.040,.013),(.43,2.6,2.2,-.06,.045,.020),(.53,-.4,2.4,.07,.050,.024),(.62,1.8,2.3,-.05,.045,.022),(.70,-1.0,2.4,.05,.042,.024),(.78,.9,2.6,-.04,.038,.026),(.86,-2.2,2.7,.03,.034,.026),(.93,.2,3.2,.0,.030,.022)],11+h)
    t=1-ss(.27,.36,np.abs(V[:,0]));w+=t*cuon(V,A(0,0,1.10),A(0,0,.60),A(0,-1,0),[(.55,2.1,1.0,.16,.055,.014),(.57,-2.2,1.0,-.15,.055,.014),(.70,1.5,1.3,.10,.055,.020),(.73,-1.4,1.4,-.10,.055,.020),(.80,.2,1.5,.03,.050,.020),(.82,3.0,1.6,.05,.050,.022),(.89,1.2,1.7,-.05,.045,.026),(.91,-1.0,1.8,.05,.045,.026)],21)
    for s in(1,-1):   # nếp căng từ nách xuống ngực
        for x,z,g,l in((.225,.93,.9,.10),(.215,.875,.55,.085)):
            u=(V[:,0]*s-x)*math.cos(g)+(V[:,2]-z)*math.sin(g);v=-(V[:,0]*s-x)*math.sin(g)+(V[:,2]-z)*math.cos(g);w+=.012*np.exp(-(u/l)**4-(v/.020)**2)*(V[:,1]<0)
    # túi bụng
    t=cl((V[:,2]-.640)/.135);ria=.205-.085*ss(.25,1.,t);m=ss(.0,.010,ria-np.abs(V[:,0]))*ss(.640,.650,V[:,2])*ss(.782,.774,V[:,2])*(V[:,1]<0);w=w*(1-.75*m)+m*(.016+.016*ss(.0,.5,t)*ss(1.,.6,t));return w
def quan_sdf(P):
    f=hop(P,(0,.005,.60),(.255,.200,.11),.10);f=gop(f,cau(P,(0,.01,.54),(.315,.250,.15)),k=.05)
    for s in(1,-1):f=gop(f,ong(P,A(s*.155,.0,.50),A(s*.215,-.015,.190),.178,.205),k=.045)
    f=khoet(f,ong(P,(0,-.5,.13),(0,.5,.13),.048,.048),k=.05);return f
def nep_quan(V):
    w=np.zeros(len(V));x,y,z=V.T
    for s in(1,-1):
        k=ss(-.02,.05,x*s)*ss(.60,.50,z);w+=k*cuon(V,A(s*.150,0,.56),A(s*.215,-.015,.16),A(0,-1,0),[(.18,1.9,1.5,.10,.060,.014),(.24,-1.3*s,1.6,-.14,.065,.018),(.40,.4,1.9,.12,.070,.024),(.47,2.8,2.0,-.08,.065,.024),(.58,-.9*s,2.2,-.10,.065,.032),(.67,1.6*s,2.3,.09,.060,.034),(.76,-.2,2.5,.06,.055,.038),(.84,2.4,2.6,-.06,.050,.036),(.91,.5*s,3.0,.03,.045,.034)],31+(s>0))
        for z0,g in((.47,.5),(.41,.8)):u=(x*s-.03)*math.cos(g)+(z-z0)*math.sin(g);v=-(x*s-.03)*math.sin(g)+(z-z0)*math.cos(g);w+=.013*np.exp(-((u-.07)/.09)**4-(v/.020)**2)*(y<0)  # chéo từ đũng
    return w
def ban_tay(s):
    c=A(s*.555,-.075,.595);d=chuan(A(s*.50,-.38,-.70));n=chuan(A(s*.45,.85,-.12));b=chuan(np.cross(d,n));w=A(s*.505,-.045,.655);ng=[]
    for i,(k,l) in enumerate(((.040,.086),(-.040,.078))):g=c+d*.035+b*k*1.0;ng.append((g,g+d*l*.62+b*k*.18,g+d*l*1.22+b*k*.12))
    g=c-b*0+(-n)*.030-d*.018+b*.045*s*1.;e=chuan(d*.55-n*.75+b*.35*s);ng.append((g,g+e*.045,g+e*.092));return c,d,n,b,w,ng
def tay_sdf(s):
    c,d,n,b,w,ng=ban_tay(s)
    def f(P):
        f=gop(ong(P,w-d*.06,c,.056,.064),cau(P,c+d*.012,.070),k=.04)
        for a,q,e in ng:f=gop(f,gop(ong(P,a,q,.037,.036),ong(P,q,e,.036,.033),k=.01),k=.010)
        return f
    return f
def chan_sdf(s):
    def f(P):
        P=P-A(s*.035,0,0);f=ong(P,A(s*.175,.0,.25),A(s*.18,-.015,.10),.078,.085);return gop(f,cau(P,(s*.185,-.06,.075),(.092,.12,.065)),k=.04)
    return f
def mong_sdf(s):
    def f(P):
        P=(P-A(s*.215,-.02,.0))/1.13+A(s*.187,-.02,0);r=9.
        for k in(1,-1):
            q=cau(P,(s*.187+k*.050,-.125,.045),(.052,.105,.066));q=gop(q,ong(P,A(s*.187+k*.052,-.05,.04),A(s*.187+k*.045,-.175,.025),.044,.032),k=.03);r=np.minimum(r,q)
        return -gop(-r,P[:,2]-.004,k=.012) if False else np.maximum(r,.004-P[:,2])
    return f
def tai_luoi(s,nu=44,nv=28):
    """tai cụp: mọc ngang rồi rủ sát má, đuôi tai tròn to; trả lưới kín, mặt trong"""
    D=duong([(s*.330,.04,1.760),(s*.430,.020,1.755),(s*.515,-.005,1.660),(s*.555,-.030,1.500),(s*.575,-.055,1.330),(s*.600,-.075,1.215)],nu);T=chuan(np.gradient(D,axis=0));u=np.linspace(0,1,nu);w=.108*(.42+.58*ss(0,.66,u))*np.sqrt(np.maximum(.02,1-ss(.62,1.03,u)**2.2));t=.022*(1-.35*u);V=[];tr=[];g=np.arange(nv)/nv*2*PI
    for i in range(nu):
        h=mix(A(s*-.75,-.50,-.45),A(s*-.42,-.88,.05),float(ss(.15,.75,u[i])));ra=chuan(h-(h@T[i])*T[i]);ng=np.cross(T[i],ra);x=np.cos(g);y=np.sin(g);cu=.62*(1-.35*u[i]);V.append(D[i]+ng*(w[i]*x)[:,None]+ra*(t[i]*y+cu*w[i]*x*x-.25*w[i])[:,None]);tr.append(ss(.0,.5,y)*ss(.95,.70,np.abs(x))*ss(.02,.12,u[i])*ss(1.,.93,u[i]))
    V=np.concatenate(V);V=np.r_[V,D[:1],D[-1:]];Q=luoi_o(nu,nv);j=np.arange(nv);k=nu*nv;e=(nu-1)*nv;F=np.r_[Q[:,[0,1,2]],Q[:,[0,2,3]],np.c_[(j+1)%nv,j,np.full(nv,k)],np.c_[e+j,e+(j+1)%nv,np.full(nv,k+1)]];tr=np.r_[np.concatenate(tr),0,0]
    if (phap(V,F)*(V-np.r_[np.repeat(D,nv,0),D[:1],D[-1:]])).sum()<0:F=F[:,::-1]
    return V,F,tr,D
def sung(s):
    # sừng mập, uốn ra ngoài rồi vòng về sau, đầu tù, rãnh thưa
    D=duong([(s*.180,-.02,1.85),(s*.205,-.050,2.01),(s*.275,-.030,2.150),(s*.385,.060,2.205),(s*.475,.180,2.150),(s*.500,.260,2.060)],150);u=np.linspace(0,1,150);k=8.6*u**.92+.12*np.sin(u*17);f=k-np.floor(k);khia=-np.exp(-(np.minimum(f,1-f)/.055)**2)*ss(1.,.90,u);r=.118*(1-.66*u)*np.sqrt(np.maximum(1e-4,1-ss(.86,1.0,u)**2))+.0050*khia*(1-.4*u)+.0016*np.sin(PI*f);r=np.maximum(r,.002);V,F=ong_cong(D,r,28,det=(1.,.92));return V,F,np.r_[np.repeat(u,28),0,1],np.r_[np.repeat(khia,28),0,0]
# ---------- chất liệu
def chat_lieu():
    m={}
    m['da'],b,nt=vl('da_de',nham=.62,sss=.12,ssss=.02,sssr=(1,.35,.2));nt.links.new(nut(nt,'ShaderNodeAttribute',attribute_name='mau').outputs['Color'],b.inputs['Base Color'])
    m['tui'],b,nt=vl('trong_mieng',mau='#6a1820',nham=.4,sss=.2,ssss=.02);m['luoi'],b,nt=vl('luoi',mau='#d4606a',nham=.32,sss=.35,ssss=.03,phu=.4,phun=.2);go_ghe(nt,b,nh_(nt,toa(nt),90,2),.25,.002);m['rang'],b,nt=vl('rang',mau='#fff3dc',nham=.18,sss=.25,ssss=.01,phu=.6)
    m['mui'],b,nt=vl('mui',mau='#dc7c78',nham=.34,sss=.3,ssss=.02,phu=.35,phun=.25);go_ghe(nt,b,nh_(nt,toa(nt),120,3),.25,.0015)
    m['mi_den'],b,nt=vl('mi_den',mau='#120a09',nham=.45)
    m['mat']=vl_mat(trong='#6a3408',sang='#d8901f',vien='#1c0b04',ban=.56,con=.33);m['dom'],b,nt=vl('dom_sang',mau='#ffffff',phat='#ffffff',phatm=1.6)
    m['sung'],b,nt=vl('sung',nham=.72,sss=.08,ssss=.02,sssr=(1,.6,.3));k=nut(nt,'ShaderNodeAttribute',attribute_name='khia').outputs['Fac'];u=nut(nt,'ShaderNodeAttribute',attribute_name='doc').outputs['Fac'];n=nh_(nt,toa(nt,(1,1,.6)),13,8);c=dai_mau(nt,toan(nt,'ADD',toan(nt,'MULTIPLY',toan(nt,'ADD',k,1.),.62),toan(nt,'MULTIPLY',n,.62)),[(.25,'#5a3510'),(.72,'#a5691a'),(1.0,'#d0962f')]);c=nhan_mau(nt,c,dai_mau(nt,u,[(0.,'#d9c3a0'),(.5,'#fff4e0'),(1.,'#c99b62')]),.7);nt.links.new(c,b.inputs['Base Color']);go_ghe(nt,b,toan(nt,'ADD',n,nh_(nt,toa(nt,(1.,1.,.22)),130,3)),.7,.004)
    m['mong'],b,nt=vl('mong',nham=.48);n=nh_(nt,toa(nt,(1,1,3)),30,5);nt.links.new(dai_mau(nt,n,[(.3,'#38231a'),(.7,'#6b4a36')]),b.inputs['Base Color']);go_ghe(nt,b,n,.35,.004)
    # áo nỉ đen: mũi đan nhỏ + xù
    m['ao'],b,nt=vl('ao_ni',nham=1.,nhung=.10,nhungn=.6);v=toa(nt);n=nh_(nt,v,9,4);w=nut(nt,'ShaderNodeTexWave',{'Vector':nut(nt,'ShaderNodeMapping',{0:v,'Scale':(1,1,.25)}).outputs[0],'Scale':46.,'Distortion':1.2,'Detail':1.,'Detail Scale':3.},bands_direction='X').outputs[1];w2=nh_(nt,v,340,1);nt.links.new(nhan_mau(nt,'#1c1b1f',dai_mau(nt,n,[(.3,'#a8a4a4'),(.7,'#ffffff')]),.8),b.inputs['Base Color']);go_ghe(nt,b,toan(nt,'ADD',toan(nt,'MULTIPLY',w,.0),w2),.8,.0022);b.inputs['Specular IOR Level'].default_value=.08
    m['bo'],b,nt=vl('bo_ao',mau='#19181c',nham=.92,nhung=.3);u=nut(nt,'ShaderNodeAttribute',attribute_name='vong').outputs['Fac'];go_ghe(nt,b,toan(nt,'SINE',u),.9,.006)
    m['chu'],b,nt=vl('chu_theu',mau='#d98f0c',nham=.7,nhung=.0);v=nut(nt,'ShaderNodeTexVoronoi',{'Vector':toa(nt),'Scale':46.},feature='DISTANCE_TO_EDGE').outputs[0];n=nh_(nt,toa(nt),11,6);k=nut(nt,'ShaderNodeMapRange',{0:toan(nt,'SUBTRACT',v,toan(nt,'MULTIPLY',toan(nt,'SUBTRACT',n,.52),.22)),1:-.012,2:.012}).outputs[0];nt.links.new(nhan_mau(nt,'#5a3f1c',dai_mau(nt,n,[(.3,'#c98412'),(.7,'#e6a51f')]),k,'MIX'),b.inputs['Base Color']);go_ghe(nt,b,toan(nt,'ADD',toan(nt,'MULTIPLY',k,2.),nh_(nt,toa(nt),200,2)),.5,.002)  # in lụa, hơi nứt
    m['quan'],b,nt=vl('quan_bo',nham=.88,nhung=.25);v=toa(nt);x=nh_(nt,toa(nt,(1,1,.12)),190,2);n=nh_(nt,v,5,5);n2=nh_(nt,v,170,2);cao=nut(nt,'ShaderNodeAttribute',attribute_name='nep').outputs['Fac'];c=dai_mau(nt,toan(nt,'ADD',toan(nt,'MULTIPLY',n,.55),toan(nt,'MULTIPLY',cao,.5)),[(.2,'#18202e'),(.5,'#2b384c'),(.85,'#53647a')]);c=nhan_mau(nt,c,dai_mau(nt,toan(nt,'ADD',toan(nt,'MULTIPLY',x,.6),toan(nt,'MULTIPLY',n2,.6)),[(.25,'#8f97a4'),(.8,'#ffffff')]),.75);nt.links.new(c,b.inputs['Base Color']);go_ghe(nt,b,toan(nt,'ADD',x,n2),.5,.003)
    m['lai'],b,nt=vl('lai_quan',nham=.9);v=toa(nt);n2=nh_(nt,v,150,2);nt.links.new(dai_mau(nt,n2,[(.3,'#767f8a'),(.7,'#a3a9b0')]),b.inputs['Base Color']);go_ghe(nt,b,n2,.6,.003)
    m['chi_den'],b,nt=vl('chi_den',mau='#4a464c',nham=.7);m['chi'],b,nt=vl('chi',mau='#c08a4e',nham=.8)
    m['vang'],b,nt=vl('vang',mau='#e0a32e',kim=1.,nham=.24);go_ghe(nt,b,nh_(nt,toa(nt),60,3),.12,.002)
    m['nhua'],b,nt=vl('vo_tai_nghe',kim=.75,phu=.15,phun=.3);n=nh_(nt,toa(nt),9,7);x=nh_(nt,toa(nt,(1.,1.,14.)),16,4);nt.links.new(dai_mau(nt,toan(nt,'ADD',toan(nt,'MULTIPLY',n,.7),toan(nt,'MULTIPLY',x,.3)),[(.36,'#35343a'),(.55,'#4b4a50'),(.68,'#8d857a')]),b.inputs['Base Color']);nt.links.new(dai_mau(nt,n,[(.35,'#6a6a6a'),(.7,'#b4b4b4')]),b.inputs['Roughness']);go_ghe(nt,b,x,.15,.002)
    m['mut'],b,nt=vl('dem_da',nham=.42,bong=.4);n=nh_(nt,toa(nt),16,6);v=nut(nt,'ShaderNodeTexVoronoi',{'Vector':toa(nt),'Scale':120.},feature='DISTANCE_TO_EDGE').outputs[0];nt.links.new(dai_mau(nt,n,[(.4,'#141216'),(.62,'#211d20'),(.74,'#5b4636')]),b.inputs['Base Color']);go_ghe(nt,b,toan(nt,'ADD',toan(nt,'MULTIPLY',v,3.),n),.55,.004);m['day'],b,nt=vl('day_den',mau='#151418',nham=.42)
    return m
class BeDe(NhanVat):
    GIAN=1.32   # tay ngắn đầu to: cho tay dãn tới 1,32 lần để với tới mặt
    CO_DAU,NHAC_DAU=1.02,(0,-.01,-.045)
    def __init__(s,long=1,do=True):
        super().__init__();m=s.vl=chat_lieu();J=s.J;J.update(hong=A(0,.0,.60),bung=A(0,.0,.72),nguc=A(0,.0,.88),co=A(0,.0,1.07),dau=A(0,.02,1.18))
        for e,q in(('T',1),('P',-1)):J.update({'vai'+e:A(q*.215,.0,.995),'khuyu'+e:A(q*.395,.030,.825),'cotay'+e:A(q*.505,-.045,.655),'hang'+e:A(q*.150,.0,.53),'goi'+e:A(q*.186,-.030,.32),'mat'+e:A(q*.215,.0,.10)})
        s.mac.update(miT=.50,miP=.52,mayT=.0,mayP=.12,tayT=(.410,-.150,.640),tayP=(-.410,-.150,.640),nguc=(.09,0,0),co=(-.02,0,0),dau=(-.05,.055,0),cuoi=-.12,khuyuT=(.9,.35,-.6),khuyuP=(-.9,.35,-.6),chanT=(.215,0,.10,0,.30),chanP=(-.215,0,.10,0,-.24),cotayT=(0,0,0),cotayP=(0,0,0),bantayT=.5,bantayP=.5,cam_day=0.,non=0.);s.NGON={}
        s.dau_(long);s.than_(long,do)
        if do:s.do_(long)
    def dau_(s,muc):
        m=s.vl;MAT_.clear();mat_=s.m_=[]
        for q in(1,-1):p=tren_dau(q*.200,1.545);mat_.append(Mat(p+A(-q*.012,.112,0),RM,A(q*.32,-1,.02),ben=q,mo_tren=50,mo_duoi=-40,nham=-24))
        MAT_[:]=[M.E for M in mat_];d=s.dm=DauMieng(dau_sdf,T_,A(0,-.50,-.138),c=.205,goc_ham=.40,be_ham=.21,ban_le=A(0,.02,1.42),cong=-.030,day_moi=.003);V=d.V0;n=d.nmat
        # rãnh mũi xuống miệng
        self_r=lambda P:np.exp(-(P[:,0]/.0085)**2)*ss(1.322,1.334,P[:,2])*ss(1.41,1.39,P[:,2])*(P[:,1]<-.4)
        # hốc mắt: lùi da vào quanh cầu
        C=np.tile(KEM,(len(V),1))
        def mau(P):
            C=np.tile(KEM,(len(P),1));k=np.linalg.norm((P-A(.232,-.36,1.545))*A(1.02,.50,.90),axis=1)+.020*nhieu(P,9,4)+.012*nhieu(P,24,6);C=mix(C,CAM,ss(.214,.190,k)[:,None])
            g=np.minimum(*[np.linalg.norm((P-A(q*.290,-.33,1.360))*A(1,.7,1.15),axis=1) for q in(1,-1)]);C=mix(C,HONG*.55+KEM*.45,(.30*ss(.135,.03,g))[:,None]);return C
        s.mau_mat=mau;C=mau(V);r=d.r*.5;C=mix(C,lin('#a8584e'),.9*self_r(V)[:,None]);C[:n]=mix(C[:n],lin('#8c4a44'),(np.exp(-(r/.0062)**2))[:,None]*.95);C[:n]=mix(C[:n],lin('#e0ab94'),(.20*np.exp(-((r-.02)/.018)**2))[:,None])
        # đẩy da khỏi nhãn cầu + mí
        def tranh(W):
            for M in mat_:
                q=(W-M.E)@M.R;h=np.hypot(q[:,0],q[:,1]*1.05)/M.r;tr=ss(-.3,.3,q[:,1]/M.r);k=ss(mix(.86,.93,tr),mix(.74,.82,tr),h)*(q[:,2]>-.02);W=W-M.R[:,2]*(np.maximum(0,q[:,2]+.035)*k)[:,None]
            return W
        L=s.dau=Luoi('dau',V,d.F,[m['da'],m['tui']],mau=C,mi=d.mi);L.V0=np.r_[tranh(V[:n]),V[n:]];L.me.attributes['goc'].data.foreach_set('vector',L.V0.astype('f4').ravel());L.bien=lambda p:(lambda W:np.r_[tranh(W[:n]),W[n:]])(d.bien(p['mieng'],p['cuoi'],p['ma'],p['lech']));s.gan(L,'dau')
        def dai(P):
            x,y,z=P.T;f=.016+.016*ss(-.10,.12,y)+.030*ss(1.72,1.86,z)
            mg=np.linalg.norm((P-A(0,-.44,1.35))*A(1,.8,1.15),axis=1);f=f*(1-.95*self_r(P));f=mix(f,.011,ss(.22,.10,mg)*(y<-.2));f=f*ss(-.004,.005,mui_sdf(P))
            for M in mat_:q=(P-M.E)@M.R;h=np.hypot(q[:,0],q[:,1])/M.r;b=mix(.74,.83,ss(-.3,.3,q[:,1]/M.r));f=f*np.where(q[:,2]>-.05,ss(b+.12,b+.48,h)*.60+.40*ss(b+.07,b+.13,h),1)
            return f
        # không mọc lông trên môi
        rm=np.r_[d.r*.5,np.zeros(len(L.V0)-n)]
        def dai2(P):
            from scipy.spatial import cKDTree
            if not hasattr(s,'_kd'):s._kd=cKDTree(L.V0)
            _,i=s._kd.query(P);return dai(P)*(.35*ss(.005,.008,rm[i])+.65*ss(.010,.050,rm[i]))
        def chai(P,N):
            x,y,z=P.T;D=chuan(P-A(0,-.48,1.41))+A(0,.45,-.18);D[:,2]-=.7*ss(.25,.40,np.abs(x));b=(ss(1.33,1.25,z)*(y<-.1))[:,None];D=D*(1-b)+b*np.stack([x*.8,.25+0*x,-1+0*x],1)
            for M in mat_:k=ss(1.75,1.0,np.linalg.norm(P-M.E,axis=1)/M.r)[:,None];D=mix(D,chuan(P-M.E)*A(1,.6,1),k)
            return D
        if muc:s.them_long(L,dai=dai2,day=lambda P:70000+260000*(P[:,1]<-.02),chai=chai,mau=mau,muc=muc,hat=1,lon=5200,chum=.42,nga=.93,nang=.35,cong=.20,xu=.20,bk=.00068)
        # mái: lọn dài mọc giữa hai sừng, đổ xuống trán
        if muc:
            def mai(P):x,y,z=P.T;return (.33+.16*nhieu(P,10,5)+.05*ss(-.05,-.16,y))*(1-.42*ss(.08,.24,np.abs(x-.02)))*ss(1.815,1.85,z)*ss(.30,.23,np.abs(x))*ss(.20,.08,y)
            s.them_long(L,dai=mai,day=300000,chai=lambda P,N:np.stack([P[:,0]*1.9-.45+.85*nhieu(P,7,6),-1+0*P[:,0],.42+.30*nhieu(P,9,8)],1),mau=lambda P:np.tile(KEM*1.02,(len(P),1)),muc=muc,hat=3,lon=62,chum=.86,nga=.74,nang=2.2,cong=.20,xu=.12,bk=.00085,n=10,tranh=dau_sdf)
        for x in next((q[2] for q in s.mon if q[0] is L),[]):
            G=(L.V0[x.F[x.t]]*x.b[...,None]).sum(1);yy=np.interp(G[:,2],[1.05,1.20,1.36,1.52,1.68,1.80,1.90,2.0],[-.21,-.20,-.13,-.075,-.085,-.165,-.240,-.250]);che=ss(.13,.26,G[:,1]-yy)*.8;x.ep=lambda p,che=che:None if p['non']<.12 else 1-che*min(1,p['non'])
        # nhãn cầu, mí
        for q,M,e in zip((1,-1),mat_,'TP'):
            V,F,g,t=M.cau_mat();B=Luoi('mat'+e,V,F,m['mat'],gocmat=g,vong=t);M0=M;s.gan(B,'dau');B.bien=(lambda M0,V:lambda p:ap(M0.nhin(*p['nhin']),V))(M0,V)
            a,b=M.mi(.5);F=M.F();K=len(a);W=np.r_[a,b];F2=np.r_[F,(F+K)[:,::-1]];mau_mi=mau(W);vien=np.zeros(K);vien[:M.na*3]=1;vien=np.r_[vien,vien];mau_mi=mix(mau_mi*.97,lin('#2a1410'),(vien*.85)[:,None])
            if (phap(W,F2)[M.na*8:M.na*9]*(W[M.na*8:M.na*9]-M.E)).sum()<0:F2=F2[:,::-1]
            U=Luoi('mi'+e,W,F2,m['da'],mau=mau_mi);U.V0=W;U.bien=(lambda M0,e:lambda p:np.concatenate(M0.mi(p['mi'+e],p['nghieng'],p['miduoi'],p['tron'])))(M,e);s.gan(U,'dau')
            if muc:
                vi=vien;from scipy.spatial import cKDTree;kd=cKDTree(W);h=np.tile(np.r_[np.zeros(M.na*3),np.repeat(np.linspace(0,1,M.nb-3),M.na)],2)
                s.them_long(U,dai=(lambda kd,h:lambda P:.016*ss(.01,.10,h[kd.query(P)[1]]))(kd,h),day=330000,chai=lambda P,N,q=q,M=M:chuan(P-M.E-M.R[:,2]*M.r*.9)+A(q*.25,0,0),mau=lambda P:mau(P)*.96,muc=muc,hat=5+q,lon=4000,chum=.3,nga=.93,xu=.2,cong=.2,bk=.0006,n=5)
            Vd,Fd=[],[];gd=np.arange(24)/24*2*PI
            for i,(gx,gy,rr) in enumerate(((-.20,.24,.105),(.17,-.20,.050))):Vd+=[[gx,gy]]+[[gx+rr*math.cos(t),gy+rr*math.sin(t)] for t in gd];Fd+=[[25*i,25*i+1+j,25*i+1+(j+1)%24] for j in range(24)]
            Vd=np.array(Vd)
            def dom(p,M=M,Vd=Vd):
                x=Vd[:,0]+p['nhin'][0]*.50;y=Vd[:,1]+p['nhin'][1]*.38;d=np.stack([np.sin(x)*np.cos(y),np.sin(y),np.cos(x)*np.cos(y)],1);return M.E+(d*M.r*1.013)@M.R.T
            Do=Luoi('dom'+e,dom({**s.MAC}),np.array(Fd),m['dom']);Do.bien=dom;s.gan(Do,'dau')
            def mi_mat(p,M=M,e=e,q=q):
                a,b=M.mi(p['mi'+e],p['nghieng'],p['miduoi'],p['tron']);V=[]
                for W,r,x0 in((a,.0062,.030),(b,.0028,.0)):
                    W=W.reshape(-1,M.na,3)[1]*1.;R=M.R[:,2];u=np.linspace(-1,1,M.na);k=(u if q<0 else -u);W=W+R*.0025+(M.R[:,0]*q*x0+A(0,0,x0*.35))*(ss(.80,1.,k)[:,None]);V.append(ong_cong(W,r*np.maximum(.12,(1-np.abs(u)**5))*(1+.35*ss(-.2,.9,k)),8)[0])
                return np.concatenate(V)
            Vm=mi_mat({**s.MAC});F1=ong_cong(np.linspace(A(0,0,0),A(1,0,0),M.na),.01,8)[1];K2=len(Vm)//2;Z=Luoi('vien'+e,Vm,np.r_[F1,F1+K2],m['mi_den']);Z.bien=mi_mat;s.gan(Z,'dau')
            # lông mày: mảnh cong bám trán, lông nâu dày
            u=np.linspace(-1,1,17);nen=np.array([tren_dau(q*(.195+.082*k),1.732-.014*k*k-.006*k*1.) for k in u]);V,F=ong_cong(nen+A(0,-.004,0),.0155*(1-np.abs(u)**2.4*.80),14,det=(1.,.6));tam=nen[8]
            Y=Luoi('may'+e,V,F,m['da'],mau=np.tile(NAU,(len(V),1)))
            def bien(p,V=V,tam=tam,e=e,q=q,nen=nen):
                k=p['may'+e];W=tam+(V-tam)@quay(A(0,-1,0),-q*(p['nghieng']*.42+.0)).T;W=W+A(0,0,.052)*k;C=tam+(np.repeat(nen,14,0)-tam)@quay(A(0,-1,0),-q*p['nghieng']*.42).T+A(0,0,.052)*k;C=np.r_[C,C[:1],C[-14:-13]]
                for _ in range(9):W=(lambda d:W-d)(np.stack([0*C[:,0],dd_:=.006-dau_sdf(C),0*C[:,0]],1));C=C-np.stack([0*dd_,dd_,0*dd_],1)
                return W
            Y.bien=bien;s.gan(Y,'dau')
            if muc:s.them_long(Y,dai=.024,day=420000,chai=lambda P,N,q=q:np.stack([0*P[:,0]+q*1.,0*P[:,0],.25+0*P[:,0]],1),mau=lambda P:np.tile(NAU,(len(P),1)),muc=muc,hat=9+q,lon=3000,chum=.5,nga=.95,bk=.0007,n=5)
        # mũi
        V,F=luoi_sdf(mui_sdf,(-.1,-.58,1.34),(.1,-.40,1.46),.005);N=Luoi('mui',V,F,m['mui']);N.bien=lambda p,V=V:V+A(0,-.020*p['mieng'][2],.016*p['mieng'][0]*(1-p['mieng'][2])-.010*p['mieng'][2]+.006*p['cuoi']);s.gan(N,'dau')
        # răng trên, lưỡi
        g=np.linspace(-1,1,60);R=[]
        kh=np.abs(np.sin(g*PI*3));for_=[(-.0,1.),(.012,1.),(.014,.5),(.012,.0),(-.004,.0),(-.004,1.)]
        for dy,z in for_:R.append(np.stack([.088*np.sin(g*1.15),-.420-.060*np.cos(g*1.15)-dy*1.0+0*g,1.352-.030*(1-z)*(.80+.2*kh)],1))
        V=np.concatenate(R);F=luoi_o(6,60,False);s.rang=Luoi('rang',V,F,m['rang']);s.rang.bien=lambda p,V=V:V+A(0,-.02*p['mieng'][2]+.03*p['mieng'][2],.020*p['mieng'][0]+.030*p['mieng'][2]);s.gan(s.rang,'dau')
        def luoi_(P):return gop(cau(P,(0,-.40,1.262),(.075,.125,.026)),cau(P,(0,-.30,1.25),(.07,.09,.04)),k=.03)+.010*np.exp(-(P[:,0]/.012)**2)*(P[:,2]>1.262)
        V,F=luoi_sdf(luoi_,(-.1,-.56,1.19),(.1,-.18,1.32),.007);U=s.luoi=Luoi('luoi',V,F,m['luoi']);U.bien=lambda p,V=V:ap(d.ham(p['mieng'][0]),V+A(0,.030-.03*p['mieng'][2],.045*(1-p['mieng'][0])+.028+.040*p['mieng'][0])+A(0,0,.024*max(0,p['mieng'][1]))*cl((-V[:,1:2]-.25)*4))*A(1-.3*p['mieng'][2],1,1);s.gan(U,'dau')
        # tai
        for q,e in((1,'T'),(-1,'P')):
            V,F,tr,D=tai_luoi(q);C=mix(np.tile(KEM,(len(V),1)),mix(lin('#d98682'),lin('#efb9ac'),u_(V,D)[:,None]),tr[:,None]);E=Luoi('tai'+e,V,F,m['da'],mau=C);goc,ngon=D[0],D[-1];s.keo['tai'+e]=('dau',goc,ngon,LoXo(2.3,.30));u=cl(((V-goc)@(ngon-goc))/((ngon-goc)@(ngon-goc)))
            def bien(p,V=V,goc=goc,ngon=ngon,e=e,q=q,u=u):
                W=uon(V,goc,ngon,s.lx.get('tai'+e,np.zeros(3)),u=u)+A(-.030*q,-.175,-.03)*(min(1,p['non'])*(1-.35*u))[:,None];k=p['tai']+p.get('tai'+e,0.);return goc+np.einsum('nij,nj->ni',quay(A(0,-1,0),-q*k*.8*(.45+.55*u)),W-goc) if k else W
            E.bien=bien;s.gan(E,'dau')
            if muc:
                from scipy.spatial import cKDTree;kd=cKDTree(V)
                s.them_long(E,dai=(lambda kd,tr,u:lambda P:(lambda i:mix(.030+.026*u[i],.007,tr[i]))(kd.query(P)[1]))(kd,tr,u),day=140000,chai=lambda P,N,d=chuan(ngon-goc):np.tile(d,(len(P),1)),mau=(lambda kd,tr:lambda P:mix(np.tile(KEM,(len(P),1)),mix(lin('#e29a94'),lin('#f3c6b8'),u_(P,D)[:,None]),tr[kd.query(P)[1]][:,None]))(kd,tr),muc=muc,hat=20+q,lon=2600,chum=.4,nga=.95,nang=.25,cong=.18,bk=.0008)
            V,F,u,k=sung(q);s.gan(Luoi('sung'+e,V,F,m['sung'],doc=u,khia=k),'dau')
    def than_(s,muc,do):
        m=s.vl;J=s.J;KE=lambda P:np.tile(KEM,(len(P),1))
        co=lambda P:gop(ong(P,(0,.01,1.02),(0,.0,1.24),.140,.16),cau(P,(0,-.03,1.08),(.15,.14,.08)),k=.05);V,F=luoi_sdf(co,(-.25,-.25,.9),(.25,.25,1.42),.016);L=Luoi('co',V,F,m['da'],mau=KE(V));w=ss(1.05,1.22,V[:,2]);s.gan(L,{'nguc':1-w,'dau':w})
        if muc:s.them_long(L,dai=.045,day=lambda P:190000*(P[:,2]>1.06),chai=lambda P,N:np.stack([P[:,0],P[:,1]-.3,-1.2+0*P[:,0]],1),mau=lambda P:KE(P)*.96,muc=muc,hat=30,lon=1200,chum=.6,nang=.4,bk=.0008)
        for q,e in((1,'T'),(-1,'P')):
            c,d,n,b,w,ng=ban_tay(q);V,F=luoi_sdf(tay_sdf(q),np.minimum.reduce([w,c,*[x for g in ng for x in g]])-.11,np.maximum.reduce([w,c,*[x for g in ng for x in g]])+.11,.0085);xs=[('tay2'+e,w-d*.12,w-d*.03,.05),('ban'+e,w,c+d*.02,.065)];s.NGON[e]=[]
            for i,(a,x,z) in enumerate(ng):
                xs+=[(f'n{i}a{e}',a,x,.036),(f'n{i}b{e}',x,z,.034)];truc=chuan(np.cross(d,-n)) if i<2 else chuan(np.cross(z-a,b*q*-.4+d*.2-n*.2));s.NGON[e]+=[(f'n{i}a{e}','ban'+e,a,truc,1.25 if i<2 else .5),(f'n{i}b{e}',f'n{i}a{e}',x,truc,1.35 if i<2 else .7)]
            L=Luoi('tay'+e,V,F,m['da'],mau=KE(V));s.gan(L,trong_so(V,xs,7));dau=[(z,chuan(z-x)) for a,x,z in ng]
            for i,(z,h) in enumerate(dau):
                f=lambda P,z=z,h=h:gop(cau(P,z+h*.004,(.0375,.0375,.0375)),cau(P,z+h*.020,(.028,.028,.028)),k=.02);f2=lambda P,f=f,z=z,h=h:khoet(f(P),(P-z)@h+.004,k=.008);V2,F2=luoi_sdf(f2,z-.07,z+.07,.006);s.gan(Luoi(f'mong{i}{e}',V2,F2,m['mong']),f'n{i}b{e}')
            if muc:
                Z=np.array([z for z,_ in dau]);s.them_long(L,dai=lambda P,Z=Z:.030*ss(.034,.046,np.min(np.linalg.norm(P[:,None]-Z[None],axis=2),1)),day=200000,chai=lambda P,N,d=d:np.tile(d,(len(P),1)),mau=KE,muc=muc,hat=40+q,lon=3000,chum=.5,nga=.9,bk=.0008,n=5)
            V,F=luoi_sdf(chan_sdf(q),(q*.215-.16,-.24,-.02),(q*.215+.16,.16,.32),.012);L=Luoi('co_chan'+e,V,F,m['da'],mau=KE(V));s.gan(L,'ban_chan'+e);V2,F2=luoi_sdf(mong_sdf(q),(q*.215-.15,-.32,-.02),(q*.215+.15,.08,.16),.008);s.gan(Luoi('mong_chan'+e,V2,F2,m['mong']),'ban_chan'+e)
            if muc:s.them_long(L,dai=lambda P:.060*ss(.02,.07,P[:,2])*(P[:,2]<.22),day=120000,chai=lambda P,N:np.stack([0*P[:,0],-.5+0*P[:,0],-1+0*P[:,0]],1),mau=KE,muc=muc,hat=50+q,lon=2000,chum=.6,nang=.3,bk=.001)
        f=lambda P:gop(cau(P,(0,.255,.66),(.052,.062,.060)),cau(P,(0,.30,.70),(.045,.045,.06)),k=.03);V,F=luoi_sdf(f,(-.12,.15,.55),(.12,.4,.82),.012);L=Luoi('duoi',V,F,m['da'],mau=KE(V));goc,ngon=A(0,.2,.64),A(0,.34,.78);s.keo['duoi']=('hong',goc,ngon,LoXo(3.2,.25));L.bien=lambda p,V=V:uon(V,goc,ngon,s.lx.get('duoi',np.zeros(3)));s.gan(L,'hong')
        if muc:s.them_long(L,dai=.075,day=70000,chai=lambda P,N:np.tile(A(0,.5,1),(len(P),1)),mau=KE,muc=muc,hat=60,lon=1200,chum=.6,bk=.0014)
    def do_(s,muc):
        m=s.vl;J=s.J;f=ao_sdf;V,F=luoi_sdf(f,(-.72,-.40,.48),(.72,.40,1.24),.0115);N=huong_sdf(f,V);V=V+N*nep_ao(V)[:,None]
        # bo gấu, bo tay, bo cổ thót lại
        W=trong_so(V,[('hong',(0,0,.50),(0,0,.62),.27),('bung',(0,0,.66),(0,0,.78),.27),('nguc',(0,0,.84),(0,0,1.05),.26),*[x for e,q in(('T',1),('P',-1)) for x in(('tay1'+e,J['vai'+e]+A(q*.05,0,-.04),J['khuyu'+e],.115),('tay2'+e,J['khuyu'+e],J['cotay'+e],.115))]],6);s.Wao=W;s.ao=s.gan(Luoi('ao',V,F,m['ao']),W);Va=V
        def bo(ten,D,r,xuong,vl_,ra=.018,so=60,truc=None):
            """vòng bo gân: D (M,3) vòng kín quanh, dựng thành dải dày"""
        def dai_bo(ten,tam,truc,rx,ry,cao,day,W,vl_,gan=70,phinh=.0,nt=140):
            z=chuan(np.asarray(truc,float));x=chuan(A(1,0,0)-z*z[0]) if abs(z[0])<.9 else chuan(A(0,1,0)-z*z[1]);y=np.cross(z,x);g=np.arange(nt)/nt*2*PI;h=np.linspace(0,1,14);P=[];vg=[]
            pf=[(t,day*math.sin(PI*min(1,max(0,t)))**.35) for t in h]+[(1.,-.02),(0.,-.02)]
            for t,o in pf:P.append(np.asarray(tam)+z*(t-.5)*cao+x*((rx+o+phinh*math.sin(PI*t))*np.cos(g))[:,None]+y*((ry+o+phinh*math.sin(PI*t))*np.sin(g))[:,None]);vg.append(g*gan)
            V=np.concatenate(P);F=luoi_o(len(pf),nt);F=np.r_[F,np.stack([(len(pf)-1)*nt+np.arange(nt),(len(pf)-1)*nt+(np.arange(nt)+1)%nt,(np.arange(nt)+1)%nt,np.arange(nt)],-1)]
            if (phap(V,F)[:nt*14]*(V[:nt*14]-np.asarray(tam))).sum()<0:F=F[:,::-1]
            L=Luoi(ten,V,F,vl_,vong=np.concatenate(vg));s.gan(L,W(V) if callable(W) else W);return L
        dai_bo('bo_gau',(0,-.008,.590),(0,0,1),.300,.248,.075,.020,'hong',m['bo'],64);dai_bo('bo_co',(0,-.012,1.118),(0,-.18,1),.150,.142,.050,.018,'nguc',m['bo'],50)
        for e,q in(('T',1),('P',-1)):
            u=chuan(J['cotay'+e]-J['khuyu'+e]);dai_bo('bo_tay'+e,J['cotay'+e]-u*.020,u,.068,.068,.062,.016,'tay2'+e,m['bo'],30)
        s.non_(muc);R=[(-.120,.774),(-.128,.755),(-.150,.722),(-.188,.690),(-.203,.668),(-.204,.645),(-.10,.643),(0,.643)];R=R+[(-x,z) for x,z in R[-2::-1]]
        def len_vai(x,z):k=np.where((np.abs(Va[:,0]-x)<.025)&(np.abs(Va[:,2]-z)<.025)&(Va[:,1]<0))[0];return A(x,Va[k,1].min(),z)
        for i,co in enumerate((.955,.915)):
            L,w=chi_may(f'chi_tui{i}',s.ao,[len_vai(x*co,.709+(z-.709)*(co-.01)) for x,z in R],m['chi_den'],W,r=.0019);s.gan(L,w)
        L,w=chi_may('chi_tui_tren',s.ao,[len_vai(x,.766) for x in(-.11,-.05,0,.05,.11)],m['chi_den'],W,r=.0019);s.gan(L,w)
        # chữ GOAT thêu nổi, ôm theo ngực
        ft=bpy.data.fonts.load(CHU);cu=bpy.data.curves.new('goat','FONT');cu.body='GOAT';cu.font=ft;cu.size=.150;cu.align_x='CENTER';cu.extrude=.0022;cu.bevel_depth=.0014;cu.bevel_resolution=2;o=bpy.data.objects.new('goat',cu);bpy.context.scene.collection.objects.link(o)
        md=o.modifiers.new('r','REMESH');md.mode='VOXEL';md.voxel_size=.0032;bpy.context.view_layer.update();me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();me.calc_loop_triangles();P=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',P);P=P.reshape(-1,3);T=np.zeros(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3);bpy.data.objects.remove(o)
        from scipy.spatial import cKDTree
        P=P*A(.84,1.12,1);x=P[:,0];z=P[:,1]+.803;Vt=Va[(Va[:,1]<-.05)&(np.abs(Va[:,0])<.30)];k,i=cKDTree(Vt[:,[0,2]]).query(np.c_[x,z],k=6);w=1/(k+.004);w/=w.sum(1,keepdims=True);y=(Vt[:,1][i]*w).sum(1);V=np.stack([x,y-P[:,2]-.0035,z],1);_,i=cKDTree(Va).query(V,k=5);s.gan(Luoi('chu',V,T,m['chu']),{b:w_[i].mean(1) for b,w_ in s.Wao.items()})
        if muc==2:s.them_long(s.ao,dai=.0050,day=190000,chai=lambda P,N:np.tile(A(0,0,-1),(len(P),1)),mau=lambda P:np.tile(lin('#2a272c'),(len(P),1)),muc=1,hat=70,lon=200,chum=.0,nga=.8,xu=.5,bk=.00042,n=4)
        # quần
        f=quan_sdf;V,F=luoi_sdf(f,(-.54,-.36,.04),(.54,.36,.74),.0115);N=huong_sdf(f,V);V=V+N*nep_quan(V)[:,None];N=phap(V,F);n_=-gu(V,F,N);W=trong_so(V,[('hong',(0,0,.60),(0,0,.68),.27),*[x for e,q in(('T',1),('P',-1)) for x in(('chan1'+e,J['hang'+e]+A(0,0,-.03),J['goi'+e],.17),('chan2'+e,J['goi'+e],J['mat'+e],.18))]],6);Q=s.gan(Luoi('quan',V,F,m['quan'],nep=.5+cl(n_*14,-.5,.5)),W);k=0
        # đường may: sườn ngoài (gờ + hai hàng chỉ), túi trước, đường trước giữa
        for q in(1,-1):
            suon=[(q*x,.0,z) for x,z in((.285,.60),(.345,.50),(.375,.40),(.410,.30),(.425,.21))];tui=[(q*.100,-.25,.600),(q*.130,-.26,.540),(q*.190,-.25,.500),(q*.300,-.12,.480)]
            for D,lien,r in((suon,True,.0052),(np.array(suon)+A(0,-.017,0),False,.0021),(np.array(suon)+A(0,.017,0),False,.0021),(tui,True,.0045),(np.array(tui)+A(0,0,-.013),False,.0021),(np.array(tui)+A(0,0,-.024),False,.0021)):
                L,w=chi_may(f'may_quan{k}',Q,D,m['quan'] if lien else m['chi'],W,r=r,lien=lien);s.gan(L,w);k+=1
        for e,q in(('T',1),('P',-1)):
            L=dai_bo('lai'+e,(q*.217,-.014,.140),(q*-.10,0,1),.192,.192,.092,.030,'chan2'+e,m['lai'],0,phinh=.008);L.V0=L.V0+huong_ngang(L.V0,A(q*.217,-.014,0))*(.007*np.sin(np.arctan2(L.V0[:,1],L.V0[:,0]-q*.217)*5+L.V0[:,2]*40))[:,None]
            g=np.arange(48)/48*2*PI;Vc=np.concatenate([np.c_[q*.215+r*np.cos(g),-.014+r*np.sin(g),np.full(48,z)] for r,z in((.001,.205),(.10,.200),(.196,.165))]);s.gan(Luoi('lot_ong'+e,Vc,luoi_o(3,48),m['quan'],nep=np.full(len(Vc),.05)),'chan2'+e)  # bịt ống quần
        # dây chuyền
        n=46;g=np.arange(n)/n*2*PI;v=np.c_[.158*np.sin(g)*(1+.05*np.cos(g)),-.150*np.cos(g)-.06*ss(.2,1,np.cos(g))-.012,1.158-.072*np.maximum(0,np.cos(g))**1.6-.02*np.cos(g)];kd=cKDTree(np.r_[Va]);
        for i in range(n):
            if v[i,2]<1.12:
                p=Va[(np.abs(Va[:,0]-v[i,0])<.02)&(np.abs(Va[:,2]-v[i,2])<.02)&(Va[:,1]<0)]
                if len(p):v[i,1]=min(v[i,1],p[:,1].min()-.016)
        TT=chuan(np.roll(v,-1,0)-np.roll(v,1,0));Vs,Fs=[],[];c=0;t=np.linspace(0,2*PI,17)[:-1]
        for i in range(n):
            x=TT[i];y=chuan(np.cross(x,v[i]-A(0,0,v[i,2])));z=np.cross(x,y);y,z=(y,z) if i%2 else(chuan(y*.45+z),chuan(z*.45-y));D=np.r_[v[i]+x*(.0200*np.cos(t))[:,None]+y*(.0125*np.sin(t))[:,None]];D=np.r_[D,D[:1]];a,b=ong_cong(D,.0055,8,nap=False);Vs.append(a);Fs.append(b+c);c+=len(a)
        s.gan(Luoi('day_chuyen',np.concatenate(Vs),np.concatenate(Fs),m['vang']),'nguc');p=v[0]+A(0,-.010,-.062);f=lambda P:gop(np.maximum(np.abs(P[:,1])-.008,np.hypot(P[:,0],P[:,2])-.052),np.hypot(np.hypot(P[:,0],P[:,2])-.049,P[:,1])-.0095,np.hypot(np.hypot(P[:,0],P[:,2]-.060)-.012,P[:,1])-.004,cau(P,(0,-.008,-.006),(.016,.010,.024)),*[ong(P,A(q*.009,-.009,.012),A(q*.026,-.008,.026),.006,.004) for q in(1,-1)],*[cau(P,(q*.024,-.008,.004),(.012,.006,.006)) for q in(1,-1)],k=.004)
        V,F=luoi_sdf(f,(-.07,-.03,-.07),(.07,.03,.085),.003,1);L=Luoi('mat_day',V+p,F,m['vang']);goc,ngon=p+A(0,0,.07),p+A(0,0,-.05);s.keo['mat_day']=('nguc',goc,ngon,LoXo(3.,.2));L.bien=lambda q,V=V+p:uon(V,goc,ngon,s.lx.get('mat_day',np.zeros(3)),mu=0);s.gan(L,'nguc')
        # tai nghe quàng cổ
        g=np.linspace(-.12,PI+.12,60);D=np.c_[.275*np.cos(g),-.02+.275*np.sin(g),1.130+.05*np.sin(g)];V,F=ong_cong(D,.022,16,det=(1.5,.62));s.gan(Luoi('quai',V,F,m['nhua']),'nguc');V,F=ong_cong(D[8:-8]*A(.97,1,1)+A(0,-.012,0),.024,14,det=(1.25,.7));s.gan(Luoi('quai_dem',V,F,m['mut']),'nguc')
        for q,e in((1,'T'),(-1,'P')):
            c=A(q*.262,-.150,1.070);R=xoay(.12,0,0)@xoay(0,q*(PI/2-.22),0)@np.eye(3);R=np.stack([chuan(np.cross(A(0,0,1),A(q*.93,-.34,.10))),A(0,0,1),chuan(A(q*.93,-.34,.10))],1);R[:,1]=np.cross(R[:,2],R[:,0]);t=np.arange(72)/72*2*PI
            def tien(ten,pf,vl_,nhan=0):
                V=np.concatenate([np.c_[r*np.cos(t)*.92,r*np.sin(t)*1.08,np.full(72,z)]*1.72*(1+nhan*.016*np.sin(t*23+2*np.sin(t*5))*(abs(z+.02)<.03))[:,None] for r,z in pf]);F=luoi_o(len(pf),72)
                L=Luoi(ten+e,V@R.T+c,F[:,::-1],vl_);s.gan(L,'nguc')
            tien('chup',[(.0005,.052),(.050,.052),(.064,.047),(.072,.036),(.074,.012),(.070,-.004)],m['nhua']);tien('vong',[(.040,.0515),(.041,.0560),(.047,.0560),(.049,.0515)],m['vang']);tien('nho',[(.0005,.0585),(.014,.0580),(.016,.050)],m['vang']);tien('dem',[(.066,.002),(.078,-.002),(.086,-.013),(.088,-.027),(.083,-.041),(.070,-.049),(.055,-.050),(.044,-.040)],m['mut'],1);tien('ranh',[(.0755,.001),(.0785,-.0005),(.0765,-.003)],m['nhua']);tien('vien',[(.0735,.018),(.0765,.015),(.0765,.009),(.0735,.006)],m['vang'])
        # dây tai nghe: từ chụp phải thả xuống tay, vòng một vòng rồi về tay kia
        V0,F0=ong_cong(np.c_[np.linspace(0,1,160),np.zeros((160,2))],.0085,10);L=s.day_nghe=Luoi('day_nghe',V0,F0,m['day'])
        def day_(s_,p,M):
            a=ap(M['nguc'],A(-.235,-.10,1.03)[None])[0];tp=s.diem('taT' if False else 'tayP');tt=s.diem('tayT');g=(tp+tt)/2;k=p['cam_day'];tu=ap(M['hong'],A(-.20,-.27,.60)[None])[0];D=duong([a,ap(M['nguc'],A(-.225,-.27,.93)[None])[0],mix(ap(M['nguc'],A(-.20,-.36,.80)[None])[0],tp,.35)+A(-.02,-.03,.0),tp+A(-.02,-.012,.03),tp+A(.02,-.02,-.02),g+A(-.05,-.045,-.155),g+A(.045,-.05,-.165),tt+A(-.012,-.025,-.03),tt+A(.02,-.01,.03),tt+A(.0,-.05,.055)],160)
            if k<1:Z=duong([a,a+A(-.03,-.09,-.08),mix(a,tu,.55)+A(-.03,-.10,-.02),tu+A(-.01,-.05,-.03),tu+A(.02,-.055,-.10),tu+A(.05,-.03,-.03),tu+A(.05,.03,.0)],160);D=mix(Z,D,k)
            L.o.hide_render=k<.5
            V,_=ong_cong(D,.0085,10);L.dat(V)
        s.rieng(day_)
    def non_(s,muc):
        """nón áo: non=0 xếp sau gáy, 1 trùm lên đầu (sừng xuyên ra, tai để ngoài), 1.3 kéo sụp che mắt"""
        m=s.vl;D=duong([(.150,-.150,1.105),(.235,-.03,1.150),(.225,.13,1.165),(.10,.235,1.160),(0,.255,1.155),(-.10,.235,1.160),(-.225,.13,1.165),(-.235,-.03,1.150),(-.150,-.150,1.105)],40)
        def xep(P):
            r=np.full(len(P),9.)
            for i in range(39):u=abs(i/19-1);r=np.minimum(r,ong(P,D[i],D[i+1],.040+.050*(1-u**2),.040+.050*(1-(abs((i+1)/19-1))**2)))
            f=gop(r,cau(P,(0,.265,1.02),(.185,.085,.155)),k=.09);return khoet(f,cau(P,(0,.17,1.24),(.17,.12,.10)),k=.05)
        V,F=luoi_sdf(xep,(-.36,-.27,.80),(.36,.42,1.32),.0115);N=huong_sdf(xep,V);g=np.arctan2(V[:,0],V[:,1]+.02);w=.012*np.sin(V[:,2]*62+3*np.cos(g*1.5)+3*nhieu(V,5,9))*(.5+.5*nhieu(V,4,3))-.022*np.exp(-((V[:,2]-1.165-.02*np.cos(g*2))/.012)**2)*(V[:,1]>-.1);V=V+N*w[:,None];s.non0=s.gan(Luoi('non_xep',V,F,m['ao']),'nguc')
        mep=lambda x,z:np.interp(z,[1.05,1.20,1.36,1.52,1.68,1.80,1.90,2.0],[-.21,-.20,-.13,-.075,-.085,-.165,-.240,-.250])
        def trum(P):
            f=gop(cau(P,(0,.02,1.575),(.440,.44,.390)),cau(P,(0,.06,1.38),(.40,.36,.25)),cau(P,(0,.28,1.80),(.20,.20,.18)),k=.12);f=gop(f,ong(P,(0,.0,1.12),(0,.0,1.25),.24,.30),k=.10);return f
        def vo(P):v=np.abs(trum(P)-.066)-.019;e=mep(P[:,0],P[:,2])-P[:,1];v=gop(v,np.hypot(trum(P)-.070,e)-.040,k=.020);return np.maximum(np.maximum(v,e-.02),1.09-P[:,2])
        V,F=luoi_sdf(vo,(-.58,-.50,1.05),(.58,.58,2.12),.014,1);N=huong_sdf(trum,V);w=.016*np.sin(V[:,2]*30+4*nhieu(V,3.5,5)+2*V[:,1])*ss(1.62,1.25,V[:,2])*ss(-.1,.1,V[:,1]-mep(V[:,0],V[:,2]))+.012*nhieu(V,5,7);V=V+N*w[:,None];w=ss(1.12,1.34,V[:,2]);L=s.non1=Luoi('non_trum',V,F,m['ao'],vong=V[:,2]*0)
        def bien(p,V=V):
            k=p['non'];g=(1-min(1,k))*1.75;W=V+A(0,-.10,-.06)*(max(0,k-1)/.3*ss(1.5,1.9,V[:,2]))[:,None]
            if g>0:q=A(0,.12,1.17);W=q+np.einsum('nij,nj->ni',quay(A(1,0,0),-g*ss(1.10,1.40,V[:,2])),W-q)*mix(A(.62,.7,.55),A(1,1,1),min(1,k))
            return W
        L.bien=bien;s.gan(L,{'nguc':1-w,'dau':w})
        def an(s_,p,M):t=p['non']>.12;s_.non0.o.hide_render=t;s_.non1.o.hide_render=not t
        s.rieng(an);s.mep=mep
    def diem(s,ten):
        """điểm gắn đồ: 'tayT','tayP' (lòng bàn tay), 'lung','dau'"""
        if ten in('tayT','tayP'):e=ten[-1];c,d,n,b,w,ng=ban_tay(1 if e=='T' else -1);return ap(s.M['ban'+e],(c+d*.045-n*.040)[None])[0]
        return ap(s.M['nguc' if ten=='lung' else 'dau'],{'lung':A(0,.24,.95),'dau':A(0,0,1.93)}[ten][None])[0]
def u_(V,D):return cl(np.linalg.norm(V-D[0],axis=1)/np.linalg.norm(D[-1]-D[0]))
def gu(V,F,N):
    """độ lõm lồi của vải (dương là lõm): để nếp sáng ở gờ, sậm ở khe"""
    c=np.zeros(len(V));S=np.zeros_like(V)
    for i,j in((0,1),(1,2),(2,0),(1,0),(2,1),(0,2)):
        for k in range(3):S[:,k]+=np.bincount(F[:,i],V[F[:,j],k],len(V))
        c+=np.bincount(F[:,i],None,len(V))
    h=((S/np.maximum(c,1)[:,None]-V)*N).sum(1)
    for _ in range(12):
        s=np.zeros(len(V))
        for i,j in((0,1),(1,2),(2,0),(1,0),(2,1),(0,2)):s+=np.bincount(F[:,i],h[F[:,j]],len(V))
        h=s/np.maximum(c,1)
    return h/max(np.abs(h).std(),1e-9)*.012
def huong_ngang(V,c):q=V-c;q=q*A(1,1,0);return chuan(q)
def dung(long=1,do=True):return BeDe(long,do)

# ---------- nét mặt: d.dat(k,**{**NET['so'],...}). Trộn hai nét bằng tron_net(a,b,t)
NET=dict(
 tinh_bo=dict(),
 nghi_ngo=dict(miT=.30,miP=.64,miduoi=.35,nhin=(.75,.05),mayT=.75,mayP=-.55,nghieng=-.15,mieng=(0,-.25,.10),lech=1.,cuoi=-.15,dau=(-.02,.16,-.12)),
 bat_ngo=dict(miT=0,miP=0,tron=.85,mayT=1.1,mayP=1.1,nghieng=.15,mieng=(.42,-.35,.45),cuoi=0,tai=.55,dau=(-.14,0,0)),
 so_giau=dict(miT=.04,miP=.04,tron=.45,nhin=(-.85,.0),mayT=.55,mayP=.55,nghieng=.85,mieng=(.10,.55,0),cuoi=-.55,tai=-.30,dau=(.03,-.05,.16)),
 que=dict(miT=.42,miP=.42,miduoi=.45,nhin=(.8,-.55),mayT=.35,mayP=.35,nghieng=.75,mieng=(0,-.35,.0),cuoi=.35,lech=-.8,ma=.5,tai=-.35,dau=(.14,-.12,.18)),
 khoai=dict(miT=1.,miP=1.,miduoi=.8,mayT=.7,mayP=.7,nghieng=.10,mieng=(.62,.75,0),cuoi=.95,ma=.7,tai=.35,dau=(-.16,.10,0)),
 buon=dict(miT=.46,miP=.46,nhin=(.0,-.55),mayT=.30,mayP=.30,nghieng=1.05,mieng=(0,-.10,.05),cuoi=-1.,tai=-.45,dau=(.16,.10,0)),
 quyet_tam=dict(miT=.24,miP=.24,miduoi=.45,nhin=(0,.10),mayT=-.75,mayP=-.75,nghieng=-.75,mieng=(0,.15,0),cuoi=.12,tai=.15,dau=(.10,0,0)),
 quyet=dict(miT=.20,miP=.20,miduoi=.10,nhin=(.55,-.05),mayT=-1.0,mayP=-1.0,nghieng=-1.15,mieng=(0,-.1,0),cuoi=-.45,tai=-.05,dau=(.10,0,.10)),
 cuoi_het=dict(miT=.42,miP=.46,miduoi=1.,nhin=(.45,-.20),mayT=.55,mayP=.75,nghieng=.10,mieng=(.92,.85,0),cuoi=1.5,ma=1.,tai=.55,dau=(-.20,.10,0)),
 dang_song=dict(miT=.16,miP=.20,miduoi=.45,tron=.0,nhin=(0,.05),mayT=-.25,mayP=.40,nghieng=-.45,mieng=(.13,.60,0),cuoi=.75,ma=.35,tai=.45,dau=(-.06,.06,0)),
 ngap=dict(miT=1.,miP=1.,mayT=.75,mayP=.75,nghieng=.45,mieng=(.92,-.25,.22),cuoi=-.1,tai=-.30,dau=(-.26,.08,0)))
def tron_net(a,b,t):
    r={}
    for k in {**a,**b}:
        x,y=a.get(k,_NGHI.get(k)),b.get(k,_NGHI.get(k));r[k]=tuple(mix(np.asarray(x,float),np.asarray(y,float),t)) if isinstance(x,tuple) else mix(x,y,t)
    return r
_NGHI={**NhanVat.MAC,'miT':.5,'miP':.52,'mayT':0.,'mayP':.12,'cuoi':-.12,'dau':(-.05,.055,0)}
# ---------- tư thế thân (ghép với NET). Đồ cầm nằm đúng chỗ ghi trong CHOI, MAM
CHOI_NGAP=((-.60,-.20,.02),(-.385,-.13,1.02))
CHOI_DUNG=((.62,-.16,.02),(.475,-.115,1.02))
CHOI_QUET=((-.42,-.62,.02),(.09,-.40,1.10))
CHOI=((-.30,-.46,.02),(-.13,-.44,1.13))   # chân chổi, đầu cán lúc chống
TU_THE=dict(
 nghi=dict(),
 chong_choi=dict(non=1.,cam_day=0,namT=(-.142,-.442,1.075),namP=(-.165,-.443,.93),bantayT=.8,bantayP=.8,nguc=(.20,.05,0),bung=(.05,0,0),hong=(0,.05,0),dich_hong=(-.02,.03,-.02),chanP=(-.20,.02,.10,0,-.15),chanT=(.26,.05,.10,0,.45)),
 quet=dict(non=1.,cam_day=0,namT=(.05,-.42,.98),namP=(-.12,-.44,.70),bantayT=.8,bantayP=.8,nguc=(.26,0,-.15),hong=(.06,0,-.1),chanT=(.24,-.14,.10,0,.3),chanP=(-.22,.12,.10,0,-.3)),
 dung_mam=dict(cam_day=0,dich_hong=(0,.03,-.10),hong=(.10,0,.55),nguc=(.12,-.10,-.35),tayT=(.62,-.12,1.02),tayP=(-.58,.10,.86),khuyuT=(.2,.6,-.7),khuyuP=(-.2,.6,-.7),bantayT=.05,bantayP=.05,chanT=(.185,-.10,.125,0,.9),chanP=(-.165,.09,.125,0,.2)),
 ngap_choi=dict(non=1.,tayP=(-.46,-.40,.78),khuyuP=(-1.,.15,.55),cotayP=(.5,0,0),bantayP=.35,tayT=('dau',(.15,-.62,1.255)),khuyuT=(.9,-.2,-.7),bantayT=.85,hong=(0,-.05,.05),bung=(0,-.05,0),nguc=(-.02,-.06,.06),dich_hong=(.03,0,-.01),chanT=(.24,-.06,.10,0,.45),chanP=(-.19,.03,.10,0,-.2)),
 do_mam=dict(non=1.,tayP=(-.70,-.24,1.36),khuyuP=(-.8,.5,-.6),cotayP=(-.9,0,0),bantayP=.15,namT=(.505,-.125,.80),khuyuT=(.9,.6,.0),bantayT=.85,hong=(0,.07,.0),nguc=(.02,-.08,-.12),dich_hong=(.05,0,-.01),chanT=(.25,.03,.10,0,.55),chanP=(-.20,-.08,.10,0,-.10)),
 keo_non=dict(non=1.,tayT=('dau',(.56,-.14,1.88)),khuyuT=(.9,-.3,-.6),bantayT=.9,nguc=(.14,0,-.10)),
 ngoi_mam=dict(dich_hong=(-.02,.12,-.135),hong=(.50,.05,.15),bung=(.22,0,0),nguc=(.34,.08,-.15),co=(-.30,0,0),namT=(.10,-.47,.10),khuyuT=(.9,-.1,.2),bantayT=.5,tayP=('nguc',(-.74,.18,1.10)),khuyuP=(-.3,.6,-.7),bantayP=.2,chanT=(.27,.06,.125,0,.6),chanP=(-.25,-.13,.125,0,-.35)),
 chong_tay=dict(cam_day=0,goc=(0,0,.10,0),lan=(-.15,-1.40,.0),namP=(-.47,-.06,.035),khuyuP=(-.5,.6,.2),co=(0,.30,0),dau=(-.05,.40,0),tayT=('nguc',(.62,-.18,1.12)),khuyuT=(.6,.4,-.6),bantayT=.0,bantayP=.0,chanT=('hong',(.52,-.20,.30),.2,.5),chanP=('hong',(-.02,-.42,.16),-.4,-.1),goiT=(.6,-1,.2),goiP=(-.3,-1,.3),bung=(.15,0,.15)))

# ---------- chuyển động mẫu: hàm(t giây)->thông số. d.dien(lambda k:di_bo(k/24),0,99)
def di_bo(t,T=1.15,dai=.17,cao=.085):
    """đi tại chỗ, nhún kiểu lười: muốn đi tới thì dời goc y = -4*dai/T*t"""
    a=2*PI*t/T;r=dict(NET['tinh_bo']);S,C=math.sin(a),math.cos(a)
    def chan(f,sg):
        f=f%1
        if f<.5:y=mix(-dai,dai,f*2);z=0;g=-.30*float(ss(.10,.0,f))+.35*float(ss(.40,.5,f))
        else:u=(f-.5)*2;y=mix(dai,-dai,float(ss(0,1,u)));z=cao*math.sin(PI*u)**1.1;g=mix(.55,-.30,float(ss(.1,.95,u)))
        return (sg*.175,y,.10+z+.05*max(0,g),g,sg*.16)
    f=t/T;b=math.cos(2*a+.5)
    r.update(chanT=chan(f,1),chanP=chan(f+.5,-1),dich_hong=(.022*math.sin(a+.4),0,-.022-.018*b),hong=(.05,.05*S,.10*C),bung=(.02,-.03*S,-.05*C),nguc=(.10+.025*math.cos(2*a),-.04*S,-.13*C),co=(.05*math.cos(2*a-.9),0,.04*C),dau=(-.06-.05*math.cos(2*a-1.3),.05+.05*S,.05*C),tayT=('nguc',(.40,-.02-.20*C,.62+.05*C*C)),tayP=('nguc',(-.40,-.02+.20*C,.62+.05*C*C)),bantayT=.55,bantayP=.55,khuyuT=(.7,.7,-.3),khuyuP=(-.7,.7,-.3),nen=.012*b,cam_day=0);return r
def dung_khong(t,T=4.):
    """đứng thở, cuộn dây tai nghe, liếc một cái, chớp mắt. Lặp khít sau T giây"""
    a=2*PI*t/T;h=math.sin(2*a);c=4*a;r=dict(NET['tinh_bo']);u=(t/T)%1;chop=float(np.exp(-((u-.22)/.012)**2)+np.exp(-((u-.70)/.012)**2));li=float(ss(.36,.40,u)*ss(.62,.58,u))
    r.update(nguc=(.09+.018*h,.015*math.sin(a),0),dau=(-.05-.02*h+.03*li,.055+.03*math.sin(a),.10*li),dich_hong=(.018*math.sin(a),0,-.006-.004*h),hong=(0,.03*math.sin(a),0),nen=.006*h,tayT=(.165+.022*math.cos(c),-.375,.700+.030*math.sin(c)),tayP=(-.175,-.375,.680+.006*h),bantayT=.5+.15*math.sin(c),miT=.5+.5*min(1,chop),miP=.52+.48*min(1,chop),nhin=(.75*li,-.10*li),mayP=.12+.35*li);return r
def quet_san(t,T=1.3):
    """quét qua quét lại, trùm nón, người đung đưa. Trả thêm chổi: r['choi']=(chân chổi, đầu cán), nhớ lấy ra trước khi dat"""
    a=2*PI*t/T;S,C=math.sin(a),math.cos(a);r={**TU_THE['quet'],**NET['tinh_bo']};k=(-.42+.20*S,-.62-.05*C,.02+.05*max(0,-C)**2);d=(.09-.05*S,-.40,1.10);p=lambda u:tuple(mix(np.array(k),np.array(d),u))
    r.update(namT=p(.90),namP=p(.60),nguc=(.24,.03*S,-.15-.16*S),hong=(.06,.02*S,-.10-.08*S),dau=(-.02,.05,.10*S),dich_hong=(.02*S,0,-.02-.012*math.cos(2*a)),choi=(k,d));return r
MAC47=dict(cam_day=0.,tayT=None,tayP=None,gio=(0,0,0))   # nền chung cho cảnh phim: thả dây, tay tự do
