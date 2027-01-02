// Tập "Cái lỗ cạnh camera", bản tô hủ tiếu, dựng theo phác Raphael. Mọi mốc bám giờ thoại trong thoai.js
const W=1080,H=1920,M=TH.map(x=>x.t),Z=TH.map(x=>x.t+x.d),tuG=(k,chu)=>{const w=TH[k].tu.find(w=>w[0].toLowerCase().startsWith(chu));return w?w[1]:M[k]};
const lx=(t,ds,w=13,z=.52)=>{let v=ds[0][1];for(let i=1;i<ds.length;i++){const u=t-ds[i][0];if(u<=0)break;const d=w*Math.sqrt(1-z*z);v+=(ds[i][1]-ds[i-1][1])*(1-Math.exp(-z*w*u)*(Math.cos(d*u)+z*w/d*Math.sin(d*u)))}return v};
const e_=(k,t)=>{const a=TH[k].e,f=(t-M[k])*60+1.5;if(f<0||f>=a.length-1)return 0;const i=Math.floor(f);return tron(a[i],a[i+1],f-i)};
const RO={a:.5,ă:.5,â:.4,e:.9,ê:.9,i:1,y:1,o:-.2,ô:-.5,ơ:.2,u:-.9,ư:.4};
const noi=(n,t)=>{for(let k=0;k<TH.length;k++)if(TH[k].n==n&&t>M[k]-.05&&t<Z[k]+.05){let r=0;const w=TH[k].tu.find(w=>t>=w[1]-.03&&t<w[2]);if(w){const q=w[0].toLowerCase().normalize('NFD').replace(/[\u0300\u0301\u0303\u0309\u0323]/g,'').normalize('NFC').match(/[aăâeêiyoôơuư]/);q&&(r=RO[q[0]]||0)}return{mo:kep(Math.pow(e_(k,t),.8)*.95),rong:r,cuoi:.5}}return{mo:0,cuoi:.5}};
const chop=(t,i)=>{const k=2.7+hat(i)*1.3,u=(t+hat(i,2)*k)%k;return u<.16?Math.sin(u/.16*Math.PI):0};
const tho=(t,i)=>Math.sin(t*3.1+i*1.7)*.012,M2=(t,i,mi=0)=>Math.max(mi,chop(t,i));
const cam=(x,y,z,r,f)=>{c.save();c.translate(540,960);c.rotate(r||0);c.scale(z,z);c.translate(-x,-y);f();c.restore()};
const rung=(t,t0,b,d=.4)=>{const u=t-t0;if(u<0||u>d)return[0,0];const k=b*(1-u/d)**2;return[Math.sin(u*71)*k,Math.cos(u*83)*k]};
const doc=(y0,y1,...m)=>{const g=c.createLinearGradient(0,y0,0,y1);m.forEach((x,i)=>g.addColorStop(i/(m.length-1),x));return g};
const tia=(x,y,a,n,r0=0)=>{c.fillStyle=a;for(let i=0;i<n;i++){const q=r0+i*Math.PI*2/n;c.beginPath();c.moveTo(x,y);c.arc(x,y,2400,q,q+Math.PI/n);c.fill()}};
const toi=(a=.42)=>{const g=c.createRadialGradient(540,900,560,540,960,1260);g.addColorStop(0,'rgba(20,8,40,0)');g.addColorStop(1,`rgba(20,8,40,${a})`);c.fillStyle=g;c.fillRect(0,0,W,H)};
// ---------- đồ vật ----------
function ly(x,y,s=1){nhom(x,y,s,0,()=>{const p=P('M-34,-92 L34,-92 L26,0 L-26,0Z');c.fillStyle='rgba(255,255,255,.5)';c.fill(p);c.fillStyle='#d98f2b';c.fill(P('M-31,-66 L31,-66 L25,-3 L-25,-3Z'));c.fillStyle='rgba(255,255,255,.65)';c.fill(R(-20,-62,22,20,5));c.fill(R(0,-46,22,20,5));net(p,8);net('M-20,-54 L-15,-14',6,'rgba(255,255,255,.7)')})}
const ghe=(x,y,s=1,m='#f0484e')=>nhom(x,y,s,0,()=>{for(const k of[-1,1])khoi(P(`M${k*52},-96 L${k*72},0 L${k*48},0 L${k*30},-96Z`),m,{b:'#b92a3c'});khoi(R(-80,-116,160,32,14),m,{b:'#b92a3c',bx:0,by:-10,l:'#ff9a94',lx:0,ly:5})});
const ban=(x,y)=>nhom(x,y,1,0,()=>{for(const k of[-1,1])khoi(P(`M${k*170},0 L${k*190},180 L${k*154},180 L${k*132},0Z`),'#2f7fd6',{b:'#1f5aa3'});khoi(R(-230,-26,460,52,22),'#4a9df0',{b:'#2f74c0',bx:0,by:-14,l:'#a9d6ff',lx:0,ly:6})});
function hem(t){ // quán trà đá đầu hẻm
 c.fillStyle=doc(0,760,'#62c6ee','#bfeaf6');c.fillRect(-500,-400,2100,1400);for(const[x,y,s]of[[130,150,1],[820,90,1.3]])nhom(x+Math.sin(t*.2)*12,y,s,0,()=>{c.fillStyle='#fff';for(const q of[[0,0,46],[52,-14,58],[112,2,42]])c.fill(E(...q));c.fill(R(-40,0,190,44,22))});
 khoi(P('M-500,330 L330,330 L330,1160 L-500,1160Z'),doc(330,1160,'#ffd76a','#f7a94e'),{lw:10});khoi(P('M330,250 L1600,250 L1600,1160 L330,1160Z'),doc(250,1160,'#58c7b8','#2f9a97'),{lw:10});
 khoi(P('M-520,330 L360,330 L330,262 L-520,262Z'),'#e2574c',{b:'#b23a3c',by:-18,bx:0});for(let i=-5;i<4;i++)net(`M${i*96+20},266 L${i*96+30},328`,7);
 // cửa sổ chớp, chậu cây
 khoi(R(40,440,230,270,14),'#fff3d0',{lw:10});khoi(R(62,462,186,226,6),'#2b5f88',{lw:8});for(const k of[0,1])nhom(62+k*96,462,1,0,()=>{khoi(R(0,0,90,226,6),'#3f8fd0',{b:'#2a68a0',lw:8});for(let j=0;j<7;j++)net(`M14,${26+j*29} h62`,7,'#245a8c')});khoi(R(30,712,250,26,8),'#c9744a',{lw:8});for(const[x,m]of[[90,'#ff6fa0'],[150,'#ffd23f'],[214,'#ff6fa0']]){net(`M${x},712 q-8,-30 ${Math.sin(t*1.6+x)*6},-52`,8,'#2b7a4b');c.fillStyle=K;c.fill(E(x+Math.sin(t*1.6+x)*6,654,23));c.fillStyle=m;c.fill(E(x+Math.sin(t*1.6+x)*6,654,16))}
 // cửa cuốn, bảng
 khoi(R(640,520,420,640,10),'#e9eef7',{lw:10});for(let j=0;j<14;j++)net(`M650,${560+j*44} h400`,6,'#b3bdd2');khoi(R(600,470,500,62,14),'#7b6bd0',{b:'#5747a6',bx:0,by:-12});
 nhom(840,388,1,Math.sin(t*1.3)*.012,()=>{net('M-150,-150 V-50 M150,-150 V-50',7);khoi(R(-210,-64,420,128,22),'#ffefc2',{b:'#e6c380',bx:-8,by:-10});c.font='900 78px B';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#d8383f';c.fillText('TRÀ ĐÁ',0,6)});
 net('M-500,180 Q300,280 1600,120 M-500,210 Q420,330 1600,170',6,'#3a2e55');
 // nền gạch
 c.fillStyle=doc(1150,1920,'#a99bd0','#6c5ea0');c.fillRect(-500,1150,2100,1400);net('M-500,1152 H1600',10);c.globalAlpha*=.5;for(let i=-9;i<10;i++)net(`M${540+i*120},1152 L${540+i*330},2300`,6,'#54468a');for(const y of[1216,1310,1440,1630,1900])net(`M-500,${y} H1600`,6,'#54468a');c.globalAlpha*=2;
 const g=c.createLinearGradient(0,300,900,1500);g.addColorStop(0,'rgba(255,240,180,.38)');g.addColorStop(.5,'rgba(255,240,180,0)');c.fillStyle=g;c.fillRect(-500,250,2100,1700)}
const song=(x,y,s,t,m='#ffd23f',a=1)=>nhom(x,y,s,0,()=>{for(let i=-3;i<4;i++){const h=(26+54*Math.abs(Math.sin(t*9+i*1.1))*(1-Math.abs(i)*.16))*a+6;net(`M${i*26},${-h} V${h}`,26);}for(let i=-3;i<4;i++){const h=(26+54*Math.abs(Math.sin(t*9+i*1.1))*(1-Math.abs(i)*.16))*a+6;net(`M${i*26},${-h} V${h}`,14,m)}});
const bip=(x,y,s,r=0)=>nhom(x,y,s,r,()=>{const p=new Path2D();for(let i=0;i<20;i++){const q=i*Math.PI/10,d=i&1?64:92;p[i?'lineTo':'moveTo'](Math.cos(q)*d*1.15,Math.sin(q)*d)}p.closePath();khoi(p,'#ff4b4f',{b:'#c9283c',bx:-8,by:-8,lw:9});chu('BÍP',0,3,46)});
const not_=(x,y,s,r=0)=>nhom(x,y,s,r,()=>{khoi(E(0,0,78),'#a06bff',{b:'#7443d0',bx:-9,by:-9,lw:9});net('M-22,30 V-36 L30,-48 V18',13,'#fff');c.fillStyle='#fff';c.fill(E(-34,32,17,13,-.4));c.fill(E(18,20,17,13,-.4))});
const xe=(x,y,s,t)=>nhom(x,y,s,Math.sin(t*40)*.006,()=>{for(const k of[-118,128]){khoi(E(k,-44,46),'#3a3050',{lw:10});khoi(E(k,-44,20),'#e9eef7',{lw:7})}khoi(P('M-150,-76 C-150,-130 -90,-150 -50,-146 L-36,-92 L40,-92 L92,-210 L134,-206 L150,-90 C120,-112 84,-90 80,-52 L-66,-52 C-74,-92 -120,-100 -150,-76Z'),'#ff5a5f',{b:'#c9283c',l:'#ffa39d'});khoi(R(-130,-172,120,34,16),'#3a3050',{lw:9});net('M104,-206 L84,-250 L52,-252',13);khoi(E(138,-176,20),'#fff6b0',{lw:8});for(const k of[0,1])mat(-70+k*52,-104,19,21,{x:.5,mi:.25},'#ff5a5f')});
const loa=(x,y,s,t)=>nhom(x,y,[s*(1+Math.sin(t*16)*.025),s*(1-Math.sin(t*16)*.025)],0,()=>{net('M-52,-320 V-384 H52 V-320',14);khoi(R(-112,-326,224,312,26),'#4a3a78',{b:'#33265a',l:'#8a75c8'});for(const k of[-74,74])khoi(E(k,-12,20),'#1b1428',{lw:6});khoi(E(0,-96,74+Math.sin(t*16)*4),'#241a40',{lw:9});khoi(E(0,-96,44),'#ff5fa2',{lw:8,b:'#c93a7a'});for(const k of[-1,1])mat(k*40,-256,30,32,{mi:.4,goc:-.4},'#6a58a0');mieng(0,-204,{mo:.5+.5*Math.sin(t*12),rong:.6},.8);c.fillStyle=['#ff5a5f','#ffd23f','#5ce0c6'][Math.floor(t*6)%3];c.fill(R(-90,-310,180,12,6))});
// ---------- cảnh ----------
const gaNoi=(t,o)=>{const m=noi('ga',t);return ga({nen:tho(t,1),...o,mieng:m.mo>.05?m:{...m,...o.mieng},mat:{...o.mat,mi:M2(t,1,(o.mat||{}).mi)}})};
// A: nhìn từ trong lỗ ra, cây que đâm tới
const tD=M[1]-.3;
function A(t){const u=kep(t/tD),d=u*u*u,r=440+Math.sin(t*5)*5,[rx,ry]=rung(t,0,0);c.fillStyle='#120b1c';c.fillRect(0,0,W,H);
 c.save();c.translate(540+rx,800+ry);c.save();c.clip(E(0,0,r));c.fillStyle=doc(-440,440,'#7fd3f0','#d6f3f8');c.fillRect(-500,-500,1000,1000);nhom(-40-d*40,980+d*40,2.1+d*.25,0,()=>gaNoi(t,{dau:-.06+Math.sin(t*6)*.015,mat:{x:.45,y:.1,to:.5},matT:{mi:1,hi:1},matP:{mi:M2(t,1)*.9},may:{goc:.5},mayP:{cao:.9,goc:-.2},tt:[-210,-40,-20],tp:[210,-60,20],mieng:{mo:.12,rong:.5}}));c.restore();
 // que nhìn gần chính diện, cánh Gà cầm vòng que
 const q0=mem(u,0,.9),s=1.05+d*4.7,px=tron(96,0,q0),py=tron(120,0,q0),hx=tron(330,300,q0),hy=tron(318,300,q0)+Math.sin(t*7)*5;c.save();c.clip(E(0,0,r+d*600));
 nhom(hx,hy,1,0,()=>{net(E(34,34,46),44);net(E(34,34,46),24,'#c9d3e6')});const g=Math.atan2(hy-py,hx-px),nx=-Math.sin(g),ny=Math.cos(g),p=P(`M${px+nx*23*s},${py+ny*23*s} L${hx+nx*13},${hy+ny*13} L${hx-nx*13},${hy-ny*13} L${px-nx*23*s},${py-ny*23*s}Z`);khoi(p,'#b9c4d8',{b:'#8793ad',bx:0,by:-18,lw:11});khoi(E(px,py,24*s),'#eef3fa',{b:'#a9b5cb',bx:-5*s,by:-5*s,lw:11});c.fillStyle='#fff';c.fill(E(px-7*s,py-8*s,6*s,7*s));
 nhom(hx+30,hy+36,1.75,-.9,canh('#fffdf6','#d5cfe6'));c.restore();
 // vành lỗ
 const q=new Path2D();q.rect(-900,-1200,1800,2600);q.addPath(E(0,0,r));c.fillStyle='#1d1430';c.globalAlpha=1-mem(u,.82,1)*.0;c.fill(q,'evenodd');for(let i=0;i<5;i++){net(E(0,0,r+14+i*(64+i*16)),i?10:26,['#4b3a78','#3a2c62','#2f2352','#271c45','#20163a'][i])}c.restore();
 // que vọt qua vành khi chạm
 if(u>.8){const s2=1.05+d*4.7;c.save();c.translate(540,800);c.globalAlpha=mem(u,.8,.9);khoi(E(0,0,24*s2),'#eef3fa',{b:'#a9b5cb',bx:-5*s2,by:-5*s2,lw:12});c.restore()}}
const loSang=(t,t0)=>{const u=(t-t0)/.3;if(u<0||u>1)return;c.fillStyle=`rgba(255,255,255,${(1-u)**2*.95})`;c.fillRect(0,0,W,H)};
// B: quán, cả hội
function B(t){const t1=M[1]-.3,GN=M[1]+.55,[rx,ry]=rung(t,t1,26,.55),z=lx(t,[[0,1.36],[t1,1.36],[t1+.02,1.17],[M[2]-.1,1.24]],9,.8),ket=t<Z[1]+.05;
 cam(540+rx+lx(t,[[0,0],[GN-.1,-40],[M[2]-.1,50]],9,.8),925+ry,z,0,()=>{hem(t);ghe(930,1300);
  de({x:548,y:948,s:.56,nen:tho(t,3),mat:{mi:M2(t,3,.55),x:lx(t,[[0,0],[GN,-.7],[M[2],.7]])},may:{cao:lx(t,[[0,0],[M[2]+.3,.5]])},tt:[-120,-150,-20],tp:[60,-262+Math.sin(t*2)*4,60],them:()=>ly(74,-262,.9)});
  ban(540,1176);const k=ket?Math.sin(t*64)*12*(1-kep((t-M[1])/2.2)*.5):0;
  nhom(540+k,1152,1+lx(t,[[0,0],[t1,.1],[t1+.12,0]],20,.3),k*.004,()=>nhom(0,-310*.66,.66,0,()=>dt({sim:t>M[2]&&t<M[3]?1+((t*5)%1>.4):1,lo:9+(ket?4*Math.abs(Math.sin(t*30)):0)})));
  if(ket){const[x,y]=[540+LO[0]*.66+10,1152-310*.66-246*.66];for(let i=0;i<9;i++){const q=i/9*6.283+.3,d=46+((t*3+i*.37)%1)*34;net(`M${x+Math.cos(q)*d},${y+Math.sin(q)*d} L${x+Math.cos(q)*(d+40)},${y+Math.sin(q)*(d+40)}`,15);net(`M${x+Math.cos(q)*d},${y+Math.sin(q)*d} L${x+Math.cos(q)*(d+40)},${y+Math.sin(q)*(d+40)}`,8,'#fff')}}
  if(t>M[2]&&t<M[3]){const a=mem(t,M[2]+.1,M[2]+.3);c.save();c.globalAlpha=a;net(E(540-100,1010,44),24);net(E(540-100,1010,44+Math.sin(t*12)*4),13,'#ffe14d');c.restore()}
  const nh=lx(t,[[0,0],[t1,70],[t1+.28,0]],16,.6);
  gaNoi(t,{x:248,y:1370,s:.95,bay:nh,dau:lx(t,[[0,0],[t1,-.16],[GN,.07],[M[2],.0]]),nga:lx(t,[[0,0],[t1,-.14],[GN,.05]]),mat:{x:lx(t,[[0,.6],[M[2],.9]]),y:.1,to:t<GN?.38:.55},may:{cao:lx(t,[[0,0],[t1,1.3],[GN,.8],[M[2]+.4,.1]])},mieng:{mo:t<GN-.05?.55:0},tt:[-170,lx(t,[[0,-170],[t1,-330],[GN,-190]]),-20],tp:[lx(t,[[0,150],[t1,120],[GN,150]]),lx(t,[[0,-200],[t1,-360],[GN,-230]]),24],cam:()=>nhom(4,0,.72,.5,que),tayTruoc:['p']});
  const m=noi('vit',t);vit({x:834,y:1380,s:.95,f:-1,bay:nh*.5,nen:tho(t,5),dau:lx(t,[[0,0],[t1,.12],[M[2],-.06],[M[2]+.9,.05]]),mieng:m.mo>.05?m:{mo:t<GN-.1?.4:0},mat:{x:.7,y:.1,mi:M2(t,5,t>M[2]?.3:0)},may:{cao:lx(t,[[0,0],[t1,1],[M[2],.1]]),goc:t>M[2]?.5:0},tt:[-165,-170,-20],tp:[lx(t,[[0,150],[M[2]-.05,300]]),lx(t,[[0,-170],[t1,-310],[GN,-170],[M[2]-.05,-250]]),24],tayTruoc:['p']})});
 loSang(t,t1);toi()}
const nhan=(x,y,t,t0,s,co,m,r=-.04,o)=>{if(t>t0)the(s,x,y,co,m,{s:nay(t,t0,.42),r:r+Math.sin(t*2.2)*.008,...o})};
// C: cận cụm camera, câu hỏi chính
function C(t){const t0=M[3]-.15,z=lx(t,[[t0,.8],[t0+.01,1]],8,.75)+(t-t0)*.03;
 cam(540,960,z,0,()=>{c.fillStyle=doc(0,1920,'#ffd65c','#ff9b4a');c.fillRect(-300,-300,1700,2600);tia(540,760,'rgba(255,255,255,.16)',18,t*.05);
  nhom(540-10*3.5,760+246*3.5,3.5,lx(t,[[t0,.09],[t0+.02,0]],10,.5),()=>dt({sim:1,lo:10}));
  const a=lx(t,[[t0,0],[M[3]+.25,1]],14,.45),p=1+Math.sin(t*9)*.05;c.save();c.globalAlpha=kep(a);net(E(540,760,92*a*p),40);net(E(540,760,92*a*p),24,'#ff3b4e');c.restore();
  gaNoi(t,{x:84,y:2030,s:1.5,dau:-.04,mat:{x:.75,y:-.55,to:.5},may:{cao:lx(t,[[t0,.2],[tuG(3,'để'),1.1]])},tt:[-170,-150,-20],tp:[lx(t,[[t0,190],[t0+.1,258]],12,.6),lx(t,[[t0,-300],[t0+.1,-632]],12,.6)+Math.sin(t*8)*6,-46],cam:()=>nhom(0,0,.8,.2,que),tayTruoc:['p']});
  vit({x:1000,y:2050,s:1.35,f:-1,nen:tho(t,5),dau:-.06,mat:{x:.6,y:-.6,mi:M2(t,5,.1)},may:{cao:.6},mieng:{mo:0},tt:[-165,-170,-20],tp:[120,-200,20]})});
 nhan(540,300,t,tuG(3,'lỗ'),'Cái lỗ này?',92,'#fff');nhan(600,440,t,tuG(3,'để')+.05,'lật máy bạn lên coi',50,'#ffe14d',.03);toi(.3)}
// D: Bé Dê uống trà, rồi nhảy vô lỗ
const tJ=Z[4]+.12,tL=tJ+.5;
function D(t){const t0=M[4]-.3;
 if(t<tL-.12){const z=lx(t,[[t0,1.35],[t0+.01,1.5],[M[4],1.62]],9,.75),ng=lx(t,[[t0,0],[tJ-.12,.13],[tJ+.06,-.09]],18,.5),b=t>tJ?Math.max(0,(t-tJ)*2900):0;
  cam(540,1040,z,0,()=>{hem(t);ghe(540,1330,1.05);const m=noi('de',t),u=mem(t,M[4]-.28,M[4]-.05);de({x:540,y:1390,s:1.02,bay:b,nen:ng+tho(t,3),dau:lx(t,[[t0,-.05],[M[4],.06],[tJ-.1,0]]),mieng:m.mo>.05?m:{cuoi:.9},mat:{mi:M2(t,3,lx(t,[[t0,.75],[M[4],.42]])),x:lx(t,[[t0,0],[M[4]+.4,-.35]]),y:-.05},may:{cao:lx(t,[[t0,-.2],[M[4]+.1,.3]])},mayP:{cao:lx(t,[[t0,-.2],[M[4]+.5,1.1]])},tai:b?-.7:Math.sin(t*3)*.03,tt:[-150,-150,-24],tp:[lx(t,[[t0,70],[M[4]-.1,168]]),lx(t,[[t0,-330],[M[4]-.1,-235]]),34],them:()=>t<tJ&&0,tayTruoc:['p']});
   const gx=lx(t,[[t0,70],[M[4]-.1,168]]),gy=lx(t,[[t0,-330],[M[4]-.1,-235]]);if(!b)ly(540+gx*1.02,1390+gy*1.02+40,1.05);else ly(540+172,1390+Math.min(0,-240+((t-tJ)*60)**2*.45),1.05)})}
 else{const u=(t-tL+.12)/(M[5]-.62-tL+.12),z=.72*Math.pow(60,mem(u,.28,1)**1.35);
  cam(540,760,z,mem(u,.3,1)*.5,()=>{c.fillStyle=doc(0,1920,'#ffd65c','#ff9b4a');c.fillRect(-3000,-3000,7000,7000);tia(540,760,'rgba(255,255,255,.16)',18,t*.05);nhom(540-10*3.5,760+246*3.5,3.5,0,()=>dt({sim:1,lo:10}));
   const q=mem(u,0,.55),x=tron(980,540,q),y=tron(560,760,q)-Math.sin(q*Math.PI)*330,s=tron(.62,.03,mem(u,.1,.62));if(u<.66)nhom(x,y,1,q*6.6,()=>de({x:0,y:s*220,s,mat:{mi:.15},mieng:{mo:.6},may:{cao:1},tt:[-190,-330,-10],tp:[190,-330,10],tai:-.6}))})}
 toi(.3)}
// trong máy
function trong(t,sx=540,sy=430,sr=180){c.fillStyle=doc(-300,1920,'#2d1b5e','#43279a','#2a1a5c');c.fillRect(-800,-900,2700,3600);
 for(let i=0;i<16;i++){const x=-120+i*92+hat(i)*30,y=hat(i,3)*700+200,L=300+hat(i,5)*500,d=hat(i,7)>.5?70:-70,p=P(`M${x},${y-500} V${y} l${d},70 V${y+L}`);net(p,12,'rgba(120,90,230,.55)');const u=((t*.5+hat(i,9))%1);c.save();c.setLineDash([46,3000]);c.lineDashOffset=-u*(L+620);net(p,12,['#5ce0c6','#ffd23f','#ff7bb0'][i%3]);c.restore();khoi(E(x+d,y+70+L,15),'#ffd23f',{lw:6})}
 for(const[x,y,w,h]of[[40,760,170,110],[880,640,190,130],[60,1040,120,80]]){khoi(R(x,y,w,h,14),'#1f1445',{lw:8,l:'#5a44a8',lx:5,ly:5});for(let i=0;i<4;i++)khoi(R(x+18+i*(w-36)/4,y+h,14,20,4),'#ffd36b',{lw:5})}
 const g=c.createLinearGradient(0,sy,0,1400);g.addColorStop(0,'rgba(255,246,200,.62)');g.addColorStop(1,'rgba(255,246,200,.04)');c.fillStyle=g;c.fill(P(`M${sx-sr},${sy} L${sx+sr},${sy} L${sx+sr+230},1420 L${sx-sr-230},1420Z`));
 c.fillStyle=doc(1300,1920,'#ffc94d','#c77a1e');const p=P('M-800,1330 Q540,1230 1900,1330 V2700 H-800Z');c.fill(p);net(p,12);c.save();c.clip(p);for(let i=0;i<7;i++)net(`M-800,${1420+i*i*18+i*40} Q540,${1320+i*i*18+i*40} 1900,${1420+i*i*18+i*40}`,7,'rgba(140,70,10,.35)');c.restore();
 khoi(E(sx,sy,sr+34),'#6a50c0',{b:'#4a3594',lw:12});}
const lo=(t,sx,sy,sr,f)=>{c.save();c.clip(E(sx,sy,sr));c.fillStyle=doc(sy-sr,sy+sr,'#7fd3f0','#d8f4fa');c.fillRect(sx-sr,sy-sr,2*sr,2*sr);f?f():nhom(sx+Math.sin(t*.4)*30,sy+30,.8,0,()=>{c.fillStyle='#fff';for(const q of[[0,0,46],[52,-14,58],[112,2,42]])c.fill(E(...q))});c.restore();net(E(sx,sy,sr),12)};

// ---------- phở, hành, vợt ----------
const hanh=(x,y,s,r=0,mat_)=>nhom(x,y,s,r,()=>{for(const[q,h]of[[-.42,104],[.4,110],[0,128]])nhom(0,10,1,q,()=>{khoi(P(`M-13,0 L-15,${-h} L0,${-h+14} L15,${-h} L13,0Z`),'#3fc06a',{b:'#24894a',bx:-7,by:0,lw:8})});khoi(P('M-26,0 C-34,40 -22,62 0,64 C22,62 34,40 26,0 Q0,-12 -26,0Z'),'#f6ffe9',{b:'#c8dcb2',bx:-7,by:-7,lw:8});net('M-8,62 l-5,16 M4,64 l2,16',5);if(mat_){for(const k of[-1,1])mat(k*17,16,15,17,{mi:.3,goc:-.6},'#cfe8b4');net('M-34,-14 L-6,0 M34,-14 L6,0',8);net('M-11,48 Q0,36 11,48',6)}});
const khuc=(x,y,r,s=1)=>nhom(x,y,s,r,()=>{khoi(R(-17,-9,34,18,7),'#3fc06a',{lw:6,b:'#24894a',bx:0,by:-5});c.fillStyle='#c9f5c0';c.fill(E(12,0,4,6))});
// tô phở. ph: lượng phở, ha: lượng hành 0..1
const to=(x,y,s,t,o={})=>nhom(x,y,s,o.r||0,()=>{const q=E(0,-88,196,58);
 if(o.khoi!==0){c.save();c.globalAlpha*=.8;for(const k of[-1,0,1]){const a=Math.sin(t*2.2+k)*14;net(`M${k*66},-130 q${20+a},-40 0,-78 q${-22-a},-38 4,-76`,11,'rgba(255,255,255,.8)')}c.restore()}
 khoi(P('M-208,-92 C-196,24 -112,86 -64,92 L-58,112 L58,112 L64,92 C112,86 196,24 208,-92Z'),'#fff6e2',{b:'#d9c4a0',bx:-22,by:-16,l:'#fff',lw:12});net('M-164,-4 Q0,74 164,-4',13,'#3ab7c8');net('M-140,22 Q0,92 140,22',5,'#3ab7c8');
 khoi(E(0,-92,210,66),'#fff6e2',{lw:12});c.save();c.clip(q);c.fillStyle='#e9a24a';c.fill(q);const ph=o.ph??1,ha=o.ha||0;
 if(ph>0){c.save();c.globalAlpha*=ph;for(let i=0;i<7;i++){const y0=-122+i*13;net(`M-180,${y0} q30,-16 60,0 t60,0 t60,0 t60,0 t60,0 t60,0`,13,'#c98b3c');net(`M-180,${y0} q30,-16 60,0 t60,0 t60,0 t60,0 t60,0 t60,0`,8,'#fff3cf')}c.restore();for(const[a,b]of[[-78,-100],[2,-74],[84,-104]])nhom(a,b,ph,0,()=>khoi(E(0,0,38,17),'#f3b7a4',{lw:7,b:'#cf7f6c',bx:-4,by:-5}));for(const[a,b,g]of[[-34,-112,.3],[44,-104,-.4]])nhom(a,b,ph,g,()=>{const q=P('M-24,10 C-26,-20 20,-26 24,8');net(q,26);net(q,15,'#ff8a5c');net('M-10,-18 l3,12 M8,-17 l-2,12',4,'#fff')})}c.restore();
 for(let i=0;i<22;i++)if(i/22<ha){const a=hat(i,3)*6.28,d=Math.sqrt(hat(i,5));khuc(Math.cos(a)*d*158,-94+Math.sin(a)*d*40-(ha>1?hat(i,8)*50*(ha-1):0),hat(i,9)*3,1.25)}
 o.them&&o.them();c.save();c.clip(P('M-240,-92 L240,-92 L240,140 L-240,140Z'));net(P('M-208,-92 A208,62 0 0 0 208,-92'),12);c.restore()});
// sợi phở bay từ miệng tới tô, chạy liên tục
const soi=(x0,y0,x1,y1,be,t,k=1)=>{if(k<=0)return;const q=cong(x0,y0,x1,y1,be);for(const[w,m]of[[15,'#b97f35'],[9,'#fff3cf']])for(let i=-2;i<3;i++){const p=new Path2D();for(let j=0;j<=24*k;j++){const u=j/24,v=1-u,x=v*v*q[0]+2*v*u*q[2]+u*u*q[4],y=v*v*q[1]+2*v*u*q[3]+u*u*q[5];const d=i*13*(1-.35*u)+Math.sin(u*16-t*15+i)*6;p[j?'lineTo':'moveTo'](x+d*.5,y+d)}net(p,w,m)}};
const bayT=(x0,y0,x1,y1,be,t,t0,n,f,v=1.15)=>{if(t<t0)return;for(let i=0;i<n;i++){const w=(t-t0)*v-i/n;if(w<0)continue;const u=w%1,q=cong(x0,y0,x1,y1,be),z=1-u;f(z*z*q[0]+2*u*z*q[2]+u*u*q[4],z*z*q[1]+2*u*z*q[3]+u*u*q[5],Math.min(1,u*5,(1-u)*6),u*7+i)}};
const mu=()=>{khoi(P('M-88,-6 C-150,-30 -142,-116 -74,-112 C-60,-166 50,-172 70,-116 C140,-124 152,-34 90,-6Z'),'#fff',{b:'#d4d2e8',bx:-14,by:-12,lw:10});khoi(R(-92,-22,184,50,12),'#fff',{b:'#d4d2e8',bx:0,by:-10,lw:10});net('M-34,-34 V-78 M30,-34 V-80',7,'#b9b6d6')};
const vot=(ha,t)=>{net('M0,0 L0,-150',24);net('M0,0 L0,-150',12,'#ffc62e');khoi(E(0,-196,70,54),'#cfe9f2',{b:'#94bdcc',lw:10});c.fillStyle='rgba(40,80,110,.45)';for(let i=-2;i<3;i++)for(let j=-1;j<2;j++)c.fill(E(i*22+(j&1)*8,-196+j*20,5));for(let i=0;i<9;i++)if(i/9<ha)khuc((hat(i,2)-.5)*96,-212+(hat(i,4)-.5)*40,hat(i,6)*3,1.1)};
const no_=(x,y,t,t0,n=10,R0=150,m='#fff')=>{const u=(t-t0)/.34;if(u<=0||u>=1)return;const e=1-(1-u)**3;for(let i=0;i<n;i++){const a=i*6.283/n+.2,d0=R0*(.3+e*.5),d1=R0*(.45+e);net(`M${x+Math.cos(a)*d0},${y+Math.sin(a)*d0} L${x+Math.cos(a)*d1},${y+Math.sin(a)*d1}`,20*(1-u)+3);net(`M${x+Math.cos(a)*d0},${y+Math.sin(a)*d0} L${x+Math.cos(a)*d1},${y+Math.sin(a)*d1}`,11*(1-u)+1,m)}};
// F: rớt vô máy, Mic tự giới thiệu
function F(t){const t0=M[5]-.62,tc=M[5]-.1,hg=tuG(5,'hóng'),z=lx(t,[[t0,1.02],[M[5],1.2],[hg-.1,1.5]],9,.8),[rx,ry]=rung(t,tc,18);
 cam(540+rx+lx(t,[[t0,0],[M[5],60],[hg-.1,170]],9,.85),lx(t,[[t0,960],[hg-.1,1130]],9,.85)+ry,z,0,()=>{trong(t,540,430,190);lo(t,540,430,190,0);
  const roi=t<tc?Math.max(0,1100*((tc-t)/.52)):0;de({x:270,y:1400,s:.9,bay:roi,nen:lx(t,[[t0,-.06],[tc,.32],[tc+.1,0]],22,.35)+tho(t,3),tai:t<tc?-.9:lx(t,[[tc,-.9],[tc+.01,0]],11,.25),dau:lx(t,[[t0,0],[M[5]+.2,.07]]),mieng:noi('de',t),mat:{mi:M2(t,3,t<tc?.1:.42),x:.7},may:{cao:lx(t,[[t0,.8],[tc+.2,0]])},mayP:{cao:lx(t,[[t0,.8],[hg,1]])},tt:[t<tc?-190:-150,lx(t,[[t0,-330],[tc,-150]]),-20],tp:[t<tc?190:150,lx(t,[[t0,-330],[tc,-150]]),26]});
  const m=noi('mic',t),v=t>hg-.06?1:0;mic({x:740,y:1400,s:1.3+.12*v,bang:1,nen:tho(t,7)*1.5+lx(t,[[t0,0],[tc,.16],[tc+.12,0],[hg-.1,.14],[hg,-.06],[hg+.2,0]],20,.35),bay:Math.abs(Math.sin(t*10))*30*(t>M[5]&&t<Z[5]),tai:lx(t,[[t0,0],[M[5],.5],[M[5]+.3,0],[hg-.05,-.5],[hg+.5,0]],18,.22)+(v?Math.sin(t*38)*.1:0),mieng:m.mo>.05?m:{cuoi:1},mat:{x:lx(t,[[t0,-.6],[hg-.1,.5],[hg+.25,-.5]]),mi:M2(t,7,lx(t,[[t0,0],[hg,.45]]))},may:{cao:lx(t,[[t0,.6],[hg,1]])},tp:[150,lx(t,[[t0,-60],[M[5]-.05,-235]])+Math.sin(t*16)*14,18]});
  if(v)for(let i=0;i<3;i++){const u=((t-hg)*1.7+i/3)%1;for(const k of[-1,1]){c.save();c.globalAlpha=1-u;const r=150+u*120;net(`M${740+k*(70+r)},${1160-60} q${k*40},60 0,120`,16);net(`M${740+k*(70+r)},${1160-60} q${k*40},60 0,120`,8,'#ffe14d');c.restore()}}});
 const u=(t-t0)/.34;if(u<1){const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,760,Math.max(0,u)**1.15*1500));c.fillStyle='#120b18';c.fill(p,'evenodd')}toi(.45)}
// P: giọng mày là phở, tiếng ồn là hành
const nen=(a,b,tt,y=760,d='rgba(255,255,255,.15)')=>{c.fillStyle=doc(0,1920,a,b);c.fillRect(-600,-600,2300,3200);tia(540,y,d,20,tt)};
function Pp(t){const a=M[6],p=tuG(6,'hủ')-.08,h=tuG(6,'hành')-.08,gi=tuG(6,'giọng'),on=tuG(6,'tiếng');
 cam(lx(t,[[a-.2,540],[gi,470],[on,610],[h+.25,540]],10,.85),lx(t,[[a-.2,1010],[a,960]],9,.8),lx(t,[[a-.2,1.3],[a-.15,1.02],[gi,1.12],[h+.25,1.0]],9,.8),0,()=>{nen('#7b55e0','#3d2691',t*.05,800);c.fillStyle='#2c1a70';const g=P('M-600,1300 Q540,1230 1700,1300 V2600 H-600Z');c.fill(g);net(g,12);
  de({x:540,y:1330,s:1.02,nen:tho(t,3)+lx(t,[[a,0],[p,.08],[p+.1,0],[h,.08],[h+.1,0]],20,.4),dau:lx(t,[[a,0],[gi,-.08],[on,.08],[h+.2,0]]),mieng:noi('de',t),mat:{mi:M2(t,3,.38),x:lx(t,[[a,0],[gi,-.8],[on,.8],[h+.3,0]]),y:.2},may:{cao:lx(t,[[a,.5],[gi,.1]])},mayP:{cao:lx(t,[[a,.5],[h,1.1]])},tt:[lx(t,[[a,-150],[p-.15,-215]]),lx(t,[[a,-160],[p-.15,-300],[p+.25,-250]]),-24],tp:[lx(t,[[a,150],[h-.15,215]]),lx(t,[[a,-160],[h-.15,-300],[h+.25,-250]]),24]});
  if(t>p)to(262,1235,nay(t,p,.4)*.98,t,{ph:1,ha:0,r:Math.sin(t*5)*.02});no_(262,1130,t,p,12,230,'#ffe14d');if(t>h){const s=nay(t,h,.4);hanh(760,1230,1.25*s,-.16+Math.sin(t*9)*.05);hanh(940,1230,1.25*s,.18+Math.sin(t*8)*.05);hanh(850,1210,1.75*s,Math.sin(t*12)*.06,1)}no_(850,1120,t,h,12,230,'#8ff0a4')});
 nhan(285,450,t,p,'giọng mày',74,'#ffe14d',-.05);nhan(815,450,t,h,'tiếng ồn',74,'#8ff0a4',.05);toi(.35)}
// G: tai dưới hốt nguyên tô, tai sau hốt toàn hành
function G(t){const a=M[7],b=M[8],kho=tuG(8,'khổ'),p2=mem(t,b-.28,b+.1),ho=tuG(7,'hốt');
 cam(lx(t,[[a-.2,430],[ho,500],[b-.28,720]],9,.85),lx(t,[[a-.2,930],[ho,1010],[b-.28,560],[kho,500]],9,.85),lx(t,[[a-.2,1.25],[a-.1,1.0],[ho,1.16],[b-.28,1.3],[kho-.05,1.72]],9,.85),0,()=>{nen('#ff8f8a','#ffc07a',t*.04,900);
  c.fillStyle='#d9617a';for(let i=0;i<12;i++){const h=180+hat(i,11)*330;c.fillRect(-260+i*150,1330-h,128,h);c.fillStyle='rgba(255,225,140,.65)';for(let j=0;j<h/70-1;j++)for(const k of[0,1])hat(i*7+j,k)>.4&&c.fillRect(-240+i*150+k*52,1350-h+j*66,28,34);c.fillStyle='#d9617a'}
  c.fillStyle=doc(1320,1920,'#5a4a86','#3c2f66');c.fillRect(-600,1324,2400,1200);net('M-600,1324 H1800',11);
  nhom(600,850,1,.12,()=>{khoi(R(-46,-380,92,760,40),'#7ad6e8',{b:'#4aa7c4',bx:-22,by:-10,lw:12,l:'#d3f7ff'});khoi(R(-60,-340,16,680,6),'#2a2140',{lw:7})});
  const L={mo:.45+.5*Math.abs(Math.sin(t*9)),rong:.5},x1=430,y1=1330;
  loa(960,1420,1.02,t);xe(700+Math.sin(t*30)*3,1790,1,t);
  ga({x:165,y:1470,s:1.36,dau:.1+Math.sin(t*9)*.02,nen:tho(t,1),mieng:L,mat:{x:.6,mi:M2(t,1,.05)},may:{cao:.4+.3*Math.sin(t*6)},tt:[-150,-150,-20],tp:[130,-130,30]});
  mic({x:x1,y:y1,s:.9,vang:1,kb:1,tai:Math.sin(t*16)*.14,nen:tho(t,7),bay:Math.abs(Math.sin(t*9))*14,mat:{x:0,y:-.6,mi:M2(t,9)},mieng:{mo:.7,rong:.5},may:{cao:.9},tt:[-150,-30,-10],tp:[150,-30,10]});
  const pr=mem(t,a-.1,a+.7);to(x1,y1+60,.82+.05*Math.sin(t*18)*.3,t,{ph:.35+.65*pr,ha:.15+.8*pr,khoi:0});
  soi(215,985,x1-60,y1-15,90,t);
  bayT(920,1290,x1+60,y1-30,150,t,a-.5,5,(x,y,s,r)=>hanh(x,y,.62*s,r),1.5);
  const x2=668,y2=510;mic({x:x2,y:y2,s:1.06,bang:1,kb:1,tai:lx(t,[[a,0],[b,0],[kho,-.55]],10,.5)+Math.sin(t*12)*.05,nen:tho(t,8)+lx(t,[[a,0],[kho,.1]]),dau:lx(t,[[a,0],[kho-.05,.12]]),mat:{x:lx(t,[[a,-.3],[kho,-.1]]),y:lx(t,[[a,.5],[kho,-.1]]),mi:M2(t,7,lx(t,[[a,.15],[b,.35],[kho,.58]]))},mieng:{mo:0,cuoi:-.9},may:{cao:.2,goc:-.7},tt:[-150,-30,-10],tp:[150,-30,10]});
  const q2=mem(t,b-.1,b+.8);to(x2,y2+52,.86,t,{ph:.12,ha:.35+.65*q2+.7*mem(t,b+.5,kho),khoi:0});bayT(1010,1130,x2+80,y2-40,120,t,b-.7,6,(x,y,s,r)=>hanh(x,y,.66*s,r),1.5);
  if(t>kho){c.save();c.globalAlpha=mem(t,kho,kho+.2);const u=((t-kho)*1.2)%1;khoi(P('M0,-26 C22,6 20,26 0,28 C-20,26 -22,6 0,-26Z',0),'rgba(0,0,0,0)',{lw:0});nhom(x2-74,y2-170+u*90,.9,0,()=>khoi(P('M0,-26 C22,6 20,26 0,28 C-20,26 -22,6 0,-26Z'),'#8fe3ff',{lw:7}));c.restore()}});
 if(t<b-.25)nhan(300,250,t,a+.05,'tai dưới',72,'#ffd23f',-.04);if(t>b)nhan(300,300,t,b+.05,'tai sau',72,'#cbb8ff',-.04);toi(.35)}
// X: bếp của Chíp
function X(t){const a=M[9],v=tuG(9,'vớt')-.1,b=M[10],gi=tuG(10,'giọng'),do_=tuG(10,'dở'),[rx,ry]=rung(t,v+.12,14);
 cam(540+rx+lx(t,[[a,0],[b,-40],[do_-.05,110]],9,.85),lx(t,[[a-.3,1000],[a-.28,960],[v,920],[do_-.05,900]],9,.85)+ry,lx(t,[[a-.3,1.2],[a-.28,1],[v,1.1],[b,1.04],[do_-.05,1.28]],9,.8),0,()=>{nen('#ffe9a8','#ffb95e',-t*.05,620,'rgba(255,255,255,.3)');
  for(let i=0;i<7;i++){nhom(-60+i*200,120,1,Math.sin(t*2+i)*.06,()=>{net('M0,-200 V0',8);khoi(R(-62,0,124,170,16),['#ff8f8a','#58c7b8','#ffd76a'][i%3],{b:'rgba(60,10,40,.22)',lw:9});net('M0,26 V140',8,'rgba(60,10,40,.45)')})}net('M-600,118 H1700',10);
  const m=noi('chip',t),sw=mem(t,v,v+.16)*(1-mem(t,v+.22,v+.5)),het=mem(t,v+.1,v+.34);
  chip({x:tron(540,330,mem(t,b-.25,b+.1)),y:1235,s:1.55,nen:tho(t,11)+lx(t,[[a-.3,.2],[a-.28,0],[v-.12,.12],[v,-.05],[v+.2,0]],16,.35),dau:lx(t,[[a,0],[v-.1,-.12],[v+.12,.1],[v+.5,0]],14,.5),mieng:m.mo>.05?m:{cuoi:1},mat:{x:lx(t,[[a,0],[b,.6]]),y:lx(t,[[a,.6],[v,-.5],[b,0]]),mi:M2(t,11)},may:{cao:lx(t,[[a,.1],[v,.9]]),goc:.3},tp:[lx(t,[[a,160],[v-.12,120],[v+.05,215]],16,.5),lx(t,[[a,-120],[v-.12,-20],[v+.05,-330],[v+.6,-200]],16,.5),20],cam:()=>nhom(0,0,.95,lx(t,[[a,-2.2],[v-.12,-2.6],[v+.05,-.3]],16,.55),()=>vot(t>v-.05?1-mem(t,v+.3,v+.6)*.5:0,t)),them:()=>nhom(0,-322,1.1,-.06+Math.sin(t*6)*.02,mu)});
  khoi(R(-700,1330,2500,900,10),'#c9744a',{b:'#8f4a2e',bx:0,by:0,l:'#ffb98a',lx:0,ly:12,lw:12});
  const sx=lx(t,[[a,540],[b-.2,450]],9,.85);to(sx,1292,1.18,t,{ph:1,ha:1-het*.86,khoi:het>.9?1:0,r:sw*.05});
  if(t>v+.05&&t<v+1.1)for(let i=0;i<14;i++){const u=(t-v-.05-hat(i,1)*.12)/.9;if(u>0&&u<1){const q=-1.57+(hat(i,2)-.5)*2.2,r=900*u;hanh(sx+Math.cos(q)*r*.9,1170+Math.sin(q)*r+900*u*u,.7,u*9+i)}}
  no_(sx,1150,t,v+.1,9,380,'#ffe14d');if(t>v+.5)for(let i=0;i<6;i++){const s=Math.max(0,Math.sin(t*5+i*2))*.9;nhom(sx-250+i*100,1150-Math.abs(i-2.5)*-30-60,s,0,()=>khoi(P('M0,-38 Q6,-6 38,0 Q6,6 0,38 Q-6,6 -38,0 Q-6,-6 0,-38Z'),'#fff',{lw:7}))}
  if(t>b-.3){const n=noi('de',t);de({x:tron(1400,800,nay(t,b-.28,.45)),y:1330,s:1.18,nen:tho(t,3),dau:lx(t,[[b,0],[gi,-.07],[do_,.09]]),mieng:n.mo>.05?n:{cuoi:t>Z[10]?1:.3},mat:{mi:M2(t,3,lx(t,[[b,.35],[do_,.6]])),x:lx(t,[[b,-.7],[do_,.2]]),y:lx(t,[[b,.5],[do_,0]])},may:{cao:.1},mayP:{cao:lx(t,[[b,.2],[do_,1.1]])},tt:[lx(t,[[b,-150],[b+.15,-215]]),lx(t,[[b,-160],[b+.15,-250]]),-24],tp:[140,-150,24]})}});
 if(t>gi)nhan(330,330,t,gi,'giọng mày',78,'#ffe14d',-.05);toi(.3)}
// V: Vịt không tin
function V(t){const a=M[11],th=tuG(11,'thử');cam(lx(t,[[a-.2,540],[th,600]],10,.8),lx(t,[[a-.2,960],[a,930]],9,.8),lx(t,[[a-.2,1.4],[a-.1,1.2],[th-.05,1.42]],10,.75),0,()=>{hem(t);const m=noi('vit',t);
  de({x:220,y:1330,s:.86,nen:tho(t,3),mat:{mi:M2(t,3,.5),x:.8},may:{cao:.2},tt:[-150,-150,-20],tp:[150,-150,20]});
  vit({x:620,y:1390,s:1.2,f:1,nen:tho(t,5)+lx(t,[[a-.2,.1],[a-.1,0],[th-.1,.08],[th,0]],18,.4),dau:lx(t,[[a,.07],[th,-.08]]),mieng:m,mat:{x:lx(t,[[a,-.7],[th,.2]]),mi:M2(t,5,lx(t,[[a,.5],[th,0]]))},may:{cao:lx(t,[[a,-.1],[th,1]])},mayP:{cao:1.1},tt:[lx(t,[[a,-200],[th,-165]]),lx(t,[[a,-260],[th,-180]]),-30],tp:[lx(t,[[a,160],[th-.08,205]]),lx(t,[[a,-170],[th-.08,-400]],15,.55),30],tayTruoc:['p'],them:()=>{if(t>th-.15)nhom(lx(t,[[a,160],[th-.08,205]]),lx(t,[[a,-170],[th-.08,-400]],15,.55)-40,.42,.12+Math.sin(t*40)*.03*(t>th+.25),()=>dt({sim:1,lo:12}))}})});toi(.3)}
// S: chia đôi, trên karaoke, dưới bếp của má
function S(t){const a=M[12],g=M[13],k=M[14],v=M[15],e=M[16],ph=t>v-.05,Y0=lx(t,[[a-.2,700],[a-.1,640],[g-.1,860],[k-.1,660],[v-.1,880],[e-.12,620]],10,.8),[rx,ry]=rung(t,e+.05,24,.6);
 // trên: karaoke
 c.save();c.beginPath();c.rect(0,0,W,Y0);c.clip();c.fillStyle=doc(0,900,'#3a1470','#12082e');c.fillRect(0,0,W,1000);['#ff4fa3','#3fd0ff','#ffe14d','#8dff8a'].forEach((m,i)=>{c.save();c.globalAlpha=.34;c.fillStyle=m;const q=Math.sin(t*2.6+i*1.7)*.5;c.translate(140+i*266,-60);c.rotate(q);c.fill(P('M-20,0 L20,0 L230,1300 L-230,1300Z'));c.restore()});
 nhom(540,70,1,t*1.5,()=>{});khoi(E(540,90,74),'#e6e0ff',{b:'#8d7fd6',lw:10});for(let i=-2;i<3;i++)net(`M${540+i*26},24 Q${540+i*34},90 ${540+i*26},156`,5,'#6a5bb8');for(let i=-1;i<2;i++)net(`M470,${90+i*34} H610`,5,'#6a5bb8');
 loa(110,960+Y0-860,1.2,t);loa(980,980+Y0-860,1.2,t+.2);
 const m=noi('ga',t),dy=Y0-860,hoang=t>v+.15;
 bayT(150,620+dy,470,560+dy,-80,t,a-1,4,(x,y,s,r)=>hanh(x,y,.6*s,r),1.3);bayT(940,640+dy,640,560+dy,80,t,a-1,4,(x,y,s,r)=>hanh(x,y,.6*s,r),1.3);
 ga({x:470,y:1090+dy,s:1.15,nen:tho(t,1)+Math.sin(t*11)*.015,dau:lx(t,[[a,-.05],[g,.08],[v,-.1]])+Math.sin(t*5.5)*.03,mieng:m.mo>.05?m:{mo:hoang?.7:0,cuoi:.8},mat:{x:lx(t,[[a,.5],[g,-.6],[g+.5,.6],[v+.1,.9]]),y:-.1,to:hoang?.34:.5,mi:M2(t,1,lx(t,[[a,.1],[g,.35],[v,0]]))},may:{cao:lx(t,[[a,.8],[g,.3],[v,1.3]]),goc:lx(t,[[a,-.4],[v,-.8]])},tt:[-170,-210+Math.sin(t*11)*12,-20],tp:[178,-372,36],cam:()=>nhom(0,-20,.4,.16,()=>dt({sim:1,lo:13})),tayTruoc:['p']});
 if(t<v)for(let i=0;i<2;i++){const u=(t*1.4+i*.5)%1;nhom(330,620+dy+u*110,.8*(1-u*.4),0,()=>khoi(P('M0,-26 C22,6 20,26 0,28 C-20,26 -22,6 0,-26Z'),'#8fe3ff',{lw:7}))}
 if(t>v-.25){const n=noi('vit',t),x=tron(1500,870,nay(t,v-.22,.34));vit({x,y:1120+dy,s:1.28,f:1,nga:-.14,dau:-.1,nen:lx(t,[[v-.2,-.08],[v+.05,.08],[v+.2,0]],20,.35),mieng:n.mo>.05?{...n,mo:Math.min(1,n.mo*1.3),rong:.8}:{cuoi:1},mat:{x:-.7,y:.1,mi:M2(t,5)},may:{cao:1.2},tt:[-190,-330,-30],tp:[170,-360,30]});if(n.mo>.05)soi(x-110,720+dy,690,640+dy,-30,t)}
 c.restore();
 // dưới: bếp má
 c.save();c.beginPath();c.rect(0,Y0,W,H);c.clip();c.translate(rx,ry);nhom(0,Y0-660,1,0,()=>{const g1=doc(600,1900,'#fff0cf','#ffd9a0');c.fillStyle=g1;c.fillRect(-60,500,1300,1600);for(let i=0;i<7;i++)for(let j=0;j<4;j++){c.fillStyle=(i+j)&1?'rgba(255,150,120,.16)':'rgba(255,255,255,.3)';c.fillRect(-20+i*160,660+j*160,160,160)}
  khoi(R(70,700,230,190,16),'#8fd6e8',{lw:10});net('M185,700 V890 M70,795 H300',9);khoi(R(770,730,240,18,8),'#c9744a',{lw:8});for(let i=0;i<3;i++)khoi(R(790+i*72,670,50,58,10),['#ff8f8a','#58c7b8','#ffd76a'][i],{lw:7});khoi(R(-60,1330,1300,900,10),'#c9744a',{b:'#8f4a2e',bx:0,by:0,l:'#ffb98a',lx:0,ly:12,lw:12})});
 const n=noi('me',t),gi=t>e-.1,dy2=lx(t,[[a-.2,0],[a-.1,-10],[g-.1,90],[k-.1,0],[v-.1,100],[e-.12,-20]],10,.8),nh=t>e&&t<e+.36?Math.sin((t-e)/.36*3.14)*80:0;
 ga({me:1,x:540,y:1590+dy2,s:lx(t,[[a,1.28],[e-.12,1.28],[e,1.5]],12,.6),bay:nh,nen:tho(t,13)+lx(t,[[a,0],[e-.1,.14],[e+.02,-.08],[e+.2,0]],18,.4),dau:lx(t,[[a,.05],[k,.0],[e,-.06]])+(t>k&&t<v?Math.sin(t*9)*.05:0),mieng:n.mo>.05?{...n,mo:gi?Math.min(1,n.mo*1.35):n.mo}:{cuoi:gi?-1:1,mo:t>v+.3&&!gi?.35:0},mat:{x:lx(t,[[a,.3],[k,0]]),y:0,to:lx(t,[[a,.56],[v+.35,.36]]),mi:M2(t,13,lx(t,[[a,.15],[k,.5],[v+.3,0]]))},may:{cao:lx(t,[[a,.5],[k,.8],[v+.3,1.2],[e,.1]]),goc:lx(t,[[a,0],[e-.05,1.1]],14,.6)},tt:[lx(t,[[a,-160],[e,-230]]),lx(t,[[a,-170],[e,-420]],15,.5),-26],tp:[178,-372,36],cam:()=>nhom(0,-20,.4,.16,()=>dt({sim:1,lo:13})),tayTruoc:['p']});
 // tô của má: lời xạo tới nơi sạch trơn
 const Yt=1480+dy2*.6,bayc=gi?Math.min(1,(t-e+.1)/.9):0;if(!gi)to(215,Yt,.66,t,{ph:mem(t,g,Z[13]),ha:0,khoi:t>Z[13]?1:0});
 if(t>g&&t<Z[13]+.2)soi(150,Y0-40,215,Yt-70,-60,t,mem(t,g,g+.25));if(t>v&&t<e)soi(150,Y0-40,215,Yt-70,-60,t,mem(t,v,v+.25));
 if(gi)for(let i=0;i<5;i++){const u=(t-e+.02)*1.1-i*.05;if(u>0)nhom([90,215,330,820,985][i],1430-Math.sin(Math.min(1,u)*3.14)*([620,420,760,700,520][i])+u*120,.8,(hat(i,3)-.5)*9*u,()=>i==1?to(0,0,.66,t,{ph:1,khoi:0}):khoi(P('M-104,-30 H104 Q92,26 34,30 H-34 Q-92,26 -104,-30Z'),['#fff','#ffe3ef','#dff3ff'][i%3],{b:'#bfc9e0',bx:0,by:-12,lw:9}))}
 c.restore();c.save();net(`M-20,${Y0} H1100`,26);net(`M-20,${Y0} H1100`,9,'#ffe14d');c.restore();
 if(t<g)nhan(200,Y0+90,t,a-.05,'má gọi',58,'#ffb3dc',-.04);if(t>k-.05&&t<v-.1)nhan(210,Y0+100,t,k,'im ru',66,'#fff',-.05);if(t>a+.15&&t<v)nhan(230,90,t,a+.2,'karaoke',58,'#ffe14d',-.05);toi(.22)}
// Y: đổi sim, nối về cảnh đầu
function Y(t){const a=M[17],d=tuG(17,'đổi'),cuoi=DAI-.42,vao=mem(t,cuoi,DAI-.14),z=lx(t,[[a-.2,1.4],[a-.1,1.14],[d-.08,1.36]],10,.8);
 cam(lx(t,[[a-.2,540],[d-.08,440]],9,.85),lx(t,[[a,940],[d-.08,930]],9,.85),z*(1+vao*.35),0,()=>{hem(t);const m=noi('ga',t);
  vit({x:900,y:1320,s:.86,f:-1,nen:tho(t,5),mieng:{cuoi:1},dau:-.06,mat:{x:-.9,y:-.6,mi:M2(t,5,.1)},may:{cao:.9},tt:[-60,-330,40],tp:[60,-330,-40]});
  de({x:700,y:1360,s:.86,nen:tho(t,3),mieng:{cuoi:1},mat:{mi:M2(t,3,.55),x:-.6},may:{cao:.2},tt:[-150,-150,-20],tp:[90,-250,60],them:()=>ly(104,-250,.95)});
  ga({x:330,y:1400,s:1.24,nen:tho(t,1)+lx(t,[[a-.1,.1],[a,0],[d-.1,.1],[d,0]],18,.4),bay:t>a&&t<a+.3?Math.sin((t-a)/.3*3.14)*60:0,dau:lx(t,[[a,.1],[d,-.05]]),mieng:m.mo>.05?m:{mo:0,cuoi:0},mat:{x:lx(t,[[a,.9],[d,.1]]),to:.44,mi:M2(t,1,lx(t,[[a,0],[d,.3]]))},may:{cao:.2,goc:.9},tt:[lx(t,[[a,-170],[d-.1,-190]]),lx(t,[[a,-250],[d-.1,-470]],15,.5),-22],tp:[190,-260,34],cam:()=>nhom(0,-40,.42,-.1,()=>dt({sim:1,lo:13})),tayTruoc:['p'],them:()=>{if(t>d-.12)nhom(lx(t,[[a,-170],[d-.1,-190]]),lx(t,[[a,-250],[d-.1,-470]],15,.5)-10,.85,.3,que)}})});
 if(t>d)no_(150,560,t,d+.02,10,150,'#ffe14d');toi(.33);
 if(t>cuoi){const u=kep((t-cuoi)/(DAI-cuoi-.02)),r=mem(u,0,.45),q=mem(u,.4,1);if(u<.45){const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,800,1400*(1-r)+.1));c.fillStyle='#120b18';c.fill(p,'evenodd')}else{A(0);const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,800,q*1400));c.fillStyle='#120b18';c.fill(p,'evenodd')}}}
// ---------- phụ đề ----------
const MAU={de:'#ffd23f',ga:'#ff8a7d',vit:'#ff9cc8',mic:'#cbb8ff',chip:'#86f5d6',me:'#ffb3dc'};
function phude(t){for(let k=0;k<TH.length;k++){const L=TH[k],het=Math.min(Z[k]+.16,k+1<TH.length?M[k+1]-.02:DAI);if(t<L.t-.03||t>het)continue;const pa=L.s.split('|').map(s=>s.split(' '));let i=0,ph=[];for(const p of pa){ph.push(L.tu.slice(i,i+p.length));i+=p.length}let j=0;for(let q=1;q<ph.length;q++)if(t>=ph[q][0][1]-.03)j=q;const w=ph[j],t0=w[0][1]-.03;
  const co=76;c.font=`900 ${co}px B`;const kc=co*.27,rong=w.map(x=>c.measureText(x[0]).width),tong=rong.reduce((a,b)=>a+b,0)+kc*(w.length-1),f=Math.min(1,960/tong);nhom(540,1400,f*(j?1:tron(.8,1,nay(t,t0,.22))),0,()=>{let x=-tong/2;w.forEach((q,i)=>{const on=t>=q[1]-.03,d=kep((t-q[1]+.03)/.2),s=on?1+.13*Math.sin(d*3.14):1;nhom(x+rong[i]/2,0,s,0,()=>chu(q[0],0,0,co,on&&t<q[2]+.05?MAU[L.n]:'#fff'));x+=rong[i]+kc})});return}}
const CANH=[[0,A],[tD,B],[M[3]-.14,C],[M[4]-.28,D],[M[5]-.62,F],[M[6]-.14,Pp],[M[7]-.16,G],[M[9]-.24,X],[M[11]-.16,V],[M[12]-.3,S],[M[17]-.16,Y]];
const QUET={2:[-1,0],3:[0,1],5:[1,0],6:[0,1],7:[1,0],8:[-1,0],9:[0,-1],10:[-1,0]};
function ve(t){t=((t%DAI)+DAI)%DAI;let i=0;for(let k=1;k<CANH.length;k++)if(t>=CANH[k][0])i=k;const D2=.15;c.setTransform(1,0,0,1,0,0);
 for(const k of[i,i+1]){if(!QUET[k])continue;const u=(t-CANH[k][0]+D2)/(2*D2);if(u>0&&u<1){const[dx,dy]=QUET[k],s=u*u*(3-2*u);nhom(-dx*s*W,-dy*s*H,1,0,()=>{c.save();c.beginPath();c.rect(0,0,W,H);c.clip();CANH[k-1][1](Math.min(t,CANH[k][0]-.001));c.restore()});nhom(dx*(1-s)*W,dy*(1-s)*H,1,0,()=>{c.save();c.beginPath();c.rect(0,0,W,H);c.clip();CANH[k][1](Math.max(t,CANH[k][0]));c.restore()});phude(t);return}}
 CANH[i][1](t);phude(t)}
const phuKhung=t=>{for(const k in QUET)if(Math.abs(t-CANH[k][0])<.17)return 10;if(t<.02||t>DAI-.44||Math.abs(t-tD)<.12||(t>tJ-.05&&t<M[5]+.1)||(t>M[16]-.05&&t<M[16]+.9)||(t>tuG(9,'vớt')-.15&&t<tuG(9,'vớt')+.5))return 6;return 3};
