# Đồ đạc trong nhà và đồ nghề của đội
from do import *
import do
DO,VANG,NGOC,CHAT,HONG='#D7263D','#F0A81C','#2F8F88','#4B1028','#F2A9AC'
KEM='#F6EDE4'; GO='#9A5B34'; GOD='#6B3A22'
def inox(n=.22): return vl('#C9CBCD',n,1,van=.03)
def xo(mau,khan=True,nuoc=True,goc=-1.2,quai=1,hat=0,bot=True):
    n=vl(mau,.32,phu=.25,min=.12,van=.03)
    tien((0,0,0),[(0,.012),(.098,.012),(.104,0),(.110,.004),(.116,.03),(.121,.032),(.134,.135),(.138,.137),(.139,.147),(.1355,.149),(.1475,.262),(.156,.264),(.160,.268),(.160,.283),(.156,.288),(.150,.288),(.146,.284),(.143,.262),(.107,.018),(0,.018)],n,n=96,goc=60)
    if nuoc: tien((0,0,0),[(0,.215),(.137,.215),(.137,.2)],vl('#DFF0EE' if not bot else '#E9F4F2',.05,phu=.6,van=0),n=64)
    if bot and nuoc:
        R=random.Random(hat+5); w=vl('#FFFFFF',.25,phu=.5,min=.3,van=0)
        for _ in range(210):
            a=R.random()*6.28; q=.128*R.random()**.5; s=R.choice((.005,.008,.011,.016))*R.uniform(.8,1.2); cau((q*math.cos(a),q*math.sin(a),.214+s*.35+.022*(1-(q/.128)**2)*R.random()),s,w,n=3)
    th=vl('#B9BCBE',.3,1)      # quai
    for s in(1,-1): tru((0,s*.151,.255),.012,.012,n,xoay=(math.pi/2,0,0),bo=.003,n=24)
    A=1.1 if quai else 1.62; P=[]
    for i in range(33):
        t=i/32*math.pi; y=.162*math.cos(t); k=.175*math.sin(t); P.append((k*math.sin(A),y,.255+k*math.cos(A)))
    ong(P,.0028,th); ong(P[13:20],.0105,n,n=8)
    if khan: khanvat(mau,goc)
def khanvat(mau,goc=-1.2,w=.21,R=.158,top=.291,L=.36,hat=0):
    v=vl(mau,.95,nhung=.6,van=.1)
    def f(u,q):
        s=(q-.34)*L; a=goc+(u-.5)*w/R*(1+.18*max(0,s)/L); g=.0045*math.sin(u*17+1+hat)*min(1,abs(s)/.06)+.006*math.sin(u*7.3+hat*2)*max(0,s)/.2
        if abs(s)<.022: t=(s/.022+1)/2*math.pi; r=R-.008-.0125*math.cos(t); z=top+.011*math.sin(t)-.004
        elif s<0: r=R-.0205-abs(g)-(-s-.022)*.09; z=top-.004+(s+.022)
        else: r=R+.0045+abs(g)*1.5; z=top-.004-(s-.022)*(1+.05*math.sin(u*5+hat))
        return (r*math.cos(a),r*math.sin(a),z)
    return vai(w,L,v,f,46,70,day=.0045)
def khangap(mau,w=.26,h=.17,lop=4):    # khăn gấp xếp chồng
    for i in range(lop):
        v=vl(mau[i%len(mau)],.95,nhung=.6,van=.1); g=.026
        P=[]; 
        def f(u,q,i=i):
            y=(u-.5)*w; s=q*2.0
            if s<.93: x=-h/2+h*(s/.93); z=.004
            elif s<1.07: t=(s-.93)/.14*math.pi; x=h/2+.011*math.sin(t); z=.004+.009*(1-math.cos(t))
            else: x=h/2-h*((s-1.07)/.93); z=.022
            return (x+.002*math.sin(y*30+i),y+.003*math.sin(x*25+i*2),i*g+z+.0015*math.sin(y*22+i)+.0015*math.sin(x*31))
        vai(w,h*2,v,f,40,80,day=.006)
def binhxit(mau,nhan='#FFFFFF'):
    t=vl('#F7F3EE',.3,phu=.3,min=.2,van=.02); n=vl(mau,.35,phu=.2,van=.02)
    tien((0,0,0),[(0,0),(.036,0),(.04,.005),(.04,.115),(.037,.135),(.022,.16),(.014,.17),(.014,.18),(0,.18)],t)
    tien((0,0,0),[(.0405,.03),(.0408,.031),(.0408,.1),(.0405,.101)],n); tru((0,0,.176),.018,.022,n,bo=.003); hop((-.045,-.012,.198),(.028,.012,.228),n,bo=.008); ong([(-.018,0,.2),(-.03,0,.185),(-.026,0,.165),(-.032,0,.15)],.005,n,cong=True); tru((-.052,0,.213),.007,.016,vl('#F7F3EE',.4),xoay=(0,math.pi/2,0),bo=.002)
def banchai(mau,go=True):      # bàn chải cán ngắn, lông trắng
    n=vl(mau,.35,phu=.2,van=.02); hop((-.075,-.024,.022),(.075,.024,.042),n,bo=.009); 
    ong([(-.05,0,.04),(-.03,0,.072),(.03,0,.072),(.05,0,.04)],.009,n,cong=True); l=vl('#F3ECE2',.8); R=random.Random(3); D=[]
    for i in range(17):
        for j in range(6): x=-.068+i*.0085; y=-.018+j*.0072; D.append([(x,y,.023),(x+R.uniform(-.004,.004)+x*.05,y+R.uniform(-.003,.003)+y*.12,0)])
    ong(D,.0022,l,n=2)
def lauha(mau,cao=1.25):       # cây lau nhà
    n=vl(mau,.35,phu=.2,van=.02); tru((0,0,.05),.0115,cao,vl('#E9E4DE',.35),bo=.002,n=20); tru((0,0,cao-.1),.0145,.16,n,bo=.004,n=20); hop((-.17,-.05,.02),(.17,.05,.036),n,bo=.007); hop((-.185,-.06,0),(.185,.06,.022),vl('#F4F0EA',.95,nhung=.5),bo=.009)
    cau((0,0,.05),.02,n)
def choi(mau):                 # chổi đót
    tru((0,0,.34),.013,.75,vl('#C99A5B',.5),bo=.002,n=16); R=random.Random(5); D=[]
    for i in range(150):
        a=R.uniform(-1,1); b=R.uniform(-1,1); D.append([(a*.014,b*.012,.42),(a*.05,b*.02,.25),(a*.13+R.uniform(-.01,.01),b*.03,R.uniform(0,.03))])
    ong(D,.0024,vl('#C8A25E',.8),n=1,cong=True); 
    for z in(.36,.33,.3): vanh((0,0,z),.022+(.42-z)*.18,.004,vl(mau,.6))
def ghenhua(mau=DO,cao=.42):       # ghế nhựa đẩu
    n=vl(mau,.34,phu=.25,min=.08,van=.03); w=.15; 
    hop((-w,-w,cao-.028),(w,w,cao),n,bo=.013,doan=4); hop((-w-.004,-w-.004,cao-.055),(w+.004,w+.004,cao-.03),n,bo=.006)
    vanh((0,0,cao+.0005),.05,.0035,n); 
    for x in(-1,1):
        for y in(-1,1):
            bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
            for v in bm.verts: k=v.co.z<0; v.co=(x*(w+(.035 if k else -.004))+v.co.x*(.04 if k else .055)*1-x*.022,y*(w+(.035 if k else -.004))+v.co.y*(.04 if k else .055)-y*.022,0 if k else cao-.04)
            do._them(do._me(bm),n,bo=.007)
    for z in(.13,):
        s=w+.018
        for a,b in(((-s,-s),(s,-s)),((-s,s),(s,s)),((-s,-s),(-s,s)),((s,-s),(s,s))): hop((min(a[0],b[0])-.006,min(a[1],b[1])-.006,z),(max(a[0],b[0])+.006,max(a[1],b[1])+.006,z+.028),n,bo=.004)
def cayquat():      # cây quất chậu sứ
    tien((0,0,0),[(0,0),(.15,0),(.16,.01),(.20,.14),(.235,.29),(.25,.30),(.25,.335),(.235,.34),(.222,.335),(.215,.30),(0,.30)],vl(CHAT,.18,phu=.6,van=.04)); tru((0,0,.29),.212,.012,vl('#4A3325',.95),bo=0)
    ong([(0,0,.3),(.015,.01,.5),(-.01,0,.75)],.018,vl('#6B4A32',.8),cong=True); D=[(0,0,.72,.27),(0,0,.95,.22),(0,0,1.14,.14),(.09,.05,.62,.24),(-.1,-.02,.64,.24)]
    la(D,vl('#3E7A46',.45,van=.2,phu=.15),1500,.085,.034,3); la(D,vl('#5C9A4E',.45,van=.2),500,.07,.03,9); R=random.Random(2); q=vl('#F2811D',.35,phu=.3,min=.2,van=.05)
    for i in range(58):
        x,y,z,r=R.choice(D); v=Vector((R.gauss(0,1),R.gauss(0,1)-.5,R.gauss(0,.8))).normalized()*r*1.02; cau((x+v.x,y+v.y,z+v.z),R.uniform(.02,.027),q,co=(1,1,.92),n=2)
    ong([(.225*math.cos(t/20*6.283),.225*math.sin(t/20*6.283),.25+.004*math.sin(t*2)) for t in range(20)],.012,vl(DO,.4),kin=True)
def chaucuc(mau='#F5B921',hat=1,co=1):     # chậu cúc tròn ngày Tết
    tien((0,0,0),[(0,0),(.13,0),(.17,.19),(.185,.2),(.185,.225),(.17,.225),(.16,.2),(0,.2)],vl('#C4553F',.75,van=.1),co=co); D=[(0,0,.36*co,.21*co)]; la(D,vl('#4C7F42',.6,van=.2),700,.06*co,.03*co,hat); R=random.Random(hat); q=vl(mau,.7,van=.12,nhung=.3)
    for i in range(95):
        v=Vector((R.gauss(0,1),R.gauss(0,1),abs(R.gauss(0,1)))).normalized(); p=v*.225*co; cau((p.x,p.y,.37*co+p.z*.85),R.uniform(.026,.034)*co,q,co=(1,1,.75),n=2)
def cayla(hat=1,mau='#3F7F55',chau='#EFE4D8',cao=.5,dai=.16):
    tien((0,0,0),[(0,0),(.09,0),(.12,.16),(.128,.165),(.128,.18),(.115,.18),(.11,.15),(0,.15)],vl(chau,.5,van=.06)); R=random.Random(hat); la([(0,0,.16+cao*.5,cao*.42)],vl(mau,.42,van=.2,phu=.2),130,dai,dai*.42,hat,ru=.5); ong([[(0,0,.14),(R.uniform(-.05,.05),R.uniform(-.05,.05),.16+cao*.4),(R.uniform(-.14,.14),R.uniform(-.14,.14),.16+cao*.75)] for _ in range(9)],.004,vl('#5B7A45',.6),cong=True)
def quat():         # quạt đứng
    n=vl('#F4F0EA',.3,phu=.3,van=.02); c=vl(NGOC,.3,phu=.3,van=.02); tien((0,0,0),[(0,0),(.17,0),(.175,.012),(.165,.03),(.05,.05),(.03,.07),(0,.07)],c); tru((0,0,.05),.014,.95,inox(),bo=0,n=20); hop((-.045,-.04,.9),(.045,.03,1.02),n,bo=.018); tru((0,.05,1.14),.055,.13,c,xoay=(math.pi/2,0,0),bo=.02); tru((0,0,1.0),.02,.1,n,bo=.004)
    z=1.14; y=-.07; k=vl('#E8E6E2',.35,.3); D=[]
    for s in(0,1):
        for i in range(44): t=i/44*math.tau; D.append([(.035*math.cos(t),y+(-.055 if s else .045),z+.035*math.sin(t)),(.15*math.cos(t),y+(-.05 if s else .04),z+.15*math.sin(t)),(.215*math.cos(t),y+(-.012 if s else .01),z+.215*math.sin(t))])
    ong(D,.0016,k,cong=True,n=2); vanh((0,y,z),.217,.007,c,xoay=(math.pi/2,0,0)); tru((0,y-.055,z),.036,.012,c,xoay=(math.pi/2,0,0),bo=.004)
    b=vl('#7FBDB6',.2,trong=.3,phu=.5,van=0)
    for q in range(3):
        a0=q*math.tau/3; vai(.1,.1,b,lambda u,v:((.03+.165*v)*math.cos(a0+(u-.5)*1.25*(.5+.5*math.sin(v*2.6))),y+.022*(u-.5)*2*.7,z+(.03+.165*v)*math.sin(a0+(u-.5)*1.25*(.5+.5*math.sin(v*2.6)))),12,12,day=.002)
def sofa(w=1.62):
    v=vl('#E9B9AE',.9,nhung=.5,van=.08); g=vl(GO,.45,van=.12,phu=.2); hop((0,0,.13),(w,.78,.2),g,bo=.012)
    for x in(.06,w-.06):
        for y in(.07,.71): tru((x,y,0),.022,.14,g,r2=.028,bo=.003,n=20)
    for i in range(2): goi((w*(.25+.5*i),.36,.29),w/2-.02,.72,.2,v,hat=i)
    for i in range(2): goi((w*(.25+.5*i),.66,.56),w/2-.03,.46,.19,v,xoay=(1.33,0,0),hat=i+4)
    for x in(-.02,w-.06): hop((x,-.012,.118),(x+.08,.792,.5),g,bo=.016)
    goi((.3,.46,.55),.42,.4,.15,vl(NGOC,.9,nhung=.5,van=.1),xoay=(1.15,.12,.1),hat=8); goi((w-.34,.46,.55),.42,.4,.15,vl('#fff',.9,anh='chan',co=.5,nhung=.3),xoay=(1.15,-.1,-.08),hat=9)
def bantra():
    g=vl(GO,.35,van=.15,phu=.35); hop((-.42,-.24,.32),(.42,.24,.352),g,bo=.012,doan=4); hop((-.36,-.19,.14),(.36,.19,.16),g,bo=.006)
    for x in(-1,1):
        for y in(-1,1): tru((x*.36,y*.18,0),.016,.33,g,r2=.022,bo=.002,n=20)
    s=vl('#FBF8F3',.12,phu=.8,van=.01); k=vl(DO,.2,phu=.5); tien((0,.02,.352),[(0,0),(.17,0),(.19,.012),(.185,.014),(.165,.006),(0,.006)],vl(CHAT,.2,phu=.5))
    tien((-.03,.05,.358),[(0,0),(.04,0),(.062,.03),(.06,.06),(.04,.082),(.036,.084),(.012,.092),(.008,.1),(.011,.108),(0,.113)],s); ong([(.028,.05,.395),(.055,.05,.41),(.075,.05,.44)],.008,s,cong=True); ong([(-.085,.05,.43),(-.125,.05,.425),(-.12,.05,.39),(-.085,.05,.385)],.0055,s,cong=True)
    for x,y in((.09,-.03),(.03,-.07),(-.06,-.06),(.11,.06)): tien((x,y,.358),[(0,0),(.014,0),(.025,.03),(.0235,.03),(.013,.004),(0,.004)],s); vanh((x,y,.385),.0245,.0013,k)
    tien((-.29,-.02,.352),[(0,0),(.05,0),(.095,.045),(.091,.046),(.048,.006),(0,.006)],vl(NGOC,.2,phu=.6)); q=vl('#F2811D',.4,phu=.2,min=.1); 
    for x,y,z in((-.32,0,.39),(-.26,0,.39),(-.29,-.05,.39),(-.29,.03,.392),(-.29,-.01,.435)): cau((x,y,z),.033,q,co=(1,1,.88))
def tuti(w=1.2):
    g=vl(GO,.4,van=.15,phu=.25); hop((0,0,.1),(w,.36,.46),g,bo=.012); 
    for i in range(3): hop((.02+i*(w-.02)/3,-.012,.13),(i*(w-.02)/3+(w-.02)/3,.01,.43),vl('#C98A5C',.4,van=.12,phu=.2),bo=.006); tru((.02+(i+.5)*(w-.02)/3,-.02,.28),.012,.016,vl('#D8B25A',.25,1),xoay=(math.pi/2,0,0),bo=.003,n=20)
    for x in(.08,w-.08): hop((x-.02,.05,0),(x+.02,.31,.1),g,bo=.004)
def giuong(L=2.0,W=1.45):         # đầu giường ở x=L
    g=vl(GO,.4,van=.15,phu=.25); hop((0,0,.16),(L,W,.27),g,bo=.012); hop((L-.05,-.02,0),(L+.02,W+.02,.92),g,bo=.02,doan=4)
    for x in(.06,):
        for y in(.06,W-.06): hop((x-.03,y-.03,0),(x+.03,y+.03,.17),g,bo=.006)
    goi((L/2-.02,W/2,.38),L-.06,W-.03,.24,vl('#FBF6F0',.9,nhung=.3)); 
    for i in range(2): goi((L-.27,W*(.27+.46*i),.56),.4,.6,.17,vl('#FBF6F0',.9,nhung=.3),xoay=(0,-.28,0),hat=i)
    goi((L-.52,W*.5,.6),.3,.46,.15,vl(DO,.9,nhung=.5),xoay=(0,-.55,0),hat=5)
    c=vl('#fff',.92,anh='chan',co=1,uv=True,nhung=.35,van=.05)
    def f(u,v):      # chăn phủ, thả xuống hai bên
        x=-.03+u*1.28; s=(v-.5)*(W+.74); e=W/2+.02; t=max(0,abs(s)-e+.05); y=W/2+math.copysign(min_(abs(s),e+.012*math.sin(u*19)*min(1,t*5)),s); z=.515-.012*(2*v-1)**2+.007*math.sin(u*13+v*5)+.006*math.sin(v*21+u*3); z-= t if t>0 else 0
        if x<.0: z-=.0
        return (x,y,z-(max(0,.03-u)*6*.1))
    vai(1.28,W+.74,c,f,80,100,day=.028); 
    def f2(u,v): x=1.12+u*.26; s=(v-.5)*(W+.6); e=W/2+.035; t=max(0,abs(s)-e+.05); return (x,W/2+math.copysign(min_(abs(s),e),s),.545+.012*math.sin(u*3.14)+.004*math.sin(v*23)-t)
    vai(.26,W+.6,vl('#FBF6F0',.92,nhung=.3),f2,14,80,day=.03)
def xedap():          # xe đạp có giỏ
    s=vl(DO,.25,phu=.6,van=.02); d=vl('#2B2023',.7); x1=inox(.2); R=.31
    for x in(0,1.0):
        vanh((x,0,R),R,.016,d,xoay=(math.pi/2,0,0)); vanh((x,0,R),R-.022,.008,x1,xoay=(math.pi/2,0,0)); tru((x,0,R),.02,.08,x1,xoay=(math.pi/2,0,0),bo=.004,n=20); ong([[(x,0,R),(x+(R-.02)*math.cos(i*math.tau/28),0,R+(R-.02)*math.sin(i*math.tau/28))] for i in range(28)],.0012,x1,n=1)
        P=[(x+(R+.032)*math.cos(t),0,R+(R+.032)*math.sin(t)) for t in [(.05 if x else .3)*math.pi+i/20*(.62*math.pi) for i in range(21)]]; ong(P,.013,s)
    ong([(0,.03,R),(.42,.02,R-.02),(.32,0,.78)],.011,s); ong([(0,-.03,R),(.42,-.02,R-.02)],.011,s); ong([(0,0,R),(.34,0,.72)],.011,s); ong([(.42,0,R-.02),(.86,0,.68)],.017,s); ong([(.35,0,.62),(.84,0,.76)],.015,s); ong([(1.0,0,R),(.9,0,.6),(.84,0,.86)],.014,s,cong=True); tru((.42,0,R-.02),.075,.012,x1,xoay=(math.pi/2,0,0),bo=.002); ong([(.42,-.05,R-.02),(.52,-.05,.17)],.009,x1); hop((.48,-.14,.155),(.57,-.05,.175),d,bo=.006)
    ong([(.32,0,.74),(.31,0,.84)],.011,x1); goi((.29,0,.87),.27,.17,.08,vl('#6B3A22',.5,phu=.2)); ong([(.68,-.25,.93),(.76,-.23,.96),(.83,-.05,.94),(.83,.05,.94),(.76,.23,.96),(.68,.25,.93)],.010,x1,cong=True)
    for y in(-.25,.25): ong([(.64,y,.915),(.72,y*.97,.95)],.015,d)
    n=vl('#C99A5B',.7,van=.15); D=[]
    for k in range(5): z=.72+k*.05; q=.10+k*.008; D.append([(1.02-q*1.0,-q*1.2,z),(1.02+q,-q*1.2,z),(1.02+q,q*1.2,z),(1.02-q,q*1.2,z),(1.02-q,-q*1.2,z)])
    for i in range(9): D+= [[(.92+i*.025,s*.12,.72),(.888+i*.033,s*.158,.92)] for s in(1,-1)]
    for i in range(9): D+= [[(1.02+s*.1,-.12+i*.03,.72),(1.02+s*.132,-.158+i*.0395,.92)] for s in(1,-1)]
    ong(D,.0055,n,n=2); hop((.93,-.11,.715),(1.11,.11,.725),n,bo=.002); la([(1.02,0,.98,.13)],vl('#4C7F42',.6,van=.2),200,.09,.035,4); R_=random.Random(8)
    for i in range(26): v=Vector((R_.gauss(0,1),R_.gauss(0,1),abs(R_.gauss(0,1)))).normalized()*.14; cau((1.02+v.x,v.y,.98+v.z),.028,vl('#E77C86',.7,van=.15),co=(1,1,.8),n=2)
    hop((-.13,-.055,.66),(.22,.055,.675),x1,bo=.004)
