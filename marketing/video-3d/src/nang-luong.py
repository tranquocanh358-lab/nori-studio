# python3 nang-luong.py phim.mp4 ...   Đo chuyển động và số tiếng nổi từng giây. Chỉ để tìm chỗ chết, không để khoe điểm: rung máy bừa cũng làm số tăng.
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    W,H,F=90,160,30
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={W}:{H},fps={F},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    v=np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(float); d=np.abs(np.diff(v,axis=0)).mean((1,2)); n=len(d)//F
    cd=[d[i*F:(i+1)*F].mean() for i in range(n)]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=480; w=np.hanning(1024); fr=np.array([np.abs(np.fft.rfft(a[i:i+1024]*w)) for i in range(0,len(a)-1024,h)]); L=np.log1p(fr*50); fl=np.maximum(np.diff(L,axis=0),0).sum(1)
    m=np.array([np.median(fl[max(0,i-12):i+13]) for i in range(len(fl))]); on=[i for i in range(2,len(fl)-2) if fl[i]==fl[i-2:i+3].max() and fl[i]>1.6*m[i]+8]
    os_=[sum(1 for i in on if s<=i*h/24000<s+1) for s in range(n)]
    print(f.split('/')[-1],'dài',n,'chuyển động TB %.2f'%np.mean(cd),'giây yên nhất',sorted(range(n),key=lambda i:cd[i])[:6],'| tiếng nổi/giây %.1f'%np.mean(os_)); print('  cđ',' '.join('%.0f'%x for x in cd)); print('  tiếng',' '.join(map(str,os_)))
