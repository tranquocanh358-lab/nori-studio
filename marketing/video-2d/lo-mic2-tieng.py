# python3 lo-mic2-tieng.py <thư mục có 00.wav..17.wav đã chỉnh> <ra.wav>   xếp giờ, sinh lo-mic2/thoai.js
import sys,json,os,re,wave,numpy as np
V,RA=sys.argv[1:3];R=48000;G=os.path.dirname(os.path.abspath(__file__))
D=[('ga','Đứng yên nghen,|tao khui sim chút xíu!',.06),('mic','Á!|Lỗ tai tao!',.42),('vit','Mèn đét ơi, lỗ sim|bên hông mà má!',.2),('ga','Ủa chớ cái lỗ này|để chi?|Để thở hả?',.22),('de','Khờ quá hà!|Chui dô coi nè!',.3),('mic','Tao là tai sau.|Nghề của tao là hóng!',1.55),
('de','Nghe nè!|Giọng mày là hủ tiếu,|tiếng ồn là hành.',.3),('de','Tai dưới sát miệng,|hốt nguyên tô!',.28),('de','Tai sau ở xa,|hốt gần như|toàn hành.|Khổ dữ hen!',.28),('chip','Hành nào giống nhau,|tao vớt bớt nghen!',.4),('de','Còn lại hủ tiếu đó.|Giọng mày dở,|mà rõ!',.55),('vit','Xạo quá cha nội!|Thử coi!',.25),
('me','Alo, con đang|ở đâu đó con?',.6),('ga','Dạ, con đang|học bài nè má!',.22),('me','Ừ, im ru hà.|Bữa nay ngoan dữ hen!',.25),('vit','Ê Gà,|tới lượt mày ca nè!',.28),('me','Học bài gì mà|ca hát um sùm dậy hả?',.38),('ga','Bạn bè dậy đó hả?|Đổi sim liền!',.5)]
def doc(f):w=wave.open(f);assert w.getframerate()==R;return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
T=0;ra=[];mix=np.zeros(R*90)
for k,(n,s,g) in enumerate(D):
    a=doc(f'{V}/{k:02d}.wav')
    if n=='me':
        F=np.fft.rfft(a);f=np.fft.rfftfreq(len(a),1/R);F*=1/(1+(300/np.maximum(f,1))**4)/(1+(f/3800)**6);a=np.fft.irfft(F,len(a));a*=.13/np.sqrt((a[np.abs(a)>.02]**2).mean())
    T+=g;i=int(T*R);mix[i:i+len(a)]+=a;d=len(a)/R
    h=R//60;e=np.array([np.sqrt((a[j*h:j*h+h*2]**2).mean()) for j in range(int(d*60))]);e=e/max(1e-6,np.percentile(e,92));co=e>.13
    tu=[w for w in re.split(r'[ |]+',s)];nang=np.array([1+.05*len(w)+(.45 if w[-1] in ',.!?' else 0) for w in tu]);luy=np.cumsum(co)/max(1,co.sum());moc=np.concatenate([[0],np.cumsum(nang)/nang.sum()]);gi=[float(np.searchsorted(luy,min(m,.9999)))/60 for m in moc]
    ra.append(dict(n=n,s=s,t=round(T,3),d=round(d,3),tu=[[w,round(T+gi[j],3),round(T+gi[j+1],3)] for j,w in enumerate(tu)],e=[round(float(min(1.15,x)),2) for x in e]));T+=d
T+=.42;mix=mix[:int(T*R)];w=wave.open(RA,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes());w.close()
open(G+'/lo-mic2/thoai.js','w').write('const DAI='+str(round(T*60)/60)+',TH='+json.dumps(ra,ensure_ascii=False)+';\n')
print('dài',round(T,2));[print(k,x['n'],x['t'],round(x['t']+x['d'],2),x['s']) for k,x in enumerate(ra)]
