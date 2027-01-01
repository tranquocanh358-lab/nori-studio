// Các thế giới của "Săn aura" tập 2. Chép đúng khuôn the-gioi.js: mỗi hàm trả {g, den, ct, dat(b)}.
// Không sửa may.js, de-bong.js, the-gioi.js.
import {T,cl,mix,em,rnd,bong,hop,nhua,chuKhoi} from './may.js';
import {go,son,vai,kimLoai,su,caoSu,kinh,tam,may4,nhieu,uvHop,sonCanh} from './vat-lieu.js';
import {M,H} from './phong-ngu.js';
import {PI,V2,V,lopVo,batDen,TAN} from './the-gioi.js';
export {batDen};

const C=c=>new T.Color(c),vm={vertexColors:true};
const nhom=cha=>{const g=new T.Group;cha&&cha.add(g);return g};
const phat=(c,k=1)=>new T.MeshBasicMaterial({color:C(c).multiplyScalar(k),toneMapped:false});
const tranh=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const tan=(cha,p,s,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:TAN(),color:C(c).multiplyScalar(k),transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false,fog:false}));m.position.set(...p);m.scale.setScalar(s);cha.add(m);return m};

function vom(mau,{nang,mn='#fff',sao=0,R=95}={}){
  const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{a:{value:mau.map(e=>C(e[1]))},h:{value:mau.map(e=>e[0])},s:{value:nang?V(...nang).normalize():V(0,-1,0)},ms:{value:C(mn)},sa:{value:sao}},
    vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`varying vec3 d;uniform vec3 a[${mau.length}];uniform float h[${mau.length}];uniform vec3 s,ms;uniform float sa;void main(){vec3 n=normalize(d);float y=n.y;vec3 c=a[0];for(int i=1;i<${mau.length};i++)c=mix(c,a[i],smoothstep(h[i-1],h[i],y));float k=max(dot(n,s),0.);c+=ms*(pow(k,380.)*1.8+pow(k,26.)*.52+pow(k,5.)*.22);gl_FragColor=vec4(c,1.);}`});
  const o=new T.Mesh(new T.SphereGeometry(R,48,32),m);o.frustumCulled=false;o.renderOrder=-9;return o;
}

// ================= 1. QUÁN PHỞ VỈA HÈ SÀI GÒN (SÁNG SỚM, NẮNG XIÊN) =================
// Tông màu riêng: vàng bơ mật ong sáng sớm + xanh ngọc lá dứa + gốm chàm + inox xước, khác hẳn 4 thế giới tập 1.
export function taoQuanPho(m,font){
  const g=nhom(m.sc),W={g};
  // Vòm trời sáng sớm Sài Gòn: chân trời vàng mật ong -> kem nắng -> xanh ngọc nhạt -> xanh lam trong
  const v=vom([[-.2,'#d9c08a'],[0,'#ffd070'],[.12,'#ffe9ad'],[.30,'#cbeed8'],[.60,'#69c2c0'],[1,'#296f94']],{nang:[.62,.24,-.74],mn:'#fff5c8'});
  g.add(v);
  const env=lopVo(m.R,v,s=>{
    const ts=(p,w,h,c,k)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),phat(c,k));o.position.set(...p);o.lookAt(0,0,0);s.add(o)};
    ts([22,12,-14],18,18,'#ffe6a0',3.4);
    ts([-20,10,16],16,18,'#9ce8dc',1.5);
    ts([0,28,4],24,24,'#d8f5ee',1.1);
  });
  W.den={
    nang:'#ffd88a',kn:3.0,
    troi:'#9ee0dc',kt:1.0,
    vien:'#ffbe68',kv:1.65,pv:[-8,7,-12],
    hem:['#d8f5ec','#96754e'],kh:.72,
    env,ke:.68,bong:14,
    suong:new T.Fog('#f2dfb6',36,118)
  };
  W.ct={nang:{huong:[14,9.5,9],mem:.045,dich:[0,2.2,1.5]},vom:{rong:.82,dich:[0,2.2,1.5]}};

  // --- VẬT LIỆU RIÊNG CHO QUÁN PHỞ ---
  const vhTex=tam('viahe_pho',1024,1024,(u,w)=>{
    const n=6,x=u*n,y=w*n,i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j;
    const khe=Math.min(fx,1-fx,fy,1-fy)<.032?1:0;
    const mep=Math.max(0,1-Math.min(fx,1-fx,fy,1-fy)/.08);
    const a=may4(u,w,4,4,13,5),b=nhieu(u*110,w*110,110,110,7);
    const s=(Math.sin(i*37.1+j*91.7)*43758.5)%1;
    const am=cl((a-.58)*6.5);
    const k=(.80+.09*(s-.5)+.10*(b-.5)+.12*(a-.5))*(khe?.38:1)*(1-.08*mep)*(1-.18*am);
    return [[k*1.03,k*.97,k*.85],khe?-1.2:(.3*b+.5*a)*(1-am)-.25*mep,khe?.92:mix(.78,.16,am)];
  },.75);
  const matViaHe=new T.MeshStandardMaterial({map:vhTex.map.clone(),normalMap:vhTex.normalMap.clone(),roughnessMap:vhTex.roughnessMap.clone(),roughness:1,color:'#ded1b4',envMapIntensity:1.25});
  for(const k of['map','normalMap','roughnessMap']){matViaHe[k].repeat.set(6,16);matViaHe[k].needsUpdate=true}

  const dgTex=tam('duong_pho',512,512,(u,w)=>{
    const a=may4(u,w,5,5,27,4),b=nhieu(u*140,w*140,140,140,11),am=cl((a-.56)*5);
    const k=mix(.36+.12*(b-.5)+.10*(a-.5),.22,am);
    return [[k*.98,k,k*1.04],(.6*b+.4*a)*(1-am),mix(.86,.22,am)];
  },.7);
  const matDuong=new T.MeshStandardMaterial({map:dgTex.map.clone(),normalMap:dgTex.normalMap.clone(),roughnessMap:dgTex.roughnessMap.clone(),roughness:1,color:'#6b7278',envMapIntensity:1.3});
  for(const k of['map','normalMap','roughnessMap']){matDuong[k].repeat.set(5,16);matDuong[k].needsUpdate=true}

  const vuaPho=c=>{
    const t=tam('vua_pho',1024,1024,(u,w)=>{
      const a=may4(u,w,5,5,73,5),b=nhieu(u*95,w*95,95,95,5),lo=a>.71?1:0,mep=cl((a-.65)*14)*(1-lo);
      const r=nhieu(u*20,w*3,20,3,19),k=lo?.64+.16*b:.93+.08*(b-.5)+.11*(a-.5)-.08*cl((r-.65)*4);
      return [lo?[k*1.08,k*.86,k*.68]:[k,k*.99,k*.95],lo?-.7+.25*b:.14*b+.24*mep,.88];
    },.8);
    return new T.MeshStandardMaterial({map:t.map,normalMap:t.normalMap,roughnessMap:t.roughnessMap,roughness:1,color:c,...vm});
  };

  const inox=kimLoai('#dce5ea',{...vm,roughness:1,envMapIntensity:1.85});
  const inoxDam=kimLoai('#a6b4bc',{...vm,roughness:1,envMapIntensity:1.5});
  const goNau=go('#8c5832',{...vm});
  const goCua=son('#1f5b47',{...vm,troc:1});
  const sonDo=son('#c84434',{...vm,troc:1});
  const nhuaNgoc=caoSu('#249b8b',{...vm});
  const nhuaDo=caoSu('#d94b3d',{...vm});
  const nhuaVang=caoSu('#e3a22e',{...vm});
  const denCaoSu=caoSu('#24262b',{...vm});
  const suTrang=su('#faf4e6',{envMapIntensity:1.8});

  // --- MẶT VỈA HÈ, BÓ VỈA VÀ LÒNG ĐƯỜNG ---
  const sanVH=new T.Mesh(new T.PlaneGeometry(20.8,72),matViaHe);
  sanVH.rotation.x=-PI/2;sanVH.position.set(-3.6,0,-16);sanVH.receiveShadow=true;g.add(sanVH);
  const sanDg=new T.Mesh(new T.PlaneGeometry(28,72),matDuong);
  sanDg.rotation.x=-PI/2;sanDg.position.set(21,-.18,-16);sanDg.receiveShadow=true;g.add(sanDg);
  for(let i=0;i<11;i++){
    const vach=new T.Mesh(new T.PlaneGeometry(.28,3.2),nhua('#f0e8d0',{roughness:.85}));
    vach.rotation.x=-PI/2;vach.position.set(12.2,-.17,12-i*6.2);vach.receiveShadow=true;g.add(vach);
  }
  const bvVang=son('#e8b938',{...vm,troc:1}),bvDen=son('#2c2f34',{...vm,troc:1});
  for(let i=0;i<24;i++){
    g.add(H(.42,.26,2.72,i%2?bvDen:bvVang,[6.9,-.06,16-i*2.8],{R:.06,r:.04,k:.4}));
  }

  // --- BÀN INOX THẤP & TÔ PHỞ LỚN (CỔNG m.matCong KHOÉT LỖ ĐÚNG HÌNH) ---
  // Giữa (0,0,0) để trống hoàn toàn cho Bé Dê (cao ~4.5) đứng; bàn inox thấp đặt ngay phía trước tại (0, 0, 3.85)
  const TX=0,TZ=3.85,TY=1.72,R_CONG=.94;
  W.to=[TX,TY+.74,TZ];W.rTo=R_CONG;

  const banG=nhom(g);banG.position.set(TX,0,TZ);
  {
    const bw=3.65,bd=2.45,br=.22;
    const sh=new T.Shape;
    sh.moveTo(-bw/2+br,-bd/2);sh.lineTo(bw/2-br,-bd/2);sh.absarc(bw/2-br,-bd/2+br,br,-PI/2,0);
    sh.lineTo(bw/2,bd/2-br);sh.absarc(bw/2-br,bd/2-br,br,0,PI/2);
    sh.lineTo(-bw/2+br,bd/2);sh.absarc(-bw/2+br,bd/2-br,br,PI/2,PI);
    sh.lineTo(-bw/2,-bd/2+br);sh.absarc(-bw/2+br,-bd/2+br,br,PI,PI*1.5);
    // Khoét lỗ tròn ngay giữa mặt bàn khớp đáy tô phở
    const lo=new T.Path;lo.absarc(0,0,.58,0,V2,true);sh.holes.push(lo);
    const tg=new T.ExtrudeGeometry(sh,{depth:.08,bevelEnabled:true,bevelThickness:.025,bevelSize:.025,bevelSegments:4,curveSegments:20});
    tg.rotateX(-PI/2);
    banG.add(M(sonCanh(uvHop(tg,.45,0,1),.22,.05),inox,[0,TY-.08,0]));
    for(const sz of[-1,1])banG.add(H(bw-.18,.11,.08,inoxDam,[0,TY-.13,sz*(bd/2-.06)],{R:.03}));
    for(const sx of[-1,1])banG.add(H(.08,.11,bd-.18,inoxDam,[sx*(bw/2-.06),TY-.13,0],{R:.03}));
    for(const sx of[-1,1])for(const sz of[-1,1]){
      const x0=sx*1.48,z0=sz*.94;
      banG.add(M(new T.CylinderGeometry(.065,.065,TY-.06,18),inoxDam,[x0,(TY-.06)/2,z0],[sz*.05,0,-sx*.05]));
      banG.add(M(new T.CylinderGeometry(.078,.085,.09,16),denCaoSu,[x0+sx*.045,.045,z0+sz*.045]));
    }
    for(const sz of[-1,1])banG.add(M(new T.CylinderGeometry(.04,.04,2.92,14),inoxDam,[0,.42,sz*.96],[0,0,PI/2]));
    for(const sx of[-1,1])banG.add(M(new T.CylinderGeometry(.04,.04,1.9,14),inoxDam,[sx*1.49,.56,0],[PI/2,0,0]));
  }

  // --- TÔ PHỞ LỚN GIỮA BÀN (SỨ HOA LAM VIỆT NAM, RỖNG ĐÁY, MẶT NƯỚC LÀ CỔNG m.matCong) ---
  const toG=nhom(banG);toG.position.set(0,TY,0);
  // Hoạ tiết gốm sứ xanh lam trải đều từ miệng tới bụng tô (từ v=0 chân tô -> v=0.5 miệng -> v=1 lòng trong)
  const hoaSu=tranh(1024,512,(x,w,h)=>{
    x.fillStyle='#fbf4e4';x.fillRect(0,0,w,h);
    // Dải chỉ xanh lam gần miệng tô (y ~ 52% của canvas = miệng tô) & chân tô (y ~ 88%)
    const yR=h*.52,yB=h*.70,yF=h*.90;
    x.fillStyle='#1f4e8c';x.fillRect(0,yR-12,w,10);x.fillRect(0,yR+6,w,6);
    x.fillStyle='#c98e2c';x.fillRect(0,yR+18,w,5);
    x.fillStyle='#1f4e8c';x.fillRect(0,yF,w,12);
    // Dải hoa mai lam & dây lá chạy quanh BỤNG NGOÀI tô phở (nhìn nghiêng cực rõ!)
    for(let i=0;i<14;i++){
      const cx=(i+.5)*w/14;
      x.strokeStyle='#225699';x.lineWidth=5;
      x.beginPath();x.arc(cx,yB,24,0,V2);x.stroke();
      x.fillStyle='#2a64ad';
      for(let k=0;k<5;k++){
        const a=k/5*V2;
        x.beginPath();x.arc(cx+Math.cos(a)*13,yB+Math.sin(a)*13,6.5,0,V2);x.fill();
      }
      x.fillStyle='#d49b38';x.beginPath();x.arc(cx,yB,5.5,0,V2);x.fill();
      x.strokeStyle='#2b6d75';x.lineWidth=4;
      x.beginPath();x.moveTo(cx+24,yB);x.quadraticCurveTo(cx+w/28,yB-20,cx+w/14-24,yB);x.stroke();
    }
    // Dải hoa văn lam mảnh bên vành miệng trong (y ~ 36%)
    x.fillStyle='#1f4e8c';x.fillRect(0,h*.36,w,8);
    for(let i=0;i<24;i++){
      const cx=(i+.5)*w/24;
      x.strokeStyle='#255c9e';x.lineWidth=4;
      x.beginPath();x.arc(cx,h*.42,12,0,PI);x.stroke();
    }
    x.fillStyle='rgba(190,168,128,0.07)';
    for(let i=0;i<60;i++)x.fillRect(rnd(i)*w,rnd(i+9)*h,18+rnd(i+3)*30,4);
  });
  const matTo=new T.MeshStandardMaterial({map:hoaSu,roughness:.15,metalness:.02,envMapIntensity:1.75});
  const ptsTo=[
    [.58,0],[.64,0],[.65,.11],[.74,.20],[.92,.44],[1.06,.72],[1.11,.90],
    [1.08,.96],[1.01,.95],[.97,.88],[.935,.74],[.88,.54],[.60,.18],[.58,.08]
  ].map(p=>new T.Vector2(p[0],p[1]));
  toG.add(M(new T.LatheGeometry(ptsTo,64),matTo));

  // MẶT NƯỚC TÔ LÀ CỔNG: quạt tròn nhiều vòng, v=0 ở mép để m.matCong vẽ viền sáng đúng khuôn taoHem
  {
    const R_=10,N=72,P=[],U=[],I=[];
    for(let r=0;r<=R_;r++)for(let i=0;i<=N;i++){
      const a=i/N*V2,rr=R_CONG*r/R_;
      P.push(Math.cos(a)*rr,Math.sin(a)*rr,0);
      U.push(i/N,1-r/R_);
      if(r<R_&&i<N){const k=r*(N+1)+i;I.push(k,k+N+1,k+1,k+1,k+N+1,k+N+2)}
    }
    const q=new T.BufferGeometry;
    q.setAttribute('position',new T.Float32BufferAttribute(P,3));
    q.setAttribute('uv',new T.Float32BufferAttribute(U,2));
    q.setIndex(I);
    W.cong=new T.Mesh(q,m.matCong);
    W.cong.rotation.x=-PI/2;
    W.cong.position.set(TX,TY+.74,TZ);
    g.add(W.cong);
  }
  W.vien=M(new T.TorusGeometry(R_CONG*.96,.018,8,72),phat('#ffe59e',1.8),[TX,TY+.755,TZ],[-PI/2,0,0]);
  W.vien.castShadow=false;g.add(W.vien);

  // Vài lát hành lá & ớt nổi sát thành tô (tâm cổng trống hoàn toàn)
  W.hanh=nhom(toG);
  const mHanh=nhua('#3c9e4a',{roughness:.35}),mOt=nhua('#e03026',{roughness:.3});
  for(let i=0;i<11;i++){
    const a=i*.57+.3,rr=.76+.11*rnd(i);
    const o=M(new T.TorusGeometry(.052,.015,6,14),mHanh,[Math.cos(a)*rr,.755,Math.sin(a)*rr],[PI/2,0,a]);
    o.castShadow=false;W.hanh.add(o);
  }
  for(let i=0;i<4;i++){
    const a=i*1.55+.8,rr=.80+.06*rnd(i+5);
    const o=M(new T.CylinderGeometry(.042,.042,.018,12),mOt,[Math.cos(a)*rr,.755,Math.sin(a)*rr]);
    o.castShadow=false;W.hanh.add(o);
  }

  // --- ĐỒ GIA VỊ & ĐŨA MUỖNG TRÊN MẶT BÀN INOX (CHẠM KHÍT y=TY) ---
  const duaMat=go('#d6a868',{...vm});
  for(const s of[-.04,.04])banG.add(M(new T.CylinderGeometry(.016,.024,1.25,10),duaMat,[1.28,TY+.025,s+.22],[PI/2,0,.08]));
  const muong=nhom(banG);muong.position.set(1.48,TY+.04,.22);muong.rotation.y=-.15;
  muong.add(M(new T.SphereGeometry(.14,16,12),suTrang,[0,.02,.32],[0,0,0],[.85,.42,1.25]));
  muong.add(H(.055,.03,.68,suTrang,[0,.05,-.05],{R:.015,rot:[.12,0,0]}));

  const ongDua=nhom(banG);ongDua.position.set(-1.38,TY,-.72);
  ongDua.add(M(new T.CylinderGeometry(.17,.14,.46,20),nhuaNgoc,[0,.23,0]));
  for(let i=0;i<7;i++){
    const a=i/7*V2;
    ongDua.add(M(new T.CylinderGeometry(.014,.018,.78,8),duaMat,[Math.cos(a)*.065,.44,Math.sin(a)*.065],[Math.sin(a)*.12,0,-Math.cos(a)*.12]));
  }
  const chai=(x,z,mau,nap)=>{
    const c=nhom(banG);c.position.set(x,TY,z);
    c.add(M(new T.CylinderGeometry(.125,.13,.46,20),nhua(mau,{roughness:.28}),[0,.23,0]));
    c.add(M(new T.CylinderGeometry(.06,.125,.11,20),nhua(mau,{roughness:.28}),[0,.51,0]));
    c.add(M(new T.ConeGeometry(.045,.15,16),nhua(nap,{roughness:.3}),[0,.63,0]));
    c.add(M(new T.CylinderGeometry(.131,.132,.18,20,1,true),nhua('#fff7e6',{roughness:.7}),[0,.24,0]));
  };
  chai(-1.26,.12,'#d93424','#f2c84b');
  chai(-1.46,.48,'#422419','#d93424');

  const huGiam=nhom(banG);huGiam.position.set(-1.02,TY,-.78);
  huGiam.add(M(new T.CylinderGeometry(.16,.16,.34,22),kinh({opacity:.32,color:'#fff8e0'}),[0,.17,0]));
  huGiam.add(M(new T.CylinderGeometry(.14,.14,.22,20),nhua('#f5dfa6',{roughness:.15,transparent:true,opacity:.72}),[0,.12,0]));
  for(let i=0;i<5;i++)huGiam.add(M(new T.SphereGeometry(.032,8,8),nhua(i%2?'#f7f2dc':'#df3322',{roughness:.4}),[Math.cos(i*1.3)*.06,.09+i*.03,Math.sin(i*1.3)*.06]));
  huGiam.add(M(new T.CylinderGeometry(.165,.165,.06,22),inoxDam,[0,.36,0]));

  // Rổ rau thơm tinh tế hơn: lá húng quế mảnh + 2 miếng chanh + 2 trái ớt đỏ
  const roRau=nhom(banG);roRau.position.set(1.24,TY,-.66);
  roRau.add(M(new T.CylinderGeometry(.38,.27,.20,24),nhuaVang,[0,.10,0]));
  for(let i=0;i<28;i++){
    const a=i*2.39,rr=.04+.26*Math.sqrt(i/28);
    roRau.add(M(new T.SphereGeometry(.065,10,8),nhua(['#2d8a42','#48a850','#246e38','#65bd58'][i%4],{roughness:.5}),[Math.cos(a)*rr,.21+.07*rnd(i+3),Math.sin(a)*rr],[rnd(i)*.8,a,.5],[1.45,.28,.7]));
  }
  for(const[cx,cz,ry]of[[.14,.12,.4],[-.08,.18,1.2]]){
    roRau.add(M(new T.SphereGeometry(.08,12,10,0,PI),nhua('#5cb538',{roughness:.38}),[cx,.25,cz],[.35,ry,0]));
  }
  for(const[cx,cz,ry]of[[-.18,-.06,.7],[-.12,-.16,1.9]]){
    roRau.add(M(new T.ConeGeometry(.024,.15,10),nhua('#df2b20',{roughness:.32}),[cx,.25,cz],[PI/2,ry,.2]));
  }

  const hopGiay=nhom(banG);hopGiay.position.set(1.30,TY,.76);hopGiay.rotation.y=-.18;
  hopGiay.add(H(.44,.22,.28,nhuaNgoc,[0,.11,0],{R:.05}));
  hopGiay.add(M(new T.PlaneGeometry(.16,.14),nhua('#fffdf6',{roughness:.9,side:T.DoubleSide}),[0,.26,0],[.2,.3,.15]));

  // --- GHẾ NHỰA THẤP SÀI GÒN ---
  const ghe=(x,z,mt,rot=0,k=1)=>{
    const o=nhom(g);o.position.set(x,0,z);o.rotation.y=rot;o.scale.setScalar(k);
    o.add(H(1.18,.13,1.18,mt,[0,1.08,0],{R:.22,r:.05}));
    o.add(H(1.06,.10,1.06,mt,[0,.98,0],{R:.16,r:.03}));
    for(const a of[-1,1])for(const e of[-1,1]){
      o.add(H(.17,1.12,.17,mt,[a*.46,.54,e*.46],{rot:[e*.085,0,-a*.085],R:.045}));
    }
    for(const a of[-1,1]){
      o.add(H(.94,.11,.09,mt,[0,.44,a*.51],{R:.02}));
      o.add(H(.09,.11,.94,mt,[a*.51,.44,0],{R:.02}));
    }
    return o;
  };
  W.ghe=[
    ghe(-2.55,3.85,nhuaNgoc,.22,1.04),
    ghe(2.55,3.65,nhuaDo,-.35,1.04),
    ghe(.15,6.15,nhuaVang,.12,1.02),
    ghe(-4.7,-6.8,nhuaDo,.4,.96),
    ghe(-2.5,-7.6,nhuaNgoc,-.2,.96),
  ];
  {
    const bp=nhom(g);bp.position.set(-3.6,0,-7.2);
    bp.add(H(2.2,.09,1.6,inox,[0,1.62,0],{R:.14}));
    for(const sx of[-1,1])for(const sz of[-1,1])bp.add(M(new T.CylinderGeometry(.05,.05,1.6,12),inoxDam,[sx*.9,.8,sz*.62]));
    for(const[bx,bz]of[[-.45,.1],[.48,-.12]])bp.add(M(new T.CylinderGeometry(.32,.18,.24,20),suTrang,[bx,1.78,bz]));
    bp.add(M(new T.CylinderGeometry(.14,.11,.36,16),kinh({opacity:.35,color:'#d8f6ff'}),[.05,1.84,.38]));
    bp.add(M(new T.CylinderGeometry(.12,.10,.26,16),nhua('#c98624',{roughness:.12}),[.05,1.79,.38]));
  }

  // --- XE TỦ PHỞ KÍNH & NỒI NƯỚC LÈO BỐC KHÓI (BÊN TRÁI VỈA HÈ, RÕ NÉT Ở MỌI GÓC) ---
  const xeG=nhom(g);xeG.position.set(-4.15,0,-1.55);xeG.rotation.y=.26;
  xeG.add(H(2.8,1.85,1.65,inox,[0,1.22,0],{R:.1,k:.35}));
  for(const sx of[-1,1])for(const sz of[-1,1]){
    xeG.add(M(new T.CylinderGeometry(.22,.22,.11,20),denCaoSu,[sx*1.12,.22,sz*.64],[PI/2,0,0]));
    xeG.add(M(new T.CylinderGeometry(.09,.09,.13,14),inoxDam,[sx*1.12,.22,sz*.64],[PI/2,0,0]));
  }
  const bienXeTex=tranh(1024,512,(x,w,h)=>{
    x.fillStyle='#fdf2cf';x.fillRect(0,0,w,h);
    x.strokeStyle='#b82e24';x.lineWidth=18;x.strokeRect(18,18,w-36,h-36);
    x.strokeStyle='#1d6352';x.lineWidth=6;x.strokeRect(38,38,w-76,h-76);
    x.fillStyle='#c42a22';x.font='900 132px sans-serif';x.textAlign='center';x.textBaseline='middle';
    x.fillText('PHỞ BÒ',w/2,h*.38);
    x.fillStyle='#195e4d';x.font='800 66px sans-serif';
    x.fillText('GIA TRUYỀN · TÁI NẠM',w/2,h*.68);
    x.fillStyle='#d48e22';x.font='700 44px sans-serif';
    x.fillText('★ SÁNG SỚM SÀI GÒN ★',w/2,h*.84);
  });
  const bienXeM=new T.Mesh(new T.PlaneGeometry(2.55,1.42),new T.MeshStandardMaterial({map:bienXeTex,roughness:.45}));
  bienXeM.position.set(0,1.25,.84);xeG.add(bienXeM);

  const tuCao=1.95;
  for(const sx of[-1,1])for(const sz of[-1,1])xeG.add(H(.09,tuCao,.09,inoxDam,[sx*1.32,2.14+tuCao/2,sz*.74],{R:.02}));
  xeG.add(H(2.78,.11,1.62,inox,[0,2.14+tuCao,0],{R:.05}));
  const mKinh=kinh({opacity:.18,color:'#e8fff8'});
  xeG.add(M(new T.PlaneGeometry(2.56,tuCao-.1),mKinh,[0,2.14+tuCao/2,.74]));
  xeG.add(M(new T.PlaneGeometry(2.56,tuCao-.1),mKinh,[0,2.14+tuCao/2,-.74],[0,PI,0]));
  for(const sx of[-1,1])xeG.add(M(new T.PlaneGeometry(1.42,tuCao-.1),mKinh,[sx*1.32,2.14+tuCao/2,0],[0,sx*PI/2,0]));
  for(let k=0;k<5;k++)xeG.add(M(new T.CylinderGeometry(.32,.20,.16,20),suTrang,[-.75,2.24+k*.13,0]));
  xeG.add(M(new T.CylinderGeometry(.42,.42,.14,24),goNau,[.55,2.22,.05]));
  xeG.add(H(.36,.03,.18,inox,[.55,2.31,.05],{R:.01,rot:[0,.4,0]}));
  xeG.add(H(2.55,.06,1.35,inoxDam,[0,3.12,0],{R:.02}));
  xeG.add(H(.95,.18,.82,suTrang,[-.55,3.24,0],{R:.06}));
  for(let k=0;k<8;k++)xeG.add(M(new T.SphereGeometry(.12,10,8),nhua('#f9f4e4',{roughness:.6}),[-.75+k*.07,3.34,(rnd(k)-.5)*.3]));
  xeG.add(M(new T.CylinderGeometry(.03,.03,2.5,12),inoxDam,[0,3.88,0],[0,0,PI/2]));
  for(const tx of[.35,.82])xeG.add(M(new T.SphereGeometry(.22,14,12),nhua('#9e4234',{roughness:.5}),[tx,3.55,0],[0,0,0],[.85,1.3,.7]));

  // --- NỒI NƯỚC LÈO BỐC KHÓI ĐẶT NGAY TRƯỚC CẠNH XE PHỞ (RÕ RÀNG TRONG KHUNG CHÍNH & NGHIÊNG) ---
  const NX=-3.25,NZ=1.15;
  const noiG=nhom(g);noiG.position.set(NX,0,NZ);
  noiG.add(M(new T.CylinderGeometry(.92,.98,.72,32),son('#3a4248',{...vm,troc:1}),[0,.36,0]));
  noiG.add(M(new T.BoxGeometry(.42,.26,.16),phat('#ff7828',2.6),[0,.30,.92]));
  tan(noiG,[0,.32,1.08],1.8,'#ff8c38',.5);
  noiG.add(M(new T.CylinderGeometry(.88,.86,1.62,40),inox,[0,1.52,0]));
  noiG.add(M(new T.TorusGeometry(.88,.055,14,48),inox,[0,2.33,0],[PI/2,0,0]));
  for(const sx of[-1,1])noiG.add(M(new T.TorusGeometry(.18,.038,10,20,PI),inoxDam,[sx*.90,2.05,0],[0,0,-sx*PI/2]));
  noiG.add(M(new T.CircleGeometry(.83,32),new T.MeshStandardMaterial({color:'#e3a634',emissive:'#7a4808',emissiveIntensity:.35,roughness:.12,envMapIntensity:1.8}),[0,2.24,0],[-PI/2,0,0]));
  const va=nhom(noiG);va.position.set(.35,2.28,.1);va.rotation.set(.35,.2,-.48);
  va.add(M(new T.CylinderGeometry(.026,.026,1.35,10),inoxDam,[0,.55,0]));
  va.add(M(new T.SphereGeometry(.17,16,12,0,V2,PI/2,PI/2),inox,[0,-.12,0]));

  // --- HƠI NƯỚC BỐC KHÓI (NỒI NƯỚC LÈO & TÔ PHỞ LỚN — DÀY DẶN, NHÌN RÕ TRONG NẮNG SỚM) ---
  W.hoi=[];
  const taoKhoi=(cx,cy,cz,n,r,cao,op)=>{
    for(let i=0;i<n;i++){
      const o=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({
        map:TAN(),color:'#fffbf0',transparent:true,opacity:op,depthWrite:false,fog:true
      }));
      o.goc=[cx,cy,cz];o.k=i/n;o.r=r;o.cao=cao;o.op=op;o.p=i*2.17;
      g.add(o);W.hoi.push(o);
    }
  };
  taoKhoi(NX,2.40,NZ,16,.85,3.8,.48);
  taoKhoi(TX,TY+.86,TZ,10,.52,2.1,.34);

  // --- DÃY NHÀ PHỐ SÀI GÒN BÊN TRÁI + MÁI HIÊN SỌC + BẢNG HIỆU 3D "PHỞ BÒ" ---
  const MAU_NHA=['#f0da9a','#cfe0c6','#f4e6c2','#e8be96','#dce6c8','#edd18e'];
  for(let i=0;i<6;i++){
    const z=3.5-i*7.2,h=11.5+4.2*rnd(i*3+5),x=-7.4-.35*rnd(i+2);
    const mt=vuaPho(MAU_NHA[i%MAU_NHA.length]);
    g.add(H(3.2,h,7.0,mt,[x-1.1,h/2,z],{k:.12,R:.1,toi:.22}));
    const mx=x+.52;
    g.add(H(.48,.34,7.2,mt,[mx,h+.04,z]));
    g.add(H(.44,.24,7.1,mt,[mx,4.85,z]));
    if(i%2==0)g.add(H(1.1,.22,7.1,sonDo,[mx+.35,h-.15,z],{rot:[0,0,-.32]}));
    if(i==0||i==1){
      g.add(M(new T.PlaneGeometry(4.2,3.8),phat('#ffcf7a',1.35),[mx+.03,2.0,z],[0,PI/2,0]));
      for(const ez of[-2.15,-.72,.72,2.15])g.add(H(.22,4.1,.22,goCua,[mx,2.05,z+ez]));
      g.add(H(.26,.3,4.5,goCua,[mx,4.12,z]));
    }else{
      for(let k=0;k<4;k++)g.add(H(.16,3.8,.95,goCua,[mx,1.95,z-1.65+k*1.1],{R:.03}));
      g.add(H(.36,.35,4.3,goNau,[mx,4.05,z]));
    }
    if(i<4){
      const maiMat=vai('#fff7e2',{...vm,in:{lap:1,ve:(x_,w)=>{
        x_.fillStyle=i%2?'#c9493b':'#1e7d67';
        for(let k=0;k<4;k++)x_.fillRect(k*w/4,0,w/8,w);
      }}});
      g.add(H(2.7,.10,6.2,maiMat,[mx+1.25,4.85,z],{rot:[0,0,-.30],k:.22}));
      g.add(H(.09,.42,6.2,maiMat,[mx+2.54,4.28,z],{R:.02}));
    }
    for(let t=0;t<(h>13?2:1);t++)for(const ez of[-1.6,1.6]){
      const y=7.2+t*4.1;
      g.add(M(new T.PlaneGeometry(1.15,1.95),nhua('#2c3a3e',{roughness:.7}),[mx+.03,y,z+ez],[0,PI/2,0]));
      for(const q of[-1,1])g.add(H(.10,2.05,.62,goCua,[mx+.22,y,z+ez+q*.92],{rot:[0,-q*.32,0]}));
      g.add(H(.38,.18,1.75,goNau,[mx+.14,y-1.1,z+ez]));
      if(rnd(i+t+ez)>.35)for(let k=0;k<5;k++){
        g.add(M(new T.SphereGeometry(.22+.08*rnd(k+i),10,8),nhua(['#3d8c4b','#5aa858','#e8a938'][k%3],{roughness:.8}),[mx+.34,y-.86+.1*rnd(k),z+ez-.55+k*.28]));
      }
    }
  }

  // Bảng hiệu 3D "PHỞ BÒ · TÁI NẠM" treo trên mái hiên bên trái
  {
    const b=nhom(g);b.position.set(-4.35,7.2,-1.8);b.rotation.y=.35;
    b.add(H(3.9,1.85,.30,son('#fdf1cc',{...vm,troc:0}),[0,0,0],{R:.12}));
    b.add(H(4.1,2.05,.22,son('#1c5e4d',{...vm,troc:0}),[0,0,-.06],{R:.14}));
    const c=chuKhoi(font,['PHỞ BÒ'],{rong:3.2,cao:1.05,day:.12,mau:'#d62820',canh:'#8c1a14'});
    for(const q of c.chu)q.position.set(q.goc[0],q.goc[1],0);
    c.position.set(0,.02,.18);b.add(c);
    const l=chuKhoi(font,['TÁI NẠM'],{rong:2.4,cao:.42,day:.08,mau:'#1a5e4e',canh:'#113d32'});
    for(const q of l.chu)q.position.set(...q.goc);
    l.position.set(0,-.58,.18);b.add(l);
    for(const e of[-1.3,1.3])b.add(H(.09,1.6,.09,inoxDam,[e,1.55,0]));
  }

  // Dây bóng đèn dây tóc vàng ấm treo dọc mép mái hiên quán phở
  W.denTre=[];
  {
    const dayMat=nhua('#222428',{roughness:.7});
    const P=[];for(let i=0;i<=16;i++){const k=i/16;P.push(V(-4.35,4.18-.22*Math.sin(k*PI),5.2-k*14))}
    g.add(bong(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),32,.025,6),dayMat)));
    for(let i=1;i<7;i++){
      const p=P[Math.round(i*16/7)];
      const o=nhom(g);o.position.copy(p);
      o.add(M(new T.CylinderGeometry(.045,.055,.12,12),inoxDam,[0,-.08,0]));
      o.add(M(new T.SphereGeometry(.12,14,12),phat('#ffe49c',2.2),[0,-.22,0]));
      tan(o,[0,-.22,0],1.65,'#ffd478',.28);
      o.k=i;W.denTre.push(o);
    }
  }

  // --- CÂY ME VỈA HÈ SÀI GÒN BÊN PHẢI (TÁN MỊN, CÀNH UỐN, LÁ ĐÓN NẮNG SỚM) ---
  {
    const cay=nhom(g);cay.position.set(5.45,0,-3.2);
    cay.add(H(2.2,.32,2.2,vuaPho('#c98664'),[0,.16,0],{R:.06}));
    cay.add(M(new T.BoxGeometry(1.75,.28,1.75),nhua('#524030',{roughness:.95}),[0,.18,0]));
    const thanMat=go('#6b503b',{...vm});
    cay.add(M(new T.CylinderGeometry(.36,.52,5.8,20),thanMat,[0,2.9,0],[0,0,.05]));
    const canh=(pts,r)=>{cay.add(bong(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>V(...p))),16,r,10),thanMat)))};
    canh([[0,4.8,0],[-.8,6.2,.2],[-2.1,7.3,.4]],.19);
    canh([[0,5.0,0],[.7,6.3,-.3],[1.8,7.4,-.6]],.17);
    canh([[0,5.2,0],[-.2,6.6,-1.1],[-.6,7.6,-2.0]],.15);
    // Tán lá mượt nhiều cụm nhỏ (SphereGeometry 14x10 không bị góc cạnh)
    const laMau=['#388746','#52a852','#7cc75a','#2d6f3e','#92d462'];
    for(let i=0;i<56;i++){
      const a=i*2.399,rr=.35+2.85*Math.sqrt(i/56),yy=7.0+2.1*Math.sin((1-rr/3.6)*PI/2)+rnd(i)*.85;
      const sx=.55+.52*rnd(i+3);
      cay.add(M(new T.SphereGeometry(sx,14,10),nhua(laMau[i%5],{roughness:.76}),[Math.cos(a)*rr-.75,yy,Math.sin(a)*rr],[rnd(i)*.5,a,rnd(i+7)*.5],[1.18,.72,1.12]));
    }
  }

  // Cột điện + dây điện giăng ngang trời sáng sớm + biển tên đường xanh Sài Gòn
  {
    g.add(M(new T.CylinderGeometry(.20,.28,14,18),vuaPho('#cfc8ba'),[5.6,7,-10.5]));
    for(let i=0;i<3;i++)g.add(H(2.2,.14,.16,inoxDam,[5.5,11.8-i*.55,-10.5]));
    const bd=nhom(g);bd.position.set(4.85,6.2,-10.5);bd.rotation.y=-.35;
    bd.add(H(1.65,.58,.08,son('#1a5fa8',{...vm,troc:0}),[0,0,0],{R:.04}));
    bd.add(H(1.52,.46,.09,nhua('#f5f7fa',{roughness:.5}),[0,0,.01],{R:.02}));
    const dayMat=nhua('#1f2328',{roughness:.7});
    for(let i=0;i<5;i++){
      const P=[];for(let k=0;k<=16;k++){const u=k/16;P.push(V(mix(-7.2,6.2,u),mix(10.8+rnd(i)*1.4,11.2+rnd(i+4)*1.2,u)-1.25*4*u*(1-u),mix(-3-i*5,-6-i*4.5,u)))}
      g.add(bong(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),28,.026,6),dayMat)));
    }
  }

  // Dãy nhà bên kia đường (x=15..19) đón nắng sáng
  for(let i=0;i<5;i++){
    const z=2-i*8.5,h=11+5*rnd(i*7+2),mt=vuaPho(MAU_NHA[(i+2)%MAU_NHA.length]);
    g.add(H(3.5,h,7.8,mt,[17.2,h/2-.18,z],{k:.12,R:.1,toi:.18}));
    for(let t=0;t<2;t++)for(const ez of[-1.8,1.8]){
      g.add(M(new T.PlaneGeometry(1.1,1.8),nhua('#384d52',{roughness:.6}),[15.42,4.5+t*4.0,z+ez],[0,-PI/2,0]));
    }
  }

  // --- ĐƯỜNG CHÂN TRỜI SÀI GÒN SÁNG SỚM (CÓ CỬA SỔ ĐÓN NẮNG, BỒN NƯỚC, ANTEN, SƯƠNG VÀNG) ---
  for(let l=0;l<3;l++){
    const t=tranh(2048,1024,(x,w,h)=>{
      const nen_=['#84aca6','#abc9b8','#d8dfc0'][l],cs=['#fff1c2','#fff5d4','#fff9e4'][l];
      let X=-20,k=l*50+11;
      while(X<w){
        const bw=85+115*rnd(k+1),bh=h*([.16,.28,.38][l]+[.18,.22,.26][l]*rnd(k+2)),y=h-bh;
        x.fillStyle=nen_;x.fillRect(X,y,bw,bh);
        // Tum sân thượng & bồn nước inox nhỏ đặc trưng nhà phố Sài Gòn
        if(rnd(k+3)>.48){x.fillRect(X+bw*.22,y-28,bw*.34,30);x.fillRect(X+bw*.62,y-22,22,24)}
        if(rnd(k+4)>.45){x.fillRect(X+bw*.76,y-64,4,66);x.fillRect(X+bw*.76-12,y-52,28,3)}
        if(rnd(k+5)>.62){x.beginPath();x.moveTo(X-4,y+2);x.lineTo(X+bw/2,y-36);x.lineTo(X+bw+4,y+2);x.fill()}
        // Ô cửa sổ phản nắng sáng sớm
        x.fillStyle=cs;
        for(let a=y+22;a<h-22;a+=34)for(let b=X+14;b<X+bw-18;b+=26){
          if(rnd(a*3+b*7+l)>.55){x.globalAlpha=.38+.35*rnd(a+b);x.fillRect(b,a,13,18)}
        }
        x.globalAlpha=1;X+=bw+6;k+=7;
      }
    });
    const o=new T.Mesh(new T.PlaneGeometry(78+l*16,38+l*8),new T.MeshBasicMaterial({map:t,transparent:true,fog:false,toneMapped:false}));
    o.position.set((l-1)*4,14+l*3.0,-52-l*9);o.renderOrder=-5-l;g.add(o);
  }
  {
    const sun=new T.Mesh(new T.CircleGeometry(5.5,48),new T.MeshBasicMaterial({color:C('#fff8d6').multiplyScalar(1.6),fog:false,toneMapped:false}));
    sun.position.set(14,22,-78);sun.renderOrder=-8.5;g.add(sun);
    tan(g,[14,22,-77],68,'#ffdf8e',.65);
  }
  for(const[rx,ry,rz,s]of[[2.4,6.4,-1.5,1],[.4,5.6,1.8,.85]]){
    const tia=new T.Mesh(new T.PlaneGeometry(2.6*s,15*s),new T.MeshBasicMaterial({
      map:TAN(),color:C('#ffe8a3').multiplyScalar(.22),transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false
    }));
    tia.position.set(rx,ry,rz);tia.rotation.set(0,-.25,-.52);g.add(tia);
  }

  // --- ĐỘNG THEO NHỊP b ---
  W.dat=(b)=>{
    for(const o of W.hoi){
      const u=(o.k+b*.11)%1;
      o.position.set(
        o.goc[0]+Math.sin(b*1.6+o.p)*(.14+u*.34),
        o.goc[1]+u*o.cao,
        o.goc[2]+Math.cos(b*1.3+o.p)*(.12+u*.24)
      );
      o.scale.setScalar(o.r*(.55+u*1.85));
      o.material.opacity=Math.sin(u*PI)*o.op;
    }
    for(const o of W.denTre)o.rotation.z=.04*Math.sin(b*PI/3+o.k);
    W.vien.scale.setScalar(.96+.03*Math.sin(b*PI));
  };
  return W;
}

// ================= 2. BIỂN PHỞ (CHỜ CLAUDE CHẤM QUÁN PHỞ RỒI MỚI DỰNG) =================
export function taoBienPho(m){
  const g=nhom(m.sc),W={g};
  W.den={nang:'#ffe09a',kn:2.6,troi:'#fff2cc',kt:1.0,vien:'#ffd27a',kv:1.4,hem:['#fff0c4','#c98830'],kh:.8,env:m.sc.environment,ke:.5,bong:14,suong:new T.Fog('#f4c86a',30,100)};
  W.ct={nang:{huong:[8,14,10],mem:.05,dich:[0,2,0]},vom:{rong:.8,dich:[0,2,0]}};
  W.dat=()=>{};return W;
}

// ================= 3. TRANG VỞ Ô LY (CHỜ CLAUDE CHẤM QUÁN PHỞ RỒI MỚI DỰNG) =================
export function taoTrangVo(m){
  const g=nhom(m.sc),W={g};
  W.den={nang:'#fff8e8',kn:2.8,troi:'#d8ebff',kt:1.0,vien:'#ffffff',kv:1.1,hem:['#ffffff','#d8e2ee'],kh:.85,env:m.sc.environment,ke:.4,bong:14,suong:new T.Fog('#f7f4ec',40,120)};
  W.ct={nang:{huong:[-10,16,12],mem:.04,dich:[0,2,0]},vom:{rong:.8,dich:[0,2,0]}};
  W.dat=()=>{};return W;
}
