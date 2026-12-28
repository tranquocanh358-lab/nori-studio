// Tập 5 "Báo thức xin nghỉ", bản siêu chuyển động: 120 nhịp/phút, 80 nhịp = 40 giây (2400 khung), một cú máy, khung cuối rơi thẳng vào khung đầu.
// Bé Dê muốn tắt báo thức mà nó né: tát ba kiểu, tự tát đầu, ném gối, đập chuột chũi, kẹt trần. Đồng hồ phất vải đỏ, giường hóa bò tót rượt nó quanh cả phòng (màn lớn).
// Bé Dê dậy hẳn thì đồng hồ ngáp hút cả phòng rồi chui chăn ngủ. Vặn ngược 8:00 về 6:00, Bé Dê làm báo thức "BEEE" và bị tắt ngay phát đầu. Nệm hất đồng hồ nảy khắp phòng, đáp đúng tủ là réo = khung 0.
import {T,cl,mix,em,ra,rnd,lx,kenh,san,nhua,bong,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';
import {PI,V2,V,GX,GZ,MAT,NW,TUY,TUX,TUZ,TRAN,TUONG,BEN,TRUOC,DX,may,the,GI,CH,CHG,NE,NEG,TRANL,TRANK,DIA,LO,CS_,TROI,LVM,LV,TU_,DO_,DEN,BAN,datMay,ve,them,taoDH,taoGoi,taoLV,phong,taoDo,taoGiuong,taoTu,taoDia,vach,datRem,taoNo,chuNo,datNo} from './baothuc-do.js';
const B=.5,N=80,DAI=N*B;
const vong=t=>((t%DAI)+DAI)%DAI,nh=(b,x,y)=>b>=x&&b<y,cg=(b,a,c,v=.3,r=.3)=>em((b-a)/v)*(1-em((b-c+r)/r));   // cg: lên ở a, xuống hết ở c
// ---------- Mốc (nhịp)
const TAT=[1,2.25,3.5],LENDAU=5,TUTAT=6,FOOT=6.8,NEM=7.6,KINH=8.2,LAN=8.7,DUNGD=9;
const DAP=[[9.75,-1.1,.9],[10.5,1.2,.5],[11.25,-.2,1.5],[12,1.3,1.4],[12.5,-1.2,.5],[13,.9,1.1],[13.25,-.6,.6],[13.5,1.1,.4],[13.75,-1.2,1.3],[14,.2,.8],[14.25,1.3,1.3],[14.5,-.9,.5],[14.75,.6,1.4]],NEN=16;
const LENTRAN=17.5,NHUN=[18.2],KET=20,DI=[20.3,20.9],HET=[21.1,23.2],THOI=21.6,ROI=23.2,BICH=25,VAI=25.7,DUA=28,BAY=36.5,HAT=40,DAPD=42;
const MAT_=44,NGAP=46.2,CHUI=49.2,NHIN=50,DIB=[50.4,52],CHOC=52.6,TUA=[53.3,56.5],YT=57,LENTU=58.5,HIT=58.9,BE=[60,65],TAY=63.6,IM=65.1,TACH=66,DO=67.1,NGA=69,NGOI=71,VETU=79.35,RENG=79.35;
const e0=(b,c)=>(b-c)*B,dl=(b,c,f=6,k=22)=>b<c?0:Math.exp(-e0(b,c)*f)*Math.sin(e0(b,c)*k);
const bac=(P,b)=>{let v=P[0][1];for(const[a,x]of P)if(b>=a)v=x;return v},kf=(P,b)=>{if(b<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(b<P[i][0])return mix(P[i-1][1],P[i][1],em((b-P[i-1][0])/(P[i][0]-P[i-1][0])));return P[P.length-1][1]};
function KV(ds){const P={};for(const k in ds){const s=ds[k],p=typeof s.p=='function'?s.p:b=>bac(s.p,b);P[k]={f:s.f||3,z:s.z??.5,p:t=>p(vong(t-8)/B),da:(s.da||[]).flatMap(([a,v])=>[[a*B+8-DAI,v],[a*B+8,v]]).filter(a=>a[0]>=0).sort((x,y)=>x[0]-y[0])}}const o=kenh(DAI+8.1,P),r={};for(const k in o)r[k]=b=>o[k](vong(b*B)+8);return r}
// ---------- Giờ co giãn: đứng hình vài khung lúc va rồi bung; chậm lại lúc sắp trúng rồi vọt. Ở đúng mốc va thì giờ phim = giờ nhạc
const DUNG=[...TAT.map(c=>[c,.11]),[TUTAT,.2],[KINH,.12],...DAP.filter((d,i)=>i<6).map(d=>[d[0],.1]),[NEN,.24],[KET,.24],[BICH,.2],[HAT,.2],[TACH,.26],[NGA,.2],[71.5,.08],[73,.08],[74.5,.08],[76,.08],[77.5,.08]];
const CHAM=[[1.45,2.25,.2],[15.2,16,.2],[36.9,39.4,.62],[63.7,64.9,.25]];
const gio=b=>{let o=0;for(const[h,H]of DUNG){if(b>=h&&b<h+H)o+=(b-h)*.93;else if(b>=h+H&&b<h+H+.5)o+=.93*H*(1-em((b-h-H)/.5))}for(const[a,c,A]of CHAM)if(b>a&&b<c)o+=A*Math.sin(PI*(b-a)/(c-a))**2;return b-o};
// ---------- Giờ trên màn hình
const GIO=[[0,360],[1,365],[2.25,370],[3.5,375],[TUTAT,380],[KINH,385],...DAP.map((d,i)=>[d[0],388+i*2]),[NEN,420],[NHUN[0],425],[KET,430],[THOI,435],[BICH,440],...[...Array(17).keys()].map(i=>[DUA+i*.5,442+Math.round(i*30/16)]),[38,475],[HAT,480]];
const tua=b=>b<TUA[0]?0:b>=TUA[1]?1:em((b-TUA[0])/(TUA[1]-TUA[0])),phut=b=>b<TUA[0]?bac(GIO,b):Math.round(mix(480,360,tua(b))/5)*5,phutM=b=>b<TUA[0]?kf([[0,360],[NEN,420],[DUA,442],[HAT,480]],b):mix(480,360,tua(b));
const bd=b=>b<TUA[0]?b:mix(TUA[0],NEN-1,tua(b));
const hutG=b=>nh(b,NGAP,TUA[1])?em((b-NGAP-.2)/.35)*(1-em((b-CHUI+1.3)/.4)):0;                          // sức hút của cú ngáp
// ---------- Đường đua: khung tọa độ theo quãng s, có đoạn leo tường
const DP=[[-.9,-.2],[-.9,5.5],[2.3,11.2],[5.6,12.1],[8.9,10.4],[9.6,6.5],[8.6,2.9],[4.5,2.6],[-.5,3.5],[-5.5,3.4],[-9.2,5.6],[-9,9.6],[-5,12],[-1.7,11.7],[-.9,8.3]],nD=DP.length;
const cr=(t,j)=>{const i=Math.min(nD-2,Math.max(0,Math.floor(t))),u=t-i,p=k=>{k<0&&(k=0);return DP[Math.min(nD-1,k)][j]},a=p(i-1),b=p(i),c=p(i+1),d=p(i+2);return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u*u*u)};
const LUT=[0];for(let i=1;i<=560;i++){const a=(i-1)/560*(nD-1),b=i/560*(nD-1);LUT.push(LUT[i-1]+Math.hypot(cr(b,0)-cr(a,0),cr(b,1)-cr(a,1)))}const SD=LUT[560];
const ts=s=>{s=cl(s,0,SD-.001);let a=0,b=560;while(b-a>1){const m=(a+b)>>1;LUT[m]<=s?a=m:b=m}return(a+(s-LUT[a])/(LUT[b]-LUT[a]))/560*(nD-1)};
const leo=t=>[cg(t,4.1,6.7,.8,.8),cg(t,9.3,11.7,.8,.8)];
function kd(s,o={}){const q=ts(s),t=o.t=o.t||V(),u=o.u=o.u||V(),r=o.r=o.r||V(),p=o.p=o.p||V(),h=.02,[w1,w2]=leo(q),w=w1||w2,S=w1?1:-1;p.set(mix(cr(q,0),S*(BEN-.25),w),4.9*w,cr(q,1));t.set((cr(q+h,0)-cr(q-h,0))*(1-w),0,cr(q+h,1)-cr(q-h,1)).normalize();
  if(s<0)p.z+=s;if(s>SD)p.addScaledVector(t,s-SD);const a=w*1.45;u.set(-S*Math.sin(a),Math.cos(a),0);u.addScaledVector(t,-u.dot(t)).normalize();r.crossVectors(u,t);o.w=w;o.q=q;return o}
const sD=b=>SD*Math.pow(cl((b-DUA)/(BAY-DUA)),1.18),K0={},K1={},K2={};
// ---------- Giường
const manh=b=>kf([[BICH,0],[26,.35],[DUA,.5],[DUA+.4,1],[BAY-.2,1],[BAY+.4,.35],[HAT,0]],b),MB=new T.Matrix4,ga=b=>1-cg(kd(sD(b),K2).q,2.1,4.3,.4,.5);
const PE=[-.9,8.3],azB=b=>PI*(1-em((b-BAY-.1)/2.1));   // cú nhảy: giường và máy quay cùng xoay nửa vòng, cả phòng quay quanh
function giuong(b,o=GI){const E=EU,q=QC,p=PC;let y=0,rx=0,rz=0;
  if(nh(b,DUA,BAY)){const k=kd(sD(b),K0),n=Math.floor(b*2),f=(b*2)%1,g=ga(b);MB.makeBasis(k.r,k.u,k.t);q.setFromRotationMatrix(MB);p.copy(k.p).addScaledVector(k.u,g*(.75*4*f*(1-f)));const a=kd(sD(b)+1.4,K1);const re=cl(a.t.dot(k.r)*1.1,-.35,.35);E.set(-.20*g*Math.cos(V2*f)+(b<DUA+.8?-.34*(1-em((b-DUA)/.8)):0),0,-re*.55+.05*(n%2?1:-1)*Math.sin(PI*f)*g);q.multiply(QD.setFromEuler(E))}
  else if(nh(b,BAY,HAT)){const u=(b-BAY)/(HAT-BAY),e=em(u)*.35+u*.65;p.set(mix(PE[0],GX,u),4*3.7*u*(1-u),mix(PE[1],GZ,u));E.set(.34*Math.sin(PI*Math.min(1,u*1.15))-.1*Math.sin(V2*u),azB(b),.3*Math.sin(V2*u),'YXZ');q.setFromEuler(E);E.order='XYZ'}
  else{if(nh(b,BICH,DUA)){const c=cl((b-BICH-.6)*2);rz=.035*Math.sin(b*V2*4)*c;rx=-.05*c*Math.abs(Math.sin(b*PI*2))-.34*em((b-DUA+.55)/.5)}
    if(nh(b,HAT,HAT+2)){const u=(b-HAT)/1.6;rx=u<.25?.72*em(u/.25):.72*(1-Math.pow(cl((u-.25)/.75),2));y=u<.25?.5*em(u/.25):.5*(1-Math.pow(cl((u-.25)/.75),2))}if(b>=HAT+1.6)y+=.16*Math.abs(dl(b,HAT+1.6,5,13));
    for(const[c,A]of[[NEN,.5],[BICH,.8],[NGA,.6]])y+=A*Math.abs(dl(b,c,5,14));y+=3.5*Math.abs(Math.sin(rx))+2.1*Math.abs(Math.sin(rz));p.set(GX,y,GZ);q.setFromEuler(E.set(rx,0,rz))}
  if(o){o.position.copy(p);o.quaternion.copy(q);o.updateMatrixWorld()}return{p,q}}
// ---------- Mặt nệm, chăn
const SONG=[[TUTAT,.4,-2,.14],...DAP.map(d=>[d[0],d[1],d[2],.26]),[DUNGD,.35,-1.7,.3],[NEN,.3,-.4,.85],[NHUN[0],.3,-.4,.9],[BICH,.3,-.4,1.0],[DUA,.2,-.4,.4],[HAT,.2,-3,.5],[CHUI,.4,-2.4,.3],[NGA,.6,-1.9,1.1],[NGOI,.35,-2,.5],[72.8,.35,-1.2,.45]];
const DUNGO=[[8.9,NEN-1,-1.75,.32],[NEN,NHUN[0]+.1,-.4,.9],[BICH,HAT-3.4,-.4,.6],[NGA,NGA+.4,-1.8,.9]];
function nem(x,z,b){let y=0;for(const[c,sx,sz,A]of SONG){const e=e0(b,c);if(e<=0||e>1.6)continue;const r=Math.hypot(x-sx,z-sz);y+=A*em(e/.075)*(-Math.exp(-r*r*.55)*Math.exp(-e*5)*Math.cos(e*17)*1.1+.5*Math.exp(-e*3.2)*Math.sin(Math.min(0,r*2.3-e*13))*Math.exp(-r*.32)*cl(e*8))}
  for(const[a,c,sz,A]of DUNGO)if(b>a-.1&&b<c+.3){const k=em((b-a+.1)/.2)*(1-em((b-c)/.3)),r=Math.hypot(x-.35,(z-sz)*.9);y-=A*k*Math.exp(-r*r*.8)*.55}return y}
const NHO=[[LAN,9.2,1.4,2.0],[9.2,9.75,-1.1,.9]];DAP.forEach((d,i)=>i&&NHO.push([DAP[i-1][0]+(d[0]-DAP[i-1][0]>.3?.1:.04),d[0],d[1],d[2]]));NHO.push([14.85,NEN,1.15,1.0]);
function cuc(b){for(let i=0;i<NHO.length;i++){const[a,c,x,z]=NHO[i],p=NHO[i-1];if(b>=a&&b<c){const u=(b-a)*B,n=i==0;return{x:n?mix(1.9,x,em((b-a)/.45)):x,z:n?mix(2.9,z,em((b-a)/.45)):z,h:n?.9:lx(u,c-a<.3?7:4.2,.38)*(i==NHO.length-1?1.15:1),r:i==NHO.length-1?1.2:.35}}if(p&&b>=p[1]&&b<a)return{x:p[2],z:p[3],h:.12,r:0}}return null}
const VAO=70.4,lapV=b=>b<20?1-em((b-8.55)/.4):lx((b-VAO)*B,2.6,.5),keo=b=>nh(b,CHUI,NGA)?em((b-CHUI-.05)/.6):b<NGA?0:1-em((b-NGA)/.7),CS={x:.55,z:-2.45};
function chan(s,k,b,o){const f=1.98,r=.36,q=Math.abs(s),sg=Math.sign(s)||1,z0=mix(-1.05,-1.75,keo(b)),z=mix(z0,3.2,k);let x,y,nx=0,ny=1;
  if(q<f){x=s;y=0}else if(q<f+r*PI/2){const a=(q-f)/r;x=sg*(f+r*Math.sin(a));y=-r*(1-Math.cos(a));nx=sg*Math.sin(a);ny=Math.cos(a)}else{const d=q-f-r*PI/2;x=sg*(f+r+.1*d+.05*Math.sin(z*3.1+sg)*d);y=-r-d;nx=sg;ny=.1}
  const tr=1-em((q-1.55)/.75),pu=Math.pow(Math.abs(Math.sin(PI*(s/.93+.5))*Math.sin(PI*(z-3.2)/.93)),.42),mep=em(k/.045);let h=nem(x,z,b)*(q<f+r?1:.5);
  const L=lapV(b);if(L>.001)h+=(L*1.16)*tr*Math.exp(-Math.pow((x-.35)/1.18,4))*(1-em((z+.1)/1.7))+(L*.2)*tr*Math.exp(-Math.pow((x-.35)/1.4,2))*(1-em((z-1)/2));
  const G=nh(b,BICH,HAT+1)?manh(b):0;if(G>0){h+=G*tr*.34*Math.sin(z*2.6-b*V2*2)*cl((z+1)/2);if(q>f)x+=sg*G*(q-f)*(.35+.3*Math.sin(z*3-b*V2*2.5)),y+=G*(q-f)*.5}
  const K=keo(b);if(K>.001)h+=K*.95*tr*Math.exp(-Math.pow((x-CS.x)/.95,4))*(1-em((z+1.35)/1.15));
  const c=cuc(b);if(c){const dx=x-c.x-.05*c.r*Math.sin(b*V2*9),dz=z-c.z,R=Math.hypot(dx,dz*1.15);h+=c.h*(1.15*(1-em((R-.5)/.7))+.46*Math.exp(-(((dx-.46)/.27)**2)-((dz/.33)**2))+.46*Math.exp(-(((dx+.46)/.27)**2)-((dz/.33)**2)))}
  h*=1-em((z-2.45)/.65)*.92;const d=.03+.15*pu*mep;o.set(x+nx*d,MAT+.06+y+h+ny*d-(1-mep)*.16,z);o.pu=pu;return o}
let DE,DH,GOI=[],HOI=[],VACH=[],VAID,CHUB=[];
const M4=new T.Matrix4,QA=new T.Quaternion,QB=new T.Quaternion,QC=new T.Quaternion,QD=new T.Quaternion,QE=new T.Quaternion,EU=new T.Euler,P1=V(),P2=V(),P3=V(),PC=V(),YY=V(0,1,0);
const C1=new T.Color('#ffd23f'),C2=new T.Color('#eda818'),C3=new T.Color('#fff0c9'),CC=new T.Color;
function datGiuong(b){giuong(b);const chay=manh(b);GI.chan.forEach(c=>{const cao=nh(b,VAI+.3,DUA-.5)&&c.z_>0&&c.x_>0?-.9*Math.max(0,Math.sin((b-VAI-.3)*V2*1.5)):0;c.rotation.set(chay*.95*Math.sin(b*V2*2+(c.z_>0?0:2.4)+c.x_*.5)+cao,0,0)});
  let p=NEG.attributes.position,i=0;for(let j=0;j<=40;j++)for(let k=0;k<=34;k++,i++){const s=(k/34-.5)*5.2,q=Math.abs(s),z=mix(-3.55,3.2,j/40),x=Math.sign(s)*Math.min(q,2.12),y=MAT-Math.max(0,q-2.12)*2;p.setXYZ(i,x,y+(q<2.2?Math.min(nem(x,z,b),1.2):0),z)}p.needsUpdate=true;NEG.computeVertexNormals();
  p=CHG.attributes.position;const c=CHG.attributes.color;i=0;for(let j=0;j<=62;j++)for(let k=0;k<=78;k++,i++){chan((k/78-.5)*6.3,j/62,b,P1);p.setXYZ(i,P1.x,P1.y,P1.z);const v=j/62;CC.copy(C2).lerp(C1,.25+.75*P1.pu);if(v<.10)CC.lerp(C3,.9);c.setXYZ(i,CC.r,CC.g,CC.b)}p.needsUpdate=c.needsUpdate=true;CHG.computeVertexNormals()}
// ---------- Kênh lò xo của diễn viên (đích theo nhịp)
const gale=b=>nh(b,THOI,ROI)?em((b-THOI)/.18)*(1-em((b-ROI+.2)/.18)):0,reo=b=>nh(b,BE[0],IM+.05)?em((b-BE[0])/.08)*(1-em((b-IM+.12)/.16)):0,dua=b=>cg(b,DUA-.1,BAY+.4,.5,.5),gam=b=>nh(b,DUA,BAY)?1-ga(b):0,cuoi=()=>0;
const w=b=>b*V2;
const K=KV({
 sq:{p:[[0,0],[.65,-.12],[.9,.16],[1.3,0],[1.9,-.12],[2.15,.16],[2.6,0],[3.1,-.12],[3.4,.16],[3.8,0],[5,-.24],[5.3,0],[TUTAT,-.36],[6.35,.1],[6.7,0],[NEM-.6,-.2],[NEM,.2],[7.9,0],[8.4,-.24],[8.7,.24],[DUNGD,-.3],[9.3,0],[15,-.3],[15.6,.3],[NEN,-.38],[16.4,.05],[17.4,-.24],[17.7,.2],[NHUN[0],-.38],[18.5,.34],[19.4,.12],[KET,-.3],[20.3,.12],[ROI,.3],[BICH,-.38],[25.5,0],[27.3,-.3],[DUA,.1],[36.2,-.25],[BAY+.2,.2],[HAT,-.1],[HAT+.2,.25],[DAPD,-.38],[42.5,0],[LENTU-1.3,-.34],[LENTU-.9,.28],[LENTU,-.36],[LENTU+.35,0],[HIT,.26],[BE[0],-.1],[60.3,.1],[IM,.05],[TACH,-.36],[66.4,0],[NGA,-.38],[NGA+.3,.2],[NGOI,-.36],[NGOI+.4,0]],f:4,z:.36,da:DAP.map(d=>[d[0],-2.2])},
 trz:{p:[[0,-.14],[.7,-.32],[1.3,-.16],[1.95,-.36],[2.7,-.16],[3.15,-.34],[4.3,-.1],[5,0],[LENTU+.2,0],[61.6,.12],[63,-.14],[TAY,.2],[IM,.24],[TACH+.03,-.16],[66.6,0],[79,-.05]],f:2.8,z:.45},
 trx:{p:[[0,-.1],[NEM-.6,-.42],[NEM,.42],[8,-.1],[8.6,0],[15,-.22],[15.8,.4],[16.6,0],[LENTU-1.3,.2],[LENTU-.9,-.05],[HIT,-.3],[BE[0],.12],[IM,0],[NGOI-.3,-.42],[79.3,-.1]],f:3,z:.48},
 drx:{p:[[0,.02],[4.8,-.35],[TUTAT,.45],[6.4,0],[9,.12],[14.9,-.1],[16.8,-.5],[19,-.2],[KET,.1],[ROI,-.1],[25.5,.05],[DAPD,.35],[42.4,.02],[50.8,.1],[YT,-.15],[HIT,-.5],[BE[0],-.12],[IM,.15],[TACH,-.5],[66.5,.1],[NGOI-.3,.34],[79.4,.02]],f:2.9,z:.45},
 dry:{p:[[0,.4],[4.6,0],[6.7,.35],[8.2,0],[16.8,.35],[18.2,.1],[KET+.3,.42],[ROI,0],[VAI,.35],[27,0],[HAT,0],[48.9,-.35],[NHIN,-.7],[DIB[0],-.2],[YT-.1,.1],[LENTU,-.15],[BE[0],-.1],[61.6,-.45],[63,.35],[TAY,-.4],[TACH+.05,.35],[66.5,0],[79.4,.35]],f:3,z:.5},
 drz:{p:[[0,.05],[1.3,.12],[2.6,-.1],[4.3,0],[16.9,.12],[18,0],[49.6,.14],[50.4,0],[60,.08],[60.5,-.08],[61,.08],[61.5,-.08],[62,.1],[62.5,-.1],[63,.1],[63.5,-.1],[64,.12],[64.5,-.12],[IM,.05],[66.5,0],[NGOI-.4,.2],[79.4,.05]],f:3,z:.4,da:[[TUTAT,3],[KET,3],[TACH,6]]},
 xo:{p:[[0,0],[50,-.35],[DIB[0],-2.3],[DIB[1]-.1,-1.0],[TUA[0]+.4,-.55],[YT-.3,-.1],[LENTU-1.2,.3],[LENTU,0]],f:2.1,z:.7},
 tai:{p:[[0,0],[4.8,-.3],[TUTAT+.4,0],[KET,.35],[ROI,-.8],[25.4,0],[HAT,-.8],[DAPD+.3,0],[43.2,-.3],[NHIN,0],[HIT,-.5],[BE[0],0],[TACH,.42],[NGA,0],[NGOI+.3,.35],[79.3,0]],f:2.5,z:.24,da:[...TAT.map(c=>[c,4]),[TUTAT,-9],[NEN,-9],[NHUN[0],-9],[BICH,-10],[DAPD,-10],[LENTU,-7],[NGA,-8],[NGOI,-6],...DAP.map(d=>[d[0],-3])]},
 rau:{p:()=>0,f:2.6,z:.22,da:[...TAT.map(c=>[c,3]),[TUTAT,7],...DAP.map(d=>[d[0],3.5]),[NEN,9],[KET,7],[BICH,9],[HAT,-8],[DAPD,9],[LENTU,6],[NGA,7]]},rauz:{p:()=>0,f:2.1,z:.22,da:[[1,4],[2.25,-4],[3.5,4],[KET,6],[TACH,6]]},
 mi:{p:[[0,.42],[4.4,.3],[TUTAT-.1,1],[6.6,.45],[KINH,.42],[9,.4],[15,.1],[NEN,1],[16.35,.45],[17,.05],[KET,1],[20.35,.42],[ROI+.1,0],[BICH,1],[25.5,.42],[27.2,.3],[DUA,.42],[HAT+.1,0],[DAPD,1],[42.5,.35],[43.1,.42],[NHIN,.22],[TUA[0]+.2,.04],[56.3,.42],[YT,.3],[HIT,.8],[BE[0],.03],[TACH,1],[79.45,.42]],f:6,z:.8},
 nx:{p:[[0,1],[4.3,.2],[5,0],[6.6,.8],[8.6,-.3],[16.6,.8],[18,.6],[KET+.2,1],[ROI,0],[VAI,.8],[27,.1],[HAT,0],[42.6,0],[MAT_+.5,-1],[TUA[0],-.6],[54,.9],[55,-.9],[56.4,0],[LENTU,-.6],[TAY,-1],[IM,-.2],[79.4,.8]],f:6,z:.8},
 ny:{p:[[0,0],[4.5,1],[6.3,0],[9,-.8],[15,-.3],[16.6,1],[KET,.2],[VAI,-.8],[DUA,-.3],[HAT,0],[42.7,.7],[43.4,0],[TUA[0],.6],[56.5,0],[TAY,-.4],[IM-.1,-1],[66,0]],f:5,z:.8},
 mayl:{p:[[0,-.1],[4.6,.7],[6.5,-.8],[8.2,-.1],[9,-.75],[16.4,.1],[17,.6],[KET,.1],[ROI,1],[25.5,-.6],[HAT,1],[42.4,-.1],[TUA[0]+.2,.9],[56.5,-.7],[YT+.6,.1],[BE[0],.8],[66,-.1]],f:5,z:.5},
 mayr:{p:[[0,.5],[2,-.1],[4.6,.7],[6.5,-.6],[8.2,1],[9,-.75],[16.4,1],[KET,-.1],[ROI,1],[25.5,-.6],[HAT,1],[42.4,-.1],[MAT_+.4,1.2],[46,-.1],[NHIN+.1,1.2],[DIB[0],-.1],[TUA[0]+.2,.9],[56.6,1.3],[YT+1,.1],[BE[0],.8],[66,-.1]],f:6,z:.5},
 mato:{p:[[0,1],[4.7,1.12],[TUTAT,1],[ROI+.1,1.2],[BICH,1],[HAT,1.2],[42.2,1],[TUA[0]+.2,1.14],[56,1],[BE[0],1.1],[TACH,1]],f:5,z:.45},ngh:{p:[[0,0],[6.5,-.7],[8.2,0],[9,-.8],[16.4,0],[ROI,.8],[25.5,-.8],[DUA,-.6],[HAT,.8],[42.2,0],[54,.5],[56.4,0]],f:4,z:.6},
 ha:{p:[[0,0],[TUTAT,.5],[6.4,0],[15.3,.6],[NEN+.2,0],[ROI+.05,.85],[BICH+.3,0],[HAT+.05,.95],[DAPD,0],[HIT,.35],[BE[0],1],[IM,.3],[TACH,0],[NGOI+.3,.16],[79.4,0]],f:6,z:.5},
 rx:{p:[[0,1.2],[.45,1.7],[.82,3.5],[1.35,1.8],[1.95,3.6],[2.5,1.8],[3.2,2.9],[3.75,2.3],[4.4,1.2],[5.3,1.5],[TUTAT-.2,.25],[6.4,1.0],[NEM-.7,.6],[NEM-.08,.8],[8,1.1],[8.6,1.2],[9.1,.45],[NEN,.8],[17,1.2],[NHUN[0],1.0],[KET,.95],[ROI,1.4],[BICH,1.2],[26,1.3],[DUA,1.1],[HAT,1.5],[DAPD,1.05],[DIB[1],.8],[TUA[0],1.1],[YT-.3,.9],[YT,.7],[LENTU-1,1.2],[LENTU,.95],[BE[0],1.5],[TACH,.95],[NGA,1.4],[NGOI,1.0]],f:4.6,z:.52},
 ry:{p:[[0,1.5],[.4,3.9],[.82,2.35],[1.35,3.4],[1.95,2.6],[2.5,4.2],[3.22,2.3],[3.7,3.9],[4.4,1.7],[5.3,5.3],[TUTAT-.17,4.5],[6.4,1.5],[NEM-.7,4.4],[NEM-.08,2.4],[8,1.6],[8.6,2.8],[9.1,2.4],[NEN,1.1],[17.2,3.6],[17.8,1.2],[18.3,4.4],[KET,1.05],[ROI+.1,3.4],[BICH,1.6],[26,3.9],[HAT,3.6],[DAPD,1.1],[DIB[1],1.6],[TUA[0],1.15],[YT,3.9],[LENTU-1.3,.9],[LENTU-.9,3.2],[LENTU,1.1],[BE[0],3.7],[TACH,1.15],[NGA,3.2],[NGOI,1.5]],f:4.6,z:.48},
 rz:{p:[[0,1.0],[.45,.7],[.82,.3],[3.2,.2],[4.4,.9],[TUTAT-.2,.45],[6.4,.9],[NEM-.7,-.6],[NEM-.08,1.5],[8,1],[9.1,.9],[KET,.1],[BICH,.5],[26,.1],[DAPD,.15],[TUA[0],.3],[YT,.5],[LENTU,.2],[BE[0],.3],[NGOI-.4,1.0]],f:4,z:.55},
 lx:{p:[[0,1.0],[NEM-.7,.6],[NEM-.08,.8],[8,1.1],[8.6,1.2],[9.1,.45],[NEN,.8],[17,1.2],[NHUN[0],1.0],[KET,.95],[ROI,1.4],[BICH,1.1],[26,.8],[DUA,.6],[HAT,1.5],[DAPD,1.05],[CHOC-.3,1.7],[CHOC+.4,1.2],[TUA[0]+.1,1.5],[YT-.3,1.0],[LENTU-1,1.2],[LENTU,.95],[BE[0],1.5],[TACH,.95],[NGA,1.4],[NGOI,1.0]],f:4.2,z:.52},
 ly:{p:[[0,1.45],[5,1.2],[NEM-.7,4.4],[NEM-.08,2.4],[8,1.6],[8.6,2.8],[9.1,2.4],[NEN,1.1],[17.2,3.6],[17.8,1.2],[18.3,4.4],[KET,1.05],[ROI+.1,3.4],[BICH,1.6],[26,1.5],[DUA,2.0],[HAT,3.6],[DAPD,1.1],[CHOC-.3,2.5],[CHOC+.4,1.3],[TUA[0]+.1,2.3],[YT-.3,1.2],[LENTU-1.3,.9],[LENTU-.9,3.2],[LENTU,1.1],[BE[0],3.7],[TACH,1.15],[NGA,3.2],[NGOI,1.5]],f:4.2,z:.48},
 lz:{p:[[0,1.0],[NEM-.7,-.6],[NEM-.08,1.5],[8,1],[9.1,.9],[KET,.1],[BICH,.6],[DUA,1.5],[HAT,.3],[DAPD,.15],[CHOC-.3,1.6],[CHOC+.4,.6],[TUA[0]+.1,1.5],[YT-.3,.3],[LENTU,.2],[BE[0],.3],[NGOI-.4,1.0]],f:4,z:.55},
 vu:{p:b=>nh(b,NEN-.14,17)?1:b<14.9&&DAP.some(d=>nh(b,d[0]-.13,d[0]+.1))?1:0,f:6.4,z:.6},vx:{p:b=>{for(const d of DAP)if(b<d[0]+.1)return b<DUNGD?0:d[1];return 1},f:4,z:.7},
 // đồng hồ
 cmi:{p:[[0,.25],[1.6,.1],[2.3,.3],[4.3,.1],[LENDAU,.3],[NEM-.2,1],[8.3,.1],[KET,.1],[20.9,.3],[THOI,.05],[ROI,0],[VAI,.35],[DUA,.25],[31,0],[33,.2],[BAY-.6,0],[HAT,.3],[MAT_+1.2,.55],[NGAP,1],[48,.7],[CHUI-.3,1],[BE[0]+.1,0],[61,.95],[TAY,.4],[IM,.35],[TACH+.5,1],[NGA+.1,0],[71,0],[78.5,.25]],f:6,z:.7},
 cgi:{p:[[0,.9],[NEM-.2,-.2],[8.3,.9],[ROI,-.4],[VAI,.9],[31,-.7],[33,.7],[BAY-.7,-.8],[HAT,.5],[MAT_+1.2,-.4],[NGAP,-.6],[CHUI,0],[BE[0]+.1,.9],[TACH+.4,0],[NGA+.1,-.7],[78,.9]],f:4,z:.6},
 cmo:{p:[[0,.8],[.8,.1],[1.3,.7],[1.8,.1],[2.5,.8],[3.3,.15],[3.8,.8],[NEM-.2,.0],[8.3,.6],[8.7,.2],[17,.5],[20.9,.1],[21.15,.7],[21.4,.1],[THOI,1],[ROI,.4],[VAI,.5],[DUA,.8],[31,1],[33,.7],[BAY-.7,1],[HAT,.5],[MAT_+1.2,.0],[NGAP,1],[47.9,.1],[48.3,.5],[48.6,.0],[NGA+.1,1],[74,.7],[78.2,.5],[VETU,.85]],f:5,z:.55},
 ccu:{p:[[0,.9],[NEM-.2,-.2],[8.3,.9],[ROI,-.4],[VAI,.9],[31,-.5],[33,.8],[BAY-.7,-.6],[HAT,.7],[MAT_+1.2,-.7],[NGAP,-.1],[CHUI-.3,.5],[BE[0],-.8],[TACH,.8],[66.6,.6],[NGA+.1,-.5],[73,.4],[78,.9]],f:4,z:.6},
 cle:{p:[[0,0],[1.2,1],[2.6,0],[3.8,1],[4.6,0],[VAI,1],[DUA,0]],f:4,z:.5},cnx:{p:[[0,-1],[4.3,0],[FOOT,-.4],[KET,1],[VAI,-1],[DUA,0],[HAT,.6],[MAT_+1,0],[BE[0],1],[TACH+.6,0],[78.5,-1]],f:5,z:.8},cny:{p:[[0,0],[LENDAU,-1],[TUTAT,0],[HAT,-.6],[46,0]],f:5,z:.8},
 creng:{p:[[0,1],[.7,0],[1.25,1],[1.7,0],[2.5,1],[3,0],[3.7,1],[4.3,0],[5.05,1],[5.75,0],[7,1],[NEM-.3,0],[21.05,1],[21.4,0],[THOI,1],[ROI-.05,0],[HAT+.1,1],[41.4,0],[VETU,1]],f:8,z:1},
 csq:{p:[[0,0],[.68,-.6],[1.2,.3],[1.45,0],[3.2,-.55],[3.62,.4],[3.9,0],[4.2,-.3],[4.4,.3],[5,-.3],[5.3,0],[NEM-.25,-.56],[8.2,.3],[8.4,0],[17.5,-.4],[17.8,0],[21.3,-.3],[THOI,.3],[ROI,0],[25.6,-.3],[25.9,0],[HAT,-.2],[40.3,0],[NGAP-.2,-.2],[NGAP+.2,.4],[47.9,-.25],[48.2,.25],[48.5,0],[CHUI,-.3],[49.5,0],[TACH-.35,-.15],[TACH,.2],[66.4,0],[NGA,-.4],[69.3,.4],[69.8,0],[VETU,-.45],[79.6,.1]],f:5,z:.38,da:[[71.5,-7],[73,-7],[74.5,-7],[76,-7],[77.5,-7]]},
 crz:{p:[[0,0],[1.55,-.5],[1.8,-1.32],[2.45,.25],[2.7,0],[3.3,0]],f:3.4,z:.5},ctach:{p:[[0,0],[3.2,1],[3.72,-.12],[3.9,0]],f:5.5,z:.45}});
// ---------- Bé Dê ở đâu. giu: tọa độ theo giường
const NG=[DX,1.36,-2.25],KETY=TRAN-5.05;
function goc(b){let r;const Y=MAT+.1;if(b<8.35)r={x:DX,y:NG[1],z:NG[2]};else if(b<DUNGD){const u=(b-8.35)/(DUNGD-8.35);r={x:DX,y:mix(NG[1],Y,u)+4*1.0*u*(1-u),z:mix(NG[2],-1.95,u)}}
  else if(b<15.1)r={x:DX,y:Y,z:-1.95};else if(b<NEN){const u=(b-15.1)/(NEN-15.1);r={x:DX,y:Y+4*2.9*u*(1-u),z:mix(-1.95,-.6,u)}}else if(b<17.4)r={x:DX,y:Y,z:-.6};
  else if(b<NHUN[0]){const u=(b-17.4)/(NHUN[0]-17.4);r={x:DX,y:Y+4*2.0*u*(1-u),z:-.6}}else if(b<KET){const u=(b-NHUN[0])/(KET-NHUN[0]);r={x:DX,y:mix(Y,KETY,1-(1-u)**1.7),z:-.6,rz:.22*Math.sin(u*PI*2)}}
  else if(b<ROI)r={x:DX,y:KETY+.05*dl(b,KET,3,20),z:-.6,pv:4.6,rz:.16*Math.sin((b-KET)*2.4)*Math.exp(-(b-KET)*.3)-gale(b)*(.36+.07*Math.sin(w(b)*4))};
  else if(b<BICH){const u=(b-ROI)/(BICH-ROI);r={x:DX,y:mix(KETY,Y,u*u),z:-.6}}
  else if(b<HAT){const k=cuoi(b);r={x:mix(DX,GX-.55,k),y:mix(Y,5.05,k)+1.3*4*k*(1-k),z:mix(-.6,-.1,em((b-27)/1)),giu:1}}
  else if(b<DAPD){const u=(b-HAT)/(DAPD-HAT);r={x:mix(DX,1.75,u),y:mix(Y,0,u)+4*3.9*u*(1-u),z:mix(-.3,5.4,ra(u*.9)/ra(.9)),rz:-2*V2*mix(u,em(u),.5),pv:2.4}}
  else if(b<DIB[0])r={x:1.75,y:0,z:5.4};else if(b<LENTU-1.1){const u=cl((b-DIB[0])/(DIB[1]-DIB[0]));r={x:mix(1.75,2.25,em(u*1.4)),y:.5*Math.abs(Math.sin(u*PI*3)),z:mix(5.4,-.35,em(u)),buoc:u}}
  else if(b<LENTU){const u=(b-LENTU+1.1)/1.1;r={x:mix(2.25,TUX,u),y:mix(0,TUY,u)+4*2.0*u*(1-u),z:mix(-.35,TUZ+.1,u),ry:V2*em(u)}}
  else if(b<DO){r={x:TUX,y:TUY,z:TUZ+.1};if(nh(b,BE[0],IM+.1))r.y+=reo(b)*mix(.45,.9,em((b-61)/2))*Math.abs(Math.sin((b-BE[0])*PI*2))}
  else if(b<NGA){const u=(b-DO)/(NGA-DO),a=.05*Math.sin(u*9)*(1-u)+1.66*Math.pow(u,3.1);r={x:TUX-.75*(1-Math.cos(a))-.9*Math.pow(u,5),y:TUY+.75*Math.sin(Math.min(a,PI/2))-.35*Math.pow(u,6),z:TUZ+.15+.25*u,rz:a}}
  else if(b<NGOI){const u=(b-NGA)/(NGOI-NGA),a=mix(1.66,-V2,em(u*1.05)),h=1.75,x0=TUX-.75*1.09-.9-h*Math.sin(1.66),y0=TUY+.4+h*Math.cos(1.66),px=mix(x0,NG[0],em(u*1.1)),py=mix(y0,NG[1]+h,u)+4*2.6*u*(1-u);r={x:px+h*Math.sin(a),y:py-h*Math.cos(a),z:mix(TUZ+.4,NG[2],u),rz:a}}
  else r={x:NG[0],y:NG[1],z:NG[2]};return{rz:0,rx:0,ry:0,pv:0,...r}}
// ---------- Đồng hồ ở đâu
const NN=[TUX,TUY,TUZ+.25],FP=[NW-.02,2.62,3.42],HP=[1.0,5.02,-3.75],DAU_=[DX,6.0,-2.1];
const nay=(b,L)=>{let i=0;while(i+1<L.length&&b>=L[i+1][0])i++;const a=L[i],c=L[Math.min(i+1,L.length-1)],u=c==a?1:(b-a[0])/(c[0]-a[0]);return{x:mix(a[1],c[1],u),y:mix(a[2],c[2],u)+4*(a[4]??1.6)*u*(1-u),z:mix(a[3],c[3],u),rz:mix(a[5]||0,c[5]||0,u),u,i}};
const BI=[[NGA,GX+CS.x,2.0,GZ+CS.z,1.2,0],[70.4,3.9,8.2,-1.2,.7,-9],[71.5,3.75,5.6,-3.2,1.6,-15.7],[73,-.9,3.2,-1.4,1.9,-9.4],[74.5,-4.9,1.75,-2.0,3.2,-15.7],[76,-2.6,7.9,-3.3,1.0,-22],[77.5,4.25,1.25,-.4,2.3,-31.4],[VETU,NN[0],NN[1],NN[2],0,-V2*6]];
function dhO(b){if(b<4.3)return{x:NN[0]+.12*Math.sin(b*V2),y:NN[1]+(nh(b,0,.6)||nh(b,1.25,1.5)||nh(b,2.5,3)||nh(b,3.7,4.2)?.36*Math.abs(Math.cos(b*V2)):0),z:NN[2],rz:0};
  if(b<LENDAU){const u=(b-4.3)/(LENDAU-4.3);return{x:mix(NN[0],DAU_[0],u),y:mix(NN[1],DAU_[1],u)+4*1.5*u*(1-u),z:mix(NN[2],DAU_[2],u),rz:V2*em(u),gx:1}}
  if(b<5.8)return{x:DAU_[0]+.25*Math.sin(b*V2),y:DAU_[1]+.4*Math.abs(Math.sin(b*V2)),z:DAU_[2],rz:.18*Math.sin(b*V2)};
  if(b<FOOT){const u=(b-5.8)/(FOOT-5.8);return{x:mix(DAU_[0],GX+FP[0],u),y:mix(DAU_[1],FP[1],u)+4*2.4*u*(1-u),z:mix(DAU_[2],GZ+FP[2],u),rz:-2*V2*em(u),gx:1}}
  if(b<8.3)return{x:GX+FP[0],y:FP[1]+(b<NEM-.3?.35*Math.abs(Math.sin(b*V2)):0),z:GZ+FP[2],rz:b<NEM-.3?.2*Math.sin(b*V2):0};
  if(b<LAN+.05){const u=(b-8.3)/(LAN+.05-8.3);return{x:mix(GX+FP[0],.9,u),y:mix(FP[1],1.6,u)+4*.8*u*(1-u),z:mix(GZ+FP[2],2.2,u),rz:2.6*u,gx:1}}
  if(b<NEN)return{an:1,x:0,y:0,z:0};
  if(b<LENTRAN){const u=(b-NEN)/(LENTRAN-NEN);return{x:mix(GX+1.6,2.7,em(u*1.4)),y:mix(2,TRAN-2.6,1-(1-u)**2.2),z:mix(1.1,-.5,u),rz:PI*3*em(u),gx:1}}
  if(b<ROI+.15){const u=em((b-DI[0])/(DI[1]-DI[0]));return{x:mix(2.7,2.42,u)-.24*gale(b),y:TRAN-.18*Math.abs(Math.sin(b*V2))*(b>21&&!nh(b,21.4,THOI)?1:0),z:-.5,rz:PI*3-.2*gale(b),di:nh(b,...DI)?1:0,ng:1}}
  if(b<VAI-.1){const u=(b-ROI-.15)/(VAI-.25-ROI);return{x:mix(2.42,2.6,u),y:mix(TRAN-2.6,0,u*u),z:mix(-.5,6.8,u),rz:PI*mix(3,4,em(u)),gx:1}}
  if(b<DUA-.1){const c=b-VAI;return{x:2.6+.35*Math.sin(b*PI),y:.22*Math.abs(Math.sin(b*V2)),z:6.8,rz:.12*Math.sin(b*V2),qy:PI*.78,vai:em(c/.3)}}
  if(b<BAY-.7){const k=kd(sD(b)+mix(6.6,5.4,em((b-31)/4)),K1),h=.45*Math.abs(Math.sin(w(b)*2)),l=kf([[DUA,1.6],[29.3,-1.2],[30.4,-1.6],[31.3,-1.6],[32.1,1.5],[32.7,1.4],[33.3,-1.7],[34.6,-1.7],[35.4,1.5],[36,-1.2]],b);return{duong:k,x:k.p.x+k.r.x*l+k.u.x*h,y:k.p.y+k.r.y*l+k.u.y*h,z:k.p.z+k.r.z*l+k.u.z*h,rz:.16*Math.sin(w(b)*2),chay:1,vai:1-em((b-DUA-1)/.6)}}
  if(b<BAY+.2){const u=(b-BAY+.7)/.9;return{len:u,x:0,y:0,z:0}}
  if(b<CHUI-.9)return{giu:1,x:HP[0],y:HP[1]+(b<HAT+1.5?.2*Math.abs(Math.sin(b*V2)):0),z:HP[2]};
  if(b<CHUI){const u=(b-CHUI+.9)/.9;return{x:mix(GX+HP[0],GX+CS.x,u),y:mix(HP[1],2.0,u)+4*1.6*u*(1-u),z:mix(GZ+HP[2],GZ+CS.z,u),rx:-.36*em(u*1.4-.4),rz:-V2*em(u),gx:1}}
  if(b<NGA)return{x:GX+CS.x,y:2.0+reo(b)*.34*Math.abs(Math.sin((b-BE[0]-.12)*PI*2)),z:GZ+CS.z,rx:-.36,rz:nh(b,CHOC,CHOC+1)?-.14*dl(b,CHOC,4,16):0};
  if(b<VETU){const r=nay(b,BI);return{...r,rx:-.36*(1-cl(b-NGA)),gx:1,bi:1}}
  return{x:NN[0]+.12*Math.sin(b*V2),y:NN[1]+.36*Math.abs(Math.cos(b*V2)),z:NN[2],rz:.1*dl(b,VETU,4,14)}}
// ---------- Gối
const NGH=[[GX+.35,2.75,-3.45,-.32,0,0],[GX-1.05,2.85,-3.1,-.3,.12,.1],[GX+1.25,2.9,-3.2,-.32,-.1,-.12]];
const camG=b=>nh(b,9,NEN+.2);
const tayG=(o,b)=>{DE.root.updateMatrixWorld();const vu=K.vu(b);if(camG(b))o.set(.32*K.vx(b),mix(4.35,1.7,vu),mix(.1,1.3,vu));else o.set((K.rx(b)-K.lx(b))/2,(K.ry(b)+K.ly(b))/2,(K.rz(b)+K.lz(b))/2);const v=V(0,.42,.2).applyMatrix4(DE.than.matrix),d=v.distanceTo(o);if(d>1.25)o.sub(v).multiplyScalar(1.25/d).add(v);return o.applyMatrix4(DE.root.matrixWorld)};
function datGoi(b,ct,br){GOI.forEach((g,i)=>{g.visible=true;const q=NGH[i];g.position.set(q[0],q[1]+.3*nem(q[0]-GX,-3,b),q[2]);g.rotation.set(q[3],q[4],q[5]);g.scale.set(1,1,1)});
  if(nh(b,BICH,DAPD)){const g=GOI[0],q=NGH[0];P1.set(q[0]-GX,q[1]+.12*dua(b)*Math.abs(Math.sin(w(b)*2)),q[2]-GZ).applyMatrix4(GI.matrixWorld);g.position.copy(P1);GI.getWorldQuaternion(QB);g.quaternion.setFromEuler(EU.set(q[3],q[4],q[5],'XYZ')).premultiply(QB)}
  {const g=GOI[1],q=NGH[1];if(nh(b,NEM-.8,NEM)){const k=em((b-NEM+.8)/.5);tayG(P1,b);P1.y+=.55;P1.z-=.1;g.position.lerp(P1,k);g.rotation.set(mix(q[3],-.5,k),mix(q[4],0,k),mix(q[5],.1,k))}
    else if(nh(b,NEM,TUA[0]+.6)){const f=P2.set(...ct.nhin).sub(P3.set(...ct.vi)).normalize().clone(),up=V(...ct.up).addScaledVector(f,-V(...ct.up).dot(f)).normalize(),kk=.5/Math.tan((ct.fov||28)*PI/360),dich=V(...ct.vi).addScaledVector(f,2.35*kk/2.0);
      if(b<KINH){const u=(b-NEM)/(KINH-NEM);g.position.set(DX,5.6,-1.2).lerp(dich,Math.pow(u,1.25));g.position.y+=.9*Math.sin(u*PI);g.rotation.set(-.4+u*.4,u*V2,u*.4);QA.setFromRotationMatrix(M4.lookAt(P3.set(...ct.vi),P2.set(...ct.nhin),up));g.quaternion.slerp(QA,em((u-.5)*2))}
      else{const u=e0(br,KINH);QA.setFromRotationMatrix(M4.lookAt(P3.set(...ct.vi),P2.set(...ct.nhin),up));g.position.copy(dich).addScaledVector(up,-26*Math.pow(Math.max(0,u-.1),1.7));g.quaternion.copy(QA).multiply(QB.setFromEuler(EU.set(0,0,.3+2.2*Math.max(0,u-.1))));g.scale.set(1.12+.14*Math.exp(-u*9),1.12+.14*Math.exp(-u*9),.35+.12*dl(br,KINH,7,30));g.visible=u<.6}}
    else if(nh(b,TUA[0]+.6,TUA[1])){const u=em((b-TUA[0]-.6)/(TUA[1]-TUA[0]-.6));g.position.set(-6.2,1.2,7).lerp(P1.set(q[0],q[1],q[2]),u);g.position.y+=2.6*Math.sin(u*PI);g.rotation.set(q[3]*u,q[4]-V2*(1-u),q[5]*u)}}
  {const g=GOI[2],q=NGH[2];if(nh(b,8.8,NEN)){const k=em((b-8.8)/.4),vu=K.vu(b);tayG(P1,b);const an=mix(-1.05,1.75,vu);P1.y+=Math.cos(an)*1.15;P1.z+=Math.sin(an)*1.15;g.position.lerp(P1,k);QA.setFromEuler(EU.set(an,0,-.16*K.vx(b)*vu,'XYZ'));g.quaternion.slerp(QA,k);const to=1+.55*em((b-15)/.7);g.scale.set((1+.16*vu)*to,to,to)}
    else if(nh(b,NEN,TUA[1]-.9))g.visible=false;else if(nh(b,TUA[1]-.9,TUA[1]+.3)){const u=em((b-TUA[1]+.9)/1.2);g.position.lerp(P1.set(DX,4.2,1),1-u);g.scale.setScalar(lx((b-TUA[1]+.9)*B,3,.5))}}}
// ---------- Lông vũ: nổ, bay, bị hút vào miệng, tua lại
function datLV(b,hP){const c=bd(b),H=hutG(b),trong=nh(b,CHUI-1,TUA[0]+.05)?1:nh(b,TUA[0]+.05,TUA[0]+1)?1-em((b-TUA[0]-.05)/.9):0;LV.forEach((f,i)=>{const u=e0(c,NEN);if(u<=0||b>TUA[1]){M4.makeScale(0,0,0);LVM.setMatrixAt(i,M4);return}const e=(1-Math.exp(-f.k*u))/f.k;let y=f.y(u);const lac=Math.min(1,u*.8),x0=DX+f.v[0]*e+.5*lac*Math.sin(u*f.w+f.p),z0=1.0+f.v[2]*e+.3*lac*Math.cos(u*f.w*.8+f.p),nen=.05;let s=f.s,x=x0,z=z0;if(Math.abs(x-GX)<2.6&&z<3.5&&y<2.6)s*=cl((y-1.9)/.7);if(z<TUONG+.3)s=0;const san=y<nen;if(san)y=nen+.0005*i;
    // giường chạy qua thì lông bốc lên
    if(san&&nh(b,DUA,HAT)){const g=.5+.5*Math.sin(b*4+f.p*3);y+=dua(b)*(.4+1.6*g*f.nang)}
    P1.set(x,y,Math.min(z,9));const h=Math.max(em((H*1.6-f.nang*.6)),trong);if(h>0){const a=h*9+f.p;P2.set(Math.cos(a)*(1-h)*2.2,Math.sin(a)*(1-h)*2.2,0);P1.lerp(hP,h).add(P2);s*=1-em((h-.75)/.25)}
    QA.setFromEuler(y>nen+.05||h>0?EU.set(.9*Math.sin(u*f.w+f.p),f.p+u*.6,1.2*Math.cos(u*f.w+f.p)):EU.set(-PI/2+.1,0,f.p));M4.compose(P1,QA,P2.setScalar(s));LVM.setMatrixAt(i,M4)});M4.makeScale(0,0,0);LVM.setMatrixAt(LV.length,M4);LVM.instanceMatrix.needsUpdate=true}
// ---------- Diễn Bé Dê
const P=o=>({sq:0,nang:0,vai:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,cl:[.46,0,.1],cr:[.46,0,.1],gio:[0,-.35,0],...o});
const CHOP=[4.6,8.75,17.2,26.3,29.3,33,43,44.75,47.2,49.8,54.6,57.6,61.6],chop=(b,l=0)=>CHOP.reduce((m,c)=>{const e=(b-c-l)*B*60;return Math.max(m,e<0||e>15?0:e<5?e/5:e<7?1:1-(e-7)/8)},0);
function datDe(b,gh){const g=goc(b),ngoi=b<8.6||b>=NGA+1,r=DE.root,cam=camG(b),treo=nh(b,KET,ROI),run=reo(b),W=Math.sin(b*V2*8),D=dua(b),lb=gam(b),vu=K.vu(b),vx=K.vx(b),kc=em((b-9)/.3)*(1-em((b-NEN)/.3)),bt=b-(cam?.05:.1)*gh;
  let tl=[K.lx(b),K.ly(b),K.lz(b)],tr=[K.rx(bt),K.ry(bt),K.rz(bt)],cL=[.46,0,.1],cR=[.46,0,.1];
  if(cam){const v=K.vu(bt),k=em((b-9)/.3),y=mix(4.35,1.7,v),z=mix(.1,1.3,v);tl=tl.map((e,i)=>mix(e,[.25-.32*vx,y,z][i],k));tr=tr.map((e,i)=>mix(e,[.25+.32*vx,y,z][i],k))}
  if(ngoi)cL=[.42,.72,1.35,-1.1],cR=[.42,.72,1.35,-1.1];
  if(D>0&&!g.pv){const f=Math.sin(w(b)*2);cL=[mix(.46,.95,D),.12*Math.max(0,f)*D,mix(.1,.55,D),0];cR=[mix(.46,.95,D),.12*Math.max(0,-f)*D,mix(.1,-.35,D),0];tr=[mix(tr[0],1.3+.35*Math.sin(w(b)*1),D),mix(tr[1],3.7+.5*Math.sin(w(b)*2),D),mix(tr[2],.2,D)];tl=[mix(tl[0],.7,D),mix(tl[1],2.2+.25*Math.sin(w(b)*2+1),D),mix(tl[2],1.4,D)]}
  if(treo){const q=Math.sin(b*PI*2.2)*.4;cL=[.36,.25+.2*q,.2+q,.5];cR=[.36,.25-.2*q,.2-q,.5]}else if(nh(b,17.4,NHUN[0])||nh(b,NHUN[0]+.1,KET)||nh(b,ROI,BICH)||nh(b,HAT,DAPD)||nh(b,15.1,NEN)||nh(b,NGA+.1,NGOI)){const q=.45*Math.sin(b*PI*4);cL=[.62,.35+q*.4,.3-q,.3];cR=[.62,.35-q*.4,.3+q,.3]}
  if(g.buoc>0&&g.buoc<1){const q=g.buoc*PI*6;cL=[.44,.45*Math.max(0,Math.sin(q)),.1+.55*Math.cos(q),.3*Math.sin(q)];cR=[.44,.45*Math.max(0,-Math.sin(q)),.1-.55*Math.cos(q),-.3*Math.sin(q)];tl[2]-=.6*Math.cos(q);tr[2]+=.6*Math.cos(q)}
  if(nh(b,TUA[0]+.1,TUA[1]-.1)){const a=-(b-TUA[0])*V2*1.5;tl=[1.5+.3*Math.cos(a),2.3+.45*Math.sin(a),1.4]}
  const kq=cl((b-DUA)/.4)*D,re=nh(b,DUA,BAY)?cl(kd(sD(b)+2,K1).t.dot(kd(sD(b),K2).r)*1.3,-.4,.4):0,ga_=gale(b),hu=hutG(b),bei=ngoi?.02*Math.sin(b*PI):0;
  let yaw=0;if(nh(b,DUNGD,14.9)){P1.set(ct.vi[0]-g.x,0,ct.vi[2]-g.z);yaw=1.5*cl(Math.atan2(P1.x,P1.z)-.3*vx*kc,-.75,.75)*em((b-DUNGD)/.4)*(1-em((b-14.5)/.4))}if(nh(b,DUA-.3,HAT)){GI.getWorldQuaternion(QB).invert();P1.set(...ct.vi).sub(GI.position).applyQuaternion(QB);P1.x-=.35;yaw=cl(Math.atan2(P1.x,P1.z),-1.5,1.5)*em((b-DUA+.3)/.6)*(1-em((b-HAT+.4)/.4))}
  DE.dat(P({voi:nh(b,.3,6.4)?2.9:nh(b,DIB[1],TUA[1]-.2)?2.2:1.2,sq:cl(K.sq(b)+.014*Math.sin(b*PI)+.07*run*W-.34*lb+.07*D*Math.sin(w(b)*2),-.38,.42),trz:K.trz(b)-.16*vx*vu*kc+.05*run*W-re*.8*kq,trx:K.trx(b)+kc*(.3*vu-.12*(1-vu))+.22*D*(1-lb)-.12*lb+.1*D*Math.cos(w(b)*2),drx:K.drx(b)-kc*.16*vu-.2*D*(1-lb)-.05*lb-.1*D*Math.cos(w(b)*2),dry:K.dry(b)*(1-D)+kc*.3*vx+.38*yaw,drz:K.drz(b)-K.trz(b)*.5+.08*run*W+.25*ga_+re*.5*kq,
   tai:cl(K.tai(b)+run*(-.35+.75*Math.sin(b*V2*4))+ga_*(.45+.6*Math.sin(b*V2*5))+D*(-.5+.45*Math.sin(b*V2*2.5)),-1.35,1.25),taiy:run*.3-.3*ga_+D*.9,rau:K.rau(b)+D*.5+.3*D*Math.sin(w(b)*2),rauz:K.rauz(b)-ga_*(.8+.25*Math.sin(b*V2*4))-re*kq,duoi:D*.8,duoiz:.5*Math.sin(b*PI*(D>0?4:1)),nhayl:chop(b),nhayr:chop(b,.03),vui:nh(b,TACH+.12,79.45)?1:0,mi:cl(K.mi(b)+.14*ga_),nhinx:K.nx(b),nhiny:K.ny(b),mayl:K.mayl(b),mayr:K.mayr(b),mato:K.mato(b),nghieng:K.ngh(b),ha:cl(K.ha(b)*(1+.12*run*W)),tl,tr,cl:cL,cr:cR,
   vai:cl(.6*dl(b,DAPD,4,16)+.6*dl(b,BICH,4,16)+(nh(b,ROI,BICH)||nh(b,HAT,DAPD)||nh(b,18.4,KET-.2)?.8:0)+.35*D*(1+Math.sin(w(b)*2)),-1,1),gio:[.1*Math.sin(b*2)-ga_*(1.7+.4*Math.sin(b*V2*5))-hu*.8,-.35+(nh(b,ROI,BICH)?1.3:0)+.3*ga_+run*.5*Math.sin(b*V2*6),.1-.3*ga_-1.6*D-hu*1.2]}));
  // gió thổi bẹp mặt
  if(ga_>0){DE.dau.scale.x*=1-.13*ga_*(1+.3*Math.sin(b*V2*6));DE.dau.scale.y*=1+.07*ga_}if(run>0){const k=.07*run*Math.abs(Math.sin(b*PI*2));DE.dau.scale.x*=1+k;DE.dau.scale.y*=1-k*.6}
  EU.set(g.rx,K.xo(b)+g.ry+(D>0?.5:0)*yaw,g.rz,'YXZ');QA.setFromEuler(EU);EU.order='XYZ';P1.set(g.x,g.y,g.z);
  if(g.giu){P1.set(g.x-GX,g.y+nem(.35,-.4,b)*.5*(1-cuoi(b)),g.z-GZ).applyMatrix4(GI.matrixWorld);GI.getWorldQuaternion(QB);if(b>BAY){const k=cuoi(b);EU.setFromQuaternion(QB,'YXZ');QD.setFromAxisAngle(YY,-EU.y*k);QA.premultiply(QD);EU.order='XYZ'}QA.premultiply(QB)}
  else if(b<8.35||b>=NGOI)P1.y+=nem(.35,-2,b)*.6;else if(nh(b,DUNGD,15.1)||nh(b,NEN,17.4))P1.y+=nem(.35,b<15.5?-1.7:-.5,b)*.7*(1-em((b-14.9)/.2)*(b<15.5?1:0))*(1-em((b-17.2)/.2));
  if(g.pv){P2.set(0,g.pv,0).applyQuaternion(QA);P1.y+=g.pv;P1.sub(P2)}r.position.copy(P1);r.quaternion.copy(QA);
  // kéo giãn theo cú bay
  const kg=nh(b,NHUN[0]+.05,KET)?.22*Math.sin(PI*(b-NHUN[0])/(KET-NHUN[0])):nh(b,ROI+.3,BICH)?.2*em((b-ROI-.3)/1):0;r.scale.set((1-kg*.45)*(1+.2*lb),(1+kg)*(1-.36*lb),(1-kg*.45)*(1+.2*lb));r.updateMatrixWorld()}
// ---------- Diễn đồng hồ
const SDH=1;
function datDH(b,gh){const o=dhO(b),r=DH.root;r.visible=!o.an;const sl=nh(b,CHUI,NGA),reng=cl(K.creng(b)),q=b*PI*4,ga_=gale(b),hu=hutG(b),run=reo(b),chay=o.chay||o.di;let sc=1+.24*ga_+.22*hu;
  const p={b,phut:phutM(b),reng,sq:K.csq(b)+.07*reng*Math.sin(b*V2*2)+(o.chay?.1*Math.sin(w(b)*2):0),mi:K.cmi(b),gi:K.cgi(b),mo:cl(K.cmo(b)),cu:K.ccu(b),lech:K.cle(b),nx:K.cnx(b),ny:K.cny(b),to:nh(b,NGA+.1,71)||nh(b,31,33)||nh(b,ROI,VAI)?1.25:1,may:nh(b,NGA,73)||nh(b,ROI,VAI)?1.2:0,mayl:nh(b,1.2,2.4)||nh(b,VAI,DUA)?1:0,tach:K.ctach(b),nz_:K.crz(b),nx_:0};
  const lg=o.gx||(o.u!==undefined&&o.u<1);
  if(chay){const f=b*V2*(o.chay?3:2)-.5*gh;p.cl=[.42,.45*Math.max(0,Math.sin(f)),.65*Math.cos(f),.6*Math.cos(f)];p.cr=[.42,.45*Math.max(0,-Math.sin(f)),-.65*Math.cos(f),-.6*Math.cos(f)]}else if(lg||o.len)p.cl=p.cr=[.6,.12+.2*Math.sin(b*9),.2];
  if(o.bi){p.tl=[1.5,1.9+.5*Math.sin(b*7),.2];p.tr=[1.5,1.9-.5*Math.sin(b*7),.2]}
  if(o.chay){p.tl=[1.35,2.1+.5*Math.sin(w(b)*3),.2];p.tr=[1.35,2.1-.5*Math.sin(w(b)*3),.2]}
  if(o.vai>0){p.tl=[mix(p.tl?p.tl[0]:1.25,1.1,o.vai),mix(p.tl?p.tl[1]:.85,1.55,o.vai),mix(.2,.95,o.vai)];p.tr=[mix(p.tr?p.tr[0]:1.25,1.5,o.vai),mix(p.tr?p.tr[1]:.85,2.7,o.vai),.2]}
  if(reng>.3&&!sl&&!o.bi){const u=.5*Math.sin(b*V2*2);p.tl=[1.35,1.8+u,.15];p.tr=[1.35,1.8-u,.15]}
  if(nh(b,2.55,3.1))p.tr=[.5,1.0,.9];                                                                    // đấm ngực cười
  if(hu>0){p.tl=p.tr=[1.2+.2*hu,1.3+.5*hu,.4];p.mo=1}
  if(sl){p.cl=p.cr=[.35,.1,.7];p.tl=[.8,.85,.75];p.tr=[.8,.85,.75];if(nh(b,TUA[0],TUA[1])){const a=-(b-TUA[0])*V2*1.5;p.tl=[.45*Math.cos(a)*-1,1.32+.45*Math.sin(a),.75]}
   if(nh(b,60.6,TAY+.3)){const k=em((b-60.6)/.35)*(1-em((b-TAY+.1)/.35));p.tl=p.tr=[mix(.8,.92,k),mix(.85,2.35,k)+.08*k*Math.sin(b*V2*6),mix(.75,.35,k),.6*k];p.mi=Math.max(p.mi,k*.98);p.nz_=.1*k*Math.sin(b*V2*2)}
   if(b>TAY){const bb=b-.06*gh,k=bb<IM?.86*em((bb-TAY-.2)/(IM-TAY-.3)):bb<TACH?mix(.86,.7,em((bb-IM-.4)/.3))+(1-.7)*em((bb-TACH+.12)/.12):1-em((bb-TACH-.35)/.6);DE.root.updateMatrixWorld();P3.set(0,-.2,1.62).applyMatrix4(DE.dau.matrixWorld);r.position.set(o.x,o.y,o.z);r.rotation.set(o.rx||0,0,o.rz||0);r.scale.setScalar(1);r.updateMatrixWorld();r.worldToLocal(P3);p.tr=[mix(.8,P3.x,k),mix(.85,P3.y,k)+.9*Math.sin(PI*k),mix(.75,P3.z,k),-1]}}
  if(run>0){p.mx=-.16*run;sc*=1-.05*run*Math.abs(W8(b))}
  DH.dat(p);P1.set(o.x,o.y,o.z);EU.set(o.rx||0,o.qy||0,o.rz||0,'YXZ');QA.setFromEuler(EU);EU.order='XYZ';
  if(o.duong){const k=o.duong;M4.makeBasis(k.r,k.u,k.t);QA.premultiply(QB.setFromRotationMatrix(M4))}
  if(o.giu||o.len!==undefined){P1.set(HP[0],HP[1],HP[2]);if(o.giu)P1.y=o.y;P1.applyMatrix4(GI.matrixWorld);GI.getWorldQuaternion(QB);EU.setFromQuaternion(QB,'YXZ');const yy=EU.y;EU.order='XYZ';QD.setFromAxisAngle(YY,-yy);QE.copy(QB).multiply(QD);
    if(o.len!==undefined){const u=o.len,k=kd(sD(BAY-.7)+5.4,K1);P2.copy(k.p).lerp(P1,em(u));P2.y+=4*2.4*u*(1-u);P1.copy(P2);M4.makeBasis(k.r,k.u,k.t);QA.setFromRotationMatrix(M4).slerp(QE,em(u))}else QA.premultiply(QE)}
  else if(sl)P1.y+=.6*nem(CS.x,CS.z,b);
  if(o.gx){P2.set(0,1.3,0).applyQuaternion(QA);P1.y+=1.3;P1.sub(P2)}
  r.position.copy(P1);r.quaternion.copy(QA);r.scale.setScalar(sc*SDH);r.updateMatrixWorld();
  VACH[0].visible=reng>.4&&!o.an&&!o.bi;VACH[0].position.copy(P2.set(0,2.15,.1).applyMatrix4(r.matrixWorld));VACH[0].quaternion.copy(QA);VACH[0].scale.setScalar(1+.6*ga_);VACH[0].children.forEach(c=>{const u=(b*4+c.i*.33)%1;c.scale.setScalar(1+.5*u);c.visible=(Math.floor(b*8)+c.i)%3!=0;c.position.x=c.s*.75});
  // vải đỏ đấu sĩ
  const v=o.vai||0;VAID.visible=v>.01;if(VAID.visible){const g=VAID.geometry.attributes.position;P3.set(-p.tl[0],p.tl[1],p.tl[2]);for(let j=0,i=0;j<=12;j++)for(let k=0;k<=14;k++,i++){const a=j/12,c=k/14-.5,s=.1+.9*a;g.setXYZ(i,P3.x+c*1.9*v+.45*a*Math.sin(b*V2+a*2),P3.y-.05-1.75*a*v+.12*Math.cos(c*5),P3.z+.12+.22*s*Math.sin(c*11+b*V2*2+a*3)+.5*a*Math.cos(b*V2+a))}g.needsUpdate=true;VAID.geometry.computeVertexNormals();VAID.position.copy(r.position);VAID.quaternion.copy(r.quaternion)}}
const W8=b=>Math.sin(b*V2*8);
// ---------- Mảnh trần, vết nứt
function datDia(b){const thung=nh(b,KET,TUA[1]);LO.visible=thung;TRANL.visible=!thung;LO.nang.material.uniforms.k.value=em((b-ROI-.1)/.8)*(1-em((b-42.2)/1.2))*(1-.8*dua(b));LO.nang.visible=nh(b,ROI,43.5);CS_.visible=nh(b,KET,ROI);CS_.scale.setScalar(3.4+1.2*ra((b-KET)*2)+5.5*em((b-THOI)/1.4));LO.children.forEach(o=>{if(o.isMesh&&o!==LO.nang)o.visible=nh(b,ROI,TUA[1]-.3)});
  DIA.visible=thung;if(!thung)return;DE.root.updateMatrixWorld();P2.set(DX,TRAN-.01,-.6);if(b<ROI){DIA.position.copy(P2);DIA.position.y-=.03*em((b-THOI)/1.5)*Math.abs(Math.sin(b*V2*4));DIA.quaternion.identity();return}
  P1.set(0,1.67,-.18).applyMatrix4(DE.dau.matrixWorld);DE.dau.getWorldQuaternion(QA);const u=b<TUA[0]+.4?0:em((b-TUA[0]-.4)/(TUA[1]-TUA[0]-.75));DIA.position.copy(P1).lerp(P2,u);DIA.position.y+=.6*Math.sin(u*PI);DIA.quaternion.copy(QA).slerp(QB.identity(),u)}
// ---------- Cả phòng cùng động
const VAC=[[TUTAT,.25],[KINH,.2],...DAP.map(d=>[d[0],.16]),[NEN,1],[NHUN[0],.4],[KET,1.2],[BICH,1.3],[DUA,.7],[30.6,.8],[32,.7],[34.6,.7],[HAT,1.4],[DAPD,1.1],[LENTU,.4],[NGA,.9],[71.5,.5],[73,.35],[74.5,.5],[76,.4],[77.5,.4],[VETU,.4],...[...Array(10).keys()].map(i=>[BE[0]+i*.5,.45])];
const rung=(b,f=5,k=26)=>{let s=0;for(const[c,A]of VAC){const e=e0(b,c);if(e>0&&e<1)s+=A*Math.exp(-e*f)*Math.sin(e*k)}return s},nayD=b=>{let s=0;for(const[c,A]of VAC){const e=e0(b,c);if(e>0&&e<.42)s=Math.max(s,A*4*(e/.42)*(1-e/.42))}return s};
const THEO=o=>o.loa||o.xe||o.bong||o.c==1.6;
function datDo(b,hP){const hu=hutG(b);const R=rung(b),J=nayD(b),bua=nh(b,HAT-.5,TUA[1])?em((b-HAT+.5)/.6)*(1-tua(b)):0,run=reo(b),noi=cg(b,BAY,HAT+.05,.9,.35);let n=0;DO_.forEach((d,i)=>{const k=d.k,o=d.g,sd=rnd(i*3.1);d.ngoai=0;
   if(d.t){o.position.set(d.x,d.y,d.z+(d.co?.12*Math.abs(R):0));o.rotation.set(d.co?R*.9+run*.5*Math.sin(b*V2*4+i):0,0,(d.co?.35:.5)*R*(sd>.5?1:-1)+bua*(sd-.5)*(d.co?.6:.9)+run*.12*Math.sin(b*V2*2+i));if(!d.co&&d.x<4){o.rotation.z+=b>=71.5&&b<76?1.3*Math.sin((b-71.5)*4)*Math.exp(-(b-71.5)*.9):0}if(noi>0)o.position.z+=noi*(.5+sd);return}
   // đồ chơi sống dậy chạy theo sau giường
   const vao=DUA+.7+n*.18;n++;const th=nh(b,vao-1,HAT+.2)?em((b-vao)/.9)*(1-em((b-BAY)/1.4)):0,h=J*k*.55;let hop_=h;
   P1.set(d.x+bua*(sd-.5)*1.6,d.y*(1-.0*bua)+hop_,d.z+bua*(rnd(i*7)-.3)*1.2);QA.setFromEuler(EU.set(bua*(d.bong?2:0),(d.ry||0)+bua*(rnd(i*5)-.5)*1.6,.12*R*k+(d.loa?bua*.0:0)));
   if(th>0){const s=Math.max(.5,sD(b)-5.4-2.0*(n-1)),q=kd(s,K1),l=(n%2?1:-1)*(.7+.5*sd)*1.5,f=Math.abs(Math.sin(w(b)*2+n*1.3))*(d.xe?.15:.9);P2.copy(q.p).addScaledVector(q.r,l).addScaledVector(q.u,f);M4.makeBasis(q.r,q.u,q.t);QB.setFromRotationMatrix(M4);if(d.bong)QB.multiply(QD.setFromEuler(EU.set(s/.62,0,0)));else QB.multiply(QD.setFromEuler(EU.set(.25*Math.cos(w(b)*2+n),0,.2*Math.sin(w(b)*2+n))));P1.lerp(P2,th);QA.slerp(QB,th)}
   if(hu>0){const a=b*5+i*1.9;P2.copy(hP);P2.x+=Math.cos(a)*1.5;P2.y+=Math.sin(a)*1.5;P2.z+=2.4;const h2=hu*em((b-46.85)/.4);P1.lerp(P2,h2*(.5+.25*sd));P1.y+=h2*1.2;QA.multiply(QD.setFromEuler(EU.set(hu*b*3,hu*(b*2+i),0)))}
   if(noi>0){P1.y+=noi*(2.2+3*sd);QA.multiply(QD.setFromEuler(EU.set(noi*(b*1.3+i),noi*(b*.9+i),0)))}
   o.position.copy(P1);o.quaternion.copy(QA);if(d.loa){const nhac=b<IM||b>TACH+3?1:0,v=1+.16*Math.exp(-(b%1)*7)*nhac+(b>74.5?.5*Math.exp(-(b-74.5)*3):0);o.non.forEach(c=>c.scale.set(v,v,.5*v+(v-1)*2));o.scale.set(1/Math.sqrt(v),v>1.05?1+.4*(v-1):1,1)}if(d.xe)o.banh.forEach(c=>c.rotation.x=th>0?sD(b)*2.6:0)});
  const q=dua(b);TU_.position.set(TUX+.1,J*.5+.5*q*Math.abs(Math.sin(b*PI)),TUZ-.2);TU_.rotation.z=.1*R+q*.1*Math.sin(b*PI);
  DEN.rotation.set(1.25*cg(b,31.5,33.4,.5,.6)+.12*Math.sin(b*PI*.5)+.35*R,0,.1*Math.sin(b*PI*.5+1)+.3*R+(b>70.4&&b<79?.9*Math.exp(-(b-70.4)*.45)*Math.sin((b-70.4)*3.4)*em((79-b)/2):0));BAN.position.y=.25*nayD(b)+(nh(b,DUA,BAY)?.5*gam(b)*Math.abs(Math.sin(b*V2*2)):0)}
// ---------- Máy quay: mỗi thế là một hàm của nhịp, thế sau hòa vào thế trước, vẫn một cú máy
const S0=b=>{const q=b>40?b-N:b;return{v:[-.45+.12*q,7.3-.12*q,20.2-.5*q],n:[.6,4.65,-1.2],l:.02,f:28}};
const cam=(v,n,f=30,l=0)=>()=>({v,n,l,f});
const Lx=b=>{let x=NHO[1][2],z=NHO[1][3];for(const d of DAP){const u=em((b-d[0]+.42)/.4);x=mix(x,d[1],u);z=mix(z,d[2],u)}return[GX+x,2.4,GZ+z]};
const DU=(az,d,h,f,nh_=4.3,nt=1.0,ngh=.7)=>b=>{const g=gio(b),k=kd(g<DUA?0:sD(Math.min(g,BAY)),K2),a=typeof az=='function'?az(b):az,c=k.p.clone(),v=c.clone().addScaledVector(k.t,Math.cos(a)*d).addScaledVector(k.r,Math.sin(a)*d).addScaledVector(k.u,h),n=c.addScaledVector(k.u,nh_).addScaledVector(k.t,nt).addScaledVector(k.r,.3);return{v:v.toArray(),n:n.toArray(),l:0,f,up:YY.clone().lerp(k.u,ngh).normalize().toArray()}};
const bayO=b=>{const g=giuong(cl(gio(b),BAY,HAT-.001),null).p;return[g.x,g.y,g.z]};
const dhTheo=(ox,oy,oz,f,l=0,k=.85)=>b=>{const o=dhO(Math.min(gio(b),VETU-.01)),c=[mix(1,o.x,k),mix(4.6,o.y+1.2,k),mix(-1.4,o.z,k)];return{v:[mix(1,c[0],.55)+ox,mix(4.8,c[1],.5)+oy,oz],n:c,l,f}};
const TH=[[0,1,S0],
 // ba cái tát
 [.45,.5,cam([2.6,5.6,9.5],[1.9,4.1,-2.3],33,-.08)],[1.35,.55,cam([6.2,2.7,5.8],[1.3,4.2,-2.4],38,.14)],[2.75,.45,cam([-.8,9.4,7.6],[1.75,3.5,-2.3],36,-.16)],[3.7,.45,cam([3.4,4.0,8.4],[1.7,4.3,-2.3],36,.08)],
 [4.3,.65,cam([-2.4,2.7,10.5],[-.5,5.7,-2.1],36,-.1)],[5.35,.4,cam([.6,6.6,7.5],[-.5,5.0,-2.1],34,.05)],[5.95,.55,cam([5.2,3.4,12.5],[.5,3.8,.8],36,.12)],[7.0,.5,cam([2.9,4.4,15],[-.1,3.9,-.6],32,-.04)],
 // gối che ống kính: mượn làm cú chuyển góc
 [8.2,.22,cam([-4.6,13.5,7.6],[-.5,2.9,-.4],38,.2)],
 [8.9,.6,b=>{const c=Lx(b);return{v:[c[0]+4.5*Math.sin(b*1.1),8.6,c[2]+7.6],n:[mix(c[0],DX,.35),3.1,c[2]-1.0],l:.2*Math.sin(b*1.5),f:36}}],[11,.5,b=>{const c=Lx(b);return{v:[c[0]+6.4,4.2,c[2]+4.6],n:[mix(c[0],DX,.5),3.5,mix(c[2],-1.6,.5)],l:-.12,f:38}}],
 [12.3,.5,b=>{const c=Lx(b);return{v:[c[0]-5.4,7.4+.5*Math.sin(b*3),c[2]+6.2],n:[mix(c[0],DX,.4),3.2,c[2]-.9],l:.14,f:38}}],[13.6,.6,b=>{const c=Lx(b);return{v:[c[0]*.6+1.5*Math.sin(b*2.2),5.0,8.2-1.2*(b-13.6)],n:[mix(c[0],DX,.5),3.6,-1],l:.1*Math.sin(b*4),f:40}}],
 [14.85,.5,b=>({v:[1.1,3.5,8.2],n:[-.4,5.6+1.1*em((b-15.1)/.6),-1.2],l:-.12,f:46})],[15.92,.34,cam([-1.8,4.4,15.5],[-.3,5.0,.2],42,.1)],
 [16.7,.7,b=>({v:[1.2,3.4,12.2],n:[mix(.4,.9,em(b-16.7)),mix(6.5,8.2,em((b-16.7)/.8)),-.4],l:-.12,f:44})],[18.0,.5,cam([-2.4,3.4,9.8],[-.2,6.4,-.6],46,.16)],
 // bay lên trần, máy lộn ngược theo: trần thành sàn
 [18.55,1.45,b=>({v:[1.0+.5*Math.sin(b),8.1,10.2],n:[.2,10.2,-.5],l:PI,f:40})],[20.75,.5,b=>({v:[4.4-1.2*(b-20.8),9.0,9.0],n:[.45,10.0,-.6],l:PI+.16,f:40})],[21.55,.4,b=>({v:[-1.2+.9*(b-21.6),9.0,8.6-.8*(b-21.6)],n:[.35,10.1,-.6],l:PI-.14+.05*Math.sin(b*40)*gale(gio(b)),f:39})],
 [22.95,.95,b=>{const y=goc(Math.min(gio(b),BICH-.001)).y;return{v:[-3.2,mix(1.6,y+2.4,.6),11],n:[-.4,y+3.3,-.5],l:-.1*Math.sin((b-23)*2),f:46}}],[24.95,.4,cam([2.2,2.0,11.5],[-.5,4.6,-.3],42,.1)],
 // đối đầu
 [25.6,.6,cam([9.8,1.7,9.2],[1.0,3.0,3.8],46,-.07)],[26.55,.4,cam([.6,4.9,7.2],[-.55,5.25,-.1],32,.06)],[27.15,.4,cam([4.6,3.1,15.6],[1.0,3.2,3.5],38,-.08)],
 // ĐUA
 [27.65,.6,DU(.2,13.4,3.6,48,4.0,.2)],[29.3,.65,DU(b=>.62+.3*em((b-29.6)/.9),10.6,2.2,52,4.0,.3)],[30.5,.5,DU(b=>1.0-.5*em((b-30.9)/.7),9.4,2.5,54,3.4,.2)],[31.6,.6,DU(-.38,12.4,5.8,52,3.9,.3,.5)],[32.75,.5,DU(b=>1.0-.35*(b-32.8),11.2,2.8,52,4.0,.2,.6)],[33.7,.6,b=>{const k=kd(sD(gio(b)),K2),h=k.p.clone().addScaledVector(k.u,4.4);return{v:[h.x+3.4,h.y+2.2,Math.min(16,h.z+8.8)],n:[h.x+.2,h.y-.2,h.z],l:0,f:54,up:YY.clone().lerp(k.u,.45).normalize().toArray()}}],[34.75,.55,DU(-.3,12.4,5.0,52,3.9,.3,.5)],[35.75,.5,DU(-.5,12.0,1.6,52,4.1,.2,.6)],
 // cú nhảy, cả phòng lơ lửng
 [36.5,.7,b=>{const p=bayO(b),a=azB(cl(gio(b),BAY,HAT))-.42;return{v:[p[0]+12.4*Math.sin(a),Math.min(11,p[1]*.75+mix(1.6,5.0,em((b-37)/2.2))),p[2]+12.4*Math.cos(a)],n:[p[0]+.95*Math.cos(a),p[1]+4.3,p[2]-.95*Math.sin(a)],l:.16*Math.sin((b-36.5)*1.6),f:44}}],
 [39.55,.45,cam([-2.4,2.2,14.5],[-.4,4.4,-.8],44,.1)],[40.2,.75,b=>({v:[1.0,3.6,17.5],n:[mix(-.2,1.4,em((b-40.2)/1.5)),mix(8.0,3.6,em((b-40.4)/1.5)),mix(0,5,em((b-40.2)/1.5))],l:-.06,f:40})],[41.8,.4,cam([1.2,2.9,16.4],[1.45,3.6,4.6],34,0)],
 // im đúng một giây rồi lao vào mắt
 [44,.36,b=>({v:[1.85,3.6,12.7-.5*(b-44)],n:[1.75,3.42,5.4],l:.05,f:33})],[45.15,.5,b=>({v:[.7,6.3,3.6-.6*(b-45.2)],n:[GX+1.0,6.35,-3.9],l:-.05,f:34})],[46.15,.55,b=>({v:[GX+1.1+.25*Math.sin(b*5),6.1,3.2-1.6*em((b-46.3)/1.4)],n:[GX+1.0,6.2,-3.9],l:.1*Math.sin(b*7)*hutG(b),f:mix(42,56,hutG(b))})],
 [46.95,.4,b=>({v:[7.2-.5*(b-47),4.4,13.6],n:[.5,4.8,1.1],l:.09*Math.sin(b*8)*hutG(b),f:38})],[47.85,.4,cam([1.6,7.0,8.4],[.0,4.8,-3.2],36,.12)],[48.5,.6,cam([-2.4,5.6,7.4],[-.35,2.9,-2.3],34,-.1)],
 [49.7,.45,cam([-5.6,4.1,10.4],[1.3,3.4,4.4],34,.05)],[50.3,.6,b=>{const g=goc(gio(b));return{v:[.3,5.5,-4.0],n:[g.x-.2,g.y+3.5,g.z],l:-.08,f:44}}],[51.35,.55,cam([-4.4,5.2,9.6],[1.05,3.3,-1.3],33,.07)],
 // tua ngược: máy quay vòng ngược quanh phòng
 [53.1,.6,b=>{const a=.3-1.2*em((b-53.2)/3.3);return{v:[.2+17*Math.sin(a),mix(3,7,em((b-53.2)/3)),-1+17*Math.cos(a)],n:[.3,5.0,-1.4],l:.12*Math.sin((b-53.2)*1.9),f:40}}],
 [56.45,.45,cam([4.4,4.6,8.2],[2.2,3.9,-.4],32,-.08)],[57.35,.6,b=>({v:[-.2,3.0,10.5],n:[2.2,goc(Math.min(gio(b),58.55)).y+3.5,-1],l:.1,f:38})],[58.55,1.1,b=>({v:[2.7,5.5,5.8-1.0*em((b-58.8)/1.1)],n:[2.45,6.0,-2.4],l:.05,f:42})],
 // BEEE
 [59.93,.3,b=>({v:[.6,4.0,16.2+.5*(b-60)],n:[1.2,5.0,-1.8],l:-.05,f:38})],[61.05,.45,cam([-3.4,4.6,9.4],[.65,4.5,-2.0],46,.14)],[62.1,.45,cam([7.4,7.6,7.4],[1.2,4.4,-2.2],44,-.15)],[63.15,.5,cam([1.4,3.6,11.4],[.75,4.7,-2.0],44,.08)],[64.2,.7,b=>({v:[1.5,5.2,8.6-.4*(b-64.2)],n:[1.1,4.9,-2.4],l:0,f:38})],
 [65.94,.3,cam([3.6,5.0,10.6],[1.6,5.0,-2.4],38,-.12)],[66.9,.9,b=>({v:[-1.6,3.6,11.4],n:[mix(1.8,.2,em((b-67.2)/1.8)),mix(5,3.2,em((b-67.2)/1.8)),-2.2],l:.14*em((b-67)/2),f:38})],
 // đồng hồ nảy khắp phòng
 [68.95,.45,dhTheo(-1.2,-2.4,10.4,46,-.1,.7)],[70.3,.5,dhTheo(1.6,.4,9.4,44,.12)],[71.6,.5,dhTheo(-2.0,1.0,9.8,44,-.08,.8)],[73.0,.5,dhTheo(2.4,-1.0,10.0,46,.12,.8)],[74.5,.5,dhTheo(1.8,-1.2,9.6,46,-.12,.85)],[76.0,.5,dhTheo(-1.8,.8,10.6,46,.1,.8)],[77.4,.6,dhTheo(-1.6,-.6,11.6,42,-.06,.75)],[78.6,1.3,S0]];
const RUNG=[[TUTAT,.12],[KINH,.18],...DAP.map((d,i)=>[d[0],.12+.012*i]),[NEN,.5],[NHUN[0],.2],[KET,.45],[BICH,.55],[DUA,.3],[HAT,.55],[DAPD,.35],[LENTU,.12],[TACH,.3],[NGA,.35],[71.5,.15],[73,.12],[74.5,.18],[76,.12],[77.5,.12],...[...Array(10).keys()].map(i=>[BE[0]+i*.5,.16])];
const NV=V(),NU=V(),NF=V(),NR=V();
function cuaMay(b){let c=TH[0][2](b);c={v:[...c.v],n:[...c.n],l:c.l,f:c.f,up:c.up||[0,1,0]};for(let i=1;i<TH.length;i++){const[a,d,f]=TH[i];if(b<a)break;const k=em((b-a)/d);if(k>=1&&i+1<TH.length&&b>=TH[i+1][0]+TH[i+1][1])continue;const s=f(b),u=s.up||[0,1,0];for(let j=0;j<3;j++){c.v[j]=mix(c.v[j],s.v[j],k);c.n[j]=mix(c.n[j],s.n[j],k);c.up[j]=mix(c.up[j],u[j],k)}c.l=mix(c.l,s.l,k);c.f=mix(c.f,s.f,k)}
  if(b>DUA-.2&&b<BAY+.3){c.v[0]=cl(c.v[0],-10.6,10.6);c.v[2]=cl(c.v[2],-3.5,16);c.v[1]=cl(c.v[1],.8,11.6)}
  let sh=0,s2=0;for(const[q,m]of RUNG){const x=e0(b,q);if(x>0&&x<.7){const g=m*Math.exp(-x*8)*Math.min(1,x*60);sh+=g*Math.sin(x*52);s2+=g*Math.cos(x*41)}}
  NF.set(c.n[0]-c.v[0],c.n[1]-c.v[1],c.n[2]-c.v[2]).normalize();NU.set(...c.up);NR.crossVectors(NF,NU).normalize();NU.crossVectors(NR,NF);NV.copy(NU).multiplyScalar(Math.cos(c.l)).addScaledVector(NR,Math.sin(c.l));
  const D=Math.hypot(c.n[0]-c.v[0],c.n[1]-c.v[1],c.n[2]-c.v[2]);return{nhin:[c.n[0]+NR.x*s2*.6,c.n[1]+sh,c.n[2]],vi:[c.v[0]+NR.x*s2*.4,Math.max(.7,c.v[1]+sh*.6),c.v[2]],up:NV.toArray(),fov:c.f,khau:nh(b,NEM,8.7)?.02:.05*Math.min(1,D/16),toi:.1,sang:[mix(c.n[0],0,.3),cl(c.n[2],-2,9)]}}
// ---------- Hình nổ quanh cú va
const dhP=(y=1.3)=>b=>{const o=dhO(gio(b));return[o.x,o.y+y,o.z]},dauP=(x=0,y=0,z=0)=>()=>{P1.set(x,y,z).applyMatrix4(DE.dau.matrixWorld);return P1.toArray()},giP=(x,y,z)=>()=>P1.set(x,y,z).applyMatrix4(GI.matrixWorld).toArray();
const lum=d=>[GX+d[1],2.9,GZ+d[2]];
const F=[{b:TAT[0],k:'khoi giot',p:[3.6,4.3,-2.2],s:.7,d:.36,t:'HỤT',m:'#8ef0ff',dx:.3,dy:1.0,c:1.2},{b:TAT[1],k:'giot vong',p:[3.4,4.8,-2],s:.6,d:.34,t:'VÈO',m:'#fff6e0',dx:-2.2,dy:1.5,c:1.2,g:-.14},{b:TAT[2],k:'tia vong',p:[2.45,4.0,-1.9],s:.62,d:.32,m:'#ffd23f'},{b:3.72,k:'sao',p:[2.45,4.6,-1.9],s:.6,d:.45},
 {b:LENDAU,k:'tia',p:[DX,6.1,-1.9],s:.5,d:.3},{b:TUTAT,k:'tia sao khoi',p:[DX,5.9,-1.7],s:1.0,d:.5,t:'BỐP',m:'#ffd23f',dy:1.6,dx:1.0,c:1.9},{b:FOOT,k:'khoi',p:[GX+2.2,2.7,3.3],s:.5,d:.35},{b:NEM+.05,k:'vong',p:[GX+2.2,4.6,3.2],s:.5,d:.3},
 {b:DUNGD,k:'khoi',p:[DX,2.2,-1.5],s:.9,d:.4},...DAP.map((d,i)=>({b:d[0],k:['tia khoi','sao vong','tia giot','vong khoi','sao tia'][i%5],p:lum(d),s:.62+.03*i,d:.32,m:['#ffd23f','#8ef0ff','#ff8fa8','#fff6e0','#b9f28a'][i%5],...(i==0?{t:'BỤP',dy:1.7,dx:1.2,c:1.2}:i==3?{t:'HỤT',m:'#8ef0ff',dy:1.7,dx:-1.6,c:1.2,g:-.2}:i==5?{t:'BỘP',m:'#ff8fa8',dy:1.8,dx:1.5,c:1.3}:i==11?{t:'BỤP',dy:1.8,dx:1.5,c:1.4}:{})})),
 {b:NEN,k:'tia sao vong khoi',p:[DX+.5,2.8,.6],s:1.7,d:.6,n:2,t:'BÙM',m:'#ff5d7d',v:'#fff6e0',dy:3.4,dx:1.6,c:2.6},{b:LENTRAN,k:'tia khoi',p:[2.7,TRAN-.5,-.3],s:.7,d:.36},{b:NHUN[0],k:'khoi vong',p:[DX,2.2,0],s:1.1,d:.42},{b:KET,k:'tia khoi sao',p:[DX,TRAN-.9,.4],s:1.4,d:.55,m:'#fff6e0',t:'CỐP',v:'#5a2f86',dx:-1.4,dy:2.8,c:1.7},
 {b:21.1,k:'vong',p:[1.4,TRAN-1.4,0],s:.5,d:.4,m:'#ffd23f'},{b:THOI,k:'vong tia',p:[1.3,TRAN-1.6,.2],s:.8,d:.5,n:2,m:'#ffd23f',t:'REEENG',dy:3.0,dx:-.8,c:1.55},{b:22.1,k:'vong',p:[1.3,TRAN-1.6,.2],s:.8,d:.45,n:2,m:'#ff8fa8'},{b:22.6,k:'vong giot',p:[.6,TRAN-1.6,.6],s:.9,d:.45,n:2,m:'#ffd23f'},{b:ROI,k:'khoi tia',p:[DX,TRAN-.5,.6],s:1.5,d:.55,m:'#ffe6d3',mk:'#ffe0c8'},
 {b:BICH,k:'tia khoi vong sao',p:[DX,2.3,.9],s:1.7,d:.6,n:2,t:'RẦM',m:'#ffd23f',v:'#3a1d3f',dx:2.2,dy:1.8,c:1.9},{b:25.5,k:'khoi',p:[2.6,.3,7],s:.5,d:.3},...[26.1,26.75,27.4].map((c,i)=>({b:c,k:'khoi',p:[GX+2.5,.4,3.9],s:.55,d:.35,mk:'#e6d5ff'})),{b:27.45,k:'khoi',p:giP(1.2,2.2,3.9),s:.5,d:.4,mk:'#ffffff'},{b:27.45,k:'khoi',p:giP(-1.2,2.2,3.9),s:.5,d:.4,mk:'#ffffff'},
 {b:DUA,k:'tia vong khoi',p:giP(0,1,3.8),s:1.4,d:.5,n:2},...[...Array(16).keys()].map(i=>({b:DUA+.25+i*.5,k:'khoi',p:giP(i%2?1.9:-1.9,.2,-3.6),s:.8,d:.5,mk:'#e9dcff'})),{b:30.6,k:'sao tia',p:[6.8,6.4,12.3],s:1.0,d:.5},{b:32.0,k:'tia khoi',p:giP(2.3,.2,2),s:1.0,d:.45},{b:34.6,k:'tia khoi',p:giP(-2.3,.2,2),s:1.0,d:.45},{b:BAY,k:'khoi vong tia',p:giP(0,.2,-1),s:1.6,d:.6,n:2},
 {b:HAT,k:'tia khoi vong sao',p:[GX,1.4,3.9],s:2.0,d:.6,n:2,t:'KÉÉÉT',m:'#ff8fa8',v:'#3a1d3f',dy:-.5,dx:.4,c:3.0},{b:DAPD,k:'khoi vong',p:[1.75,.4,6.2],s:1.1,d:.5},{b:48.3,k:'khoi vong',p:[GX+1.0,6.2,-3],s:.6,d:.4,mk:'#ffffff'},{b:CHUI,k:'khoi',p:[-.3,2.8,-1.2],s:.7,d:.4},{b:CHOC,k:'vong tia',p:[.2,3.6,-1.6],s:.3,d:.35},
 {b:YT,k:'tia sao',p:dauP(0,1.9,0),s:.7,d:.5,t:'TING',m:'#8ef0ff',dy:1.0,dx:1.2,c:1.1},{b:LENTU,k:'khoi tia',p:[TUX,2.5,-1.5],s:.8,d:.4},
 ...[...Array(10).keys()].map(i=>({b:BE[0]+i*.5,k:i%3==0?'vong tia':'vong',p:dauP(0,-.5,1.6),s:.55+.04*i,d:.62,n:3,no:1.5,z:0,m:['#ffd23f','#8ef0ff','#ff8fa8'][i%3],h:[-.8,-.42+.2*(i%2),-.2],xa:4.6})),
 {b:TACH,k:'tia sao vong',p:dauP(-.3,-.3,1.5),s:1.0,d:.5,t:'TÁCH',m:'#ff5d7d',v:'#fff6e0',dy:2.4,dx:1.9,c:1.7},{b:NGA,k:'khoi tia vong',p:[.1,2.4,-1.0],s:1.4,d:.55,n:2,t:'BOING',m:'#b9f28a',dy:.6,dx:2.2,c:1.6},{b:70.4,k:'tia sao',p:dhP(),s:.8,d:.4,t:'KENG',m:'#ffd23f',dx:-1.9,dy:.8,c:1.1},{b:71.5,k:'vong tia',p:dhP(),s:.8,d:.4},{b:NGOI,k:'khoi',p:[DX,3,-1.2],s:.8,d:.4},{b:73,k:'khoi vong',p:dhP(.3),s:.8,d:.4,t:'BỤP',m:'#ff8fa8',dx:1.8,dy:.9,c:1.1},{b:74.5,k:'vong tia',p:dhP(.2),s:.9,d:.45,n:2,m:'#8ef0ff',t:'BÙM',dx:1.7,dy:1.8,c:1.3},{b:76,k:'tia khoi',p:dhP(),s:.8,d:.4},{b:77.5,k:'vong khoi sao',p:dhP(.2),s:.8,d:.42},{b:VETU,k:'tia khoi',p:[NN[0],2.6,-1.6],s:.7,d:.28}];
// ---------- Chữ BEEE bật ra xếp hàng trên sàn, bị tắt thì đổ như đô mi nô
const HANG=[...'BEEEEEE'];
function datChuB(b,cq){CHUB.forEach((o,i)=>{const s=BE[0]+.05+i*.5,vao=(b-s)/.75,ra_=TACH+.5+i*.13;o.visible=vao>0&&b<ra_+1.2;if(!o.visible)return;const u=cl(vao);DE.root.updateMatrixWorld();P1.set(0,-.5,1.7).applyMatrix4(DE.dau.matrixWorld);P2.set(-1.72+i*.53,MAT+.72+.75*(i%2?0:0),GZ+1.0+.12*(i%2));P1.lerp(P2,em(u*.4+u*u*.6));P1.y+=4*1.9*u*(1-u)+(u>=1?.35*Math.abs(Math.sin(b*PI*2+i*.7))*reo(b):0);const n=em((b-ra_)/.45);P1.y-=.5*n;P1.z-=.3*n;o.position.copy(P1);o.rotation.set(-1.45*n,0,(1-u)*(5+i)+.1*Math.sin(b*V2+i)*reo(b));const k=1.08*(.25+.75*u)*(1+.3*Math.exp(-Math.max(0,(b-s-.75))*6)*(u>=1?1:0))*(1-em((b-ra_-.75)/.4));o.scale.setScalar(Math.max(.001,k))})}
let ct;
function dat(t,i=0){const br=vong(t)/B,b=gio(br),gh=i%3;lechLong();ct=cuaMay(br);datGiuong(b);datDe(b,gh);datDH(b,gh);datGoi(b,ct,br);datDia(b);P3.set(0,1.02,.35).applyMatrix4(DH.root.matrixWorld);const hP=P3.clone();datLV(b,hP);datDo(b,hP);datRem(b,reo(b)*(.55+.2*Math.sin(b*V2*2))+.4*cg(b,TUA[0]+.2,TUA[1],1,1.2)*Math.sin(b*4)**2+.5*dua(b)*(.6+.4*Math.sin(b*3)),hutG(b)*.92,hP);
  BAN.visible=nh(b,27,31.8);const h=cl((phutM(b)-360)/120);TROI.u.h.value=h;TROI.nang.position.set(1.0+.5*h,9.6-2.2*h,TUONG+.03);TROI.nang.material.color.set('#ff9a4c').lerp(CC.set('#ffe2a0'),h);TROI.nang.material.opacity=.28+.1*h;
  const n1=nh(b,CHUI+.8,BE[0])||nh(b,TACH+.8,NGA),n2=b>=NGOI+.5||b<.12,k=.5-.5*Math.cos(b*PI);HOI[0].visible=n1;if(n1){P1.set(.28,1.12,.5).applyMatrix4(DH.root.matrixWorld);HOI[0].position.copy(P1);HOI[0].scale.setScalar(.1+.34*k)}HOI[1].visible=n2&&b>70;if(HOI[1].visible){P1.set(.24,-.16,1.55).applyMatrix4(DE.dau.matrixWorld);HOI[1].position.copy(P1);HOI[1].scale.setScalar(b>VETU-.05?.44+3*(b-VETU+.05):.1+.34*k);HOI[1].visible=b<VETU+.15}
  M4.lookAt(P1.set(...ct.vi),P2.set(...ct.nhin),P3.set(...ct.up));const cq=new T.Quaternion().setFromRotationMatrix(M4);P1.set(0,.05,.3).applyMatrix4(DE.dau.matrixWorld);datNo(F,br,B,cq,ct,P1.clone());datChuB(b,cq);return ct}

// ---------- Lớp phẳng: giờ và vạch tốc độ
const chuG=m=>`${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`,VT=[[.5,1.0,.5],[7.75,8.2,.9],[15.55,16.3,.8],[18.3,19.8,.9],[27.9,29.4,1],[30.4,31.6,.8],[33.6,34.9,.8],[36.4,37.1,.9],[40.05,41.2,.7],[44,44.4,1],[46.3,47.7,.9],[59.9,60.6,1],[65.9,66.3,.8],[69,69.8,.8]];
function veChu(t){const x=may.lop,b=vong(t)/B;x.clearRect(0,0,1080,1920);
  for(const[a,c,m]of VT)if(nh(b,a,c)){const k=m*cg(b,a,c,.12,.25),sd=Math.floor(b*15);for(let i=0;i<46;i++){const g=(i+rnd(sd*7+i))/46*V2,r=760+330*rnd(sd*3+i*5),l=300+520*rnd(sd+i*9),d=(5+12*rnd(sd*5+i))*k,X=Math.cos(g),Y=Math.sin(g);x.fillStyle=`rgba(255,255,255,${.5*k})`;x.beginPath();x.moveTo(540+X*r,960+Y*r*1.25);x.lineTo(540+X*(r+l)-Y*d,960+Y*(r+l)*1.25+X*d);x.lineTo(540+X*(r+l)+Y*d,960+Y*(r+l)*1.25-X*d);x.fill()}}
  const m=phut(b);let c=0;for(const g of GIO)if(b>=g[0])c=g[0];const lui=nh(b,...TUA),e=(b-c)*B,to=1+(b<TUA[0]&&b>.9?.22*Math.exp(-e*9)*Math.cos(e*24):0)+(nh(b,HAT,TUA[0])?.24*(1-em((b-51)/2)):0)+(lui?.08*Math.sin(b*40):0)+.08*reo(b)*Math.sin(b*V2*4),tre=cl((m-420)/50);
  x.save();x.translate(540,288);x.scale(to,to);x.rotate((b>.9&&b<TUA[0]?.07*Math.exp(-e*7)*Math.sin(e*30)*(Math.floor(c*4)%2?1:-1):0)+.03*reo(b)*Math.sin(b*V2*8));x.textAlign='center';x.lineJoin='round';x.font='400 158px Dela';const s=chuG(m);x.lineWidth=34;x.strokeStyle='#3a1d3f';x.strokeText(s,0,58);x.fillStyle=lui?'#8ef0ff':tre>0?`rgb(255,${Math.round(mix(246,92,tre))},${Math.round(mix(224,78,tre))})`:'#fff6e0';x.fillText(s,0,58);x.restore()}
window.soPhu=t=>{const b=vong(t)/B;return nh(b,DUA-.4,HAT+2)||nh(b,NEN-.2,ROI)||nh(b,NGA,79)?10:9};
window.seek=(t,n=8,so=0)=>{veChu(t);may.chup(t,n,dat,.6/60,so)};
window.ready=(async()=>{const m=san(window.NHO?{w:540,h:960}:{w:1080,h:1920});await taiPhong('phong/dela.ttf','Dela');datMay(m);phong();taoDo();taoGiuong();taoTu();taoDia();
  const soc=ve(512,512,(x,w)=>{x.fillStyle='#fff';x.fillRect(0,0,w,w);x.fillStyle='#ff8fa8';for(let i=0;i<8;i++)x.fillRect(i*64,0,32,w)}),cham=ve(512,512,(x,w)=>{x.fillStyle='#7db7f2';x.fillRect(0,0,w,w);x.fillStyle='#fff';for(let j=0;j<7;j++)for(let i=0;i<9;i++){x.beginPath();x.arc(i*64+(j%2)*32,j*80+16,13,0,7);x.fill()}});
  GOI=[taoGoi(nhua('#fff0dc',{roughness:.9}),3.1,2.0,.8),taoGoi(new T.MeshStandardMaterial({map:soc,roughness:.9})),taoGoi(new T.MeshStandardMaterial({map:cham,roughness:.9}))];
  DE=deBong({do:{ao:'#1b1722',in:'#ffd23a',quan:'#6f9fe6'}});the.add(DE.root);DH=taoDH();taoLV();const mv=nhua('#5a2f2a',{roughness:.6});VACH=[vach(mv)];VAID=bong(new T.Mesh(new T.PlaneGeometry(1,1,14,12),nhua('#e8203f',{roughness:.7,side:T.DoubleSide})));VAID.frustumCulled=false;the.add(VAID);
  HOI=[0,1].map(()=>{const o=new T.Mesh(new T.SphereGeometry(1,28,20),new T.MeshStandardMaterial({color:'#dff4ff',transparent:true,opacity:.55,roughness:.05,envMapIntensity:3}));the.add(o);return o});taoNo(F);CHUB=HANG.map((c,i)=>{const o=chuNo(c,['#ffd23f','#8ef0ff','#ff8fa8','#b9f28a'][i%4],'#3a1d3f',9);the.add(o);return o});
  window.suKien={B,dai:DAI,TAT,LENDAU,TUTAT,FOOT,NEM,KINH,LAN,DUNGD,DAP:DAP.map(d=>d.slice(0,2)),NEN,LENTRAN,NHUN,KET,DI,HET,THOI,ROI,BICH,VAI,DUA,BAY,HAT,DAPD,MAT_,NGAP,CHUI,NHIN,DIB,CHOC,TUA,YT,LENTU,HIT,BE,TAY,IM,TACH,DO,NGA,NGOI,VETU,BI:BI.map(r=>[r[0],r[1]]),TH:TH.map(r=>[r[0],r[1]]),GIO:GIO.map(g=>g[0])}})();
