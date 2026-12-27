# python3 blend.py <thư mục khung phụ> <thư mục ra>   gộp khung phụ trong không gian sáng tuyến tính, ra nhòe chuyển động thật
import sys,glob,os,collections,numpy as np
from multiprocessing import Pool
from PIL import Image
S,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
L=((np.arange(256)/255)**2.2*65535).astype(np.uint32); G=(np.power(np.arange(65536)/65535,1/2.2)*255+.5).astype(np.uint8)
def go(a):
    f,l=a; o=f'{O}/{f}.jpg'
    if os.path.exists(o): return
    s=sum(L[np.asarray(Image.open(x).convert('RGB'))] for x in l)//len(l); Image.fromarray(G[s]).save(o,quality=96,subsampling=0)
if __name__=='__main__':
    d=collections.defaultdict(list)
    for x in sorted(glob.glob(S+'/*_*.jpg')): d[os.path.basename(x)[:4]].append(x)
    with Pool(4) as P: P.map(go,d.items(),4)
    print(len(d),'khung')
