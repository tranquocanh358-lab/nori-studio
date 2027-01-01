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
  nuoc1:8.1,    // 4.05s: Bé Dê chạm mặt nước tô
  qua1:9.0,     // 4.5s: CỔNG 1 -> Biển phở
  dapBe:11.4,   // 5.7s: Bé Dê đáp xuống bè lá húng
  truot:17.2,   // 8.6s: lần thử 2, trượt chân trên sợi phở
  ngaBe:18.0,   // 9.0s: ngã ngồi "bịch"
  nhay2:21.8,   // 10.9s: Bé Dê nhảy lao vào trang giấy nổi trước máy quay
  qua2:24.4,    // 12.2s: CỔNG 2 -> Trang vở ô ly
  damTay:28.4,  // 14.2s: lần thử 3 (đã gộp), đâm sầm vào cục tẩy TẨY 2B
  namIm:31.4,   // 15.7s: nằm dài giả thua (1.5s tới b=34.4, lưỡi thè)
  laiGan:34.4,  // 17.2s: Aura tò mò lại gần
  om:35.2,      // 17.6s: Bé Dê bật dậy ôm gọn Aura bên hông (mặt rõ!)
  nhay3:37.0,   // 18.5s: ôm Aura nhảy vào ô cửa sáng trước máy quay
  qua3:38.4,    // 19.2s: CỔNG 3 -> Quán phở
  veGhe:39.4,   // 19.7s: đáp lại ghế sau bàn phở
  hoaDon:39.6,  // 19.8s: bàn tay chủ quán chìa tờ "1 tô: 1 aura" (hạ thấp để lộ mặt Bé Dê xịu)
  tra:43.4,     // 21.7s: Bé Dê đặt Aura vào tay chủ quán
  rutTay:44.4,  // 22.2s: tay chủ quán cầm Aura rút ra mép khung (<=0.5s)
  lenVe:45.3,   // 22.65s: Aura lén ló ra ngay sau lưng tay chủ quán, nhảy lại vào đũa
  veDau:47.4    // 23.7s: Aura yên vị giữa hai đầu đũa, nối vòng
};

// ---------- Ba phép đổi thế giới (khớp tuyệt đối không nhảy hình)
const TO_P=[0,2.46,3.85],S1=10;
const M1=new T.Matrix4().makeTranslation(0,22,0).multiply(new T.Matrix4().makeScale(S1,S1,S1)).multiply(new T.Matrix4().makeTranslation(-TO_P[0],-TO_P[1],-TO_P[2]));
const P2_A=[0,3.6,-7.5],M2=new T.Matrix4().makeTranslation(0,0,19.5);
const P3_A=[0,3.4,-4.5],M3=new T.Matrix4().makeTranslation(0,.9,15.7);

// ---------- Máy quay: [nhịp, x,y,z, ngẩng°, quay°, fov, tiêu cự]
// Sửa #3: kéo lùi máy ở 3.4-4.1s (b=6.8-8.2) để thấy cả người Bé Dê chúi đầu nhảy vào tô
const CA=qua([
  [-1, 0,4.35,10.6,-7,0,35,9],
  [0,  0,4.35,10.6,-7,0,35,9],
  [2.2,0,4.30,10.2,-7.5,0,35,8.5],
  [3.4,0,4.35,10.6,-8.5,0,36,8.5],
  [5.2,0,5.30,10.2,-17,0,39,8.5],
  [6.4,0,6.20,10.2,-22,0,40,8.8],
  [7.2,5.4,4.6,9.4,-10,32,44,8.5],
  [7.8,15.0,4.2,5.0,-2,88,58,15],   // 3.9s: bên hông, đủ cả người chúi đầu
  [8.25,4.2,6.4,5.6,-48,28,48,5.5],
  [8.55,0,4.40,4.05,-86,0,50,3.2],
  [8.7,0,3.66,3.85,-90,0,50,2.8],
  [9.0,0,2.46,3.85,-90,0,50,2.2],
  [9.3,0,1.26,3.85,-90,0,50,2.0]
]);
// Sửa #1: máy theo sau Bé Dê cách >=3.5 đơn vị và lệch lên trên lúc qua cổng 2 (11.2-12.0s)
const CB=qua([
  [8.7, 0,34.0,0,-90,0,50,28],
  [9.0, 0,22.0,0,-90,0,50,22],
  [9.2,0.261,21.261,2.294,-81.245,7.633,51.302,12.923],   // 4,5–5,2s: quay dần từ nhìn xuống sang bên trong 0,7 giây
  [9.4,1.352,20.215,4.965,-70.102,17.347,52.345,13.324],
  [9.6,3.484,18.514,7.344,-57.527,28.31,52.925,13.685],
  [9.8,6.373,16.113,8.741,-44.473,39.69,52.925,13.985],
  [10,9.331,13.209,8.844,-31.898,50.653,52.345,14.212],
  [10.2,11.666,10.186,7.909,-20.755,60.367,51.302,14.352],
  [10.4,11.6,7.8,6.2,-12,68,50,13],
  [10.9,5.5,6.2,9.4,-16,32,44,11],
  [11.4,0,4.8,11.6,-13,0,40,11.5],
  [13.4,0,4.5,11.2,-11,0,39,11],
  [15.2,0.5,4.6,12.2,-12,-2,40,10.5],
  [17.2,1.2,4.4,12.8,-13,-4,41,9.5],
  [18.8,0.8,4.2,11.8,-10,-2,40,9.5],
  [19.6,0.3,5.0,12.4,-12,0,42,11.5],
  [20.4,0.2,5.4,13.6,-14,0,44,12.5],  // 10,2s: lùi máy để thấy cả người
  [21.0,2.0,5.6,14.8,-10,4,48,14.5],
  [21.4,4.4,5.4,13.8,-10,12,50,14.0],
  [22.0,8.8,5.0,9.2,-8,40,50,12.5],
  [22.4,10.4,4.6,-1.8,-10,74,48,10.4],  // 11.2s: bên hông, lùi để đủ sừng và giày
  [23.0,4.0,4.4,-1.2,-8,32,42,6.8],
  [23.2,0,4.3,-1.8,-6,0,42,6.5],   // 11.6s: Bé Dê đã xuyên trang giấy, máy cách cổng 5.7 đơn vị
  [24.0,0,3.7,-5.6,-1,0,42,5.0],   // 12.0s: sát cổng trang giấy, nhìn xuyên rõ sang trang vở
  [24.4,0,3.6,-7.5,0,0,42,4.5],    // 12.2s: Cổng 2
  [25.0,0,3.6,-10.35,0,0,42,4.5]
]);
// Sửa #5 & #6: máy nâng cao nhìn chéo xuống lúc giả thua (15.7-17.2s) & giữ đủ người khi ôm Aura (17.5-18.1s)
const CC=qua([
  [24.0,0,3.7,13.9,-1,0,42,5.0],
  [24.4,0,3.6,12.0,0,0,42,4.5],
  [25.0,0,3.2,9.8,-14,0,40,6.6],     // 12.5s: cúi máy để đủ giày, người ~40% chiều cao
  [26.2,-0.6,3.3,8.8,-7,3,40,6.6],
  [28.0,-1.8,3.1,9.8,-16,6,40,6.8],  // 14.0s: cúi máy, đủ sừng tới giày
  [29.8,-1.0,3.4,8.8,-8,3,40,6.8],
  [31.2,-0.4,10.3,8.5,-62.543,0,44,11.495],
  [32.4,-0.4,11.2,8.7,-63.642,0,44,12.388],   // 16.2s: lùi máy, thấy đủ từ sừng tới chân
  [34.2,-0.4,10.5,8.8,-61.699,0,44,11.812],
  [34.8,0,4.2,9.4,-16,0,38,8.0],
  [35.0,0,3.5,9.6,-11,0,38,8.0],     // 17.5s: Bé Dê bật dậy!
  [36.2,0,3.3,9.2,-9,0,38,7.8],      // 18.1s: Ôm Aura bên hông, mặt Bé Dê cười rõ
  [37.2,0,3.5,4.2,-6,0,36,7.0],
  [38.0,0,3.4,-2.1,-6.8,0,35,6.0],   // 19.0s: nhìn xuyên ô cửa sáng thấy Bé Dê đáp quán phở
  [38.4,0,3.4,-4.5,-7,0,35,6.0],     // 19.2s: Cổng 3
  [39.0,0,3.4,-8.1,-7,0,35,6.0]
]);
const CD=qua([
  [38.0,0,4.30,13.6,-6.8,0,35,9],
  [38.4,0,4.30,11.2,-7,0,35,9],
  [39.2,0,4.35,10.6,-7,0,35,9],
  [48.0,0,4.35,10.6,-7,0,35,9],
  [49.0,0,4.35,10.6,-7,0,35,9]
]);

const TG=b=>b<M_.qua1?0:b<M_.qua2?1:b<M_.qua3?2:0;
const RUNG=[[M_.kep,.07],[M_.tom,.12],[M_.nuoc1,.18],[M_.dapBe,.26],[M_.ngaBe,.28],[M_.damTay,.36],[M_.om,.16],[M_.veGhe,.18]];

// Giữ nguyên máy cũ ngoài hai đoạn sửa để chỉ dựng lại các khung cần thiết.
const CB_CU=qua([
  [8.7, 0,34.0,0,-90,0,50,28],
  [9.0, 0,22.0,0,-90,0,50,22],
  [9.18,8.5,13.6,2.2,-18,78,52,12],   // né sang bên ngay sau cổng 1
  [9.35,13.5,10.6,2.4,-10,82,54,14],  // 4.67s: xa bên hông, đủ cả người
  [9.6,14.2,9.6,2.6,-8,84,54,14],     // 4.8s
  [9.8,14.0,9.0,3.2,-8,82,54,14],
  [10.0,13.4,8.6,4.0,-10,78,52,14],   // 5.0s
  [10.4,11.6,7.8,6.2,-12,68,50,13],
  [10.9,5.5,6.2,9.4,-16,32,44,11],
  [11.4,0,4.8,11.6,-13,0,40,11.5],
  [13.4,0,4.5,11.2,-11,0,39,11],
  [15.2,0.5,4.6,12.2,-12,-2,40,10.5],
  [17.2,1.2,4.4,12.8,-13,-4,41,9.5],
  [18.8,0.8,4.2,11.8,-10,-2,40,9.5],
  [20.4,0.2,4.6,8.2,-8,0,40,10],
  [21.4,4.6,4.4,4.2,-8,42,42,9.0],
  [22.4,10.4,4.6,-1.8,-10,74,48,10.4],  // 11.2s: bên hông, lùi để đủ sừng và giày
  [23.0,4.0,4.4,-1.2,-8,32,42,6.8],
  [23.2,0,4.3,-1.8,-6,0,42,6.5],   // 11.6s: Bé Dê đã xuyên trang giấy, máy cách cổng 5.7 đơn vị
  [24.0,0,3.7,-5.6,-1,0,42,5.0],   // 12.0s: sát cổng trang giấy, nhìn xuyên rõ sang trang vở
  [24.4,0,3.6,-7.5,0,0,42,4.5],    // 12.2s: Cổng 2
  [25.0,0,3.6,-10.35,0,0,42,4.5]
]);
const CC_CU=qua([
  [24.0,0,3.7,13.9,-1,0,42,5.0],
  [24.4,0,3.6,12.0,0,0,42,4.5],
  [25.0,0,3.2,9.8,-14,0,40,6.6],     // 12.5s: cúi máy để đủ giày, người ~40% chiều cao
  [26.2,-0.6,3.3,8.8,-7,3,40,6.6],
  [28.0,-1.8,3.1,9.8,-16,6,40,6.8],  // 14.0s: cúi máy, đủ sừng tới giày
  [29.8,-1.0,3.4,8.8,-8,3,40,6.8],
  [31.2,-0.4,7.6,7.4,-58,8,42,7.4],  // nâng máy nhìn chéo từ trên xuống
  [32.4,-0.4,8.2,7.2,-62,6,42,7.0],  // 16.2s: từ trên chéo, thấy nằm ngang trên ô ly
  [34.2,-0.2,7.4,7.6,-56,4,42,7.4],
  [34.8,0,4.2,9.4,-16,0,38,8.0],
  [35.0,0,3.5,9.6,-11,0,38,8.0],     // 17.5s: Bé Dê bật dậy!
  [36.2,0,3.3,9.2,-9,0,38,7.8],      // 18.1s: Ôm Aura bên hông, mặt Bé Dê cười rõ
  [37.2,0,3.5,4.2,-6,0,36,7.0],
  [38.0,0,3.4,-2.1,-6.8,0,35,6.0],   // 19.0s: nhìn xuyên ô cửa sáng thấy Bé Dê đáp quán phở
  [38.4,0,3.4,-4.5,-7,0,35,6.0],     // 19.2s: Cổng 3
  [39.0,0,3.4,-8.1,-7,0,35,6.0]
]);
function cuaMay(b){
  const w=TG(b),c=(b<M_.qua1?CA:w==1?CB:w==2?CC:CD)(b);
  let sh=0;for(const[q,mag]of RUNG){const x=e0(b,q);if(x>0&&x<.65)sh+=mag*Math.exp(-x*9)*Math.min(1,x*60)*Math.sin(x*48)}
  const p=c[3]*DO,y=c[4]*DO;
  const d=[-Math.sin(y)*Math.cos(p),Math.sin(p),-Math.cos(y)*Math.cos(p)];
  const u=[Math.sin(y)*Math.sin(p),Math.cos(p),Math.cos(y)*Math.sin(p)];
  const v=[c[0]+sh*.28,c[1]+sh*u[1],c[2]+sh*u[2]*.5];
  return{vi:v,nhin:v.map((x,i)=>x+d[i]*c[6]),up:u,fov:c[5],d,khau:.036*cl(c[6]/12,.2,1)};
}

// ---------- Vị trí Bé Dê theo thế giới
const HS=2.4;
// Quán phở mở đầu & nhảy chúi đầu vào tô (ở b=7.8/3.9s thấy toàn thân đang lao xuống tô)
const D0=qua([
  [6.6, 0,3.55,2.15,0],
  [7.0, 0,3.30,2.25,.25],
  [7.5, 0,4.85,3.15,1.25],
  [7.8, 0,4.05,3.60,1.95],
  [8.15,0,2.40,3.85,2.85],
  [8.6, 0,-0.4,3.85,PI],
  [9.0, 0,-2.4,3.85,PI]
]);
// Biển phở: rơi xuống bè, trượt trên sợi phở, rồi nhảy qua trang giấy TRƯỚC máy quay (xuyên ở b=23.0)
const D1=qua([
  [8.1, 0,16.0,0,PI],
  [9.0, 0,9.5,0,PI*.75],
  [10.2,0,5.2,0,PI*.25],
  [11.4,0,HS*.88,0,0],
  [14.2,0,HS*.88,0,0],
  [15.6,.5,HS*.88,2.2,0],
  [16.8,1.1,HS*.88+.4,4.8,.15],
  [17.3,1.5,HS*.88+.1,5.6,-.45],
  [18.0,2.1,HS*.65,5.9,-1.15],
  [19.4,2.1,HS*.65,5.9,-1.15],
  [20.4,1.0,HS*.88,2.6,0],
  [21.4,0.2,HS*.88,-0.8,0],
  [22.4,0,3.6,-4.6,.35],     // 11.2s: nhảy lao về phía trang giấy nổi (máy ở z=+1.8 phía sau!)
  [23.0,0,3.4,-7.8,.2],      // 11.5s: xuyên hẳn qua trang giấy (b>=23.0 chuyển sang thấy bên kia cổng)
  [24.4,0,3.0,-13.0,0]
]);
// Trang vở (Bé Dê nét bút chì): xuất hiện từ b=23.0 phía sau cổng 2, đâm cục tẩy, nằm dài lưỡi thè, ôm Aura, xuyên cổng 3 ở b=37.6
const D2=qua([
  [23.0, 0,2.8,7.2,0],
  [24.4, 0,HS*.82,4.4,0],
  [24.8, 0,HS*.82,3.8,0],    // 12.4s: đủ người từ đầu tới giày trên trang vở!
  [26.6,-1.2,HS*.82,4.4,0],
  [28.0,-2.8,HS*.82,3.4,0],  // 14.0s: lao vào cục tẩy TẨY 2B
  [28.4,-3.2,HS*.82,3.2,.18],
  [29.2,-1.6,HS*.82+.6,3.8,-.55],
  [30.2,-0.8,HS*.82,3.8,-.2],
  [31.4,-0.4,1.8,3.2,0],     // 15.7s -> 17.2s: nằm dài phẳng trên trang vở (dùng hình riêng nằm lưỡi thè!)
  [34.4,-0.4,1.8,3.2,0],
  [35.0,-0.2,HS*.82+.6,3.2,0], // 17.5s: bật dậy!
  [35.6,-0.2,HS*.82,3.2,0],
  [36.2,-0.2,HS*.82+.35,3.2,0], // 18.1s: ôm Aura bên hông, mặt rõ!
  [37.0, 0.0,HS*.82,1.5,0],
  [37.5, 0.0,3.4,-3.2,.2],
  [37.8, 0.0,3.3,-5.2,.15],  // 18.9s: đã xuyên qua ô cửa sáng sang Quán Phở!
  [39.0, 0.0,3.0,-9.0,0]
]);

function choDe(b){
  if(b<6.6)return{c:[0,3.55,2.15],r:[0,0,0],s:.85};
  if(b<M_.qua1){const q=D0(b);return{c:[q[0],q[1],q[2]],r:[q[3],0,0],s:.85}}
  if(b<M_.qua2){const q=D1(b);const ry=b>20.2?mix(.35,PI,em((b-20.2)/1.0)):b>14.5?.35:0;return{c:[q[0],q[1],q[2]],r:[q[3],ry,0],s:.88}}
  if(b<M_.qua3){const q=D2(b);const ry=b>36.8?PI:b<28.6?-.45:0;return{c:[q[0],q[1],q[2]],r:[q[3],ry,0],s:.80,chi:1}}
  // trở về quán phở từ cổng 3: đáp thẳng sau bàn (z=2.15)
  if(b<M_.veGhe){const u=cl((b-M_.qua3)/(M_.veGhe-M_.qua3));return{c:[0,mix(4.4,3.55,em(u))+.35*Math.sin(u*PI),2.15],r:[0,0,0],s:.85}}
  return{c:[0,3.55,2.15],r:[0,0,0],s:.85};
}

// ---------- Diễn xuất: kênh lò xo theo nhịp
const K=(p,f=3.2,z=.55)=>({p:p.map(([a,v])=>[a*B,v]),f,z});
const k_=kenh(DAI+1,{
  sq:K([[0,0],[2.3,.06],[2.6,-.12],[3.0,0],[6.4,-.26],[6.9,.28],[8.0,.18],[11.4,-.34],[11.9,0],[17.2,.18],[18.0,-.32],[18.6,0],[21.6,-.24],[22.2,.28],[35.2,.32],[36.0,-.22],[36.4,0],[39.4,-.28],[39.9,0],[40.5,-.12],[43.4,-.12],[47.2,0],[48,0]],4.2,.38),
  mi:K([[0,.36],[2.2,.25],[2.6,.08],[3.2,.75],[4.2,.45],[6.8,.1],[11.4,.85],[12.2,.4],[17.2,.1],[18.0,.85],[19.4,.5],[22.0,.15],[39.4,.1],[40.0,.78],[43.2,.72],[45.4,.42],[47.4,.36],[48,.36]],5,.8),
  nhinx:K([[0,0],[1.4,-.15],[2.6,0],[3.5,.2],[12.4,-.5],[13.2,.5],[14.0,0],[40.0,.65],[42.8,.65],[44.8,.9],[46.6,.3],[47.5,0],[48,0]],6,.8),
  nhiny:K([[0,-.45],[2.4,-.55],[3.4,-.85],[6.8,-.9],[11.8,0],[39.8,-.35],[41.0,-.45],[43.4,-.35],[45.6,-.2],[47.5,-.45],[48,-.45]],6,.8),
  mato:K([[0,1],[3.1,1.18],[6.2,1.15],[11.4,1],[18.0,1.16],[39.8,1.18],[42.8,1.05],[47.5,1],[48,1]],5,.6),
  may:K([[0,-.15],[2.2,-.3],[3.1,.95],[5.5,.85],[11.8,.4],[18.0,.9],[39.8,-.65],[41.5,-.75],[43.4,-.65],[45.6,-.2],[47.5,-.15],[48,-.15]],5,.6),
  ha:K([[0,0],[3.1,.65],[4.6,.3],[6.8,.5],[11.4,.7],[12.4,0],[18.0,.8],[19.4,.2],[39.8,.55],[41.8,.25],[43.4,.35],[45.0,0],[48,0]],6,.8),
  drx:K([[0,.18],[2.4,.22],[3.2,.32],[5.8,.38],[6.9,-.25],[11.4,.25],[12.4,0],[39.8,.12],[41.2,.28],[43.4,.30],[46.0,.15],[47.5,.18],[48,.18]],4,.5),
  dry:K([[0,0],[12.4,-.35],[13.2,.35],[14.0,0],[40.0,.28],[42.8,.28],[44.8,.45],[46.8,.1],[47.5,0],[48,0]],3.5,.6),
  tai:K([[0,0],[2.6,-.25],[3.2,.5],[6.8,-.5],[11.4,-.5],[12.2,.2],[18.0,.6],[39.8,-.65],[41.6,-.75],[43.4,-.65],[46.6,-.1],[47.5,0],[48,0]],3,.35),
  kep:K([[0,0],[2.2,0],[2.6,1],[2.95,1],[3.3,.1],[17.0,.95],[17.5,.1],[47.2,0],[48,0]],9,.7),
  as:K([[0,0],[2.5,.2],[3.1,-.35],[3.5,.2],[11.6,.2],[17.3,-.3],[28.5,.25],[35.2,-.4],[36.0,.2],[43.4,-.2],[45.3,.35],[47.4,0],[48,0]],5,.35),
  acuoi:K([[0,0],[3.4,1],[4.8,0],[18.2,1],[19.6,0],[29.2,1],[31.8,1],[34.0,0],[45.6,1],[47.2,0],[48,0]],9,.9)
});

// ---------- ĐẠO CỤ TỰ VẼ (không đụng the-gioi-2.js)
// 1. Đũa tập gắp hình dê con tự vẽ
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
  a.position.x=-.08;b.position.x=.08;g.add(a,b);
  const bl=new T.Mesh(new T.BoxGeometry(.26,.14,.14),khop);bl.position.y=.04;g.add(bl);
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
  g.dat(0);return g;
}

// 2. Trang giấy nổi trên biển phở (Cổng 2)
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
  const W_=5.6,H_=7.4,iw=4.8,ih=6.6,bw=(W_-iw)/2,bh=(H_-ih)/2;
  const thanh=(w,h,px,py)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,.08),mGiay);o.position.set(px,py,0);g.add(o)};
  thanh(W_,bh,0,(ih+bh)/2);thanh(W_,bh,0,-(ih+bh)/2);
  thanh(bw,ih,-(iw+bw)/2,0);thanh(bw,ih,(iw+bw)/2,0);
  const cong=new T.Mesh(new T.PlaneGeometry(iw,ih),matCong);cong.position.z=.01;g.add(cong);
  const vien=new T.Mesh(new T.PlaneGeometry(iw+.18,ih+.18),new T.MeshBasicMaterial({color:'#fff6dc',transparent:true,opacity:.22,side:T.DoubleSide}));
  vien.position.z=-.02;g.add(vien);
  g.position.set(...P2_A);return g;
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
  g.position.set(...P3_A);return g;
}

// 4. SỬA #4 & #5: Bé Dê nét bút chì tô bút màu — ĐỦ mặt Bé Dê thật (mắt lờ đờ, lông mày, mảng cam quanh mắt, sừng vàng, dây chuyền vàng, tay chân nối liền!)
// Có 2 bản vẽ: (A) đứng/chạy/ôm Aura, (B) nằm dài giả thua lưỡi thè trên trang vở!
function veDeButMau(kieu){
  const c=document.createElement('canvas');c.width=640;c.height=896;const x=c.getContext('2d');
  x.clearRect(0,0,640,896);
  // Nét tô bút màu kiểu sọc chéo thủ công (crayon hatch)
  const toMau=(fn,mau,soc=1)=>{
    x.save();fn();x.fillStyle=mau;x.fill();
    if(soc){
      x.clip();x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=4;
      for(let i=-640;i<1400;i+=14){x.beginPath();x.moveTo(i,0);x.lineTo(i+380,896);x.stroke()}
      x.strokeStyle='rgba(60,40,25,.08)';x.lineWidth=3;
      for(let i=-640;i<1400;i+=19){x.beginPath();x.moveTo(i+6,0);x.lineTo(i+350,896);x.stroke()}
    }
    x.restore();
  };
  const vien=(fn,w=9)=>{
    x.save();x.strokeStyle='#2a262c';x.lineWidth=w;x.lineCap='round';x.lineJoin='round';fn();x.stroke();
    x.strokeStyle='rgba(42,38,44,.42)';x.lineWidth=w*.45;x.translate(2.5,2);fn();x.stroke();x.restore();
  };

  if(kieu==='nam'){
    // BẢN NẰM DÀI GIẢ THUA LƯỠI THÈ (vẽ dọc 640x896, rồi đặt phẳng nằm lên mặt trang vở!)
    // Tay dang rộng nối liền thân
    toMau(()=>{x.beginPath();x.roundRect(70,415,155,66,30)},'#26222c');
    vien(()=>{x.beginPath();x.roundRect(70,415,155,66,30)},8);
    toMau(()=>{x.beginPath();x.roundRect(415,415,155,66,30)},'#26222c');
    vien(()=>{x.beginPath();x.roundRect(415,415,155,66,30)},8);
    // Bàn tay kem nối đầu tay áo
    toMau(()=>{x.beginPath();x.arc(72,448,34,0,V2)},'#fff0d8');vien(()=>{x.beginPath();x.arc(72,448,34,0,V2)},7);
    toMau(()=>{x.beginPath();x.arc(568,448,34,0,V2)},'#fff0d8');vien(()=>{x.beginPath();x.arc(568,448,34,0,V2)},7);
    // Chân choãi nối liền quần xanh + giày
    for(const[cx,ang]of[[245,.18],[395,-.18]]){
      x.save();x.translate(cx,650);x.rotate(ang);
      toMau(()=>{x.beginPath();x.roundRect(-42,0,84,155,28)},'#6a9ce2');
      vien(()=>{x.beginPath();x.roundRect(-42,0,84,155,28)},8);
      toMau(()=>{x.beginPath();x.roundRect(-48,132,96,52,22)},'#f4f0e6');
      vien(()=>{x.beginPath();x.roundRect(-48,132,96,52,22)},7);
      x.restore();
    }
  }else{
    // BẢN ĐỨNG / CHẠY / ÔM: tay áo đen + bàn tay kem NỐI LIỀN vai, chân quần xanh + giày NỐI LIỀN hông!
    const tayLen=kieu==='om';
    for(const s of[-1,1]){
      x.save();x.translate(320+s*112,430);x.rotate(tayLen?s*-.55:s*.28);
      toMau(()=>{x.beginPath();x.roundRect(-34,-12,68,155,30)},'#26222c');
      vien(()=>{x.beginPath();x.roundRect(-34,-12,68,155,30)},8);
      toMau(()=>{x.beginPath();x.arc(0,145,33,0,V2)},'#fff0d8');
      vien(()=>{x.beginPath();x.arc(0,145,33,0,V2)},7);
      x.restore();
    }
    // 2 chân nối liền thân quần xanh + giày sneaker trắng-cam
    for(const sx of[256,384]){
      toMau(()=>{x.beginPath();x.roundRect(sx-42,630,84,165,26)},'#6a9ce2');
      vien(()=>{x.beginPath();x.roundRect(sx-42,630,84,165,26)},8);
      toMau(()=>{x.beginPath();x.roundRect(sx-48,770,96,56,22)},'#f8f4ea');
      vien(()=>{x.beginPath();x.roundRect(sx-48,770,96,56,22)},7);
      toMau(()=>{x.beginPath();x.roundRect(sx-46,806,92,20,10)},'#ea8e3c',0);
    }
  }

  // Thân áo đen GOAT + quần xanh nối liền
  toMau(()=>{x.beginPath();x.roundRect(198,388,244,218,38)},'#24202a');
  vien(()=>{x.beginPath();x.roundRect(198,388,244,218,38)},9);
  toMau(()=>{x.beginPath();x.roundRect(204,578,232,82,24)},'#6a9ce2');
  vien(()=>{x.beginPath();x.roundRect(204,578,232,82,24)},8);
  // Chữ GOAT trắng kem trên áo
  x.fillStyle='#fff6e6';x.font='900 66px sans-serif';x.textAlign='center';x.fillText('GOAT',320,522);
  // Dây chuyền vàng + mặt tròn vàng (đặc trưng Bé Dê!)
  x.strokeStyle='#f2b824';x.lineWidth=14;x.beginPath();x.arc(320,392,72,.35,PI-.35);x.stroke();
  vien(()=>{x.beginPath();x.arc(320,392,72,.35,PI-.35)},3.5);
  toMau(()=>{x.beginPath();x.arc(320,464,22,0,V2)},'#ffca38',0);
  vien(()=>{x.beginPath();x.arc(320,464,22,0,V2)},5);

  // 2 Sừng vàng cong có đốt bút màu
  for(const s of[-1,1]){
    const pS=()=>{x.beginPath();x.moveTo(320+s*56,154);x.quadraticCurveTo(320+s*92,58,320+s*142,46);x.quadraticCurveTo(320+s*126,112,320+s*92,168);x.closePath()};
    toMau(pS,'#f0b328');vien(pS,8);
  }
  // 2 Tai cụp màu kem + lòng hồng
  for(const s of[-1,1]){
    const pT=()=>{x.beginPath();x.ellipse(320+s*176,278,38,76,s*-.38,0,V2)};
    toMau(pT,'#fff2db');vien(pT,8);
    toMau(()=>{x.beginPath();x.ellipse(320+s*176,282,19,48,s*-.38,0,V2)},'#f7a6b2',0);
  }
  // Đầu tròn kem bông + MẢNG CAM QUANH MẮT PHẢI & TRÁN (đặc trưng Bé Dê!)
  const pD=()=>{x.beginPath();x.ellipse(320,255,152,144,0,0,V2)};
  toMau(pD,'#fff2dc');
  x.save();pD();x.clip();
  // Mảng cam quanh mắt phải (giống bản 3D!)
  toMau(()=>{x.beginPath();x.ellipse(408,242,76,72,-.2,0,V2)},'#e5893c');
  toMau(()=>{x.beginPath();x.ellipse(250,152,58,42,.25,0,V2)},'#e5893c');
  // Má hồng
  toMau(()=>{x.beginPath();x.ellipse(216,304,30,20,0,0,V2)},'#ff9eb0',0);
  toMau(()=>{x.beginPath();x.ellipse(424,304,30,20,0,0,V2)},'#ff9eb0',0);
  x.restore();
  vien(pD,9);

  // MẮT LỜ ĐỜ + LÔNG MÀY DÀY (đúng thần thái Bé Dê!)
  if(kieu==='nam'){
    // Giả thua: mắt nhắm tịt hình chữ X / lờ đờ xỉu + LƯỠI THÈ HỒNG TO RÕ!
    for(const ex of[256,384]){
      vien(()=>{x.beginPath();x.moveTo(ex-26,246);x.lineTo(ex+26,272);x.moveTo(ex+26,246);x.lineTo(ex-26,272)},9);
      vien(()=>{x.beginPath();x.moveTo(ex-30,214);x.lineTo(ex+30,224)},10);
    }
    // Miệng há + lưỡi hồng thè dài ra ngoài
    toMau(()=>{x.beginPath();x.ellipse(320,330,36,20,0,0,V2)},'#582028',0);
    toMau(()=>{x.beginPath();x.roundRect(306,332,46,56,22)},'#ff758f',0);
    vien(()=>{x.beginPath();x.roundRect(306,332,46,56,22)},6);
    vien(()=>{x.beginPath();x.moveTo(329,340);x.lineTo(329,374)},4);
  }else{
    for(const ex of[256,384]){
      // Tròng trắng + con ngươi nâu đậm
      toMau(()=>{x.beginPath();x.ellipse(ex,266,30,32,0,0,V2)},'#ffffff',0);
      toMau(()=>{x.beginPath();x.ellipse(ex,272,21,22,0,0,V2)},'#3a2216',0);
      toMau(()=>{x.beginPath();x.arc(ex+7,264,7,0,V2)},'#ffffff',0);
      // Mí mắt trên sụp lờ đờ (chỉ mở nửa dưới!)
      toMau(()=>{x.beginPath();x.rect(ex-34,230,68,28)},ex>320?'#e5893c':'#fff2dc',0);
      vien(()=>{x.beginPath();x.ellipse(ex,266,30,32,0,0,V2)},6);
      vien(()=>{x.beginPath();x.moveTo(ex-32,258);x.lineTo(ex+32,258)},7);
      // Lông mày nâu dày đậm
      x.strokeStyle='#5a351e';x.lineWidth=13;x.lineCap='round';
      x.beginPath();x.moveTo(ex-28,214);x.lineTo(ex+28,218);x.stroke();
    }
    // Mũi hồng + miệng chúm / cười đắc thắng lúc ôm Aura
    toMau(()=>{x.beginPath();x.ellipse(320,308,18,12,0,0,V2)},'#f4899b',0);
    vien(()=>{x.beginPath();if(kieu==='om'){x.arc(320,324,24,.15,PI-.15)}else{x.moveTo(298,334);x.quadraticCurveTo(320,342,342,334)}},6);
  }
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  return new T.MeshStandardMaterial({map:tx,transparent:true,alphaTest:.35,roughness:.88,side:T.FrontSide});
}

function veDeButMauSau(){
  const c=document.createElement('canvas');c.width=640;c.height=900;const x=c.getContext('2d');
  const vien=(ve,w)=>{x.save();x.strokeStyle='#3a2a22';x.lineWidth=w;x.lineJoin='round';x.lineCap='round';ve();x.stroke();x.restore()};
  const toMau=(ve,mau)=>{x.save();x.fillStyle=mau;ve();x.fill();x.restore()};
  // mặt sau: tay, chân, thân, đầu nhìn từ lưng — không có mặt, không có chữ GOAT
  for(const s of[-1,1]){
    x.save();x.translate(320+s*112,430);x.rotate(s*.28);
    toMau(()=>{x.beginPath();x.roundRect(-34,-12,68,155,30)},'#26222c');
    vien(()=>{x.beginPath();x.roundRect(-34,-12,68,155,30)},8);
    toMau(()=>{x.beginPath();x.arc(0,145,33,0,V2)},'#fff0d8');
    vien(()=>{x.beginPath();x.arc(0,145,33,0,V2)},7);
    x.restore();
  }
  for(const sx of[256,384]){
    toMau(()=>{x.beginPath();x.roundRect(sx-42,630,84,165,26)},'#6a9ce2');
    vien(()=>{x.beginPath();x.roundRect(sx-42,630,84,165,26)},8);
    toMau(()=>{x.beginPath();x.roundRect(sx-48,770,96,56,22)},'#f8f4ea');
    vien(()=>{x.beginPath();x.roundRect(sx-48,770,96,56,22)},7);
  }
  toMau(()=>{x.beginPath();x.roundRect(198,388,244,218,38)},'#24202a');
  vien(()=>{x.beginPath();x.roundRect(198,388,244,218,38)},9);
  toMau(()=>{x.beginPath();x.roundRect(204,578,232,82,24)},'#6a9ce2');
  vien(()=>{x.beginPath();x.roundRect(204,578,232,82,24)},8);
  // "2027" đọc xuôi trên lưng áo
  x.fillStyle='#fff6e6';x.font='900 62px sans-serif';x.textAlign='center';x.fillText('2027',320,522);
  for(const s of[-1,1]){
    const pS=()=>{x.beginPath();x.moveTo(320+s*56,154);x.quadraticCurveTo(320+s*92,58,320+s*142,46);x.quadraticCurveTo(320+s*126,112,320+s*92,168);x.closePath()};
    toMau(pS,'#f0b328');vien(pS,8);
  }
  for(const s of[-1,1]){
    const pT=()=>{x.beginPath();x.ellipse(320+s*176,278,38,76,s*-.38,0,V2)};
    toMau(pT,'#fff2db');vien(pT,8);
  }
  const pD=()=>{x.beginPath();x.ellipse(320,255,152,144,0,0,V2)};
  toMau(pD,'#fff2dc');
  vien(pD,9);
  // gáy: vài nét lông, không mắt
  x.strokeStyle='#e8d3b0';x.lineWidth=6;
  for(const yy of[250,278,306]){x.beginPath();x.moveTo(286,yy);x.quadraticCurveTo(320,yy+10,354,yy);x.stroke()}
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  return new T.MeshStandardMaterial({map:tx,transparent:true,alphaTest:.35,roughness:.88,side:T.FrontSide});
}

function taoDeChi(){
  const g=new T.Group;
  const matDung=veDeButMau('dung'),matOm=veDeButMau('om'),matNam=veDeButMau('nam');
  const mDung=new T.Mesh(new T.PlaneGeometry(3.1,4.34),matDung);mDung.position.y=2.17;
  const mOm=new T.Mesh(new T.PlaneGeometry(3.1,4.34),matOm);mOm.position.y=2.17;mOm.visible=false;
  const matSau=veDeButMauSau();
  const mSau=new T.Mesh(new T.PlaneGeometry(3.1,4.34),matSau);mSau.position.set(0,2.17,-.02);mSau.rotation.y=PI;mSau.visible=false;
  const mOmSau=new T.Mesh(new T.PlaneGeometry(3.1,4.34),matSau);mOmSau.position.set(0,2.17,-.02);mOmSau.rotation.y=PI;mOmSau.visible=false;
  // Bản nằm dài phẳng sát mặt trang vở (xoay -PI/2 nằm ngửa lên trời, tâm ở y=0.06)
  const mNam=new T.Mesh(new T.PlaneGeometry(3.2,4.48),matNam);mNam.rotation.x=-PI/2;mNam.position.set(0,.06,0);
  const namG=new T.Group;namG.rotation.y=PI/2;namG.add(mNam);namG.visible=false;mNam.visible=true;
  g.add(mDung,mOm,mSau,mOmSau,namG);
  g.cheDo=(k,sau)=>{mDung.visible=k==='dung'&&!sau;mOm.visible=k==='om'&&!sau;mSau.visible=k==='dung'&&!!sau;mOmSau.visible=k==='om'&&!!sau;namG.visible=k==='nam'};
  return g;
}

// 5. SỬA #8: Bàn tay chủ quán + Tờ tính tiền "1 tô: 1 aura" hạ thấp / dời phải để KHÔNG CHE MẶT BÉ DÊ!
function taoTayChuQuan(){
  const g=new T.Group;
  const da=new T.MeshStandardMaterial({color:'#f0bf99',roughness:.58});
  const ao=new T.MeshStandardMaterial({color:'#d8e6f2',roughness:.75});
  const ong=new T.Mesh(new T.CylinderGeometry(.26,.32,2.6,18),ao);ong.rotation.z=PI/2;ong.position.set(1.85,0,0);g.add(ong);
  const co=new T.Mesh(new T.CylinderGeometry(.18,.21,.65,16),da);co.rotation.z=PI/2;co.position.set(.48,0,0);g.add(co);
  const ban=new T.Mesh(new T.BoxGeometry(.56,.16,.50),da);g.add(ban);
  for(let i=0;i<4;i++){
    const f=new T.Mesh(new T.CapsuleGeometry(.058,.30,6,10),da);
    f.rotation.z=PI/2;f.position.set(-.38,0,-.16+i*.108);g.add(f);
  }
  const cai=new T.Mesh(new T.CapsuleGeometry(.065,.24,6,10),da);cai.rotation.set(0,.5,PI/2);cai.position.set(-.10,.07,.28);g.add(cai);
  const c=document.createElement('canvas');c.width=512;c.height=360;const x=c.getContext('2d');
  x.fillStyle='#fffdf4';x.fillRect(0,0,512,360);
  x.strokeStyle='#2c2620';x.lineWidth=12;x.strokeRect(14,14,484,332);
  x.fillStyle='#8c4a20';x.font='900 40px sans-serif';x.textAlign='center';x.fillText('PHIẾU TÍNH TIỀN',256,78);
  x.strokeStyle='#b8a890';x.lineWidth=4;x.beginPath();x.moveTo(46,106);x.lineTo(466,106);x.stroke();
  x.fillStyle='#1c1816';x.font='900 78px Dela, sans-serif';x.fillText('1 tô: 1 aura',256,220);
  x.fillStyle='#c43c2b';x.font='800 34px sans-serif';x.fillText('TRẢ NGAY',256,302);
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;
  const toGiay=new T.Mesh(new T.PlaneGeometry(1.08,.76),new T.MeshStandardMaterial({map:tx,roughness:.75,side:T.DoubleSide}));
  toGiay.position.set(-.64,.30,.16);toGiay.rotation.set(-.05,-.06,.02);
  g.add(toGiay);
  g.toGiay=toGiay;return g;
}

// ---------- Hạt nổ / bọt nước / vụn tẩy
const NO=[
  {b:M_.kep,w:0,p:[0,2.75,3.75],n:14,c:['#fff6d8','#ffcf5a'],v:3.5,g:4,d:1.0,s:.08},
  {b:M_.tom,w:0,p:[0,2.50,3.85],n:28,c:['#ffe8a8','#ffd27a','#ffffff'],v:5.2,g:14,d:1.4,s:.07,len:1.4,r:.25},
  {b:M_.nuoc1,w:0,p:[0,2.50,3.85],n:42,c:['#ffe59e','#ffd070','#ffffff'],v:7.5,g:14,d:1.2,s:.09,len:1.5,r:.6},
  {b:M_.dapBe,w:1,p:[0,.4,0],n:46,c:['#ffe8a6','#fff7de','#d4a848'],v:10,g:14,d:1.8,s:.15,len:1.3,r:1.4},
  {b:M_.ngaBe,w:1,p:[2.1,.4,5.8],n:32,c:['#ffe8a6','#ffffff'],v:7.5,g:12,d:1.5,s:.13,len:1.2,r:.8},
  {b:M_.damTay,w:2,p:[-3.4,1.2,3.2],n:44,c:['#f5efe0','#e8dfc8','#3b76c4','#e05448'],v:9.5,g:13,d:1.8,s:.16,v_:1},
  {b:M_.om,w:2,p:[.3,2.2,3.2],n:42,c:['#ffe27a','#ff7ab8','#7ff0ff','#ffffff'],v:7.5,g:4,d:1.4,s:.14},
  {b:M_.veGhe,w:0,p:[0,2.6,3.85],n:24,c:['#ffe8a8','#ffffff'],v:5.0,g:10,d:1.1,s:.08}
];

let m,W,DE,DE_CHI,AU,DUA,TRANG_NOI,CUA_SANG,TAY_CQ,DI,FX;
const e_=new T.Euler,q_=new T.Quaternion,p1=V(),p2=V(),p3=V(),m4=new T.Matrix4,HET=new T.Matrix4;
const P={duoi:0,taiy:0,nang:0,trz:0,vui:0,kinh:0,tl:[0,0,0],tr:[0,0,0],cl:[0,0,0,0],cr:[0,0,0,0]};

function datDe(b){
  const t=b*B,g=choDe(b),k=n=>k_[n](t);
  const chay=nh(b,14.6,17.2)||nh(b,20.4,21.8)?1:0;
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
  const oQuan=b<6.6||b>=M_.veGhe;
  P.tl[0]=oQuan?1.05:1.4;P.tl[1]=oQuan?2.15:2.0;P.tl[2]=oQuan?1.25:.5;
  P.tr[0]=oQuan?1.05:1.5;P.tr[1]=oQuan?2.25+(.35*k('kep')):2.1;P.tr[2]=oQuan?1.35:.6;
  P.cl[0]=P.cr[0]=.45;P.cl[1]=P.cr[1]=P.cl[2]=P.cr[2]=P.cl[3]=P.cr[3]=0;
  if(chay){
    for(const[a,s]of[[P.cl,0],[P.cr,PI]]){const h=f+s;a[1]=.15+.85*Math.max(0,Math.sin(h));a[2]=1.0*Math.cos(h);a[3]=-.5*Math.sin(h-.6)}
    P.nang=.2*Math.abs(Math.sin(f));
  }
  const bay=nh(b,6.8,11.4)||nh(b,21.8,23.2)||nh(b,38.4,39.4);
  if(bay){for(const[a,s]of[[P.cl,0],[P.cr,PI]]){a[1]=.35+.5*Math.max(0,Math.sin(b*V2+s));a[2]=.6*Math.cos(b*V2+s)-.2;a[3]=.45}}
  if(nh(b,43.0,44.8)){const u=Math.sin(cl((b-43.0)/1.8)*PI);P.tr[0]=mix(1.05,2.2,u);P.tr[1]=mix(2.25,2.7,u);P.tr[2]=mix(1.35,1.8,u)}

  const laChi=!!g.chi;
  // Sửa #1: ở biển phở, Bé Dê ẩn sau khi xuyên qua trang giấy (b>=23.0) để tránh bị máy đâm vào
  DE.root.visible=!laChi&&!(TG(b)==1&&b>=23.0);
  DE.root.scale.setScalar(g.s);
  e_.set(...g.r,'YXZ');DE.root.quaternion.setFromEuler(e_);
  p1.set(0,-HS*g.s,0).applyQuaternion(DE.root.quaternion);
  DE.root.position.set(...g.c).add(p1);
  P.gio=bay?[0,1,0]:[.04*Math.sin(b),0,0];
  DE.dat(P);

  DUA.visible=DE.root.visible&&(b<38.4||b>=M_.veGhe);
  if(DUA.visible){
    if(oQuan&&!nh(b,39.4,46.8)){
      DUA.position.set(.38,3.62,3.45);DUA.rotation.set(.45,-.28,-.22);DUA.scale.setScalar(1.05);
    }else if(oQuan){
      DUA.position.set(-1.05,3.05,2.85);DUA.rotation.set(.35,.2,.4);DUA.scale.setScalar(.78);
    }else{
      DUA.position.copy(DE.tay[1].g.position).add(V(.2,.45,.35));DUA.rotation.set(.4,.2,-.3);DUA.scale.setScalar(.75);
    }
    DUA.dat(k('kep'));
  }

  // Sửa #2, #4, #5: Bé Dê nét bút chì trong Trang vở (ẩn sạch từ b>=37.65 sau khi xuyên cổng 3)
  DE_CHI.visible=laChi&&b<37.65;
  if(DE_CHI.visible){
    const nam=nh(b,M_.namIm,34.6);
    const om_=nh(b,M_.om,M_.qua3);
    DE_CHI.cheDo(nam?'nam':om_?'om':'dung', !nam && Math.abs(g.r[1])>1.6);
    if(nam){
      // 15,7s: đổ ngửa dần, giữ nguyên hình đứng cho tới khi gần nằm phẳng
      const nga=em((b-M_.namIm)/.8);
      if(nga<.82){
        DE_CHI.cheDo('dung',false);
        DE_CHI.position.set(g.c[0],Math.max(.02,g.c[1]-HS*.82),g.c[2]);
        DE_CHI.rotation.set(0,g.r[1],nga*PI/2,'YXZ');
        DE_CHI.scale.setScalar(g.s);
      }else{
        DE_CHI.position.set(g.c[0],.05,g.c[2]);
        DE_CHI.rotation.set(0,0,0,'YXZ');
        DE_CHI.scale.setScalar(.86);
      }
    }else{
      DE_CHI.position.set(g.c[0],Math.max(.02,g.c[1]-HS*.82),g.c[2]);
      const nghieng=nh(b,25.0,28.3)?.06*Math.sin(b*V2*2):0;
      DE_CHI.rotation.set(g.r[0],g.r[1],nghieng,'YXZ');
      DE_CHI.scale.setScalar(g.s);
    }
  }
  return g;
}

function datAura(b,g){
  const t=b*B,k=n=>k_[n](t);
  let s=.44,ry=0,rx=0,rz=0,vis=1,di=0,ngoi=0,ty=[[-.3,.5],[-.3,.5]],ha=0;
  const nhay=(A,C,u,h)=>p1.set(mix(A[0],C[0],u),mix(A[1],C[1],u)+4*h*u*(1-u),mix(A[2],C[2],u));

  if(b<M_.kep||b>=M_.veDau){
    p1.set(0,2.58+.06*Math.sin(b*V2),3.85);
    ry=.25*Math.sin(b*PI);ngoi=1;ty=[[-.4+.25*Math.sin(b*V2),.6],[-.4-.25*Math.sin(b*V2),.6]];
  }else if(b<M_.tom){
    const u=cl((b-M_.kep)/(M_.tom-M_.kep));nhay([0,2.58,3.85],[0,2.50,3.85],u,.85);rz=PI*u;ha=1;
  }else if(b<M_.lan){
    const u=cl((b-M_.tom)/(M_.lan-M_.tom));
    p1.set(.12*Math.sin(u*PI*3),mix(2.50,2.62,Math.sin(u*PI)),3.85);
    ry=PI*.15*Math.sin(b*V2);ty=[[-2.2,.6],[-2.2,.6]];ha=1;
  }else if(b<M_.qua1){
    const u=cl((b-M_.lan)/1.2);p1.set(0,mix(2.52,1.6,u),3.85);vis=b<M_.lan+1.0;rx=PI*u;
  }else if(b<15.0){
    const u=cl((b-10.8)/1.4);
    p1.set(mix(1.2,2.4,u),mix(.4,1.3,u)+.25*Math.sin(b*V2),mix(4.2,5.8,u));
    s=.75;ry=-.6;ty=[[-1.8,.7],[-1.8,.7]];ha=1;vis=b>10.5;
  }else if(b<20.0){
    const u=cl((b-17.0)/1.4);nhay([2.4,1.3,5.8],[.5,1.2,-1.5],em(u),2.6);s=.75;ry=PI*.4;ha=1;
  }else if(b<M_.qua2){
    const u=cl((b-20.0)/2.4);nhay([.5,1.2,-1.5],[0,3.2,-7.6],em(u),2.2);s=.75;vis=b<22.4;ha=1;
  }else if(b<28.4){
    const u=cl((b-24.8)/3.0);
    p1.set(mix(-1.2,-4.4,em(u)),1.1+.35*Math.abs(Math.sin(b*V2)),mix(5.0,2.6,em(u)));
    s=.62;ry=.8;ha=1;
  }else if(b<31.4){
    p1.set(-3.2,1.45+.2*Math.sin(b*V2),2.8);s=.62;ry=.9;ty=[[-2.1,.7],[-2.1,.7]];ha=1;
    if(b>30.9){const u=em((b-30.9)/.5);p1.set(-3.2,mix(p1.y,.85,u),mix(2.8,2.6,u));s=mix(.62,.52,u);ry=mix(.9,-.6,u);}
  }else if(b<M_.om){
    // Tò mò lại gần Bé Dê đang nằm dài giả thua ở (-0.4, 0, 3.2)
    const u=cl((b-32.0)/(M_.om-32.0));
    p1.set(mix(-3.2,.85,em(u)),.85+.18*Math.abs(Math.sin(b*V2)),mix(2.6,3.3,em(u)));
    s=.52;ry=-.6;
  }else if(b<M_.qua3){
    // SỬA #6 & #2: Ôm Aura BÊN HÔNG / TRƯỚC BỤNG (KHÔNG che mặt Bé Dê!), ẩn sạch sau b>=37.65 khi đã xuyên cổng 3!
    p1.set(g.c[0]+.82,Math.max(.7,g.c[1]-.85),g.c[2]+.28);
    s=.42;di=1;ha=1;vis=b<37.65;
    ty=[[-2.6+.3*Math.sin(b*16),.4],[-2.6-.3*Math.sin(b*16),.4]];
  }else if(b<M_.tra){
    // Về quán phở: ngồi gọn trước ngực/bàn, không che mặt Bé Dê
    p1.set(-.45,2.85,3.25);s=.42;di=1;
  }else if(b<M_.rutTay){
    const u=cl((b-M_.tra)/(M_.rutTay-M_.tra));
    nhay([-.35,2.55,3.55],[.90,2.50,3.70],em(u),0);s=.40; // 21.9s: Aura trước ngực, chừa mặt buồn
  }else if(b<45.3){
    const u=cl((b-M_.rutTay)/(45.3-M_.rutTay));
    p1.set(mix(.95,3.2,vao(u)),2.75,3.75);s=.42;vis=b<45.1;
  }else{
    // Aura lén ló ra ngay sau lưng tay chủ quán rồi nhảy lại vào giữa đũa
    const u=cl((b-45.3)/(M_.veDau-45.3));
    if(u<.28){
      const k2=u/.28;
      p1.set(mix(1.35,.88,em(k2)),mix(3.0,3.25,em(k2)),3.45);
      s=.44;ry=-.55;ty=[[-2.4,.7],[-2.4,.7]];ha=1;
    }else{
      const k2=(u-.28)/.72;
      nhay([.88,3.25,3.45],[0,2.58,3.85],em(k2),1.45);
      s=.44;ry=mix(-.55,0,k2);rz=V2*em(k2);ty=[[-2.6,.6],[-2.6,.6]];ha=1;
    }
  }
  AU.root.position.copy(p1);AU.root.rotation.set(rx,ry,rz,'YXZ');AU.root.scale.setScalar(s);AU.root.visible=!!vis;
  AU.dat(b,{sq:cl(k('as'),-.42,.42),cuoi:k('acuoi'),tl:ty[0],tr:ty[1],di,ngoi,ha,lx:0,ly:0});
}

function datTayChuQuan(b){
  const hienTay=b>=M_.hoaDon&&b<46.0;
  TAY_CQ.visible=hienTay;
  if(!hienTay)return;
  const giay=TAY_CQ.toGiay;
  if(giay.userData.y0===undefined)giay.userData.y0=giay.position.y;
  // 21,25–21,5s: hạ phiếu xuống khỏi khung hình
  const haGiay=b<43.4?em((b-42.5)/.5):1;
  giay.position.y=giay.userData.y0-2.2*haGiay;
  TAY_CQ.toGiay.visible=b>=M_.hoaDon&&b<43.0;
  if(b<43.0){
    // SỬA #8: hạ phiếu xuống thấp (y=2.45) & dời nhẹ sang phải (x=1.18) để lộ rõ mặt Bé Dê xịu ở trên-trái!
    const u=em((b-M_.hoaDon)/.55);
    TAY_CQ.position.set(mix(3.6,1.02,u),2.38,4.85);
    TAY_CQ.rotation.set(0,.06,0);
  }else if(b<M_.rutTay){
    const u=em((b-43.0)/.4);
    TAY_CQ.position.set(mix(1.02,.95,u),mix(2.38,2.65,u),mix(4.85,3.85,u));
    TAY_CQ.rotation.set(mix(0,.15,u),.06,0);
  }else{
    const u=vao(cl((b-M_.rutTay)/1.1));
    TAY_CQ.position.set(mix(.95,3.4,u),2.75,3.85);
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
  // Sát cổng, giảm mặt cắt gần để thấy cổng thay vì cảnh phía sau
  const satCong=nh(b,M_.qua1-.15,M_.qua1)||nh(b,M_.qua2-.15,M_.qua2)||nh(b,M_.qua3-.15,M_.qua3);
  const near=satCong?.015:.28;
  if(m.cam.near!==near){m.cam.near=near;m.cam.updateProjectionMatrix();}
  lechLong();DI.matrix.identity();DI.updateMatrixWorld(true);
  W[w].dat(b);
  const g=datDe(b);datAura(b,g);datTayChuQuan(b);datFX(b);hien(w);

  const sTn=w==1?em((b-19.2)/.9):0;
  TRANG_NOI.visible=sTn>.01;
  TRANG_NOI.scale.setScalar(Math.max(.001,sTn));
  TRANG_NOI.position.y=P2_A[1]+.14*Math.sin(b*PI*.5)*(1-em((b-22.8)/.8));
  const sCs=w==2?em((b-35.6)/.8):0;
  CUA_SANG.visible=sCs>.01;
  CUA_SANG.scale.setScalar(Math.max(.001,sCs));
  FX.cau.visible=FX.hop.visible=true;

  const dich=[g.c[0],Math.max(1.2,g.c[1]-.8),g.c[2]];
  const cu=W[w].ct;
  const out={...c,nang:{...cu.nang,dich},vom:{...cu.vom,dich},toi:w==1?.14:.08};
  const gan=Math.min(...[M_.qua1,M_.qua2,M_.qua3].map(x=>Math.abs(b-x)));
  out.ao=(w==1?.72:.52)*em((gan-.10)/.55);out.aoxa=w==1?1.1:.85;
  out.aomau=['#4a2810','#6b4312','#3a5678'][w];

  let q=null;
  if(w==0)q={M:M1,k:1,cat:MAT1,vien:'#ffe298',gon:.35+1.4*Math.exp(-Math.max(0,e0(b,M_.tom))*2.5)*(b>M_.tom?1:0)+1.6*Math.exp(-Math.max(0,e0(b,M_.nuoc1))*3)*(b>M_.nuoc1?1:0)};
  else if(w==1&&TRANG_NOI.visible)q={M:M2,k:2,cat:MAT2,vien:'#fff8e6',gon:0};
  else if(w==2&&CUA_SANG.visible)q={M:M3,k:0,cat:MAT3,vien:'#ffe8b0',gon:0};

  const cg=m.matCong.uniforms;
  cg.gio.value=b;cg.gon.value=q?q.gon:0;
  cg.vienm.value.set(q?q.vien:'#000').multiplyScalar(.45);
  // SỬA #7: nước phở chuyển dần mượt từ nâu vàng ấm sang trong suốt nhìn xuyên biển phở (không đổi đột ngột ở giây 2.2!)
  let phuNuoc=0;
  if(w==0){
    if(b<M_.qua1)phuNuoc=.78*(1-em((b-3.2)/4.0)); // 1.5s -> 3.2s chuyển trong dần mượt mà
    else phuNuoc=.78; // quay lại quán phở giữ cùng màu nước lèo khớp khung 0
  }
  cg.phu.value.set(.46,.28,.11,phuNuoc);

  if(q){
    const kq=q.k,cb=W[kq].ct,dv=kq==1?[0,2,0]:kq==2?[0,2,2]:[0,2.5,3.5];
    q.ct={nhin:dv,nang:{...cb.nang,dich:dv},vom:{...cb.vom,dich:dv}};
    q.vao=()=>{
      hien(kq);W[kq].dat(b);
      FX.cau.visible=FX.hop.visible=false;TAY_CQ.visible=false;
      q.dv=DE.root.visible;q.av=AU.root.visible;q.cv=DE_CHI.visible;q.duav=DUA.visible;
      if(kq==1){
        DI.matrix.identity();
        DE.root.visible=b>=M_.nuoc1&&b<M_.qua1;
        if(DE.root.visible){const p_=D1(b);DE.root.scale.setScalar(.88);DE.root.position.set(p_[0],p_[1]-HS*.88,p_[2])}
        AU.root.visible=false;DE_CHI.visible=false;DUA.visible=false;
      }else if(kq==2){
        // Sửa #1: sau khi Bé Dê nhảy qua trang giấy (b>=23.0), thấy Bé Dê nét bút chì xuất hiện bên kia trang vở!
        DI.matrix.identity();
        DE.root.visible=false;DUA.visible=false;AU.root.visible=false;
        DE_CHI.visible=b>=23.0;
        if(DE_CHI.visible){const p_=D2(b);DE_CHI.cheDo('dung');DE_CHI.position.set(p_[0],Math.max(.02,p_[1]-HS*.82),p_[2]);DE_CHI.rotation.set(0,0,0);DE_CHI.scale.setScalar(.80)}
      }else{
        // Sửa #2: sau khi Bé Dê ôm Aura nhảy qua ô cửa sáng (b>=37.65), thấy Bé Dê 3D + Aura đang đáp về Quán Phở bên kia cổng (không trống khung, không mắt lơ lửng!)
        DI.matrix.identity();
        DE_CHI.visible=false;DUA.visible=false;
        DE.root.visible=b>=37.65;AU.root.visible=b>=37.65;
        if(DE.root.visible){
          const u=cl((b-37.65)/(M_.veGhe-37.65));
          DE.root.scale.setScalar(.85);DE.root.quaternion.identity();
          DE.root.position.set(0,mix(4.6,3.55,em(u))-HS*.85,2.15);
          AU.root.position.set(-.45,mix(3.9,2.85,em(u)),3.25);AU.root.scale.setScalar(.42);
        }
      }
      DI.updateMatrixWorld(true);
    };
    q.ra=()=>{
      hien(w);DI.matrix.identity();DI.updateMatrixWorld(true);
      FX.cau.visible=FX.hop.visible=true;
      DE.root.visible=q.dv;AU.root.visible=q.av;DE_CHI.visible=q.cv;DUA.visible=q.duav;
      datDe(b);datAura(b,g);datTayChuQuan(b);
    };
    out.hai=q;
  }
  return out;
}

// SỬA #9: Đổi chữ mở đầu thành "Gắp aura được hông?" (hiện dần từ cuối phim để nối vòng mượt)
function veChu(t){
  const x=m.lop,b=vong(t)/B;
  x.clearRect(0,0,1080,1920);
  const ve=(s,Y,alpha,co=92,mau='#fff6e0')=>{
    if(alpha<=.01)return;
    x.save();x.globalAlpha=cl(alpha);x.translate(540,Y);
    x.rotate(.018*Math.sin(b*PI));
    x.textAlign='center';x.lineJoin='round';x.font=`400 ${co}px Dela`;
    x.lineWidth=28;x.strokeStyle='#2c1810';x.strokeText(s,0,0);
    x.fillStyle=mau;x.fillText(s,0,0);x.restore();
  };
  let aMo=0;
  if(b>=47.2)aMo=em((b-47.2)/.8);
  else if(b<3.5)aMo=b<3.0?1:1-vao((b-3.0)/.5);
  ve('Gắp aura được hông?',290,aMo,74,'#fff6e0');
}

window.soPhu=()=>9;
window.seek=(t,n=8,so=0)=>{veChu(t);m.chup(t,n,dat,.55/60,so)};
window.ready=(async()=>{
  m=san({...(window.NHO?(/nho2/.test(location.search)?{w:360,h:640}:{w:540,h:960}):{w:1080,h:1920}),sau:1,gan:.28,xa:240});
  m.nen.visible=false;
  const f=await taiPhong('phong/dela.ttf','Dela');
  W=[G2.taoQuanPho(m,f),G2.taoBienPho(m),G2.taoTrangVo(m)];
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
