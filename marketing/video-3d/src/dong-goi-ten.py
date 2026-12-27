#!/usr/bin/env python3
"""dong-goi-ten.py <thư mục sự kiện có luoi.json> [thư mục khung nét] [nhạc b.wav]   đóng gói nền, dữ liệu bảng cho ghep-ten.py vào ../goi-ten/"""
import json,os,subprocess,sys,numpy as np
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','goi-ten'); os.makedirs(G,exist_ok=True); z=json.load(open(sys.argv[1]+'/luoi.json'))
L=np.array(z['L'],np.int32).reshape(-1,z['ny'],z['nx'],2); np.savez_compressed(G+'/du-lieu.npz',L=np.diff(L,axis=0,prepend=0).astype(np.int16),tu=z['tu'],buoc=z['buoc'],cua=z['cua']); print('dữ liệu bảng',L.shape,os.path.getsize(G+'/du-lieu.npz')/1e6,'MB')
if len(sys.argv)>3:
    K,A=sys.argv[2:4]; v=sorted(int(f[:5]) for f in os.listdir(K) if f.endswith('g.jpg')); n=len([f for f in os.listdir(K) if len(f)==9 and f.endswith('.jpg')]); CAO=1408; assert v==list(range(v[0],n)),'thiếu khung vàng'
    M=['-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60']; X=['-c:v','libx264','-preset','medium']; V='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
    P=[subprocess.Popen(['ffmpeg','-v','error','-y','-framerate','60','-i',K+'/%05d.jpg','-i',A,'-vf',V,*X,'-crf','13',*M,'-c:a','aac','-b:a','224k','-ar','48000','-t',str(n/60),G+'/nen-do.mp4']),
       subprocess.Popen(['ffmpeg','-v','error','-y','-framerate','60','-start_number',str(v[0]),'-i',K+'/%05dg.jpg','-vf',f'crop=1080:{CAO}:0:0,'+V,*X,'-crf','12',*M,'-an',G+'/nen-vang.mp4'])]
    assert not any([p.wait() for p in P]); json.dump({'khung':n,'tu_vang':v[0],'cao_vang':CAO},open(G+'/nen.json','w'))
    for f in('nen-do.mp4','nen-vang.mp4'): print(f,round(os.path.getsize(G+'/'+f)/1e6,1),'MB')
