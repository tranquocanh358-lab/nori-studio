import subprocess as sp,json,numpy as np,soundfile as sf
C={'de':(1.5,.98,'BÉ DÊ','F2C14E'),'vit':(4.5,1.08,'VỊT LẠCH','7FD8FF'),'trau':(-2.6,.95,'TRÂU ĐÔ','C9A28A'),'ga':(1.5,1.08,'GÀ CỒ','FF7A59'),'rua':(-1.5,.86,'BÀ RÙA','9BD68A')}
D=[('vit','Thôi, thôi! Nghỉ!|Cái ván này nó ghét tao.',.5),('de','Bốn mươi bảy.',.7),('vit','Bốn mươi bảy cái gì?',.2),('de','Bốn mươi bảy lần té.|Mà có đúng hai kiểu.|Thiếu sáng tạo.',.35),('trau','Xin lỗi, cho Trâu hỏi.|Té, có đau không?',.5),('vit','Đau chớ sao không!',.12),('ga','Tránh ra! Gà Cồ đây!|Coi anh biểu diễn nè!',.25),('de','Kiểu thứ ba.',2.0),('rua','Trà đá, không con?',.8)]
R=48000; T=.4; ra=[]; mix=np.zeros(R*40); rng=np.random.default_rng(3)
for k,(n,s,g) in enumerate(D):
    p,te,_,_=C[n]; o=f'x{k}.wav'
    sp.run(['ffmpeg','-v','error','-y','-i',f'c{k}-{n}.wav','-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,rubberband=pitch={2**(p/12)}:tempo={te}:formant=shifted,loudnorm=I=-16:TP=-2,aresample=48000','-ac','1',o],check=True)
    a,_r=sf.read(o); T+=g; i=int(T*R); mix[i:i+len(a)]+=a; ra.append(dict(n=n,s=s,t=T,d=len(a)/R)); T+=len(a)/R
    if n=='ga':   # Gà lao đi, trượt, đổ rầm, cái mâm xoay leng keng
        z=T; w=int(.7*R); t=np.arange(w)/R; mix[int(z*R):int(z*R)+w]+=np.cumsum(rng.normal(0,1,w))*0+rng.normal(0,.05,w)*(t/.7)**2
        for b,f,am,de in((.72,70,.8,.18),(.74,140,.35,.12)): q=int(.6*R);t=np.arange(q)/R;j=int((z+b)*R);mix[j:j+q]+=am*np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*30)))*np.exp(-t/de)
        q=int(.12*R);j=int((z+.72)*R);mix[j:j+q]+=rng.normal(0,.35,q)*np.exp(-np.arange(q)/R/.03)
        for m in range(9):
            j=int((z+1.0+.11*m*(1-.045*m))*R);q=int(.15*R);t=np.arange(q)/R;mix[j:j+q]+=.09*(1-m/11)*(np.sin(2*np.pi*2310*t)+.6*np.sin(2*np.pi*3720*t))*np.exp(-t/.035)
T+=.9; mix=mix[:int(T*R)]; mix/=max(1,abs(mix).max()/.89); sf.write('canh.wav',mix,R); json.dump(ra,open('canh.json','w'),ensure_ascii=False)
F='/home/user/nori-studio/marketing/video-3d/src/phong/dela.ttf'
import os; F=F if os.path.exists(F) else sp.getoutput('find /home/user/nori-studio /tmp/claude-0/s/851725501600/scratchpad -name "*dela*.ttf" | head -1'); print('phông',F)
fl=[]
for k,x in enumerate(ra):
    c=C[x['n']]; e=f"between(t,{x['t']:.2f},{x['t']+x['d']+.12:.2f})"; L=x['s'].split('|')
    for i,l in enumerate([c[2]]+L):
        open(f's{k}{i}.txt','w').write(l); fl.append(f"drawtext=fontfile={F}:textfile=s{k}{i}.txt:fontcolor=0x{c[3] if i==0 else 'FFFFFF'}:fontsize={64 if i==0 else 58}:x=(w-tw)/2:y={760+ (0 if i==0 else 40)+i*92}:enable='{e}'")
sp.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=0x2B2140:s=1080x1920:r=30:d={T:.2f}','-i','canh.wav','-af','acompressor=threshold=-22dB:ratio=3:attack=5:release=80:makeup=9dB,alimiter=limit=0.8:level=false','-vf',','.join(fl),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','192k','-shortest','thu-giong.mp4'],check=True); print(round(T,1),'giây'); [print(x['n'],round(x['t'],2),round(x['d'],2)) for x in ra]
