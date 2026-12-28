# python3 danh-so.py <ảnh> <phông.ttf> <ảnh ra.jpg> [chất lượng]   gắn số 1..6 vào góc từng ô, khớp danh sách trên trang
import sys
from PIL import Image,ImageDraw,ImageFont
i=Image.open(sys.argv[1]).convert('RGB');k=i.width/1600;S=3;c=int(104*k)*S;f=ImageFont.truetype(sys.argv[2],int(c*.60))
try:f.set_variation_by_axes([f.get_variation_axes()[0]['default'],700])
except OSError:pass
for n in range(6):
    x=(800+38.7*([-11,0,11][n%3]-4.45))*k;y=(590+38.7*([-6.05,6.05][n//3]-.6-4.75))*k
    b=Image.new('L',(c,c),0);ImageDraw.Draw(b).ellipse((0,0,c-1,c-1),fill=255);t=Image.new('RGB',(c,c),'#6B1030');ImageDraw.Draw(t).text((c/2,c/2),str(n+1),font=f,fill='#fff',anchor='mm')
    z=c//S;i.paste(t.resize((z,z),Image.LANCZOS),(int(x-z/2),int(y-z/2)),b.resize((z,z),Image.LANCZOS))
i.save(sys.argv[3],quality=int(sys.argv[4]) if len(sys.argv)>4 else 88,optimize=True,progressive=True,subsampling=0)
