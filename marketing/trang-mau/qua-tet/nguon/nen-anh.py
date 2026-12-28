# python3 nen-anh.py <ảnh.png> <ảnh.jpg>   nén jpg nét nhất có thể mà dưới 390 KB
import sys,os
from PIL import Image
i=Image.open(sys.argv[1]).convert('RGB')
for q in range(93,60,-2):
    i.save(sys.argv[2],quality=q,optimize=True,progressive=True,subsampling=0)
    if os.path.getsize(sys.argv[2])<390000:break
print(sys.argv[2].split('/')[-1],i.size,q,os.path.getsize(sys.argv[2])//1000,'KB')
