// Dựng video ra mắt app từ ảnh chụp màn hình. Điện thoại 3D có ánh sáng, phản chiếu và bóng thật (three.js, giấy phép MIT).
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const P=window.DU_AN,W=1080,H=1920,U=100;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const out=k=>1-Math.pow(1-cl(k),4),io=k=>(k=cl(k))<.5?8*k**4:1-Math.pow(-2*k+2,4)/2;
const load=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>j(Error('thiếu ảnh '+u));i.src=u});
const rr=(w,h,r)=>{const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const flat=(w,h,r)=>{const g=new T.ShapeGeometry(rr(w,h,r),24),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return g};
const re=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});re.setSize(W,H);re.setPixelRatio(1);re.shadowMap.enabled=true;re.shadowMap.type=T.VSMShadowMap;re.toneMapping=T.ACESFilmicToneMapping;
document.getElementById('gl').append(re.domElement);
const sc=new T.Scene,cam=new T.PerspectiveCamera(28,W/H,1,200);cam.position.z=H/U/2/Math.tan(14*Math.PI/180);
sc.environment=new T.PMREMGenerator(re).fromScene(new RoomEnvironment,.03).texture;sc.environmentIntensity=.75;
const sun=new T.DirectionalLight('#fff',2.4);sun.position.set(-9,15,24);sun.castShadow=true;Object.assign(sun.shadow.camera,{left:-15,right:15,top:18,bottom:-18,near:1,far:70});sun.shadow.mapSize.set(1024,1024);sun.shadow.radius=9;sun.shadow.blurSamples=14;sun.shadow.bias=-.0006;sc.add(sun);
const wall=new T.Mesh(new T.PlaneGeometry(60,60),new T.ShadowMaterial({opacity:P.bong||.34}));wall.position.z=-3.2;wall.receiveShadow=true;sc.add(wall);
const ph=new T.Group;sc.add(ph);const PW=3.9,PH=8.44;
const body=new T.Mesh(new T.ExtrudeGeometry(rr(PW+.08,PH+.08,.58),{depth:.22,bevelEnabled:true,bevelThickness:.09,bevelSize:.09,bevelSegments:8,curveSegments:24}),new T.MeshStandardMaterial({color:P.may||'#22262a',metalness:.95,roughness:.24}));body.position.z=-.33;body.castShadow=true;ph.add(body);
const bez=new T.Mesh(flat(PW+.1,PH+.1,.58),new T.MeshBasicMaterial({color:'#050505'}));bez.position.z=-.012;ph.add(bez);
const cv=document.createElement('canvas');cv.width=780;cv.height=1688;const cx=cv.getContext('2d'),tex=new T.CanvasTexture(cv);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=8;
const scr=new T.Mesh(flat(PW-.12,PH-.12,.5),new T.MeshBasicMaterial({map:tex,toneMapped:false}));scr.position.z=.004;ph.add(scr);
const glass=new T.Mesh(flat(PW-.12,PH-.12,.5),new T.MeshPhysicalMaterial({color:'#000',transparent:true,opacity:.09,roughness:.04,metalness:0,envMapIntensity:3,blending:T.AdditiveBlending,depthWrite:false}));glass.position.z=.02;ph.add(glass);
const isl=new T.Mesh(flat(1.12,.32,.16),new T.MeshBasicMaterial({color:'#000'}));isl.position.set(0,PH/2-.36,.012);ph.add(isl);
const ring=new T.Mesh(new T.CircleGeometry(.34,40),new T.MeshBasicMaterial({color:P.cham||'#fff',transparent:true,toneMapped:false,depthTest:false}));ring.renderOrder=5;ph.add(ring);
// Kính râm điểm ảnh, ghép từ khối lập phương
const kinh=new T.Group;ph.add(kinh);kinh.visible=false;if(P.kinh){['1111111111111111111','0112211100011221110','0112111100011211110','0011111000001111100'].forEach((r,y)=>[...r].forEach((c,x)=>{if(c=='0')return;const u=.25,m=new T.Mesh(new T.BoxGeometry(u,u,.3),new T.MeshStandardMaterial({color:c=='2'?'#ffffff':'#0b0b0e',roughness:.3,emissive:c=='2'?'#ffffff':'#000',emissiveIntensity:.6}));m.position.set((x-9)*u,-y*u,0);m.castShadow=true;kinh.add(m)}))}
const IM={},cards=[];let shown;
function screen(n){if(n===shown)return;shown=n;const top=P.thanh(n);cx.fillStyle=top.nen;cx.fillRect(0,0,780,108);cx.fillStyle=top.chu;cx.font='600 32px "Bricolage Grotesque"';cx.textAlign='center';cx.fillText(top.gio||P.gio||'9:41',112,66);cx.fillRect(640,42,44,22);cx.fillRect(686,48,5,10);cx.drawImage(IM[n],0,108,780,1580);tex.needsUpdate=true}
const at=(L,t)=>{let i=0;while(i+1<L.length&&t>=L[i+1].t)i++;return i};
const K=['x','y','z','s','rx','ry','rz'],D={x:0,y:0,z:0,s:1.5,rx:0,ry:0,rz:0};
const nay=k=>{k=cl(k);const n=7.5625,d=2.75;return k<1/d?n*k*k:k<2/d?n*(k-=1.5/d)*k+.75:k<2.5/d?n*(k-=2.25/d)*k+.9375:n*(k-=2.625/d)*k+.984375},bat=k=>(k=cl(k),1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2)),EZ={nay,bat,io,em:k=>(k=cl(k),k*k*(3-2*k))};
function pose(t){const L=P.canh,i=at(L,t),nx=L[i+1],o={},w=c=>[c.t-(c.som??.28),c.d||.72];let A,B,k;
  if(nx&&t>w(nx)[0]){A=L[i].may;B=nx.may;const[s,d]=w(nx);k=EZ[nx.ease||'io']((t-s)/d)}
  else if(i){A=L[i-1].may;B=L[i].may;const[s,d]=w(L[i]);k=EZ[L[i].ease||'io']((t-s)/d)}
  else{A={...L[0].may,...P.vao};B=L[0].may;k=(P.vao_ease?EZ[P.vao_ease]:out)(t/(P.vao_d||1.1))}
  for(const q of K)o[q]=mix(A[q]??D[q],B[q]??D[q],k);
  const c=L[i],e=c.toi;if(e){const u=(t-c.t)/((nx?nx.t:P.dai)-c.t);for(const q of K)if(q in e)o[q]+=e[q]*u}
  const l=P.lac??1;o.ry+=Math.sin(t*.9)*.035*l;o.rx+=Math.cos(t*.7)*.02*l;
  if(c.rung){const u=c.rung*cl((t-c.t)/2.6);o.x+=Math.sin(t*71)*.22*u;o.y+=Math.sin(t*83+1)*.16*u;o.rz+=Math.sin(t*64+2)*.05*u}return o}
window.seek=t=>{const c=P.canh[at(P.canh,t)],p=pose(t);ph.position.set(p.x,p.y,p.z);ph.scale.setScalar(p.s);ph.rotation.set(p.rx,p.ry,p.rz);
  screen(P.man[at(P.man,t)].a);sc.environmentRotation.y=(P.xoay_sang||0)*t;
  if(P.kinh){const g=P.kinh,k=(t-g.t)/.55;kinh.visible=k>0;kinh.position.set(g.x||0,g.y+(1-nay(k))*9,.35);kinh.rotation.z=(1-cl(k))*1.4+(g.nghieng||0)}
  ring.visible=false;for(const h of P.cham_tay||[]){const k=(t-h.t)/.42;if(k>-.35&&k<1){ring.visible=true;ring.position.set((h.x/390-.5)*(PW-.12),(.5-(h.y+54)/844)*PH,.06);ring.scale.setScalar(k<0?1.5+k*-1.6:mix(.75,1.9,out(k)));ring.material.opacity=k<0?.55*(1+k/.35):.6*(1-k)}}
  for(const m of cards){const d=m.d,k=(t-d.t)/d.d;m.visible=k>0&&k<1;if(!m.visible)continue;if(d.bat){const f=d.roi?cl((t-d.roi)/.9):0;m.scale.setScalar(bat((t-d.t)/.28));m.position.set(d.toi[0],d.toi[1]-26*f*f,d.toi[2]);m.rotation.set(0,Math.sin(t*3+d.t*9)*.12,d.q1[2]+Math.sin(t*5+d.t*5)*.04+f*f*2.2*(d.toi[0]>0?1:-1));continue}const e=d.dung?out(k*d.d/.9):k;for(const[i,q]of[[0,'x'],[1,'y'],[2,'z']])m.position[q]=mix(d.tu[i],d.toi[i],e)+(d.vong&&i==1?Math.sin(k*Math.PI)*d.vong:0);m.rotation.set(mix(d.q0[0],d.q1[0],e)+Math.sin(t*2+d.t*7)*.05,mix(d.q0[1],d.q1[1],e),mix(d.q0[2],d.q1[2],e))}
  const bi=at(P.canh,t),bg=document.getElementById('bg'),wp=document.getElementById('wipe'),k=out((t-c.t)/.45);bg.style.background=(P.canh[bi-1]||c).nen;wp.style.background=c.nen;if(P.kieu=='mo'){wp.style.clipPath='none';wp.style.opacity=EZ.em((t-c.t+.1)/1.2)}else if(c.cat)wp.style.clipPath='none';else wp.style.clipPath=`inset(${(1-k)*100}% 0 0 0)`;
  document.querySelectorAll('.h').forEach(e=>{const d=e.D,on=t>=d.t&&t<d.den;e.style.visibility=on?'visible':'hidden';if(!on)return;const x=out((d.den-t)/(P.kieu=='mo'?.6:.16));e.style.opacity=x;[...e.querySelectorAll('.w>i')].forEach((w,j)=>{if(P.kieu=='mo'){const q=EZ.em((t-d.t-j*.13)/1.1);w.style.opacity=q;w.style.transform=`translateY(${(1-q)*26}px)`;w.parentNode.style.overflow='visible';return}if(P.kieu=='lay'){const q=bat((t-d.t-.04-j*.08)/.3);w.parentNode.style.overflow='visible';w.style.transform=`scale(${Math.max(0,q)}) rotate(${(1-q)*-14}deg)`;return}const q=out((t-d.t-.05-j*.07)/.5);w.style.transform=`translateY(${(1-q)*112}%)`})});
  document.getElementById('note').style.color=c.ghi||'#fff';re.render(sc,cam)};
window.nhanh=t=>P.mau_deu?P.mau_deu(t):P.kieu=='mo'?1:P.kieu=='lay'&&(P.canh[at(P.canh,t)].rung||Math.abs(t-(P.kinh?P.kinh.t:-9)-.2)<.3)?3:P.canh.some(c=>c.t>0&&t>c.t-.2&&t<c.t+.34)||t<.55?6:(P.nhanh||[]).some(([a,b])=>t>=a&&t<b)?4:1;
window.ready=(async()=>{const F=P.phong||{ten:'Bricolage Grotesque',css:'Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800'};{const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+F.css+'&family=Bricolage+Grotesque:opsz,wght@12..96,600&display=block';const w=new Promise((r,j)=>{l.onload=r;l.onerror=()=>j(Error('thiếu phông'))});document.head.append(l);await w;document.body.style.fontFamily=`"${F.ten}"`;if(F.them){const s=document.createElement('style');s.textContent=F.them;document.head.append(s)}await Promise.all(['ĐêmTết ngày','ưởễệ'].flatMap(x=>[400,600,800].map(g=>document.fonts.load(`${g} 40px "${F.ten}"`,x))))}await Promise.all([...new Set(P.man.map(m=>m.a))].map(async n=>IM[n]=await load(P.anh+n+'.jpg')));
  for(const d of P.manh||[]){const i=await load(P.anh+d.a+'.png'),x=new T.Texture(i);x.colorSpace=T.SRGBColorSpace;x.anisotropy=8;x.needsUpdate=true;const w=d.w,h=w*i.height/i.width,g=new T.PlaneGeometry(w,h,16,16),q=g.attributes.position;for(let j=0;j<q.count;j++)q.setZ(j,Math.sin((q.getY(j)/h+.5)*Math.PI)*(d.cong??.18)*w/2);g.computeVertexNormals();
    const m=new T.Mesh(g,new T.MeshStandardMaterial({map:x,side:T.DoubleSide,alphaTest:.5,roughness:.9,toneMapped:false,envMap:sc.environment,envMapIntensity:.42}));m.castShadow=true;m.receiveShadow=true;m.d=d;sc.add(m);cards.push(m)}
  const lay={sau:document.getElementById('sau'),truoc:document.getElementById('truoc')};
  for(const d of P.chu){const e=document.createElement('div');e.className='h '+(d.k||'');e.D={den:99,...d};e.style.cssText=`top:${d.y}px;color:${d.mau};${d.c?`font-size:${d.c}px;`:''}`;e.innerHTML=d.v.split('|').map(l=>`<div class="l">${l.split(' ').map(w=>`<span class="w"><i>${w}</i></span>`).join(' ')}</div>`).join('');lay[d.lop||'sau'].append(e)}
  const n=document.getElementById('note');n.textContent=P.ghi;await document.fonts.ready;await Promise.all(['400 40px','600 40px','800 40px'].map(f=>document.fonts.load(f+' "Bricolage Grotesque"','ĐêmTết')));
  await new Promise(r=>setTimeout(r,200));seek(0)})();
