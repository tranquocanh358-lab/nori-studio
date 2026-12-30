import os,sys
from pathlib import Path
# Reuse the V1 type, framing, lens and lint functions without running the export.
exec(Path('film.py').read_text().split('rng=np.random.default_rng(26)')[0])
D=Path('/tmp/a2')
def reader(p,i):
 v=c.VideoCapture(str(p),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2])
 if i:v.set(1,i)
 return v
def write(name):
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','superfast','-threads','2','-crf','16','-pix_fmt','yuv420p','-g','250','-an',str(D/(name+'.mp4'))],stdin=sp.PIPE)
def close(p):
 p.stdin.close();assert p.wait()==0
def tags(a):
 c.circle(a,(143,406),16,(57,54,255),-1,c.LINE_AA)
 label(a,'REC',406,31,cream,None,x=207)
 label(a,'Hoạt hình minh họa  •  Tiếp thị liên kết',1532,36)
def flash(a,i):
 if 0<=i<7:
  w=(1-i/7)**2;return c.addWeighted(a,1-w*.74,a,0,186*w)
 return a
def debug(a,i):
 c.imwrite(str(D/f'q{i}.jpg'),c.resize(a,(270,480),interpolation=c.INTER_AREA))
