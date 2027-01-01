// "Săn aura" tập 2: Quán phở -> (mặt nước tô) -> Biển phở -> (trang giấy nổi) -> Trang vở ô ly -> (ô cửa sáng) -> Quán phở.
// 120 nhịp/phút, 48 nhịp = 24 giây, một cú máy liền, 0 lần cắt, khung cuối trùng khung đầu.
import {T,cl,mix,em,ra,vao,rnd,lx,kenh,san,taiPhong,bong} from '../may.js';
import {deBong,lechLong} from '../de-bong.js';
import * as G1 from '../the-gioi.js';
import * as G2 from '../the-gioi-2.js';

const PI=Math.PI,V2=PI*2,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),B=.5,NB=48,DAI=NB*B,vong=t=>((t%DAI)+DAI)%DAI,DO=PI/180,nh=(b,a,c)=>b>=a&&b<c,e0=(b,a)=>(b-a)*B;

// Đường cong qua phím (Monotone cubic Hermite — không vượt lố)
function qua(P){
  const n=P.length,m=P[0].length-1,X=P.map(p=>p[0]),D=[];
  for(let c=1;c<=m;c++){
    const y=P.map(p=>p[c]),d=[],t=[];
    for(let i=0;i<n-1;i++)d.push((y[i+1]-y[i])/(X[i+1]-X[i]));
    for(let i=0;i<n;i++)t.push(i==0?d[0]:i==n-1?d[n-2]:d[i-1]*d[i]<=0?0:(()=>{const h0=X[i]-X[i-1],h1=X[i+1]-X[i],a=2*h1+h0,b=h1+2*h0;return(a+b)/(a/d[i-1]+b/d[i])})());
    D.push([y,t]);
  }
  return b=>{
    let i=0;if(b<=X[0])return D.map(q=>q[0][0]);if(b>=X[n-1])return D.map(q=>q[0][n-1]);
    while(X[i+1]<b)i++;const h=X[i+1]-X[i],u=(b-X[i])/h,u2=u*u,u3=u2*u;
    return D.map(([y,t])=>(2*u3-3*u2+1)*y[i]+(u3-2*u2+u)*h*t[i]+(3*u2-2*u3)*y[i+1]+(u3-u2)*h*t[i+1]);
  };
}

// ---------- Mốc chuyện (nhịp, 1 nhịp = 0.5s, 48 nhịp = 24s)
const M_={
  kep:2.6,      // 1.3s: lần thử 1, đũa dê khép "cạch"
  tom:3.1,      // 1.55s: Aura trượt rơi tõm vào tô
  lan:5.0,      // 2.5s: Aura lặn sâu xuống nước lèo
  nhay1:6.8,    // 3.4s: Bé Dê phóng chúi đầu vào tô
  nuoc1:8.0,    // 4.0s: Bé Dê chạm mặt nước tô
  qua1:9.0,     // 4.5s: CỔNG 1 -> Biển phở
  dapBe:11.4,   // 5.7s: Bé Dê đáp xuống bè lá húng
  truot:17.2,   // 8.6s: lần thử 2, trượt chân trên sợi phở
  ngaBe:18.0,   // 9.0s: ngã ngồi "bịch"
  nhay2:22.4,   // 11.2s: Bé Dê nhảy lao vào trang giấy nổi
  qua2:24.4,    // 12.2s: CỔNG 2 -> Trang vở ô ly
  damTay:28.4,  // 14.2s: lần thử 3 (đã gộp), đâm sầm vào cục tẩy TẨY 2B
  namIm:31.4,   // 15.7s: nằm im giả thua (kéo dài 1.5s tới b=34.4)
  laiGan:34.4,  // 17.2s: Aura tò mò lại gần
  om:35.4,      // 17.7s: Bé Dê bật dậy ôm gọn Aura!
  nhay3:37.2,   // 18.6s: ôm Aura nhảy vào ô cửa sáng
  qua3:38.4,    // 19.2s: CỔNG 3 -> Quán phở
  veGhe:39.4,   // 19.7s: đáp lại ghế sau bàn phở
  hoaDon:39.6,  // 19.8s: bàn tay chủ quán chìa tờ "1 tô: 1 aura" (KHÔNG trước 19.8s)
  tra:43.4,     // 21.7s: Bé Dê đặt Aura vào tay chủ quán
  rutTay:44.4,  // 22.2s: tay chủ quán cầm Aura rút ra mép khung (<=0.5s)
  lenVe:45.6,   // 22.8s: Aura lén ló ra ngay sau lưng tay chủ quán, nhảy lại vào đũa
  veDau:47.4    // 23.7s: Aura yên vị giữa hai đầu đũa, nối vòng
};

// ---------- Ba phép đổi thế giới (khớp tuyệt đối không nhảy hình)
// Cổng 1: mặt nước tô phở (0, 2.46, 3.85) -> bầu trời trên biển phở (0, 22, 0), phóng 10x
const TO_P=[0,2.46,3.85],S1=10;
const M1=new T.Matrix4().makeTranslation(0,22,0).multiply(new T.Matrix4().makeScale(S1,S1,S1)).multiply(new T.Matrix4().makeTranslation(-TO_P[0],-TO_P[1],-TO_P[2]));
// Cổng 2: trang giấy nổi trên biển phở (0, 3.6, -7.5) -> trang vở (0, 3.6, 12.0), dịch chuyển thuần
const P2_A=[0,3.6,-7.5],M2=new T.Matrix4().makeTranslation(0,0,19.5);
// Cổng 3: ô cửa sáng trên trang vở (0, 3.4, -4.5) -> quán phở (0, 4.3, 11.2), dịch chuyển thuần
const P3_A=[0,3.4,-4.5],M3=new T.Matrix4().makeTranslation(0,.9,15.7);

// ---------- Máy quay: [nhịp, x,y,z, ngẩng°, quay°, fov, tiêu cự]
const CA=qua([
  [-1, 0,4.35,10.6,-7,0,35,9],
  [0,  0,4.35,10.6,-7,0,35,9],
  [2.2,0,4.30,10.2,-7.5,0,35,8.5],
  [3.4,0,4.35,10.6,-8.5,0,36,8.5],
  [5.2,0,5.20,9.4,-18,0,39,7.5],
  [6.6,0,6.60,7.8,-36,0,42,6.5],
  [7.6,0,7.40,5.2,-68,0,46,5.0],
  [8.2,0,5.00,3.92,-88,0,50,3.4],
  [8.6,0,3.26,3.85,-90,0,50,2.5],
  [9.0,0,2.46,3.85,-90,0,50,2.2],
  [9.4,0,1.66,3.85,-90,0,50,2.0]
]);
const CB=qua([
  [8.6, 0,30.0,0,-90,0,50,25],
  [9.0, 0,22.0,0,-90,0,50,22],
  [9.4, 0,14.0,0,-90,0,50,16],
  [10.3,0,9.5,5.8,-52,0,46,12],
  [11.4,0,4.8,11.6,-13,0,40,11.5],
  [13.4,0,4.5,11.2,-11,0,39,11],
  [15.2,0.5,4.6,12.2,-12,-2,40,10.5],
  [17.2,1.2,4.4,12.8,-13,-4,41,9.5],
  [18.8,0.8,4.2,11.8,-10,-2,40,9.5],
  [20.4,0.2,4.4,9.2,-7,0,40,10],
  [22.0,0,3.9,3.2,-3,0,41,8.5],
  [23.6,0,3.6,-4.5,0,0,42,5.0],
  [24.4,0,3.6,-7.5,0,0,42,4.5],
  [25.0,0,3.6,-9.75,0,0,42,4.5]
]);
const CC=qua([
  [23.6,0,3.6,15.0,0,0,42,5.0],
  [24.4,0,3.6,12.0,0,0,42,4.5],
  [25.0,0,3.6,9.75,0,0,42,4.5],
  [26.2,-0.8,3.6,10.5,-8,4,40,8.5],
  [27.8,-2.2,3.4,10.6,-8,8,39,8.5],
  [28.6,-2.5,3.5,10.8,-9,9,40,8.5],
  [30.4,-1.4,3.4,10.2,-8,4,39,8.5],
  [31.8,-0.6,3.1,8.8,-10,2,37,7.5],
  [34.2,-0.2,2.9,7.6,-11,1,35,6.5],
  [35.6,0,3.1,8.0,-8,0,36,7.0],
  [36.8,0,3.4,3.5,-5,0,36,7.0],
  [37.8,0,3.4,-1.5,-6.5,0,35,6.0],
  [38.4,0,3.4,-4.5,-7,0,35,6.0],
  [39.0,0,3.4,-7.5,-7,0,35,6.0]
]);
const CD=qua([
  [37.8,0,4.30,14.2,-6.5,0,35,9],
  [38.4,0,4.30,11.2,-7,0,35,9],
  [39.2,0,4.35,10.6,-7,0,35,9],
  [48.0,0,4.35,10.6,-7,0,35,9],
  [49.0,0,4.35,10.6,-7,0,35,9]
]);

const TG=b=>b<M_.qua1?0:b<M_.qua2?1:b<M_.qua3?2:0;
const RUNG=[[M_.kep,.07],[M_.tom,.12],[M_.nuoc1,.18],[M_.dapBe,.26],[M_.ngaBe,.28],[M_.damTay,.36],[M_.om,.16],[M_.veGhe,.18]];

function cuaMay(b){
  const w=TG(b),c=(b<M_.qua1?CA:w==1?CB:w==2?CC:CD)(b);
  let sh=0;for(const[q,mag]of RUNG){const x=e0(b,q);if(x>0&&x<.65)sh+=mag*Math.exp(-x*9)*Math.min(1,x*60)*Math.sin(x*48)}
  const p=c[3]*DO,y=c[4]*DO;
  const d=[-Math.sin(y)*Math.cos(p),Math.sin(p),-Math.cos(y)*Math.cos(p)];
  const u=[Math.sin(y)*Math.sin(p),Math.cos(p),Math.cos(y)*Math.sin(p)];
  const v=[c[0]+sh*.28,c[1]+sh*u[1],c[2]+sh*u[2]*.5];
  return{vi:v,nhin:v.map((x,i)=>x+d[i]*c[6]),up:u,fov:c[5],d,khau:.038*cl(c[6]/12,.2,1)};
}

// ---------- Vị trí Bé Dê theo thế giới (luôn trong khung, không mất dấu >0.5s)
const HS=2.4;
// Quán phở mở đầu & nhảy xuống tô
const D0=qua([
  [6.6, 0,3.55,2.15,0],
  [7.0, 0,3.30,2.20,.25],
  [7.5, 0,5.15,3.25,1.45],
  [8.0, 0,2.50,3.85,2.85],
  [8.5, 0,0.40,3.85,PI],
  [9.0, 0,-2.0,3.85,PI]
]);
// Biển phở: rơi xuống bè (0,0,0), chạy sang sợi phở trước (z~5), trượt ngã, rồi phóng vào trang giấy nổi (0,3.6,-7.5)
const D1=qua([
  [8.0, 0,16.0,0,PI],
  [9.0, 0,9.5,0,PI*.75],
  [10.2,0,5.2,0,PI*.25],
  [11.4,0,HS*.88,0,0],
  [14.2,0,HS*.88,0,0],
  [15.6,.5,HS*.88,2.2,0],
  [16.8,1.1,HS*.88+.4,4.8,.15],
  [17.3,1.5,HS*.88+.1,5.6,-.45],
  [18.0,2.1,HS*.65,5.9,-1.15],
  [19.4,2.1,HS*.65,5.9,-1.15],
  [20.4,1.2,HS*.88,3.2,0],
  [21.6,0.3,HS*.88,0.2,0],
  [22.4,0,HS*.88,-1.8,0],
  [23.4,0,4.2,-5.0,.35],
  [24.4,0,3.4,-7.5,.2],
  [25.0,0,2.9,-9.5,0]
]);
// Trang vở (Bé Dê nét bút chì): chạy sang trái đâm cục tẩy (-4.8,0,2.8), bật ngửa, nằm im giả thua, bật dậy ôm Aura, phóng vào ô cửa sáng (0,3.4,-4.5)
const D2=qua([
  [24.4, 0,3.0,6.8,0],
  [25.2, 0,HS*.86,6.0,0],
  [26.6,-1.4,HS*.86,5.2,0],
  [28.1,-3.2,HS*.86,3.4,0],
  [28.4,-3.5,HS*.86,3.1,.25],
  [29.1,-1.8,HS*.86+.8,3.8,-.85],
  [29.7,-1.0,HS*.66,4.0,-1.25],
  [31.0,-0.8,HS*.66,3.8,-1.35],
  [31.4,-0.5,1.0,3.4,-1.52],  // bắt đầu nằm im bẹp xuống giấy (1.5s!)
  [34.4,-0.5,1.0,3.4,-1.52],  // giữ nguyên nằm im +0.5s
  [35.0,-0.3,1.8,3.2,-.4],
  [35.4, 0.0,HS*.86+.9,2.8,0], // bật dậy ôm gọn Aura!
  [36.0, 0.0,HS*.86,2.8,0],
  [36.6, 0.0,HS*.86+.7,2.4,0],
  [37.2, 0.0,HS*.86,1.2,0],
  [37.7, 0.0,3.5,-3.2,.2],
  [38.0, 0.0,3.4,-5.5,.15],
  [39.0, 0.0,3.2,-9.0,0]
]);

function choDe(b){
  if(b<6.6)return{c:[0,3.55,2.15],r:[0,0,0],s:.85};
  if(b<M_.qua1){const q=D0(b);return{c:[q[0],q[1],q[2]],r:[q[3],0,0],s:.85}}
  if(b<M_.qua2){const q=D1(b);const ry=b>20.2?PI:b>14.5?.35:0;return{c:[q[0],q[1],q[2]],r:[q[3],ry,0],s:.88}}
  if(b<M_.qua3){const q=D2(b);const ry=b>36.8?PI:b<28.6?-.75:0;return{c:[q[0],q[1],q[2]],r:[q[3],ry,0],s:.86,chi:1}}
  // trở về quán phở từ cổng 3: đáp thẳng sau bàn, không đè lên tô
  if(b<M_.veGhe){const u=cl((b-M_.qua3)/(M_.veGhe-M_.qua3));return{c:[0,mix(4.6,3.55,em(u))+.45*Math.sin(u*PI),2.15],r:[0,0,0],s:.85}}
  return{c:[0,3.55,2.15],r:[0,0,0],s:.85};
}

// ---------- Diễn xuất: kênh lò xo theo nhịp
const K=(p,f=3.2,z=.55)=>({p:p.map(([a,v])=>[a*B,v]),f,z});
const k_=kenh(DAI+1,{
  sq:K([[0,0],[2.3,.06],[2.6,-.12],[3.0,0],[6.4,-.26],[6.9,.28],[8.0,.18],[11.4,-.34],[11.9,0],[17.2,.18],[18.0,-.32],[18.6,0],[22.0,-.24],[22.5,.28],[35.4,.32],[36.0,-.22],[36.4,0],[39.4,-.28],[39.9,0],[40.5,-.08],[43.4,-.10],[47.2,0],[48,0]],4.2,.38),
  mi:K([[0,.36],[2.2,.25],[2.6,.08],[3.2,.75],[4.2,.45],[6.8,.1],[11.4,.85],[12.2,.4],[17.2,.1],[18.0,.85],[19.4,.5],[22.4,.15],[39.4,.1],[40.0,.72],[43.2,.68],[45.4,.42],[47.4,.36],[48,.36]],5,.8),
  nhinx:K([[0,0],[1.4,-.15],[2.6,0],[3.5,.2],[12.4,-.5],[13.2,.5],[14.0,0],[40.2,.85],[42.8,.85],[44.8,.9],[46.6,.3],[47.5,0],[48,0]],6,.8),
  nhiny:K([[0,-.45],[2.4,-.55],[3.4,-.85],[6.8,-.9],[11.8,0],[39.8,-.1],[40.3,.15],[43.4,-.35],[45.6,-.2],[47.5,-.45],[48,-.45]],6,.8),
  mato:K([[0,1],[3.1,1.18],[6.2,1.15],[11.4,1],[18.0,1.16],[39.8,1.2],[42.8,1.05],[47.5,1],[48,1]],5,.6),
  may:K([[0,-.15],[2.2,-.3],[3.1,.95],[5.5,.85],[11.8,.4],[18.0,.9],[39.8,1.0],[41.5,-.45],[43.4,-.5],[45.6,-.2],[47.5,-.15],[48,-.15]],5,.6),
  ha:K([[0,0],[3.1,.65],[4.6,.3],[6.8,.5],[11.4,.7],[12.4,0],[18.0,.8],[19.4,.2],[39.8,.7],[41.8,.1],[43.4,.35],[45.0,0],[48,0]],6,.8),
  drx:K([[0,.18],[2.4,.22],[3.2,.32],[5.8,.38],[6.9,-.25],[11.4,.25],[12.4,0],[39.8,-.12],[41.6,.22],[43.4,.28],[46.0,.15],[47.5,.18],[48,.18]],4,.5),
  dry:K([[0,0],[12.4,-.35],[13.2,.35],[14.0,0],[40.2,.38],[42.8,.38],[44.8,.45],[46.8,.1],[47.5,0],[48,0]],3.5,.6),
  tai:K([[0,0],[2.6,-.25],[3.2,.5],[6.8,-.5],[11.4,-.5],[12.2,.2],[18.0,.6],[39.8,.55],[41.6,-.55],[43.4,-.6],[46.6,-.1],[47.5,0],[48,0]],3,.35),
  kep:K([[0,0],[2.2,0],[2.6,1],[2.95,1],[3.3,.1],[17.0,.95],[17.5,.1],[47.2,0],[48,0]],9,.7),
  as:K([[0,0],[2.5,.2],[3.1,-.35],[3.5,.2],[11.6,.2],[17.3,-.3],[28.5,.25],[35.4,-.4],[36.0,.2],[43.4,-.2],[45.6,.35],[47.4,0],[48,0]],5,.35),
  acuoi:K([[0,0],[3.4,1],[4.8,0],[18.2,1],[19.6,0],[29.2,1],[31.8,1],[34.0,0],[45.8,1],[47.2,0],[48,0]],9,.9)
});

// ---------- ĐẠO CỤ TỰ VẼ (không đụng the-gioi-2.js)
// 1. Đũa tập gắp hình dê con tự vẽ (2 thanh tre + bản lề + đầu dê con tai cụp, hai sừng nhỏ)
function taoDuaDe(){
  const g=new T.Group;
  const tre=new T.MeshStandardMaterial({color:'#e5be78',roughness:.45});
  const khop=new T.MeshStandardMaterial({color:'#f28d79',roughness:.42});
  const kem=new T.MeshStandardMaterial({color:'#fff3de',roughness:.5});
  const sung=new T.MeshStandardMaterial({color:'#d6a76c',roughness:.48});
  const matD=new T.MeshStandardMaterial({color:'#221c26',roughness:.25});
  const a=new T.Group,b=new T.Group;
  const thanh=()=>new T.Mesh(new T.CylinderGeometry(.024,.044,2.15,12),tre);
  const t1=thanh();t1.position.y=-1.05;a.add(t1);
  const t2=thanh();t2.position.y=-1.05;b.add(t2);
  a.position.x=-.08;b.position.x=.08;
  g.add(a,b);
  // bản lề nối hai đầu đũa
  const bl=new T.Mesh(new T.BoxGeometry(.26,.14,.14),khop);bl.position.y=.04;g.add(bl);
  // đầu dê con tự nghĩ (tai cụp, 2 sừng nhỏ, không logo)
  const dau=new T.Group;dau.position.set(0,.26,0);
  const so=new T.Mesh(new T.SphereGeometry(.20,18,14),kem);so.scale.set(1.08,.95,.92);dau.add(so);
  for(const s of[-1,1]){
    const tai=new T.Mesh(new T.SphereGeometry(.10,12,10),kem);tai.scale.set(.52,1.15,.42);tai.position.set(s*.21,-.04,0);tai.rotation.z=s*.55;dau.add(tai);
    const sg=new T.Mesh(new T.ConeGeometry(.045,.15,10),sung);sg.position.set(s*.09,.19,-.01);sg.rotation.z=-s*.25;dau.add(sg);
    const mt=new T.Mesh(new T.SphereGeometry(.028,10,8),matD);mt.position.set(s*.075,.02,.17);dau.add(mt);
  }
  const mui=new T.Mesh(new T.SphereGeometry(.026,10,8),khop);mui.position.set(0,-.04,.185);dau.add(mui);
  g.add(dau);
  g.dat=(kep)=>{const ang=mix(.14,.012,cl(kep));a.rotation.z=-ang;b.rotation.z=ang};
  g.dat(0);
  return g;
}

// 2. Trang giấy nổi trên biển phở (Cổng 2: khung giấy vở ô ly + mặt cổng m.matCong)
function taoTrangNoi(matCong){
  const g=new T.Group;
  const c=document.createElement('canvas');c.width=512;c.height=768;const x=c.getContext('2d');
  x.fillStyle='#fcfaf2';x.fillRect(0,0,512,768);
  x.strokeStyle='rgba(105,165,220,.45)';x.lineWidth=2;
  for(let i=0;i<512;i+=24){x.beginPath();x.moveTo(i,0);x.lineTo(i,768);x.stroke()}
  for(let j=0;j<768;j+=24){x.beginPath();x.moveTo(0,j);x.lineTo(512,j);x.stroke()}
  x.strokeStyle='#e06c75';x.lineWidth=4;x.beginPath();x.moveTo(58,0);x.lineTo(58,768);x.stroke();
  for(let j=64;j<740;j+=84){x.fillStyle='#c8cfd8';x.beginPath();x.arc(24,j,10,0,V2);x.fill()}
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  const mGiay=new T.MeshStandardMaterial({map:tx,roughness:.85,side:T.DoubleSide});
  // Khung 4 viền quanh cửa sổ cổng 4.8x6.6
  const W_=5.6,H_=7.4,iw=4.8,ih=6.6,bw=(W_-iw)/2,bh=(H_-ih)/2;
  const thanh=(w,h,px,py)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,.08),mGiay);o.position.set(px,py,0);g.add(o)};
  thanh(W_,bh,0,(ih+bh)/2);thanh(W_,bh,0,-(ih+bh)/2);
  thanh(bw,ih,-(iw+bw)/2,0);thanh(bw,ih,(iw+bw)/2,0);
  // Mặt cổng m.matCong
  const cong=new T.Mesh(new T.PlaneGeometry(iw,ih),matCong);
  cong.position.z=.01;g.add(cong);
  // Viền sáng nhẹ quanh mép giấy để khớp màu hai bên cổng
  const vien=new T.Mesh(new T.PlaneGeometry(iw+.18,ih+.18),new T.MeshBasicMaterial({color:'#fff6dc',transparent:true,opacity:.22,side:T.DoubleSide}));
  vien.position.z=-.02;g.add(vien);
  g.position.set(...P2_A);
  return g;
}

// 3. Ô cửa sáng trên trang vở (Cổng 3 về quán phở)
function taoCuaSang(matCong){
  const g=new T.Group;
  const W_=5.6,H_=7.4,iw=4.8,ih=6.6,bw=(W_-iw)/2,bh=(H_-ih)/2;
  const mKhung=new T.MeshStandardMaterial({color:'#fff4d2',emissive:'#ffcf70',emissiveIntensity:.35,roughness:.6});
  const thanh=(w,h,px,py)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,.12),mKhung);o.position.set(px,py,0);g.add(o)};
  thanh(W_,bh,0,(ih+bh)/2);thanh(W_,bh,0,-(ih+bh)/2);
  thanh(bw,ih,-(iw+bw)/2,0);thanh(bw,ih,(iw+bw)/2,0);
  const cong=new T.Mesh(new T.PlaneGeometry(iw,ih),matCong);cong.position.z=.01;g.add(cong);
  g.position.set(...P3_A);
  return g;
}

// 4. Bé Dê nét bút chì (thân dẹt như tranh vẽ chì trên giấy, vẫn rõ mặt, sừng, áo GOAT)
function taoDeChi(){
  const g=new T.Group;
  const c=document.createElement('canvas');c.width=512;c.height=768;const x=c.getContext('2d');
  x.clearRect(0,0,512,768);
  const net=(fn)=>{x.strokeStyle='#2c303a';x.lineWidth=11;x.lineCap='round';x.lineJoin='round';fn();x.stroke();x.strokeStyle='rgba(44,48,58,.45)';x.lineWidth=5;x.save();x.translate(3,2);fn();x.stroke();x.restore()};
  // nền giấy cắt theo dáng Bé Dê
  x.fillStyle='#fcf8ee';
  x.beginPath();x.ellipse(256,210,132,125,0,0,V2);x.fill();
  x.fillRect(156,315,200,230);
  x.fillRect(175,545,62,155);x.fillRect(275,545,62,155);
  // áo đen nét chì + chữ GOAT
  x.fillStyle='#3a3d46';x.fillRect(160,320,192,165);
  x.fillStyle='#f8f3e4';x.font='900 54px sans-serif';x.textAlign='center';x.fillText('GOAT',256,422);
  // quần xanh bút chì
  x.fillStyle='#7ea8d8';x.fillRect(165,485,182,70);
  // nét chì viền đầu, tai, sừng, mắt, mũi
  net(()=>{x.beginPath();x.ellipse(256,210,126,118,0,0,V2)});
  // 2 tai
  net(()=>{x.beginPath();x.ellipse(115,220,30,62,.35,0,V2)});
  net(()=>{x.beginPath();x.ellipse(397,220,30,62,-.35,0,V2)});
  // 2 sừng
  net(()=>{x.beginPath();x.moveTo(195,105);x.quadraticCurveTo(175,45,212,35);x.quadraticCurveTo(222,72,226,98)});
  net(()=>{x.beginPath();x.moveTo(317,105);x.quadraticCurveTo(337,45,300,35);x.quadraticCurveTo(290,72,286,98)});
  // mắt tròn to biểu cảm
  x.fillStyle='#242830';x.beginPath();x.arc(210,205,18,0,V2);x.arc(302,205,18,0,V2);x.fill();
  x.fillStyle='#fff';x.beginPath();x.arc(216,198,6,0,V2);x.arc(308,198,6,0,V2);x.fill();
  // mũi & miệng
  net(()=>{x.beginPath();x.moveTo(240,255);x.quadraticCurveTo(256,272,272,255)});
  // viền thân & chân
  net(()=>{x.strokeRect(160,320,192,230)});
  net(()=>{x.strokeRect(178,550,58,145);x.strokeRect(276,550,58,145)});
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  const mat=new T.MeshStandardMaterial({map:tx,transparent:true,alphaTest:.3,roughness:.9,side:T.DoubleSide});
  const than=new T.Mesh(new T.PlaneGeometry(2.6,3.9),mat);than.position.y=1.95;g.add(than);
  // 2 cánh tay bút chì rời để giơ lên ôm Aura
  const tayM=new T.MeshStandardMaterial({color:'#3a3d46',roughness:.9});
  const tl=new T.Mesh(new T.BoxGeometry(.28,1.15,.08),tayM);tl.position.set(-1.12,2.15,.06);
  const tr=new T.Mesh(new T.BoxGeometry(.28,1.15,.08),tayM);tr.position.set(1.12,2.15,.06);
  g.add(tl,tr);
  g.tl=tl;g.tr=tr;
  return g;
}

// 5. Bàn tay chủ quán + Tờ tính tiền "1 tô: 1 aura" (chủ quán CHỈ LÀ BÀN TAY + ống tay áo)
function taoTayChuQuan(){
  const g=new T.Group;
  const da=new T.MeshStandardMaterial({color:'#f0bf99',roughness:.58});
  const ao=new T.MeshStandardMaterial({color:'#d8e6f2',roughness:.75});
  // Cánh tay áo xắn + cổ tay
  const ong=new T.Mesh(new T.CylinderGeometry(.30,.36,2.8,18),ao);ong.rotation.z=PI/2;ong.position.set(2.1,0,0);g.add(ong);
  const co=new T.Mesh(new T.CylinderGeometry(.20,.24,.7,16),da);co.rotation.z=PI/2;co.position.set(.55,0,0);g.add(co);
  // Lòng bàn tay
  const ban=new T.Mesh(new T.BoxGeometry(.65,.18,.58),da);ban.position.set(0,0,0);g.add(ban);
  // 4 ngón tay + ngón cái
  const ngon=[];
  for(let i=0;i<4;i++){
    const f=new T.Mesh(new T.CapsuleGeometry(.065,.34,6,10),da);
    f.rotation.z=PI/2;f.position.set(-.45,0,-.19+i*.125);g.add(f);ngon.push(f);
  }
  const cai=new T.Mesh(new T.CapsuleGeometry(.075,.28,6,10),da);cai.rotation.set(0,.5,PI/2);cai.position.set(-.12,.08,.34);g.add(cai);
  // Tờ tính tiền "1 tô: 1 aura" chữ cực đậm rõ cho màn điện thoại
  const c=document.createElement('canvas');c.width=512;c.height=384;const x=c.getContext('2d');
  x.fillStyle='#fffdf4';x.fillRect(0,0,512,384);
  x.strokeStyle='#2c2620';x.lineWidth=10;x.strokeRect(14,14,484,356);
  x.fillStyle='#8c4a20';x.font='900 42px sans-serif';x.textAlign='center';x.fillText('PHIẾU TÍNH TIỀN',256,84);
  x.strokeStyle='#b8a890';x.lineWidth=4;x.beginPath();x.moveTo(46,112);x.lineTo(466,112);x.stroke();
  x.fillStyle='#1c1816';x.font='900 76px Dela, sans-serif';x.fillText('1 tô: 1 aura',256,232);
  x.fillStyle='#c43c2b';x.font='700 34px sans-serif';x.fillText('TRẢ NGAY',256,315);
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  const toGiay=new T.Mesh(new T.PlaneGeometry(1.38,1.04),new T.MeshStandardMaterial({map:tx,roughness:.75,side:T.DoubleSide}));
  toGiay.position.set(-.78,.52,.18);toGiay.rotation.set(-.06,-.10,.03);
  g.add(toGiay);
  g.toGiay=toGiay;g.ngon=ngon;
  return g;
}

// ---------- Hạt nổ / bọt nước / vụn tẩy
const NO=[
  {b:M_.kep,w:0,p:[0,2.75,3.75],n:14,c:['#fff6d8','#ffcf5a'],v:3.5,g:4,d:1.0,s:.08},
  {b:M_.tom,w:0,p:[0,2.50,3.85],n:28,c:['#ffe8a8','#ffd27a','#ffffff'],v:5.2,g:14,d:1.4,s:.07,len:1.4,r:.25},
  {b:M_.nuoc1,w:0,p:[0,2.50,3.85],n:42,c:['#ffe59e','#ffd070','#ffffff'],v:7.5,g:14,d:1.2,s:.09,len:1.5,r:.6},
  {b:M_.dapBe,w:1,p:[0,.4,0],n:46,c:['#ffe8a6','#fff7de','#d4a848'],v:10,g:14,d:1.8,s:.15,len:1.3,r:1.4},
  {b:M_.ngaBe,w:1,p:[2.1,.4,5.8],n:32,c:['#ffe8a6','#ffffff'],v:7.5,g:12,d:1.5,s:.13,len:1.2,r:.8},
  {b:M_.damTay,w:2,p:[-3.6,1.2,3.0],n:44,c:['#f5efe0','#e8dfc8','#3b76c4','#e05448'],v:9.5,g:13,d:1.8,s:.16,v_:1},
  {b:M_.om,w:2,p:[0,2.4,2.8],n:48,c:['#ffe27a','#ff7ab8','#7ff0ff','#ffffff'],v:8.5,g:4,d:1.8,s:.16},
  {b:M_.veGhe,w:0,p:[0,2.6,3.85],n:24,c:['#ffe8a8','#ffffff'],v:5.0,g:10,d:1.1,s:.08}
];

let m,W,DE,DE_CHI,AU,DUA,TRANG_NOI,CUA_SANG,TAY_CQ,DI,FX;
const e_=new T.Euler,q_=new T.Quaternion,p1=V(),p2=V(),p3=V(),m4=new T.Matrix4,HET=new T.Matrix4;
const P={duoi:0,taiy:0,nang:0,trz:0,vui:0,kinh:0,tl:[0,0,0],tr:[0,0,0],cl:[0,0,0,0],cr:[0,0,0,0]};

function datDe(b){
  const t=b*B,g=choDe(b),k=n=>k_[n](t);
  const chay=nh(b,14.6,17.2)||nh(b,20.4,22.4)?1:0;
  const f=b*V2;
  Object.assign(P,{
    sq:k('sq')+.012*Math.sin(b*PI)*(b<6.6||b>46?1:0),
    mi:k('mi'),nhinx:k('nhinx'),nhiny:k('nhiny'),mato:k('mato'),
    mayl:k('may'),mayr:k('may')*.92,nghieng:0,
    drx:k('drx'),dry:k('dry'),drz:0,
    tai:k('tai')+(chay?.2*Math.sin(f*2):0),vai:chay?.22*Math.sin(f*2+1):0,
    ha:cl(k('ha')),trx:0,nhayl:nh(b,1.2,1.4)?.9:0,nhayr:nh(b,1.2,1.4)?.9:0,
    rau:.08*Math.sin(b*PI),rauz:.06*Math.sin(b*PI*.5),duoiz:.25*Math.sin(b*PI*2)
  });
  P.nang=0;P.trz=0;
  // Hai tay cầm đũa phía trước bàn lúc ở quán phở, hoặc vung lúc chạy
  const oQuan=b<6.6||b>=M_.veGhe;
  P.tl[0]=oQuan?1.05:1.4;P.tl[1]=oQuan?2.15:2.0;P.tl[2]=oQuan?1.25:.5;
  P.tr[0]=oQuan?1.05:1.5;P.tr[1]=oQuan?2.25+(.35*k('kep')):2.1;P.tr[2]=oQuan?1.35:.6;
  P.cl[0]=P.cr[0]=.45;P.cl[1]=P.cr[1]=P.cl[2]=P.cr[2]=P.cl[3]=P.cr[3]=0;
  if(chay){
    for(const[a,s]of[[P.cl,0],[P.cr,PI]]){const h=f+s;a[1]=.15+.85*Math.max(0,Math.sin(h));a[2]=1.0*Math.cos(h);a[3]=-.5*Math.sin(h-.6)}
    P.nang=.2*Math.abs(Math.sin(f));
  }
  const bay=nh(b,6.8,11.4)||nh(b,22.4,24.4)||nh(b,38.4,39.4);
  if(bay){for(const[a,s]of[[P.cl,0],[P.cr,PI]]){a[1]=.35+.5*Math.max(0,Math.sin(b*V2+s));a[2]=.6*Math.cos(b*V2+s)-.2;a[3]=.45}}
  // Trả Aura (b=43.0..44.4): đưa tay phải sang phải trao Aura
  if(nh(b,43.0,44.8)){const u=Math.sin(cl((b-43.0)/1.8)*PI);P.tr[0]=mix(1.05,2.2,u);P.tr[1]=mix(2.25,2.7,u);P.tr[2]=mix(1.35,1.8,u)}

  const laChi=!!g.chi;
  DE.root.visible=!laChi;
  DE.root.scale.setScalar(g.s);
  e_.set(...g.r,'YXZ');DE.root.quaternion.setFromEuler(e_);
  p1.set(0,-HS*g.s,0).applyQuaternion(DE.root.quaternion);
  DE.root.position.set(...g.c).add(p1);
  P.gio=bay?[0,1,0]:[.04*Math.sin(b),0,0];
  DE.dat(P);

  // Đũa tập gắp hình dê con gắn theo tay phải Bé Dê (hiện ở quán & biển phở)
  DUA.visible=!laChi&&(b<38.4||b>=M_.veGhe);
  if(DUA.visible){
    if(oQuan&&!nh(b,39.4,46.8)){
      // Ở quán: đũa dê to rõ, hai đầu kẹp sát hai bên Aura trên mặt tô
      DUA.position.set(.38,3.62,3.45);
      DUA.rotation.set(.45,-.28,-.22);
      DUA.scale.setScalar(1.05);
    }else if(oQuan){
      // Lúc bị đòi tiền / trả Aura: cầm đũa hạ thấp bên cạnh
      DUA.position.set(-1.05,3.05,2.85);
      DUA.rotation.set(.35,.2,.4);
      DUA.scale.setScalar(.78);
    }else{
      DUA.position.copy(DE.tay[1].g.position).add(V(.2,.45,.35));
      DUA.rotation.set(.4,.2,-.3);
      DUA.scale.setScalar(.75);
    }
    DUA.dat(k('kep'));
  }

  // Bé Dê nét bút chì trong Trang vở (w=2), ẩn khi đã nhảy qua cổng 3
  DE_CHI.visible=laChi&&b<37.95;
  if(laChi){
    DE_CHI.position.set(g.c[0],Math.max(.05,g.c[1]-HS*.86),g.c[2]);
    DE_CHI.rotation.set(g.r[0],g.r[1],0,'YXZ');
    DE_CHI.scale.setScalar(g.s);
    const om_=nh(b,M_.om,M_.qua3);
    const chayC=nh(b,25.2,28.3);
    DE_CHI.tl.rotation.z=om_?.85:chayC?.45*Math.sin(f*2):.15;
    DE_CHI.tr.rotation.z=om_?-.85:chayC?-.45*Math.sin(f*2):-.15;
  }
  return g;
}

function datAura(b,g){
  const t=b*B,k=n=>k_[n](t);
  let s=.44,ry=0,rx=0,rz=0,vis=1,di=0,ngoi=0,ty=[[-.3,.5],[-.3,.5]],ha=0;
  const nhay=(A,C,u,h)=>p1.set(mix(A[0],C[0],u),mix(A[1],C[1],u)+4*h*u*(1-u),mix(A[2],C[2],u));

  if(b<M_.kep||b>=M_.veDau){
    // Tắm giữa hai đầu đũa trên mặt nước tô
    p1.set(0,2.58+.06*Math.sin(b*V2),3.85);
    ry=.25*Math.sin(b*PI);ngoi=1;ty=[[-.4+.25*Math.sin(b*V2),.6],[-.4-.25*Math.sin(b*V2),.6]];
  }else if(b<M_.tom){
    // Trượt vọt khỏi đũa
    const u=cl((b-M_.kep)/(M_.tom-M_.kep));
    nhay([0,2.58,3.85],[0,2.50,3.85],u,.85);rz=PI*u;ha=1;
  }else if(b<M_.lan){
    // Nhô đầu cười trên mặt nước tô rồi lặn
    const u=cl((b-M_.tom)/(M_.lan-M_.tom));
    p1.set(.12*Math.sin(u*PI*3),mix(2.50,2.62,Math.sin(u*PI)),3.85);
    ry=PI*.15*Math.sin(b*V2);ty=[[-2.2,.6],[-2.2,.6]];ha=1;
  }else if(b<M_.qua1){
    // Lặn xuống dưới mặt nước cổng
    const u=cl((b-M_.lan)/1.2);
    p1.set(0,mix(2.52,1.6,u),3.85);vis=b<M_.lan+1.0;rx=PI*u;
  }else if(b<15.0){
    // Ở biển phở: ló ra trên sợi phở phía trước (z~5.5) trêu Bé Dê
    const u=cl((b-10.8)/1.4);
    p1.set(mix(1.2,2.4,u),mix(.4,1.3,u)+.25*Math.sin(b*V2),mix(4.2,5.8,u));
    s=.75;ry=-.6;ty=[[-1.8,.7],[-1.8,.7]];ha=1;vis=b>10.5;
  }else if(b<20.0){
    // Nhảy né Bé Dê trượt ngã trên sợi phở
    const u=cl((b-17.0)/1.4);
    nhay([2.4,1.3,5.8],[.5,1.2,-1.5],em(u),2.6);s=.75;ry=PI*.4;ha=1;
  }else if(b<M_.qua2){
    // Nhảy thẳng vào trang giấy nổi (0, 3.6, -7.5)
    const u=cl((b-20.0)/2.6);
    nhay([.5,1.2,-1.5],[0,3.2,-7.6],em(u),2.2);s=.75;vis=b<22.8;ha=1;
  }else if(b<28.4){
    // Trong trang vở: chạy núp sau cục tẩy (-4.8, 0, 2.8)
    const u=cl((b-24.8)/3.0);
    p1.set(mix(-1.2,-4.6,em(u)),1.1+.35*Math.abs(Math.sin(b*V2)),mix(5.2,2.6,em(u)));
    s=.68;ry=.8;ha=1;
  }else if(b<31.4){
    // Thò ra khỏi cục tẩy cười khanh khách
    p1.set(-3.4,1.55+.2*Math.sin(b*V2),2.8);s=.68;ry=.9;ty=[[-2.1,.7],[-2.1,.7]];ha=1;
  }else if(b<35.4){
    // Tò mò bước lại gần Bé Dê đang nằm im giả thua (-0.5, 1.0, 3.4)
    const u=cl((b-32.4)/2.8);
    p1.set(mix(-3.4,-.2,em(u)),1.15+.18*Math.abs(Math.sin(b*V2)),mix(2.8,3.2,em(u)));
    s=.68;ry=.5;
  }else if(b<M_.qua3){
    // Bị Bé Dê ôm gọn trước ngực, nhảy vào ô cửa sáng!
    p1.set(g.c[0],g.c[1]-.55,g.c[2]+.55);s=.58;di=1;ha=1;
    ty=[[-2.6+.3*Math.sin(b*16),.4],[-2.6-.3*Math.sin(b*16),.4]];
  }else if(b<M_.tra){
    // Về quán phở: ngồi trong tay Bé Dê trên bàn
    p1.set(0,3.25,2.95);s=.46;di=1;
  }else if(b<M_.rutTay){
    // Bé Dê đặt Aura vào lòng bàn tay chủ quán
    const u=cl((b-M_.tra)/(M_.rutTay-M_.tra));
    nhay([0,3.25,2.95],[.95,3.25,3.65],em(u),.55);s=.46;
  }else if(b<45.3){
    // Bị tay chủ quán rút ra mép phải (khuất trong <=0.5s)
    const u=cl((b-M_.rutTay)/(45.3-M_.rutTay));
    p1.set(mix(.95,3.2,vao(u)),3.25,3.75);s=.46;vis=b<45.1;
  }else{
    // AURA LÉN LÓ RA NGAY SAU LƯNG BÀN TAY CHỦ QUÁN rồi nhảy tót lại vào giữa đũa!
    const u=cl((b-45.3)/(M_.veDau-45.3));
    if(u<.28){
      const k2=u/.28;
      p1.set(mix(1.35,.88,em(k2)),mix(3.15,3.35,em(k2)),3.45);
      s=.46;ry=-.55;ty=[[-2.4,.7],[-2.4,.7]];ha=1;
    }else{
      const k2=(u-.28)/.72;
      nhay([.88,3.35,3.45],[0,2.58,3.85],em(k2),1.45);
      s=.44;ry=mix(-.55,0,k2);rz=V2*em(k2);ty=[[-2.6,.6],[-2.6,.6]];ha=1;
    }
  }
  AU.root.position.copy(p1);AU.root.rotation.set(rx,ry,rz,'YXZ');AU.root.scale.setScalar(s);AU.root.visible=!!vis;
  AU.dat(b,{sq:cl(k('as'),-.42,.42),cuoi:k('acuoi'),tl:ty[0],tr:ty[1],di,ngoi,ha,lx:0,ly:0});
}

function datTayChuQuan(b){
  // Chủ quán CHỈ LÀ BÀN TAY + ống tay áo, xuất hiện từ 19.8s (b=39.6) tới 22.8s (b=45.6)
  const hienTay=b>=M_.hoaDon&&b<46.0;
  TAY_CQ.visible=hienTay;
  if(!hienTay)return;
  // Tờ hóa đơn hiện từ b=39.6 đến b=43.0 (1.7 giây > 0.7s)
  TAY_CQ.toGiay.visible=b>=M_.hoaDon&&b<43.0;
  if(b<43.0){
    const u=em((b-M_.hoaDon)/.55);
    TAY_CQ.position.set(mix(3.6,1.02,u),3.15,4.55);
    TAY_CQ.rotation.set(0,.08,0);
  }else if(b<M_.rutTay){
    // Xòe tay đón Aura
    const u=em((b-43.0)/.4);
    TAY_CQ.position.set(mix(1.02,.95,u),3.05,3.75);
    TAY_CQ.rotation.set(.15,.06,0);
  }else{
    // Nắm Aura rút ra mép phải (<=0.5s là khuất khỏi khung)
    const u=vao(cl((b-M_.rutTay)/1.1));
    TAY_CQ.position.set(mix(.95,3.4,u),3.15,3.75);
    TAY_CQ.rotation.set(.15,.06,0);
  }
}

function datFX(b){
  let i=0,j=0;const c=new T.Color,S=FX.cau.instanceMatrix.count,Z=FX.hop.instanceMatrix.count,w=TG(b);
  NO.forEach((o,q)=>{
    const u=e0(b,o.b);if(w!=o.w||u<0||u>o.d)return;
    for(let k=0;k<o.n;k++){
      const a=k*2.39996+q,y=1-(k+.5)/o.n*(o.len?1:2),r=Math.sqrt(1-y*y),sp=o.v*(.45+.75*rnd(k*3+q)),e=(1-Math.exp(-2.2*u))/2.2;
      p1.set(Math.cos(a)*r,y*(o.len||1),Math.sin(a)*r);
      p2.set(...o.p).addScaledVector(p1,sp*e+(o.r||.12));p2.y-=o.g*u*u*.5;
      const s=o.s*(.5+.9*rnd(k+q*7))*em((1-u/o.d)*2.2);
      q_.setFromEuler(e_.set(u*4*rnd(k)+k,k,u*5*rnd(k+3)));m4.compose(p2,q_,p3.setScalar(s));
      c.set(o.c[k%o.c.length]);
      if(o.v_){if(j<Z){FX.hop.setMatrixAt(j,m4);FX.hop.setColorAt(j++,c)}}else if(i<S){FX.cau.setMatrixAt(i,m4);FX.cau.setColorAt(i++,c)}
    }
  });
  for(;i<S;i++)FX.cau.setMatrixAt(i,HET);for(;j<Z;j++)FX.hop.setMatrixAt(j,HET);
  for(const o of[FX.cau,FX.hop]){o.instanceMatrix.needsUpdate=true;if(o.instanceColor)o.instanceColor.needsUpdate=true}
  // Vòng sáng mặt tô lúc Aura / Bé Dê rơi xuống
  if(W[0].vien){
    let vu=0;for(const x of[M_.tom,M_.nuoc1]){const u=e0(b,x);if(u>0&&u<.65)vu=u/.65}
    W[0].vien.visible=vu>0;W[0].vien.scale.setScalar(.3+1.4*ra(vu));
  }
}

let hienTai=-1;
function hien(w){W.forEach((x,k)=>x.g.visible=k==w);if(hienTai!=w){G2.batDen(m,W[w].den);hienTai=w}}
const MAT1=new T.Plane(V(0,-1,0),22.05),MAT2=new T.Plane(V(0,0,-1),12.05),MAT3=new T.Plane(V(0,0,-1),11.25);

function dat(t){
  const b=vong(t)/B,w=TG(b),c=cuaMay(b);
  lechLong();DI.matrix.identity();DI.updateMatrixWorld(true);
  W[w].dat(b);
  const g=datDe(b);datAura(b,g);datTayChuQuan(b);datFX(b);hien(w);
  const sTn=w==1?em((b-19.2)/.9):0;
  TRANG_NOI.visible=sTn>.01;
  TRANG_NOI.scale.setScalar(Math.max(.001,sTn));
  TRANG_NOI.position.y=P2_A[1]+.14*Math.sin(b*PI*.5)*(1-em((b-22.8)/.8));
  const sCs=w==2?em((b-35.2)/.8):0;
  CUA_SANG.visible=sCs>.01;
  CUA_SANG.scale.setScalar(Math.max(.001,sCs));
  FX.cau.visible=FX.hop.visible=true;

  const dich=[g.c[0],Math.max(1.2,g.c[1]-.8),g.c[2]];
  const cu=W[w].ct;
  // Tăng tương phản bóng nhẹ trên Biển phở (w=1) để sợi phở đậm bóng hơn nền trời theo lời chấm Claude
  const out={...c,nang:{...cu.nang,dich},vom:{...cu.vom,dich},toi:w==1?.14:.08};
  const gan=Math.min(...[M_.qua1,M_.qua2,M_.qua3].map(x=>Math.abs(b-x)));
  out.ao=(w==1?.72:.52)*em((gan-.10)/.55);out.aoxa=w==1?1.1:.85;
  out.aomau=['#4a2810','#6b4312','#3a5678'][w];

  // Ba cổng liền mạch: luôn vẽ thế giới bên kia mỗi khi mặt cổng đang hiện (không bao giờ còn ảnh cũ)
  let q=null;
  if(w==0)q={M:M1,k:1,cat:MAT1,vien:'#ffe298',gon:.35+1.4*Math.exp(-Math.max(0,e0(b,M_.tom))*2.5)*(b>M_.tom?1:0)+1.6*Math.exp(-Math.max(0,e0(b,M_.nuoc1))*3)*(b>M_.nuoc1?1:0)};
  else if(w==1&&TRANG_NOI.visible)q={M:M2,k:2,cat:MAT2,vien:'#fff8e6',gon:0};
  else if(w==2&&CUA_SANG.visible)q={M:M3,k:0,cat:MAT3,vien:'#ffe8b0',gon:0};

  const cg=m.matCong.uniforms;
  cg.gio.value=b;cg.gon.value=q?q.gon:0;
  cg.vienm.value.set(q?q.vien:'#000').multiplyScalar(.45);
  cg.phu.value.set(1,1,1,0);

  if(q){
    const kq=q.k,cb=W[kq].ct,dv=kq==1?[0,2,0]:kq==2?[0,2,2]:[0,2.5,3.5];
    q.ct={nhin:dv,nang:{...cb.nang,dich:dv},vom:{...cb.vom,dich:dv}};
    q.vao=()=>{
      hien(kq);W[kq].dat(b);
      FX.cau.visible=FX.hop.visible=false;TAY_CQ.visible=false;
      q.dv=DE.root.visible;q.av=AU.root.visible;q.cv=DE_CHI.visible;
      if(kq==1){
        // Cổng 1 (tỉ lệ 10x): không phóng đại nhân vật 10x; hiện Bé Dê rơi trong biển phở khi đã chạm nước
        DI.matrix.identity();
        DE.root.visible=b>=M_.nuoc1&&b<M_.qua1;
        if(DE.root.visible){const p_=D1(b);DE.root.scale.setScalar(.88);DE.root.position.set(p_[0],p_[1]-HS*.88,p_[2])}
        AU.root.visible=false;DE_CHI.visible=false;
      }else{
        DI.matrix.copy(q.M);DI.updateMatrixWorld(true);
        if(kq==2){DE.root.visible=false;DE_CHI.visible=false;AU.root.visible=false}
        if(kq==0){DE.root.visible=false;DE_CHI.visible=false;AU.root.visible=false}
      }
      DI.updateMatrixWorld(true);
    };
    q.ra=()=>{
      hien(w);DI.matrix.identity();DI.updateMatrixWorld(true);
      FX.cau.visible=FX.hop.visible=true;
      DE.root.visible=q.dv;AU.root.visible=q.av;DE_CHI.visible=q.cv;
      datDe(b);datTayChuQuan(b);
    };
    out.hai=q;
  }
  return out;
}

// Chữ mở đầu hiện dần từ cuối phim (b>=47.2 nối mượt qua b=0) — theo đề xuất N15 đã duyệt
function veChu(t){
  const x=m.lop,b=vong(t)/B;
  x.clearRect(0,0,1080,1920);
  const ve=(s,Y,alpha,co=104,mau='#fff6e0')=>{
    if(alpha<=.01)return;
    x.save();x.globalAlpha=cl(alpha);x.translate(540,Y);
    x.rotate(.018*Math.sin(b*PI));
    x.textAlign='center';x.lineJoin='round';x.font=`400 ${co}px Dela`;
    x.lineWidth=28;x.strokeStyle='#2c1810';x.strokeText(s,0,0);
    x.fillStyle=mau;x.fillText(s,0,0);x.restore();
  };
  // Hiện dần từ b=47.2 -> 48(=0), giữ rõ 0..3.0, tắt mượt 3.0..3.5
  let aMo=0;
  if(b>=47.2)aMo=em((b-47.2)/.8);
  else if(b<3.5)aMo=b<3.0?1:1-vao((b-3.0)/.5);
  ve('Đũa dê bắt aura?',290,aMo,98,'#fff6e0');
}

window.soPhu=()=>9;
window.seek=(t,n=8,so=0)=>{veChu(t);m.chup(t,n,dat,.55/60,so)};
window.ready=(async()=>{
  m=san({...(window.NHO?(/nho2/.test(location.search)?{w:360,h:640}:{w:540,h:960}):{w:1080,h:1920}),sau:1,gan:.28,xa:240});
  m.nen.visible=false;
  const f=await taiPhong('phong/dela.ttf','Dela');
  W=[G2.taoQuanPho(m,f),G2.taoBienPho(m),G2.taoTrangVo(m)];
  // Làm sợi phở trong Biển phở đậm bóng hơn một chút (theo lời chấm Claude)
  if(W[1].pho)W[1].pho.forEach(o=>o.traverse(c=>{if(c.isMesh&&c.material&&c.material.color){c.material.roughness=.52;c.castShadow=c.receiveShadow=true}}));
  DE=deBong({matdep:1,do:{ao:'#1b1722',in:'#fff6e6',quan:'#6f9fe6'}});
  DE_CHI=taoDeChi();
  AU=G1.taoAura();
  DUA=taoDuaDe();
  TRANG_NOI=taoTrangNoi(m.matCong);W[1].g.add(TRANG_NOI);
  CUA_SANG=taoCuaSang(m.matCong);W[2].g.add(CUA_SANG);
  TAY_CQ=taoTayChuQuan();W[0].g.add(TAY_CQ);
  DI=new T.Group;DI.matrixAutoUpdate=false;DI.add(DE.root,DE_CHI,AU.root,DUA);
  m.sc.add(DI);
  HET.makeScale(0,0,0);
  const hm=new T.MeshStandardMaterial({color:'#fff',roughness:.35,emissive:'#fff',emissiveIntensity:.16});
  FX={cau:new T.InstancedMesh(new T.SphereGeometry(1,14,10),hm,150),hop:new T.InstancedMesh(new T.BoxGeometry(1,1,1),hm,150)};
  for(const o of[FX.cau,FX.hop]){o.frustumCulled=false;o.setColorAt(0,new T.Color('#fff'));m.sc.add(o)}
  window._m=m;window._W=W;window._DE=DE;window.suKien={B,dai:DAI,M:M_};
})();
