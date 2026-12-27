# Bộ tiếng tổng hợp dùng chung (48 kHz)
import numpy as np
R=48000; rng=np.random.default_rng(7)
tt=lambda d:np.arange(int(R*d))/R
def tron(*x):
    o=np.zeros(max(map(len,x)))
    for a in x: o[:len(a)]+=a
    return o
def env(d,a,dec): t=tt(d); return np.exp(-t*dec)*np.minimum(1,t/a)*np.minimum(1,(d-t)/.01)
def tone(f,d,dec,h=(1,),a=.003): t=tt(d); return sum(q*np.sin(2*np.pi*f*(k+1)*t) for k,q in enumerate(h))*env(d,a,dec)
def fm(f,d,dec,r=2,i=2,idec=12): t=tt(d); return np.sin(2*np.pi*f*t+i*np.exp(-t*idec)*np.sin(2*np.pi*f*r*t))*env(d,.003,dec)
def loc(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def on(d,dec,lo=200,hi=16000,a=.001): return loc(rng.standard_normal(int(R*d)),lo,hi)*env(d,a,dec)
def slide(a,b,d,dec=0,h=(1,.3)): t=tt(d); f=a*(b/a)**(t/d); p=2*np.pi*np.cumsum(f)/R; return sum(q*np.sin(p*(k+1)) for k,q in enumerate(h))*env(d,.008,dec)
def kick(f=48,dec=8,cl=1): t=tt(.42); return tron(np.sin(2*np.pi*(f*t+9*(1-np.exp(-t*34))))*np.exp(-t*dec),cl*.25*on(.012,300,1500))
def snare(): return tron(on(.2,19,900,12000)*.8,tone(196,.2,26,(1,.5))*.5)
def bop(v=1,f=170): return tron(slide(f*1.7,f*.7,.13,22,(1,.4,.15)),.35*on(.05,90,700,6000)*v)   # nhựa đập vào nhau
def vut(d=.4,lo=300,hi=5000):
    n=int(R*d); x=rng.standard_normal(n); a=loc(x,lo,lo*3); b=loc(x,hi/3,hi); k=np.linspace(0,1,n); return (a*(1-k)+b*k)*np.sin(np.pi*k)**2
def pizz(f): return tron(fm(f,.24,16,1,1.4,30),.3*tone(f*2,.12,30))
def bell(f):
    t=tt(.24); s=lambda q:np.tanh(3*np.sin(2*np.pi*q*t)); return loc(s(f)+.7*s(f*1.48),300,7000)*env(.24,.002,14)
ping=lambda:(fm(1174.7,.16,20,3.5,.6),fm(1568,.3,13,3.5,.6))
