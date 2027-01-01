// Chụp kiểm 4 góc máy của thế giới 1 (Quán phở vỉa hè Sài Gòn) trong the-gioi-2.js, có Bé Dê và Cục Aura đứng trong.
import {T,san,taiPhong} from '../may.js';import {deBong,lechLong} from '../de-bong.js';import * as G from '../the-gioi.js';import * as G2 from '../the-gioi-2.js';
const P0={sq:0,nang:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,vai:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,mi:.3,tl:[1.35,1.2,.4],tr:[1.35,1.2,.4],cl:[.45,0,0],cr:[.45,0,0]};
window.suKien={};window.soPhu=()=>8;let m,W=[],DE,AU;
// 4 góc máy cho taoQuanPho:
// 0: Toàn cảnh chính diện vỉa hè (Bé Dê đứng giữa không bị che mặt, bàn inox + tô phở cổng, nồi nước lèo bốc khói, bảng PHỞ BÒ, cây me & phố sáng)
// 1: Góc cao soi thẳng mặt nước tô phở (cổng m.matCong, khoét lỗ đúng hình, đồ gia vị, Cục Aura tắm trong tô)
// 2: Góc nghiêng từ phải qua bảng hiệu PHỞ BÒ, xe tủ phở & nồi nước lèo bốc khói, thấy chiều sâu vỉa hè
// 3: Góc thấp cận bàn inox, ghế nhựa chạm đất, thân tô hoa lam, Bé Dê & Cục Aura rõ nét
const CAM=[
  {vi:[.9,5.0,16.4],nhin:[-.4,3.4,0],fov:38},
  {vi:[.5,8.4,8.6],nhin:[0,2.3,3.6],fov:35},
  {vi:[7.2,4.3,11.6],nhin:[-1.8,3.2,.1],fov:40},
  {vi:[-5.4,2.8,10.8],nhin:[.1,2.45,2.3],fov:37}
];
window.seek=(t,n)=>{
  const i=Math.round(t)%CAM.length;
  W.forEach((x,k)=>x.g.visible=k==0);
  G.batDen(m,W[0].den);
  W[0].cong.visible=true;
  const cg=m.matCong.uniforms;
  cg.gio.value=1.2+i*.5;cg.gon.value=.65;
  cg.vienm.value.set('#ffe49c');
  cg.phu.value.set(.86,.56,.14,.72);
  m.chup(t,n||8,(tt)=>{
    lechLong();
    DE.root.visible=true;
    DE.root.position.set(0,0,0);
    DE.root.rotation.y=0;
    DE.root.scale.setScalar(.9);
    DE.dat({...P0,vui:.35,tl:[1.1,.9,.5],tr:[1.1,.9,.5]});
    // Cục Aura nhỏ xinh đang tắm ngay trên mặt nước tô phở (không che mặt Bé Dê ở góc 0)
    AU.root.visible=true;
    AU.root.position.set(0,2.38,3.85);
    AU.root.scale.setScalar(.46);
    AU.root.rotation.y=i==2?.6:0;
    AU.dat(tt*2,{tl:[-.7,.4],tr:[-.7,.4],ngoi:1});
    W[0].dat(1.4+i*.35);
    return{...CAM[i],...W[0].ct,khau:.045,ao:.48,toi:.08};
  },.01,1);
};
window.ready=(async()=>{
  m=san({...(window.NHO?{w:540,h:960}:{w:1080,h:1920}),sau:1,gan:.3,xa:220});
  m.nen.visible=false;
  const f=await taiPhong('phong/dela.ttf','Dela');
  W=[G2.taoQuanPho(m,f)];
  DE=deBong({matdep:1,do:{ao:'#1b1722',in:'#fff6e6',quan:'#6f9fe6'}});
  AU=G.taoAura();
  m.sc.add(DE.root,AU.root);
})();
