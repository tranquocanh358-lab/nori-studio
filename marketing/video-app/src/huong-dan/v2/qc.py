"""Đọc lại MP4 đã mã hoá. Không gọi bộ dựng."""
from pathlib import Path
import sys, json, subprocess
import cv2 as cv
import numpy as np
from moc import CACHE, TIMES

out=Path(sys.argv[2])
path=out/'go-ten-tiem-v2.mp4'
for sub in ('khung','so-sanh'):
    (out/sub).mkdir(parents=True,exist_ok=True)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))
video,audio=info['streams']
assert (video['width'],video['height'],video['r_frame_rate'])==(1080,1920,'30/1')
assert audio['channels']==2 and audio['sample_rate']=='48000'
assert float(video['duration'])==float(audio['duration'])==32
assert path.stat().st_size<95_000_000
cap=cv.VideoCapture(str(path))
# Trái và phải đều 1080 × 1920. Làm tròn đến khung gần nhất.
picks={round(t*30):t for t in TIMES}
last=None
changes=[]
contact=[]
for n in range(960):
    ok,im=cap.read()
    assert ok, n
    if n in picks:
        t=picks[n]
        other=cv.imread(str(CACHE/f'goc{t:05.2f}.jpg'))
        assert im.shape==other.shape==(1920,1080,3)
        assert cv.imwrite(str(out/'khung'/f'{n:03}.jpg'),im,[cv.IMWRITE_JPEG_QUALITY,96])
        assert cv.imwrite(str(out/'so-sanh'/f'{n:03}.jpg'),np.hstack([other,im]),[cv.IMWRITE_JPEG_QUALITY,94])
    if n%30==15: contact.append(cv.resize(im,(216,384),interpolation=cv.INTER_AREA))
    if n in (201,318,474,670,738,885):
        cv.imwrite(str(CACHE/f'qc-{n}.jpg'),im,[cv.IMWRITE_JPEG_QUALITY,96])
    a=cv.cvtColor(cv.resize(im,(270,480),interpolation=cv.INTER_AREA),cv.COLOR_BGR2GRAY)
    assert a.std()>12,n
    if last is not None: changes.append(float(cv.absdiff(last,a).mean()))
    last=a
assert not cap.read()[0]
cap.release()
assert cv.imwrite(str(CACHE/'qc.jpg'),np.vstack([np.hstack(contact[k:k+8]) for k in range(0,32,8)]))
print('Khung',len(changes)+1,'byte',path.stat().st_size,'trùng liên tiếp ở 270x480',changes.count(0))
print('Thay đổi trung bình từng giây', [round(np.mean(changes[k:k+30]),3) for k in range(0,959,30)])
print('Khác biệt lớn nhất',np.argmax(changes)+1,round(max(changes),2))
