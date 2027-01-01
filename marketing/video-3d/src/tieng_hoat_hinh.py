# Kho nhạc cụ và tiếng hoạt hình tự tổng hợp, dùng chung từ tập 5. from tieng_hoat_hinh import *
from tieng import *
hz=lambda m:440*2**((m-69)/12); rn=lambda i:np.random.default_rng(int(i)).random()
def cao(x,s): n=int(len(x)/2**(s/12)); return np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x)                       # đổi cao độ
# ---------- nhạc cụ
def gay(m,d=.7,sang=.55,tat=.996):                                                       # dây gảy: vòng trễ có lọc, làm theo từng vòng cho nhanh
    f=hz(m); n=int(round(R/f)); r=np.random.default_rng(m*7+3); x=r.uniform(-1,1,n); x=x*sang+np.roll(x,1)*(1-sang); k=int(np.ceil(R*d/n)); o=np.empty(k*n)
    for i in range(k): o[i*n:(i+1)*n]=x; x=tat*(.5*x+.5*np.roll(x,1))
    t=np.arange(len(o))/R; return o*np.minimum(1,t/.001)*np.minimum(1,(t[-1]-t)/.03)
KHO={}
def banjo(m,d=.42):
    if (m,d) not in KHO: x=gay(m,d,.95,.985); x=loc(x,260,9000)+.7*loc(x,900,2600); KHO[m,d]=x*np.exp(-tt(1)[:len(x)] if len(x)<=R else -np.arange(len(x))/R*4)/np.abs(x).max()
    return KHO[m,d]
def dan(m,d=.9):
    if ('d',m,d) not in KHO: x=gay(m,d,.35,.997); KHO['d',m,d]=x/np.abs(x).max()
    return KHO['d',m,d]
def hop_(m,d=1.6): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.exp(-t*9)*np.sin(2*np.pi*f*3.98*t)+.12*np.exp(-t*26)*np.sin(2*np.pi*f*9.1*t))*env(d,.002,3.2)
def phim(m,d=1.4): f=hz(m); t=tt(d); return (np.sin(2*np.pi*f*t+.9*np.exp(-t*5)*np.sin(2*np.pi*f*t)))*env(d,.006,2.4)*(1+.12*np.sin(2*np.pi*4.6*t))
def t808(m,d=.55,g=0): f=hz(m); t=tt(d); p=2*np.pi*np.cumsum(f*(1+g*(1-np.exp(-t*9)))+f*1.4*np.exp(-t*45))/R; return np.tanh(2.2*np.sin(p))*env(d,.003,3.4)
def keo_(m,d=.5):                                                                        # vĩ cầm quê
    f=hz(m); t=tt(d); g=f*(1-.05*np.exp(-t*22))*(1+.006*np.sin(2*np.pi*6*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; return loc(x,f*.9,5200)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)*.8
def vo(): return tron(on(.13,28,1200,9000)*.8,on(.03,70,1500,8000)*.5,.35*tone(210,.1,34,(1,.4)))
def tic(o=0): return tron(tone(2350 if not o else 1720,.05,85,(1,.5)),.5*on(.02,160,2500,12000))   # tíc, tắc
def hat(): return on(.06,60,6500,15000)
def go_(f=900): return tone(f,.07,48,(1,.35,.1))
def bing(f=130,d=.5): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t*13)+.25*np.sin(2*np.pi*13*t)*np.exp(-t*4)))/R)*env(d,.004,6)   # lò xo nệm
def phich(v=1): return tron(on(.09,45,250,2600)*.8,.9*slide(190,70,.16,16,(1,.3)))*v          # vải đập vải
def bep(v=1): return tron(on(.03,110,900,9000)*.8,.9*on(.09,40,250,2200),.5*tone(240,.08,40))*v   # tát
def be(f=430,d=.55,ru=9.5):
    t=tt(d); g=f*(1-.10*t/d)*(1+.04*np.sin(2*np.pi*ru*t)); p=np.cumsum(g)/R; x=2*(p%1)-1; y=sum(a*loc(x,c*.8,c*1.22) for a,c in((1,820),(.9,1750),(.35,2900))); return y*(.55+.45*np.sin(2*np.pi*ru*t+1))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
def reng(d,v=1,cao=0):                                                                   # chuông đồng: hai chén lệch cao, búa gõ 32 lần mỗi giây
    n=int(R*d); o=np.zeros(n+R)
    for i in range(int(d*32)):
        f=(2093 if i%2 else 2489)*2**(cao/12); t=tt(.2); s=sum(a*np.sin(2*np.pi*f*k*t) for a,k in((1,1),(.6,2.76),(.35,5.4),(.3,.5)))*np.exp(-t*17)+.35*on(.2,90,3000,12000); j=int((i/32+.002*rn(i))*R); o[j:j+len(s)]+=s*(.8+.2*rn(i+9))
    o=o[:n+int(.25*R)]; o*=np.minimum(1,(len(o)-np.arange(len(o)))/(.2*R)); return o/np.abs(o).max()*v
def cuoi_(f=900,n=4): return tron(*[np.concatenate([np.zeros(int(R*.085*i)),slide(f*(1-.05*i),f*.72*(1-.05*i),.07,18,(1,.5,.25))]) for i in range(n)])   # hí hí
def ngay(d=.95,f=74): t=tt(d); x=2*((f*t*(1+.1*np.sin(np.pi*t/d)))%1)-1; return (loc(x,80,620)*(.6+.4*np.sin(2*np.pi*23*t))+.35*loc(rng.standard_normal(len(t)),300,1500))*np.sin(np.pi*np.clip(t/d,0,1))**1.4
def huyt(d=.6): t=tt(d); return np.sin(2*np.pi*np.cumsum(1500-620*t/d)/R)*np.sin(np.pi*t/d)*.5
# ---------- kho tiếng hoạt hình
def loxo(f=170,d=.7,r=15): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.45*np.sin(2*np.pi*r*t*(1-.35*t/d))*np.exp(-t*3.2)+.5*np.exp(-t*18)))/R+.8*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*7))*env(d,.003,4.2)
def movit(f=300,d=.2): t=tt(d); g=f*(1+.35*np.sin(np.pi*t/d)); p=np.cumsum(g)/R; x=np.sign((p%1)-.32)*.5; return (loc(x,700,1500)+.7*loc(x,2300,3600)+.4*loc(x,250,600))*np.sin(np.pi*t/d)**.4
def sao(a,b,d,ru=0): t=tt(d); f=a*(b/a)**(t/d)*(1+ru*np.sin(2*np.pi*7*t)); p=2*np.pi*np.cumsum(f)/R; return (np.sin(p)+.12*np.sin(2*p)+.05*loc(rng.standard_normal(len(t)),900,6000))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)     # sáo trượt
def nut(f=600): return tron(slide(f*.45,f*2.1,.06,20,(1,.2)),.4*on(.012,200,2000,9000))              # rút nút chai
def buphoi(d=.25): return on(d,13,500,5200,.004)*.9
def rit(a=900,b=2300,d=.45): t=tt(d); f=(a+(b-a)*t/d)*(1+.03*np.sin(2*np.pi*31*t)); p=np.cumsum(f)/R; return (loc(2*(p%1)-1,800,7000)*.6+.5*loc(rng.standard_normal(len(t)),1500,7000))*np.sin(np.pi*np.clip(t/d,0,1))**.5   # bánh trượt
def dia(d=.3,n=2.5,r=0):                                                                                 # rê đĩa
    t=tt(d); v=np.sin(2*np.pi*n*t/d); x=loc(rng.standard_normal(len(t)),300,8000); q=np.cumsum(v)*2.6; s=x[np.clip((q-q.min()).astype(int),0,len(x)-1)]; return (s*.8+.6*np.sin(2*np.pi*np.cumsum(240+420*np.abs(v))/R)*np.abs(v))*np.abs(v)**.4*np.minimum(1,(d-t)/.02)
def chieng(d=1.6,f=196): t=tt(d); return sum(a*np.sin(2*np.pi*f*q*t+1.4*np.exp(-t*2)*np.sin(2*np.pi*f*.51*t))*np.exp(-t*c) for a,q,c in((1,1,2),(.7,1.52,2.6),(.5,2.35,3.5),(.35,3.7,5),(.2,5.9,8)))*np.minimum(1,t/.004)
def choe(d=1.1): return tron(on(d,4.5,3500,15000)*.8,on(.3,14,1500,9000)*.5)                         # chũm chọe
def vo_(): return tron(*[np.concatenate([np.zeros(int(R*.004*i*(1+rn(i*5)))),on(.09,45,2500,14000)*(.4+.6*rn(i+3))]) for i in range(7)])  # vụn rơi
def thuy(): return tron(*[np.concatenate([np.zeros(int(R*.35*rn(i*7)**1.3)),tone(2600+3800*rn(i),.16,26,(1,.4))*(.3+.5*rn(i+11))]) for i in range(12)])
def moc(f=150): return tron(tone(f,.3,14,(1,.55,.35,.2)),on(.05,60,400,5000)*.8,on(.18,16,120,900)*.6)          # gỗ va
def rung_(d=.6,f=70): t=tt(d); return loc(rng.standard_normal(len(t)),f,520)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*env(d,.01,3)
def hut(d=.4): x=on(d,9,400,9000)[::-1]; return x*np.linspace(.2,1,len(x))                           # hút vào
def gam_(d=.6): t=tt(d); f=78+26*np.sin(np.pi*t/d); x=2*((np.cumsum(f)/R)%1)-1; return np.tanh(2.5*(loc(x,90,1100)+.5*loc(x,1500,2600)))*(.6+.4*np.sin(2*np.pi*27*t))*np.sin(np.pi*t/d)**.6     # giường gầm như bò
def khit(d=.32): t=tt(d); return loc(rng.standard_normal(len(t)),500,3400)*np.sin(np.pi*t/d)**.5*(1+.5*np.sin(2*np.pi*38*t))       # xì mũi
def to_(f=440,n=1): return tron(*[np.concatenate([np.zeros(int(R*.02*i)),loc(np.tanh(3*np.sin(2*np.pi*f*q*tt(.34))),300,4200)*env(.34,.02,5)]) for i,q in enumerate((1,1.26,1.5)[:n+1])])      # kèn đồ chơi xe
def vo8(): return on(.05,60,900,9000)                                                                    # vải phất
def o_(d=.3,f=420): t=tt(d); x=2*((np.cumsum(f*(1-.25*t/d))/R)%1)-1; return (loc(x,350,700)+.5*loc(x,900,1300))*np.sin(np.pi*t/d)**.6                                      # "ô"
def ha_(f=520,d=.12): t=tt(d); x=2*((np.cumsum(f*(1+.2*np.exp(-t*30)))/R)%1)-1; return (loc(x,700,1500)+.4*loc(x,2400,3300)+.25*on(d,20,1500,6000))*np.sin(np.pi*t/d)**.5
def cuoi2(f=560,n=5,x=.95): return tron(*[np.concatenate([np.zeros(int(R*.095*i)),ha_(f*x**i)]) for i in range(n)])     # khà khà của đồng hồ
def ngap_(d=1.2): t=tt(d); u=t/d; f=300+260*np.sin(np.pi*u**.7)-90*u; x=2*((np.cumsum(f*(1+.012*np.sin(2*np.pi*5*t)))/R)%1)-1; return (loc(x,300,900)*(1-u)+loc(x,600,1500)*np.sin(np.pi*u)+.25*loc(rng.standard_normal(len(t)),600,3500))*np.sin(np.pi*u)**.6
def o2(d=.5): t=tt(d); f=120-45*t/d; x=2*((np.cumsum(f*(1+.18*np.sin(2*np.pi*19*t)))/R)%1)-1; return np.tanh(2*loc(x,110,900))*np.sin(np.pi*t/d)**.35       # ợ
def giay_(d=.5): x=rng.standard_normal(int(R*d)); e=np.repeat(np.random.default_rng(5).random(int(d*90)+1)**3,R//90+1)[:len(x)]; return loc(x*e,700,7000)     # vải, giấy sột soạt
def bong_(f=95): return tron(slide(f*2,f,.25,13,(1,.4,.2)),on(.03,90,300,2500)*.5)                   # bóng rổ
def rengc(d,v,c,nhanh=32,mep=0):                                                                         # chuông theo tâm trạng
    n=int(R*d); o=np.zeros(n+R)
    for i in range(int(d*nhanh)):
        f=(2093 if i%2 else 2489)*2**((c+mep*i/max(1,d*nhanh))/12); t=tt(.22); s=sum(a*np.sin(2*np.pi*f*q*t) for a,q in((1,1),(.6,2.76),(.3,5.4),(.4,.5)))*np.exp(-t*15)+.3*on(.22,90,3000,12000); j=int((i/nhanh+.002*rn(i))*R); o[j:j+len(s)]+=s*(.8+.2*rn(i+9))
    o=o[:n+int(.2*R)]; o*=np.minimum(1,(len(o)-np.arange(len(o)))/(.15*R)); return o/np.abs(o).max()*v
# ---------- thêm cho "5 phút nữa": tiếng đồ vật làm nhạc cụ
def cat(x,lo=0,hi=20000): return loc(x,max(lo,1),hi)
def cong_tac(on_=1): return tron(tone(2900 if on_ else 2100,.03,130,(1,.5,.3)),on(.012,260,1500,9000)*.9,np.concatenate([np.zeros(int(.012*R)),tone(1250 if on_ else 950,.05,90,(1,.4))*.6]))       # công tắc đèn
def bup(f=52): return tron(kick(f,7.5,1.1),.35*slide(330,120,.09,26,(1,.6,.4)),.2*on(.02,130,700,5000))                      # trống nền, có phần giữa cho loa điện thoại
def dep(cao_=0): return tron(on(.10,34,700,8000)*.9,np.concatenate([np.zeros(int(.012*R)),on(.12,30,900,7000)*.8]),.8*slide(260+30*cao_,150,.09,30,(1,.5,.3)),on(.22,16,1500,9000)*.18)            # dép giậm: vỗ dày
def ngan_ra(): t=tt(.09); return loc(rng.standard_normal(len(t)),900,6000)*np.linspace(.2,1,len(t))*.55
def ngan_vo(m=0): return tron(tone(410*2**(m/12),.09,42,(1,.5,.35,.2)),tone(820*2**(m/12),.05,70,(1,.3))*.4,on(.03,95,900,7000)*.6)
def am(m,d=.3):                                                                                                                  # ấm nước rít: sáo hơi nước
    f=hz(m); t=tt(d); g=f*(1-.09*np.exp(-t*38))*(1+.007*np.sin(2*np.pi*6.2*t)*np.minimum(1,t/.12)); p=2*np.pi*np.cumsum(g)/R; return (np.sin(p)+.22*np.sin(2*p)+.08*np.sin(3*p)+.16*loc(rng.standard_normal(len(t)),f*.9,f*3.2))*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.05)*(.75+.25*np.exp(-t*7))
def ga(m,d=.17,ket=.0):                                                                                                          # gà cao su: kèn lưỡi gà bóp hơi, giữ đúng nốt
    f=hz(m); t=tt(d); g=f*(1-.16*np.exp(-t*55)-ket*np.clip((t-d*.7)/(d*.3),0,1)*.35); p=np.cumsum(g)/R; x=np.tanh(4*(np.sin(2*np.pi*p)+.45*np.sin(4*np.pi*p+.7)+.3)); return (loc(x,f*.8,f*5)*.5+loc(x,900,1700)*.8+loc(x,2400,3400)*.55)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.02)*(.7+.3*np.exp(-t*12))
def miu(m,d=.3): f=hz(m); t=tt(d); g=f*(1-.05*np.exp(-t*30))*(1+.012*np.sin(2*np.pi*5.8*t)*np.minimum(1,t/.1)); p=2*np.pi*np.cumsum(g)/R; return (np.sin(p)+.05*np.sin(2*p)+.05*loc(rng.standard_normal(len(t)),1500,7000))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)   # đồng hồ huýt sáo
def bas(m,d=.22,mo=1): f=hz(m); t=tt(d); p=np.cumsum(f*(1+.5*np.exp(-t*60)))/R; x=2*(p%1)-1; y=np.sin(2*np.pi*p)*.9; c=loc(x,f*.8,900)*.55*np.exp(-t*7*mo)+loc(x,900,2600)*.16*np.exp(-t*20); return np.tanh(1.7*(y+c))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)          # trầm nảy
def dan_(ms,d=.2): return sum(tron(fm(hz(m),d,9,1,1.6,14),.4*fm(hz(m)*2,d,14,1,1,20)) for m in ms)/len(ms)**.6                 # phím gõ hợp âm
def ban_chai(cao_=0): return cat(on(.07,20,2200+300*cao_,9000,.012),0,9500)*np.linspace(1,.5,int(R*.07))
def luoc(n=9,len_=.2): return tron(*[np.concatenate([np.zeros(int(R*len_*i/n)),tone(1300+150*i,.03,110,(1,.6,.3))*(.5+.05*i)]) for i in range(n)])
def khoa(d=.28): t=tt(d); n=26; return tron(*[np.concatenate([np.zeros(int(R*d*(i/n)**.8)),on(.012,200,2500+130*i,11000)*(.5+.02*i)]) for i in range(n)])                 # kéo khóa ba lô
def day_(d=.5): return tron(*[np.concatenate([np.zeros(int(R*.03*i*(1+.4*rn(i)))),tone(3100+900*rn(i*3),.2,24,(1,.5,.3))*(.7-.04*i)]) for i in range(11)])              # dây chuyền
def ngay_(d=.9): return ngay(d,82)
def tho(d=.9,ra_=0): t=tt(d); return loc(rng.standard_normal(len(t)),350 if ra_ else 600,1500 if ra_ else 2600)*np.sin(np.pi*t/d)**2
def bam(m,d=.35): return tron(hop_(m,d),.25*tone(hz(m)*3,.1,40))
