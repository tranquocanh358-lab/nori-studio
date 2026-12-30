import re,json,sys
from pathlib import Path
from subprocess import run,check_output
import numpy as np
from PIL import Image,ImageFont,ImageDraw
out=Path(sys.argv[1])
def verify(p,w,h):
 info=json.loads(check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
 v,a=info['streams']
 assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'],v['avg_frame_rate'])==(w,h,'h264','yuv420p','30/1','30/1')
 assert int(v['nb_frames'])==240 and float(v['duration'])==8 and abs(float(a['duration'])-8)<.024
 assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
 pts=np.array(sorted(map(float,check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',p]).splitlines())))
 assert abs(pts-np.arange(240)/30).max()<.000002
 print(p.name,p.stat().st_size,'bytes',w,h,v['codec_name'],v['profile'],v['pix_fmt'],v['duration'],'s @',v['avg_frame_rate'],'fps',a['codec_name'],a['sample_rate'],'Hz stereo',a['duration'],'s | PTS OK')
 r=run(['ffmpeg','-nostats','-hide_banner','-xerror','-threads','2','-i',p,'-map','0:v','-vf','scale=216:384:flags=bicubic','-pix_fmt','rgb24','-fps_mode','passthrough','-f','rawvideo','-','-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 frames=np.frombuffer(r.stdout,'uint8').reshape(-1,384,216,3)
 assert len(frames)==240
 s=r.stderr.decode().split('Summary:')[-1]
 loud=float(re.search(r'I:\s+([-\d.]+)',s)[1]);peak=float(re.search(r'Peak:\s+([-\d.]+)',s)[1])
 assert -20<loud<-10 and peak<0
 print('FFmpeg -xerror OK',len(frames),'frames + audio |',loud,'LUFS',peak,'dBTP')
 dif=np.abs(np.diff(frames[:,::3,::3].astype('int16'),axis=0)).mean(axis=(1,2,3))
 print('MAD <0.02',sum(dif<.02),'median',round(float(np.median(dif)),3),'max at',[(int(i+1),round(float(dif[i]),2)) for i in np.argsort(-dif)[:6]])
 print('Mean RGB at 6.30 / 6.70 s in lamp area',*[round(float(frames[i,35:126,120:202].mean()),1) for i in (189,201)])
 return frames
small=out/'W1-iPhone.mp4';assert small.stat().st_size<=5000000
f=verify(out/'W1.mp4',720,1280);verify(small,540,960)
im=Image.new('RGB',(924,1700),'#10132b');d=ImageDraw.Draw(im)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
for k,i in enumerate([0,22,44,65,73,89,98,109,120,134,135,155,171,186,202,233]):
 x=12+k%4*228;y=12+k//4*422
 im.paste(Image.fromarray(f[i]),(x,y));d.text((x+2,y+389),f'W1   /   {i/30:05.2f} s',font=font,fill='#ffcf88')
im.save(out/'Contact.jpg',quality=94)
