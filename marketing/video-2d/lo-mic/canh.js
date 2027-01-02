// Tập "Cái lỗ cạnh camera để làm gì?". Mọi mốc bám giờ thoại trong thoai.js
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
 if(u>.8){const s2=1.05+d*4.7;c.save();c.translate(540,800);c.globalAlpha=mem(u,.8,.9);khoi(E(0,0,24*s2),'#eef3fa',{b:'#a9b5cb',bx:-5*s2,by:-5*s2,lw:12});c.restore()}
 if(t<1.7)nhom(540,1400-0,1,0,()=>{})}
const loSang=(t,t0)=>{const u=(t-t0)/.3;if(u<0||u>1)return;c.fillStyle=`rgba(255,255,255,${(1-u)**2*.95})`;c.fillRect(0,0,W,H)};
// B: quán, cả hội
function B(t){const t1=M[1]-.3,[rx,ry]=rung(t,t1,26,.55),z=lx(t,[[0,1.36],[t1,1.36],[t1+.02,1.17],[M[3]-.1,1.24]],9,.8),ket=t<Z[1]+.05;
 cam(540+rx+lx(t,[[0,0],[M[2]-.1,-40],[M[3]-.1,50]],9,.8),925+ry,z,0,()=>{hem(t);ghe(930,1300);
  de({x:548,y:948,s:.56,nen:tho(t,3),mat:{mi:M2(t,3,.55),x:lx(t,[[0,0],[M[2],-.7],[M[3],.7]])},may:{cao:lx(t,[[0,0],[M[3]+.3,.5]])},tt:[-120,-150,-20],tp:[60,-262+Math.sin(t*2)*4,60],them:()=>ly(74,-262,.9)});
  ban(540,1176);const k=ket?Math.sin(t*64)*12*(1-kep((t-M[1])/2.2)*.5):0;
  nhom(540+k,1152,1+lx(t,[[0,0],[t1,.1],[t1+.12,0]],20,.3),k*.004,()=>nhom(0,-310*.66,.66,0,()=>dt({sim:t>M[3]&&t<M[4]?1+((t*5)%1>.4):1,lo:9+(ket?4*Math.abs(Math.sin(t*30)):0)})));
  if(ket){const[x,y]=[540+LO[0]*.66+10,1152-310*.66-246*.66];for(let i=0;i<9;i++){const q=i/9*6.283+.3,d=46+((t*3+i*.37)%1)*34;net(`M${x+Math.cos(q)*d},${y+Math.sin(q)*d} L${x+Math.cos(q)*(d+40)},${y+Math.sin(q)*(d+40)}`,15);net(`M${x+Math.cos(q)*d},${y+Math.sin(q)*d} L${x+Math.cos(q)*(d+40)},${y+Math.sin(q)*(d+40)}`,8,'#fff')}}
  if(t>M[3]&&t<M[4]){const a=mem(t,M[3]+.1,M[3]+.3);c.save();c.globalAlpha=a;net(E(540-100,1010,44),24);net(E(540-100,1010,44+Math.sin(t*12)*4),13,'#ffe14d');c.restore()}
  const nh=lx(t,[[0,0],[t1,70],[t1+.28,0]],16,.6);
  gaNoi(t,{x:248,y:1370,s:.95,bay:nh,dau:lx(t,[[0,0],[t1,-.16],[M[2],.07],[M[3],.0]]),nga:lx(t,[[0,0],[t1,-.14],[M[2],.05]]),mat:{x:lx(t,[[0,.6],[M[3],.9]]),y:.1,to:t<M[2]?.38:.55},may:{cao:lx(t,[[0,0],[t1,1.3],[M[2],.8],[M[3]+.4,.1]])},mieng:{mo:t<M[2]-.05?.55:0},tt:[-170,lx(t,[[0,-170],[t1,-330],[M[2],-190]]),-20],tp:[lx(t,[[0,150],[t1,120],[M[2],150]]),lx(t,[[0,-200],[t1,-360],[M[2],-230]]),24],cam:()=>nhom(4,0,.72,.5,que),tayTruoc:['p']});
  const m=noi('vit',t);vit({x:834,y:1380,s:.95,f:-1,bay:nh*.5,nen:tho(t,5),dau:lx(t,[[0,0],[t1,.12],[M[3],-.06],[M[3]+.9,.05]]),mieng:m.mo>.05?m:{mo:t<M[2]-.1?.4:0},mat:{x:.7,y:.1,mi:M2(t,5,t>M[3]?.3:0)},may:{cao:lx(t,[[0,0],[t1,1],[M[3],.1]]),goc:t>M[3]?.5:0},tt:[-165,-170,-20],tp:[lx(t,[[0,150],[M[3]-.05,300]]),lx(t,[[0,-170],[t1,-310],[M[2],-170],[M[3]-.05,-250]]),24],tayTruoc:['p']})});
 loSang(t,t1);toi()}
const nhan=(x,y,t,t0,s,co,m,r=-.04,o)=>{if(t>t0)the(s,x,y,co,m,{s:nay(t,t0,.42),r:r+Math.sin(t*2.2)*.008,...o})};
// C: cận cụm camera, câu hỏi chính
function C(t){const t0=M[4]-.15,z=lx(t,[[t0,.8],[t0+.01,1]],8,.75)+(t-t0)*.03;
 cam(540,960,z,0,()=>{c.fillStyle=doc(0,1920,'#ffd65c','#ff9b4a');c.fillRect(-300,-300,1700,2600);tia(540,760,'rgba(255,255,255,.16)',18,t*.05);
  nhom(540-10*3.5,760+246*3.5,3.5,lx(t,[[t0,.09],[t0+.02,0]],10,.5),()=>dt({sim:1,lo:10}));
  const a=lx(t,[[t0,0],[M[4]+.25,1]],14,.45),p=1+Math.sin(t*9)*.05;c.save();c.globalAlpha=kep(a);net(E(540,760,92*a*p),40);net(E(540,760,92*a*p),24,'#ff3b4e');c.restore();
  gaNoi(t,{x:84,y:2030,s:1.5,dau:-.04,mat:{x:.75,y:-.55,to:.5},may:{cao:lx(t,[[t0,.2],[tuG(4,'để'),1.1]])},tt:[-170,-150,-20],tp:[lx(t,[[t0,190],[t0+.1,258]],12,.6),lx(t,[[t0,-300],[t0+.1,-632]],12,.6)+Math.sin(t*8)*6,-46],cam:()=>nhom(0,0,.8,.2,que),tayTruoc:['p']});
  vit({x:1000,y:2050,s:1.35,f:-1,nen:tho(t,5),dau:-.06,mat:{x:.6,y:-.6,mi:M2(t,5,.1)},may:{cao:.6},mieng:{mo:0},tt:[-165,-170,-20],tp:[120,-200,20]})});
 nhan(540,300,t,tuG(4,'lỗ'),'Cái lỗ này?',92,'#fff');nhan(600,440,t,tuG(4,'để')+.05,'lật máy bạn lên coi',50,'#ffe14d',.03);toi(.3)}
// D: Bé Dê uống trà, rồi nhảy vô lỗ
const tJ=Z[5]+.12,tL=tJ+.5;
function D(t){const t0=M[5]-.3;
 if(t<tL-.12){const z=lx(t,[[t0,1.35],[t0+.01,1.5],[M[5],1.62]],9,.75),ng=lx(t,[[t0,0],[tJ-.12,.13],[tJ+.06,-.09]],18,.5),b=t>tJ?Math.max(0,(t-tJ)*2900):0;
  cam(540,1040,z,0,()=>{hem(t);ghe(540,1330,1.05);const m=noi('de',t),u=mem(t,M[5]-.28,M[5]-.05);de({x:540,y:1390,s:1.02,bay:b,nen:ng+tho(t,3),dau:lx(t,[[t0,-.05],[M[5],.06],[tJ-.1,0]]),mieng:m.mo>.05?m:{cuoi:.9},mat:{mi:M2(t,3,lx(t,[[t0,.75],[M[5],.42]])),x:lx(t,[[t0,0],[M[5]+.4,-.35]]),y:-.05},may:{cao:lx(t,[[t0,-.2],[M[5]+.1,.3]])},mayP:{cao:lx(t,[[t0,-.2],[M[5]+.5,1.1]])},tai:b?-.7:Math.sin(t*3)*.03,tt:[-150,-150,-24],tp:[lx(t,[[t0,70],[M[5]-.1,168]]),lx(t,[[t0,-330],[M[5]-.1,-235]]),34],them:()=>t<tJ&&0,tayTruoc:['p']});
   const gx=lx(t,[[t0,70],[M[5]-.1,168]]),gy=lx(t,[[t0,-330],[M[5]-.1,-235]]);if(!b)ly(540+gx*1.02,1390+gy*1.02+40,1.05);else ly(540+172,1390+Math.min(0,-240+((t-tJ)*60)**2*.45),1.05)})}
 else{const u=(t-tL+.12)/(M[6]-.62-tL+.12),z=.72*Math.pow(60,mem(u,.28,1)**1.35);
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
function F(t){const t0=M[6]-.62,tc=M[6]-.1,nhin=mem(t,M[8]-.25,M[8]+.05),y=lx(t,[[t0,960],[M[8]-.25,620]],9,.85),z=lx(t,[[t0,1.02],[M[7]-.1,1.14],[M[8]-.25,1.3]],8,.85),[rx,ry]=rung(t,tc,16);
 cam(540+rx+lx(t,[[t0,0],[M[7]-.1,70],[M[8]-.25,0]],8,.85),y+ry,z,0,()=>{trong(t,540,430,190);
  lo(t,540,430,190,t>M[8]-.3?()=>{const m=noi('vit',t);vit({x:540,y:lx(t,[[0,1120],[M[8]-.28,735]],12,.6),s:.96,dau:Math.sin(t*3)*.03,mat:{y:.7,x:lx(t,[[0,-.2],[M[8]+.5,.4]]),mi:M2(t,5)},may:{cao:.9},mieng:m,tt:[-160,-200,-20],tp:[160,-200,20]})}:0);
  const roi=t<tc?Math.max(0,1100*((tc-t)/.52)):0,md=noi('de',t);de({x:290,y:1400,s:.92,bay:roi,nen:lx(t,[[t0,-.06],[tc,.3],[tc+.1,0]],22,.35)+tho(t,3),tai:t<tc?-.9:lx(t,[[tc,-.9],[tc+.01,0]],11,.25),dau:lx(t,[[t0,0],[M[6]+.2,.08],[M[7],.05],[M[8],.02]]),mieng:md,mat:{mi:M2(t,3,t<tc?.1:.45),x:lx(t,[[t0,0],[M[6],.7],[M[8],.45]]),y:lx(t,[[t0,0],[M[8]-.1,-.9]])},may:{cao:lx(t,[[t0,.8],[tc+.2,0],[M[8],.5]])},tt:[t<tc?-190:-150,lx(t,[[t0,-330],[tc,-150]]),-20],tp:[lx(t,[[t0,190],[tc,140],[M[6]+.15,250],[M[7]+.3,150]]),lx(t,[[t0,-330],[tc,-150],[M[6]+.15,-235],[M[7]+.3,-160]]),26]});
  const mm=noi('mic',t);mic({x:770,y:1400,s:1.25,bang:1,nen:tho(t,7)*1.5+lx(t,[[t0,0],[tc,.16],[tc+.12,0]],20,.35),bay:Math.abs(Math.sin(t*9))*26*(t>M[7]&&t<Z[7]),tai:lx(t,[[t0,0],[M[7],.5],[M[7]+.3,0],[tuG(7,'chuyện'),.5],[tuG(7,'chuyện')+.3,0]],16,.25)+Math.sin(t*4)*.03,mieng:mm.mo>.05?mm:{cuoi:.9},mat:{x:lx(t,[[t0,-.6],[M[8],-.2]]),y:lx(t,[[t0,-.3],[M[8]-.1,-.9]]),mi:M2(t,7)},may:{cao:lx(t,[[t0,.6],[M[7],.2]])},tp:[lx(t,[[t0,130],[M[7]-.05,150]]),lx(t,[[t0,-60],[M[7]-.05,-250]])+(t>M[7]&&t<M[7]+.7?Math.sin(t*26)*22:0),18]});
  if(t>M[7]+.5&&t<M[8])for(let i=0;i<3;i++){const u=((t-M[7]-.5)*.75-i*.3);if(u>0&&u<1)nhom(tron(600,905,u),tron(560,1165,u)-Math.sin(u*3.14)*60,(1-u*.55)*nay(u,0,.2),0,()=>{khoi(P('M-92,-44 H92 Q112,-44 112,-20 V16 Q112,40 92,40 H-40 L-70,74 L-66,40 H-92 Q-112,40 -112,16 V-20 Q-112,-44 -92,-44Z'),'#fff',{lw:8});c.font='900 42px B';c.textAlign='center';c.textBaseline='middle';c.fillStyle=K;c.fillText(['nghe nè','hổng lẽ','trời ơi'][i],0,0)})}
  t<M[8]-.3&&nhan(770,1000,t,tuG(6,'mic'),'mic sau lưng',58,'#fff',.03)});
 const u=(t-t0)/.34;if(u<1){const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,760,Math.max(0,u)**1.15*1500));c.fillStyle='#120b18';c.fill(p,'evenodd')}toi(.45)}
// G: hai cái mic nghe gì. Máy nhìn ngang, Gà bên trái, ồn bên phải
const hop=(x,y,s,nh,ds,mau)=>nhom(x,y,s,0,()=>{khoi(R(-250,-72,500,144,40),'#fff',{b:'#d9d3ea',bx:0,by:-12,lw:10});the(nh,0,-86,34,mau,{bo:16});ds.forEach((f,i)=>f&&nhom(-160+i*160,8,1,0,f))});
function G(t){const a=M[9],b=M[10],tm=tuG(9,'tiếng'),w=TH[9].tu,tx=w.find(q=>q[0].startsWith('xe'))[1]-.15,tk=w.find(q=>q[0].startsWith('karaoke'))[1]-.1,p2=mem(t,b-.3,b+.15);
 cam(lx(t,[[a-.2,400],[a-.18,430],[tm-.35,500],[tx-.1,600],[tk+.5,540],[b-.25,676]],8,.9),lx(t,[[a-.2,1010],[tm-.35,868],[tx-.1,930],[tk+.5,868],[b-.25,742]],8,.9),lx(t,[[a-.2,1.75],[a-.18,1.6],[tm-.35,1.05],[tx-.1,1.14],[tk+.5,1],[b-.25,1.42],[tuG(10,'ồn')-.55,1.3]],8,.9),0,()=>{c.fillStyle=doc(-200,1920,'#ff8f8a','#ffc07a');c.fillRect(-500,-500,2200,3000);tia(470,900,'rgba(255,255,255,.14)',20,t*.04);
  c.fillStyle='#d9617a';for(let i=0;i<11;i++){const h=180+hat(i,11)*330;c.fillRect(-200+i*150,1330-h,128,h);c.fillStyle='rgba(255,225,140,.65)';for(let j=0;j<h/70-1;j++)for(const k of[0,1])hat(i*7+j,k)>.4&&c.fillRect(-180+i*150+k*52,1350-h+j*66,28,34);c.fillStyle='#d9617a'}
  c.fillStyle=doc(1320,1920,'#5a4a86','#3c2f66');c.fillRect(-500,1324,2200,1200);net('M-500,1324 H1700',11);c.save();c.setLineDash([120,90]);net('M-500,1560 H1700',16,'#ffe9a8');c.restore();
  // điện thoại nhìn nghiêng
  nhom(560,850,1,.16,()=>{khoi(R(-46,-380,92,760,40),'#7ad6e8',{b:'#4aa7c4',bx:-22,by:-10,lw:12,l:'#d3f7ff'});khoi(R(-60,-340,16,680,6),'#2a2140',{lw:7});khoi(R(40,-356,34,196,16),'#a5e9f5',{b:'#6cc3d9',lw:10});khoi(E(70,-322,9,15),'#120b18',{lw:5})});
  const m=noi('de',t),noiGa={mo:.25+.6*Math.abs(Math.sin(t*10.5)*Math.sin(t*3.7+1)),rong:.4};
  ga({x:170,y:1400,s:1.34,dau:.08+Math.sin(t*3)*.03,nen:tho(t,1),mieng:t>tm-.3?noiGa:{mo:0},mat:{x:.6,mi:M2(t,1,.05)},may:{cao:.3+.3*Math.sin(t*4)},tt:[-150,-150,-20],tp:[190,-190,40]});
  if(t>tx)xe(tron(1500,905,nay(t,tx,.5)),1420,1.06,t);if(t>tk)loa(838,tron(700,1246,nay(t,tk,.45)),.9,t);
  // dòng tiếng bay
  const bay=(x0,y0,x1,y1,be,t0,n,f)=>{if(t<t0)return;for(let i=0;i<n;i++){const u=((t-t0)*.95+i/n)%1;if((t-t0)*.95<u-(.999-i/n)+.0)continue;const q=cong(x0,y0,x1,y1,be),x=(1-u)**2*q[0]+2*u*(1-u)*q[2]+u*u*q[4],y=(1-u)**2*q[1]+2*u*(1-u)*q[3]+u*u*q[5],s=Math.min(1,u*6,(1-u)*5);f(x,y,s)}};
  const mDuoi=[498,1170],mSau=[694,560];
  bay(300,1010,mDuoi[0]-20,mDuoi[1],30,tm-.1,3,(x,y,s)=>song(x,y,.42*s,t));
  if(p2>.3)bay(300,960,mSau[0]-90,mSau[1]-120,-120,b,1,(x,y,s)=>song(x,y,.2*s,t,'#ffd23f',.6));
  bay(860,1250,mDuoi[0]+60,mDuoi[1]+20,-30,tx+.25,2,(x,y,s)=>bip(x,y,.56*s));bay(880,1000,mDuoi[0]+70,mDuoi[1],40,tk+.2,2,(x,y,s)=>not_(x,y,.6*s));
  bay(900,1230,mSau[0]+30,mSau[1],60,Math.max(tx+.5,b-.4),3,(x,y,s)=>bip(x,y,.56*s));bay(930,860,mSau[0]+30,mSau[1],-40,Math.max(tk+.4,b-.4),3,(x,y,s)=>not_(x,y,.6*s));
  mic({x:mDuoi[0],y:mDuoi[1]+110,s:.66,vang:1,kb:1,tai:Math.sin(t*14)*.14*(t>tm),nen:tho(t,7),mat:{x:-.5,mi:M2(t,9,.05)},mieng:{mo:t>tk?.5:.1},may:{cao:t>tk?-.1:.4}});
  mic({x:mSau[0]+28,y:mSau[1]+96,s:.66+.14*p2,bang:1,kb:1,tai:Math.sin(t*16)*.16*p2,nen:tho(t,8),mat:{x:.5,mi:M2(t,7,.05)},mieng:{mo:p2*.4},may:{cao:.3+p2*.5}})});
 const I=f=>()=>f;
 if(t>tm-.35)nhom(300,tron(-200,330,nay(t,tm-.35,.5)),1,0,()=>hop(0,0,.92,'mic dưới',[t>tm-.1&&(()=>song(0,0,.62*nay(t,tm-.05,.4),t)),t>tx&&(()=>bip(0,0,.58*nay(t,tx+.2,.4))),t>tk&&(()=>not_(0,0,.62*nay(t,tk+.2,.4)))],'#ffc62e'));
 if(t>b-.1)nhom(780,tron(-200,330,nay(t,b-.1,.5)),1,0,()=>hop(0,0,.92,'mic sau',[t>b+.4&&(()=>song(0,0,.26*nay(t,b+.4,.4),t,'#ffd23f',.6)),t>b+.1&&(()=>bip(0,0,.58*nay(t,tuG(10,'ồn')-.5,.4))),t>b+.1&&(()=>not_(0,0,.62*nay(t,tuG(10,'ồn')-.3,.4)))],'#cbb8ff'));
 toi(.35)}
// H: Chíp xóa phần ồn
function X(t){const a=M[11],g=tuG(11,'giống'),x=tuG(11,'xóa'),b=M[12],ra=mem(t,b+.1,b+.5);
 cam(540,960+lx(t,[[a-.3,40],[a-.28,0]],9,.7),lx(t,[[a-.3,1.15],[a-.28,1],[b,1.06]],9,.8),0,()=>{c.fillStyle=doc(0,1920,'#5ce0c6','#2c9fa6');c.fillRect(-300,-300,1700,2600);tia(540,620,'rgba(255,255,255,.15)',20,-t*.06);
  c.fillStyle='#237f88';const p=P('M-300,1400 Q540,1290 1400,1400 V2400 H-300Z');c.fill(p);net(p,12);
  const S=.96,xo=i=>mem(t,x+i*.16,x+.2+i*.16),bui=(u,X,Y)=>{if(u>0&&u<1)for(let i=0;i<8;i++){const q=i*.785,d=40+u*120;c.fillStyle=K;c.fill(E(X+Math.cos(q)*d,Y+Math.sin(q)*d,(1-u)*30+7));c.fillStyle='#fff';c.fill(E(X+Math.cos(q)*d,Y+Math.sin(q)*d,(1-u)*30))}};
  const Y1=430,Y2=700;
  if(ra<1){c.save();c.globalAlpha=1-ra;for(const[y,nh,mau]of[[Y1,'mic dưới','#ffc62e'],[Y2,'mic sau','#cbb8ff']])nhom(540,tron(y-700,y,nay(t,a-.25+(y>500)*.12,.45)),1,0,()=>{khoi(R(-420,-96,840,192,52),'#fff',{b:'#d5eee9',bx:0,by:-14,lw:12});the(nh,-250,-108,42,mau,{bo:18})});c.restore();
   if(t>a){c.save();c.globalAlpha=1-ra;song(290,Y2+8,.34,t,'#ffd23f',.6);c.restore();
    [[540,bip,.92],[790,not_,.98]].forEach(([X,f,s],i)=>{const u=xo(i),l=mem(t,g+i*.12,g+.2+i*.12);if(l>0&&u<1){c.save();c.globalAlpha=1-u;c.setLineDash([18,20]);net(`M${X},${Y1+96} V${tron(Y1+96,Y2-96,l)}`,24);net(`M${X},${Y1+96} V${tron(Y1+96,Y2-96,l)}`,12,'#ff3b4e');c.restore()}
     for(const y of[Y1,Y2])if(u<1)f(X+(u>0?Math.sin(t*90)*8:0),y+6,s*(1-u)*(1+l*.1),u);const v=(t-x-.1-i*.16)/.4;bui(v,X,Y1);bui(v,X,Y2)})}}
  song(tron(290,540,ra),tron(Y1+8,600,ra),tron(.96,2.5,lx(t,[[0,0],[b+.1,1]],11,.45)),t);
  if(t>b+.3)for(let i=0;i<9;i++){const q=i*.698+t*.3,d=360+Math.sin(t*4+i)*26,s=(.5+.5*Math.sin(t*6+i*2))*ra;nhom(540+Math.cos(q)*d,600+Math.sin(q)*d*.72,s,q,()=>khoi(P('M0,-38 Q6,-6 38,0 Q6,6 0,38 Q-6,6 -38,0 Q-6,-6 0,-38Z'),'#fff',{lw:8}))}
  nhan(540,330,t,tuG(12,'đúng'),'giọng mình',92,'#ffe14d');
  const m=noi('chip',t),sw=t>x-.1&&t<x+.6?Math.sin((t-x)*26)*90:0;
  chip({x:tron(560,330,mem(t,b-.3,b+.1)),y:1560,s:1.5,nen:tho(t,11)+lx(t,[[a-.3,.2],[a-.28,0]],16,.35),dau:lx(t,[[a,0],[x-.1,-.1],[x+.6,.04]]),mieng:m.mo>.05?m:{cuoi:1},mat:{x:lx(t,[[a,0],[g,.3],[b,.6]]),y:lx(t,[[a,0],[g,-.8],[b,-.5]]),mi:M2(t,11)},may:{cao:lx(t,[[a,0],[x,.6]]),goc:.3},tp:[lx(t,[[a,190],[x-.15,170],[x+.6,180]])+sw,lx(t,[[a,-150],[x-.15,-470],[x+.6,-170]],14,.6),20],cam:()=>nhom(0,-26,1,-.3,()=>{khoi(R(-34,-76,68,104,12),'#ff8fb4',{b:'#d95b86',lw:9});khoi(R(-36,-26,72,58,8),'#4a7fe0',{b:'#2e5ab0',lw:9})})});
  const n=noi('de',t);if(t>b-.35)de({x:tron(1400,790,nay(t,b-.3,.5)),y:1590,s:1.16,nen:tho(t,3),dau:lx(t,[[b,0],[b+.2,-.07],[tuG(12,'đúng'),.05]]),mieng:n,mat:{mi:M2(t,3,.42),x:-.4,y:-.55},may:{cao:.1},mayP:{cao:.7},tt:[lx(t,[[b,-150],[b+.1,-205]]),lx(t,[[b,-150],[b+.1,-330]]),-24],tp:[140,-150,24]})});toi(.3)}
// I: má gọi
const chen=(x,y,n,t)=>{for(let i=0;i<n;i++){const u=nay(t,tuG(13,'rửa')+i*.06,.32);if(t>tuG(13,'rửa')+i*.06)nhom(x+Math.sin(i*2.1)*12,tron(y-900,y-i*40,u)+0,1,Math.sin(i*1.7)*.05+Math.sin(t*7+i)*.01,()=>khoi(P('M-104,-30 H104 Q92,26 34,30 H-34 Q-92,26 -104,-30Z'),['#fff','#ffe3ef','#dff3ff'][i%3],{b:'#bfc9e0',bx:0,by:-12,lw:9}))}};
function Y(t){const a=M[13],b=M[14],d=M[15],e=M[16],rc=tuG(13,'rửa'),cuoi=DAI-.42,[rx,ry]=rung(t,rc+.25,18,.5),z=lx(t,[[a-.3,1.24],[a-.28,1.12],[b-.1,1.3],[d-.15,1.13],[e-.1,1.34]],9,.8);
 const vao=mem(t,cuoi,DAI-.14);
 cam(540+rx+lx(t,[[a,30],[b-.1,-110],[d-.15,40],[e-.1,-90]],9,.8),lx(t,[[a,905],[b-.1,960],[d-.15,980]],9,.8)+ry,z*(1+vao*.35),0,()=>{hem(t);ghe(900,1290);
  const m=noi('ga',t),xiu=t>rc+.2&&t<b-.1;
  if(t>rc)chen(860,1395,9,t);
  ga({x:330,y:1390,s:1.16,nen:tho(t,1)+lx(t,[[a,0],[rc+.25,.16],[rc+.4,.04],[b-.05,-.08],[b+.1,0]],18,.4),bay:t>b&&t<b+.34?Math.sin((t-b)/.34*3.14)*90:0,dau:lx(t,[[a,.05],[rc+.25,-.1],[b-.05,.02],[d,.08],[e-.1,-.05]]),mieng:m.mo>.05?m:{mo:xiu?.35:0,cuoi:0},mat:{x:lx(t,[[a,.5],[rc+.2,.7],[b,.2],[d,.8],[e-.1,.1]]),y:lx(t,[[a,-.4],[rc+.2,.3],[b,0]]),to:lx(t,[[a,.56],[rc+.2,.34],[b,.5],[d,.56]]),mi:M2(t,1,lx(t,[[a,.1],[rc+.2,0],[e-.15,.35]]))},may:{cao:lx(t,[[a,.3],[rc+.2,1.1],[b-.05,.2],[e-.1,.1]]),goc:lx(t,[[a,0],[rc+.2,-.7],[b,-.4],[e-.1,.8]])},
   tt:[-170,lx(t,[[a,-160],[b-.1,-430],[d-.1,-170]]),-20],tp:[lx(t,[[a,172],[b-.1,210],[d,215],[e-.2,190]]),lx(t,[[a,-420],[b-.1,-250],[e-.2,-270]]),34],cam:()=>nhom(0,t<b-.1?-20:-40,.42,t<b-.1?.12:lx(t,[[b-.1,.1],[d,-.12]]),()=>dt({sim:1,lo:13})),tayTruoc:['p']});
  if(t>e-.25)nhom(330-170*1.16+40,1390-tron(170,520,nay(t,e-.25,.35))*1.16,1,.0,()=>{nhom(0,0,.95,.35,que)});
  if(t>d-.3){const n=noi('de',t),u=nay(t,d-.3,.4);de({x:tron(620,770,u),y:1450-Math.sin(kep((t-d+.3)/.4)*3.14)*160,s:tron(.1,.98,u),nen:tho(t,3),dau:lx(t,[[d,0],[d+.1,-.07],[tuG(15,'điếc'),.07],[e,0]]),mieng:n,mat:{mi:M2(t,3,lx(t,[[d,.35],[e+.2,.62]])),x:-.7,y:-.15},may:{cao:lx(t,[[d,0],[e+.2,-.3]]),goc:.2},tt:[lx(t,[[d-.1,-150],[d,-205]]),lx(t,[[d-.1,-150],[d,-360],[tuG(15,'điếc'),-200]]),-24],tp:[140,-150,24]});
   if(t>tuG(15,'nó'))nhom(952,1600,1,0,()=>mic({x:0,y:lx(t,[[0,420],[tuG(15,'nó'),0]],12,.5),s:.8,bang:1,tai:Math.sin(t*50)*.1,mat:{x:-.7,y:-.3,to:.4},mieng:{mo:.3,cuoi:0},may:{cao:.8,goc:-.6},x2:0}))}});
 if(t<d-.1){const u=nay(t,a-.28,.45)*(1-mem(t,b-.15,b+.05)),n=noi('me',t);if(u>.01)nhom(740,520,u,0,()=>{const q=P('M-236,0 A236,236 0 1 1 -60,228 L-190,330 L-172,162 A236,236 0 0 1 -236,0Z');khoi(q,'#ffb3dc',{lw:13});c.save();c.clip(E(0,0,220));c.fillStyle=doc(-220,220,'#ffd0ea','#ff9ccf');c.fillRect(-240,-240,480,480);tia(0,0,'rgba(255,255,255,.25)',16,t*.2);ga({me:1,x:0,y:470,s:1.04,nen:tho(t,13),dau:Math.sin(t*5)*.03+lx(t,[[a,0],[rc,.08]]),mieng:n.mo>.05?n:{cuoi:1},mat:{mi:M2(t,13,lx(t,[[a,.1],[rc,.42]])),y:.1,x:-.3},may:{cao:lx(t,[[a,.5],[rc,-.1]]),goc:lx(t,[[a,0],[rc,.9]])},tt:[-170,-300,-20],tp:[170,-310,20]});c.restore();the('má gọi',0,-236,50,'#fff',{bo:20})})}
 toi(.35);
 if(t>cuoi){const u=kep((t-cuoi)/(DAI-cuoi-.02)),r=mem(u,0,.45),q=mem(u,.4,1);if(u<.45){const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,800,1400*(1-r)+.1));c.fillStyle='#120b18';c.fill(p,'evenodd')}else{A(0);const p=new Path2D();p.rect(0,0,W,H);p.addPath(E(540,800,q*1400));c.fillStyle='#120b18';c.fill(p,'evenodd')}}}
// ---------- phụ đề ----------
const MAU={de:'#ffd23f',ga:'#ff8a7d',vit:'#ff9cc8',mic:'#cbb8ff',chip:'#86f5d6',me:'#ffb3dc'};
function phude(t){for(let k=0;k<TH.length;k++){const L=TH[k],het=Math.min(Z[k]+.16,k+1<TH.length?M[k+1]-.02:DAI);if(t<L.t-.03||t>het)continue;const pa=L.s.split('|').map(s=>s.split(' '));let i=0,ph=[];for(const p of pa){ph.push(L.tu.slice(i,i+p.length));i+=p.length}let j=0;for(let q=1;q<ph.length;q++)if(t>=ph[q][0][1]-.03)j=q;const w=ph[j],t0=w[0][1]-.03;
  const co=76;c.font=`900 ${co}px B`;const kc=co*.27,rong=w.map(x=>c.measureText(x[0]).width),tong=rong.reduce((a,b)=>a+b,0)+kc*(w.length-1),f=Math.min(1,960/tong);nhom(540,1400,f*(j?1:tron(.8,1,nay(t,t0,.22))),0,()=>{let x=-tong/2;w.forEach((q,i)=>{const on=t>=q[1]-.03,d=kep((t-q[1]+.03)/.2),s=on?1+.13*Math.sin(d*3.14):1;nhom(x+rong[i]/2,0,s,0,()=>chu(q[0],0,0,co,on&&t<q[2]+.05?MAU[L.n]:'#fff'));x+=rong[i]+kc})});return}}
const CANH=[[0,A],[tD,B],[M[4]-.15,C],[M[5]-.3,D],[M[6]-.62,F],[M[9]-.2,G],[M[11]-.3,X],[M[13]-.3,Y]];
// quệt máy giữa các cảnh: cảnh cũ trượt đi, cảnh mới vào, nhòe bằng khung phụ
const QUET={2:[-1,0],3:[0,1],5:[1,0],6:[0,-1],7:[1,0]};
function ve(t){t=((t%DAI)+DAI)%DAI;let i=0;for(let k=1;k<CANH.length;k++)if(t>=CANH[k][0])i=k;const D2=.15;c.setTransform(1,0,0,1,0,0);
 for(const k of[i,i+1]){if(!QUET[k])continue;const u=(t-CANH[k][0]+D2)/(2*D2);if(u>0&&u<1){const[dx,dy]=QUET[k],s=u*u*(3-2*u);nhom(-dx*s*W,-dy*s*H,1,0,()=>{c.save();c.beginPath();c.rect(0,0,W,H);c.clip();CANH[k-1][1](Math.min(t,CANH[k][0]-.001));c.restore()});nhom(dx*(1-s)*W,dy*(1-s)*H,1,0,()=>{c.save();c.beginPath();c.rect(0,0,W,H);c.clip();CANH[k][1](Math.max(t,CANH[k][0]));c.restore()});phude(t);return}}
 CANH[i][1](t);phude(t)}
const phuKhung=t=>{for(const k in QUET)if(Math.abs(t-CANH[k][0])<.17)return 10;if(t<.02||t>DAI-.44||Math.abs(t-tD)<.12||(t>tJ-.05&&t<M[6]+.1)||(t>tuG(13,'rửa')&&t<tuG(13,'rửa')+.9))return 6;return 3};
