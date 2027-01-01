// Chụp kiểm 12 góc máy (4 góc/thế giới) cho 3 thế giới tập 3 trong the-gioi-3.js, có Bé Dê và Cục Aura.
import {T,san,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';import * as G from '../the-gioi.js';import * as G3 from '../the-gioi-3.js';
const P0={sq:0,nang:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,vai:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,mi:.3,tl:[1.35,1.2,.4],tr:[1.35,1.2,.4],cl:[.45,0,0],cr:[.45,0,0]};
window.suKien={};window.soPhu=()=>8;let m,W=[],DE,AU,DAO;
// 0..3: taoChoHoa | 4..7: taoRungQuat | 8..11: taoVuonDao
const CAM=[
  // Thế giới 1: Chợ hoa Tết, góc đầu và góc thứ tư cho thấy 6 người cúi né
  {w:0,vi:[0,7.2,23],nhin:[0,3.5,-3],fov:46,cui:1,t:3.0},
  {w:0,vi:[3.0,5.3,11.5],nhin:[-1.8,3.6,-3],fov:44,t:0},
  {w:0,vi:[-3.2,4.8,11.5],nhin:[1.8,3.8,-4],fov:44,t:0},
  {w:0,vi:[1.5,11.0,20.5],nhin:[0,2.4,-4],fov:46,cui:1,t:39},
  // Thế giới 2: Rừng quất khổng lồ
  {w:1,vi:[.6,5.5,17.5],nhin:[0,4,-3],fov:44,t:17},
  {w:1,vi:[6.5,7.8,13.5],nhin:[-.8,3.5,-3],fov:46,t:18},
  {w:1,vi:[-6.0,4.5,12.5],nhin:[.8,3.8,-4],fov:44,t:12},
  {w:1,vi:[0,13.5,17],nhin:[0,1.5,-4],fov:46,t:16},
  // Thế giới 3: Vườn hoa đào
  {w:2,vi:[.4,5.5,17.8],nhin:[0,4,-3],fov:44,t:33},
  {w:2,vi:[-6.2,6.6,13.5],nhin:[.5,3.8,-4],fov:46,t:28},
  {w:2,vi:[6.2,4.8,13.5],nhin:[-.5,3.8,-4],fov:44,t:32},
  {w:2,vi:[0,12.8,16.5],nhin:[0,1.5,-3],fov:46,t:22.3}
];
window.seek=(t,n)=>{
  const i=((Math.round(t)%CAM.length)+CAM.length)%CAM.length,c=CAM[i],w=c.w;
  W.forEach((x,k)=>x.g.visible=k==w);
  W[w].dat(c.t,{...(c.cui!=null?{cui:c.cui}:{}),mo:1});
  G.batDen(m,W[w].den);
  W.forEach(x=>x.cong.visible=x===W[w]);
  const cg=m.matCong.uniforms;
  cg.gio.value=c.t;cg.gon.value=.25;
  if(w===1){cg.vienm.value.set('#FFB3D1');cg.phu.value.set(.91,.48,.68,.85);}
  else if(w===2){cg.vienm.value.set('#FFB3D1');cg.phu.value.set(.78,.43,.66,.85);}
  else{cg.vienm.value.set('#3E9B4F');cg.phu.value.set(.10,.36,.24,.85);}
  m.chup(t,n||8,(tt)=>{
    lechLong();
    DE.root.visible=true;
    DE.root.position.set(0,0,0);
    DE.root.rotation.set(0,c.vi[0]>3?.25:c.vi[0]<-3?-.25:0,0);
    DE.root.scale.setScalar(.9);
    DE.dat({...P0,mi:.42,vui:.15,tl:[1.1,.9,.5],tr:[1.1,.9,.5]});
    // Cành đào luôn ở phía đối diện với độ lệch ngang của máy.
    const side=c.vi[0]<0?1:-1;
    DAO.position.set(side*1.15,1.0,-1.0);
    DAO.rotation.set(0,0,-side*.12);
    AU.root.visible=true;
    AU.root.position.set(side*1.55,2.6,.65);
    AU.root.scale.setScalar(.55);
    AU.root.rotation.y=-side*.3;
    AU.dat(tt*2,{tl:[-side*.7,.4],tr:[-side*.7,.4],ngoi:0});
    return {...c,...W[w].ct,khau:.04,ao:.46,toi:.08};
  },.01,1);
};
window.ready=(async()=>{
  m=san({...(window.NHO?{w:360,h:640}:{w:1080,h:1920}),sau:1,gan:.3,xa:220});
  m.nen.visible=false;
  const f=await taiPhong('phong/dela.ttf','Dela');
  W=[G3.taoChoHoa(m,f),G3.taoRungQuat(m),G3.taoVuonDao(m)];
  DE=deBong({matdep:1,do:{ao:'#1b1722',in:'#fff6e6',quan:'#6f9fe6'}});
  AU=G.taoAura();DAO=G3.taoCanhDao(.95);
  m.sc.add(DE.root,AU.root,DAO);
})();
