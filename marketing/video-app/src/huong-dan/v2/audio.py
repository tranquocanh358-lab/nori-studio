"""python3 audio.py <thư mục chứa line.json> [mp4 để kiểm thay cho dựng WAV]"""
import runpy
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import butter, correlate, sosfilt

root = Path(__file__).resolve().parent.parent
work = Path(sys.argv[1]).resolve()
raw, final = work / 'raw.wav', work / 'final.wav'
media = Path(sys.argv[2]) if len(sys.argv) > 2 else final

# Giữ lại riêng kênh hiệu ứng để đối chiếu với bản ghép sau khi nén.
sys.argv = [str(root / 'nhac.py'), str(work / 'line.json'), str(raw)]
mix = runpy.run_path(sys.argv[0])
if media == final:
    subprocess.run(['sh', root.parent / 'am.sh', raw, final], check=True)

rate, line = mix['R'], mix['J']
result = subprocess.run([
    'ffmpeg', '-hide_banner', '-nostats', '-i', media, '-map', '0:a:0',
    '-af', 'ebur128=peak=true', '-ar', str(rate), '-ac', '2', '-f', 'f32le', '-'
], capture_output=True, check=True)
print(result.stderr.decode().split('Summary:')[-1])
stereo = np.frombuffer(result.stdout, dtype='<f4').reshape(-1, 2)
if abs(len(stereo) - mix['N']) > (0 if media == final else 1024):
    raise ValueError('Độ dài âm thanh lệch kịch bản')

# Tìm tiếng gõ thực trong ±1 khung hình bằng tương quan dải cao
# của 12 ms đầu, tránh so nhầm trống trầm hoặc tiếng nhả phím.
def treble(x):
    return sosfilt(butter(3, 2400, 'high', fs=rate, output='sos'), x.mean(axis=1))

ref, out = treble(mix['tieng']), treble(stereo)
radius, width = round(rate / line['fps']), round(rate * .012)
for name in ('BAM', 'PHIM'):
    lags, scores = [], []
    for event in line[name]:
        i = round(event['t'] * rate)
        sample = ref[i:i+width]
        window = out[i-radius:i+radius+width]
        j = int(correlate(window, sample, mode='valid').argmax())
        chunk = window[j:j+width]
        score = np.dot(sample, chunk) / (np.linalg.norm(sample) * np.linalg.norm(chunk))
        lags.append(1000 * (j-radius) / rate)
        scores.append(score)
        if event.get('v') == 'ket':
            print(f"Bấm cuối {event['t'] + lags[-1]/1000:.5f} s")
    print(f'{name} {len(lags)} lần, trễ {min(lags):.3f}…{max(lags):.3f} ms, tương quan thấp nhất {min(scores):.3f}')
    if max(map(abs, lags)) > 5 or min(scores) < .25:
        raise ValueError(f'Cần kiểm tra đồng bộ {name}')
