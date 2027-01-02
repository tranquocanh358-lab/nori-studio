# Chọn bản thu, chỉnh giọng, xếp giờ. python3 lo-mic-tieng.py <thư mục thu> <ra.wav>   ra thêm lo-mic/thoai.js (giờ từng câu, từng tiếng, độ mở miệng 60 lần mỗi giây)
import sys,glob,json,os,subprocess as sp,re,numpy as np,wave
V,RA=sys.argv[1:3];R=48000;G=os.path.dirname(os.path.abspath(__file__))
# giọng: nửa cung, tốc độ
C={'ga':(1.8,1.12),'mic':(3.5,1.12),'vit':(1.5,1.1),'de':(0,1.1),'chip':(2.5,1.08),'me':(-.5,1.06)}
# người, chữ hiện (| là chỗ ngắt phụ đề), lặng trước câu, bản thu
D=[('ga','Đứng yên nha,|tao khui sim xíu!',.06,0),('mic','Á!|Chọc vô lỗ tai tui rồi!',.5,0),('ga','Ủa, điện thoại|biết la?',.22,0),('vit','Lỗ sim ở bên hông mà,|chọc nhầm rồi!',.12,0),('ga','Vậy cái lỗ kế|camera này,|để làm gì?',.2,0),('de','Chui vô coi là biết.',.45,0),
('de','Giới thiệu, đây là|mic sau lưng.',1.75,0),('mic','Chào! Tui chuyên nghe|chuyện sau lưng.',.16,0),('vit','Ủa, dưới đáy máy|có mic rồi mà?',.3,0),('de','Mic dưới thì sát miệng.|Tiếng mình, tiếng xe,|tiếng karaoke,|nó nghe hết.',.28,0),('de','Mic sau ở xa miệng,|nên nghe tiếng ồn|là chính.',.3,0),
('chip','Đưa đây! Ồn nào|giống nhau, tui xóa.',.4,0),('de','Xóa xong, còn lại|đúng giọng mình.',.45,0),('me','Alo, nghe rõ lắm rồi.|Về rửa chén!',.55,0),('ga','Trời ơi! Biết vậy,|chọc luôn cho rồi!',.5,4),('de','Đừng. Chọc là nó|điếc thiệt đó.',.25,0),('ga','Một cái thôi.',.3,0)]
CH=json.load(open(V+'/chon.json')) if os.path.exists(V+'/chon.json') else {}
def doc(f):w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
T=0;ra=[];mix=np.zeros(R*80)
for k,(n,s,g,l) in enumerate(D):
    p,te=C[n];l=CH.get(str(k),l);o=f'{V}/x{k:02d}.wav';loc=',highpass=f=420,lowpass=f=3300,acompressor=threshold=-20dB:ratio=5' if n=='me' else ''
    sp.run(['ffmpeg','-v','error','-y','-i',f'{V}/{k:02d}-{n}-{l}.wav','-af',f'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,rubberband=pitch={2**(p/12)}:tempo={te}:formant=shifted{loc},loudnorm=I=-16:TP=-2,aresample=48000','-ac','1','-c:a','pcm_s16le',o],check=True)
    a=doc(o);T+=g;i=int(T*R);mix[i:i+len(a)]+=a;d=len(a)/R
    h=R//60;e=np.array([np.sqrt((a[j*h:j*h+h*2]**2).mean()) for j in range(int(d*60))]);e=e/max(1e-6,np.percentile(e,92));co=e>.16
    # chia tiếng theo phần có giọng, nặng nhẹ theo số chữ cái
    tu=[w for w in re.split(r'[ |]+',s)];nang=np.array([1.7 if w.lower().strip('.,!?')in('camera','karaoke') else 1+.05*len(w)+(.45 if w[-1] in ',.!?' else 0) for w in tu]);luy=np.cumsum(co)/max(1,co.sum());moc=np.concatenate([[0],np.cumsum(nang)/nang.sum()]);gi=[float(np.searchsorted(luy,min(m,.9999)))/60 for m in moc]
    ra.append(dict(n=n,s=s,t=round(T,3),d=round(d,3),tu=[[w,round(T+gi[j],3),round(T+gi[j+1],3)] for j,w in enumerate(tu)],e=[round(float(min(1.15,x)),2) for x in e]));T+=d
T+=.42;mix=mix[:int(T*R)];w=wave.open(RA,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes());w.close()
os.makedirs(G+'/lo-mic',exist_ok=True);open(G+'/lo-mic/thoai.js','w').write('const DAI='+str(round(T*60)/60)+',TH='+json.dumps(ra,ensure_ascii=False)+';\n')
print('dài',round(T,2));[print(k,x['n'],x['t'],round(x['t']+x['d'],2),x['s']) for k,x in enumerate(ra)]
