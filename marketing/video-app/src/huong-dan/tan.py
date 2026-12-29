# python3 tan.py <am.json> <thư mục khung>   lúc bấm sang bước mới, câu cũ tan mềm sang câu mới trong 8 khung thay vì chớp tắt. Chạy đúng một lần sau blend.py
import json,sys
import numpy as np
from PIL import Image
B=[b['t'] for b in json.load(open(sys.argv[1]))['BAM'] if b['v'] in('b1','b2','b3','b4')];D=sys.argv[2];doc=lambda i:np.asarray(Image.open(f'{D}/{i:04d}.jpg').convert('RGB')).astype(np.float32)
for t in B:
    c=round((t+.05)*60);cu=doc(c-1)
    for i in range(8):
        k=(i+1)/9;k=k*k*(3-2*k);Image.fromarray(np.uint8(np.clip(cu+(doc(c+i)-cu)*k+.5,0,255))).save(f'{D}/{c+i:04d}.jpg',quality=95,subsampling=0)
print('tan',B)
