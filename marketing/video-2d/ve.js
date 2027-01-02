// Bộ vẽ hoạt hình 2D viền đậm. Mọi thứ tính từ thời gian, không Math.random, không Date.now.
const K='#1b1428';let c;
const P=d=>new Path2D(d),R=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p},E=(x,y,a,b=a,r=0)=>{const p=new Path2D();p.ellipse(x,y,a,b,r,0,7);return p};
const kep=(v,a=0,b=1)=>v<a?a:v>b?b:v,mem=(t,a,b)=>{t=kep((t-a)/(b-a));return t*t*(3-2*t)},tron=(a,b,t)=>a+(b-a)*t,nay=(t,a,d=.45)=>{t=(t-a)/d;return t<=0?0:t>=1?1:1+2.3*Math.pow(t-1,3)+1.3*Math.pow(t-1,2)};
const hat=(i,k=0)=>{const s=Math.sin(i*127.1+k*311.7+7.3)*43758.5453;return s-Math.floor(s)};
const nhom=(x,y,s,r,f)=>{c.save();c.translate(x,y);r&&c.rotate(r);s!==1&&(Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s));f();c.restore()};
// Khối: tô, bóng đổ một bên, viền. b = màu bóng, l = màu sáng viền trong
function khoi(p,m,o={}){c.save();c.fillStyle=m;c.fill(p);
 if(o.b||o.l){c.save();c.clip(p);const cat=(mau,dx,dy)=>{const q=new Path2D();q.rect(-5000,-5000,10000,10000);q.addPath(p,new DOMMatrix([1,0,0,1,dx,dy]));c.fillStyle=mau;c.fill(q,'evenodd')};
  o.b&&cat(o.b,o.bx??-16,o.by??-14);o.l&&cat(o.l,o.lx??9,o.ly??9);c.restore()}
 if(o.lw!==0){c.lineWidth=o.lw||10;c.strokeStyle=o.v||K;c.lineJoin=c.lineCap='round';c.stroke(p)}c.restore()}
const net=(p,lw=8,m=K)=>{c.lineWidth=lw;c.strokeStyle=m;c.lineJoin=c.lineCap='round';c.stroke(typeof p=='string'?P(p):p)};
const cong=(x0,y0,x1,y1,be)=>{const mx=(x0+x1)/2,my=(y0+y1)/2,dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy)||1;return[x0,y0,mx-dy/l*be,my+dx/l*be,x1,y1]};
function day(q,w,m,b,t1=1,lw=10){let[a,d,e,f,g,h]=q;if(t1<1){const x=tron(a,e,t1),y=tron(d,f,t1),x2=tron(e,g,t1),y2=tron(f,h,t1);e=x;f=y;g=tron(x,x2,t1);h=tron(y,y2,t1)}
 const p=new Path2D();p.moveTo(a,d);p.quadraticCurveTo(e,f,g,h);net(p,w+lw*2);net(p,w,m);if(b){c.save();c.translate(w*.2,w*.2);net(p,w*.42,b);c.restore()}return[g,h]}
function mat(x,y,rx,ry,o,mi){const p=E(x,y,rx,ry);if((o.mi||0)>.8){const k=o.hi?-1:1;khoi(p,mi,{lw:0});c.save();c.globalAlpha*=.16;net(p,7);c.restore();net(`M${x-rx*.82},${y+ry*.16} Q${x},${y+ry*(.16+k*.62)} ${x+rx*.82},${y+ry*.16}`,12);if(o.hi)net(`M${x-rx*.5},${y+ry*.42} Q${x},${y-ry*.02} ${x+rx*.5},${y+ry*.42}`,7,'rgba(40,20,60,.4)');return}c.save();c.fillStyle='#fff';c.fill(p);c.clip(p);const px=x+(o.x||0)*rx*.42,py=y+(o.y||0)*ry*.36,r=rx*(o.to||.56);
 c.fillStyle=o.mau||'#2a1a2e';c.fill(E(px,py,r,r*1.1));c.fillStyle=o.mau2||'#6b3f2a';c.fill(E(px,py+r*.32,r*.62,r*.5));c.fillStyle='#120b18';c.fill(E(px,py,r*.52,r*.6));c.fillStyle='#fff';c.fill(E(px-r*.34,py-r*.42,r*.34,r*.38));c.fill(E(px+r*.4,py+r*.42,r*.15));
 const m=kep(o.mi||0),h=y-ry-8+m*(2*ry+12),g=(o.goc||0)*rx*(x<0?1:-1);if(m>.01){const q=new Path2D();q.moveTo(x-rx-20,y-ry-60);q.lineTo(x+rx+20,y-ry-60);q.lineTo(x+rx+12,h+g);q.quadraticCurveTo(x,h+10+m*8,x-rx-12,h-g);q.closePath();c.fillStyle=mi;c.fill(q);net(q,9)}
 if(o.duoi){const y2=y+ry+6-o.duoi*ry;c.fillStyle=mi;const q=new Path2D();q.moveTo(x-rx-20,y+ry+40);q.lineTo(x+rx+20,y+ry+40);q.lineTo(x+rx+10,y2+10);q.quadraticCurveTo(x,y2-14,x-rx-10,y2+10);q.closePath();c.fill(q);net(q,8)}
 c.restore();net(p,9)}
function mieng(x,y,o,s=1){const m=kep(o.mo||0),w=(30+(o.rong||0)*26)*s,cu=(o.cuoi??.5)*16*s;if(m<.07){net(`M${x-w},${y-cu*.6} Q${x},${y+cu} ${x+w},${y-cu*.6}`,8*s);return}
 const h=(14+m*58)*s,p=P(`M${x-w},${y-4*s} Q${x},${y+cu*.5-6*s} ${x+w},${y-4*s} C${x+w*.95},${y+h*.9} ${x+w*.45},${y+h} ${x},${y+h} C${x-w*.45},${y+h} ${x-w*.95},${y+h*.9} ${x-w},${y-4*s}Z`);
 c.save();c.fillStyle='#5a1230';c.fill(p);c.clip(p);c.fillStyle='#ff7387';c.fill(E(x,y+h*1.02,w*.72,h*.42));if(m>.3){c.fillStyle='#fff';c.fillRect(x-w*.7,y-14*s,w*1.4,20*s)}c.restore();net(p,8*s)}
const may=(x,y,r,o,m)=>{const g=(o.goc||0)*(x<0?1:-1);net(`M${x-r},${y+g*22+(o.cao||0)*-18} Q${x},${y-16-(o.cao||0)*26} ${x+r},${y-g*22+(o.cao||0)*-18}`,15,m||K)};
const mn={x:0,y:0,mi:0},bn={x:0,y:0,s:1,f:1,nga:0,dau:0,dx:0,dy:0,nen:0,mat:mn,may:{},mieng:{},tai:0,tt:[-150,-170,-26],tp:[150,-170,26],ct:[-52,0],cp:[52,0]};
const bong=(w=150)=>{c.save();c.globalAlpha*=.28;c.fillStyle='#120a20';c.fill(E(0,6,w,24));c.restore()};
function than(o,f){nhom(o.x,o.y,1,0,()=>{o.kb||bong(165*o.s*(1-.3*kep((o.bay||0)/300)));nhom(0,-(o.bay||0),[o.s*o.f*(1+o.nen*.5),o.s*(1-o.nen)],o.xoay||0,f)})}
const chan=(o,mau,b,w,giay)=>{for(const[k,q]of[[-1,o.ct],[1,o.cp]]){day(cong(k*46,-128,q[0],q[1]-44,k*-4),w,mau,b);nhom(q[0],q[1],1,q[2]||0,()=>giay(k))}};
const giayTT=(m,d)=>k=>{khoi(P('M-44,-6 C-50,-52 -18,-62 6,-52 C30,-44 54,-40 56,-10 Q56,2 44,2 L-34,2 Q-44,2 -44,-6Z'),m,{b:'#cfc9dc',by:-8,bx:-8});khoi(P('M-46,-10 L57,-10 Q60,8 44,8 L-36,8 Q-50,8 -46,-10Z'),d,{lw:8});net('M4,-46 L-8,-28 M20,-42 L10,-24',6)};
// ---------- BÉ DÊ ----------
function de(o){o={...bn,...o};than(o,()=>{
 chan(o,'#4f74d9','#3554ad',60,giayTT('#fff','#ff5a5f'));
 const tay=(k,q)=>{const d=cong(k*88,-262,q[0],q[1],q[2]);day(d,44,'#fbe8c8','#dfb98c');nhom(q[0],q[1],1,Math.atan2(d[5]-d[3],d[4]-d[2])-Math.PI/2,()=>{khoi(P('M-36,-18 C-44,22 -30,50 -6,50 L0,32 L6,50 C30,50 44,22 36,-18 Q0,-32 -36,-18Z'),'#7a4a33',{b:'#54301f',bx:-8,by:-8})});day(d,62,'#2b2140','#1a1329',.4)};
 const sau=o.tayTruoc||[];if(!sau.includes('t'))tay(-1,o.tt);if(!sau.includes('p'))tay(1,o.tp);
 nhom(0,-110,1,o.nga,()=>{khoi(P('M-80,-196 C-106,-180 -122,-80 -116,-6 Q0,26 116,-6 C122,-80 106,-180 80,-196 Q0,-170 -80,-196Z'),'#2b2140',{b:'#1a1329',l:'#473763',lx:7,ly:6});
  c.font='900 58px B';c.textAlign='center';c.fillStyle='#ffc62e';c.fillText('GOAT',0,-42);
  const ch=P('M-62,-192 Q0,-62 62,-192');net(ch,26);net(ch,14,'#ffb61c');c.save();c.setLineDash([3,17]);net(ch,15,'#fff0a8');c.restore();khoi(E(0,-112,25),'#ffc62e',{b:'#dc8b12',lw:8,bx:-6,by:-6});c.fillStyle='#8a4d06';c.font='900 28px B';c.fillText('D',0,-102)});
 nhom(o.dx+Math.sin(o.nga)*190,-300+o.dy,1,o.dau+o.nga*.5,()=>{
  for(const k of[-1,1])nhom(k*158,-150,[k,1],0,()=>{c.rotate(.34+o.tai*(k<0?1:.9));khoi(P('M-14,-34 C50,-66 138,-44 166,14 C120,52 40,58 -14,30Z'),k>0?'#d9813f':'#fbe8c8',{b:k>0?'#b5622a':'#dfb98c',by:-10,bx:0});khoi(P('M14,-14 C60,-36 112,-22 134,12 C98,30 50,34 14,16Z'),'#f58fa4',{lw:0})});
  for(const k of[-1,1])nhom(k*74,-286,[k,1],0,()=>{khoi(P('M-30,12 C-34,-52 6,-112 78,-116 C52,-88 42,-40 34,14Z'),'#ffc04a',{b:'#d98a1f',bx:-10,by:0,l:'#ffe29a',lx:6,ly:4});net('M-22,-26 Q4,-34 30,-22 M-8,-60 Q14,-66 38,-50',7,'#b06a14')});
  const h=E(0,-150,180,162);khoi(h,'#fbe8c8',{lw:0});c.save();c.clip(h);c.fillStyle='#d9813f';c.fill(P('M14,-320 C10,-250 2,-214 14,-160 C24,-112 92,-82 132,-104 C170,-122 220,-150 200,-320Z'));c.restore();
  khoi(h,'rgba(0,0,0,0)',{b:'rgba(150,70,60,.26)',bx:-20,by:-18,l:'rgba(255,255,255,.55)',lx:9,ly:8});
  c.fillStyle='#fff6e4';c.fill(E(0,-64,92,56));c.fillStyle='rgba(255,90,120,.38)';c.fill(E(-126,-84,34,22));c.fill(E(126,-84,34,22));
  const mi=['#f0d2a6','#c06e30'];for(const k of[-1,1])mat(k*70,-158,54,60,{...o.mat,...(k<0?o.matT:o.matP)},mi[k<0?0:1]);
  may(-72,-246,38,o.may);may(72,-246,38,{...o.may,...o.mayP});
  khoi(P('M-26,-104 Q0,-116 26,-104 Q24,-80 0,-76 Q-24,-80 -26,-104Z'),'#ff8fa6',{lw:8,b:'#e8657f',bx:-5,by:-5});net('M0,-76 L0,-62',7);mieng(0,-54,o.mieng);
  const tu=[[-62,-296,36],[-22,-318,42],[26,-316,40],[66,-292,34]];c.fillStyle=K;for(const q of tu)c.fill(E(q[0],q[1],q[2]+9));c.fill(E(0,-286,82,34));c.fillStyle='#fffaf0';for(const q of tu)c.fill(E(...q));c.fill(E(0,-284,76,27));net('M-46,-300 q16,-18 30,0 M4,-312 q18,-18 32,0',6,'#dcc9ae')});
 if(sau.includes('t'))tay(-1,o.tt);if(sau.includes('p'))tay(1,o.tp);o.them&&o.them()})}
const canh=(m,b)=>()=>{khoi(P('M-30,-20 C-46,10 -44,34 -34,44 C-26,52 -18,44 -16,34 C-14,54 0,60 6,48 C10,54 26,52 24,34 C36,36 42,12 30,-20 Q0,-34 -30,-20Z'),m,{b,bx:-7,by:-7,lw:9})};
// ---------- GÀ CỒ (mẹ: o.me) ----------
function ga(o){o={...bn,...o};const L=o.me?'#ffd9c2':'#fffdf6',B=o.me?'#eab398':'#d5cfe6';than(o,()=>{
 chan(o,'#ffb02e','#dd8212',26,()=>{khoi(P('M-46,0 Q-46,-20 -20,-20 L40,-20 Q60,-18 58,0 Q58,10 44,10 L-34,10 Q-46,10 -46,0Z'),'#3ec1d3',{lw:8,b:'#2892a3',by:-6,bx:0});net('M-16,-18 Q6,-50 34,-18',11);net('M-16,-18 Q6,-50 34,-18',5,'#fff')});
 khoi(P('M-98,-150 C-170,-190 -190,-250 -176,-296 C-150,-280 -140,-262 -128,-250 C-132,-282 -126,-306 -110,-322 C-92,-280 -84,-220 -70,-160Z'),'#2fb67c',{b:'#1f8a5d'});
 const tay=(k,q)=>{const d=cong(k*86,-258,q[0],q[1],q[2]);day(d,44,L,B);nhom(q[0],q[1],1,Math.atan2(d[5]-d[3],d[4]-d[2])-Math.PI/2,canh(L,B));if(k>0&&o.cam)nhom(q[0],q[1],1,0,o.cam)};
 const sau=o.tayTruoc||[];if(!sau.includes('t'))tay(-1,o.tt);if(!sau.includes('p'))tay(1,o.tp);
 nhom(0,-104,1,o.nga,()=>{khoi(P('M-82,-196 C-112,-170 -124,-80 -112,-12 Q0,30 112,-12 C124,-80 112,-170 82,-196 Q0,-180 -82,-196Z'),L,{b:B});
  const a=P('M-60,-204 L-44,-206 Q0,-130 44,-206 L60,-204 C78,-150 110,-140 118,-92 L112,-12 Q0,30 -112,-12 L-118,-92 C-110,-140 -78,-150 -60,-204Z');khoi(a,o.me?'#c65bd0':'#ff5148',{b:o.me?'#94389e':'#c92c35'});if(!o.me){c.font='900 64px B';c.textAlign='center';c.fillStyle='#fff';c.fillText('1',0,-36)}});
 nhom(o.dx+Math.sin(o.nga)*190,-292+o.dy,1,o.dau+o.nga*.5,()=>{
  if(!o.me)khoi(P('M-66,-286 C-98,-330 -70,-382 -34,-356 C-36,-414 30,-424 34,-366 C72,-396 110,-350 74,-286 Q0,-322 -66,-286Z'),'#ff3b3f',{b:'#c41f33',l:'#ff8a80',lx:6,ly:6});
  const h=P('M0,-312 C112,-312 158,-226 156,-140 C154,-46 92,8 0,8 C-92,8 -154,-46 -156,-140 C-158,-226 -112,-312 0,-312Z');khoi(h,L,{b:B,bx:-20,by:-16});
  if(o.me)for(const[x,y]of[[-92,-286],[0,-322],[92,-286]])nhom(x,y,1,x*.006,()=>{khoi(R(-44,-30,88,60,26),'#ff8ac4',{b:'#d65a9a',bx:-6,by:-8});net('M-16,-28 V28 M14,-28 V28',6)});
  c.fillStyle='rgba(255,90,110,.34)';c.fill(E(-112,-88,30,20));c.fill(E(112,-88,30,20));
  for(const k of[-1,1])mat(k*62,-176,54,62,{mau:'#1d2a4a',mau2:'#3a6bd0',...o.mat,...(k<0?o.matT:o.matP)},o.me?'#f2b79c':'#e6e0f2');
  may(-64,-266,38,o.may);may(64,-266,38,{...o.may,...o.mayP});
  const m=kep(o.mieng.mo||0),r=(o.mieng.rong||0)*8;khoi(P('M-20,-24 C-48,-22 -50,24 -24,34 C-4,40 2,10 0,-10 C-2,10 6,40 26,34 C50,24 46,-22 20,-24Z'),'#ff3b3f',{b:'#c41f33',bx:-5,by:-6,lw:8});
  if(m>.05)khoi(P(`M${-46-r},-84 Q0,-64 ${46+r},-84 Q${40+r},${-48+m*56} 0,${-36+m*62} Q${-40-r},${-48+m*56} ${-46-r},-84Z`),'#e8890f',{lw:8}),c.fillStyle='#5a1230',c.fill(P(`M${-34-r},-80 Q0,-62 ${34+r},-80 Q${28+r},${-60+m*46} 0,${-52+m*50} Q${-28-r},${-60+m*46} ${-34-r},-80Z`)),c.fillStyle='#ff7387',m>.3&&c.fill(E(0,-58+m*36,18,10));
  khoi(P(`M${-54-r},-86 C-44,-116 -16,-132 0,-132 C16,-132 44,-116 ${54+r},-86 Q28,-58 0,-56 Q-28,-58 ${-54-r},-86Z`),'#ffb02e',{b:'#e38413',bx:-6,by:-10,l:'#ffdf7a',lx:5,ly:5,lw:9});net('M-14,-104 l2,6 M14,-104 l-2,6',7)});
 if(sau.includes('t'))tay(-1,o.tt);if(sau.includes('p'))tay(1,o.tp);o.them&&o.them()})}
// ---------- VỊT LẠCH ----------
function vit(o){o={...bn,...o};than(o,()=>{
 chan(o,'#ff8f2e','#d9661a',26,()=>khoi(P('M-34,-14 Q0,-34 34,-14 L66,4 Q40,16 10,10 Q-20,16 -46,4Z'),'#ff8f2e',{b:'#d9661a',by:-6,bx:0,lw:8}));
 const tay=(k,q)=>{const d=cong(k*88,-250,q[0],q[1],q[2]);day(d,48,'#ff7bb0','#d94e8b');nhom(q[0],q[1],1,Math.atan2(d[5]-d[3],d[4]-d[2])-Math.PI/2,canh('#ffdb45','#e5a81c'))};
 const sau=o.tayTruoc||[];if(!sau.includes('t'))tay(-1,o.tt);if(!sau.includes('p'))tay(1,o.tp);
 nhom(0,-100,1,o.nga,()=>{khoi(P('M-82,-192 C-112,-170 -126,-70 -118,-4 Q0,30 118,-4 C126,-70 112,-170 82,-192 Q0,-168 -82,-192Z'),'#ff7bb0',{b:'#d94e8b',l:'#ffb3d2',lx:7,ly:6});khoi(P('M-56,-20 Q-52,-76 0,-76 Q52,-76 56,-20 Q0,2 -56,-20Z'),'#ff95c0',{lw:7});net('M-22,-178 L-26,-118 M22,-178 L26,-122',8,'#fff')});
 nhom(o.dx+Math.sin(o.nga)*190,-288+o.dy,1,o.dau+o.nga*.5,()=>{
  khoi(P('M-40,-292 C-70,-360 -20,-392 6,-362 C40,-400 92,-352 46,-292Z'),'#ffdb45',{b:'#e5a81c'});khoi(R(-50,-314,100,34,17),'#5ce0c6',{b:'#34ab95',by:-8,bx:0,lw:8});
  khoi(E(0,-142,166,156),'#ffdb45',{b:'#eeae22',bx:-20,by:-16,l:'#fff09a',lx:8,ly:8});c.fillStyle='rgba(255,90,90,.36)';c.fill(E(-122,-92,30,20));c.fill(E(122,-92,30,20));
  for(const k of[-1,1]){mat(k*64,-172,52,60,{mau:'#20362f',mau2:'#2e9c78',...o.mat,...(k<0?o.matT:o.matP)},'#f2bf2c');net(k<0?'M-112,-204 l-24,-12 M-104,-218 l-18,-20':'M112,-204 l24,-12 M104,-218 l18,-20',8)}
  may(-64,-258,34,o.may);may(64,-258,34,{...o.may,...o.mayP});
  const m=kep(o.mieng.mo||0),r=(o.mieng.rong||0)*10;if(m>.05)khoi(P(`M${-66-r},-84 Q0,-62 ${66+r},-84 Q${62+r},${-52+m*54} 0,${-44+m*58} Q${-62-r},${-52+m*54} ${-66-r},-84Z`),'#e86f1c',{lw:8}),c.fillStyle='#5a1230',c.fill(P(`M${-52-r},-82 Q0,-60 ${52+r},-82 Q${46+r},${-62+m*44} 0,${-56+m*46} Q${-46-r},${-62+m*44} ${-52-r},-82Z`)),c.fillStyle='#ff7387',m>.3&&c.fill(E(0,-60+m*32,26,10));
  khoi(P(`M${-82-r},-88 C-76,-112 -40,-124 0,-124 C40,-124 76,-112 ${82+r},-88 C60,-66 30,-60 0,-60 C-30,-60 -60,-66 ${-82-r},-88Z`),'#ff8f2e',{b:'#e0691a',bx:0,by:-10,l:'#ffc07d',lx:4,ly:5,lw:9});net('M-18,-104 l2,5 M18,-104 l-2,5',7)});
 if(sau.includes('t'))tay(-1,o.tt);if(sau.includes('p'))tay(1,o.tp);o.them&&o.them()})}
// ---------- MIC SAU LƯNG: viên micro có hai tai to ----------
function mic(o){o={...bn,tt:[-120,-60,-18],tp:[120,-60,18],...o};const Q=o.vang?['#ffd76a','#e0a42c','#fff2bd','rgba(150,90,0,.26)','#f0bd45','#8a63e8','#6844bd','#e0a42c']:['#b9a5ff','#8f7bd8','#e6dcff','rgba(70,45,140,.28)','#9c87ea','#ffc62e','#dc8b12','#8f7bd8'];than(o,()=>{
 for(const[k,q]of[[-1,o.ct],[1,o.cp]]){day(cong(k*36,-60,q[0]*.8,q[1]-14,0),20,Q[7],null);khoi(E(q[0]*.8+k*6,q[1]-10,30,16),'#fff',{lw:8})}
 const tay=(k,q)=>{const d=cong(k*104,-130,q[0],q[1],q[2]);day(d,20,Q[7],null);khoi(E(q[0],q[1],24),'#fff',{b:'#cfc9dc',lw:8,bx:-6,by:-6})};tay(-1,o.tt);tay(1,o.tp);
 nhom(0,-60,1,o.nga+o.dau,()=>{for(const k of[-1,1])nhom(k*104,-110,[k,1],0,()=>{c.rotate(-.25+o.tai*.9);khoi(P('M-10,-40 C20,-130 130,-140 138,-54 C144,10 70,70 -6,44Z'),'#ff9db0',{b:'#e06a86',bx:-10,by:-10});net('M26,-30 C40,-84 104,-86 104,-44 C104,-14 66,6 44,8 M50,-22 C58,-52 84,-52 84,-34',9,'#c34a69');if(k>0&&o.bang)nhom(84,-60,1,.5,()=>{khoi(R(-46,-17,92,34,17),'#ffe0ae',{lw:7});khoi(R(-17,-14,34,28,5),'#fff',{lw:0})})});
  const h=E(0,-100,126,118);khoi(h,Q[0],{b:Q[1],l:Q[2]});c.save();c.clip(E(0,-100,112,104));c.fillStyle=Q[3];for(let i=-6;i<7;i++)for(let j=-6;j<7;j++)c.fill(E(i*24+(j&1)*12,-100+j*21,5));c.restore();khoi(P('M-126,-62 Q0,-14 126,-62 Q128,-34 112,-20 Q0,30 -112,-20 Q-128,-34 -126,-62Z'),Q[5],{b:Q[6],lw:9});
  for(const k of[-1,1])mat(k*48,-122,38,44,{mau:'#33204f',mau2:'#8a5bd6',...o.mat},Q[4]);may(-50,-188,28,o.may);may(50,-188,28,o.may);mieng(0,-72,o.mieng,.72)});o.them&&o.them()})}
// ---------- CHÍP: con vi xử lý cầm cục gôm ----------
function chip(o){o={...bn,tt:[-170,-120,-20],tp:[170,-120,20],...o};than(o,()=>{
 for(const[k,q]of[[-1,o.ct],[1,o.cp]]){day(cong(k*44,-60,q[0],q[1]-14,0),20,'#c9d3e6',null);khoi(E(q[0]+k*6,q[1]-10,32,16),'#ffc62e',{lw:8})}
 const tay=(k,q)=>{const d=cong(k*130,-150,q[0],q[1],q[2]);day(d,20,'#c9d3e6',null);khoi(E(q[0],q[1],26),'#fff',{b:'#cfc9dc',lw:8,bx:-6,by:-6});k>0&&o.cam&&nhom(q[0],q[1],1,0,o.cam)};tay(-1,o.tt);
 nhom(0,-60,1,o.nga+o.dau,()=>{c.fillStyle='#ffd36b';for(let i=-2;i<3;i++)for(const k of[-1,1]){khoi(R(k>0?118:-158,-130+i*42-11,40,22,6),'#ffd36b',{lw:7,b:'#d99a24',bx:0,by:-6})}khoi(R(-132,-248,264,236,34),'#2f8f76',{b:'#1f6656',l:'#63c9ab'});khoi(R(-106,-224,212,188,24),'#56b89f',{lw:7,b:'#3d9780',bx:-8,by:-8});
  for(const k of[-1,1])mat(k*50,-148,40,42,{mau:'#123',mau2:'#2bc4a0',...o.mat},'#3f9a84');khoi(E(-50,-148,54),'rgba(255,255,255,.08)',{lw:8,v:'#ffc62e'});khoi(E(50,-148,54),'rgba(255,255,255,.08)',{lw:8,v:'#ffc62e'});net('M-4,-150 h8',8,'#ffc62e');may(-50,-214,28,o.may,'#9ff0d8');may(50,-214,28,o.may,'#9ff0d8');
  c.save();mieng(0,-78,{...o.mieng},.8);c.restore()});tay(1,o.tp);o.them&&o.them()})}
// ---------- ĐIỆN THOẠI, mặt lưng. Gốc ở tâm. Lỗ ở LO ----------
const LO=[-4,-262];
function dt(o={}){const w=150,h=310;khoi(R(-w,-h,2*w,2*h,56),o.m||'#7ad6e8',{b:o.b||'#4aa7c4',bx:-18,by:-14,l:'#d3f7ff',lx:8,ly:8,lw:12});khoi(R(w-2,-130,14,92,6),'#3b87a3',{lw:8});
 if(o.sim)khoi(R(-w-12,-90,14,96,6),o.sim>1?'#ffe14d':'#3b87a3',{lw:8});
 khoi(R(-128,-288,180,190,50),'#a5e9f5',{b:'#6cc3d9',bx:-8,by:-8,lw:10});for(const[x,y]of[[-78,-236],[-78,-150]]){khoi(E(x,y,38),'#2a2140',{lw:9});khoi(E(x,y,22),'#4b3f7a',{lw:0});c.fillStyle='#8fd8ff';c.fill(E(x-8,y-8,8))}khoi(E(12,-196,17),'#fff6cf',{lw:7,b:'#ffd76a',bx:-5,by:-5});khoi(E(LO[0]+14,-246,o.lo||8),'#120b18',{lw:5});
 c.save();c.globalAlpha*=.5;c.fillStyle='#fff';c.fill(P('M96,-290 L128,-290 L-20,290 L-70,290Z'));c.restore();nhom(0,90,1,0,()=>{c.fillStyle='rgba(20,60,90,.45)';c.font='900 40px B';c.textAlign='center';c.fillText('MÙI AURA',0,0)})}
const que=()=>{c.save();khoi(P('M-8,0 L-5,-190 Q0,-204 5,-190 L8,0Z'),'#dfe6f2',{b:'#98a4bd',bx:-4,by:0,lw:7});const p=E(0,30,34,36);net(p,30);net(p,15,'#c9d3e6');c.restore()};
// ---------- CHỮ ----------
function chu(s,x,y,co,m='#fff',o={}){c.save();c.font=`900 ${co}px B`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=co*(o.day||.26);c.strokeStyle=o.v||K;c.shadowColor='rgba(15,8,30,.55)';c.shadowOffsetY=co*.1;c.strokeText(s,x,y);c.shadowColor='transparent';c.fillStyle=m;c.fillText(s,x,y);c.restore()}
function the(s,x,y,co,m,o={}){c.save();c.font=`900 ${co}px B`;const w=c.measureText(s).width+co*1.1,h=co*1.62;nhom(x,y,o.s??1,o.r||0,()=>{khoi(R(-w/2,-h/2,w,h,o.bo||co*.42),m,{b:o.b||'rgba(40,10,60,.18)',bx:0,by:-9,lw:9});c.font=`900 ${co}px B`;c.textAlign='center';c.textBaseline='middle';c.fillStyle=o.mc||K;c.fillText(s,0,co*.04)});c.restore()}
