import subprocess as sp, numpy as np, json,sys,re,pathlib
for file in sys.argv[1:]:
 def run(*cmd):return sp.check_output(cmd)
 data=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',file))
 v,a=data['streams']
 n=int(v['nb_frames'])
 assert v['r_frame_rate']==v['avg_frame_rate']=='60/1' and n==960 and float(data['format']['duration'])==16
 assert v['height']*9==v['width']*16 and a['channels']==2
 p=sp.Popen(['ffmpeg','-xerror','-nostats','-threads','3','-i',file,'-filter_threads','1','-map','0:v','-vf','scale=72:128:flags=area','-pix_fmt','gray','-f','rawvideo','-','-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stdout=sp.PIPE,stderr=sp.PIPE)
 out,err=p.communicate();assert p.returncode==0,err[-500:]
 f=np.frombuffer(out,np.uint8).reshape(-1,128,72)
 assert len(f)==n
 d=np.abs(np.diff(f.astype(float),axis=0)).mean((1,2))
 results=dict(file=pathlib.Path(file).name,bytes=pathlib.Path(file).stat().st_size,decoded=n,first_size=[v['width'],v['height']],fps=v['avg_frame_rate'],duration=data['format']['duration'],audio=[a['codec_name'],a['sample_rate'],a['channels'],a['duration']],loudness=err.decode().split('Summary:')[-1].split('[out')[0].strip(),identical=int((d==0).sum()),min_motion=float(d.min()),max_motion=float(d.max()),peak_frame=int(d.argmax()+1),mean_by_second=[round(float(x.mean()),2) for x in np.array_split(d,16)])
 print(json.dumps(results,ensure_ascii=False,indent=1),flush=True)
 pathlib.Path(file).with_suffix('.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
