import subprocess as sp,os
from pathlib import Path
out=Path(os.environ['O'])/'stories'
out.mkdir(exist_ok=True,parents=True)
cuts=[
('leo',0,6,'buoc-nho','Thấy đỉnh chưa?','Cứ nhảy từng bậc.'),
('giat',24,8,'toc-tet','Định gội đầu thôi…','Ra nguyên đám mây.'),
('trasua',26.5,6,'doi-vai','Mình hút trà sữa.','Giờ ai hút ai?'),
('domino',29,8,'lat-keo','Tưởng bị đè bẹp…','Hóa ra có tiệc!'),
('giat',37,8,'don-tu','Dọn tủ đón Tết','Mặc hết cho gọn.'),
('trasua',34,7,'troi','Khi kế hoạch vỡ…','Thử bơi theo dòng.'),
('giaothua',27,7,'loi-chuc','Thở ra chuyện cũ.','Đón năm mới nhé!')]
for i,(film,t,d,slug,a,b) in enumerate(cuts,1):
 print(i,flush=True)
 vf='fps=30,scale=720:1280:flags=bicubic'
 for j,s in enumerate([a,b]):
  start=[0,d*.52][j]; stop=[d*.46,d-.15][j]
  vf+=f",drawtext=fontfile=../trang-mau/don-nha/nguon/be-vietnam-pro-bold.ttf:text='{s}':fontsize=43:fontcolor={'white' if not j else '0xFFE581'}:x=(w-tw)/2-14:y=975:box=1:boxcolor=0x1e102e@0.87:boxborderw=15:enable='between(t,{start},{stop})'"
 sp.run(['ffmpeg','-y','-loglevel','error','-threads','2','-ss',str(t),'-i','../video-3d/de-'+film+'.mp4','-t',str(d),'-vf',vf,'-af',f'afade=in:d=0.06,afade=out:st={d-.24}:d=0.24,volume=-1dB','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','192k','-movflags','+faststart',out/f'{i:02}-{slug}.mp4'],check=True)
