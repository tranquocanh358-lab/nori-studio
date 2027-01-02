# python3 kiem.py <video>: đếm khung, khung đứng hình, chỗ giật
import subprocess,sys,numpy as np
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=54:96','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,96,54).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
print(len(a),'khung | đứng hình',int((d<.02).sum()),'| giật',[(round((i+1)/60,2),round(d[i],1)) for i in np.where((d>m*4)&(d>6))[0]],'| nối vòng',round(float(np.abs(a[0]-a[-1]).mean()),2),'so với bước thường',round(float(np.median(d)),2))
# chớp một khung: khung i khác cả hai khung bên cạnh, mà hai khung đó lại giống nhau
e=np.abs(a[2:]-a[:-2]).mean((1,2));m2=np.minimum(d[:-1],d[1:]);c=np.where((m2>5)&(e<m2*.6))[0]+1
# chớp 1 đến 4 khung (máy đi lố qua cổng): cả cụm khác hai bên, mà hai bên giống nhau. Phim sạch cao nhất 1,1; ba cổng lỗi của tập 2 ra 2,4 đến 4,0 (01/01/2027)
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=27:48:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
g=np.frombuffer(r,np.uint8).reshape(-1,6,8,3,9,3).astype(np.float32).mean((2,4));D=lambda x,y:np.abs(x-y).mean();c=set(int(i) for i in c)
for L in(1,2,3,4):
    for i in range(1,len(g)-L):
        k=min(min(D(x,g[i-1]),D(x,g[i+L])) for x in g[i:i+L])
        if k>8 and k/(D(g[i-1],g[i+L])+1)>1.5:c.update(range(i,i+L))
print('chớp',[(i,round(i/60,2)) for i in sorted(c)])
# mối nối: khung cuối sang khung đầu phải cỡ một bước của các khung sát nó (led-hai 02/01/2027: 4,1 so với 0,9, sếp bị kéo cao mà không trả về)
noi=np.abs(a[0]-a[-1]).mean();gan=max(np.median(d[:6]),np.median(d[-6:]),.5);print('mối nối',round(float(noi),2),'khung sát',round(float(gan),2),'LỆCH' if noi>2.5*gan else 'khớp')
