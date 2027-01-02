# tiếng giữ chỗ cho kho đoạn hình (tiếng thật ở nhac-hoc-bai.py): python3 nhac-kho.py <su-kien.json> <ra.wav>
import sys,json,wave,numpy as np
n=json.load(open(sys.argv[1]))['khung'];x=(np.random.default_rng(1).standard_normal((n*735+44100*60,2))*900).astype('<i2')
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(x.tobytes());w.close()
