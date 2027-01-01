// Chụp kiểm 12 góc máy (4 góc/thế giới) cho 3 thế giới tập 2 trong the-gioi-2.js, có Bé Dê và Cục Aura đứng trong.
import {T,san,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';import * as G from '../the-gioi.js';import * as G2 from '../the-gioi-2.js';
const P0={sq:0,nang:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,vai:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,mi:.3,tl:[1.35,1.2,.4],tr:[1.35,1.2,.4],cl:[.45,0,0],cr:[.45,0,0]};
window.suKien={};window.soPhu=()=>8;let m,W=[],DE,AU;
// 0..3: taoQuanPho | 4..7: taoBienPho | 8..11: taoTrangVo
const CAM=[
  // Thế giới 1: Quán phở vỉa hè Sài Gòn
  {w:0,vi:[.9,5.0,16.4],nhin:[-.4,3.4,0],fov:38},
  {w:0,vi:[.5,8.4,8.6],nhin:[0,2.3,3.6],fov:35},
  {w:0,vi:[7.2,4.3,11.6],nhin:[-1.8,3.2,.1],fov:40},
  {w:0,vi:[-5.4,2.8,10.8],nhin:[.1,2.45,2.3],fov:37},
  // Thế giới 2: Biển phở (lòng tô phở vàng trong)
  {w:1,vi:[.6,5.2,17.2],nhin:[0,3.2,-1],fov:40},
  {w:1,vi:[9.5,7.4,13.5],nhin:[0,2.2,-1.5],fov:40},
  {w:1,vi:[-8.8,4.6,12.8],nhin:[.8,2.8,-2.5],fov:40},
  {w:1,vi:[0,12.5,14.5],nhin:[0,1.2,-1.5],fov:42},
  // Thế giới 3: Trang vở ô ly (giấy gấp & bút chì)
  {w:2,vi:[.4,5.4,17.8],nhin:[0,3.3,-2],fov:39},
  {w:2,vi:[-8.6,4.8,13.2],nhin:[.8,2.6,-1.5],fov:39},
  {w:2,vi:[9.2,5.6,13.6],nhin:[-.8,2.5,-1.2],fov:40},
  {w:2,vi:[.5,11.2,13.8],nhin:[0,1.5,-1.5],fov:42}
];
window.seek=(t,n)=>{
  const i=Math.round(t)%CAM.length,c=CAM[i],w=c.w;
  W.forEach((x,k)=>x.g.visible=k==w);
  G.batDen(m,W[w].den);
  if(w==0){
    W[0].cong.visible=true;
    const cg=m.matCong.uniforms;
    cg.gio.value=1.2+i*.5;cg.gon.value=.65;cg.vienm.value.set('#ffe49c');cg.phu.value.set(.86,.56,.14,.72);
  }
  m.chup(t,n||8,(tt)=>{
    lechLong();
    DE.root.visible=true;
    DE.root.position.set(0,w==1?.08:0,0);
    DE.root.rotation.y=w==2&&i==9?.35:w==1&&i==5?-.3:0;
    DE.root.scale.setScalar(.9);
    DE.dat({...P0,vui:.35,tl:[1.1,.9,.5],tr:[1.1,.9,.5]});
    AU.root.visible=true;
    if(w==0){AU.root.position.set(0,2.38,3.85);AU.root.scale.setScalar(.46);AU.root.rotation.y=i==2?.6:0}
    else if(w==1){AU.root.position.set(2.1,2.2,2.4);AU.root.scale.setScalar(.70);AU.root.rotation.y=-.4}
    else{AU.root.position.set(-2.0,2.0,2.5);AU.root.scale.setScalar(.70);AU.root.rotation.y=.45}
    AU.dat(tt*2,{tl:[-.7,.4],tr:[-.7,.4],ngoi:w==0?1:0});
    W[w].dat(1.4+i*.35);
    return{...c,...W[w].ct,khau:.04,ao:.46,toi:.08};
  },.01,1);
};
window.ready=(async()=>{
  m=san({...(window.NHO?{w:540,h:960}:{w:1080,h:1920}),sau:1,gan:.3,xa:220});
  m.nen.visible=false;
  const f=await taiPhong('phong/dela.ttf','Dela');
  W=[G2.taoQuanPho(m,f),G2.taoBienPho(m),G2.taoTrangVo(m)];
  DE=deBong({matdep:1,do:{ao:'#1b1722',in:'#fff6e6',quan:'#6f9fe6'}});
  AU=G.taoAura();
  m.sc.add(DE.root,AU.root);
})();
