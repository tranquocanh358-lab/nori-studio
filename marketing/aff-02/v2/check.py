import os,hashlib,json,subprocess as sp,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
V=Path(os.environ['V']);O=Path(os.environ['O'])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audio(p):
 return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
ref=audio(V)
print('AAC V1',ref,flush=True)
for p in sorted((V.parent/'stories').glob('*.mp4')):
 h=sha(p);assert h in (V.parent/'measurements.txt').read_text()
 print('V1 unchanged',p.name,h,flush=True)
def check(p):
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
 v,a=probe['streams']
 assert v['width']==1080 and v['height']==1920 and v['r_frame_rate']==v['avg_frame_rate']=='60/1'
 assert a['sample_rate']=='48000' and a['channels']==2 and a['codec_name']=='aac' and audio(p)==ref
 assert float(v['duration'])==float(a['duration'])==18 and int(v['nb_frames'])==1080
 # Includes all frames in decode order, checks exact timing in presentation order.
 pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',p]).splitlines()
 assert sorted(map(int,pts))==list(range(0,1080*256,256))
 print(p.name,'1080x1920 60 fps 18s AAC stereo 48kHz | AAC V1 matched | PTS OK |',sha(p),flush=True)
 r=sp.run(['ffmpeg','-nostats','-hide_banner','-xerror','-threads','2','-i',p,'-map','0:v','-vf','scale=180:320:flags=fast_bilinear','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-','-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 f=np.frombuffer(r.stdout,'uint8').reshape(-1,320,180,3)
 assert len(f)==1080
 summary=r.stderr.decode().split('Summary:')[-1]
 print('decode OK',len(f),'LUFS',re.search(r'I:\s+([-\d.]+)',summary)[1],'dBTP',re.search(r'Peak:\s+([-\d.]+)',summary)[1],flush=True)
 for l,h in [(0,1080),(144,288),(360,648),(936,1080)]:
  diff=abs(np.diff(f[l:h,::4,::4].astype('int16'),axis=0)).mean((1,2,3))
  print(l,h-1,'near static',sum(diff<.02),'median MAD',round(np.median(diff),3),flush=True)
 return f
def sheet(a,b):
 im=Image.new('RGB',(5*192+12,4*360+12),'#191327')
 d=ImageDraw.Draw(im);font=ImageFont.truetype('../trang-mau/don-nha/nguon/be-vietnam-pro-bold.ttf',15)
 for j,i in enumerate([0,119,166,209,258,282,319,378,420,447,485,533,562,614,699,814,897,945,1014,1074]):
  x=12+192*(j%5);y=12+360*(j//5)
  im.paste(Image.fromarray((a if j<18 else b)[i]),(x,y))
  d.text((x+2,y+326),('AFF-02' if j<17 else 'FB' if j==17 else 'Shorts')+f'    /    {i/60:.2f} s',font=font,fill='#ffdc7a')
 im.save(O/'contact-V2.jpg',quality=95)
a=check(O/'AFF-02-V2-FB.mp4');b=check(O/'AFF-02-V2-Shorts.mp4')
assert np.array_equal(a[:936],b[:936]) and not np.array_equal(a[936:],b[936:])
sheet(a,b)
print('Identical shared video through frame 935. Platform-specific CTA from 936.',flush=True)
