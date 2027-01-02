#!/usr/bin/env python3
"""python3 nhac.py <nhạc lặp 48 giây từ nhac-tet.py --lap> <ra.wav>   Tiếng cho clip nhắn tên: nhạc bị nghẹt lúc gõ, bung ra đúng lúc màn LED đổi tên."""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,sosfilt
R=48000;D=16;N=D*R;r,x=wavfile.read(sys.argv[1]);x=x.astype(float)/(np.abs(x).max() if x.dtype.kind=='f' else 32768);x=np.tile(x,(1,1))
i0=int(float(sys.argv[3] if len(sys.argv)>3 else 16)*R);y=np.take(x,np.arange(i0,i0+N+2400)%len(x),axis=0);k=np.linspace(0,1,2400)[:,None];a=y[:N].copy();a[:2400]=a[:2400]*k+y[N:N+2400]*(1-k)
G=[.5,5.5,10];H=[1.75,6.75,11.75];X=[2,7,12];K=[21,27,20];t=np.arange(N)/R;rg=np.random.default_rng(3)
low=sosfiltfilt(butter(2,420,'low',fs=R,output='sos'),np.concatenate([a]*3),axis=0)[N:2*N]*.85
m=np.zeros(N)
for g,z in zip(G,X):m=np.maximum(m,np.clip((t-g)/.12,0,1)*(t<z-.25))
m=np.convolve(m,np.ones(480)/480,'same')[:,None];im=np.ones(N)
for z in X:im*=1-.999*((t>z-.25)&(t<z-.004))
im=np.convolve(im,np.ones(240)/240,'same')[:,None];a=(a*(1-m)+low*m)*im*.8
def dat(y,s,g=1,pan=0):
    i=(int(s*R)+np.arange(len(y)))%N;np.add.at(a,(i,0),y*g*(1-max(0,pan)));np.add.at(a,(i,1),y*g*(1+min(0,pan)))
T=lambda d:np.arange(int(d*R))/R
def go(v):  # phím gõ điện thoại
    q=T(.05);return (np.sin(2*np.pi*(1250+v*260)*q)*np.exp(-q*120)+.5*sosfilt(butter(2,3000,'high',fs=R,output='sos'),rg.normal(size=len(q)))*np.exp(-q*260))
for g,h,n in zip(G,H,K):
    for j in range(n):dat(go(rg.random()),g+.2+(h-g-.2)*(j+.5)/n,.20 if j%2 else .15,(rg.random()-.5)*.5)
q=T(.34)
for z in X:
    dat(np.sin(2*np.pi*(300*q+1900*q*q))*np.exp(-((q-.16)/.07)**2)*.5,z-.24,.4)                       # vèo gửi đi
    u=T(.9);dat(np.sin(2*np.pi*np.cumsum(52+120*np.exp(-u*26))/R)*np.exp(-u*5.5),z,.62)               # cú dội
    u=T(1.1);dat(sosfilt(butter(2,[2500,9000],'band',fs=R,output='sos'),rg.normal(size=len(u)))*np.exp(-u*4.5),z,.20) # giấy bung
    for j,f in enumerate([784,988,1175,1568]):u=T(.9);dat(np.sin(2*np.pi*f*u)*np.exp(-u*6)+.3*np.sin(4*np.pi*f*u)*np.exp(-u*9),z+.02+j*.05,.085,(-1)**j*.5)
    for f,s in((660,.80),(990,.88)):u=T(.35);dat(np.sin(2*np.pi*f*u)*np.exp(-u*14),z+s,.20,-.3)        # Bé Dê trả lời
for f,s in((1319,13.02),(1760,13.10),(2637,13.18)):u=T(.9);dat(np.sin(2*np.pi*f*u)*np.exp(-u*7),s,.11)  # bảng giá
a=np.tanh(a*1.05);wavfile.write(sys.argv[2],R,(a/np.abs(a).max()*.9*32767).astype(np.int16))
