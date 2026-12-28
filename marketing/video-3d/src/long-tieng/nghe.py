import glob
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
for f in sorted(glob.glob('x[0-9].wav')):
    s,_=m.transcribe(f,language='vi',beam_size=5); print(f,'|',' '.join(x.text for x in s).strip(),flush=True)
