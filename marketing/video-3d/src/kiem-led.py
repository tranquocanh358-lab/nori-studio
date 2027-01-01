#!/usr/bin/env python3
"""kiem-led.py <phim.mp4> [...]   kiểm phim nền LED: đủ khung, cỡ, không tiếng, đứng hình, giật, khung đen, nháy chói, mối nối vòng, dung lượng"""
import json,os,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
def kiem(f):
    p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True,text=True).stdout);v=[s for s in p['streams'] if s['codec_type']=='video'][0];tieng=any(s['codec_type']=='audio' for s in p['streams'])
    khoa=[i for i,x in enumerate(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,flags','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()) if 'K' in x]
    w,h=320,180;r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout;a=np.frombuffer(r,np.uint8).reshape(-1,h,w,3).astype(np.float32);n=len(a)
    d=np.array([np.abs(a[(i+1)%n]-a[i]).mean() for i in range(n)]);noi,thuong=d[-1],d[:-1];b=16;o=lambda x:x[:h//b*b].reshape(h//b,b,w//b,b,3).mean((1,3,4))
    k=np.array([np.abs(o(a[(i+1)%n]-a[i])).max() for i in range(n)]);sang=a.mean((1,2,3));med=np.array([np.median(np.take(d,range(i-6,i+7),mode='wrap')) for i in range(n)])
    # vận tốc qua mối nối: hiệu bậc hai, bắt được cú khựng mà hiệu bậc một không thấy
    d2=np.array([np.abs(a[(i+1)%n]-2*a[i]+a[i-1]).mean() for i in range(n)])
    loi=[];T=lambda c,t:None if c else loi.append(t)
    T(n==360,f'{n} khung, cần 360');T((v['width'],v['height']) in((1920,1080),(1920,960),(1440,1080)),'sai cỡ');T(v['r_frame_rate']=='30/1','sai nhịp khung');T(not tieng,'có tiếng');T((d>.02).all(),f'đứng hình {int((d<=.02).sum())} khung');T(not((d>med*3)&(d>2)).any(),f'giật ở khung {np.where((d>med*3)&(d>2))[0].tolist()}')
    # khung 0 luôn là khung khóa: nén làm mọi khung khóa nhích nhẹ, nên so mối nối với các khung khóa khác; đèn nháy mỗi 45 khung nên gia tốc so với các nhịp cùng pha. Thử 01/01/2027: vòng lệch 1 hoặc 2 khung vẫn bị bắt, nén hay chưa nén
    kh=[int(x) for x in khoa if 0<int(x)<n];buoc=max(d[x-1] for x in kh) if kh else 0;gt=lambda x:max(d2[x-1],d2[x]);pha=max([gt(x) for x in kh+list(range(45,n-1,45))] or [0])
    T(noi<=max(np.percentile(thuong,95),1.1*buoc),f'mối nối {noi:.2f}, 95% bước thường {np.percentile(thuong,95):.2f}, khung khóa khác {buoc:.2f}');T(max(d2[0],d2[-1])<=max(np.percentile(d2[1:-1],99),1.15*pha),f'mối nối khựng {max(d2[0],d2[-1]):.2f}, nhịp khác {pha:.2f}')
    T(sang.min()>12,'có khung đen');T(np.abs(np.diff(sang)).max()<3,'nháy sáng');mb=os.path.getsize(f)/1e6;T(mb<90,f'nặng {mb:.0f} MB')
    return f"{os.path.basename(f)}: {n} khung {v['width']}x{v['height']} {v['r_frame_rate']} | {mb:.1f} MB, {float(p['format']['bit_rate'])/1e6:.0f} Mb/s | bước thường giữa {np.median(thuong):.2f}, lớn nhất {thuong.max():.2f} | MỐI NỐI {noi:.2f} | gia tốc nối {max(d2[0],d2[-1]):.2f} (99%: {np.percentile(d2[1:-1],99):.2f}) | sáng {sang.min():.0f} đến {sang.max():.0f}, đổi mỗi khung tối đa {np.abs(np.diff(sang)).max():.2f} | ô đổi mạnh nhất {k.max():.0f} | "+('ĐẠT' if not loi else 'HỎNG: '+'; '.join(loi)),not loi
with ThreadPoolExecutor(2) as x:kq=list(x.map(kiem,sys.argv[1:]))
for t,_ in kq:print(t)
sys.exit(not all(k for _,k in kq))
