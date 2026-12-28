// Tập 5 "5 phút nữa": bảng truyện sống. 120 nhịp/phút, 80 nhịp = 40 giây = 2400 khung, một cú máy, khung cuối nối khung đầu.
// Đồng hồ rủ cả phòng thành ban nhạc để gọi Bé Dê dậy. Nhạc có trước (nhac-de-5phut.py), mọi động tác ở đây đọc nhịp từ nhip-5phut.json nên hình và tiếng không lệch được.
import {T,cl,mix,em,ra,rnd,lx,kenh,san,nhua,bong,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';import NH from './nhip-5phut.json';
import {PI,V2,V,GX,GZ,MAT,NW,TUONG,may,the,GI,CH,CHG,NE,NEG,TROI,LVM,LV,datMay,ve,them,taoDH,taoGoi,taoLV,phong,taoGiuong,datRem,taoNo,datNo} from './baothuc-do.js';
import {TDX,TDZ,TDY,TKX,TKZ,TKY,CUAX,LIX,LIY,DB,DEP,TK,TD,AM,GA,GO,BL,BC,LC,CUA,LI,CC,BOT,BG,HOP,taoDoDien} from './5phut-do.js';
const B=.5,N=80,DAI=N*B,vong=t=>((t%DAI)+DAI)%DAI,nh=(b,x,y)=>b>=x&&b<y,cg=(b,a,c,v=.3,r=.3)=>em((b-a)/v)*(1-em((b-c+r)/r)),e0=(b,c)=>(b-c)*B,dl=(b,c,f=6,k=22)=>b<c?0:Math.exp(-e0(b,c)*f)*Math.sin(e0(b,c)*k);
const bac=(P,b)=>{let v=P[0][1];for(const[a,x]of P)if(b>=a)v=x;return v},kf=(P,b)=>{if(b<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(b<P[i][0])return mix(P[i-1][1],P[i][1],em((b-P[i-1][0])/(P[i][0]-P[i-1][0])));return P[P.length-1][1]};
function KV(ds){const P={};for(const k in ds){const s=ds[k];P[k]={f:s.f||3,z:s.z??.5,p:t=>bac(s.p,vong(t-8)/B),da:(s.da||[]).flatMap(([a,v])=>[[a*B+8-DAI,v],[a*B+8,v]]).filter(a=>a[0]>=0).sort((x,y)=>x[0]-y[0])}}const o=kenh(DAI+8.1,P),r={};for(const k in o)r[k]=b=>o[k](vong(b*B)+8);return r}
// ---------- Mốc, trùng tên với file nhạc
const {DAP,MAY,BANG,GOI_HOI,TAT,THA,VIEC,DI,DANG,NAM,LICH,NHINLICH,NHINMAY,BICH,LEN,VAN,DO,NGA,CHUI,MO}=NH,CHAN=NH.chan,GOI4=NH.goi;
const DAPS=34,AOG=39,DAYC=41,GIAYD=43.5,BLD=45,HOI_=46.2,VE=[76.2,76.7,77.2,77.7,78.2],DEX=-.55,SAN=[GX,0,6.6],CUAD=[7.9,0,-1.2];
// ---------- Nhịp gõ: cú gần nhất trước b, cách bao lâu, cú kế còn bao lâu (giây)
const tim=L=>{const Q=L.map(x=>Array.isArray(x)?x:[x,0]);return b=>{let i=-1;while(i+1<Q.length&&Q[i+1][0]<=b+1e-6)i++;return{i,m:i<0?0:Q[i][1],e:i<0?9:e0(b,Q[i][0]),n:i+1<Q.length?-e0(b,Q[i+1][0]):9,mn:i+1<Q.length?Q[i+1][1]:0}}};
const gDen=tim(NH.den),gTra=tim(NH.TRA),gGo=tim(NH.GO),gDep=tim(NH.dep),gNgan=[0,1,2].map(k=>tim(NH.ngan.filter(x=>({0:0,3:1,5:2,7:2})[x[1]]==k))),gGa=tim(NH.ga),gAm=tim(NH.am),gSao=tim(NH.sao),gChan=tim(CHAN);
const tat=(g,k=9)=>Math.exp(-g.e*k),phach=(co,k)=>b=>{const i=Math.floor(b),f=b-i,u=cl((f-.87)/.13);return Math.max(co(i)?Math.exp(-f*k):0,co(i+1)?u*u:0)},nhun=phach(i=>nh(i,34,54)||(nh(i,12,28)&&i!=23),3.5),nhunDH=phach(i=>(nh(i,12,28)&&i!=23)||nh(i,34,58),4),nhunTK=phach(i=>(nh(i,20,28)&&i!=23)||nh(i,32,58),4),nhunL=phach(i=>LAC.includes(i),4);   // cú nhún: xuống trong 4 khung cuối trước phách, chạm đáy đúng phách, không nhảy bậc                     // nhún chung theo phách
const LAC=[48,49,50,51],lac=b=>{let v=0;LAC.forEach((c,i)=>{v=mix(v,i%2?1:-1,em((b-c+.22)/.24))});return v*(1-em((b-51.7)/.4))};   // động tác chung cả phòng: nghiêng trái, phải, trái, phải
// ---------- Đi bằng cách nhảy: L=[[bắt đầu,tới nơi,x,y,z,cao,số bước]], phần tử đầu là chỗ ở
const diem=(L,b)=>{let i=0;while(i+1<L.length&&b>=L[i+1][0])i++;const c=L[i],a=L[Math.max(0,i-1)];if(i==0)return{x:c[2],y:c[3],z:c[4],bay:0,e:9,h:0};const u=cl((b-c[0])/(c[1]-c[0]));if(u>=1)return{x:c[2],y:c[3],z:c[4],bay:0,e:e0(b,c[1]),h:c[5]};const n=c[6]||1,f=(u*n)%1,v=mix(u,em(u),.4);return{x:mix(a[2],c[2],v),y:mix(a[3],c[3],n>1?em(u*1.6-.3):u)+c[5]*4*f*(1-f),z:mix(a[4],c[4],v),bay:1,f,u,e:9,h:c[5],hx:c[2]-a[2],hz:c[4]-a[4]}};
const dap=o=>o.bay?.16*Math.sin(PI*o.f)-.04:o.e<.5?-.32*Math.min(1,o.h*.8)*Math.exp(-o.e*9)*Math.cos(o.e*22):0;            // giãn khi bay, bẹp khi đáp
const NHA={dh:[2.9,TDY,-2.35],db:[4.95,TDY,-2.85],ga:[TKX-1.0,TKY,-2.7]};
const LDH=[[0,0,...NHA.dh],[15.35,16,3.4,0,4.0,1.4,1],[19.3,20.3,-3.6,0,1.1,1.5,2],[27.6,28.4,-2.15,2.1,1.9,1.6,1],[32,33.4,-3.7,0,3.4,3.2,1],[46.4,48,-3.4,0,4.4,.7,2],[52,54.6,3.1,0,-.6,.9,4],[60.4,61.6,5.5,0,.3,.5,2],[LEN+.5,LEN+3,...NHA.dh,.75,3],[74,74.5,1.15,2.35,-2.35,1.3,1],[77.4,78.2,...NHA.dh,1.7,1]];
const LDB=[[0,0,...NHA.db],[27.8,28.6,3.2,0,1.6,1.6,1],[32,33.4,3.6,TDY,-2.6,3,1],[46.2,47.8,1.95,0,4.2,1.0,2],[52.2,55,4.55,0,-1.1,.8,4],[60.6,61.8,6.0,0,-2.6,.4,1],[LEN+1.2,LEN+4,...NHA.db,.7,3],[72.5,73,1.0,2.2,2.3,1.6,1],[76.4,77.2,...NHA.db,2.2,1]];
const LGA=[[0,0,...NHA.ga],[27.7,28.5,2.75,TDY,-1.95,2.4,1],[32,33.6,TKX-1.0,TKY,-2.7,2.6,1],[52,52.1,TKX-1.0,TKY,-2.7,0,1],[53,55.2,1.9,0,.9,.8,3],[60.4,61.8,4.3,0,2.3,.5,2],[LEN+.3,LEN+4.4,-1.0,0,4.6,.55,6],[73.5,74,-2.45,2.3,-2.3,1.8,1],[76,76.7,...NHA.ga,1.8,1]];
const LDE=[-1,1].map((s,i)=>[[0,0,3.0+.6*s,0,-.6,0,1],[15.3+.1*i,16,-.4+.8*s,0,6.0,.7,1],[27.8,28.4,-.2+.75*s,0,5.6,.5,1],[32,33,s<0?-3.0:1.4,0,5.8,1.6,1],[44.8,45.8,GX+2.1*s,0,7.3,.8,1],[52,55,3.4+.6*s,0,1.0,.5,5],[60.5,61.8,6.2+.55*s,0,2.4,.4,2],[LEN+.5,LEN+4.2,3.0+.6*s,0,-.6,.4,6],[73+.12*i,73.5,-.9+.75*s,2.35,1.2,1.8,1],[75.4+.1*i,76.2,3.0+.6*s,0,-.6,1.6,1]]);
const LTK=[[0,0,TKX,0,TKZ],[45.9,47.9,GX,MAT+.05,-.4,1.6,2],[53,53.1,TKX,0,TKZ,0,1]];
// ---------- Bé Dê ở đâu
function goc(b){if(b<THA||b>=NGA+.35)return{x:DEX,y:1.1-1.5*cg(b,27.35,32.1,.4,.1),z:-1.6,nam:1};
  if(b<DAPS){const u=(b-THA)/(DAPS-THA);return{x:mix(DEX,SAN[0],u),y:mix(1.2,0,u)+4*4.6*u*(1-u),z:mix(-1.6,SAN[2],u),rx:V2*em(u*1.05),pv:2.8,bay:1}}
  if(b<DI){const n=cl((b-42.95)/(GIAYD-42.95));return{x:SAN[0],y:4*1.5*n*(1-n),z:SAN[2],ry:V2*2*em((b-38)/1.05),nhay:n>0&&n<1}}
  if(b<DANG){const u=(b-DI)/2;return{x:mix(SAN[0],CUAD[0],em(u)),y:.35*Math.abs(Math.sin(u*PI*4)),z:mix(SAN[2],CUAD[2],em(u)),ry:.6*cg(b,DI,DANG,.4,.5),buoc:u*4}}
  if(b<69)return{x:CUAD[0],y:0,z:CUAD[2]};
  const Z1=[3.0,0,.9];if(b<71.2){const u=(b-69)/2.2;return{x:mix(CUAD[0],Z1[0],u),y:.07*Math.abs(Math.sin(u*PI*5)),z:mix(CUAD[2],Z1[2],em(u)),ry:-1.0*em(u*4),buoc:u*5,le:1}}
  const u=cl((b-71.2)/(NGA+.35-71.2)),a=1.5*Math.pow(cl(u*1.35),2.2);return{x:Z1[0]-1.7*u,y:2.2*em(u*1.6)*(u<.75?1:1-.35*em((u-.75)*4)),z:mix(Z1[2],-.6,u),ry:-1.0*(1-em(u*2)),rz:a}}
// ---------- Nệm và chăn
const SONG=[[DAP,.3,-2.2,.35],[THA,.3,-1.4,1.0],[NGA,.4,-1.4,1.1],...CHUI.map((c,i)=>[c,[.4,0,-1.5,2.0][i],[2.6,1.4,-2.0,-2.1][i],.35]),...VE.map((c,i)=>[c-.8+(i==0?.4:0),[.0,-1.5,.4,0,2.0][i],[1.4,-2,2.6,0,-2.1][i],.22])];
function nem(x,z,b){let y=0;for(const[c,sx,sz,A]of SONG){const e=e0(b,c);if(e<=0||e>1.6)continue;const r=Math.hypot(x-sx,z-sz);y+=A*em(e/.075)*(-Math.exp(-r*r*.55)*Math.exp(-e*5)*Math.cos(e*17)*1.1+.5*Math.exp(-e*3.2)*Math.sin(Math.min(0,r*2.3-e*13))*Math.exp(-r*.32)*cl(e*8))}return y}
const dap_=b=>b<THA?1:b<NGA?1-em((b-THA)/.5):em((b-NGA)/.25),trum=b=>nh(b,NGA-.2,74)?em((b-NGA+.28)/.36)*(1-em((b-72.9)/.7)):0,phong_=b=>b<27?0:nh(b,31,THA+.1)?em((b-31)/1)*.8:0,hit=b=>Math.sin(b*PI/2);   // người dưới chăn, trùm kín đầu, phồng trước khi nổ, thở (4 nhịp)
function chan(s,k,b,o){const f=1.98,r=.36,q=Math.abs(s),sg=Math.sign(s)||1,D=dap_(b),TR=trum(b),z=mix(mix(mix(.6,-1.45,D),-3.9,TR),3.2,k);let x,y,nx=0,ny=1;
  if(q<f){x=s;y=0}else if(q<f+r*PI/2){const a=(q-f)/r;x=sg*(f+r*Math.sin(a));y=-r*(1-Math.cos(a));nx=sg*Math.sin(a);ny=Math.cos(a)}else{const d=q-f-r*PI/2;x=sg*(f+r+.1*d+.05*Math.sin(z*3.1+sg)*d);y=-r-d;nx=sg;ny=.1}
  const tr=1-em((q-1.55)/.75),pu=Math.pow(Math.abs(Math.sin(PI*(s/.93+.5))*Math.sin(PI*(z-3.2)/.93)),.42),mep=em(k/.045);let h=nem(x,z,b)*(q<f+r?1:.5);const tho=1+.05*hit(b)*(b<27||b>74?1:0)+phong_(b);
  h+=D*tho*tr*Math.exp(-Math.pow((x-.35)/1.2,4))*(.62*(1-em((z+.3)/1.7))+.66*(1-em((z-1.9)/.9)));h+=TR*tr*1.9*Math.exp(-Math.pow((x-.35)/1.5,4))*(1-em((z+1.6)/1.5));
  if(D<1)h+=(1-D)*tr*.5*Math.pow(Math.abs(Math.sin(x*2.1+z*1.3)*Math.sin(z*2.3-x)),.7);                                      // chăn bị hất, dồn đống
  h*=1-em((z-2.45)/.65)*.92;const d=.03+.15*pu*mep;o.set(x+nx*d,MAT+.06+y+h+ny*d-(1-mep)*.16,z);o.pu=pu;return o}
const M4=new T.Matrix4,QA=new T.Quaternion,QB=new T.Quaternion,EU=new T.Euler,P1=V(),P2=V(),P3=V(),C1=new T.Color('#ffd23f'),C2=new T.Color('#eda818'),C3=new T.Color('#fff0c9'),CC_=new T.Color;let DE,DH,GD,HOI,TRANG,GC=[];
function datGiuong(b){GI.position.set(GX,.14*Math.abs(dl(b,NGA,5,14))+.12*Math.abs(dl(b,THA,5,14)),GZ);let p=NEG.attributes.position,i=0;for(let j=0;j<=40;j++)for(let k=0;k<=34;k++,i++){const s=(k/34-.5)*5.2,q=Math.abs(s),z=mix(-3.55,3.2,j/40),x=Math.sign(s)*Math.min(q,2.12);p.setXYZ(i,x,MAT-Math.max(0,q-2.12)*2+(q<2.2?Math.min(nem(x,z,b),1.2):0),z)}p.needsUpdate=true;NEG.computeVertexNormals();
  p=CHG.attributes.position;const c=CHG.attributes.color;i=0;for(let j=0;j<=62;j++)for(let k=0;k<=78;k++,i++){chan((k/78-.5)*6.3,j/62,b,P1);p.setXYZ(i,P1.x,P1.y,P1.z);const v=j/62;CC_.copy(C2).lerp(C1,.25+.75*P1.pu);if(v<.10)CC_.lerp(C3,.9);c.setXYZ(i,CC_.r,CC_.g,CC_.b)}p.needsUpdate=c.needsUpdate=true;CHG.computeVertexNormals();GI.updateMatrixWorld()}
// ---------- Kênh lò xo của Bé Dê
const K=KV({sq:{p:[[0,0],[1.6,.08],[DAP,-.12],[2.4,0],...GOI4.flatMap(c=>[[c,-.16],[c+.5,0]]),[31.2,-.2],[THA,.35],[33,.05],[DAPS,-.36],[34.5,0],[37.9,-.22],[38.2,.12],[AOG,-.2],[39.4,0],[DAYC,-.2],[41.4,0],[42.1,-.34],[42.95,.32],[GIAYD,-.36],[44,0],[BLD,-.24],[45.5,0],[DANG,-.22],[54.4,.05],[BICH,-.08],[62.4,0],[68.6,-.12],[69.2,0],[NGA,-.3],[72.6,0]],f:4,z:.36},
 nam:{p:[[0,1],[THA,0],[NGA+.2,1]],f:4,z:.8},trx:{p:[[0,0],[42.1,.3],[42.95,-.12],[GIAYD,.18],[44,0],[BLD,.42],[45.6,0],[DANG,-.12],[LICH,0],[69,.25],[71.2,0]],f:3,z:.45},
 trz:{p:[[0,0],[34.6,.08],[36,-.1],[37,.1],[37.6,0],[40,-.12],[40.6,.1],[DAYC,0],[DANG,.14],[LICH,0]],f:3,z:.5},
 drx:{p:[[0,0],[DAPS,.2],[34.5,-.05],[36,.05],[40.1,-.42],[DAYC,.22],[41.6,0],[42.1,.35],[43,0],[BLD,.35],[45.5,-.05],[DANG,-.18],[LICH,0],[NHINLICH,-.22],[NHINMAY,.04],[68.6,.25],[72.3,0]],f:3.2,z:.45},
 dry:{p:[[0,.1],[11.8,.6],[15.7,.05],[19.7,-.6],[27.6,0],[34.5,0],[36.3,.35],[36.9,-.35],[37.4,0],[42.1,.1],[43,0],[DANG,-.2],[LICH,-.1],[NHINLICH,-.75],[NHINMAY,.12],[66,.12],[69,0],[72.3,.1]],f:3.2,z:.55},
 drz:{p:[[0,.1],[15,.02],[THA,0],[34.6,.1],[36,-.12],[37.4,.1],[39,0],[DANG,.16],[LICH,0],[NHINMAY,0],[62.6,.1],[69,0],[72.3,.1]],f:3,z:.45},
 tai:{p:[[0,0],[THA,-.8],[DAPS,.4],[34.5,0],[42.95,-.6],[GIAYD,.4],[44,0],[LICH,-.55],[NHINLICH,-.2],[NHINMAY,.1],[BICH,.4],[72.3,0]],f:2.6,z:.26,da:[[DAP,5],[DAPS,-9],[GIAYD,-9],[BLD,-7],[BICH,-5],...GOI4.map(c=>[c,-5]),[23.75,9]]},
 rau:{p:[[0,0]],f:2.6,z:.22,da:[[DAP,3],[DAPS,8],[GIAYD,8],[BLD,8],[LICH,4],[NGA,6]]},rauz:{p:[[0,0]],f:2.1,z:.22,da:[[AOG,7],[36.5,4],[37,-4],[DANG,4]]},
 mi:{p:[[0,1],[THA,0],[34.3,.36],[36,.02],[37.5,.42],[39,.38],[42.1,.1],[GIAYD,.4],[LICH,0],[NHINLICH+.35,.12],[NHINMAY,.44],[68.6,.7],[71.2,1]],f:6,z:.8},
 nx:{p:[[0,0],[36,.8],[36.9,-.8],[37.5,0],[40.2,0],[DAYC,0],[LICH,-.3],[NHINLICH,-1],[NHINMAY,0],[64.6,-.9],[65.7,0]],f:6,z:.8},ny:{p:[[0,0],[40.1,1],[DAYC,-1],[41.6,0],[42.1,-1],[43,0],[NHINLICH,.9],[NHINMAY,0],[68.6,-.6]],f:6,z:.8},
 mayl:{p:[[0,0],[1.4,-.5],[2.6,.1],[14.9,-.7],[23.2,.6],[23.8,-.9],[THA,1],[34.4,0],[36,1],[37.5,-.1],[LICH,.9],[NHINMAY,-.1],[68.6,-.5],[72.3,0]],f:5,z:.5},mayr:{p:[[0,0],[1.4,-.5],[2.6,.1],[14.9,-.7],[THA,1],[34.4,.7],[36,1],[37.5,.9],[42,0],[LICH,1],[NHINMAY,.1],[61.2,1.1],[62.5,.1],[68.6,-.5],[72.3,0]],f:6,z:.5},
 ngh:{p:[[0,0],[14.9,-.8],[THA,.4],[34.4,0],[LICH,.5],[NHINMAY,0]],f:4,z:.6},ha:{p:[[0,0],[THA,.7],[DAPS,.25],[35.8,0],[42.95,.5],[GIAYD,0],[48,.0],[LICH,.32],[NHINMAY-.4,0]],f:6,z:.5},mato:{p:[[0,1],[THA,1.18],[34.4,1],[36,1.12],[37.5,1],[LICH,1.12],[NHINMAY,1]],f:5,z:.45},
 kinh:{p:[[0,0],[HOI_+.6,1],[68,0]],f:2.2,z:.8},
 // tay: r là bên phải khung hình. Mặc định khi nằm: giấu dưới chăn
 rx:{p:[[0,.8],[1,2.2],[1.35,3.0],[1.55,3.45],[DAP,3.45],[2.9,3.0],[3.4,1.2],[THA,1.6],[DAPS,1.2],[36,.95],[37.4,1.3],[38,.3],[AOG,1.6],[39.6,1.1],[40.3,1.3],[41.4,.75],[42.1,1.2],[42.95,1.6],[44,1.1],[BLD-.4,1.3],[46,1.1],[DANG,1.5],[LICH,1.0],[NHINMAY,.85],[69,.7],[71.2,1.4],[72.3,.8]],f:4.4,z:.5},
 ry:{p:[[0,1.3],[1,2.6],[1.3,3.6],[1.55,5.6],[DAP-.08,2.55],[2.9,2.5],[3.4,1.4],[THA,3.8],[DAPS,1.4],[36,3.9],[37.4,3.2],[38,1.9],[AOG,2.4],[40.3,3.7],[41.4,2.3],[42.1,.9],[42.95,4.2],[GIAYD,1.4],[BLD-.4,3.4],[45.4,1.7],[DANG,4.6],[LICH,2.0],[NHINMAY,1.2],[69,.9],[71.2,2.6],[72.3,1.3]],f:4.6,z:.46},
 rz:{p:[[0,.4],[1,-.2],[DAP-.1,-.75],[2.9,-.4],[3.4,.4],[THA,.4],[36,.7],[38,.7],[AOG,.3],[41.4,1.1],[42.1,.6],[44,.3],[NHINMAY,.2],[72.3,.4]],f:4,z:.55},
 lx:{p:[[0,.8],[THA,1.6],[DAPS,1.2],[36,1.1],[38,.3],[AOG,1.6],[39.6,1.0],[40.3,1.3],[41.4,.75],[42.1,1.2],[42.95,1.6],[44,1.1],[DANG,1.05],[LICH,1.0],[NHINMAY,.85],[69,.7],[71.2,1.4],[72.3,.8]],f:4.2,z:.5},
 ly:{p:[[0,1.3],[THA,3.8],[DAPS,1.4],[36,1.5],[38,1.9],[AOG,2.4],[40.3,3.7],[41.4,2.3],[42.1,.9],[42.95,4.2],[GIAYD,1.4],[BLD-.4,3.4],[45.4,1.7],[DANG,1.75],[LICH,2.0],[NHINMAY,1.2],[69,.9],[71.2,2.6],[72.3,1.3]],f:4.2,z:.46},
 lz:{p:[[0,.4],[36,.6],[38,.7],[AOG,.3],[41.4,1.1],[42.1,.6],[44,.3],[DANG,.75],[NHINMAY,.2],[72.3,.4]],f:4,z:.55},
 xu:{p:[[0,0],[36,1],[36.5,.72],[37,.38],[37.4,0]],f:5,z:.35},bot:{p:[[0,0],[34.3,.35],[35,.65],[35.72,1.15],[36,0]],f:5,z:.4}});
const P=o=>({sq:0,nang:0,vai:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,cl:[.46,0,.1],cr:[.46,0,.1],gio:[0,-.35,0],...o});
const CHOP=[40,59.75],chop=(b,l=0)=>CHOP.reduce((m,c)=>{const e=(b-c-l)*B*60;return Math.max(m,e<0||e>15?0:e<5?e/5:e<7?1:1-(e-7)/8)},0);
let ct;
function datDe(b,gh){const g=goc(b),r=DE.root,n=cl(K.nam(b)),L=lac(b),bt=b-.06*gh,q=nh(b,DAPS,DI)?nhun(b):0,gB=nhunL(b);
  let tl=[K.lx(b),K.ly(b),K.lz(b)],tr=[K.rx(bt),K.ry(bt),K.rz(bt)],cL=[.46,0,.1],cR=[.46,0,.1];
  const tron3=(a,c,w)=>a.map((x,i)=>mix(x,c[i],w)),wB=cg(b,33.95,36.05,.3,.22),wL=cg(b,35.83,37.75,.24,.25);if(wB>0){const s=Math.sin((b-34.25)*V2*2);tr=tron3(tr,[.62+.42*s,2.72,2.05],wB);tl=tron3(tl,[1.45,mix(1.5,4.4,em((b-35)/.3)),.4],wB)}                         // đánh răng: qua lại đúng phách
  if(wL>0){const p=nh(b,36.45,37.45)?((b-36.45)%.5)*2:0,k=p<.7?em(p/.7):1-em((p-.7)/.3),s=mix(1,-1,em((b-36.8)/.3));tr=tron3(tr,[mix(1.0,.55*s,.6),mix(4.75,4.2,k),mix(.4,1.0,k)+.5],wL)}  // chải hai nhát
  if(n>.5){cL=[.42,.75,1.45,-1.1];cR=[.42,.75,1.45,-1.1]}else if(g.nhay){const n=cl((b-42.95)/(GIAYD-42.95)),k=Math.sin(PI*Math.min(1,n*1.15));cL=[.54+.75*k,.5*k,.1,-.3*k];cR=[.54+.75*k,.5*k,.1,-.3*k]}else if(g.bay){const s=.4*Math.sin(b*PI*4);cL=[.7,.35+s*.4,.3-s,.3];cR=[.7,.35-s*.4,.3+s,.3]}
  if(g.buoc!==undefined){const k=g.buoc*PI,A=g.le?.3:.6;cL=[.44,A*.7*Math.max(0,Math.sin(k)),.1+A*Math.cos(k),0];cR=[.44,A*.7*Math.max(0,-Math.sin(k)),.1-A*Math.cos(k),0];tl[2]-=A*Math.cos(k);tr[2]+=A*Math.cos(k)}
  // điệu chung: một chân giậm, tay bên đó giơ cao
  const nhay=cg(b,47.7,DI,.3,.3);if(nhay>0){const u=e=>mix(1.5,4.7,em((e*L+.7)/1.4));tr=[mix(tr[0],1.5,nhay),mix(tr[1],u(1),nhay),mix(tr[2],.4,nhay)];tl=[mix(tl[0],1.5,nhay),mix(tl[1],u(-1),nhay),mix(tl[2],.4,nhay)];const p=(b+.0)%1,c=Math.floor(b)%2,up=.55*Math.max(0,Math.sin(PI*cl((p-.45)/.55)))*nhay;(c?cL:cR)[1]+=up;cL[0]=cR[0]=.46+.22*nhay}
  if(nh(b,40.35,DAYC+.9)){const k=cg(b,40.35,DAYC+.9,.25,.3),u=em((b-40.7)/.3);tr=[mix(tr[0],1.55,k),mix(tr[1],mix(4.6,3.0,u),k),mix(tr[2],.6,k)];tl=[mix(tl[0],1.55,k),mix(tl[1],mix(4.6,3.0,u),k),mix(tl[2],.6,k)]}   // kéo dây rộng rồi hạ thành chữ W
  if(nh(b,BLD,HOI_)){const k=cg(b,BLD+.3,HOI_,.25,.3);for(const a of[tl,tr]){a[0]=mix(a[0],.95,k);a[1]=mix(a[1],1.85,k);a[2]=mix(a[2],1.6,k)}}   // nắm quai
  if(nh(b,HOI_-.2,47.7)){const k=cg(b,HOI_-.2,47.7,.3,.3);tr=[mix(tr[0],.72,k),mix(tr[1],4.2,k),mix(tr[2],1.5,k)]}           // đẩy kính
  const D=b>DAPS&&b<DI?1:0,dangS=cg(b,DANG,LICH,.4,.1);
  DE.dat(P({voi:nh(b,.6,3.6)?3.6:nh(b,34,37.6)?2.4:nh(b,40,46)?1.9:nh(b,47.6,52.2)?2.3:nh(b,DI,LICH)?1.9:1.35,sq:cl(K.sq(b)-.13*q+.02*Math.sin(b*PI/2)*n-.12*gB,-.38,.42),nang:.06*n*hit(b),trx:K.trx(b)-.5*n,trz:K.trz(b)-.3*L*nhay+(D&&b<48?.05*Math.sin(b*PI):0),drx:K.drx(b)+.47*n-.05*n*hit(b)+.09*q,dry:K.dry(b),drz:K.drz(b)+.16*L*nhay,
   tai:cl(K.tai(b)-.25*q,-1.3,1.2),taiy:0,rau:K.rau(b)+.25*q,rauz:K.rauz(b)+.3*L*nhay,duoi:D*.6,duoiz:.45*Math.sin(b*PI)*D,nhayl:chop(b),nhayr:chop(b,.03),vui:b<14.9||nh(b,23.2,23.8)||b>72.3?1:0,mi:cl(K.mi(b)),nhinx:K.nx(b),nhiny:K.ny(b),mayl:K.mayl(b),mayr:K.mayr(b),mato:K.mato(b),nghieng:K.ngh(b),ha:cl(K.ha(b)+(nhay>0?.35*gB:0)),kinh:nh(b,HOI_+.5,62.1)?cl(K.kinh(b)):0,tl,tr,cl:cL,cr:cR,
   vai:cl(.6*dl(b,DAPS,4,16)+.6*dl(b,GIAYD,4,16)+(g.bay||g.nhay?.8:0)+.7*cg(b,38,39.3,.3,.4)+.3*q,-1,1),gio:[.1*Math.sin(b*2)-1.6*cg(b,38,39.2,.2,.3),-.35+(g.bay&&b>33?1.2:0),.1]}));
  // kính trượt khỏi mắt khi nhìn lịch, rồi rơi hẳn cùng ba lô
  if(nh(b,NHINLICH+.2,62.1)){const k=ra((b-NHINLICH-.2)/.5),f=cl((b-BICH+.0)/.1);TRANG.kinh.position.set(.02,mix(.12,-.5,k)-3*f*f,1.38+.1*k);TRANG.kinh.rotation.set(.25*k,0,.16*k)}
  EU.set(g.rx||0,g.ry||0,g.rz||0,'YXZ');QA.setFromEuler(EU);EU.order='XYZ';P1.set(g.x,g.y,g.z);if(g.nam)P1.y+=.5*nem(.35,-1.6,b);if(g.pv){P2.set(0,g.pv,0).applyQuaternion(QA);P1.y+=g.pv;P1.sub(P2)}r.position.copy(P1);r.quaternion.copy(QA);
  // quần áo
  const go=nh(b,AOG,NGA+.35),co=nh(b,40.35,NGA+.35);TRANG.ao.material.map=go?TRANG.goat:TRANG.ngu;TRANG.quan.color.set(go?'#6f9fe6':'#a9cdf7');for(const m of TRANG.tay)m.color.set(go?'#1b1722':'#a9cdf7');const rd=b<DAYC?(1-Math.pow(cl((b-40.35)/(DAYC-40.35)),2))*4.4:.12*Math.abs(dl(b,DAYC,5,18));TRANG.day.visible=co;TRANG.day.position.y=rd;TRANG.day.rotation.y=b<DAYC?(DAYC-b)*5:0;
  GC.forEach((o,i)=>{o.visible=nh(b,42.05,GIAYD+.02);const u=ra((b-42.05)/.4);o.position.set(SAN[0]+(i?1:-1)*(.54+3.2*(1-u)),0,SAN[2]+.1);o.rotation.y=(i?1:-1)*.12});const gi=nh(b,GIAYD,NGA+.35);TRANG.giay.forEach(x=>{x.moi.visible=gi;x.vo.visible=!gi});for(const m of TRANG.long)m.long.u.dai.value=m.dai0*(1+2.4*Math.max(0,K.xu(b)));
  BOT.visible=nh(b,34.25,36.4);if(BOT.visible){const k=K.bot(b);BOT.position.set(0,-.32,1.18);BOT.scale.setScalar(Math.max(.01,k))}
  r.updateMatrixWorld();
  // đồ cầm tay
  BC.visible=nh(b,33.6,36.0);if(BC.visible){BC.scale.setScalar(Math.max(.01,1-em((b-35.86)/.13)));P1.set(tr[0]-.1,tr[1]+.1,tr[2]+.2).applyMatrix4(r.matrixWorld);BC.position.copy(P1);BC.rotation.set(.1,.15,1.45)}LC.visible=nh(b,35.98,37.85);if(LC.visible){LC.scale.setScalar(Math.max(.01,cg(b,35.98,37.85,.16,.16)));P1.set(tr[0],tr[1]+.05,tr[2]+.15).applyMatrix4(r.matrixWorld);LC.position.copy(P1);LC.rotation.set(0,PI,1.45,'ZYX')}
  // ba lô: chờ ở chân tường, bay tới, đeo, rơi
  if(b<44.3||b>=79){BL.position.set(8.9,1.35,2.6);BL.rotation.set(-.15,-.6,0)}else{DE.than.updateWorldMatrix(true,false);P2.set(0,.05,-1.05).applyMatrix4(DE.than.matrixWorld);DE.than.getWorldQuaternion(QB);if(b<BLD){const u=Math.pow(cl((b-44.3)/(BLD-44.3)),1.3);P1.set(8.9,1.35,2.6).lerp(P2,u);P1.y+=4*2.6*u*(1-u);P1.z-=4*1.5*u*(1-u);BL.position.copy(P1);BL.quaternion.setFromEuler(EU.set(-.15*(1-u),-.6*(1-u),V2*u))}
    else if(b<61.55){BL.position.copy(P2);BL.quaternion.copy(QB)}else{const u=cl((b-61.55)/(BICH-61.55)),e=e0(b,BICH);BL.position.set(mix(P2.x,CUAD[0]+2.75,em(u*1.3)),b<BICH?mix(P2.y,1.3,u*u):1.3+.22*Math.abs(dl(b,BICH,7,16)),mix(P2.z,CUAD[2]+.1,u));BL.rotation.set(0,PI*u,(1-u)*-.8*u*4+.14*dl(b,BICH,6,15));BL.scale.y=1-.2*Math.exp(-Math.max(0,e)*9)*(e>0)}}}
// ---------- Đồng hồ: người gọi hội, nhạc trưởng
const KD=KV({sq:{p:[[0,0],[DAP,-.66],[4.8,-.6],[MAY-.35,-.5],[MAY-.05,.45],[MAY+.5,0],[9.4,.12],[GOI_HOI,-.05],[LICH,0],[NGA,-.1],[72.5,0],[79.4,-.2]],f:5,z:.34},
 mi:{p:[[0,.25],[DAP,1],[4.6,.55],[MAY,.1],[7.2,.35],[8.8,.2],[GOI_HOI,.3],[12,.15],[TAT,0],[31,.1],[33.4,.3],[LICH,0],[LEN,.0],[VAN,.2],[73.8,.9],[75,1],[77.3,.4],[79,.25]],f:6,z:.7},gi:{p:[[0,.9],[DAP,-.6],[MAY,.3],[7.2,.9],[8.8,-.2],[GOI_HOI,.2],[TAT,-.3],[33,.2],[LICH,-.8],[VAN,-.6],[74,0],[79,.9]],f:4,z:.6},
 mo:{p:[[0,.85],[DAP,.0],[MAY,.6],[7.2,.15],[8.9,.3],[9.5,.1],[TAT,.25],[31,.5],[33.4,.6],[LICH,.45],[LEN,0],[68.5,.12],[70.2,0],[79.5,.85]],f:5,z:.55},cu:{p:[[0,.9],[DAP,-.5],[MAY,-.4],[7.2,-.6],[8.8,.9],[TAT,-.2],[33,.95],[LICH,-.8],[LEN,-.7],[VAN,-.3],[73.8,.8],[79,.9]],f:4,z:.6},
 le:{p:[[0,0],[8.8,1],[9.6,0]],f:4,z:.5},nx:{p:[[0,-1],[3,0],[7.2,-1],[9,0],[GOI_HOI,.9],[12,1],[14.6,-1],[16,-.8],[18.4,-.4],[20.2,-.6],[24,-.6],[28.4,.8],[29.2,1],[33,.8],[52,1],[LEN,1],[66,-1],[VAN,.2],[70,0],[79,-1]],f:5,z:.8},ny:{p:[[0,0],[7.2,.3],[8.9,0],[9.5,-1],[12,.6],[16,-.9],[20,.2],[24,.8],[28.4,-.4],[33,.4],[52,.6],[LEN,.7],[VAN,-.2]],f:5,z:.8},
 to:{p:[[0,1],[MAY,1.15],[7,1],[TAT,1.2],[31,1.25],[33.4,1.1],[LICH,1.3],[VAN,1.15],[70,1]],f:5,z:.5},rz:{p:[[0,0],[MAY-.35,.25],[MAY,-.25],[7,0],[14.7,.12],[15.4,0],[18,-.14],[19.3,0],[22,.14],[TAT,0]],f:3,z:.4}});
function datDH(b,gh){const o=diem(LDH,b),r=DH.root,reng=b<DAP?1:b>=79.7?0:0,s=gSao(b),thoi=s.e<.2&&nh(b,9.9,33)?1:0,L=lac(b),ph=(nh(b,12,28)&&!nh(b,23,24))||nh(b,33.4,58)?1:0,q=nhunDH(b);
  let y=o.y+(b<DAP-.05?.16*Math.abs(Math.sin(b*V2*2)):0);const p={b,phut:360+(nh(b,VAN,VAN+1.6)?-600*(1-em((b-VAN)/1.5))*0+720*em((b-VAN)/1.4):0)+(b<DAP||b>79.2?0:0),reng,sq:K0(KD.sq(b)+dap(o)-.12*q+.06*(b<DAP?Math.sin(b*V2*4):0)),mi:KD.mi(b),gi:KD.gi(b),mo:cl(KD.mo(b)*(thoi?0:1)+(thoi?.32:0)+(nh(b,33.4,52)?.25*q:0)),cu:thoi?-.9:KD.cu(b),lech:KD.le(b),nx:KD.nx(b),ny:KD.ny(b),to:KD.to(b),may:nh(b,LICH,70)?1:0,mayl:nh(b,8.8,10)?1:0,nz_:KD.rz(b)-.22*L};
  if(o.bay){const f=o.f*PI;p.cl=[.55,.15+.2*Math.sin(f),.25];p.cr=[.55,.15+.2*Math.sin(f),-.1];p.tl=p.tr=[1.35,1.5+.6*Math.sin(f),.2]}
  // nhạc trưởng: hai tay đánh nhịp
  if(ph&&!o.bay&&b<TAT){const a=b*PI;p.tl=[1.35,1.9+.55*Math.sin(a*2),.45];p.tr=[1.35,1.9-.55*Math.sin(a*2),.45]}
  if(nh(b,9.4,11.9)){const g=gGo(b),k=em((b-9.4)/.4)*(1-em((b-11.5)/.4)),h=b<10.7?(g.n<.16?1-Math.cos((1-g.n/.16)*PI/2):Math.exp(-g.e*9)):0;p.tr=[1.35,1.0+1.0*(1-h)*k,.7];p.tl=[mix(1.25,1.35,k),mix(.85,b>10.75?2.1:1.1,k),.4];p.mx=.18*k}
  if(nh(b,68.4,70)){p.tr=[.42,1.0,.85];p.tl=[.75,1.35,.7]}                                              // khum tay huýt sáo
  if(nh(b,7.1,BANG+.5)){const k=em((b-7.1)/.7);p.tr=[mix(1.25,.35,k),mix(.85,2.05,k),mix(.2,.85,k)]}                          // dán băng
  if(nh(b,MAY-.5,MAY+.1)){p.tl=p.tr=[1.25,.35,.55]}
  if(nh(b,48,52)){p.tr=[1.3,mix(1.2,2.5,em((L+.6)/1.2)),.3];p.tl=[1.3,mix(1.2,2.5,em((-L+.6)/1.2)),.3]}
  if(nh(b,VAN-.1,VAN+1.5)){const a=b*V2*1.5;p.tr=[.55+.2*Math.cos(a),1.45+.2*Math.sin(a),.9];p.mz=.04*Math.sin(b*V2*3)}      // tự vặn kim
  if(nh(b,LEN,LEN+3)){p.tl=p.tr=[1.0,1.7,.6]}
  DH.dat(p);const gay=b<DAP+.1||b>78.3?0:-.1;r.position.set(o.x,y,o.z);r.rotation.set(nh(b,74.5,77.4)?-.35:0,nh(b,28.4,32)?.55:nh(b,16,19.3)?-.55:nh(b,20.3,27.6)?-.5:nh(b,33.4,52)?.25:nh(b,54.6,LEN+.5)?.35:o.bay&&nh(b,LEN,VAN+1)?-.7:0,(nh(b,74.5,77.4)?.12:0)+(o.bay&&(o.h>1.2)?-Math.sign(o.hx||1)*.25*Math.sin(PI*o.f):0));r.updateMatrixWorld();
  BG.visible=nh(b,BANG-.6,77.8);const kd=em((b-BANG+.15)/.15);BG.position.set(mix(.4,.36,kd),mix(1.0,.83,kd),mix(.75,.36,kd));BG.rotation.set(0,0,-.5);BG.scale.setScalar(1+.25*Math.exp(-Math.max(0,b-BANG)*6)*(b>=BANG))}
const K0=x=>cl(x,-.66,.6);
// ---------- Ban nhạc
const giat=(o,s,sq)=>{const v=cl(1+sq,.35,1.7),g=1/Math.sqrt(v);o.scale.set(g*s,v*s,g*s)};
function datBan(b){const L=lac(b),chay=(nh(b,12,28)&&!nh(b,23,23.7))||nh(b,32,58),im=nh(b,TAT,THA);
  {const o=diem(LDB,b),g=gDen(b),day=em((b-11.3)/.5),tinh=(b>=11.3&&b<71)?day:nh(b,71,77.2)?.15:0,k=chay?Math.exp(-g.e*9)*em(g.e/.03):0,lay=chay&&g.n<.12?em(1-g.n/.12):0,gu=nh(b,LEN+4,LEN+8)?1:0;DB.position.set(o.x,o.y,o.z);DB.rotation.set(0,nh(b,28,32)?.35:nh(b,46,52)?.2:0,-.22*L);giat(DB,1,dap(o)*.6-.05*k);
   // nghỉ: gập cổ ngủ. dậy: vươn thẳng. mỗi phách gật một cái, sáng một cái
   const nhin=nh(b,28.6,32)?1:0;DB.co1.rotation.z=mix(.95,.12,tinh)+.10*k-.16*lay+.35*nhin;DB.co2.rotation.z=mix(-2.0,-.45,tinh)-.12*k+.2*lay-.1*nhin+.2*gu;DB.chup.rotation.z=mix(.35,-.35,tinh)+.42*k-.35*lay+.25*nhin-(nh(b,53,60)?.5:0);
   const s=chay&&b>=12?(g.e<.24?1:0):nhin?.75:0;DB.bong.material.emissiveIntensity=2.2*s;DB.vo.material.emissiveIntensity=.55*s;DB.tia.material.opacity=.6*s*(b>=16&&b<28?.45:1)}
  DEP.forEach((d,i)=>{const s=i?1:-1,o=diem(LDE[i],b),g=gDep(b),mine=b%2>=1?1:0;let y=o.y,rx=0;const dang=nh(b,16,28)||nh(b,32,58);if(dang&&!o.bay&&!(nh(b,46,52)&&0)){if(g.n<.26){const u=1-g.n/.26;const cao=(g.i+1)%2==i||g.n>0&&b%4>2.4?1:.35;y+=cao*1.15*Math.sin(PI*Math.min(1,.12+u*.88));rx=-.7*cao*Math.sin(PI*u)}}
    if(nh(b,10.4,12.5)){const h=gTra(b);if(h.n<.2){const u=1-h.n/.2;y+=.7*Math.sin(PI*Math.min(1,.1+u*.9));rx=-.5*Math.sin(PI*u)}else if(h.e<.4)rx=0}const tra=nh(b,11,12.6)?-.4*Math.exp(-gTra(b).e*12):0;
    d.position.set(o.x,y,o.z);const nhon=nh(b,LEN,LEN+4.2);d.rotation.set(rx+(o.bay?-.4*Math.sin(PI*o.f):0)+(nhon?.35:0),s*-.12,-.2*L*(nh(b,47,52)?1:0));giat(d,1.12,(dang?-.4*Math.exp(-g.e*12):0)+tra+dap(o)*.7);if(nh(b,28.4,32))d.rotation.set(-.55,PI,0)});
  {const o=diem(LTK,b);const q=nhunTK(b);TK.position.set(o.x,o.y,o.z);TK.rotation.set(0,0,-.13*L);giat(TK,nh(b,45.9,53)?mix(1,.86,em((b-45.9)/1.5)):1,-.05*q+dap(o)*.5);TK.ngan.forEach((n,i)=>{const g=gNgan[i](b);let z=g.e<.6?Math.exp(-g.e*7.5):0;if(g.n<.05)z=Math.max(z,1-g.n/.05);if(b<19||nh(b,TAT,THA)||b>=58)z=0;n.position.z=.97+(nh(b,23.6,24)?1.6:1.15)*z;n.rotation.y=.05*z*(i%2?1:-1)});TK.updateMatrixWorld()}
  const treoTK=(x,y,z,out)=>TK.localToWorld(out.set(x,y,z));
  {const g=gAm(b),k=g.e<.45&&chay?Math.exp(-Math.max(0,g.e-.1)*7):0,soi=cg(b,25.2,26.1,.5,.1);treoTK(.7,TKY+.02,0,P1);AM.position.copy(P1);AM.rotation.set(0,0,-.13*L+.16*k+.05*soi*Math.sin(b*40));giat(AM,.95,.16*k-.08*(g.n<.1?1:0));AM.nap.position.y=1.62+.42*k+.09*soi*Math.abs(Math.sin(b*24));AM.nap.rotation.z=.35*k;AM.hoi.visible=k>.03;AM.hoi.scale.set(.5+.7*k,.35+.95*k,.5+.7*k);AM.hoi.children[0].material.opacity=.95*k}
  {const o=diem(LGA,b),g=gGa(b),keu=chay&&g.e<.3?1:0,k=keu*Math.exp(-g.e*6),cao=(g.m-65)/19,theo=!o.bay&&Math.abs(o.x-NHA.ga[0])<.01&&o.y>1,ngu=b<23.2||b>=76.7?1:0,day=ngu?0:em((b-23.2)/.4);if(theo){treoTK(-1.0,TKY+.02,-.1,P1)}else P1.set(o.x,o.y,o.z);GA.position.copy(P1);
   // nhà của gà: nằm sấp mặt trên tủ, chỗ ngủ không giống ai
   const nam=(b<23.2?1:b<23.7?1-em((b-23.2)/.5):b>76?em((b-76)/.7):0);GA.rotation.set(nam*1.35,(nh(b,28.4,32)?-.5:nh(b,24,28)?.35:0),-.2*L+.1*k*(g.i%2?1:-1));if(nam)GA.position.y+=.35*nam;giat(GA,1,(keu?.3*cao*k-.22*Math.exp(-g.e*22):0)+dap(o)+(g.n<.07&&chay?-.12:0));GA.mo.rotation.x=.75*k+(nh(b,63,63.3)?.8:0);GA.canh.forEach((c,i)=>c.rotation.z=(i?1:-1)*(.15+1.1*k+(o.bay?.9:0)))}
  TD.rotation.z=.02*Math.sin(b*PI)*(chay?1:0);
  // cái chân
  // cái chân nhịp một mình, bị bắt quả tang, rụt vào; rồi cái móng thò ra lôi hộp, bấm nút thu đỏ
  const ra_=em((b-NH.HOP-.05)/.42),bam=cg(b,NH.THU-.3,THA+.05,.18,.3),an=nh(b,NH.THU-.12,THA)?em((b-NH.THU+.12)/.12)*(1-em((b-NH.THU-.12)/.15)):0;
  CC.visible=nh(b,27.6,30.05)||nh(b,30.05,THA+.1);if(b<30.05){const g=gChan(b),vao=em((b-27.6)/.5),rut=em((b-29.78)/.24),sung=nh(b,NH.BAT,30.1)?1:0,nang=g.n<.12?Math.sin(PI*.5*(1-g.n/.12)):0;CC.position.set(.85-1.5*(1-vao)-1.9*rut,2.72,1.2-1.4*(1-vao)-1.8*rut);CC.rotation.set(-.62*nang-.32*sung*em((b-NH.BAT)/.08)+.05*sung*Math.sin(b*50)*Math.exp(-(b-NH.BAT)*6),.78,0,'YXZ');const q=g.e<.3?Math.exp(-g.e*14):0;CC.scale.set(1.25*(1+.14*q),1.25*(1-.2*q+.08*sung),1.25)}
  else{CC.position.set(.55-.35*bam+.1,3.25+.62*em((b-30.5)/.3)-.5*an-.45*bam*0,mix(-1.4,1.05,ra_)+.12*bam);CC.rotation.set(.35+.35*bam,-.12,0,'YXZ');CC.scale.setScalar(.95)}
  // hộp: nằm dưới gối, thò mép có đèn đỏ; nhịp 30 bị lôi ra; thả nhạc thì nảy về đầu giường, bốn nút sáng theo bốn món
  {const h0=[.82,MAT+.02,-1.78],h1=[-.1,2.72,1.75],u=cl((b-THA)/1.5),k=b<NH.HOP?0:b<THA?1:1-em(u);HOP.visible=b<22.2||b>=NH.HOP;const nay=nh(b,30.4,31.2)?.22*dl(b,30.4,9,26):0;
   if(b>=NH.HOP&&b<THA)HOP.position.set(mix(-.2,h1[0],ra_),h1[1]+nay-.12*an,mix(-1.3,h1[2],ra_));else HOP.position.set(mix(h0[0],h1[0],k),mix(h0[1],h1[1],k)+4*2.4*u*(1-u)*(b>=THA&&b<34?1:0),mix(h0[2],h1[2],k));
   HOP.rotation.set(.62*k,-.12*(1-k),b>=THA&&b<34?V2*em(u):0);
   const gs=[gDen,gDep,gNgan[0],gGa],song=b>=THA&&b<LICH;HOP.nut.forEach((n,i)=>{const c=NH.NUTH[i],e=song?Math.exp(-gs[i](b).e*7):nh(b,c,THA)?.55+.45*Math.exp(-e0(b,c)*8):0;n.material.emissiveIntensity=1.15*e;n.position.y=.5-.05*(nh(b,c,THA)?Math.exp(-e0(b,c)*10):song?e:0)});
   const thu=b>=NH.THU&&b<THA?1:b<30||b>=THA?em(.5+1.6*Math.cos(b*PI)):0;HOP.thu.material.emissiveIntensity=1.8*thu;HOP.thu.position.y=.58-.11*an;HOP.led.material.emissiveIntensity=3*thu;HOP.quang.material.opacity=thu;HOP.quang.scale.setScalar(.35+.6*thu)}
  // cửa sáng lên, lịch đung đưa
  const s=nh(b,NAM-.1,LICH)?em((b-NAM+.1)/1.2):0;CUA.tay.cau.material.emissiveIntensity=2.6*s;CUA.tay.scale.setScalar(1+.18*s*(1+.2*Math.sin(b*PI*2)));CUA.la.rotation.y=0;LI.rotation.z=.16*dl(b,LICH,2.2,11)}
// ---------- Bốn cái gối: chồng lên đầu, sập thành núi, nổ, rồi về giường
const GN=[[-2.55,2.35,-2.7],[-2.5,2.9,-2.6],[.95,2.35,-2.7],[1.0,2.9,-2.6]],GNUI=[[-.45,3.2,-.75,1.45,.04],[-.62,4.1,-.8,1.5,-.05],[-.42,5.0,-.8,1.42,.05],[-.58,5.88,-.82,1.5,-.03]],GSAN=[[-6.6,.35,4.6],[-7.8,.35,2.2],[8.6,.35,6.2],[-7.0,.9,3.4]];
function datGoi(b){GD.position.set(DEX,3.1+.3*nem(.35,-2.6,b),-3.35);GD.rotation.set(-.35,0,0);GO.forEach((g,i)=>{const t=GOI4[i],H=GN[i],dau=nh(b,14,28)?GOI4.reduce((s,c)=>s+(b>=c?.13*Math.exp(-e0(b,c)*7)*Math.cos(e0(b,c)*24):0),0):0,C=[DEX+.12*(i%2?1:-1),5.42+.5*i-dau,-2.55-.05*i],N_=GNUI[i];let sc=1.0,sq=0,day=1;
  if(b<t-.75||b>=VE[i]+.0){g.position.set(...H);g.rotation.set(-PI/2+.2,0,.12*(i%2?1:-1));sq=b>=VE[i]?-.25*Math.exp(-e0(b,VE[i])*8):0}
  else if(b<t){const u=(b-t+.75)/.75;P1.set(...H).lerp(P2.set(...C),em(u));P1.y+=4*(1.0-.1*i)*u*(1-u);g.position.copy(P1);g.rotation.set(mix(-PI/2+.2,-PI/2-V2,u),0,.1*(i%2?1:-1))}
  else if(b<TAT+.6||b<THA){const u=em((b-27.45-.05*i)/.5),ph=phong_(b);P1.set(...C).lerp(P2.set(...N_),u);P1.y+=.3*ph;P1.z+=.3*ph;g.position.copy(P1);g.position.x+=(N_[0]-DEX)*.2*ph;g.rotation.set(mix(-PI/2,-N_[3],u),N_[4]*u,.1*(i%2?1:-1)*(1-.4*u));day=mix(1,1.35,u);sc=mix(1,1.42,u)*(1+.12*ph);sq=-.3*Math.exp(-e0(b,t)*8)*Math.cos(e0(b,t)*20)}
  else if(b<76||b<VE[i]-.8){const u=cl((b-THA)/(1.7+.25*i)),S=GSAN[i];P1.set(...N_).lerp(P2.set(...S),ra(u)*.6+u*.4);P1.y+=4*(3.4+.7*i)*u*(1-u);g.position.copy(P1);g.rotation.set(mix(-N_[3],-PI/2+.1,u)-V2*(1+i%2)*u*(1-u)*2,u*(2+i),(1-u)*V2);sc=mix(1.42,1,u)}
  else{const u=cl((b-VE[i]+.8)/.8);P1.set(...GSAN[i]).lerp(P2.set(...H),em(u));P1.y+=4*2.2*u*(1-u);g.position.copy(P1);g.rotation.set(-PI/2+.1+.1*u,0,V2*(1-u))}
  g.scale.set(sc*(1-sq*.4),sc*(1-sq*.4),sc*day*(1+sq))})}
function datLV(b){LV.forEach((f,i)=>{const u=e0(b,THA);if(u<=0||b>62||i%2){M4.makeScale(0,0,0);LVM.setMatrixAt(i,M4);return}const e=(1-Math.exp(-f.k*u))/f.k;let y=f.y(u);const x=DEX+f.v[0]*e+.5*Math.min(1,u*.8)*Math.sin(u*f.w+f.p),z=-1+f.v[2]*e;const s=f.s*(1-em((b-56)/5));if(y<.05)y=.05+.0005*i;P1.set(x,y,Math.max(-4,Math.min(z,8)));QA.setFromEuler(y>.1?EU.set(.9*Math.sin(u*f.w+f.p),f.p+u*.6,1.2*Math.cos(u*f.w+f.p)):EU.set(-PI/2+.1,0,f.p));M4.compose(P1,QA,P2.setScalar(s));LVM.setMatrixAt(i,M4)});M4.makeScale(0,0,0);LVM.setMatrixAt(LV.length,M4);LVM.instanceMatrix.needsUpdate=true}
// ---------- Máy quay: mỗi thế một chuyện, đổi thế đúng phách mạnh, giữa hai lần đổi thì đứng êm
const cam=(v,n,f=30,l=0,d)=>b=>({v:d?v.map((x,i)=>x+d[i]*b):v,n,l,f}),S0=b=>({v:[.95,6.1,16.2],n:[1.0,4.25,-2.3],l:0,f:31.5});
const VONG=b=>{const a=mix(-.5,.2,em((b-53.4)/4.4)*.55+.45*cl((b-53.4)/4.4));return{v:[CUAD[0]+12.4*Math.sin(a),mix(2.3,4.2,cl((b-54)/4)),CUAD[2]+12.4*Math.cos(a)],n:[CUAD[0],3.7,CUAD[2]],l:0,f:35}};
const TH=[[0,1,S0],[5.7,.8,cam([2.7,5.4,14.8],[1.75,3.35,-2.2],34)],[11.55,.6,cam([10.8,5.6,7.4],[2.5,4.35,-2.6],48)],[15.5,.6,cam([1.4,4.6,15.6],[-.35,2.75,1.0],41)],[19.5,.6,cam([-10.4,5.0,8.6],[-2.95,3.7,-2.6],44)],[23.5,.6,cam([-10.6,6.4,8.4],[-3.5,5.1,-2.6],46)],
 [27.45,.65,b=>({v:[-.6,5.3,18.6],n:[-.5,3.5,-.4],l:0,f:34})],[28.6,2.0,cam([.2,4.9,16],[.1,3.4,.6],34)],[29.85,.6,cam([-.2,6.5,12.4],[-.2,3.45,1.2],33)],[31.75,.4,cam([GX,4.6,20.5],[GX,4.9,0],42)],
 [33.6,.55,cam([GX+.2,5.1,16.9],[GX,4.05,6.6],38)],[37.65,.5,cam([1.9,4.0,20.2],[GX,3.35,6],34)],[41.65,.5,cam([-3.4,1.5,17.6],[GX,3.35,6],41)],[45.65,.6,cam([GX,8.4,23.6],[GX,4.35,3],37)],
 [51.75,1.7,VONG],[LICH-.08,.3,cam([7.0,5.0,12.6],[6.6,4.85,-3],37)],[NHINMAY-.1,.9,b=>({v:[8.1,4.7,11.6-.35*(b-60)],n:[8.55,3.7,-1.4],l:0,f:38})],[LEN-.6,.9,cam([10.9,5.3,10.4],[5.0,3.3,-1.8],42)],[68.9,1.3,cam([3.4,5.2,16.8],[1.4,3.4,-1],37)],[72.6,1.6,cam([.0,7.0,17.4],[-.15,3.7,-1.4],34)],[76.4,2.9,S0]];
const RUNG=[[DAP,.16],[THA,.5],[DAPS,.2],[GIAYD,.22],[BLD,.16],[48,.09],[49,.09],[50,.09],[51,.09],[LICH,.12],[BICH,.22],[NGA,.3]];
function cuaMay(b){let c=TH[0][2](b);c={v:[...c.v],n:[...c.n],l:c.l,f:c.f};for(let i=1;i<TH.length;i++){const[a,d,f]=TH[i];if(b<a)break;const k=em((b-a)/d),s=f(b);for(let j=0;j<3;j++){c.v[j]=mix(c.v[j],s.v[j],k);c.n[j]=mix(c.n[j],s.n[j],k)}c.l=mix(c.l,s.l,k);c.f=mix(c.f,s.f,k)}
  let sh=0;for(const[q,m]of RUNG){const x=e0(b,q);if(x>0&&x<.6)sh+=m*Math.exp(-x*9)*Math.min(1,x*60)*Math.sin(x*50)}const D=Math.hypot(c.n[0]-c.v[0],c.n[1]-c.v[1],c.n[2]-c.v[2]);return{nhin:[c.n[0],c.n[1]+sh,c.n[2]],vi:[c.v[0],c.v[1]+sh*.6,c.v[2]],lan:c.l,fov:c.f,khau:.05*Math.min(1,D/16),toi:.1,sang:[mix(c.n[0],0,.25),cl(c.n[2],-2,9)]}}
// ---------- Hình nổ: đúng năm cú to nhất, chữ hai lần
const F=[{b:DAP,k:'sao',p:[2.9,3.6,-1.9],s:.75,d:.5},{b:2.7,k:'',p:[DEX,5.9,-2],d:1.55,t:'5 phút nữa...',m:'#fff6e0',v:'#5a2f86',c:.85,g:-.05,dx:.3,dy:1.0},{b:THA,k:'tia khoi sao',p:[DEX,3.4,-1],s:1.7,d:.55},{b:AOG,k:'sao',p:[SAN[0],2.6,SAN[2]-.6],s:1.0,d:.5},{b:GIAYD,k:'tia',p:[SAN[0],.5,SAN[2]+.5],s:1.0,d:.36}];
function dat(t,i=0){const b=vong(t)/B,gh=i%3;lechLong();ct=cuaMay(b);datGiuong(b);datBan(b);datDe(b,gh);datDH(b,gh);datGoi(b);datLV(b);const h=.05+.95*(em((b-31.9)/1.6)-em((b-70)/8));datRem(b,.55*cg(b,THA,34.4,.15,1.8),0,P1);TROI.u.h.value=h;TROI.nang.position.set(1.0+.5*h,9.6-2.2*h,TUONG+.03);TROI.nang.material.color.set('#ff9a4c').lerp(CC_.set('#ffe2a0'),h);TROI.nang.material.opacity=.28+.1*h;
  // bong bóng mũi, giọt mồ hôi
  const n=nh(b,4.4,12)||b>=75.5?1:0;HOI[0].visible=!!n;if(n){DE.dau.updateWorldMatrix(true,false);P1.set(.26,-.2,1.62).applyMatrix4(DE.dau.matrixWorld);HOI[0].position.copy(P1);const k=.5-.5*Math.cos((b-4.4)*PI),to=b>79.8?0:(b>=75.5?em((b-75.5)/1):em((b-4.4)/1));HOI[0].scale.setScalar(Math.max(.001,to*(.12+.36*(b>=75.5?.5-.5*Math.cos((b-75.5)*PI*.5):k))))}
  HOI[1].visible=nh(b,65.5,70);if(HOI[1].visible){const u=((b-65.5)%1.5)/1.5;P1.set(.85,1.95-.9*u*u,.45).applyMatrix4(DH.root.matrixWorld);HOI[1].position.copy(P1);HOI[1].scale.set(.12,.17,.12).multiplyScalar(em(u*4)*(1-em((u-.8)*5)))}
  M4.lookAt(P1.set(...ct.vi),P2.set(...ct.nhin),P3.set(Math.sin(ct.lan||0),Math.cos(ct.lan||0),0));const cq=new T.Quaternion().setFromRotationMatrix(M4);P1.set(0,.05,.3).applyMatrix4(DE.dau.matrixWorld);datNo(F,b,B,cq,ct,P1.clone());return ct}
// ---------- Giờ trên màn hình: chỉ hiện quanh khung 0, bị đập thì rớt
function veChu(t){const x=may.lop,b=vong(t)/B;x.clearRect(0,0,1080,1920);const vao=b>=40?em((b-79.0)/.35):1,e=e0(b,DAP);if(vao<=0||b<40&&b>3.4)return;x.save();x.translate(540,300+(b<40&&e>0?1500*e*e*2.2-240*e:0));const w=b<DAP?1+.03*Math.sin(b*V2*8):1;x.scale(w*vao*(e>0&&b<40?1+.25*Math.exp(-e*20):1),w*vao*(e>0&&b<40?1-.5*Math.exp(-e*12):1));x.rotate(b<DAP?.03*Math.sin(b*V2*8):b<40?e*1.2:0);x.textAlign='center';x.lineJoin='round';x.font='400 170px Dela';x.lineWidth=36;x.strokeStyle='#3a1d3f';x.strokeText('6:00',0,60);x.fillStyle='#fff6e0';x.fillText('6:00',0,60);x.restore()}
window.soPhu=()=>9;window.seek=(t,n=8,so=0)=>{veChu(t);may.chup(t,n,dat,.6/60,so)};
window.ready=(async()=>{const m=san(window.NHO?{w:540,h:960}:{w:1080,h:1920});await taiPhong('phong/dela.ttf','Dela');datMay(m);phong();taoGiuong();taoDoDien();GD=taoGoi(nhua('#fff0dc',{roughness:.9}),3.6,2.2,.8);
  DE=deBong({do:{ao:'#1b1722',in:'#ffd23a',quan:'#6f9fe6'}});the.add(DE.root);DH=taoDH();taoLV();DH.th.children[0].add(BG);DE.dau.add(BOT);
  // lấy ra từng món quần áo để thay giữa phim
  TRANG={day:new T.Group,tay:[],long:[],giay:[]};DE.than.add(TRANG.day);const mau=c=>'#'+c.getHexString();const chuyen=[];DE.root.traverse(o=>{if(o.long&&o.long.u)TRANG.long.push(o),o.dai0=o.long.u.dai.value;if(!o.isMesh||!o.material.color)return;if(o.material.map&&o.material.map.image.width==2048)TRANG.ao=o;if(mau(o.material.color)=='#6f9fe6')TRANG.quan=o.material;if(mau(o.material.color)=='#1b1722'&&!o.material.map)TRANG.tay.push(o.material);if(o.parent==DE.than&&o.geometry.type=='TorusGeometry'&&o.geometry.parameters.radius<.1)chuyen.push(o)});
  for(const o of DE.than.children)if(o.isGroup&&o!=DE.dau&&o!=TRANG.day&&o.children.length==2&&Math.abs(o.scale.x-.82)<.01)chuyen.push(o);chuyen.forEach(o=>TRANG.day.add(o));TRANG.goat=TRANG.ao.material.map;
  // đồ ngủ in hình đồng hồ ngủ gật
  TRANG.ngu=ve(2048,512,(x,w,h)=>{x.fillStyle='#a9cdf7';x.fillRect(0,0,w,h);for(let j=0;j<4;j++)for(let i=0;i<14;i++){const X=i*146+(j%2)*73+40,Y=j*130+60;x.fillStyle='#ff9a5a';x.beginPath();x.arc(X,Y,34,0,7);x.fill();x.fillStyle='#fff6e0';x.beginPath();x.arc(X,Y,25,0,7);x.fill();x.strokeStyle='#5a3440';x.lineWidth=5;for(const s of[-1,1]){x.beginPath();x.arc(X+s*10,Y-3,6,.2,2.9);x.stroke()}}});
  TRANG.kinh=DE.dau.children.filter(o=>o.isGroup&&o!=BOT&&o.children.length==3&&o.children[0].isGroup).pop();
  for(const g of DE.root.children)if(g.isGroup&&Math.abs(g.scale.x-1.14)<.001){const moi=new T.Group,vo=new T.Group;[...g.children].forEach(c=>moi.add(c));const mv=nhua('#fff1dc',{roughness:1}),mn=nhua('#4a2a2a',{roughness:.35}),a=bong(new T.Mesh(new T.SphereGeometry(.36,24,18),mv));a.scale.set(1,.95,1.15);a.position.set(0,.38,.05);vo.add(a);for(const e of[-1,1]){const h=bong(new T.Mesh(new T.SphereGeometry(.24,22,16),mn));h.scale.set(.72,.8,1.25);h.position.set(e*.15,.19,.34);vo.add(h)}const cc=moi.clone();cc.scale.setScalar(1.14);the.add(cc);GC.push(cc);g.add(moi,vo);TRANG.giay.push({moi,vo})}
  HOI=[.55,.8].map(o=>{const q=new T.Mesh(new T.SphereGeometry(1,28,20),new T.MeshStandardMaterial({color:'#dff4ff',transparent:true,opacity:o,roughness:.05,envMapIntensity:3}));the.add(q);return q});taoNo(F);
  window.suKien={B,dai:DAI,...NH,TH:TH.map(r=>[r[0],r[1]])}})();
