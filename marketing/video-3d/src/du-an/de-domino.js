// Đá một cái, đổ cả phố: 96 nhịp/phút, 80 nhịp = 50 giây. Bé Dê đi trước, cả phố kẹo đổ đuổi theo sau; khung cuối nối khung đầu.
// Máy quay làm bằng cách xoay và thu phóng cả thế giới, nên đèn và khung bóng luôn bám theo khung hình.
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {T,cl,mix,em,ra,rnd,lx,kenh,san,nhua,bong,hop,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';
const B=.625,N=80,DAI=N*B,PI=Math.PI,DA=1,NUI=44,CHAM=51,CHINH=53.3,DI=54,SAP=56;
const vong=t=>((t%DAI)+DAI)%DAI,nhip=t=>vong(t)/B,trong=(b,x,y)=>b>=x&&b<y,mem=(b,x,y)=>em((b-x)/(y-x));
// ---------- Đường đi của Bé Dê (đơn vị theo nhịp)
const XT=[0];{const v=b=>{let s=2.1-.6*Math.exp(-((((b+40)%80-41)/.45)**2));s*=1-mem(b,45,45.8)*(1-mem(b,DI,DI+.6));return s+.5*mem(b,DI,DI+.6)*(1-mem(b,55.6,57))};for(let i=0;i<N*100;i++)XT.push(XT[i]+v((i+.5)/100)/100)}
const W=XT[N*100],X=b=>{const n=Math.floor(b/N),q=(b-n*N)*100,i=Math.min(N*100-1,Math.floor(q));return n*W+XT[i]+(XT[i+1]-XT[i])*(q-i)},XS=X(46),ZNUI=-5.2;
const Z=b=>{b=((b%N)+N)%N;return .6*mem(b,1.2,2.8)*(1-mem(b,39,44.5))+ZNUI*mem(b,39,44.5)*(1-mem(b,55,67))-.6*0};
// ---------- Dãy domino: mỗi viên là một đa giác lồi trong mặt (x,y), xoay quanh cạnh dưới phía trước
const D=[],hNon=5.0,them=(k,H,day,rong,b,dg)=>D.push({k,H,T:day,R:rong,b,i:D.length,dg:dg||[[0,0],[0,H],[-day,H],[-day,0]]});
for(let i=0;i<14;i++)them('gach',1.45+i*.085,.34+i*.008,1.0+i*.035,DA+i*.5);
[8,9,10,11,12,14].forEach((b,i)=>{const H=2.9+i*.2,t=1.05+i*.05;them('sua',H,t,1.7+i*.08,b,[[0,0],[0,H*.76],[-t*.42,H],[-t*.58,H],[-t,H*.76],[-t,0]])});
[16,18,20,22].forEach((b,i)=>them('tu',4.7+i*.55,1.7+i*.1,2.7+i*.2,b));
[24,28,32,36,40].forEach((b,i)=>{const H=7.2+i*1.6,t=2.3+i*.16;them('nha',H,t,4.2+i*.5,b,[[0,0],[0,H*.86],[-t*.24,H],[-t*.76,H],[-t,H*.86],[-t,0]])});
const HN=19,TN=3.7;them('nui',HN,TN,17,NUI);const nD=D.length,NU=D[nD-1];
const XDAU=X(DA)+2.2,PNUI=XS-Math.sqrt((HN-.7)**2-hNon**2);// chân viên cuối, tính ngược từ chỗ Bé Dê đứng
{let L=0,G=0;D.forEach((d,i)=>{L+=d.T;if(i<nD-1){d.g0=d.H*(d.k=='gach'?.33:.42);G+=d.g0}});const k=(PNUI-XDAU-L)/G;let x=XDAU;D.forEach(d=>{x+=d.T;d.x=x;d.z=(d.k=='gach'?-1.05:-1.25)-d.R/2;x+=(d.g0||0)*k});window.khe=k}
const dinh=(d,a,x=d.x)=>{const c=Math.cos(a),s=Math.sin(a);return d.dg.map(([p,q])=>[x+p*c+q*s,-p*s+q*c])};
// khe hở lớn nhất giữa hai đa giác lồi; âm là xuyên nhau
function ho(P,Q){let m=-1e9;for(const[A,E]of[[P,Q],[Q,P]])for(let i=0;i<A.length;i++){const p=A[i],q=A[(i+1)%A.length];let nx=-(q[1]-p[1]),ny=q[0]-p[0];const l=Math.hypot(nx,ny);nx/=l;ny/=l;let b=1e9;const h=A.reduce((s,v)=>s+(v[0]-p[0])*nx+(v[1]-p[1])*ny,0);if(h>0){nx=-nx;ny=-ny}for(const v of E)b=Math.min(b,(v[0]-p[0])*nx+(v[1]-p[1])*ny);m=Math.max(m,b)}return m}
const NB=240;function taoTua(){for(let i=0;i<nD-1;i++){const d=D[i],e=D[i+1];d.tua=new Float32Array(NB+1);for(let j=0;j<=NB;j++){const Q=dinh(e,j/NB*PI/2);let a=0,ok=true;while(a<PI/2&&(ok=ho(dinh(d,a),Q)>.004))a+=.03;if(!ok){let lo=Math.max(0,a-.03),hi=a;for(let r=0;r<16;r++){const m=(lo+hi)/2;ho(dinh(d,m),Q)>.004?lo=m:hi=m}a=lo}d.tua[j]=Math.min(a,PI/2)}d.dam=d.tua[0]}}
const doc=(a,x)=>{const q=cl(x/(PI/2))*NB,i=Math.min(NB-1,Math.floor(q));return mix(a[i],a[i+1],q-i)};
const GN=Math.acos(hNon/(HN-.7));
const gocNui=b=>{if(b<NUI)return 0;if(b<CHAM)return GN*Math.pow((b-NUI)/(CHAM-NUI),1.45);const roi=55.35;if(b<roi)return GN-.004*Math.exp(-(b-CHAM)*3)*Math.sin((b-CHAM)*14)-.012*mem(b,CHINH-.5,CHINH)*(1-mem(b,CHINH,CHINH+.3));const u=(b-roi)/(SAP-roi);if(u<1)return mix(GN,PI/2,.25*u+.75*u*u);const e=(b-SAP)*B;return PI/2-.02*Math.exp(-e*7)*Math.abs(Math.sin(e*14))};
function goc(b){const a=new Float32Array(nD);a[nD-1]=gocNui(b);for(let i=nD-2;i>=0;i--){const d=D[i],s=D[i+1].b;if(b<=d.b)a[i]=0;else if(b<s){const u=(b-d.b)/(s-d.b),k=d.k=='nha'?.22:d.k=='tu'?.3:i?.5:.75,p=d.k=='nha'?2.8:2.2;a[i]=d.dam*(k*u+(1-k)*Math.pow(u,p))}else a[i]=doc(d.tua,a[i+1])}return a}
// ---------- Lò xo tuần hoàn
let K,CM;function kenhVong(ds){const P={};for(const k in ds){const s=ds[k],p=typeof s.p=='function'?s.p:b=>{let v=s.p[0][1];for(const[a,x]of s.p)if(b>=a)v=x;return v};P[k]={f:s.f||3,z:s.z??.5,p:t=>p(((t/B-16)%N+N)%N),da:(s.da||[]).flatMap(([a,v])=>[[(a+16-N)*B,v],[(a+16)*B,v]]).filter(a=>a[0]>=0).sort((x,y)=>x[0]-y[0])}}const o=kenh(DAI+16*B+.1,P),r={};for(const k in o)r[k]=t=>o[k](vong(t)+16*B);return r}
const NHIP=[...Array(N).keys()].filter(b=>b<45.4||b>=DI),NANG=[24,28,32,36,40,NUI];
function taoKenh(){const da=(k,m=0)=>NHIP.map(b=>[b,k]).concat(NANG.map(b=>[b,k*(1+m)])),nl=(b,...a)=>a.some(([x,y])=>b>=x&&b<y);
  const s=b=>Math.sin(PI*b);
  const tay=(b,ph)=>{// ph=0 tay trái, 1 tay phải: đích của bàn tay
    b-=ph*.05;const w=s(b+.15+ph),n=Math.cos(2*PI*b);
    if(nl(b,[10,12.4]))return ph?[-.45+.3*Math.sign(Math.sin(4*PI*b)),2.25,1.25]:[1.35,1.15,-.3];// phủi vai
    if(nl(b,[17,20.4]))return[1.45,2.1+.85*Math.sin(PI*b+ph*PI),.55];// sóng tay
    if(nl(b,[25,28],[33,36.4]))return[1.05,2.95+.3*n,.75];// nâng mái nhà
    if(nl(b,[29,32]))return ph?[1.5,1.9,1.0]:[-.1,2.15,1.45];
    if(nl(b,[37,40.4]))return(Math.floor(b)+ph)%2?[1.3,3.2,.4]:[1.2,1.5,.9];
    if(nl(b,[45.4,47.2]))return[1.3,1.65,.35];if(nl(b,[47.2,CHAM]))return[.95,1.35,.75];
    if(nl(b,[CHAM,52.3]))return[1.1,1.5,.7];if(nl(b,[52.3,54.1]))return ph?[1.1,3.4,.7]:[1.0,1.3,.4];
    if(nl(b,[SAP-.1,58]))return[1.55,2.35,.5];if(nl(b,[58,60]))return ph?[1.1,3.35,.65]:[1.2,1.3,.3+.6*w];
    if(nl(b,[61,63.4]))return ph?[1.35,1.15,-.3]:[-.45+.3*Math.sign(Math.sin(4*PI*b)),2.25,1.25];
    if(nl(b,[65,69]))return ph?[1.2,1.2,.2+.6*w]:[1.45,2.75+.25*n,.5];
    if(nl(b,[72.4,74.6]))return[1.5,2.0,.2];
    return[1.22,1.3+.12*n,.25+.85*w]};
  const im=b=>nl(b,[45.4,DI]);
  K=kenhVong({
   sq:{p:b=>im(b)?(b<47?.03:b<CHAM?-.05:b<DI-.45?-.02:-.13):nl(b,[.3,.8])?-.1:0,f:5,z:.35,da:NHIP.map(b=>[b,-2.6]).concat(NANG.map(b=>[b,-1.2]),[[CHAM,-1.2],[SAP,2.5]])},
   trx:{p:b=>nl(b,[.2,.95])?-.1:nl(b,[.95,1.6])?-.2:im(b)?0:nl(b,[SAP,58])?.12:-.06,f:3,z:.45},
   drx:{p:b=>nl(b,[46.75,48.5])?.34:nl(b,[48.5,CHAM])?-.02:nl(b,[CHAM,52.2])?.1:nl(b,[52.2,DI])?-.05:-.06,f:2.4,z:.55,da:NHIP.map(b=>[b,2.1])},
   drz:{p:b=>nl(b,[49.9,CHAM])?.13:nl(b,[52.3,53.9])?.3:im(b)?0:nl(b,[58,60])?.2:0,f:2.4,z:.45},
   dry:{p:b=>nl(b,[46.75,48.5])?-.6:0,f:.95,z:.8},
   mat:{p:b=>nl(b,[45,48.8])?.5:nl(b,[48.8,57])?0:nl(b,[57,60])?.35:.5,f:.8,z:.9},
   // mặt: mắt trước, mày sau, đầu sau nữa
   nx:{p:b=>nl(b,[4,7],[13,15],[22,24])?.9:nl(b,[30,32],[40.5,43])?-.8:nl(b,[46.3,47.9])?-.7:nl(b,[47.9,49])?1:0,f:6,z:.75},ny:{p:b=>nl(b,[.3,1.3])?0:nl(b,[46.3,47.9])?-1:nl(b,[CHAM+.15,52])?1:nl(b,[66,69])?-.3:0,f:6,z:.75},
   mi:{p:b=>nl(b,[45.4,46.3])?.12:nl(b,[46.3,49.9])?0:nl(b,[49.9,CHAM])?.0:nl(b,[CHAM,52.1])?0:nl(b,[52.1,SAP+1])?.42:nl(b,[26,27.8],[34,36])?.1:.27,f:5,z:.8},
   mato:{p:b=>nl(b,[46.4,49])?1.1:nl(b,[49,CHAM])?1.18:nl(b,[CHAM,52])?1.12:1,f:5,z:.45},
   ml:{p:b=>nl(b,[4.05,7])?.9:nl(b,[46.45,CHAM])?.8:nl(b,[CHAM+.1,52.1])?1:nl(b,[52.2,DI])?-.4:nl(b,[13.05,15],[40.5,43])?.8:0,f:4,z:.45},mr:{p:b=>nl(b,[46.45,49.9])?.7:nl(b,[49.9,CHAM])?1:nl(b,[CHAM+.1,52.1])?1:nl(b,[52.2,DI])?.7:nl(b,[22,24],[30,32])?.8:0,f:4,z:.45},
   ngh:{p:b=>nl(b,[46.5,CHAM])?.75:nl(b,[CHAM,52.1])?.4:-.12,f:4,z:.6},
   tai:{p:b=>nl(b,[45.4,46.8])?.35:nl(b,[46.8,DI])?-.55:0,f:2.7,z:.26,da:da(-4.6,.6)},taiy:{p:b=>nl(b,[SAP,58])?-1.2:0,f:2.5,z:.3},rau:{p:b=>nl(b,[SAP,58])?-.6:0,f:3,z:.22,da:da(3)},rauz:{p:b=>im(b)?0:.3*Math.sign(s(b)),f:2.2,z:.24},duoi:{p:()=>0,f:3.4,z:.24,da:da(-5)},duoiz:{p:b=>im(b)?0:.5*(Math.floor(b*2)%2?1:-1),f:4,z:.4},
   ha:{p:b=>nl(b,[4,5],[26,27.6],[34,35.6])?.75:nl(b,[50.2,CHAM])?.22:nl(b,[CHAM,CHAM+.5])?.4:nl(b,[66.4,68])?.8:0,f:6,z:.6},
   vai:{p:()=>-.1,f:3,z:.3,da:da(3.4).concat([[SAP,7]])},gx:{p:b=>nl(b,[SAP,57.6])||im(b)?0:-.35,f:2,z:.4},gz:{p:b=>nl(b,[SAP,57.6])?1.3:0,f:3,z:.4},gy:{p:()=>-.3,f:3,z:.25,da:da(5)},
   lx:{p:b=>tay(b,0)[0],f:3,z:.5},ly:{p:b=>tay(b,0)[1],f:3.2,z:.45},lz:{p:b=>tay(b,0)[2],f:3,z:.55},rx:{p:b=>tay(b,1)[0],f:3,z:.5},ry:{p:b=>tay(b,1)[1],f:3.2,z:.45},rz:{p:b=>tay(b,1)[2],f:3,z:.55},
   kinh:{p:b=>nl(b,[57.2,77.2])?1:0,f:1.7,z:.72},
   nz:{p:b=>nl(b,[CHAM,CHINH])?-.42:0,f:3,z:.3,da:[[CHINH,6]]},nx2:{p:b=>nl(b,[CHAM,CHINH])?.16:0,f:2.6,z:.3},ny2:{p:()=>0,f:3.4,z:.3,da:da(1.1,1.6).concat([[SAP,5]])}});
  CM=kenhVong({d:{p:[[0,22],[2,22.5],[7,25.5],[14,30],[21,36],[32,41],[41,47],[45.3,31],[47.8,23.5],[50,19.5],[54.2,29],[59,27],[62.5,26.5],[71,23.5],[75,22]],f:.4,z:1},
   o:{p:[[0,.12],[2,.34],[6,.62],[13,.86],[21,1.06],[31,1.2],[40.5,1.42],[57.4,.95],[61,.42],[71,.12]],f:.33,z:1},
   e:{p:[[0,.17],[6,.15],[14,.11],[22,.07],[42,.02],[50,.035],[54.5,.1],[61,.16]],f:.35,z:1},
   g:{p:[[0,-.75],[1.4,.2],[4,1.0],[13,1.35],[21,1.9],[40,.5],[47,0],[60,.1],[63.5,1.5],[71,-.2],[74,-.75]],f:.4,z:1},
   y:{p:[[0,2.95],[7,3.7],[14,4.6],[21,6],[32,7],[41,8.4],[45.3,5.2],[47.8,4.1],[50,3.85],[54.2,4.9],[60,3.7],[66,3.15]],f:.4,z:1},
   la:{p:[[0,-.62],[40.8,-2.72],[56.6,-.62]],f:.42,z:1},le:{p:[[0,.62],[40.8,.97],[56.6,.62]],f:.42,z:1}})}
// ---------- Bước chân: chạm đất đúng phách, đứng yên trên mặt đất tới lúc nhấc
const BUOC=[[],[]];for(let n=-1;n<=1;n++)for(let k=0;k<N;k++){const c=k%2?0:1,b=n*N+k;let r=k+.86,x=X(b+.45),d=b;if(k>=46&&k<55)continue;if(k==45){x=X(46);r=54.15}if(k==1){d=b+.6;x=X(b+1.0);r=k+1.2}if(k==0)r=k+1.05;BUOC[c].push({d,r:n*N+r,x,z:Z(b+.4)});if(k==44)BUOC[1].push({d:n*N+47,r:n*N+55.05,x:X(46)-.12+n*W,z:ZNUI,cham:1})}
for(const L of BUOC)for(const p of L)if(Math.abs(((p.d%N)+N)%N-45)<.01)p.x=X(p.d+1);
const KDA=[[.28,-1.25,.95,.75],[.62,-.7,.6,.45],[1,1.36,.72,-.5],[1.2,1.42,1.08,-.62]];
function chan(b,c,X0,Z0){const L=BUOC[c];let i=0;while(i+1<L.length&&L[i+1].d<=b)i++;const p=L[i],q=L[i+1];if(b<=p.r||!q)return[p.x-X0,0,p.z-Z0,0];const u=(b-p.r)/(q.d-p.r),n=Math.floor((b+.2)/N)*N,bb=b-n;
  if(!c&&bb>-.2&&bb<1.6){const P=[[p.r-n,p.x-X(p.r),0,0],...KDA,[1.6,q.x-X(q.d),0,0]];let j=0;while(j+2<P.length&&P[j+1][0]<=bb)j++;const a=P[j],e=P[j+1],l=e[0]-a[0],v=cl((bb-a[0])/l),v2=v*v,v3=v2*v,h=w=>{const m0=j?(P[j+1][w]-P[j-1][w])/(P[j+1][0]-P[j-1][0]):0,m1=j+2<P.length?(P[j+2][w]-P[j][w])/(P[j+2][0]-P[j][0]):0;return(2*v3-3*v2+1)*a[w]+(v3-2*v2+v)*l*m0+(-2*v3+3*v2)*e[w]+(v3-v2)*l*m1};return[h(1),Math.max(0,h(2)),mix(p.z,q.z,cl(u))-Z0-.42*Math.exp(-(((bb-1)/.4)**2)),h(3)]}
  if(q.cham)return[mix(p.x,q.x,em(u*2.2))-X0,.6*em(u*4)*(1-em((u-.62)/.38)),mix(p.z,q.z,em(u*1.6))-Z0,.25*Math.sin(PI*u)];// chân lơ lửng rồi mới dám đặt xuống
  const w=u*u*(3-2*u)*.6+u*.4;return[mix(p.x,q.x,w)-X0,.62*Math.sin(PI*Math.pow(u,.8)),mix(p.z,q.z,w)-Z0,.6*Math.sin(2*PI*u*.75)*(1-u*.4)]}
const nay=b=>{let y=0;for(const[c,h]of[...NANG.map((c,i)=>[c,.32+i*.07]),[SAP,1.15]]){const u=(b-c)*B/(c==SAP?.62:.42);if(u>0&&u<1)y+=4*h*u*(1-u)}return y};
function pose(t,o){const b=nhip(t),k={};for(const n in K)k[n]=K[n](t);const w=b<45?1:b<46?1-em(b-45):b<DI?0:em(b-DI),p2=2*PI,X0=X(b),Z0=Z(b);
  // chớp mắt: nhắm 5, giữ 2, mở 8 khung, hai mắt lệch nhau
  const chop=l=>[5.4,13.1,22.1,31.2,40.6,48.05,50.45,52.15,55.4,78.4].reduce((m,c)=>{const e=(b-c)*B*60-l;return Math.max(m,e<0?0:e<5?e/5:e<7?1:e<15?1-(e-7)/8:0)},0);
  const xo=em((b-72.6)/1.9)*p2*(b<79?1:0),yaw=o+(PI/2-o)*k.mat,quay=yaw+xo,cq=Math.cos(quay),sq=Math.sin(quay),ch=[0,1].map(c=>{const[x,y,z,r]=chan(b,c,X0,Z0),s=c?1:-1;return[(x*cq-z*sq+s*.52)*s,Math.max(0,y),x*sq+z*cq+.05,r]});
  const S=Math.sin(PI*(b+.1));
  return{y:nay(b),ry:quay,p:{sq:k.sq+w*-.045*Math.cos(p2*(b-.14))+(1-w)*.008*Math.sin(t*2.8),nang:w*-.13*Math.cos(p2*(b-.16)),vai:k.vai,trx:k.trx,trz:w*.12*S,try_:w*-.24*S,drx:k.drx,dry:k.dry-(yaw-o)*.62+w*.1*S,drz:k.drz+w*-.13*Math.sin(PI*(b-.05)),tai:k.tai,taiy:k.taiy,rau:k.rau,rauz:k.rauz,duoi:k.duoi,duoiz:k.duoiz,nhayl:chop(0),nhayr:chop(1.5),
   nhinx:k.nx,nhiny:k.ny,mi:cl(k.mi),mato:k.mato,mayl:k.ml,mayr:k.mr,nghieng:k.ngh,vui:trong(b,34,36)||trong(b,8.6,9.8)?1:0,ha:cl(k.ha,0,1.4),kinh:cl(k.kinh,0,1.05),tl:[k.lx,k.ly,k.lz],tr:[k.rx,k.ry,k.rz],cl:ch[0],cr:ch[1],gio:[k.gx,k.gy,k.gz]},non:[k.nx2,k.nz,k.ny2]}}
// ---------- Hình khối gộp màu
const C=c=>new T.Color(c),dt=(g,x=0,y=0,z=0,s=1,r)=>{if(r)g.rotateX(r[0]).rotateY(r[1]).rotateZ(r[2]);Array.isArray(s)?g.scale(...s):s!=1&&g.scale(s,s,s);g.translate(x,y,z);return g};
const gop=l=>mergeGeometries(l.map(([g,m])=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!='position'&&k!='normal')g.deleteAttribute(k);const n=g.attributes.position.count,a=new Float32Array(n*3),c=C(m);for(let i=0;i<n;i++)c.toArray(a,i*3);g.setAttribute('color',new T.BufferAttribute(a,3));return g}));
const cau=(r,x=20,y=14)=>new T.SphereGeometry(r,x,y),tru=(a,b,h,n=20)=>new T.CylinderGeometry(a,b,h,n),tien=(a,n=40)=>new T.LatheGeometry(a.map(p=>new T.Vector2(...p)),n),khoiX=(R,H,day,bo,r,a=10,b=14,c=6)=>dt(hop(R,H,day,bo,r,a,b,c),-day/2,H/2,0,1,[0,PI/2,0]);
const SAN='#ff6250',KEM='#fff0d6',NGHE='#ffb21e',TIM='#4b2f96',OAI='#b59bff',QUY='#d98f4a',SOC='#7a4030';
let the,xa,may,de,NON,CON=[],mv,sang,HATS=[],DENV={};
const cham=(s,R,H,n)=>{const l=[],r=Math.min(R,H*.5)*.115,P={1:[[0,0]],2:[[-1,1],[1,-1]],3:[[-1,1],[0,0],[1,-1]],4:[[-1,1],[1,1],[-1,-1],[1,-1]],5:[[-1,1],[1,1],[0,0],[-1,-1],[1,-1]],6:[[-1,1],[1,1],[-1,0],[1,0],[-1,-1],[1,-1]]}[n];for(const[a,c]of P)l.push([dt(cau(r,20,12),0,s+c*H*.135,a*R*.26,[.28,1,1]),KEM]);return l};
function vien(d){const g=new T.Group,{H,T:t,R,i}=d,add=(q,m=mv)=>{const o=bong(new T.Mesh(q,m));g.add(o);return o};
  if(d.k=='gach'||d.k=='nui'){const nui=d.k=='nui',mau=nui?SAN:[SAN,NGHE,'#8d6bf0'][i%3],q=[[khoiX(R,H,t,Math.min(R,H)*.13,Math.min(t*.4,R*.1),nui?20:10,nui?24:14,8),mau],[dt(hop(R*.74,H*.022,t*.06,H*.01,H*.006,6,3,2),0,H*(nui?.47:.5),0,1,[0,PI/2,0]),KEM],...cham(H*(nui?.68:.75),R,H,1+(i*5+4)%6),...cham(H*.25,R,H,1+(i*3+2)%6)];
    if(nui){// chóp kem tuyết chảy xuống như đỉnh núi
      const s=new T.Shape,n=13,x0=R/2-.02,st=(R-.04)/n;s.moveTo(-R/2+.5,0);s.lineTo(R/2-.5,0);s.lineTo(x0,-.6);for(let j=0;j<n;j++){const a=x0-st*j,c=a-st,l=1.0+rnd(j*3+1)*2.0;s.lineTo(a-.12,-l*.7);s.quadraticCurveTo(a-.14,-l,(a+c)/2,-l);s.quadraticCurveTo(c+.14,-l,c+.12,-l*.7);s.lineTo(c+.06,-.8);s.lineTo(c,-.75)}s.lineTo(-R/2+.02,-.6);const e=new T.ExtrudeGeometry(s,{depth:t+.02,bevelEnabled:true,bevelSize:.1,bevelThickness:.1,bevelSegments:3,curveSegments:8});e.translate(0,0,-t/2-.01);q.push([dt(e,-t/2,H+.0,0,1,[0,PI/2,0]),'#fff4e6']);for(let j=0;j<90;j++)q.push([dt(new T.CapsuleGeometry(.1,.34,4,8),-t*(.06+.88*rnd(j*3+2)),H+.12,(rnd(j*7+1)-.5)*R*.95,1,[PI/2,rnd(j)*6.3,0]),[SAN,NGHE,'#8d6bf0','#ff8fa0'][j%4]])}
    add(gop(q))}
  else if(d.k=='sua'){const hb=H*.76,c=[SAN,NGHE,'#7a5be0'][i%3],sh=new T.Shape;sh.moveTo(-t/2+.02,0);sh.lineTo(t/2-.02,0);sh.lineTo(t*.09,H*.17);sh.lineTo(t*.09,H*.235);sh.lineTo(-t*.09,H*.235);sh.lineTo(-t*.09,H*.17);const e=new T.ExtrudeGeometry(sh,{depth:R-.12,bevelEnabled:true,bevelSize:.03,bevelThickness:.05,bevelSegments:2});e.translate(0,0,-(R-.12)/2);
    add(gop([[khoiX(R,hb+.03,t,.1,.07),'#fff6e8'],[dt(e,-t/2,hb-.01,0,1,[0,PI/2,0]),c],[dt(khoiX(R+.02,H*.14,t+.02,.08,.05,8,4,6),.01,0,0),c]]));
    const x=document.createElement('canvas');x.width=x.height=512;const y=x.getContext('2d');y.textAlign='center';y.fillStyle=c;y.beginPath();y.moveTo(256,30);y.bezierCurveTo(330,150,390,200,390,270);y.arc(256,270,134,0,PI);y.bezierCurveTo(122,200,182,150,256,30);y.fill();y.fillStyle='#fff6e8';for(const s of[-1,1]){y.beginPath();y.ellipse(256+s*48,262,17,23,0,0,7);y.fill()}y.strokeStyle='#fff6e8';y.lineWidth=13;y.lineCap='round';y.beginPath();y.arc(256,292,40,.35,PI-.35);y.stroke();y.fillStyle=c;y.font='400 92px Dela';y.fillText('SỮA DÊ',256,500);const tx=new T.CanvasTexture(x);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;const m=new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.5,polygonOffset:true,polygonOffsetFactor:-2});
    for(const[k,w]of[[0,R],[1,t]]){const e=Math.min(hb*.68,w*.9),p=new T.Mesh(new T.PlaneGeometry(e,e),m);p.receiveShadow=true;if(k)p.position.set(-t/2,hb*.58,R/2+.012);else{p.rotation.y=PI/2;p.position.set(.012,hb*.58,0)}g.add(p)}}
  else if(d.k=='tu'){const c=['#ff8a72','#ffc24a','#a78bff','#ff7f8e'][i%4],q=[[dt(khoiX(R,H-.16,t,.42,.2,14,18,8),0,.16,0),c]];q.push([dt(hop(R*.97,.07,.05,.02,.01,8,2,2),0,H*.64,0,1,[0,PI/2,0]),'#5b2d6a']);for(const[y,l]of[[H*.75,H*.13],[H*.45,H*.22]])q.push([dt(new T.CapsuleGeometry(.075,l,6,12),.17,y,R*.34),KEM],[dt(tru(.05,.05,.2,8),.08,y+l*.42,R*.34,1,[0,0,PI/2]),KEM],[dt(tru(.05,.05,.2,8),.08,y-l*.42,R*.34,1,[0,0,PI/2]),KEM]);
    for(let j=0;j<4;j++)q.push([dt(cau(.17,14,10),.03,H*(.3+.12*j),-R*(.12+.2*rnd(j+i)),[.35,1,1]),[NGHE,KEM,SAN,TIM][(j+i)%4]]);for(const a of[-1,1])for(const e of[.2,.8])q.push([dt(tru(.12,.1,.18,12),-t*e,.09,a*R*.36),SOC]);for(let j=0;j<3;j++)q.push([dt(new T.CapsuleGeometry(.05,t*.45,4,8),-t/2,H*(.3+.07*j),R/2,1,[0,0,PI/2]),KEM]);add(gop(q))}
  else{const hb=H*.86,bq=[QUY,'#c9773c','#e2a055'][i%3],q=[[khoiX(R,hb+.05,t,.18,.12,14,18,8),bq]],w=[],sh=new T.Shape;sh.moveTo(-t/2,0);sh.lineTo(t/2,0);sh.lineTo(t*.26,H-hb);sh.lineTo(-t*.26,H-hb);const e=new T.ExtrudeGeometry(sh,{depth:R-.16,bevelEnabled:true,bevelSize:0,bevelThickness:.08,bevelSegments:3});e.translate(0,0,-(R-.16)/2);q.push([dt(e,-t/2,hb,0,1,[0,PI/2,0]),[SAN,'#7a55d8',NGHE][i%3]]);
    const kem=(L,f)=>{const n=Math.round(L/.42);for(let j=0;j<n;j++){const u=(j+.5)/n-.5,l=.22+.5*rnd(j*7+i*3);q.push([f(new T.CapsuleGeometry(L/n*.52,l,5,10),u*L,hb-l*.35),'#fff4e2'])}};kem(R,(g,a,y)=>dt(g,-.02,y,a,[.55,1,1]));kem(t,(g,a,y)=>dt(g,-t/2+a,y,R/2-.02,[1,1,.55]));kem(t,(g,a,y)=>dt(g,-t/2+a,y,-R/2+.02,[1,1,.55]));
    const o=(cot,L,f)=>{const hg=Math.max(3,Math.round(hb/1.75)),cw=L/cot;for(let r=1;r<hg;r++)for(let c=0;c<cot;c++){const y=hb*(r+.38)/hg-.25,a=(c+.5)*cw-L/2;q.push([f(hop(cw*.68,hb/hg*.66,.12,.12,.04,6,6,2),a,y,0),'#fff4e2']);w.push([f(hop(cw*.5,hb/hg*.48,.1,.09,.03,6,6,2),a,y,.035),rnd(i*31+r*7+c*3+L)>.25?'#ffd46a':'#ff9a5a'])}};o(Math.round(R/1.35),R*.92,(g,a,y,z)=>dt(g,z,y,a,1,[0,PI/2,0]));o(Math.max(1,Math.round(t/1.3)),t*.9,(g,a,y,z)=>dt(g,a-t/2,y,R/2+z));
    q.push([dt(hop(R*.3,hb*.17,.14,.2,.05,8,8,2),0,hb*.085+.04,0,1,[0,PI/2,0]),TIM],[dt(cau(.08,10,8),.09,hb*.09,R*.09),NGHE]);for(let j=0;j<3;j++)q.push([dt(cau(.2+.03*i/4,16,12),-t*.6,H-.05,(j-1)*R*.28),[NGHE,SAN,KEM][(j+i)%3]]);for(const a of[-1,1])for(let j=0;j<Math.round(hb/.62);j++)q.push([dt(cau(.13,10,8),-.03,.3+j*.62,a*(R/2-.06)),j%2?SAN:KEM]);
    add(gop(q));add(gop(w),sang).castShadow=false}
  the.add(g);d.g=g}
// ---------- Phố nền, lặp theo chu vi W
function nha(i){const l=[],w=[],h=5+rnd(i*3)*3.4,r=4.2+rnd(i+7)*1.4,c=[QUY,'#f7a08a','#9a7be8','#e8a955','#ff7d6a'][i%5],m=[SAN,NGHE,TIM,'#ff8f6b',OAI][i%5];l.push([dt(hop(r,h,3.4,.3,.16,8,8,4),0,h/2,0),c]);const s=new T.Shape;s.moveTo(-r/2-.35,0);s.lineTo(r/2+.35,0);s.quadraticCurveTo(r*.2,.5,0,2.4+rnd(i));s.quadraticCurveTo(-r*.2,.5,-r/2-.35,0);const e=new T.ExtrudeGeometry(s,{depth:3.8,bevelEnabled:true,bevelSize:.12,bevelThickness:.12,bevelSegments:3});e.translate(0,h,-1.9);l.push([e,m]);l.push([dt(cau(.42,16,12),0,h+2.7+rnd(i),0),KEM]);for(let j=0;j<8;j++)l.push([dt(new T.CapsuleGeometry(r/16+.05,.3+.5*rnd(i+j),4,10),(j-3.5)*r/7.6,h-.15,1.78,[1,1,.6]),KEM]);
  for(let y=0;y<Math.floor(h/2.1);y++)for(const a of[-1,1]){const f=[a*r*.24,1.5+y*2,1.7];l.push([dt(hop(1.25,1.35,.2,.3,.06,6,6,2),...f),KEM]);w.push([dt(hop(.95,1.05,.2,.22,.05,6,6,2),f[0],f[1],f[2]+.06),rnd(i*5+y*3+a)>.3?'#ffd46a':'#ff9a5a'])}return[gop(l),gop(w)]}
const keo=i=>{const c=[SAN,NGHE,'#8d6bf0','#ff8fa0'][i%4],l=[[dt(tru(.11,.13,4.4,12),0,2.2,0),KEM],[dt(tru(1.15,1.15,.42,40),0,5.2,0,1,[PI/2,0,0]),c]];for(let j=0;j<5;j++)for(const z of[-.2,.2])l.push([dt(new T.TorusGeometry(.16+j*.21,.055,8,30,PI*1.35),0,5.2,z,1,[0,0,j*1.3]),KEM]);return gop(l)};
const den=()=>[gop([[dt(tru(.1,.16,4.6,12),0,2.3,0),TIM],[dt(tru(.42,.5,.25,20),0,.12,0),TIM],[dt(tien([[.62,0],[.5,.28],[.2,.42],[0,.46]],24),0,5.18,0),SAN]]),gop([[dt(cau(.48,20,14),0,4.9,0),'#ffdf8a']])];
const bui=i=>gop([[tien([[1,0],[.98,.35],[.8,.95],[.45,1.28],[0,1.35]],28),['#ff7d6a',NGHE,'#8d6bf0'][i%3]]]);
function taoPho(){const n=24,dat=(q,m,ps,bo=true)=>{const I=new T.InstancedMesh(q,m,ps.length);I.castShadow=bo;I.receiveShadow=true;I.frustumCulled=false;the.add(I);HATS.push({I,ps})};
  const nhaP=[[],[],[],[],[]];for(let i=0;i<n;i++){const x=(i+.5)/n*W+(rnd(i)-.5)*1.2,q=x>PNUI-6&&x<PNUI+22;nhaP[i%5].push([x,q?-24.5:-17.5-rnd(i+3)*4,0,.78+.22*rnd(i+5)])}nhaP.forEach((p,i)=>{const[a,w]=nha(i);dat(a,mv,p);dat(w,sang,p,false)});
  const k=[[],[],[],[]],bu=[[],[],[]],dn=[];for(let i=0;i<30;i++){const x=(i+.3)/30*W;if(x>PNUI-7&&x<PNUI+22)continue;(i%3==1?dn:k[i%4]).push([x,-10.6-(i%2)*.9,rnd(i)*.5-.25,.92+rnd(i)*.25]);bu[i%3].push([x+1.9,-11.2-rnd(i),i,.6+rnd(i+2)*.6])}
  // bên kia đường: chỉ kẹo gôm thấp, không che máy quay
  for(let i=0;i<20;i++)bu[i%3].push([(i+.5)/20*W,7.5+rnd(i+40)*2,i,.35+rnd(i)*.4]);
  k.forEach((p,i)=>dat(keo(i),mv,p));bu.forEach((p,i)=>dat(bui(i),nhua('#fff',{vertexColors:true,roughness:.2}),p));const[a,w]=den();dat(a,mv,dn);dat(w,sang,dn,false)}
// ---------- Đất, trời
let US,UD;function taoTroi(){US={a:{value:new T.Vector2},toi:{value:0}};const s=new T.Mesh(new T.SphereGeometry(82,32,20),new T.ShaderMaterial({uniforms:US,side:T.BackSide,depthWrite:false,depthTest:false,vertexShader:'varying vec3 v;void main(){vec4 w=modelMatrix*vec4(position,1.);v=w.xyz-cameraPosition;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`varying vec3 v;uniform vec2 a;uniform float toi;
   vec3 s(float r,float g,float b){return pow(vec3(r,g,b)/255.,vec3(2.2));}
   void main(){vec3 d=normalize(v);float y=d.y;vec3 c=mix(s(255.,196.,92.),s(255.,140.,86.),smoothstep(-.01,.055,y));c=mix(c,s(244.,88.,96.),smoothstep(.04,.13,y));c=mix(c,s(142.,56.,134.),smoothstep(.12,.23,y));c=mix(c,s(66.,36.,122.),smoothstep(.2,.36,y));
   vec2 q=vec2(atan(d.x,-d.z),y)-a;float r=length(q);float an=atan(q.y,q.x);float R=.062;float g=exp(-max(r-R,0.)*11.);c+=s(255.,150.,70.)*g*.38;float sw=smoothstep(-.12,.12,sin(an*3.+r*95.));vec3 k=mix(s(255.,232.,150.),s(255.,186.,48.),sw);c=mix(c,k*1.12,smoothstep(R+.0012,R-.0012,r));gl_FragColor=vec4(mix(c,vec3(dot(c,vec3(.33)))*vec3(.75,.7,1.),toi)*(1.-toi*.55),1.);}`}));s.renderOrder=-10;s.frustumCulled=false;may.sc.add(s);
  xa=new T.Group;may.sc.add(xa);// dãy phố xa dạng bóng phẳng và mây kẹo bông
  [[78,'#f0745f',1.0,46],[66,'#c4507c',.8,40]].forEach(([r,c,k,n],l)=>{const q=[];for(let i=0;i<n;i++){const a=(i+rnd(i+l*50)*.5)/n*2*PI,h=(2.4+rnd(i*3+l)*5.5)*k,w=3+rnd(i+9)*3,kind=Math.floor(rnd(i*7+l)*4),x=Math.sin(a)*r,z=Math.cos(a)*r,L=[dt(new T.BoxGeometry(w,h+6,1),0,h/2-3,0)];if(kind==0)L.push(dt(new T.ConeGeometry(w*.62,2.6,4),0,h+1.3,0,1,[0,PI/4,0]));if(kind==1)L.push(dt(cau(w*.5,18,12),0,h,0));if(kind==2)L.push(dt(tru(.12,.12,4,6),0,h+1.5,0),dt(cau(1.1,16,10),0,h+3.6,0));if(kind==3)L.push(dt(tru(w*.16,w*.42,2.2,12),0,h+1,0),dt(cau(.4,10,8),0,h+2.4,0));for(const g of L){g.rotateY(a);g.translate(x,0,z);q.push([g,'#fff'])}}const m=new T.Mesh(gop(q),new T.MeshBasicMaterial({color:c,fog:false}));m.frustumCulled=false;xa.add(m)});
  const mm=new T.MeshStandardMaterial({color:'#ffc3b0',roughness:1,emissive:'#ff7a86',emissiveIntensity:.42,fog:false}),q=[];for(let i=0;i<22;i++){const a=(i+rnd(i)*.4)/22*2*PI,r=56+rnd(i+5)*8,y=11+rnd(i+20)*17,s=.9+rnd(i+30)*1.1;for(let j=0;j<6;j++){const e=(.55+rnd(i*7+j)*.75)*s,g=cau(1,16,12);g.scale(e*1.5,e*.8,e);g.translate((j-2.5)*1.15*s,rnd(i*3+j)*.5+(j==2||j==3?.5*s:0),0);g.rotateY(a);g.translate(Math.sin(a)*r,y,Math.cos(a)*r);q.push([g,'#fff'])}}const m=new T.Mesh(gop(q),mm);m.frustumCulled=false;xa.add(m);
  // mặt đường gạch kẹo, toạ độ theo thế giới nên lặp khít
  UD={ux:{value:0},ck:{value:W/60}};const dm=new T.MeshStandardMaterial({color:'#fff',roughness:.62});dm.onBeforeCompile=p=>{Object.assign(p.uniforms,UD);p.vertexShader='varying vec2 vQ;uniform float ux;\n'+p.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvQ=vec2(position.x+ux,position.z);');p.fragmentShader=`varying vec2 vQ;uniform float ck;float hs2(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}vec3 mr(float r,float g,float b){return pow(vec3(r,g,b)/255.,vec3(2.2));}\n`+p.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
    {float z=vQ.y;vec2 q=vec2(mod(vQ.x,ck*60.),z)/ck;vec2 id=floor(q),f=fract(q)-.5;float k=mod(id.x+id.y,2.);vec3 c=mix(mr(122.,84.,190.),mr(142.,102.,208.),k);vec2 e=abs(f);float g=length(max(e-.36,0.));c=mix(c,mr(84.,54.,150.),smoothstep(.085,.115,g));
    if(z>3.2){c=mr(74.,48.,128.);float m=fract(vQ.x/ck/2.);c=mix(c,mr(255.,190.,60.),step(abs(z-7.),.16)*step(m,.55));if(z>11.)c=mr(236.,116.,104.);}
    c=mix(c,mr(255.,236.,208.),step(abs(z-3.05),.17));if(z<-9.6)c=mr(240.,112.,98.);c=mix(c,mr(255.,236.,208.),step(abs(z+9.6),.14));
    vec2 sp=vec2(mod(vQ.x,ck*60.),z)*1.9;vec2 si=floor(sp),sf=fract(sp)-.5;float h=hs2(si+7.);if(h>.86){float an=h*90.;vec2 r=vec2(cos(an)*sf.x+sin(an)*sf.y,-sin(an)*sf.x+cos(an)*sf.y);r.x-=clamp(r.x,-.11,.11);vec3 sc=h>.95?mr(255.,186.,60.):h>.9?mr(255.,112.,96.):mr(255.,238.,214.);c=mix(c,sc,smoothstep(.055,.045,length(r))*.9);}
    diffuseColor.rgb=c;}`)};const g=new T.PlaneGeometry(330,240);g.rotateX(-PI/2);const dd=new T.Mesh(g,dm);dd.receiveShadow=true;dd.frustumCulled=false;the.add(dd);the.dat=dd}
// ---------- Nón của Bé Dê: nón vải vành cụp, không logo
function taoNon(mau,vien){const v=nhua('#fff',{vertexColors:true,roughness:.92,side:T.DoubleSide}),g=new T.Group,G=gop([[tien([[1.72,-.36],[1.75,-.33],[1.7,-.28],[1.18,.0],[1.12,.08],[1.02,.54],[.94,.67],[.78,.73],[0,.75]],72),mau],[tien([[0,.64],[.86,.6],[1.04,.02],[1.12,-.06],[1.69,-.37]],72),'#ff8a72'],[tien([[1.175,.03],[1.185,.05],[1.14,.27],[1.09,.28]],72),vien],...[1.3,1.42,1.54,1.65].map(r=>[dt(new T.TorusGeometry(r,.012,6,80),0,.02-(r-1.18)*.535+.012,0,1,[PI/2,0,0]),vien])]);g.add(bong(new T.Mesh(G,v)));return g}
// ---------- Bụi, kẹo văng
const SK=[];let KEO=[],BUI;const sk=(b,x,y,z,o)=>SK.push({b,x,y,z,...o});
function taoVang(){for(let i=1;i<nD;i++){const d=D[i],p=D[i-1],q=dinh(p,p.dam).reduce((m,v)=>v[0]>m[0]?v:m),l={gach:0,sua:1,tu:2,nha:3,nui:4}[d.k];sk(d.b,q[0],q[1],p.z+p.R*.3,{n:[2,6,11,24,34][l],v:[1.6,2.8,3.8,5.2,6.4][l],s:[.09,.13,.17,.25,.32][l],r:p.R*.45,m:[2,4,7,14,20][l],ms:[.16,.32,.5,.95,1.3][l],i});if(l>1)sk(d.b,p.x,.1,p.z+p.R*.2,{n:0,m:[0,0,6,12,14][l],ms:[0,0,.45,.85,1.1][l],v:3,r:p.R*.5,s:0,i:i+50})}
  sk(DA,XDAU,.6,-1.2,{n:5,v:2.2,s:.08,r:.2,m:5,ms:.2,i:99});sk(SAP,PNUI+HN,.2,NU.z,{n:120,v:9.5,s:.34,r:8,m:64,ms:1.7,i:120,sap:1});
  const add=(g,n)=>{const I=new T.InstancedMesh(g,nhua('#fff',{roughness:.3}),n);I.castShadow=true;I.receiveShadow=true;I.frustumCulled=false;I.setColorAt(0,C('#fff'));the.add(I);I.toiDa=n;return I};KEO=[add(cau(1,16,12),190),add(hop(1.8,1.8,1.5,.5,.3,6,6,6),190),add(new T.TorusGeometry(.8,.38,10,20),190)];BUI=add(cau(1,16,12),260);BUI.material=new T.MeshStandardMaterial({color:'#fff',roughness:1,emissive:'#ff9f8a',emissiveIntensity:.22})}
const roi=(y,v,g,t,san)=>{const e=.45;for(let i=0;i<4;i++){const T1=(v+Math.sqrt(Math.max(0,v*v+2*g*(y-san))))/g;if(t<T1)return y+v*t-g*t*t/2;t-=T1;v=(g*T1-v)*e;y=san}return san};
const m4=new T.Matrix4,qt=new T.Quaternion,eu=new T.Euler,p3=new T.Vector3,s3=new T.Vector3,MK=[SAN,NGHE,KEM,'#8d6bf0','#ff9d8a','#ffd46a','#ff7f8e'].map(C),MB=['#ffe9dc','#ffd3c4','#e2ccff'].map(C);
function datVang(b){const dem=[0,0,0];let nb=0;for(const n of[0,-1])for(const e of SK){const l=(b-n*N-e.b)*B;if(l<=0||l>(e.sap?9:6.5))continue;const X0=e.x+n*W;
    for(let j=0;j<e.n;j++){const a=rnd(e.i*17+j*3.1),c=rnd(e.i*5+j*7.7),h=rnd(e.i*11+j*1.9),k=j%3,I=KEO[k];if(dem[k]>=I.toiDa)continue;let vx,vz,vy,z=e.z+(c-.5)*2*e.r;if(e.sap){vx=e.v*(.15+a*1.05);vz=(h-.5)*7;vy=9+c*11}else{vx=e.v*(a*1.3-.25);vz=e.v*(h*1.1-.15);vy=e.v*(.7+c*1.3)}
      const dr=(1-Math.exp(-l*1.1))/1.1,s=e.s*(.6+a*.8)*(1-em((l-(e.sap?7:4.5))/1.6))*em(l*9);if(s<.004)continue;const y=roi(e.y,vy,19,l,s*(k==2?.4:.8)),q=Math.exp(-l*.7);eu.set((1-q)*9*(a-.3),j+(1-q)*7,(1-q)*8*(c-.4));if(k==2&&y<s)eu.x=PI/2;p3.set(X0+vx*dr,y,z+vz*dr);I.setMatrixAt(dem[k],m4.compose(p3,qt.setFromEuler(eu),s3.setScalar(s)));I.setColorAt(dem[k]++,MK[(j+e.i)%7])}
    if(l<2.2)for(let j=0;j<e.m;j++){if(nb>=259)break;const a=rnd(e.i*13+j*2.3),c=rnd(e.i*3+j*5.1),h=rnd(e.i*7+j*9.1),u=l/(.55+.75*a+(e.sap?.5:0));if(u>=1)continue;const s=e.ms*(.5+h*.7)*ra(u*3.2)*(1-em((u-.25)/.75)),dr=(1-Math.exp(-l*3.2))/3.2;if(s<.004)continue;if(e.sap)p3.set(X0+(a*1.6-.5)*9*dr+.3,s*.5+h*h*17*dr,e.z+(j/e.m-.5)*19+(c-.5)*6*dr);else p3.set(X0+(a*2-.7)*e.v*1.3*dr,Math.max(s*.35,e.y+(h*1.2-.25)*e.v*dr),e.z+(c*2-1)*e.r+(c-.3)*e.v*dr);BUI.setMatrixAt(nb,m4.compose(p3,qt.identity(),s3.set(s,s*.86,s)));BUI.setColorAt(nb++,MB[j%3])}}
  KEO.forEach((I,k)=>{I.count=dem[k];I.instanceMatrix.needsUpdate=I.instanceColor.needsUpdate=true});BUI.count=nb;BUI.instanceMatrix.needsUpdate=BUI.instanceColor.needsUpdate=true}
// ---------- Ba bé dê con chấm điểm; bảng thứ ba cầm ngược
const TCON=[65,66,67],XC=TCON.map((b,i)=>X(65.3)+(i-1)*2.6);let ghe;
function taoCon(){const KM=['#ffe3ea','#e6f3ff','#fff3c9'],NM=['#ff9db3','#8fb6e8','#f0b63c'],DO=[{ao:'#ffffff',in:'#ff4f86',quan:'#2b2733',vet:'#ff4f86'},{ao:'#ff5a3c',in:'#ffffff',quan:'#e9dcc3',vet:'#2a62ff'},{ao:'#7a4dff',in:'#ffe14a',quan:'#3f6fc4',vet:'#7a4dff'}];
  CON=[0,1,2].map(i=>{const d=deBong({kem:KM[i],nau:NM[i],do:DO[i]});d.root.scale.setScalar(.56);the.add(d.root);const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#fff6e6';x.fillRect(0,0,256,256);x.fillStyle=[SAN,TIM,'#e08a00'][i];x.textAlign='center';x.font='400 138px Dela';x.fillText('10',128,176);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const b=new T.Group,q=new T.Group,m=bong(new T.Mesh(hop(2.5,2.1,.2,.5,.08,10,10,4),nhua('#fff6e6'))),p=new T.Mesh(new T.PlaneGeometry(1.9,1.9),new T.MeshStandardMaterial({map:tx,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2}));p.position.z=.105;const g=bong(new T.Mesh(tru(.1,.1,1.9,10),nhua(QUY)));g.position.y=-1.7;q.add(m,p);b.add(q,g);d.root.add(b);return{d,b,q}});
  ghe=bong(new T.Mesh(gop([[dt(hop(8.6,.7,2.2,.2,.12,14,4,8),0,.35,0),QUY],[dt(hop(8.4,.2,2.1,.1,.06,14,3,8),0,.36,.03,[1,1,1.02]),KEM]]),mv));the.add(ghe)}
function datCon(b,n){const bl=b-n*N,x0=n*W,hien=Math.abs(X(65.3)+x0-X(b))<24;ghe.visible=hien;CON.forEach(c=>c.d.root.visible=hien);if(!hien)return;ghe.position.set(XC[1]+x0,0,-4.6);
  CON.forEach(({d,b:bg,q},i)=>{const s=Math.sin(PI*b+i),n2=Math.cos(2*PI*(b-.15)),g=lx((bl-TCON[i])*B,2.4,.4),lat=i==2?1-lx((bl-TCON[2]-2)*B,2.4,.42):0,nh=Math.max(0,-n2)*.35*g,lo=i==2&&lat>.5&&g>.5;
   d.dat({sq:-.05*n2,nang:0,vai:.2*n2,trx:0,trz:.09*s,drx:.08+.08*n2-.1*g,dry:0,drz:-.12*s,tai:.25*n2,taiy:0,rau:.2*n2,rauz:.2*s,duoi:0,duoiz:.4*s,nhayl:0,nhayr:0,vui:g>.5&&!lo?1:0,ha:g>.4&&!lo?.8:0,kinh:0,mayl:lo?1:.3,mayr:lo?1:.3,nghieng:lo?.8:0,nhinx:lo?.8:0,nhiny:lo?1:0,tl:[1.15,1.3+.2*n2,.5],tr:[mix(1.1,.75,g),mix(1.2,3.0,g),mix(.3,1.0,g)],cl:[.46,0,.1,0],cr:[.46,0,.1,0],gio:[0,-.3,0]});
   d.root.position.set(XC[i]+x0,.7+nh,-4.5);d.root.rotation.set(0,.25-.12*i,0);bg.scale.setScalar(Math.max(.001,g));bg.position.set(.62,mix(1.6,5.9,g),mix(.8,1.25,g));bg.rotation.set(0,-.15,.08*s);q.rotation.z=lat*PI})}
// ---------- Chữ
const so=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const chu=b=>{if(b<DA||b>=64)return null;if(b>=SAP)return['+1.000.000',SAP,'#ffe14a'];if(b>=CHAM+.05)return b<53.6?['-1',CHAM+.05,'#ff5a4e']:null;if(b>=46.4)return null;let i=0;while(i+1<nD&&D[i+1].b<=b)i++;const v=i<14?(i+1)*10:i<20?(i-13)*200+140:i<24?(i-19)*2000+1340:(i-23)*20000+9340;return['+'+so(i<nD-1?v:99999),D[i].b,'#fff']};
function veLop(t){const x=may.lop,b=nhip(t);x.clearRect(0,0,1080,1920);const c=chu(b);if(!c)return;const[s,L,m]=c,e=(b-L)*B,k=b>=63.5?1-em((b-63.5)/.5):m=='#ff5a4e'?1-em((b-53.2)/.4):b>=45.9&&b<46.4?1-em((b-45.9)/.5):1,z=(1+(L==SAP?.35:.18)*Math.exp(-e*10)*Math.cos(e*20))*k*(b<DA+1?lx((b-DA)*B,3,.5):1);if(z<.01)return;x.save();x.translate(540,280);x.scale(z,z);x.textAlign='center';x.lineJoin='round';x.font='400 '+(s.length>8?116:s.length>5?136:150)+'px Dela';x.lineWidth=28;x.strokeStyle='rgba(38,20,74,.95)';x.strokeText(s,0,48);x.fillStyle=m;x.fillText(s,0,48);x.font='400 48px Dela';x.lineWidth=18;x.strokeText('AURA',0,-92);x.fillStyle='#ffc94a';x.fillText('AURA',0,-92);x.restore()}
// ---------- Kiểm xuyên vật: chỗ lún sâu nhất trong cả phim
function kiemXuyen(){let m=0,o=null,k=0,kk=null,mm=0,om=null,tr=null;for(let b=0;b<=N+4;b+=.02){const a=goc(b),P=D.map((d,i)=>dinh(d,a[i]));if(tr)a.forEach((v,i)=>{const e=Math.abs(v-tr[i]);if(e>mm){mm=e;om=[+b.toFixed(2),i]}});tr=a;for(let i=0;i<nD;i++)for(const j of[i+1,i+2,i+3])if(j<nD){const h=-ho(P[i],P[j]);if(h>m){m=h;o=[+b.toFixed(2),i,j]}}
  const x=X(b),z=Z(b),c=b>=CHAM-.1&&b<DI?4.6:4.9,G=[[x+1.1,0],[x+1.1,c],[x-1.1,c],[x-1.1,0]];for(let i=0;i<nD;i++)if(z-1.2<D[i].z+D[i].R/2){const h=-ho(P[i],G);if(h>k){k=h;kk=[+b.toFixed(2),i]}}}return{domino:m,o,de:k,kk,khe:window.khe,nhay:mm,om}}
window.ready=(async()=>{may=san(window.NHO?{w:540,h:960}:{w:1080,h:1920});await taiPhong('phong/dela.ttf','Dela');const sc=may.sc;sc.children.filter(o=>o.isMesh).forEach(o=>sc.remove(o));the=new T.Group;the.matrixAutoUpdate=false;sc.add(the);
  const L=sc.children.filter(o=>o.isDirectionalLight),hm=sc.children.find(o=>o.isHemisphereLight),[chinh,troi,vienS]=L;chinh.color.set('#ffd9a8');chinh.intensity=2.35;troi.color.set('#cbb8ff');troi.intensity=1.0;vienS.color.set('#ff9a4a');vienS.intensity=1.7;hm.color.set('#ffd2c4');hm.groundColor.set('#a070c8');hm.intensity=1.0;chinh.shadow.mapSize.set(2048,2048);
  const gd=new T.Group;gd.matrixAutoUpdate=false;sc.add(gd);gd.add(chinh,chinh.target);DENV={chinh,troi,vien:vienS,hm,gd};for(const l of[chinh,troi]){Object.assign(l.shadow.camera,{left:-15,right:15,top:15,bottom:-15,near:-45,far:100});l.shadow.camera.updateProjectionMatrix()}sc.fog=new T.Fog('#ffab63',40,115);
  mv=nhua('#fff',{vertexColors:true,roughness:.42});sang=new T.MeshStandardMaterial({vertexColors:true,color:'#fff',roughness:.4,emissive:'#ffb347',emissiveIntensity:.75});
  taoTua();taoKenh();taoTroi();D.forEach(d=>vien(d));taoPho();taoVang();taoCon();
  de=deBong({kem:'#fff1dc',nau:'#d98a4b',do:{ao:'#1b1722',in:'#ffd23a',quan:'#6f9fe6'}});the.add(de.root);const ch=de.dau.children.find(o=>o.isMesh&&Math.abs(o.position.y-1.1)<1e-6&&Math.abs(o.position.z-.42)<1e-6);if(ch)ch.visible=false;NON=taoNon('#3d2a8c','#ffb21e');de.dau.add(NON);
  Object.defineProperty(window,'suKien',{get:()=>({B,dai:DAI,NUI,CHAM,CHINH,DI,SAP,DA,day:D.map(d=>({b:d.b,k:d.k,H:d.H})),buoc:[...new Set([...BUOC[0],...BUOC[1]].map(a=>a.d).filter(b=>b>=0&&b<N))].sort((a,b)=>a-b),con:TCON,kiem:kiemXuyen()})});seek(0,2)})();
const base=new T.Vector3(-13,17,19).normalize(),huong=new T.Vector3,mA=new T.Matrix4,mB=new T.Matrix4;
function dat(t){t=vong(t);lechLong();const b=t/B,X0=X(b),Z0=Z(b),o=CM.o(t),d=CM.d(t),e=CM.e(t),g=CM.g(t),s=27/d,co=Math.cos(o),si=Math.sin(o);
  let r=0;for(const[c,m]of[[32,.03],[36,.05],[40,.07],[NUI,.24],[SAP,.42]]){const q=(b-c)*B;if(q>0&&q<.9)r+=m*Math.exp(-q*7)*Math.sin(q*52)}
  const px=X0-co*g,pz=Z0+si*g,py=CM.y(t)+r*.8/s;
  the.matrix.makeTranslation(0,4,0).multiply(mA.makeScale(s,s,s)).multiply(mB.makeRotationY(-o)).multiply(mA.makeTranslation(-px,-py,-pz));the.matrixWorldNeedsUpdate=true;
  the.dat.position.set(X0,0,0);UD.ux.value=X0;xa.rotation.y=-o;const cy=4+27*Math.sin(e);xa.position.set(0,cy-2.2,0);US.a.value.set(-.035+.11*(o-1.0),.075);
  may.sc.fog.near=27+10*s;may.sc.fog.far=Math.min(118,27+120*s);
  // đèn: hướng nắng so với khung hình; lúc núi đổ thì nắng ở sau lưng núi
  const A=CM.la(t),E=CM.le(t);huong.set(Math.sin(A)*Math.cos(E),Math.sin(E),Math.cos(A)*Math.cos(E));DENV.gd.matrix.makeTranslation(0,4,0).multiply(mA.makeRotationFromQuaternion(qt.setFromUnitVectors(base,huong))).multiply(mB.makeTranslation(0,-4,0));DENV.gd.matrixWorldNeedsUpdate=true;
  const im=mem(b,45.6,47.5)*(1-mem(b,55.6,57)),sz=mix(d>32?17:14,20,mem(b,41,44)*(1-mem(b,57,60))),c=DENV.chinh.shadow.camera;if(c.right!=sz){Object.assign(c,{left:-sz,right:sz,top:sz,bottom:-sz});c.updateProjectionMatrix()}DENV.vien.intensity=mix(1.7,.35,im);DENV.hm.intensity=mix(1.0,.72,im);may.sc.environmentIntensity=mix(.34,.24,im);US.toi.value=.5*im;
  // domino: mỗi viên hiện ở bản gần nhất của vòng lặp
  const kho={};for(const v of D){const n=Math.floor((X0+W*.42-v.x)/W),a=(kho[n]||(kho[n]=goc(b-n*N)))[v.i],x=v.x+n*W;v.g.visible=x-X0>-W*.55&&x-X0<46;v.g.position.set(x,0,v.z);v.g.rotation.z=-a}
  for(const{I,ps}of HATS){ps.forEach(([x,z,ry,sc],i)=>{const n=Math.floor((X0+W*.42-x)/W);let q=0;for(const[c,m]of[[24,.02],[28,.03],[32,.035],[36,.04],[40,.05],[NUI,.07],[SAP,.12]]){const u=(b-c)*B-.03-Math.abs(i%5)*.01;if(u>0&&u<2)q+=m*Math.exp(-u*3)*Math.sin(u*17)}const gan=z>-12&&z<0;I.setMatrixAt(i,m4.compose(p3.set(x+n*W,0,z),qt.setFromEuler(eu.set(0,ry,-q*(gan?1:.12)-(gan?.02*Math.sin(PI*b+i):0))),s3.setScalar(sc)))});I.instanceMatrix.needsUpdate=true}
  datVang(b);datCon(b,b<33?-1:0);
  const P=pose(t,o);de.dat(P.p);de.root.position.set(X0,P.y,Z0);de.root.rotation.set(0,P.ry,0);const non=P.non;NON.position.set(non[1]*-.35,1.0+Math.max(-.02,non[2]*.35),-.02);NON.rotation.set(-.24+non[0],0,non[1]);
  return{nhin:[0,4+r*.5,0],vi:[0,cy,27*Math.cos(e)],khau:.12,lan:Math.sin(t/DAI*2*PI*5)*.012+r*.03,toi:.32*im}}
window.soPhu=t=>{const b=nhip(t);return b>SAP-.6&&b<58.5||b>72.4&&b<75||b>.5&&b<1.4?11:9};
window.seek=(t,n=8,so=0)=>{veLop(t);may.chup(t,n,dat,.6/60,so)};
