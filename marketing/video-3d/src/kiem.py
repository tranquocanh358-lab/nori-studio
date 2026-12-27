# python3 kiem.py <video>: đếm khung, khung đứng hình, chỗ giật
import subprocess,sys,numpy as np
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=54:96','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,96,54).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
print(len(a),'khung | đứng hình',int((d<.02).sum()),'| giật',[(round((i+1)/60,2),round(d[i],1)) for i in np.where((d>m*4)&(d>6))[0]],'| nối vòng',round(float(np.abs(a[0]-a[-1]).mean()),2),'so với bước thường',round(float(np.median(d)),2))
