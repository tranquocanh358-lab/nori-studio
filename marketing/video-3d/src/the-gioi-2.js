// Ba thế giới của "Săn aura" tập 2: taoQuanPho, taoBienPho, taoTrangVo.
// Chép đúng khuôn the-gioi.js: mỗi hàm trả {g, den, ct, dat(b)}. Không sửa may.js, de-bong.js, the-gioi.js.
import {T,cl,mix,em,rnd,bong,hop,nhua,chuKhoi} from './may.js';
import {go,son,vai,kimLoai,su,caoSu,giay,kinh,tam,may4,nhieu,uvHop,sonCanh} from './vat-lieu.js';
import {M,H} from './phong-ngu.js';
import {PI,V2,V,lopVo,batDen,TAN} from './the-gioi.js';
export {batDen};

const C=c=>new T.Color(c),vm={vertexColors:true};
const nhom=cha=>{const g=new T.Group;cha&&cha.add(g);return g};
const phat=(c,k=1)=>new T.MeshBasicMaterial({color:C(c).multiplyScalar(k),toneMapped:false});
const tranh=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const tan=(cha,p,s,c,k)=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:TAN(),color:C(c).multiplyScalar(k),transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false,fog:false}));m.position.set(...p);m.scale.setScalar(s);cha.add(m);return m};

function vom(mau,{nang,mn='#fff',R=95}={}){
  const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{a:{value:mau.map(e=>C(e[1]))},h:{value:mau.map(e=>e[0])},s:{value:nang?V(...nang).normalize():V(0,-1,0)},ms:{value:C(mn)}},
    vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`varying vec3 d;uniform vec3 a[${mau.length}];uniform float h[${mau.length}];uniform vec3 s,ms;void main(){vec3 n=normalize(d);float y=n.y;vec3 c=a[0];for(int i=1;i<${mau.length};i++)c=mix(c,a[i],smoothstep(h[i-1],h[i],y));float k=max(dot(n,s),0.);c+=ms*(pow(k,380.)*1.8+pow(k,26.)*.52+pow(k,5.)*.22);gl_FragColor=vec4(c,1.);}`});
  const o=new T.Mesh(new T.SphereGeometry(R,48,32),m);o.frustumCulled=false;o.renderOrder=-9;return o;
}

const gop=(cha,g,mat,ds)=>{
  const i=bong(new T.InstancedMesh(g,mat,ds.length)),e=new T.Matrix4,q=new T.Quaternion,u=new T.Euler,s=V(1,1,1),c=new T.Color;
  ds.forEach((d,k)=>{
    e.compose(V(...d.p),q.setFromEuler(u.set(...(d.r||[0,0,0]))),Array.isArray(d.s)?s.set(...d.s):s.setScalar(d.s||1));
    i.setMatrixAt(k,e);
    if(d.c)i.setColorAt(k,c.set(d.c));
  });
  i.frustumCulled=false;cha.add(i);return i;
};

// ================= 1. QUÁN PHỞ VỈA HÈ SÀI GÒN (SÁNG SỚM, NẮNG XIÊN ẤM TRONG) =================
export function taoQuanPho(m,font){
  const g=nhom(m.sc),W={g};
  // Sửa (1): Kéo nắng ấm & bầu trời trong hơn (bỏ ám xanh úa -> vàng mơ sáng sớm + trời lam trong)
  const v=vom([[-.2,'#ead0a6'],[0,'#ffcc70'],[.12,'#ffebc0'],[.30,'#e8f4ff'],[.62,'#8cc4f0'],[1,'#3e84cc']],{nang:[.62,.24,-.74],mn:'#fff8dc'});
  g.add(v);
  const env=lopVo(m.R,v,s=>{
    const ts=(p,w,h,c,k)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),phat(c,k));o.position.set(...p);o.lookAt(0,0,0);s.add(o)};
    ts([22,12,-14],18,18,'#ffe69e',3.6);
    ts([-20,10,16],16,18,'#d0e8ff',1.55);
    ts([0,28,4],24,24,'#fff8eb',1.25);
  });
  W.den={
    nang:'#ffdfa0',kn:3.15,
    troi:'#d2e8ff',kt:1.05,
    vien:'#ffc46e',kv:1.65,pv:[-8,7,-12],
    hem:['#eef6ff','#ad7e52'],kh:.78,
    env,ke:.70,bong:14,
    suong:new T.Fog('#faebd0',42,126)
  };
  W.ct={nang:{huong:[14,9.5,9],mem:.045,dich:[0,2.2,1.5]},vom:{rong:.82,dich:[0,2.2,1.5]}};

  // Vật liệu vỉa hè ấm cát sáng
  const vhTex=tam('viahe_pho2',1024,1024,(u,w)=>{
    const n=6,x=u*n,y=w*n,i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j;
    const khe=Math.min(fx,1-fx,fy,1-fy)<.032?1:0;
    const mep=Math.max(0,1-Math.min(fx,1-fx,fy,1-fy)/.08);
    const a=may4(u,w,4,4,13,5),b=nhieu(u*110,w*110,110,110,7);
    const s=(Math.sin(i*37.1+j*91.7)*43758.5)%1;
    const am=cl((a-.60)*6.5);
    const k=(.84+.08*(s-.5)+.09*(b-.5)+.10*(a-.5))*(khe?.40:1)*(1-.07*mep)*(1-.16*am);
    return [[k*1.05,k*.97,k*.86],khe?-1.2:(.3*b+.5*a)*(1-am)-.25*mep,khe?.92:mix(.78,.18,am)];
  },.75);
  const matViaHe=new T.MeshStandardMaterial({map:vhTex.map.clone(),normalMap:vhTex.normalMap.clone(),roughnessMap:vhTex.roughnessMap.clone(),roughness:1,color:'#eedcc2',envMapIntensity:1.25});
  for(const k of['map','normalMap','roughnessMap']){matViaHe[k].repeat.set(6,16);matViaHe[k].needsUpdate=true}

  const dgTex=tam('duong_pho',512,512,(u,w)=>{
    const a=may4(u,w,5,5,27,4),b=nhieu(u*140,w*140,140,140,11),am=cl((a-.56)*5);
    const k=mix(.36+.12*(b-.5)+.10*(a-.5),.22,am);
    return [[k*.98,k,k*1.04],(.6*b+.4*a)*(1-am),mix(.86,.22,am)];
  },.7);
  const matDuong=new T.MeshStandardMaterial({map:dgTex.map.clone(),normalMap:dgTex.normalMap.clone(),roughnessMap:dgTex.roughnessMap.clone(),roughness:1,color:'#6d737a',envMapIntensity:1.3});
  for(const k of['map','normalMap','roughnessMap']){matDuong[k].repeat.set(5,16);matDuong[k].needsUpdate=true}

  const vuaPho=c=>{
    const t=tam('vua_pho',1024,1024,(u,w)=>{
      const a=may4(u,w,5,5,73,5),b=nhieu(u*95,w*95,95,95,5),lo=a>.71?1:0,mep=cl((a-.65)*14)*(1-lo);
      const r=nhieu(u*20,w*3,20,3,19),k=lo?.64+.16*b:.94+.08*(b-.5)+.10*(a-.5)-.07*cl((r-.65)*4);
      return [lo?[k*1.10,k*.85,k*.66]:[k*1.02,k*.99,k*.94],lo?-.7+.25*b:.14*b+.24*mep,.88];
    },.8);
    return new T.MeshStandardMaterial({map:t.map,normalMap:t.normalMap,roughnessMap:t.roughnessMap,roughness:1,color:c,...vm});
  };

  const inox=kimLoai('#e2eaef',{...vm,roughness:1,envMapIntensity:1.85});
  const inoxDam=kimLoai('#aab7bf',{...vm,roughness:1,envMapIntensity:1.5});
  const goNau=go('#8f5932',{...vm});
  const goCua=son('#1f5b47',{...vm,troc:1});
  const sonDo=son('#cb4434',{...vm,troc:1});
  const nhuaNgoc=caoSu('#249b8b',{...vm});
  const nhuaDo=caoSu('#dc4a3c',{...vm});
  const nhuaVang=caoSu('#e8a62c',{...vm});
  const denCaoSu=caoSu('#24262b',{...vm});
  const suTrang=su('#fcf6e8',{envMapIntensity:1.8});

  // Mặt vỉa hè, bó vỉa, lòng đường
  const sanVH=new T.Mesh(new T.PlaneGeometry(20.8,72),matViaHe);
  sanVH.rotation.x=-PI/2;sanVH.position.set(-3.6,0,-16);sanVH.receiveShadow=true;g.add(sanVH);
  const sanDg=new T.Mesh(new T.PlaneGeometry(28,72),matDuong);
  sanDg.rotation.x=-PI/2;sanDg.position.set(21,-.18,-16);sanDg.receiveShadow=true;g.add(sanDg);
  for(let i=0;i<11;i++){
    const vach=new T.Mesh(new T.PlaneGeometry(.28,3.2),nhua('#f5eed8',{roughness:.85}));
    vach.rotation.x=-PI/2;vach.position.set(12.2,-.17,12-i*6.2);vach.receiveShadow=true;g.add(vach);
  }
  const bvVang=son('#ebb938',{...vm,troc:1}),bvDen=son('#2c2f34',{...vm,troc:1});
  for(let i=0;i<24;i++)g.add(H(.42,.26,2.72,i%2?bvDen:bvVang,[6.9,-.06,16-i*2.8],{R:.06,r:.04,k:.4}));

  // Bàn inox thấp & Tô phở lớn (cổng m.matCong khoét lỗ đúng hình)
  const TX=0,TZ=3.85,TY=1.72,R_CONG=.94;
  W.to=[TX,TY+.74,TZ];W.rTo=R_CONG;
  const banG=nhom(g);banG.position.set(TX,0,TZ);
  {
    const bw=3.65,bd=2.45,br=.22,sh=new T.Shape;
    sh.moveTo(-bw/2+br,-bd/2);sh.lineTo(bw/2-br,-bd/2);sh.absarc(bw/2-br,-bd/2+br,br,-PI/2,0);
    sh.lineTo(bw/2,bd/2-br);sh.absarc(bw/2-br,bd/2-br,br,0,PI/2);
    sh.lineTo(-bw/2+br,bd/2);sh.absarc(-bw/2+br,bd/2-br,br,PI/2,PI);
    sh.lineTo(-bw/2,-bd/2+br);sh.absarc(-bw/2+br,-bd/2+br,br,PI,PI*1.5);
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

  // Tô phở sứ hoa lam rỗng đáy
  const toG=nhom(banG);toG.position.set(0,TY,0);
  const hoaSu=tranh(1024,512,(x,w,h)=>{
    x.fillStyle='#fcf5e6';x.fillRect(0,0,w,h);
    const yR=h*.52,yB=h*.70,yF=h*.90;
    x.fillStyle='#1f4e8c';x.fillRect(0,yR-12,w,10);x.fillRect(0,yR+6,w,6);
    x.fillStyle='#c98e2c';x.fillRect(0,yR+18,w,5);
    x.fillStyle='#1f4e8c';x.fillRect(0,yF,w,12);
    for(let i=0;i<14;i++){
      const cx=(i+.5)*w/14;
      x.strokeStyle='#225699';x.lineWidth=5;x.beginPath();x.arc(cx,yB,24,0,V2);x.stroke();
      x.fillStyle='#2a64ad';
      for(let k=0;k<5;k++){const a=k/5*V2;x.beginPath();x.arc(cx+Math.cos(a)*13,yB+Math.sin(a)*13,6.5,0,V2);x.fill()}
      x.fillStyle='#d49b38';x.beginPath();x.arc(cx,yB,5.5,0,V2);x.fill();
      x.strokeStyle='#2b6d75';x.lineWidth=4;x.beginPath();x.moveTo(cx+24,yB);x.quadraticCurveTo(cx+w/28,yB-20,cx+w/14-24,yB);x.stroke();
    }
    x.fillStyle='#1f4e8c';x.fillRect(0,h*.36,w,8);
    for(let i=0;i<24;i++){const cx=(i+.5)*w/24;x.strokeStyle='#255c9e';x.lineWidth=4;x.beginPath();x.arc(cx,h*.42,12,0,PI);x.stroke()}
    x.fillStyle='rgba(190,168,128,0.07)';for(let i=0;i<60;i++)x.fillRect(rnd(i)*w,rnd(i+9)*h,18+rnd(i+3)*30,4);
  });
  const matTo=new T.MeshStandardMaterial({map:hoaSu,roughness:.15,metalness:.02,envMapIntensity:1.75});
  const ptsTo=[[0.58,0],[.64,0],[.65,.11],[.74,.20],[.92,.44],[1.06,.72],[1.11,.90],[1.08,.96],[1.01,.95],[.97,.88],[.935,.74],[.88,.54],[.60,.18],[.58,.08]].map(p=>new T.Vector2(p[0],p[1]));
  toG.add(M(new T.LatheGeometry(ptsTo,64),matTo));

  // Mặt nước cổng m.matCong
  {
    const R_=10,N=72,P=[],U=[],I=[];
    for(let r=0;r<=R_;r++)for(let i=0;i<=N;i++){
      const a=i/N*V2,rr=R_CONG*r/R_;
      P.push(Math.cos(a)*rr,Math.sin(a)*rr,0);U.push(i/N,1-r/R_);
      if(r<R_&&i<N){const k=r*(N+1)+i;I.push(k,k+N+1,k+1,k+1,k+N+1,k+N+2)}
    }
    const q=new T.BufferGeometry;q.setAttribute('position',new T.Float32BufferAttribute(P,3));q.setAttribute('uv',new T.Float32BufferAttribute(U,2));q.setIndex(I);
    W.cong=new T.Mesh(q,m.matCong);W.cong.rotation.x=-PI/2;W.cong.position.set(TX,TY+.74,TZ);g.add(W.cong);
  }
  W.vien=M(new T.TorusGeometry(R_CONG*.96,.018,8,72),phat('#ffe59e',1.8),[TX,TY+.755,TZ],[-PI/2,0,0]);
  W.vien.castShadow=false;g.add(W.vien);

  // Sửa (3): Rải hành ngò lộn xộn tự nhiên + thêm lát thịt bò & sợi bánh phở nổi sát mép tô (chừa tâm cổng sạch)
  W.hanh=nhom(toG);
  const mHanh1=nhua('#389942',{roughness:.35}),mHanh2=nhua('#52b34e',{roughness:.4}),mOt=nhua('#e02e22',{roughness:.28});
  const mThit1=nhua('#8c4938',{roughness:.48}),mThit2=nhua('#a85a48',{roughness:.42}),mPho=nhua('#fbf5e4',{roughness:.28});
  // Hành lá cắt khúc + ngò rí rải cụm không đều quanh rìa
  const cumGoc=[.25,.42,.58,1.55,1.78,1.92,2.85,3.12,3.40,4.55,4.72,4.95,5.42,5.68,5.95,0.95,2.35,3.95];
  cumGoc.forEach((a,i)=>{
    const rr=.65+.23*rnd(i*7+3),sc=.65+.7*rnd(i*5+1);
    const o=M(new T.TorusGeometry(.044*sc,.015,6,12),i%2?mHanh1:mHanh2,[Math.cos(a)*rr,.752+rnd(i)*.008,Math.sin(a)*rr],[PI/2+(rnd(i+2)-.5)*.35,(rnd(i+4)-.5)*.3,a]);
    o.castShadow=false;W.hanh.add(o);
    if(i%3==0){
      const la=M(new T.SphereGeometry(.055*sc,8,6),mHanh2,[Math.cos(a+.08)*(rr-.04),.755,Math.sin(a+.08)*(rr-.04)],[.1,a,.2],[1.4,.22,.7]);
      la.castShadow=false;W.hanh.add(la);
    }
  });
  // 4 lát thịt bò thái mỏng hơi cong nổi sát mép tô
  for(const[a,rr,ry,mt]of[[.75,.74,.4,mThit1],[2.45,.76,1.8,mThit2],[4.15,.73,2.9,mThit1],[5.35,.77,.9,mThit2]]){
    const th=M(new T.SphereGeometry(.14,14,10),mt,[Math.cos(a)*rr,.756,Math.sin(a)*rr],[.12,ry,.08],[1.35,.18,.78]);
    th.castShadow=false;W.hanh.add(th);
  }
  // 5 sợi bánh phở trắng uốn lượn nổi gần thành tô
  for(const[a0,a1,rr]of[[.1,.85,.82],[1.35,2.05,.79],[2.7,3.35,.83],[3.8,4.45,.78],[5.0,5.65,.81]]){
    const P=[];
    for(let k=0;k<=8;k++){
      const u=k/8,a=mix(a0,a1,u),r=rr+.045*Math.sin(u*PI*2.5+a0);
      P.push(V(Math.cos(a)*r,.754+.006*Math.sin(u*PI),Math.sin(a)*r));
    }
    const so=M(new T.TubeGeometry(new T.CatmullRomCurve3(P),18,.018,6),mPho);
    so.scale.set(1,.45,1);so.position.y=.415;so.castShadow=false;W.hanh.add(so);
  }
  // Vài lát ớt đỏ rải ngẫu nhiên
  for(const[a,rr]of[[1.15,.78],[3.55,.72],[5.82,.75]]){
    const o=M(new T.CylinderGeometry(.038,.038,.016,10),mOt,[Math.cos(a)*rr,.756,Math.sin(a)*rr],[.1,a,.08]);
    o.castShadow=false;W.hanh.add(o);
  }

  // Đồ gia vị & đũa muỗng trên mặt bàn inox
  const duaMat=go('#d6a868',{...vm});
  for(const s of[-.04,.04])banG.add(M(new T.CylinderGeometry(.016,.024,1.25,10),duaMat,[1.28,TY+.025,s+.22],[PI/2,0,.08]));
  const muong=nhom(banG);muong.position.set(1.48,TY+.04,.22);muong.rotation.y=-.15;
  muong.add(M(new T.SphereGeometry(.14,16,12),suTrang,[0,.02,.32],[0,0,0],[.85,.42,1.25]));
  muong.add(H(.055,.03,.68,suTrang,[0,.05,-.05],{R:.015,rot:[.12,0,0]}));

  const ongDua=nhom(banG);ongDua.position.set(-1.38,TY,-.72);
  ongDua.add(M(new T.CylinderGeometry(.17,.14,.46,20),nhuaNgoc,[0,.23,0]));
  for(let i=0;i<7;i++){const a=i/7*V2;ongDua.add(M(new T.CylinderGeometry(.014,.018,.78,8),duaMat,[Math.cos(a)*.065,.44,Math.sin(a)*.065],[Math.sin(a)*.12,0,-Math.cos(a)*.12]))}
  const chai=(x,z,mau,nap)=>{
    const c=nhom(banG);c.position.set(x,TY,z);
    c.add(M(new T.CylinderGeometry(.125,.13,.46,20),nhua(mau,{roughness:.28}),[0,.23,0]));
    c.add(M(new T.CylinderGeometry(.06,.125,.11,20),nhua(mau,{roughness:.28}),[0,.51,0]));
    c.add(M(new T.ConeGeometry(.045,.15,16),nhua(nap,{roughness:.3}),[0,.63,0]));
    c.add(M(new T.CylinderGeometry(.131,.132,.18,20,1,true),nhua('#fff7e6',{roughness:.7}),[0,.24,0]));
  };
  chai(-1.26,.12,'#d93424','#f2c84b');chai(-1.46,.48,'#422419','#d93424');

  const huGiam=nhom(banG);huGiam.position.set(-1.02,TY,-.78);
  huGiam.add(M(new T.CylinderGeometry(.16,.16,.34,22),kinh({opacity:.32,color:'#fff8e0'}),[0,.17,0]));
  huGiam.add(M(new T.CylinderGeometry(.14,.14,.22,20),nhua('#f5dfa6',{roughness:.15,transparent:true,opacity:.72}),[0,.12,0]));
  for(let i=0;i<5;i++)huGiam.add(M(new T.SphereGeometry(.032,8,8),nhua(i%2?'#f7f2dc':'#df3322',{roughness:.4}),[Math.cos(i*1.3)*.06,.09+i*.03,Math.sin(i*1.3)*.06]));
  huGiam.add(M(new T.CylinderGeometry(.165,.165,.06,22),inoxDam,[0,.36,0]));

  const roRau=nhom(banG);roRau.position.set(1.24,TY,-.66);
  roRau.add(M(new T.CylinderGeometry(.38,.27,.20,24),nhuaVang,[0,.10,0]));
  for(let i=0;i<28;i++){const a=i*2.39,rr=.04+.26*Math.sqrt(i/28);roRau.add(M(new T.SphereGeometry(.065,10,8),nhua(['#2d8a42','#48a850','#246e38','#65bd58'][i%4],{roughness:.5}),[Math.cos(a)*rr,.21+.07*rnd(i+3),Math.sin(a)*rr],[rnd(i)*.8,a,.5],[1.45,.28,.7]))}
  for(const[cx,cz,ry]of[[.14,.12,.4],[-.08,.18,1.2]])roRau.add(M(new T.SphereGeometry(.08,12,10,0,PI),nhua('#5cb538',{roughness:.38}),[cx,.25,cz],[.35,ry,0]));
  for(const[cx,cz,ry]of[[-.18,-.06,.7],[-.12,-.16,1.9]])roRau.add(M(new T.ConeGeometry(.024,.15,10),nhua('#df2b20',{roughness:.32}),[cx,.25,cz],[PI/2,ry,.2]));

  const hopGiay=nhom(banG);hopGiay.position.set(1.30,TY,.76);hopGiay.rotation.y=-.18;
  hopGiay.add(H(.44,.22,.28,nhuaNgoc,[0,.11,0],{R:.05}));
  hopGiay.add(M(new T.PlaneGeometry(.16,.14),nhua('#fffdf6',{roughness:.9,side:T.DoubleSide}),[0,.26,0],[.2,.3,.15]));

  // Ghế nhựa thấp Sài Gòn
  const ghe=(x,z,mt,rot=0,k=1)=>{
    const o=nhom(g);o.position.set(x,0,z);o.rotation.y=rot;o.scale.setScalar(k);
    o.add(H(1.18,.13,1.18,mt,[0,1.08,0],{R:.22,r:.05}));o.add(H(1.06,.10,1.06,mt,[0,.98,0],{R:.16,r:.03}));
    for(const a of[-1,1])for(const e of[-1,1])o.add(H(.17,1.12,.17,mt,[a*.46,.54,e*.46],{rot:[e*.085,0,-a*.085],R:.045}));
    for(const a of[-1,1]){o.add(H(.94,.11,.09,mt,[0,.44,a*.51],{R:.02}));o.add(H(.09,.11,.94,mt,[a*.51,.44,0],{R:.02}))}
    return o;
  };
  W.ghe=[ghe(-2.55,3.85,nhuaNgoc,.22,1.04),ghe(2.55,3.65,nhuaDo,-.35,1.04),ghe(.15,6.15,nhuaVang,.12,1.02),ghe(-4.7,-6.8,nhuaDo,.4,.96),ghe(-2.5,-7.6,nhuaNgoc,-.2,.96)];
  {
    const bp=nhom(g);bp.position.set(-3.6,0,-7.2);
    bp.add(H(2.2,.09,1.6,inox,[0,1.62,0],{R:.14}));
    for(const sx of[-1,1])for(const sz of[-1,1])bp.add(M(new T.CylinderGeometry(.05,.05,1.6,12),inoxDam,[sx*.9,.8,sz*.62]));
    for(const[bx,bz]of[[-.45,.1],[.48,-.12]])bp.add(M(new T.CylinderGeometry(.32,.18,.24,20),suTrang,[bx,1.78,bz]));
    bp.add(M(new T.CylinderGeometry(.14,.11,.36,16),kinh({opacity:.35,color:'#d8f6ff'}),[.05,1.84,.38]));
    bp.add(M(new T.CylinderGeometry(.12,.10,.26,16),nhua('#c98624',{roughness:.12}),[.05,1.79,.38]));
  }

  // Xe tủ phở kính & nồi nước lèo bốc khói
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
    x.fillStyle='#c42a22';x.font='900 132px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('PHỞ BÒ',w/2,h*.38);
    x.fillStyle='#195e4d';x.font='800 66px sans-serif';x.fillText('GIA TRUYỀN · TÁI NẠM',w/2,h*.68);
    x.fillStyle='#d48e22';x.font='700 44px sans-serif';x.fillText('★ SÁNG SỚM SÀI GÒN ★',w/2,h*.84);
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

  // Hơi nước bốc khói
  W.hoi=[];
  const taoKhoi=(cx,cy,cz,n,r,cao,op)=>{
    for(let i=0;i<n;i++){
      const o=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:TAN(),color:'#fffbf0',transparent:true,opacity:op,depthWrite:false,fog:true}));
      o.goc=[cx,cy,cz];o.k=i/n;o.r=r;o.cao=cao;o.op=op;o.p=i*2.17;g.add(o);W.hoi.push(o);
    }
  };
  taoKhoi(NX,2.40,NZ,16,.85,3.8,.48);
  taoKhoi(TX,TY+.86,TZ,10,.52,2.1,.34);

  // Dãy nhà phố Sài Gòn bên trái (tông ấm kem-vàng-đất nung, không ngả xanh)
  const MAU_NHA=['#f4dc9e','#f6e6c4','#edd09a','#eab992','#f2e2ba','#efd390'];
  for(let i=0;i<6;i++){
    const z=3.5-i*7.2,h=11.5+4.2*rnd(i*3+5),x=-7.4-.35*rnd(i+2);
    const mt=vuaPho(MAU_NHA[i%MAU_NHA.length]);
    g.add(H(3.2,h,7.0,mt,[x-1.1,h/2,z],{k:.12,R:.1,toi:.22}));
    const mx=x+.52;
    g.add(H(.48,.34,7.2,mt,[mx,h+.04,z]));g.add(H(.44,.24,7.1,mt,[mx,4.85,z]));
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
      const maiMat=vai('#fff7e2',{...vm,in:{lap:1,ve:(x_,w)=>{x_.fillStyle=i%2?'#c9493b':'#1e7d67';for(let k=0;k<4;k++)x_.fillRect(k*w/4,0,w/8,w)}}});
      g.add(H(2.7,.10,6.2,maiMat,[mx+1.25,4.85,z],{rot:[0,0,-.30],k:.22}));
      g.add(H(.09,.42,6.2,maiMat,[mx+2.54,4.28,z],{R:.02}));
    }
    for(let t=0;t<(h>13?2:1);t++)for(const ez of[-1.6,1.6]){
      const y=7.2+t*4.1;
      g.add(M(new T.PlaneGeometry(1.15,1.95),nhua('#2c3a3e',{roughness:.7}),[mx+.03,y,z+ez],[0,PI/2,0]));
      for(const q of[-1,1])g.add(H(.10,2.05,.62,goCua,[mx+.22,y,z+ez+q*.92],{rot:[0,-q*.32,0]}));
      g.add(H(.38,.18,1.75,goNau,[mx+.14,y-1.1,z+ez]));
      if(rnd(i+t+ez)>.35)for(let k=0;k<5;k++)g.add(M(new T.SphereGeometry(.20+.07*rnd(k+i),10,8),nhua(['#3d8c4b','#5aa858','#e8a938'][k%3],{roughness:.8}),[mx+.34,y-.86+.1*rnd(k),z+ez-.55+k*.28]));
    }
  }

  // Bảng hiệu 3D PHỞ BÒ / TÁI NẠM
  {
    const b=nhom(g);b.position.set(-4.35,7.2,-1.8);b.rotation.y=.35;
    b.add(H(3.9,1.85,.30,son('#fdf1cc',{...vm,troc:0}),[0,0,0],{R:.12}));
    b.add(H(4.1,2.05,.22,son('#1c5e4d',{...vm,troc:0}),[0,0,-.06],{R:.14}));
    const c=chuKhoi(font,['PHỞ BÒ'],{rong:3.2,cao:1.05,day:.12,mau:'#d62820',canh:'#8c1a14'});
    for(const q of c.chu)q.position.set(q.goc[0],q.goc[1],0);c.position.set(0,.02,.18);b.add(c);
    const l=chuKhoi(font,['TÁI NẠM'],{rong:2.4,cao:.42,day:.08,mau:'#1a5e4e',canh:'#113d32'});
    for(const q of l.chu)q.position.set(...q.goc);l.position.set(0,-.58,.18);b.add(l);
    for(const e of[-1.3,1.3])b.add(H(.09,1.6,.09,inoxDam,[e,1.55,0]));
  }

  W.denTre=[];
  {
    const dayMat=nhua('#222428',{roughness:.7}),P=[];
    for(let i=0;i<=16;i++){const k=i/16;P.push(V(-4.35,4.18-.22*Math.sin(k*PI),5.2-k*14))}
    g.add(bong(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),32,.025,6),dayMat)));
    for(let i=1;i<7;i++){
      const p=P[Math.round(i*16/7)],o=nhom(g);o.position.copy(p);
      o.add(M(new T.CylinderGeometry(.045,.055,.12,12),inoxDam,[0,-.08,0]));
      o.add(M(new T.SphereGeometry(.12,14,12),phat('#ffe49c',2.2),[0,-.22,0]));
      tan(o,[0,-.22,0],1.65,'#ffd478',.28);o.k=i;W.denTre.push(o);
    }
  }

  // Sửa (2): Cây me vỉa hè dùng 480 lá nhỏ rời gom thành cụm lá me (InstancedMesh), bỏ hẳn khối cầu
  {
    const cay=nhom(g);cay.position.set(5.45,0,-3.2);
    cay.add(H(2.2,.32,2.2,vuaPho('#c98664'),[0,.16,0],{R:.06}));
    cay.add(M(new T.BoxGeometry(1.75,.28,1.75),nhua('#524030',{roughness:.95}),[0,.18,0]));
    const thanMat=go('#6b503b',{...vm});
    cay.add(M(new T.CylinderGeometry(.36,.52,5.8,20),thanMat,[0,2.9,0],[0,0,.05]));
    const canh=(pts,r)=>{cay.add(bong(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>V(...p))),16,r,10),thanMat)))};
    canh([[0,4.8,0],[-.8,6.2,.2],[-2.3,7.3,.5],[-3.3,7.7,.8]],.18);
    canh([[0,5.0,0],[.7,6.3,-.3],[1.8,7.4,-.6]],.16);
    canh([[0,5.2,0],[-.2,6.6,-1.1],[-.8,7.7,-2.2]],.14);
    canh([[-.8,6.2,.2],[-1.7,6.9,-1.0],[-2.5,7.4,-1.8]],.10);
    // Hình 1 chiếc lá me nhỏ thuôn nhọn hai đầu
    const shLa=new T.Shape;
    shLa.moveTo(0,-.5);shLa.quadraticCurveTo(.32,0,0,.5);shLa.quadraticCurveTo(-.32,0,0,-.5);
    const gLa=new T.ShapeGeometry(shLa,4);gLa.rotateX(-PI/2);
    const mLa=new T.MeshStandardMaterial({color:'#fff',roughness:.68,side:T.DoubleSide});
    const laMau=['#4b9e36','#65b842','#88cf50','#38822e','#a2db5c'];
    const dsLa=[];
    // 42 cụm cành nhỏ, mỗi cụm ~12 lá nhỏ rời xòe tự nhiên
    for(let c=0;c<42;c++){
      const ca=c*2.399,cr=.4+2.9*Math.sqrt(c/42);
      const cx=Math.cos(ca)*cr-1.0,cz=Math.sin(ca)*cr+.15,cy=6.9+1.9*Math.sin((1-cr/3.7)*PI/2)+rnd(c*3)*.9;
      for(let k=0;k<12;k++){
        const a=k/12*V2+rnd(c+k)*.6,r=.18+.65*rnd(c*11+k);
        const sz=.38+.36*rnd(c*7+k*3);
        dsLa.push({
          p:[cx+Math.cos(a)*r,cy+(rnd(c+k*5)-.45)*.55,cz+Math.sin(a)*r],
          r:[(rnd(k+c)-.5)*.9,a+(rnd(c*2+k)-.5)*.6,(rnd(k*3+c)-.5)*.8],
          s:[sz,1,sz*1.35],
          c:laMau[(c+k)%5]
        });
      }
    }
    gop(cay,gLa,mLa,dsLa);
  }

  // Cột điện, dây điện, nhà bên kia đường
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
  for(let i=0;i<5;i++){
    const z=2-i*8.5,h=11+5*rnd(i*7+2),mt=vuaPho(MAU_NHA[(i+2)%MAU_NHA.length]);
    g.add(H(3.5,h,7.8,mt,[17.2,h/2-.18,z],{k:.12,R:.1,toi:.18}));
    for(let t=0;t<2;t++)for(const ez of[-1.8,1.8]){
      g.add(M(new T.PlaneGeometry(1.1,1.8),nhua('#384d52',{roughness:.6}),[15.42,4.5+t*4.0,z+ez],[0,-PI/2,0]));
      for(const q of[-1,1])g.add(H(.08,1.85,.45,goCua,[15.32,4.5+t*4.0,z+ez+q*.75],{rot:[0,q*.25,0]}));
    }
  }

  // Đường chân trời Sài Gòn ấm nắng sáng (bỏ xanh úa -> kem vàng mơ + lam nhạt)
  for(let l=0;l<3;l++){
    const t=tranh(2048,1024,(x,w,h)=>{
      const nen_=['#bfa99f','#d9c2ae','#f0dfc4'][l],cs=['#fff4cf','#fff8df','#fffbef'][l];
      let X=-20,k=l*50+11;
      while(X<w){
        const bw=85+115*rnd(k+1),bh=h*([.16,.28,.38][l]+[.18,.22,.26][l]*rnd(k+2)),y=h-bh;
        x.fillStyle=nen_;x.fillRect(X,y,bw,bh);
        if(rnd(k+3)>.48){x.fillRect(X+bw*.22,y-28,bw*.34,30);x.fillRect(X+bw*.62,y-22,22,24)}
        if(rnd(k+4)>.45){x.fillRect(X+bw*.76,y-64,4,66);x.fillRect(X+bw*.76-12,y-52,28,3)}
        if(rnd(k+5)>.62){x.beginPath();x.moveTo(X-4,y+2);x.lineTo(X+bw/2,y-36);x.lineTo(X+bw+4,y+2);x.fill()}
        x.fillStyle=cs;
        for(let a=y+22;a<h-22;a+=34)for(let b=X+14;b<X+bw-18;b+=26)if(rnd(a*3+b*7+l)>.55){x.globalAlpha=.42+.35*rnd(a+b);x.fillRect(b,a,13,18)}
        x.globalAlpha=1;X+=bw+6;k+=7;
      }
    });
    const o=new T.Mesh(new T.PlaneGeometry(78+l*16,38+l*8),new T.MeshBasicMaterial({map:t,transparent:true,fog:false,toneMapped:false}));
    o.position.set((l-1)*4,14+l*3.0,-52-l*9);o.renderOrder=-5-l;g.add(o);
  }
  {
    const sun=new T.Mesh(new T.CircleGeometry(5.5,48),new T.MeshBasicMaterial({color:C('#fff8dc').multiplyScalar(1.65),fog:false,toneMapped:false}));
    sun.position.set(14,22,-78);sun.renderOrder=-8.5;g.add(sun);
    tan(g,[14,22,-77],68,'#ffdf8e',.65);
  }
  for(const[rx,ry,rz,s]of[[2.4,6.4,-1.5,1],[.4,5.6,1.8,.85]]){
    const tia=new T.Mesh(new T.PlaneGeometry(2.6*s,15*s),new T.MeshBasicMaterial({map:TAN(),color:C('#ffeaad').multiplyScalar(.24),transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));
    tia.position.set(rx,ry,rz);tia.rotation.set(0,-.25,-.52);g.add(tia);
  }

  W.dat=(b)=>{
    for(const o of W.hoi){
      const u=(o.k+b*.11)%1;
      o.position.set(o.goc[0]+Math.sin(b*1.6+o.p)*(.14+u*.34),o.goc[1]+u*o.cao,o.goc[2]+Math.cos(b*1.3+o.p)*(.12+u*.24));
      o.scale.setScalar(o.r*(.55+u*1.85));o.material.opacity=Math.sin(u*PI)*o.op;
    }
    for(const o of W.denTre)o.rotation.z=.04*Math.sin(b*PI/3+o.k);
    W.vien.scale.setScalar(.96+.03*Math.sin(b*PI));
  };
  return W;
}

// ================= 2. BIỂN PHỞ (LÒNG TÔ PHỞ TO NHƯ BIỂN, NƯỚC LÈO VÀNG TRONG) =================
// Nước lèo vàng nhạt trong suốt, thấy đáy tô sứ trắng; bánh phở trắng ngà hai mặt; ngoài miệng tô là quán phở buổi sáng.
export function taoBienPho(m){
  const g=nhom(m.sc),W={g};
  const v=vom([[-.25,'#e8d5ae'],[0,'#ffd58a'],[.14,'#ffedc6'],[.32,'#e4f2fd'],[.62,'#91c8ee'],[1,'#4388cc']],{nang:[.45,.52,-.72],mn:'#fff9e0'});
  g.add(v);
  const env=lopVo(m.R,v,s=>{
    const ts=(p,w,h,c,k)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),phat(c,k));o.position.set(...p);o.lookAt(0,0,0);s.add(o)};
    ts([18,18,-14],20,20,'#fff8e8',3.2);
    ts([-20,12,16],18,18,'#f4f6ff',1.8);
    ts([0,28,0],26,26,'#fffaf0',1.8);
  });
  W.den={
    nang:'#fff0cf',kn:2.35,
    troi:'#f2f6ff',kt:1.05,
    vien:'#ffe6b0',kv:1.25,pv:[-9,9,-12],
    hem:['#fffaf0','#e8dcc0'],kh:.72,
    env,ke:.62,bong:18,
    suong:new T.Fog('#f6f0df',85,210)
  };
  W.ct={nang:{huong:[11,14,10],mem:.055,dich:[0,2.5,0]},vom:{rong:.85,dich:[0,2.5,0]}};

  // --- QUÁN PHỞ VÀ TRỜI SÁNG BÊN NGOÀI MIỆNG TÔ ---
  {
    const t=tranh(4096,1024,(x,w,h)=>{
      x.clearRect(0,0,w,h);
      x.fillStyle='#8a6540';x.fillRect(0,630,w,h-630);
      x.save();x.translate(0,155);x.scale(1,.485);
      // dãy nhà phố xa
      let X=0,k=0;
      while(X<w){
        const bw=150+110*rnd(k*3+1),bh=260+150*rnd(k*7+2),y=h-bh;
        x.fillStyle=['#d9cbb4','#e4d2b2','#d2c8b8','#e6d8c0'][k%4];x.fillRect(X,y,bw-8,bh);
        x.fillStyle='rgba(92,112,112,.45)';
        for(let yy=y+30;yy<h-20;yy+=72)for(let xx=X+22;xx<X+bw-35;xx+=52)x.fillRect(xx,yy,25,43);
        X+=bw;k++;
      }
      // mặt quán phở gần hơn
      for(let i=0;i<8;i++){
        const cx=i*w/8+256,top=i%2?590:535;
        x.fillStyle=['#efd9a8','#ead0a0','#f1e2bf','#e8c29e'][i%4];
        x.fillRect(cx-250,top-110,500,h-top+110);
        x.fillStyle='#fff0cc';x.fillRect(cx-256,top-126,512,22);
        // cửa sổ lá sách
        for(const e of[-145,145]){
          x.fillStyle='#315d50';x.fillRect(cx+e-40,top-88,80,100);
          x.fillStyle='#527e69';for(let j=0;j<6;j++)x.fillRect(cx+e-36,top-82+j*16,72,5);
        }
        // bảng hiệu
        if(true){
          x.fillStyle='#1c5e4d';x.fillRect(cx-190,top+18,380,120);
          x.fillStyle='#fdf1cc';x.fillRect(cx-178,top+29,356,98);
          x.fillStyle='#c83228';x.font='900 64px Dela, sans-serif';x.textAlign='center';x.textBaseline='middle';
          x.fillText(i%2==0?'PHỞ BÒ':'PHỞ SÁNG',cx,top+80);
        }
        // mái hiên sọc
        const ay=top+160;
        for(let j=0;j<10;j++){x.fillStyle=j%2?'#fff5df':(i%3==0?'#bd493b':'#237d68');x.fillRect(cx-250+j*50,ay,51,78);x.beginPath();x.arc(cx-225+j*50,ay+78,25,0,PI);x.fill()}
        x.fillStyle='#8a6540';x.fillRect(cx-230,ay+102,460,h-ay);
        x.fillStyle='#d6a86c';x.fillRect(cx-205,ay+115,410,Math.max(20,h-ay-115));
        x.fillStyle='#d9dde0';x.fillRect(cx-150,h-150,125,150);
        x.fillStyle='#eef0ee';x.beginPath();x.ellipse(cx-87,h-150,64,18,0,0,V2);x.fill();
      }
      // dây điện và bóng đèn ngang
      for(let q=0;q<3;q++){
        x.strokeStyle='#4b443c';x.lineWidth=4;x.beginPath();
        for(let xx=0;xx<=w;xx+=16){const yy=250+q*33+65*Math.sin((xx/w)*PI*4)**2;if(xx==0)x.moveTo(xx,yy);else x.lineTo(xx,yy)}
        x.stroke();
      }
      for(let xx=64;xx<w;xx+=128){const yy=250+66+65*Math.sin((xx/w)*PI*4)**2;x.strokeStyle='#4b443c';x.lineWidth=3;x.beginPath();x.moveTo(xx,yy);x.lineTo(xx,yy+24);x.stroke();x.fillStyle='#ffe49a';x.beginPath();x.arc(xx,yy+34,11,0,V2);x.fill()}
      x.restore();
    });
    t.wrapS=T.RepeatWrapping;t.repeat.x=3;
    const bg=new T.CylinderGeometry(86,86,44,96,1,true),bu=bg.attributes.uv;for(let i=0;i<bu.count;i++)bu.setX(i,1-bu.getX(i));
    const o=new T.Mesh(bg,new T.MeshBasicMaterial({map:t,transparent:true,side:T.BackSide,depthWrite:false,fog:false}));
    o.position.y=7;o.renderOrder=-4;g.add(o);
    // mặt bàn inox ngoài tô, thấp hơn miệng tô
    const ban=kimLoai('#dce3e5',{side:T.DoubleSide,roughness:.7});
    const mt=new T.Mesh(new T.RingGeometry(25,85,96),ban);mt.rotation.x=-PI/2;mt.position.y=-5;g.add(mt);
  }

  // --- TÔ SỨ TRẮNG: đáy nông dần về bờ, thành cong và miệng tô cuộn tròn ---
  const suTex=tam('su_bien_pho',512,512,(u,w)=>{
    const a=may4(u,w,5,5,31,3),s=nhieu(u*130,w*130,130,130,12);
    const k=.98+.025*(a-.5)-.035*(s>.97?1:0);
    return [[k,k*.995,k*.965],.12*a+.08*s,.16+.10*a];
  },.3);
  const suBien=new T.MeshStandardMaterial({map:suTex.map,normalMap:suTex.normalMap,roughnessMap:suTex.roughnessMap,color:'#fffdf6',roughness:.30,envMapIntensity:.65,side:T.FrontSide});
  const RN=29;
  // cao độ đáy theo bán kính
  const dayY=r=>-1.35+1.35*Math.pow(Math.min(1,r/RN),3.2);
  {
    const prof=[new T.Vector2(0,dayY(0))];
    for(let i=1;i<=40;i++){const r=RN*i/40;prof.push(new T.Vector2(r,dayY(r)))}
    for(let i=1;i<=24;i++){const u=i/24;prof.push(new T.Vector2(RN+5.2*(1-Math.pow(1-u,1.65)),4.15*Math.pow(u,1.08)))}
    prof.push(new T.Vector2(34.55,4.35),new T.Vector2(35.1,4.25),new T.Vector2(35.35,3.85),new T.Vector2(35.1,3.45),new T.Vector2(30.2,-1),new T.Vector2(18,-5));
    const geo=new T.LatheGeometry(prof,128);
    const p=geo.attributes.position,uv=geo.attributes.uv;
    for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/12,p.getZ(i)/12+p.getY(i)/12);
    geo.computeVertexNormals();
    // đảo chiều tam giác nếu cần để mặt trước hướng vào lòng tô
    {let sy=0;const nn=geo.attributes.normal;for(let i=0;i<p.count;i++)if(Math.hypot(p.getX(i),p.getZ(i))<20)sy+=nn.getY(i);
    if(sy<0&&geo.index){const ix=geo.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i+1];ix[i+1]=ix[i+2];ix[i+2]=t}geo.index.needsUpdate=true;geo.computeVertexNormals()}}
    const to=M(geo,suBien);to.castShadow=false;g.add(to);
    const suTron=su('#fffdf5',{roughness:.18,envMapIntensity:1.2});
    g.add(M(new T.TorusGeometry(34.75,.48,20,160),suTron,[0,4.07,0],[PI/2,0,0]));

    // hai chỉ lam chạy sát dưới viền trong của miệng tô
    const lam=su('#245a9c',{side:T.DoubleSide,roughness:.25});
    for(const[u0,u1]of[[.80,.825],[.88,.895]]){
      const ps=[];for(let j=0;j<=3;j++){const u=mix(u0,u1,j/3);ps.push(new T.Vector2(RN+5.2*(1-Math.pow(1-u,1.65))-.025,4.15*Math.pow(u,1.08)))}
      const o=M(new T.LatheGeometry(ps,128),lam);o.castShadow=false;g.add(o);
    }
    // hoa lam dưới đáy tô, vòng gần bờ
    const hoa=tranh(2048,2048,(x,w,h)=>{
      const cx=w/2,cy=h/2,sc=w/(2*RN);
      x.clearRect(0,0,w,h);
      x.strokeStyle='rgba(36,88,152,.78)';x.lineWidth=9;
      for(const r of[25.2,27.5,14]){x.beginPath();x.arc(cx,cy,r*sc,0,V2);x.stroke()}
      for(let i=0;i<36;i++){
        const a=i/36*V2,r=26.35*sc;
        x.save();x.translate(cx+Math.cos(a)*r,cy+Math.sin(a)*r);x.rotate(a);
        x.fillStyle='rgba(36,88,152,.75)';x.beginPath();x.ellipse(0,0,22,40,0,0,V2);x.fill();x.restore();
      }
      for(let i=0;i<10;i++){
        const a=i/10*V2+.2,r=17.8*sc;
        x.save();x.translate(cx+Math.cos(a)*r,cy+Math.sin(a)*r);
        x.strokeStyle='rgba(36,88,152,.68)';x.lineWidth=8;
        for(let k=0;k<5;k++){x.rotate(V2/5);x.beginPath();x.ellipse(0,-42,23,42,0,0,V2);x.stroke()}
        x.restore();
      }
    });
    const hg=new T.RingGeometry(0.01,RN-.02,128,48),hp=hg.attributes.position,hu=hg.attributes.uv;
    for(let i=0;i<hp.count;i++){const x=hp.getX(i),y=hp.getY(i);hp.setXYZ(i,x,dayY(Math.hypot(x,y))+.012,-y);hu.setXY(i,x/(2*RN)+.5,y/(2*RN)+.5)}
    hg.computeVertexNormals();
    const ho=new T.Mesh(hg,new T.MeshStandardMaterial({map:hoa,transparent:true,depthWrite:false,roughness:.25,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2}));
    ho.renderOrder=0;g.add(ho);
  }

  // nước lèo vàng nhạt trong: giữa hơi đậm nhẹ, sát bờ gần như trong suốt
  const nuocTex=tam('nuoc_pho',512,512,(u,w)=>{
    const a=may4(u,w,6,6,19,4),b=nhieu(u*28,w*28,28,28,7);
    const k=.96+.04*(a-.5)+.03*(b-.5);
    return [[k,k*.97,k*.84],.65*a+.35*b,.08+.06*a];
  },.45);
  const moNuoc=(()=>{
    const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');
    const gr=x.createRadialGradient(256,256,0,256,256,256);
    gr.addColorStop(0,'rgb(145,145,145)');gr.addColorStop(.55,'rgb(120,120,120)');gr.addColorStop(.82,'rgb(65,65,65)');gr.addColorStop(1,'rgb(18,18,18)');
    x.fillStyle=gr;x.fillRect(0,0,512,512);
    const t=new T.CanvasTexture(c);return t;
  })();
  const matNuoc=new T.MeshStandardMaterial({
    normalMap:nuocTex.normalMap.clone(),color:'#f1d16b',alphaMap:moNuoc,transparent:true,opacity:.95,
    depthWrite:false,roughness:.12,metalness:0,envMapIntensity:.85
  });
  matNuoc.normalMap.repeat.set(8,8);matNuoc.normalMap.needsUpdate=true;matNuoc.normalScale.set(.45,.45);
  const matBien=new T.Mesh(new T.CircleGeometry(RN+.03,128),matNuoc);
  matBien.rotation.x=-PI/2;matBien.position.y=0;matBien.receiveShadow=true;matBien.renderOrder=2;g.add(matBien);

  // --- LÁ HÚNG QUẾ LÀM BÈ (1 bè chính ở tâm 0,0,0 cho Bé Dê đứng + 5 bè trôi quanh) ---
  const laHungTex=tam('la_hung',512,512,(u,w)=>{
    const x=(u-.5)*2,y=w,ganGiua=Math.exp(-Math.abs(x)*26);
    const ganPhu=Math.pow(Math.abs(Math.sin((y*7-Math.abs(x)*3.2)*PI)),14)*.55;
    const b=nhieu(u*50,w*50,50,50,5),a=may4(u,w,5,5,11);
    const k=.76+.22*ganGiua+.14*ganPhu+.10*(a-.5)+.06*(b-.5);
    return [[k*.68,k*1.06,k*.58],.8*ganGiua+.45*ganPhu+.2*b,.42+.18*(1-ganGiua)];
  },.7);
  const matLaHung=new T.MeshStandardMaterial({map:laHungTex.map,normalMap:laHungTex.normalMap,roughnessMap:laHungTex.roughnessMap,color:'#2f9642',roughness:1,side:T.DoubleSide,envMapIntensity:1.1});

  const taoBeLa=(w,l)=>{
    const geo=new T.PlaneGeometry(w,l,24,24),p=geo.attributes.position;
    for(let i=0;i<p.count;i++){
      const ux=p.getX(i)/(w/2),uy=p.getY(i)/(l/2);
      const rong=Math.pow(Math.max(0,1-uy*uy),.58)*(1-.14*uy);
      const x=ux*w/2*rong,z=-uy*l/2;
      const cong=Math.pow(Math.abs(ux),2.2)*.26+Math.pow(Math.abs(uy),3)*.18;
      const mid=.045*Math.exp(-Math.abs(ux)*10);
      p.setXYZ(i,x,cong-mid,z);
    }
    geo.computeVertexNormals();
    const o=nhom();
    o.add(M(geo,matLaHung,[0,.05,0]));
    o.add(M(new T.CylinderGeometry(.06,.09,l*.22,10),nhua('#267835',{roughness:.55}),[0,.12,l*.54],[PI/2-.2,0,0]));
    return o;
  };
  W.be=[];
  [[0,0,0,4.6,6.4,0],[-14.5,0,5.5,3.0,4.3,.55],[11.2,0,0,3.0,4.3,-.7],[-9.5,0,8.5,2.8,4.0,1.1],[4.8,0,11.2,2.8,4.0,-1.25],[1.0,0,14.5,3.3,4.6,.3]].forEach(([x,y,z,w,l,ry],idx)=>{
    const b_=taoBeLa(w,l);b_.position.set(x,y,z);b_.rotation.y=ry;b_.gocY=y;b_.k=idx*1.3;
    g.add(b_);W.be.push(b_);
  });

  // --- SỢI BÁNH PHỞ TRẮNG NGÀ CẢ HAI MẶT, HƠI TRONG; VÀI BÓ QUẤN VÀO NHAU ---
  const phoTex=tam('banh_pho',512,512,(u,w)=>{
    const a=may4(u,w,4,10,9,4),b=nhieu(u*20,w*120,20,120,3);
    const k=.97+.03*(a-.5)+.02*(b-.5);
    return [[k,k*.99,k*.94],.22*a+.14*b,.22+.10*a];
  },.35);
  const matPho=new T.MeshStandardMaterial({
    map:phoTex.map,normalMap:phoTex.normalMap,color:'#fffdf3',emissive:'#fff9e8',emissiveIntensity:.36,
    vertexColors:true,roughness:.32,envMapIntensity:1.0,side:T.DoubleSide,transparent:true,opacity:.87,depthWrite:true
  });
  const taoCauTruotPho=(curve,w=1.9,h=.22,seg=72,nghieng=0)=>{
    const prof=[[-w/2,0],[-w/2+h*.35,h*.35],[-w/2+h,h/2],[w/2-h,h/2],[w/2-h*.35,h*.35],[w/2,0],[w/2-h*.35,-h*.35],[w/2-h,-h/2],[-w/2+h,-h/2],[-w/2+h*.35,-h*.35]];
    const M_=prof.length,P=[],U=[],I=[],COL=[];
    const up=V(0,1,0),t_=V(0,0,0),s_=V(0,0,0),n_=V(0,0,0);
    const tilt=nghieng;
    for(let i=0;i<=seg;i++){
      const u=i/seg,c=curve.getPoint(u);
      curve.getTangent(u,t_).normalize();
      s_.crossVectors(t_,up);if(s_.lengthSq()<.001)s_.set(1,0,0);else s_.normalize();
      n_.crossVectors(s_,t_).normalize();
      if(nghieng){
        // giữ cùng chiều nghiêng trên toàn sợi để không bị gãy hoặc xoắn đột ngột
        const ang=tilt;
        const ss=s_.clone().multiplyScalar(Math.cos(ang)).addScaledVector(n_,Math.sin(ang));
        n_.multiplyScalar(Math.cos(ang)).addScaledVector(s_,-Math.sin(ang));s_.copy(ss);
      }
      for(let j=0;j<=M_;j++){
        const[px,py]=prof[j%M_];
        P.push(c.x+s_.x*px+n_.x*py,c.y+s_.y*px+n_.y*py,c.z+s_.z*px+n_.z*py);
        U.push(j/M_,u*6);
        const e=Math.pow(Math.abs(px)/(w/2),3);
        COL.push(1-.10*e,1-.13*e,1-.22*e);
        if(i<seg&&j<M_){const a=i*(M_+1)+j,b=a+M_+1;I.push(a,a+1,b,a+1,b+1,b)}
      }
    }
    const geo=new T.BufferGeometry;
    geo.setAttribute('position',new T.Float32BufferAttribute(P,3));
    geo.setAttribute('uv',new T.Float32BufferAttribute(U,2));
    geo.setAttribute('color',new T.Float32BufferAttribute(COL,3));
    geo.setIndex(I);geo.computeVertexNormals();
    const o=M(geo,matPho);o.renderOrder=1;return o;
  };
  W.pho=[];
  // Bó sợi phở: các sợi rộng quấn quanh nhau, giữ khe giữa các sợi
  const taoBo=(pts,n=3,w=2.2,nghieng=.5)=>{
    const base=new T.CatmullRomCurve3(pts.map(p=>V(...p)));
    const khung=(u)=>{
      const c=base.getPoint(u),t=base.getTangent(u).normalize();
      const s=new T.Vector3().crossVectors(t,V(0,1,0));
      if(s.lengthSq()<.001)s.set(1,0,0);else s.normalize();
      const normal=new T.Vector3().crossVectors(s,t).normalize();
      return{c,s,normal};
    };
    const mid=khung(.5);
    const nhin=V(-mid.c.x*.45,0,28-mid.c.z*.35).normalize();
    const thu=mid.normal.clone().multiplyScalar(Math.cos(nghieng)).addScaledVector(mid.s,-Math.sin(nghieng));
    const tilt=nhin.dot(thu)<nhin.dot(mid.normal)?-nghieng:nghieng;
    const midAcross=mid.s.clone().multiplyScalar(Math.cos(tilt)).addScaledVector(mid.normal,Math.sin(tilt));
    const dau=midAcross.y<0?-1:1;
    for(let j=0;j<n;j++){
      if(n==1){const o=taoCauTruotPho(base,w,.24,100,tilt);g.add(o);W.pho.push(o);continue}
      const P=[];
      for(let i=0;i<=80;i++){
        const u=i/80,{c,s,normal}=khung(u);
        const across=s.clone().multiplyScalar(Math.cos(tilt)).addScaledVector(normal,Math.sin(tilt)).multiplyScalar(dau);
        const depth=normal.clone().multiplyScalar(Math.cos(tilt)).addScaledVector(s,-Math.sin(tilt));
        const ph=(u-.5)*PI*1.65+j/n*V2+PI/2;
        // các sợi quấn theo đường xoắn quanh tâm bó, không cắt qua nhau
        c.addScaledVector(across,Math.cos(ph)*w*1.12);
        c.addScaledVector(depth,Math.sin(ph)*1.65);
        P.push(c);
      }
      const o=taoCauTruotPho(new T.CatmullRomCurve3(P),w,.24,120,tilt);g.add(o);W.pho.push(o);
    }
  };
  // bó chính nâng cao, uốn chéo phía sau Bé Dê
  taoBo([[-19,-2,-9],[-12,.2,-11],[-7,5.4,-14],[-2,8.1,-17],[3,8.5,-18],[8,5.7,-17],[13,.4,-15],[17,-2,-13]],3,2.25,.48);
  // bó bên trái phía sau, thấy rõ từ góc bên phải
  taoBo([[-20,-2,8],[-21,.3,4],[-21.5,4.8,-1],[-21,6.3,-6],[-21,4.6,-10],[-21,.2,-14],[-20,-2,-17]],3,2.15,.42);
  // bó bên phải
  taoBo([[16,-2,10],[19,.3,6],[20.5,4.3,1],[21,6.1,-4],[22,4.5,-8],[22,.3,-11],[21,-2,-14]],3,2.2,.5);
  // bó nổi lượn gần thành tô phía sau
  taoBo([[-9,-2,-23],[-5,.15,-24],[0,.25,-24.5],[5,.18,-23.8],[9,-2,-22]],2,2.35,.3);
  // bó bên trái gần rìa
  taoBo([[-16,-2,19],[-18,.2,16],[-17,2.0,13],[-14,-2,14]],1,2.4,.45);

  // sợi riêng phía trước, nổi thấp để không che nhân vật
  taoBo([[-2,-2,5.0],[-1.5,.08,6.0],[1.5,.12,7.0],[4.0,.10,6.4],[7.5,-2,5.8]],1,2.1,.15);
  taoBo([[3.5,-2,-11.5],[5.0,.08,-11.2],[7.0,.15,-12.0],[8.2,-2,-15.8]],1,2.25,.35);

  // vài sợi nằm chìm dưới nước lèo, nhìn xuyên qua mặt nước
  for(let i=0;i<14;i++){
    const a=i*2.399+.4,r=5+16*rnd(i+70),P=[];
    for(let j=0;j<=8;j++){
      const u=j/8-.5,ang=a+u*.65,rr=r+u*5+Math.sin(u*6+i)*1.1;
      P.push(V(Math.cos(ang)*rr,dayY(Math.min(rr,28))+.10,Math.sin(ang)*rr));
    }
    // chỉ giữ sợi nằm chìm hoàn toàn dưới mặt nước
    if(P.every(p=>p.y<-.25)){const o=taoCauTruotPho(new T.CatmullRomCurve3(P),.65,.07,40);o.castShadow=false;o.renderOrder=0;g.add(o)}
  }

  // --- BA LÁT THỊT BÒ LỚN VÀ HÀNH LÁ KHỔNG LỒ TRÔI ---
  const thitTex=tranh(1024,1024,(x,w,h)=>{
    x.fillStyle='#9c5746';x.fillRect(0,0,w,h);
    for(let i=0;i<650;i++){
      const px=rnd(i*3+1)*w,py=rnd(i*5+7)*h;
      x.strokeStyle=i%3?'rgba(111,53,42,.18)':'rgba(194,119,91,.22)';x.lineWidth=2+rnd(i)*5;
      x.beginPath();x.moveTo(px,py);x.lineTo(px+35,py-70);x.stroke();
    }
    x.fillStyle='rgba(177,103,86,.32)';x.beginPath();x.ellipse(510,520,330,250,-.3,0,V2);x.fill();
    // vân mỡ trắng kem chạy theo thớ thịt
    x.lineCap='round';
    for(let j=0;j<13;j++){
      x.strokeStyle=j%3?'rgba(239,204,166,.68)':'rgba(250,224,190,.85)';x.lineWidth=j%3?5:11;
      x.beginPath();let px=80+j*66,py=960;x.moveTo(px,py);
      for(let k=1;k<=10;k++){px+=18*Math.sin(k*.8+j)+25;py-=90;x.lineTo(px,py)}
      x.stroke();
    }
  });
  const viTriNoi=[]; // [x,z,bán kính] để tránh váng mỡ chồng lên đồ nổi
  const mThitBien=new T.MeshStandardMaterial({map:thitTex,color:'#ffffff',roughness:.43,side:T.DoubleSide,envMapIntensity:1.1});
  const mMoThit=caoSu('#e5c6a4',{roughness:.48,side:T.DoubleSide});
  for(const[x,z,rx,rz,ry,seed]of[[-1.0,-6.3,3.6,2.35,-.12,1],[-5.8,4.6,3.0,2.05,.48,2],[12.0,-7.0,3.8,2.55,-.6,3]]){
    const o=nhom(g);o.position.set(x,.12,z);o.rotation.y=ry;
    const N=18,K=64,P=[],U=[],I=[];
    const bien=a=>1+.10*Math.sin(a*3+seed)+.065*Math.sin(a*5+seed*2)+.035*Math.cos(a*7-seed);
    const diem=(r,a)=>{
      const e=bien(a),px=Math.cos(a)*rx*r*e,pz=Math.sin(a)*rz*r*e;
      const py=.12*Math.sin(px*1.1+seed)*r+1.15*Math.pow(Math.max(0,-Math.cos(a+.6)*r-.15),2)+.18*Math.pow(r,4);
      return[px,py,pz];
    };
    for(let side=0;side<2;side++)for(let i=0;i<=N;i++)for(let j=0;j<=K;j++){
      const r=i/N,a=j/K*V2,[px,py,pz]=diem(r,a);
      P.push(px,py+(side==0?.10:-.10),pz);U.push(.5+px/(rx*2.5),.5+pz/(rz*2.5));
    }
    const L=(N+1)*(K+1);
    for(let side=0;side<2;side++)for(let i=0;i<N;i++)for(let j=0;j<K;j++){
      const a=side*L+i*(K+1)+j,b=a+K+1;
      if(side==0)I.push(a,a+1,b,a+1,b+1,b);else I.push(a,b,a+1,a+1,b,b+1);
    }
    const geo=new T.BufferGeometry;geo.setAttribute('position',new T.Float32BufferAttribute(P,3));geo.setAttribute('uv',new T.Float32BufferAttribute(U,2));geo.setIndex(I);geo.computeVertexNormals();
    o.add(M(geo,mThitBien));
    const EP=[];for(let j=0;j<K;j++)EP.push(V(...diem(1,j/K*V2)));
    o.add(M(new T.TubeGeometry(new T.CatmullRomCurve3(EP,true),128,.12,8,true),mMoThit));
    o.gocY=.12;o.k=seed;g.add(o);W.be.push(o);
  }

  // hành lá cắt khúc: thân rỗng, đầu cắt thấy rõ vòng xanh và lòng trắng
    const taoHanh=(x,z,dai,r,ry,nghieng=0)=>{
    const o=nhom(g);o.position.set(x,r*.62,z);o.rotation.set(nghieng,ry,0);
    const prof=[];
    const inner=r*.70;
    prof.push(new T.Vector2(inner,-dai/2),new T.Vector2(r-.06,-dai/2),new T.Vector2(r,-dai/2+.07),new T.Vector2(r*.94,dai/2-.07),new T.Vector2(r*.94-.06,dai/2),new T.Vector2(inner*.94,dai/2),new T.Vector2(inner,-dai/2));
    const geo=new T.LatheGeometry(prof,40),p=geo.attributes.position,col=[];
    for(let i=0;i<p.count;i++){
      const y=p.getY(i),rr=Math.hypot(p.getX(i),p.getZ(i)),u=(y/dai+.5);
      const ngoai=new T.Color('#e9edc4').lerp(new T.Color('#3f9b38'),cl(.25+u*.95));
      if(Math.abs(Math.abs(y)-dai/2)<.002)ngoai.set(u>.3?'#c9e6a0':'#f5f3d8');
      else if(rr<r*.82)ngoai.set('#b5d88b');
      col.push(ngoai.r,ngoai.g,ngoai.b);
    }
    geo.setAttribute('color',new T.Float32BufferAttribute(col,3));
    // UV chỉ lấy sắc trung gian; màu đỉnh quyết định dải xanh
    const uv=geo.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,.40,uv.getY(i));
    const mesh=M(geo,hanhMat,[0,0,0],[0,0,-PI/2]);o.add(mesh);
    o.gocY=r*.62;o.k=x*.7+z;g.add(o);W.be.push(o);return o;
  };
  const hanhMat=new T.MeshStandardMaterial({vertexColors:true,roughness:.32,side:T.DoubleSide,envMapIntensity:1.1});
  taoHanh(6.3,-7.0,4.6,.92,-.38,.08);
  taoHanh(-10.0,-1.8,4.2,.80,1.25,-.06);
  taoHanh(-12.5,1.0,5.8,1.05,-1.2,.05);
  taoHanh(7.8,-17.0,5.2,1.0,.55,0);
  taoHanh(10.8,8.6,3.8,.80,-.8,.1);
  // khoanh hành ngắn dựng nghiêng, nhìn thẳng thấy lỗ rỗng
  taoHanh(-7.8,-9.8,1.25,1.05,-.65,0);
  taoHanh(-3.0,-16.8,1.3,1.15,-.4,0);

  viTriNoi.push([0,0,3.4],[-14.5,5.5,2.5],[11.2,0,2.5],[-9.5,8.5,2.3],[4.8,11.2,2.3],[1.0,14.5,2.6],[-1,-6.3,4],[-5.8,4.6,3.4],[12,-7,4.2],[6.3,-7.0,2.5],[-10.0,-1.8,2.5],[-12.5,1,3],[7.8,-17,2.8],[10.8,8.6,2],[-7.8,-9.8,1.4],[-3,-16.8,1.5]);

  // --- LÁT CHANH LÀM ĐẢO (ĐẶT RÕ TRONG TẦM MẮT CẢ 4 GÓC, NGHIÊNG NHẸ KHOE MÚI CHANH) ---
  const chanhTopTex=tranh(512,512,(x,w,h)=>{
    const cx=w/2,cy=h/2,R=w*.49;
    x.fillStyle='#267828';x.beginPath();x.arc(cx,cy,R,0,V2);x.fill();
    x.fillStyle='#f6f8e8';x.beginPath();x.arc(cx,cy,R*.90,0,V2);x.fill();
    for(let i=0;i<10;i++){
      const a0=i/10*V2+.045,a1=(i+1)/10*V2-.045;
      const gr=x.createRadialGradient(cx,cy,R*.08,cx,cy,R*.82);
      gr.addColorStop(0,'#ecfaaf');gr.addColorStop(.5,'#a8de4e');gr.addColorStop(1,'#62b32c');
      x.fillStyle=gr;x.beginPath();x.moveTo(cx,cy);x.arc(cx,cy,R*.84,a0,a1);x.closePath();x.fill();
      x.strokeStyle='rgba(255,255,220,0.4)';x.lineWidth=2;
      for(let k=1;k<=4;k++){x.beginPath();x.arc(cx,cy,R*.18*k,a0+.05,a1-.05);x.stroke()}
    }
    x.fillStyle='#f8f9ec';x.beginPath();x.arc(cx,cy,R*.10,0,V2);x.fill();
  });
  const mChanhTop=new T.MeshStandardMaterial({map:chanhTopTex,roughness:.16,envMapIntensity:1.8});
  const mChanhVo=caoSu('#2b7d2e',{roughness:.52});
  W.dao=[];
  for(const[x,z,r,h,rx,rz]of[[-6.3,-3.7,1.8,.62,.10,-.08],[6.7,-1.0,2.2,.64,.08,.08],[-4.6,10.0,1.9,.55,.10,.06],[15.0,-20.5,2.0,.64,.06,.06],[-8.5,-20.0,2.6,.82,.10,-.06],[-12.5,18.5,2.0,.65,.05,.05]]){
    const d=nhom(g);d.position.set(x,.20,z);d.rotation.set(rx,rnd(x+z)*V2,rz);
    d.add(M(new T.CylinderGeometry(r,r*.96,h,48,1,true),mChanhVo));
    d.add(M(new T.CircleGeometry(r,48),mChanhTop,[0,h/2,0],[-PI/2,0,0]));
    d.add(M(new T.TorusGeometry(r*.98,.06,10,48),mChanhVo,[0,h/2-.02,0],[PI/2,0,0]));
    d.gocY=.20;d.k=x*.3;W.dao.push(d);viTriNoi.push([x,z,r+.15]);
  }

  // Hoa hồi nổi gần bờ
  const mHoi=go('#5c2b16',{roughness:.55});
  for(const[hx,hz,s]of[[3.8, -10.0,1.0],[22.5,-3,1.1]]){
    const hh=nhom(g);hh.position.set(hx,.14,hz);hh.scale.setScalar(s);
    for(let k=0;k<8;k++){const a=k/8*V2;hh.add(M(new T.SphereGeometry(.42,10,8),mHoi,[Math.cos(a)*.55,.06,Math.sin(a)*.55],[0,-a,0],[1.45,.42,.52]))}
    hh.add(M(new T.CylinderGeometry(.32,.36,.28,12),mHoi,[0,.08,0]));
    viTriNoi.push([hx,hz,1.3]);
  }

  // --- VÁNG MỠ TRÒN LẤP LÁNH TRONG BÓNG ---
  const vangTex=tranh(256,256,(x,w,h)=>{
    const gr=x.createRadialGradient(128,128,10,128,128,124);
    gr.addColorStop(0,'rgba(255,246,195,0.28)');
    gr.addColorStop(.72,'rgba(255,236,150,0.45)');
    gr.addColorStop(.88,'rgba(255,252,225,0.92)');
    gr.addColorStop(1,'rgba(255,240,170,0)');
    x.fillStyle=gr;x.fillRect(0,0,w,h);
    // Điểm lóe sáng bóng trên váng mỡ
    x.fillStyle='rgba(255,255,245,0.95)';
    x.beginPath();x.ellipse(88,82,22,10,-PI/4,0,V2);x.fill();
  });
  const mVang=new T.MeshBasicMaterial({map:vangTex,transparent:true,depthWrite:false,blending:T.NormalBlending});
  const gVang=new T.PlaneGeometry(2,2);gVang.rotateX(-PI/2);
  const dsVang=[];
  for(let i=0;i<110;i++){
    const a=i*2.39996,rr=2.5+Math.pow(i/110,.72)*26;
    const x=Math.cos(a)*rr,z=Math.sin(a)*rr;
    if(Math.hypot(x,z)<3.0)continue;
    if(viTriNoi.some(([a,b,r])=>Math.hypot(x-a,z-b)<r+.65))continue;
    const sz=.15+.58*Math.pow(rnd(i*7+2),1.5);
    dsVang.push({p:[x,.035+(i%3)*.004,z],s:[sz,1,sz*(.92+.16*rnd(i))]});
    if(sz>.72&&i%2==0)tan(g,[x,.09,z],sz*2.4,'#fffbe0',.45);
  }
  gop(g,gVang,mVang,dsVang);

  // --- HƠI NƯỚC BAY KHẮP BIỂN PHỞ ---
  W.hoi=[];
  for(let i=0;i<30;i++){
    const a=i*2.399,rr=3.5+19*rnd(i*3+1);
    const o=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:TAN(),color:'#fffbf0',transparent:true,opacity:.42,depthWrite:false,fog:true}));
    o.goc=[Math.cos(a)*rr,.6,Math.sin(a)*rr];o.k=i/30;o.r=2.4+2.6*rnd(i+5);o.cao=7.8+4.5*rnd(i+9);o.p=i*1.9;
    g.add(o);W.hoi.push(o);
  }

  W.dat=(b)=>{
    for(const o of W.be)o.position.y=o.gocY+.06*Math.sin(b*PI*.8+o.k);
    for(const o of W.dao)o.position.y=o.gocY+.05*Math.sin(b*PI*.6+o.k);
    for(const o of W.hoi){
      const u=(o.k+b*.08)%1;
      o.position.set(o.goc[0]+Math.sin(b*1.2+o.p)*(.4+u*1.1),o.goc[1]+u*o.cao,o.goc[2]+Math.cos(b+o.p)*(.3+u*.8));
      o.scale.setScalar(o.r*(.5+u*1.6));o.material.opacity=Math.sin(u*PI)*.42;
    }
  };
  return W;
}

// ================= 3. TRANG VỞ Ô LY (GIẤY GẤP, BÌA CẮT ĐÚNG HÌNH & NÉT BÚT CHÌ) =================
export function taoTrangVo(m){
  const g=nhom(m.sc),W={g};
  const v=vom([[-.2,'#f2ece0'],[0,'#fffdf5'],[.22,'#edf5fc'],[.60,'#cfe4f8'],[1,'#a3c6ec']],{nang:[-.45,.62,.58],mn:'#ffffff'});
  g.add(v);
  const env=lopVo(m.R,v,s=>{
    const ts=(p,w,h,c,k)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),phat(c,k));o.position.set(...p);o.lookAt(0,0,0);s.add(o)};
    ts([-18,20,16],24,24,'#fffcf2',2.8);
    ts([20,14,-14],20,20,'#dceeff',1.6);
    ts([0,30,0],28,28,'#ffffff',1.4);
  });
  W.den={
    nang:'#fff8ea',kn:2.85,
    troi:'#d8ebff',kt:1.1,
    vien:'#ffffff',kv:1.25,pv:[8,10,-12],
    hem:['#ffffff','#e5ddd0'],kh:.92,
    env,ke:.48,bong:16,
    suong:new T.Fog('#f8f5ec',44,132)
  };
  W.ct={nang:{huong:[-11,16,12],mem:.045,dich:[0,2.5,0]},vom:{rong:.88,dich:[0,2.5,0]}};

  // Mặt trang vở ô ly Việt Nam
  const olyTex=tam('oly_vn',1024,1024,(u,w)=>{
    const n=8,x=u*n,y=w*n,fx=x-Math.floor(x),fy=y-Math.floor(y);
    const subX=Math.min((x*4)%1,1-(x*4)%1),subY=Math.min((y*4)%1,1-(y*4)%1);
    const dam=Math.min(fx,1-fx,fy,1-fy)<.022?1:0;
    const nhat=!dam&&Math.min(subX,subY)<.038?1:0;
    const soi=nhieu(u*180,w*90,180,90,4),a=may4(u,w,5,5,9,4);
    const base=.96+.04*(a-.5)+.03*(soi-.5);
    let r=base,gg=base*.992,bb=base*.965;
    if(dam){r=mix(r,.34,.75);gg=mix(gg,.68,.75);bb=mix(bb,.90,.75)}
    else if(nhat){r=mix(r,.58,.45);gg=mix(gg,.82,.45);bb=mix(bb,.96,.45)}
    return [[r,gg,bb],.35*a+.25*soi,.86];
  },.4);
  const matOly=new T.MeshStandardMaterial({map:olyTex.map.clone(),normalMap:olyTex.normalMap.clone(),roughnessMap:olyTex.roughnessMap.clone(),roughness:1,color:'#ffffff',envMapIntensity:.45});
  for(const k of['map','normalMap','roughnessMap']){matOly[k].repeat.set(9,9);matOly[k].needsUpdate=true}
  const trang=new T.Mesh(new T.PlaneGeometry(110,110),matOly);
  trang.rotation.x=-PI/2;trang.receiveShadow=true;g.add(trang);

  const leDo=new T.Mesh(new T.PlaneGeometry(.14,96),nhua('#e06060',{roughness:.9}));
  leDo.rotation.x=-PI/2;leDo.position.set(-7.2,.015,-10);g.add(leDo);
  const inoxXo=kimLoai('#b8c2cc',{roughness:.45,envMapIntensity:1.5});
  for(let i=0;i<18;i++){
    const z=12-i*3.2;
    g.add(M(new T.CircleGeometry(.28,16),nhua('#525864',{roughness:.9}),[-10.8,.018,z],[-PI/2,0,0]));
    g.add(M(new T.TorusGeometry(.58,.08,10,24,PI*1.35),inoxXo,[-11.35,.28,z],[0,0,-.35]));
  }

  const netChi=(x,pts,w=5,mau='#2b303a',vong=false)=>{
    x.strokeStyle=mau;x.lineCap='round';x.lineJoin='round';
    for(let lan=0;lan<2;lan++){
      x.lineWidth=lan?w*.6:w;x.globalAlpha=lan?.55:.92;x.beginPath();
      pts.forEach(([px,py],i)=>{
        const jx=(rnd(px+py+lan*19)-.5)*5,jy=(rnd(px*2-py+lan*31)-.5)*5;
        if(i==0)x.moveTo(px+jx,py+jy);else x.lineTo(px+jx,py+jy);
      });
      if(vong)x.closePath();x.stroke();
    }
    x.globalAlpha=1;
  };

  // --- BÌA CẮT THEO ĐÚNG DÁNG HÌNH (ExtrudeGeometry từ Shape + chân gấp chống lưng) ---
  const giayBia=giay('#fff9eb',{roughness:.90});
  const taoBiaHinh=(pts,w,h,ve,{x=0,y=0,z=0,ry=0,chan=true})=>{
    const o=nhom(g);o.position.set(x,y,z);o.rotation.y=ry;
    // pts trong toạ độ 0..1 -> chuyển sang (-w/2..w/2, 0..h)
    const sh=new T.Shape;
    pts.forEach(([u,v_],i)=>{const px=(u-.5)*w,py=v_*h;if(i==0)sh.moveTo(px,py);else sh.lineTo(px,py)});
    sh.closePath();
    const geo=new T.ExtrudeGeometry(sh,{depth:.14,bevelEnabled:true,bevelThickness:.02,bevelSize:.02,bevelSegments:2});
    // Chuẩn hóa UV mặt trước/sau theo 0..1 của hộp (w, h)
    const pos=geo.attributes.position,uv=geo.attributes.uv;
    for(let i=0;i<pos.count;i++)uv.setXY(i,pos.getX(i)/w+.5,pos.getY(i)/h);
    const t=tranh(512,512,(cx,W_,H_)=>{
      cx.fillStyle='#fcf8ec';cx.fillRect(0,0,W_,H_);
      cx.strokeStyle='rgba(125,185,225,0.20)';cx.lineWidth=2;
      for(let i=0;i<=W_;i+=32){cx.beginPath();cx.moveTo(i,0);cx.lineTo(i,H_);cx.stroke()}
      for(let j=0;j<=H_;j+=32){cx.beginPath();cx.moveTo(0,j);cx.lineTo(W_,j);cx.stroke()}
      ve(cx,W_,H_);
    });
    const mMat=new T.MeshStandardMaterial({map:t,roughness:.88});
    const mesh=bong(new T.Mesh(geo,[mMat,giayBia]));
    mesh.position.z=-.07;o.add(mesh);
    if(chan){
      const cs=new T.Shape;cs.moveTo(0,0);cs.lineTo(h*.44,0);cs.lineTo(0,h*.58);cs.closePath();
      const chG=new T.ExtrudeGeometry(cs,{depth:.08,bevelEnabled:false});chG.rotateY(PI/2);
      o.add(M(chG,giayBia,[-.04,0,-.08]));
    }
    return o;
  };

  // Dáng bìa cắt hình ngôi nhà mái nhọn + ống khói
  const hinhNha=[[.14,0],[.86,0],[.86,.54],[.94,.54],[.76,.74],[.76,.88],[.64,.88],[.64,.83],[.50,.96],[.06,.54],[.14,.54]];
  const veNha=(mauMai,mauCua)=>(cx,w,h)=>{
    cx.fillStyle=mauMai;cx.globalAlpha=.36;
    cx.beginPath();cx.moveTo(45,235);cx.lineTo(256,36);cx.lineTo(466,235);cx.closePath();cx.fill();cx.globalAlpha=1;
    for(let k=0;k<18;k++)netChi(cx,[[90+k*19,225],[170+k*11,90+Math.abs(k-8)*7]],3,mauMai);
    netChi(cx,[[335,120],[335,66],[382,66],[382,160]],6,'#2d323c');
    netChi(cx,[[45,236],[256,36],[466,236]],8,'#252932',true);
    netChi(cx,[[86,236],[86,492],[426,492],[426,236]],8,'#252932');
    cx.fillStyle=mauCua;cx.globalAlpha=.30;cx.fillRect(212,340,88,152);cx.globalAlpha=1;
    netChi(cx,[[212,492],[212,340],[300,340],[300,492]],7,'#252932');
    for(const sx of[116,328]){
      cx.fillStyle='#8fd0f5';cx.globalAlpha=.38;cx.fillRect(sx,284,68,68);cx.globalAlpha=1;
      netChi(cx,[[sx,284],[sx+68,284],[sx+68,352],[sx,352]],6,'#252932',true);
      netChi(cx,[[sx+34,284],[sx+34,352]],4,'#252932');netChi(cx,[[sx,318],[sx+68,318]],4,'#252932');
    }
    for(let k=0;k<7;k++)netChi(cx,[[86+k*52,495],[96+k*52,462],[112+k*52,495]],4,'#3a8c4a');
  };
  taoBiaHinh(hinhNha,5.6,5.6,veNha('#d95848','#3878b8'),{x:-7.2,z:-6.0,ry:.36});
  taoBiaHinh(hinhNha,5.0,5.0,veNha('#e08a34','#2f8f6b'),{x:6.8,z:-8.2,ry:-.42});
  taoBiaHinh(hinhNha,6.2,6.0,veNha('#4c7ec4','#d95b48'),{x:-1.0,z:-15.0,ry:.06});

  // Dáng bìa cắt hình cây tròn có thân
  const hinhCay=[[.40,0],[.60,0],[.58,.38],[.78,.48],[.86,.66],[.76,.86],[.50,.96],[.24,.86],[.14,.66],[.22,.48],[.42,.38]];
  const veCay=(cx,w,h)=>{
    cx.fillStyle='#6ac259';cx.globalAlpha=.36;cx.beginPath();cx.arc(256,185,155,0,V2);cx.fill();cx.globalAlpha=1;
    for(let k=0;k<16;k++){const a=k/16*V2;netChi(cx,[[256+Math.cos(a)*95,185+Math.sin(a)*95],[256+Math.cos(a+.4)*155,185+Math.sin(a+.4)*142]],5,'#2e7a3c')}
    for(let k=0;k<11;k++)netChi(cx,[[145+k*22,105],[130+k*22,265]],3,'#4da848');
    netChi(cx,[[222,310],[214,498],[298,498],[290,310]],8,'#5c3d24');
  };
  taoBiaHinh(hinhCay,3.2,4.4,veCay,{x:-3.8,z:-10.6,ry:.22});
  taoBiaHinh(hinhCay,3.0,4.1,veCay,{x:3.9,z:-11.2,ry:-.28});
  taoBiaHinh(hinhCay,2.8,3.8,veCay,{x:-9.2,z:1.0,ry:.55});

  // Mặt trời bìa cắt hình răng cưa tia nắng dựng trên que giấy
  const hinhTroi=[];
  for(let i=0;i<24;i++){const a=i/24*V2,r=i%2?.48:.31;hinhTroi.push([.5+Math.cos(a)*r,.5+Math.sin(a)*r])}
  W.matTroi=taoBiaHinh(hinhTroi,4.6,4.6,(cx,w,h)=>{
    cx.fillStyle='#ffe258';cx.globalAlpha=.68;cx.beginPath();cx.arc(256,256,145,0,V2);cx.fill();cx.globalAlpha=1;
    const ring=[];for(let i=0;i<=18;i++){const a=i/18*V2;ring.push([256+Math.cos(a)*(125+rnd(i)*8),256+Math.sin(a)*(125+rnd(i+5)*8)])}
    netChi(cx,ring,8,'#d98418',true);
    for(let i=0;i<12;i++){const a=i/12*V2;netChi(cx,[[256+Math.cos(a)*142,256+Math.sin(a)*142],[256+Math.cos(a)*228,256+Math.sin(a)*228]],7,'#e6961e')}
    cx.fillStyle='#2a2e38';cx.beginPath();cx.arc(214,232,13,0,V2);cx.arc(298,232,13,0,V2);cx.fill();
    netChi(cx,[[208,284],[238,312],[274,312],[304,284]],7,'#2a2e38');
  },{x:5.2,y:7.2,z:-15.2,ry:-.25,chan:false});
  g.add(H(.24,7.6,.10,giayBia,[5.2,3.8,-15.35],{R:.03}));

  // 4 đám mây bìa cắt đúng hình bồng bềnh treo trên que giấy mảnh
  const hinhMay=[[.10,.18],[.90,.18],[.95,.42],[.84,.66],[.66,.86],[.46,.92],[.26,.78],[.10,.56]];
  W.may=[];
  const veMay=(cx,w,h)=>{
    cx.fillStyle='#bfe2fa';cx.globalAlpha=.48;
    cx.beginPath();cx.arc(165,285,95,0,V2);cx.arc(256,225,115,0,V2);cx.arc(350,285,95,0,V2);cx.fill();cx.globalAlpha=1;
    netChi(cx,[[65,390],[65,250],[150,150],[256,88],[365,155],[450,260],[440,390],[65,390]],8,'#3a6ea8',true);
    for(let k=0;k<10;k++)netChi(cx,[[110+k*30,245],[95+k*30,355]],3,'#5a92cc');
  };
  for(const[mx,my,mz,w_,ry]of[[-5.8,7.2,-10.5,4.2,.22],[.2,9.2,-17.5,5.0,.04],[8.2,6.6,-6.5,3.8,-.45],[-9.6,6.2,-2.5,3.4,.5]]){
    const o=taoBiaHinh(hinhMay,w_,w_*.68,veMay,{x:mx,y:my,z:mz,ry,chan:false});
    g.add(H(.12,my+.6,.07,giayBia,[mx,(my+.6)/2,mz-.10],{R:.02}));
    o.gocY=my;o.k=mx;W.may.push(o);
  }

  // Bút chì khổng lồ (6 cạnh vàng, đầu gỗ gọt, ngòi chì, kẹp nhôm, tẩy hồng)
  {
    const bc=nhom(g);bc.position.set(5.6,.72,-1.6);bc.rotation.set(0,-.58,0);
    const thanG=new T.CylinderGeometry(.72,.72,12.2,6);thanG.rotateZ(PI/2);
    bc.add(M(thanG,son('#f2bd32',{troc:0,roughness:.35}),[0,0,0]));
    const chuBut=tranh(512,128,(x,w,h)=>{
      x.fillStyle='#f2bd32';x.fillRect(0,0,w,h);
      x.fillStyle='#1f6348';x.fillRect(0,12,w,16);x.fillRect(0,h-28,w,16);
      x.fillStyle='#1f6348';x.font='900 54px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('BÚT CHÌ 2B',w/2,h/2);
    });
    bc.add(M(new T.PlaneGeometry(6.8,.62),new T.MeshStandardMaterial({map:chuBut,roughness:.4}),[0,.36,.63],[-PI/6,0,0]));
    const goG=new T.CylinderGeometry(.19,.72,2.1,6);goG.rotateZ(PI/2);
    bc.add(M(goG,go('#e0b480',{...vm}),[-7.15,0,0]));
    const ngoiG=new T.ConeGeometry(.19,.72,14);ngoiG.rotateZ(PI/2);
    bc.add(M(ngoiG,nhua('#24272e',{roughness:.32}),[-8.55,0,0]));
    const kepG=new T.CylinderGeometry(.73,.73,1.25,24);kepG.rotateZ(PI/2);
    bc.add(M(kepG,kimLoai('#d8dee6',{roughness:.3,envMapIntensity:1.7}),[6.72,0,0]));
    for(const kx of[6.35,6.72,7.10])bc.add(M(new T.TorusGeometry(.74,.045,8,28),inoxXo,[kx,0,0],[0,PI/2,0]));
    const tayD=new T.CylinderGeometry(.68,.68,1.15,24);tayD.rotateZ(PI/2);
    bc.add(M(tayD,caoSu('#f298a8',{roughness:.65}),[7.85,0,0]));
    bc.add(M(new T.SphereGeometry(.68,20,16),caoSu('#f298a8',{roughness:.65}),[8.40,0,0],[0,0,0],[.55,1,1]));
  }

  // Cục tẩy khổng lồ bọc giấy xanh-đỏ + vụn tẩy
  {
    const ty=nhom(g);ty.position.set(-4.8,0,2.8);ty.rotation.y=.38;
    ty.add(H(3.5,1.32,2.1,caoSu('#f7f2e6',{...vm}),[0,.66,0],{R:.16,r:.09}));
    const nhanTay=tranh(512,256,(x,w,h)=>{
      x.fillStyle='#2a74c4';x.fillRect(0,0,w,h);
      x.fillStyle='#e24b42';x.fillRect(0,0,w,42);x.fillRect(0,h-42,w,42);
      x.fillStyle='#ffffff';x.font='900 96px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('TẨY 2B',w/2,h/2);
    });
    ty.add(M(new T.BoxGeometry(2.15,1.38,2.18),new T.MeshStandardMaterial({map:nhanTay,roughness:.75}),[.28,.66,0]));
    const mVun=caoSu('#f0e9da',{roughness:.75});
    for(let i=0;i<14;i++){
      const a=i*1.9,rr=1.8+1.6*rnd(i*5+1);
      ty.add(M(new T.TorusGeometry(.11+.06*rnd(i),.04,6,10,PI*1.3),mVun,[Math.cos(a)*rr-.6,.045,Math.sin(a)*rr],[PI/2,0,a]));
    }
  }

  // Thuyền giấy & máy bay giấy origami
  {
    const th=nhom(g);th.position.set(4.6,0,5.2);th.rotation.y=-.65;
    th.add(M(new T.ConeGeometry(1.15,1.35,4),giayBia,[0,.82,0],[0,PI/4,0],[1,1,.55]));
    th.add(M(new T.CylinderGeometry(1.75,1.15,.65,4),giay('#d8eefc',{roughness:.88}),[0,.325,0],[0,PI/4,0],[1,1,.52]));
  }
  W.mayBay=nhom(g);W.mayBay.position.set(0.6,6.3,-0.5);W.mayBay.rotation.set(.15,.72,-.18);
  {
    const shC=new T.Shape;shC.moveTo(0,1.4);shC.lineTo(.95,-1.1);shC.lineTo(0,-.65);shC.lineTo(-.95,-1.1);shC.closePath();
    const gC=new T.ExtrudeGeometry(shC,{depth:.04,bevelEnabled:false});gC.rotateX(-PI/2);W.mayBay.add(M(gC,giayBia));
    const shB=new T.Shape;shB.moveTo(0,1.3);shB.lineTo(0,-.75);shB.lineTo(-.38,-.9);shB.closePath();
    const gB=new T.ExtrudeGeometry(shB,{depth:.04,bevelEnabled:false});gB.rotateY(PI/2);W.mayBay.add(M(gB,giay('#eef4fa'),[-.02,-.35,0]));
  }

  W.dat=(b)=>{
    W.matTroi.rotation.z=.06*Math.sin(b*PI*.6);
    for(const o of W.may)o.position.y=o.gocY+.16*Math.sin(b*PI*.5+o.k);
    W.mayBay.position.y=6.3+.22*Math.sin(b*PI*.8);W.mayBay.rotation.z=-.18+.06*Math.sin(b*PI*.8);
  };
  return W;
}
