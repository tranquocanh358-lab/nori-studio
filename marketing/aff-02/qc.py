from pathlib import Path
import subprocess as sp,os,re,json,sys,hashlib
from PIL import Image,ImageFont,ImageDraw
import numpy as np
O=Path(os.environ['O'])
def run(*args):
 return sp.check_output(args)
def check(p):
 streams=json.loads(run('ffprobe','-v','error','-show_streams','-of','json',p))['streams']
 v,a=streams
 fps=int(v['r_frame_rate'].split('/')[0]); d=float(v['duration'])
 assert v['width']*16==v['height']*9 and (fps,d)==((60,18) if p.parent==O else (30,d)) and a['sample_rate']=='48000' and abs(d-float(a['duration']))<.04
 raw=sp.run(['ffmpeg','-nostats','-hide_banner','-xerror','-threads','2','-i',p,'-map','0:v','-vf','scale=180:320:flags=fast_bilinear','-pix_fmt','rgb24','-f','rawvideo','-','-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 frames=np.frombuffer(raw.stdout,'uint8').reshape(-1,320,180,3)
 assert len(frames)==int(v['nb_frames'])==round(d*fps)
 m=raw.stderr.decode().split('Summary:')[-1]
 I=float(re.search(r'I:\s+([-\d.]+)',m)[1]);peak=float(re.search(r'Peak:\s+([-\d.]+)',m)[1])
 assert I>-35 and peak<0
 change=np.mean(abs(np.diff(frames[:,::5,::5].astype('int16'),axis=0)),axis=(1,2,3))
 print(p.name,v['width'],v['height'],fps,d,len(frames),a['codec_name'],a['sample_rate'],a['channels'],I,peak,'MAD<0.02',sum(change<.02),'median',round(np.median(change),2),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
 return frames,fps
def sheet(paths,cols,rows,name):
 im=Image.new('RGB',(cols*192+12,rows*360+12),'#191327')
 dr=ImageDraw.Draw(im);font=ImageFont.truetype('../trang-mau/don-nha/nguon/be-vietnam-pro-bold.ttf',16)
 for j,p in enumerate(paths):
  f,r=check(p)
  stamps=[0,1.95,2.95,4.25,5.25,6.55,7.1,7.43,8.57,9.84,11.25,12.65,13.98,14.95,16.43,17.6] if len(paths)==1 else [.35,len(f)/r*.38,len(f)/r*.64,len(f)/r-.32]
  for k,t in enumerate(stamps):
   x=12+192*(k%cols);y=12+360*(j+k//cols)
   im.paste(Image.fromarray(f[round(t*r)]),(x,y)); dr.text((x+3,y+325),('%02d   /   '%(j+1) if len(paths)>1 else 'AFF-02   /   ')+f'{t:.2f} s',font=font,fill='#ffdc7a')
 im.save(O/name,quality=94)
if sys.argv[1]=='stories':
 paths=sorted((O/'stories').glob('*.mp4')); assert len(paths)==7
 sheet(paths,4,7,'stories.jpg')
else:sheet([O/'AFF-02.mp4'],4,4,'contact.jpg')
