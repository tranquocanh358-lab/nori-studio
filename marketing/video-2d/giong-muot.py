# python3 giong-muot.py <vào.wav> <ra.wav> <số tiếng> [nửa cung] [tiếng/giây]   chỉnh một câu cho nhanh và mượt:
# giữ đuôi chữ, rút khoảng lặng giữa câu, đổi cao độ bằng cách quay nhanh (không méo), cân to nhỏ bằng một mức cố định
import sys,wave,subprocess as sp,numpy as np
def doc(f):w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768,w.getframerate()
def ghi(f,a,R=48000):w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes());w.close()
def muot(vao,ra,n,cung=0,nhip=5.2,giu=.07,them='',tran=1.4,san=1):
    a,R=doc(vao);h=R//200;L=len(a)//h;e=np.sqrt((a[:L*h].reshape(L,h)**2).mean(1));ng=max(.0018,np.percentile(e,95)*.035);co=e>ng
    i=np.flatnonzero(co);d,c=max(0,i[0]-5),min(L,i[-1]+14);doan=[];k=d
    while k<c:
        j=k
        while j<c and co[j]==co[k]:j+=1
        doan.append((co[k],k,j));k=j
    ra_=np.zeros(0);X=int(R*.012);f=np.linspace(0,1,X)
    for s,k,j in doan:
        x=a[k*h:j*h]
        m=int(R*giu)
        if not s and len(x)>m+2*X and k>d and j<c:
            p=m//2+X//2;u,v=x[:p].copy(),x[-p:].copy();u[-X:]=u[-X:]*(1-f)+v[:X]*f;x=np.concatenate([u,v[X:]])
        ra_=np.concatenate([ra_,x])
    F=int(R*.008);ra_[:F]*=np.linspace(0,1,F);F=int(R*.03);ra_[-F:]*=np.linspace(1,0,F)
    q=2**(cung/12);dai=len(ra_)/R/q;te=min(tran/q,max(san/q,nhip/(n/dai)));tam=ra+'.t.wav';ghi(tam,ra_*.9/max(.05,np.abs(ra_).max()),R)
    sp.run(['ffmpeg','-v','error','-y','-i',tam,'-af',f'asetrate={int(R*q)},aresample={R}:resampler=swr:filter_size=64,atempo={te:.4f},highpass=f=75'+them+',acompressor=threshold=-20dB:ratio=2.2:attack=8:release=90','-ac','1','-ar','48000','-c:a','pcm_s16le',ra],check=True);sp.run(['rm','-f',tam])
    b,_=doc(ra);v=np.abs(b)>.02;b*=.13/np.sqrt((b[v]**2).mean());b=np.where(np.abs(b)>.6,np.sign(b)*(.6+.3*np.tanh((np.abs(b)-.6)/.3)),b);ghi(ra,b);return len(b)/48000,te*q
if __name__=='__main__':print(muot(sys.argv[1],sys.argv[2],int(sys.argv[3]),*map(float,sys.argv[4:6])))
