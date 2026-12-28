// Bộ dựng phim hoạt hình 3D bằng code: lò xo, nhân vật tay chân cao su, chữ khối, bong bóng chat, gộp khung phụ trên máy.
// Mọi thứ là hàm của thời gian t. Không dùng Math.random, Date.now.
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {TTFLoader} from 'three/examples/jsm/loaders/TTFLoader.js';
import {Font} from 'three/examples/jsm/loaders/FontLoader.js';
import {TextGeometry} from 'three/examples/jsm/geometries/TextGeometry.js';
export {T};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,em=k=>(k=cl(k))*k*(3-2*k),ra=k=>1-Math.pow(1-cl(k),3),vao=k=>cl(k)**3;
export const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// Lò xo dạng công thức: 0 -> 1, có vượt lố
export const lx=(u,f=3,z=.45)=>{if(u<=0)return 0;const w=2*Math.PI*f,d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*u)*(Math.cos(d*u)+z*w/d*Math.sin(d*u))};
// Kênh lò xo: đích nhảy bậc theo phím, chuyển động do lò xo sinh ra nên không bao giờ gãy khúc
export function kenh(dai,ds,dt=1/480){const n=Math.ceil(dai/dt)+2,o={};for(const k in ds){const{p,f=3,z=.5,da=[]}=ds[k],a=new Float32Array(n),w=2*Math.PI*f;let x=typeof p=='function'?p(0):p[0][1],v=0,i=0,j=0;for(let m=0;m<n;m++){const t=m*dt;let g;if(typeof p=='function')g=p(t);else{while(i+1<p.length&&p[i+1][0]<=t)i++;g=p[i][1]}while(j<da.length&&da[j][0]<=t)v+=da[j++][1];v+=(w*w*(g-x)-2*z*w*v)*dt;x+=v*dt;a[m]=x}o[k]=t=>{const q=cl(t/dt,0,n-2),b=Math.floor(q);return a[b]+(a[b+1]-a[b])*(q-b)}}return o}

export const nhua=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.38,metalness:0,...o});
// Bóng 1 lần đọc, lệch ngẫu nhiên theo điểm ảnh; độ mềm có được nhờ gộp nhiều khung phụ
{const c=T.ShaderChunk.shadowmap_pars_fragment,a='shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );',i=c.lastIndexOf(a);if(i<0)throw Error('three đổi mã bóng');T.ShaderChunk.shadowmap_pars_fragment=c.slice(0,i)+`vec2 px2=1./shadowMapSize;float nz=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832;vec2 of=vec2(cos(nz),sin(nz))*px2*1.6;shadow=.5*(texture2DCompare(shadowMap,shadowCoord.xy+of,shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy-of,shadowCoord.z));`+c.slice(i+a.length)}
export function san(o){const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(o.w,o.h);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.BasicShadowMap;R.toneMapping=T.NoToneMapping;document.body.append(R.domElement);
  const sc=new T.Scene;sc.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment,.04).texture;sc.environmentIntensity=.3;
  const cam=new T.PerspectiveCamera(28,o.w/o.h,1,120);
  const den=(i,c,s,sz)=>{const l=new T.DirectionalLight(c,i);l.castShadow=true;l.shadow.mapSize.set(s,s);Object.assign(l.shadow.camera,{left:-sz,right:sz,top:sz,bottom:-sz,near:1,far:90});l.shadow.bias=-.0008;l.shadow.normalBias=.03;l.shadow.radius=2;sc.add(l,l.target);return l};
  const chinh=den(2.0,'#fff6ea',1536,11),troi=den(1.35,'#f2f4ff',640,13);const vien=new T.DirectionalLight('#ffffff',1.1);vien.position.set(7,9,-10);sc.add(vien);
  const sangnen=new T.HemisphereLight('#ffffff','#ffeaf2',1.15);
  // Phông liền sàn, màu loang ra từ điểm va chạm
  const g=new T.PlaneGeometry(90,1,1,80),p=g.attributes.position,Rb=6,z0=-6.5;for(let i=0;i<p.count;i++){const v=(.5-p.getY(i))*80,a=v; // v từ 0 (xa, trên) tới 80 (gần)
    let y,z;if(a<30){y=Rb+(30-a)*1.2;z=z0-Rb}else if(a<50){const q=(a-30)/20*Math.PI/2;y=Rb-Rb*Math.sin(q);z=z0-Rb*Math.cos(q)}else{y=0;z=z0+(a-50)*1.5}p.setXYZ(i,p.getX(i),y,z)}g.computeVertexNormals();
  const U={c0:{value:new T.Color},c1:{value:new T.Color},tam:{value:new T.Vector3},bk:{value:0}};
  sc.add(sangnen);const pm=new T.MeshLambertMaterial({side:T.DoubleSide});pm.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='varying vec3 vP;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');s.fragmentShader='varying vec3 vP;uniform vec3 c0,c1,tam;uniform float bk;\n'+s.fragmentShader.replace('#include <color_fragment>','float dd=distance(vP,tam);float kk=smoothstep(bk,bk-.25,dd);diffuseColor.rgb=mix(c0,c1,kk);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.),smoothstep(bk-1.1,bk-.1,dd)*kk*.75);')};
  const nen=new T.Mesh(g,pm);nen.receiveShadow=true;sc.add(nen);
  const opt={type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,colorSpace:T.LinearSRGBColorSpace},r1=new T.WebGLRenderTarget(o.w,o.h,opt),r2=new T.WebGLRenderTarget(o.w,o.h,{...opt,depthBuffer:false});
  const qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qs=new T.Scene,q=new T.Mesh(new T.PlaneGeometry(2,2));q.frustumCulled=false;qs.add(q);const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const cong=new T.ShaderMaterial({uniforms:{m:{value:r1.texture},w:{value:1}},vertexShader:vs,fragmentShader:'varying vec2 u;uniform sampler2D m;uniform float w;void main(){gl_FragColor=vec4(texture2D(m,u).rgb*w,1.);}',blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,depthTest:false,depthWrite:false});
  const lop=document.createElement('canvas');lop.width=1080;lop.height=1920;const lt=new T.CanvasTexture(lop);
  const cuoi=new T.ShaderMaterial({uniforms:{m:{value:r2.texture},l:{value:lt},px:{value:new T.Vector2(1/o.w,1/o.h)},f:{value:0},toi:{value:0}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`varying vec2 u;uniform sampler2D m,l;uniform vec2 px;uniform float f,toi;
   vec3 tone(vec3 c){float s=.8-.04,d=.15;float x=min(c.r,min(c.g,c.b));float o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<s)return c;float e=1.-s;float n=1.-e*e/(p+e-s);c*=n/p;float g=1.-1./(d*(p-n)+1.);return mix(c,vec3(n),g);}
   float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
   void main(){vec3 c=texture2D(m,u).rgb;vec3 b=vec3(0.);float rq=h(gl_FragCoord.xy)*6.28;for(int i=0;i<12;i++){float a=float(i)*2.4+rq;float r=3.+float(i)*3.;b+=max(texture2D(m,u+vec2(cos(a),sin(a))*r*px).rgb-.92,0.);}c+=b/12.*.3;
   vec2 q=u-.5;c*=1.-dot(q,q)*(.34+toi);c=tone(c);c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));c+=(h(gl_FragCoord.xy+f)-.5)*.014;vec4 k=texture2D(l,u);c=mix(c,k.rgb,k.a);gl_FragColor=vec4(c,1.);}`});
  const e1=new T.Vector3,e2=new T.Vector3;
  // n khung phụ: lệch thời gian (nhòe chuyển động), lệch điểm ảnh (khử răng cưa), lệch ống kính (xóa phông), lệch đèn (bóng mềm và tối góc)
  let r3;function chup(t,n,dat,cua=.75/60,so=0,hai){if(hai){r3=r3||r2.clone();R.setRenderTarget(r3);R.setClearColor(0,1);R.clear()}R.setRenderTarget(r2);R.setClearColor(0,1);R.clear();let ct;for(let i=0;i<n;i++){const G=j=>{let f=1,r=0,k=i+1,b=j;while(k){f/=b;r+=f*(k%b);k=Math.floor(k/b)}return r},tt=t+(i+.5)/n*cua;ct=dat(tt,i);
     cam.fov=ct.fov||28;cam.position.set(...ct.vi);ct.up?cam.up.set(...ct.up):cam.up.set(Math.sin(ct.lan||0),Math.cos(ct.lan||0),0);e1.set(...ct.nhin);cam.lookAt(e1);cam.updateMatrixWorld();const a=G(2)*6.283,r=Math.sqrt((i+.5)/n)*(ct.khau??.12);e2.set(Math.cos(a)*r,Math.sin(a)*r,0).applyQuaternion(cam.quaternion);cam.position.add(e2);cam.lookAt(e1);
     cam.setViewOffset(o.w,o.h,G(2)-.5,G(3)-.5,o.w,o.h);
     const b=G(3)*6.283,s=Math.sqrt(G(2));const cx=ct.sang?ct.sang[0]:ct.nhin[0],cz=ct.sang?ct.sang[1]:0;chinh.target.position.set(cx,4,cz);chinh.position.set(cx-13+Math.cos(b)*s*3,21+Math.sin(b)*s*2,19+Math.sin(b)*s*3);
     const d=G(5)*6.283,w=Math.sqrt(.04+.5*(i+.5)/n);troi.target.position.set(cx,3,cz);troi.position.set(cx+Math.cos(d)*w*30,3+Math.sqrt(1-w*w)*30+4,cz+Math.abs(Math.sin(d))*w*30-4);
     R.setRenderTarget(r1);R.render(sc,cam);q.material=cong;cong.uniforms.w.value=1/n;R.autoClear=false;R.setRenderTarget(r2);R.render(qs,qc);
     // hai={lop,doi}: vẽ đè riêng các vật ở lớp hai.lop sau khi doi(1) đổi màu, cùng mẫu khung phụ, ra nền thứ hai để ghép chữ
     if(hai){hai.doi(1);R.shadowMap.autoUpdate=false;cam.layers.set(hai.lop);R.setRenderTarget(r1);R.render(sc,cam);cam.layers.set(0);R.shadowMap.autoUpdate=true;hai.doi(0);R.setRenderTarget(r3);R.render(qs,qc)}R.autoClear=true}
   ve=k=>{lt.needsUpdate=true;q.material=cuoi;cuoi.uniforms.m.value=(k?r3:r2).texture;cuoi.uniforms.f.value=so%64;cuoi.uniforms.toi.value=ct.toi||0;R.setRenderTarget(null);R.render(qs,qc)};ve(0)}let ve=()=>{};
  return{R,sc,cam,chup,veHai:()=>ve(1),U,lop:lop.getContext('2d')}}

export const bong=m=>{m.castShadow=m.receiveShadow=true;return m};
// Hộp bo tròn đủ lưới để bẻ cong được
export function hop(w,h,d,R,r,sx=30,sy=52,sz=10){let g=new T.BoxGeometry(2,2,2,sx,sy,sz);g.deleteAttribute('uv');g.deleteAttribute('normal');g=mergeVertices(g,1e-5);const p=g.attributes.position,e=u=>1.5*u-.5*u*u*u;for(let i=0;i<p.count;i++){let x=e(p.getX(i))*w/2,y=e(p.getY(i))*h/2,z=e(p.getZ(i))*d/2;const ix=w/2-R,iy=h/2-R,dx=x-cl(x,-ix,ix),dy=y-cl(y,-iy,iy);let nx=0,ny=0,rho;if(dx&&dy){const m=Math.max(Math.abs(dx),Math.abs(dy)),l=Math.hypot(dx,dy);nx=dx/l;ny=dy/l;x+=nx*m-dx;y+=ny*m-dy;rho=R-m}else{const a=w/2-Math.abs(x),b=h/2-Math.abs(y);rho=Math.min(a,b);if(a<b)nx=Math.sign(x);else ny=Math.sign(y)}
   const a=Math.max(0,r-rho),b=Math.max(0,Math.abs(z)-(d/2-r));if(a&&b){const m=Math.max(a,b),l=Math.hypot(a,b),a2=a*m/l,b2=b*m/l;x+=nx*(a2-a);y+=ny*(a2-a);z=Math.sign(z)*(d/2-r+b2)}p.setXYZ(i,x,y,z)}g.computeVertexNormals();return g}
// Ống cao su qua 3 điểm
export function ong(r,mat,n=18,m=12){const g=new T.BufferGeometry,P=new Float32Array((n+1)*(m+1)*3),N=new Float32Array(P.length),I=[];for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*(m+1)+j,b=a+m+1;I.push(a,b,a+1,b,b+1,a+1)}g.setIndex(I);g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));const o=bong(new T.Mesh(g,mat));o.frustumCulled=false;const t=new T.Vector3,u=new T.Vector3,v=new T.Vector3,c=new T.Vector3;
  o.dat=(a,b,d)=>{u.set(0,0,1);for(let i=0;i<=n;i++){const k=i/n,q=1-k;c.set(0,0,0).addScaledVector(a,q*q).addScaledVector(b,2*q*k).addScaledVector(d,k*k);t.set(0,0,0).addScaledVector(a,-2*q).addScaledVector(b,2*q-2*k).addScaledVector(d,2*k).normalize();u.addScaledVector(t,-u.dot(t)).normalize();v.crossVectors(t,u);for(let j=0;j<=m;j++){const w=j/m*6.2832,cs=Math.cos(w),sn=Math.sin(w),x=(i*(m+1)+j)*3;for(let e=0;e<3;e++){const nn=u.getComponent(e)*cs+v.getComponent(e)*sn;N[x+e]=nn;P[x+e]=c.getComponent(e)+nn*r}}}g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true};return o}

const rr=(w,h,r,duoi)=>{const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);if(duoi){const d=duoi>0?1:-1,a=d>0?x+r*1.1:x+w-r*2;s.lineTo(a,y);s.quadraticCurveTo(a+(d>0?-.05:r*.9+.05),y-.12,a+(d>0?-r*.5:r*1.4),y-.4);s.quadraticCurveTo(a+r*.75,y-.26,a+r*.9,y)}s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const kho={};
export function tinNhan(chu,nen,mau,duoi=1,cao=1.12){const k=[chu,mau,duoi].join();let q=kho[k];if(!q){const c=document.createElement('canvas'),x=c.getContext('2d'),f='700 92px Brico';x.font=f;const tw=x.measureText(chu).width;c.width=Math.ceil(tw)+24;c.height=132;x.font=f;x.fillStyle=mau;x.textBaseline='middle';x.fillText(chu,12,70);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;const th=cao*.62,w=th*c.width/c.height+.62,g=new T.ExtrudeGeometry(rr(w-.16,cao-.16,cao/2-.1,duoi),{depth:.34,bevelEnabled:true,bevelThickness:.1,bevelSize:.08,bevelSegments:5,curveSegments:14});g.translate(0,0,-.17);q=kho[k]={g,w,pg:new T.PlaneGeometry(w-.62,th),pm:new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.5,polygonOffset:true,polygonOffsetFactor:-2})}}
  const o=new T.Group,b=bong(new T.Mesh(q.g,nhua(nen,{roughness:.3})));o.add(b);for(const s of[1,-1]){const m=new T.Mesh(q.pg,q.pm);m.position.z=.275*s;if(s<0)m.rotation.y=Math.PI;m.receiveShadow=true;o.add(m)}o.rong=q.w;o.than=b;return o}

export async function taiPhong(u,ten){const b=await(await fetch(u)).arrayBuffer();const f=new FontFace(ten,b.slice(0));document.fonts.add(await f.load());return new Font(new TTFLoader().parse(b))}
// Chữ khối, từng chữ cái nảy riêng
export function chuKhoi(font,dong,{rong=6.4,cao=1.5,day=.34,mau='#fff',canh='#ddd',gian=1.56,sit=-.02}){const G=new T.Group,D=font.data,ms=[nhua(mau,{roughness:.42}),nhua(canh,{roughness:.5})];let mx=0;const L=dong.map(s=>{let x=0;const a=[...s].map(c=>{const g=D.glyphs[c]||D.glyphs['?'],r={c,x};x+=c==' '?.42:g.ha/D.resolution+sit;return r});mx=Math.max(mx,x);return{a,x}});const sz=Math.min(cao,rong/mx);G.chu=[];L.forEach((l,i)=>l.a.forEach(q=>{if(q.c==' ')return;const g=new TextGeometry(q.c,{font,size:sz,depth:day,curveSegments:6,bevelEnabled:true,bevelThickness:.035,bevelSize:.022,bevelSegments:2}),w=D.glyphs[q.c].ha/D.resolution*sz;g.translate(-w/2,0,0);const m=bong(new T.Mesh(g,ms));m.goc=[(q.x-l.x/2)*sz+w/2,-i*sz*gian,0];m.dong=i;m.tt=G.chu.length;G.add(m);G.chu.push(m)}));G.co=sz;return G}
