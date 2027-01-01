// Đoạn mở đầu cho nền LED Tết: 2027 bay vào đá văng 2026, đứng lên tạo dáng, rồi cầm dây kéo từ từ tấm chào mừng vào màn hình.
// 7,2 giây = 216 khung, chạy một lần, trúng đòn đúng giây 1,2 (nhạc 120 nhịp/phút: từ cú đá tới lúc vào vòng lặp là 12 nhịp). Tấm chào mừng (phim lặp đã ghép tên khách) do ghep-mo.py đặt vào sau, mép trái theo đúng hàm MEP(t).
import {T,cl,mix,em,rnd,nhua,bong,ong,taiPhong} from '../may.js';import {sanLed} from '../may-led.js';import {giayAura} from '../giay-aura.js';import {TextGeometry} from 'three/examples/jsm/geometries/TextGeometry.js';
const PI=Math.PI,V2=PI*2,V=(x,y,z)=>new T.Vector3(x,y,z),C=c=>new T.Color(c),DA=1.35,KET=.13; // giờ trong cảnh = giờ phim + .15; DA: lúc trúng đòn, KET: khựng hình
let sk,F,the;
const nhom=(cha,p,r,s)=>{const g=new T.Group;cha&&cha.add(g);p&&g.position.set(...p);r&&g.rotation.set(...r);s&&g.scale.setScalar(s);return g};
const M=(cha,g,m,p,r,s)=>{const o=bong(new T.Mesh(g,m));p&&o.position.set(...p);r&&o.rotation.set(...r);s&&(Array.isArray(s)?o.scale.set(...s):o.scale.setScalar(s));cha.add(o);return o};
const cau=(a=30,b=22)=>new T.SphereGeometry(1,a,b),DEN=()=>nhua('#17111c',{roughness:.10,envMapIntensity:1.4}),nay=(u,f=9,h=4.5)=>u<0?0:Math.exp(-u*h)*Math.sin(u*f*2),ra=k=>1-Math.pow(1-cl(k),3);
export const MEP=t=>{const k=em((t-3.55)/3.35);return 1-cl(k+.040*Math.sin(k*V2*3))};
// một con số khối kẹo bóng
function so(c,sz,{tren,duoi,vien,sau}){const g=new T.Group,w=F.data.glyphs[c].ha/F.data.resolution*sz,cap=sz*.72,mf=new T.MeshStandardMaterial({color:'#fff',roughness:.2,envMapIntensity:1});mf.onBeforeCompile=e=>{Object.assign(e.uniforms,{ta:{value:C(tren)},tb:{value:C(duoi)},cp:{value:cap}});e.vertexShader='varying vec3 vQ;\n'+e.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvQ=position;');e.fragmentShader='varying vec3 vQ;uniform vec3 ta,tb;uniform float cp;\n'+e.fragmentShader.replace('#include <color_fragment>','float yy=vQ.y/cp+.5;diffuseColor.rgb=mix(tb,ta,smoothstep(.05,.95,yy));').replace('#include <emissivemap_fragment>','float e1=.62+.05*sin(vQ.x*2.6/cp);float bo=smoothstep(e1,e1+.03,yy)*(1.-smoothstep(.88,.95,yy));totalEmissiveRadiance+=diffuseColor.rgb*.30+vec3(1.)*bo*.18;')};
  for(const[d,v,t,z,m]of[[.18,.015,.06,.16,mf],[.16,.10,.07,-.08,nhua(vien,{roughness:.3})],[.55,.20,.09,-.85,nhua(sau,{roughness:.35})]]){const q=new TextGeometry(c,{font:F,size:sz,depth:d,curveSegments:14,bevelEnabled:true,bevelThickness:t,bevelSize:v,bevelSegments:5});q.translate(-w/2,-cap/2,0);M(g,q,m,[0,0,z])}g.w=w;return g}
// mắt to lồi trên đầu số
function mat(cha,p,mau,r){const E=[-1,1].map(e=>{const g=nhom(cha,[p[0]+e*r*1.12,p[1],p[2]]);M(g,cau(),nhua('#fffdf6',{roughness:.08,envMapIntensity:1.5}),0,0,[r*1.05,r*1.1,r*.8]);M(g,cau(),nhua('#2a1420',{roughness:.5}),[0,0,-r*.22],0,[r*1.20,r*1.25,r*.72]);const t=nhom(g,[0,0,r*.60]);M(t,cau(),DEN(),0,0,[r*.52,r*.60,r*.26]);M(t,cau(12,10),new T.MeshBasicMaterial({color:C('#fff').multiplyScalar(1.5)}),[r*.18,r*.24,r*.2],0,r*.14);const n=nhom(g),f=new T.SphereGeometry(1,32,16,0,V2,0,PI/2);const q=M(n,f,nhua(mau,{roughness:.4,side:T.DoubleSide}),0,0,[r*1.14,r*1.19,r*.90]);return{g,t,n}});return(lx,ly,mi,cau_=0)=>E.forEach((o,i)=>{o.t.position.x=lx*r*.34;o.t.position.y=ly*r*.32;o.n.rotation.x=mix(-1.35,.95,mi);o.n.rotation.z=(i?-1:1)*cau_})}
const giayCu=()=>{const g=new T.Group,m=nhua('#8d99ad',{roughness:.7}),d=nhua('#dfe4ec',{roughness:.6});M(g,cau(),m,[0,.28,.12],0,[.40,.34,.72]);M(g,new T.CylinderGeometry(.44,.46,.16,40),d,[0,.08,.12],0,[1,1,1.72]);M(g,new T.TorusGeometry(.25,.08,12,30),m,[0,.55,-.2],[PI/2,0,0]);return g};
// nhân vật số: chữ, mắt, tay chân cao su đổi theo từng khung
function nhanVat(s,sz,mau,giay,mauChan,mauMi){const G=new T.Group,than=nhom(G);let x=0;const cs=[...s].map(c=>{const g=so(c,sz,mau),o={g,x:x+g.w/2};x+=g.w+.14;return o});cs.forEach((o,i)=>{o.g.position.set(o.x-x/2,(i%2?.06:-.06),0);o.g.rotation.z=(i%2?-.035:.035);than.add(o.g)});const cap=sz*.72,mc=nhua(mauChan,{roughness:.45}),mt=nhua('#ffffff',{roughness:.45});
  const mm=mat(than,[0,cap/2+.36,.10],mauMi,.48),mieng=M(than,new T.TorusGeometry(.30,.065,12,30,PI),DEN(),[0,-.02,.46],[0,0,PI]);mieng.visible=false;
  const chan=[-1,1].map(e=>{const o=ong(.15,mc,22,16);than.add(o);const g=nhom(than);g.add(giay());return{o,g,e}}),tay=[-1,1].map(e=>{const o=ong(.13,mc,22,16),g=nhom(than);than.add(o);M(g,cau(),mt,0,0,.27);M(g,cau(),mt,[e*-.16,.16,.10],0,[.11,.16,.11]);return{o,g,e}});
  const dat=p=>{mm(p.lx||0,p.ly||0,p.mi??.3,p.cau||0);chan.forEach((c,i)=>{const f=p.ch[i];c.g.position.set(f[0],f[1],f[2]);c.g.rotation.set(f[4]||0,c.e*.38+(f[3]||0),f[5]||0);const a=V(c.e*x*.20,-cap/2+.1,-.15),b=V(0,.52,-.18).applyEuler(c.g.rotation).add(c.g.position),l=a.distanceTo(b),g=V((a.x+b.x)/2+c.e*Math.max(0,2.1-l)*.55,(a.y+b.y)/2,(a.z+b.z)/2+Math.max(0,2.1-l)*.6);c.o.dat(a,g,b)});
    tay.forEach((c,i)=>{const h=p.ta[i];c.g.position.set(...h);const a=V(c.e*(x/2-.12),0,-.2),b=c.g.position,l=a.distanceTo(b);c.o.dat(a,V((a.x+b.x)/2+c.e*.2,(a.y+b.y)/2-Math.max(.15,1.9-l)*.5,(a.z+b.z)/2),b.clone())})};
  return{G,than,cs,chan,tay,dat,cap,rong:x,mieng}}
const nenVS='varying vec2 v;void main(){v=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
let A,B,NEN,SAN_,SAO,GIAY,KINH,DAY,BUI;
function canh(){
  NEN=new T.Mesh(new T.PlaneGeometry(60,34),new T.ShaderMaterial({uniforms:{k:{value:0},q:{value:0}},vertexShader:nenVS,fragmentShader:`varying vec2 v;uniform float k,q;
   float tia(vec2 p,float n,float o){float g=atan(p.y,p.x)/6.28318*n+o;return smoothstep(.45,.55,abs(fract(g)-.5)*2.);}
   void main(){vec2 p=v-vec2(0.,3.6);float r=length(p*vec2(.8,1.))/11.;vec3 a=mix(vec3(.20,.30,.42),vec3(.05,.09,.17),smoothstep(0.,1.05,r));a*=1.+.10*(tia(p,18.,q*.15)-.5);
   vec3 b=mix(vec3(1.0,.42,.05),vec3(.78,.02,.06),smoothstep(0.,.85,r));b=mix(b,mix(vec3(1.,.72,.12),vec3(.95,.10,.08),smoothstep(.0,.95,r)),tia(p,22.,q*.5)*smoothstep(.03,.3,r));
   float d=length(v-vec2(1.0,3.2)),R=k*30.;vec3 c=mix(a,b,smoothstep(R,R-.25,d));c+=vec3(1.,.85,.45)*exp(-abs(d-R)*1.6)*(1.-smoothstep(.75,1.,k))*step(.001,k);gl_FragColor=vec4(c,1.);}`}));NEN.position.z=-9;the.add(NEN);
  SAN_=new T.Mesh(new T.PlaneGeometry(70,40),sk.vatSan({color:'#1c2c44'},.6));SAN_.rotation.x=-PI/2;SAN_.position.z=2;SAN_.receiveShadow=true;the.add(SAN_);sk.datSan(SAN_);
  sk.chinh.intensity=2.3;sk.troi.intensity=.7;sk.vien.intensity=2;sk.vien2.intensity=1.3;const h=sk.sc.children.find(o=>o.isHemisphereLight);h.color.set('#fff2e6');h.groundColor.set('#8a3a30');h.intensity=.9;
  A=nhanVat('2026',2.35,{tren:'#dfe7f0',duoi:'#8ea2ba',vien:'#5d6f8a',sau:'#33415a'},giayCu,'#3a4760','#9fb0c6');the.add(A.G);
  // miếng băng cá nhân, mạng nhện
  {const g=nhom(A.cs[3].g,[.05,.25,.42],[0,0,-.5]),k=nhua('#e8b98c',{roughness:.8});M(g,new T.CapsuleGeometry(.13,.55,8,18),k,0,0,[1,1,.3]);M(g,new T.BoxGeometry(.2,.2,.05),nhua('#f6d9b8'),[0,0,.03]);const w=nhom(A.cs[0].g,[-.72,.95,.30]),m=new T.MeshBasicMaterial({color:'#f2f6ff',transparent:true,opacity:.75});for(let i=0;i<5;i++){const a=-i/4*PI/2;const o=M(w,new T.CylinderGeometry(.008,.008,.8,6),m,[Math.cos(a)*.4,Math.sin(a)*.4,0],[0,0,a+PI/2]);o.castShadow=false}for(const r of[.25,.45,.66])M(w,new T.TorusGeometry(r,.008,6,24,PI/2),m,0,[0,0,-PI/2]).castShadow=false}
  B=nhanVat('2027',2.45,{tren:'#fff6c9',duoi:'#ffb31f',vien:'#e0182f',sau:'#8d0a1c'},()=>{const g=giayAura({});g.scale.setScalar(.98);return g},'#c4102a','#ffc63a');the.add(B.G);
  {const g=KINH=nhom(B.than,[0,0,0]),m=nhua('#0e0b12',{roughness:.05,envMapIntensity:2.5}),v=new T.MeshStandardMaterial({color:'#ffc94f',metalness:1,roughness:.2,envMapIntensity:1.6});for(const e of[-1,1]){const s=new T.Shape,w=.50,h=.34;s.moveTo(-w,h);s.lineTo(w,h);s.quadraticCurveTo(w,-h*.9,w*.25,-h);s.lineTo(-w*.25,-h);s.quadraticCurveTo(-w,-h*.9,-w,h);const q=nhom(g,[e*.56,0,0]);M(q,new T.ExtrudeGeometry(s,{depth:.10,bevelEnabled:true,bevelThickness:.05,bevelSize:.07,bevelSegments:5,curveSegments:16}),v,[0,0,-.08]);M(q,new T.ExtrudeGeometry(s,{depth:.10,bevelEnabled:true,bevelThickness:.04,bevelSize:.02,bevelSegments:4,curveSegments:16}),m);const o=M(q,new T.PlaneGeometry(.10,.42),new T.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.85}),[-.14,.08,.155],[0,0,-.5]);o.castShadow=false}M(g,new T.BoxGeometry(.25,.10,.1),v,[0,.22,.04])}
  // bụp
  {SAO=nhom(the);const sa=(n,a,b,lech)=>{const s=new T.Shape;for(let i=0;i<n*2;i++){const g=i/n/2*V2+lech,r=i%2?b:a*(.86+.28*rnd(i+3));s[i?'lineTo':'moveTo'](Math.cos(g)*r*1.25,Math.sin(g)*r)}s.closePath();return new T.ExtrudeGeometry(s,{depth:.12,bevelEnabled:true,bevelThickness:.04,bevelSize:.04,bevelSegments:3})},ph=c=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.55,roughness:.6});M(SAO,sa(13,2.9,1.95,0),ph('#e0182f'),[0,0,-.3]);M(SAO,sa(13,2.55,1.70,.1),ph('#ffd028'),[0,0,-.12]);M(SAO,sa(11,1.95,1.45,.3),ph('#fffbe8'),[0,0,.06]);let x=0;const Z=1.25,g=nhom(SAO,[0,-.42,.28],[0,0,.10]);for(const c of'BỐP!'){const w=F.data.glyphs[c].ha/F.data.resolution*Z;for(const[v,d,z,m]of[[.02,.16,.06,nhua('#ff2f45',{emissive:'#ff2f45',emissiveIntensity:.35})],[.10,.14,-.12,nhua('#2a0710')]])M(g,new TextGeometry(c,{font:F,size:Z,depth:d,curveSegments:10,bevelEnabled:true,bevelThickness:.03,bevelSize:v,bevelSegments:3}),m,[x-1.95,0,z]);x+=w+.06}}
  // giấy vụn bung ra từ chỗ trúng đòn rồi rơi lả tả
  GIAY=new T.InstancedMesh(new T.PlaneGeometry(.17,.27,1,3),new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.4,envMapIntensity:1.2}),230);for(let i=0;i<230;i++)GIAY.setColorAt(i,C(['#ffd23f','#ffffff','#ff4f6d','#35c9ff','#ffb21f','#ff8ac2'][i%6]));GIAY.frustumCulled=false;GIAY.castShadow=true;the.add(GIAY);
  BUI=new T.InstancedMesh(cau(14,10),nhua('#fff3e2',{roughness:1,transparent:true,opacity:.9}),26);BUI.frustumCulled=false;BUI.castShadow=false;the.add(BUI);
  DAY=ong(.085,nhua('#ffd23f',{roughness:.5}),60,14);the.add(DAY)}
const X=new T.Matrix4,Q=new T.Quaternion,U=new T.Euler,S3=V(1,1,1);
function dat(t){
  // thời gian khựng: mọi thứ bay đều tính theo u
  const u=t<DA?t-DA:Math.max(0,t-DA-KET),sau=t>=DA,kh=sau&&t<DA+KET?1:0,rung=sau?Math.exp(-(t-DA)*6):0;
  NEN.material.uniforms.k.value=sau?cl(.035+ra(u/.55)*.97)*(u>0||kh?1:0):0;NEN.material.uniforms.q.value=t;SAN_.material.color.set('#1c2c44').lerp(C('#b3121f'),sau?em(u/.3):0);
  // ----- 2026: ngủ gật, nghe tiếng thì liếc sang, trúng đòn rã ra bốn số
  const g=em((t-.62)/.16),ho=.05*Math.sin(t*4.2);
  A.dat({lx:g*.9,ly:g*.3,mi:sau?0:mix(.72+.10*Math.sin(t*4.2),.02,g),ch:[[-1.15,-2.62,.1],[1.15,-2.62,.1]],ta:[[-4.35,-1.05+ho,.3],[4.35,-1.05+ho,.3]]});
  A.G.position.set(-2.35,2.62*.84,0);A.G.scale.setScalar(.84);A.than.position.set(0,ho*.6+(g&&!sau?.16*Math.sin(em((t-.62)/.28)*PI):0),0);A.than.rotation.z=mix(.035*Math.sin(t*2.1),-.03,g);A.than.scale.set(sau?.80:1-.02*ho,sau?1.13:1+.03*ho,1);
  const bay=[[-13,7,-2,5,-3,7],[-16,11,3,-6,5,8],[-12,15,7,7,6,-5],[-7,10,44,-5,8,6]];
  A.cs.forEach((o,i)=>{const b=bay[i],d=Math.max(0,u-(3-i)*.018);if(!o.p0){o.p0=o.g.position.clone();o.r0=o.g.rotation.z}if(!sau||u<=0){o.g.position.copy(o.p0);o.g.rotation.set(0,0,o.r0);if(kh)o.g.position.x-=.10*(i+1)*.4}else{o.g.position.set(o.p0.x+b[0]*d/.8,o.p0.y+b[1]*d-9*d*d,o.p0.z+b[2]*d);o.g.rotation.set(b[3]*d,b[4]*d,o.r0+b[5]*d)}});
  A.G.visible=u<1.15;
  // mắt, tay, chân của 2026 văng theo cụm
  {const d=Math.max(0,u);[...A.chan,...A.tay].forEach((c,i)=>{if(u>0){c.o.visible=false;c.g.position.x+=(-9-3*rnd(i))*d;c.g.position.y+=(6+8*rnd(i+4))*d-12*d*d;c.g.position.z+=(rnd(i+8)*12-2)*d;c.g.rotation.x+=d*9;c.g.rotation.z+=d*(7-i*3)}else c.o.visible=true})}
  A.than.children.forEach(c=>{if(c.isGroup&&!A.cs.some(o=>o.g==c)&&!A.chan.some(o=>o.g==c)&&!A.tay.some(o=>o.g==c)){if(!c.p0)c.p0=c.position.clone();const d=Math.max(0,u);c.position.set(c.p0.x-9*d,c.p0.y+11*d-10*d*d,c.p0.z+6*d);c.rotation.z=d*6}});
  // ----- 2027: bay đá từ phải sang, xoay người đáp xuống, tạo dáng, cầm dây kéo
  const dap=.50,Yd=2.66;let x,y,r,p;
  if(!sau||u<=0){const k=cl((t-.98)/(DA-.98));x=mix(15.5,5.35,k*k*.35+k*.65)-(kh?.12:0);y=mix(6.4,4.45,k);r=-.42;p={lx:-.6,ly:-.5,mi:.34,cau:.30,ch:[[-4.35+(kh?.22:0),-3.05,.75,-.25,0,-1.05],[1.2,-2.0,.9,0,.5,.3]],ta:[[-3.9,1.75,.4],[4.5,1.2,.4]]}}
  else{const k=cl(u/dap),e=em(k);x=mix(5.25,0,ra(k));y=mix(4.45,Yd,k)+2.0*Math.sin(k*PI)*(1-.25*k);r=mix(-.42,0,em(k*1.1))-V2*em(k*1.05)+V2*(k>=1?1:0);const st=[[-1.25,-Yd,.15,0,0,0],[1.25,-Yd,.15,0,0,0]];p={lx:mix(-.6,0,e),ly:mix(-.5,-.1,e),mi:mix(.34,.42,e),cau:.22*(1-e),ch:[[-4.13,-3.05,.75,-.25,0,-1.05],[1.2,-2.0,.9,0,.5,.3]].map((a,i)=>a.map((q,j)=>mix(q,st[i][j],e))),ta:[[mix(-3.9,-4.35,e),mix(1.75,1.35,e),.5],[mix(4.5,4.30,e),mix(1.2,-.70,e),.5]]}}
  const v=u-dap;let sq=0;if(v>0){sq=-.34*Math.exp(-v*7)*Math.cos(v*17)}
  // kéo: mép tấm tính theo toạ độ thế giới
  const ke=em((t-3.15)/.38),W=8.04,mp=MEP(t),mx=-W+mp*2*W;
  if(ke>0){const gx=mx-6.25,x1=-Math.log(1+Math.exp(-gx*1.6))/1.6;x+=x1*(t>3.5?1:0);const di=-x*1.15,keo=Math.sin(em((t-3.55)/3.35)*V2*3),b=[0,PI].map(f=>{const a=di*2+f;return[Math.sin(a)*.55,Math.max(0,Math.cos(a))*.5]}),dc=em((-x)/.6);
    r=mix(r,.17+.05*keo,ke);p.lx=mix(p.lx,.75-1.5*dc,ke);p.ly=0;p.ch=p.ch.map((c,i)=>{const X0=[-1.45,1.15][i]+b[i][0]*dc,Y0=-Yd+b[i][1]*dc;const s=Math.sin(-r),k=Math.cos(-r),yy=Y0;return[mix(c[0],X0*k-yy*s*1.0-.0,ke),mix(c[1],X0*s+yy*k,ke),c[2],0,0,mix(0,-r,ke)]});p.ta=[[mix(p.ta[0][0],1.1,ke),mix(p.ta[0][1],-.55,ke),mix(p.ta[0][2],1.25,ke)],[mix(p.ta[1][0],2.6,ke),mix(p.ta[1][1],-.35,ke),mix(p.ta[1][2],1.15,ke)]]}
  B.G.visible=t>.95;B.G.position.set(x,y,.3);B.G.scale.setScalar(u<=0?.84:mix(.84,1,em(u/dap)));B.G.rotation.set(0,0,r);B.dat(p);B.than.scale.set(1-sq*.5,1+sq,1);B.than.position.y=-(v>0?-sq*-Yd:0)*1;B.than.position.y=sq*Yd*.5;
  // kính rơi xuống
  {const k=cl((t-2.22)/.26),w=t-2.48;KINH.visible=t>2.2;KINH.position.set(0,B.cap/2+.34+(1-k*k)*6+(w>0?.16*Math.abs(Math.sin(w*11))*Math.exp(-w*7):0),.62);KINH.rotation.set(0,0,(1-k)*1.2+(w>0?.10*Math.sin(w*16)*Math.exp(-w*5):0))}
  // dây: từ hai tay tới mép tấm
  {DAY.visible=ke>.05;if(DAY.visible){B.G.updateMatrixWorld(true);const a=V();B.tay[0].g.getWorldPosition(a);const c=V();B.tay[1].g.getWorldPosition(c);const dx=c.clone().sub(a).normalize(),e=V(Math.max(mx+1.2,c.x+1)+(1-ke)*6,3.75,1.0);DAY.dat(a.clone().addScaledVector(dx,-.5),c.clone().lerp(a,-.25),e)}}
  // BỐP!
  {const k=t-DA,s=k<0?0:ra(k/.07)*(1+.18*nay(k-.07,7,8))*(1-em((k-.46)/.14));SAO.visible=s>.01;SAO.scale.setScalar(Math.max(.001,s*.80));SAO.position.set(-3.5,5.75,1.6);SAO.rotation.z=.08*nay(k,9,6)}
  for(let i=0;i<230;i++){const n=i<150,d=n?u:u-.3-rnd(i+900)*1.2;if(d<=0){X.makeScale(0,0,0);GIAY.setMatrixAt(i,X);continue}const a=rnd(i)*V2,s=3+11*Math.sqrt(rnd(i+300)),q=(1-Math.exp(-2.6*d))/2.6;let px,py,pz;if(n){px=.9+Math.cos(a)*s*q*1.25;py=3.2+Math.sin(a)*s*q+2.5*q-1.15*d*d*.55-.75*d;pz=1+(rnd(i+500)-.3)*9*q}else{px=(rnd(i+500)-.5)*19;py=9.6-1.9*d;pz=-3+5*rnd(i+700)}px+=.25*Math.sin(d*3+i);if(py<.03)py=.03;const ng=py<=.03;U.set(ng?PI/2:d*(3+4*rnd(i+9))+i,ng?0:d*(2+3*rnd(i+19)),i);X.compose(V(px,py,pz),Q.setFromEuler(U),S3);GIAY.setMatrixAt(i,X)}GIAY.instanceMatrix.needsUpdate=true;
  // bụi chân lúc đáp
  for(let i=0;i<26;i++){const d=v-.0;if(d<=0||d>.42){X.makeScale(0,0,0)}else{const e=i%2?1:-1,s=(.14+.26*rnd(i))*Math.sin(Math.pow(d/.42,.45)*PI);X.compose(V(e*(1.3+(1.2+3.2*rnd(i+4))*ra(d/.6)),.12+.55*rnd(i+7)*d/.5,.2+(rnd(i+11)-.4)*2.4),Q.identity(),V(s,s,s))}BUI.setMatrixAt(i,X)}BUI.instanceMatrix.needsUpdate=true;
  const gan=em(t/1.2)*.9-(sau?ra(u/.5)*.9:0),sh=rung*.30;return{vi:[Math.sin(t*71)*sh,3.95+Math.cos(t*83)*sh,25],nhin:[Math.sin(t*71)*sh*.8,3.75+Math.cos(t*83)*sh*.8,0],fov:20.5-gan*1.6-(kh?.9:0),khau:.07}}
window.suKien={};window.seek=(t,n=0,so=0)=>sk.chup(t+.15,n||12,dat,.5/30,so);
window.ready=(async()=>{sk=sanLed({...(window.NHO?{w:960,h:540}:{w:1920,h:1080}),san:0});F=await taiPhong('phong/dela.ttf','Dela');the=new T.Group;sk.sc.add(the);canh();seek(0,1)})();
