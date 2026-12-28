"""Tiếng đồ vật thành nhịp 120BPM, hoàn toàn tự tổng hợp, không sample/nhạc ngoài.
Lấy thời điểm từ window.suKien do cảnh xuất. python3 ... su-kien.json a.wav"""
import json, sys, wave
import numpy as np
e=json.load(open(sys.argv[1])); sr=48000; N=int(e["duration"]*sr)
mix=np.zeros((N,2),np.float64); rng=np.random.default_rng(20271228)
def add(at,a,pan=0,gain=1):
    ix=(round(at*sr)+np.arange(len(a)))%N
    mix[ix,0]+=a*gain*np.sqrt((1-pan)*.5)
    mix[ix,1]+=a*gain*np.sqrt((1+pan)*.5)
def time(d):return np.arange(round(d*sr))/sr
def tone(f,d=.2,decay=.07,slide=0,partials=(1,.2,.1)):
    t=time(d);p=2*np.pi*(f*t+slide*t*t/2)
    return sum(v*np.sin((i+1)*p) for i,v in enumerate(partials))*np.exp(-t/decay)*np.minimum(t/.002,1)*np.minimum((d-t)/.005,1)
def noise(d,decay,bright=0):
    t=time(d);a=rng.normal(0,1,len(t));a=np.diff(a,prepend=0) if bright else np.convolve(a,np.ones(5)/5,'same')
    return a*np.exp(-t/decay)*np.minimum(t/.002,1)*np.minimum((d-t)/.007,1)
def thud(d=.24):
    t=time(d);return np.sin(2*np.pi*(64*t+66*.025*(1-np.exp(-t/.025))))*np.exp(-t/.071)
def spring(f=410,d=.32):
    t=time(d);return np.sin(2*np.pi*(f*t+125*np.exp(-t/.07)*t))*np.exp(-t/.10)*np.minimum(t/.003,1)
def when(k,fn):
    for i,t in enumerate(e[k]):fn(t,i)
when('alarm',lambda t,i:(add(t,tone(1217,.27,.10,0,(1,.35,.13)),.3,.22),add(t+.028,tone(1820,.23,.065),.35,.13)))
when('slap',lambda t,i:(add(t,noise(.12,.02,1),.3,.2),add(t,thud(),.27,.22),add(t+.017,spring(360,.28),.35,.15)))
when('bandage',lambda t,i:add(t,noise(.25,.08,1),.3,.11))
when('whistle',lambda t,i:add(t,tone(680,.40,.21,1250,(1,.08,.04)),.3,.16))
# Each new instrument retains its own sound; less energy behind next focus.
when('lamp',lambda t,i:(add(t,thud(),.20,.35),add(t,noise(.07,.018,1),.2,.05)))
when('slippers',lambda t,i:(add(t,thud(.19),(-1)**i*.28,.25),add(t+.014,noise(.09,.03),(-1)**i*.28,.15)))
when('drawer',lambda t,i:(add(t,tone(315,.24,.095,0,(1,.29,.1)),.45,.25),add(t,noise(.13,.038),.45,.16)))
when('kettle',lambda t,i:(add(t,tone([650,850,742,1020][i],.28,.18,180,(1,.10,.05)),-.38,.18),add(t,noise(.2,.06,1),-.35,.044)))
# Deliberate surprise pause: no backing; lone hoof.
when('hoof',lambda t,i:add(t,thud(.13),0,.20))
when('burst',lambda t,i:(add(t,thud(.4),0,.39),add(t,noise(.5,.14),0,.24),add(t+.025,spring(620,.45),0,.17)))
# Original object percussion groove after 16s, no sampled music. No musical layer across the pause.
for j in range(16,29):
    for t in [j,j+.5]:
        add(t,thud(.24),0,.24)
        add(t+.25,noise(.08,.025,1),-.2,.09)
    add(j+.5,noise(.12,.04),.12,.10)
for k in ['brush','groom','shirt','chain','shoes','bag']:
    for i,t in enumerate(e[k]):
        if k=='brush': a=noise(.21,.085,1);g=.13;pan=-.15
        elif k=='groom':a=noise(.26,.09,1);g=.10;pan=-.20
        elif k=='shirt':a=spring(490,.28);g=.15;pan=0
        elif k=='chain':a=tone(1550,.22,.065,300,(1,.21,.1));g=.12;pan=.14
        elif k=='shoes':a=thud(.24);g=.29;pan=(-1)**i*.2
        else:a=thud(.25)+tone(177,.25,.07)*.15;g=.24;pan=.18
        add(t,a,pan,g)
when('door',lambda t,i:add(t,tone(860,.28,.11,0,(1,.17,.08)),.3,.17))
when('scratch',lambda t,i:add(t,noise(.12,.03,1),0,.13))
# hard pause, then backpack impacts
when('drop',lambda t,i:(add(t,thud(.3),.24,.33),add(t,noise(.18,.07),.24,.16)))
when('reset',lambda t,i:add(t,spring(320+i*100,.30),(-1)**i*.14,.10))
# fade only non-ring seam; final alarm wraps through the first frame naturally.
peak=np.max(np.abs(mix));mix=np.tanh(mix/(peak+1e-9)*.72)*.89
with wave.open(sys.argv[2],'wb') as f:
    f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype('<i2').tobytes())
print('40s, stereo 48k, original procedural object SFX, peak', round(20*np.log10(np.max(np.abs(mix))),2))
