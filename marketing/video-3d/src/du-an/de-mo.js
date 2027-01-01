// Tập 6 "Bé Dê Rớt Vào Quả Cầu Giấc Mơ" (Lucid Dream): 120 BPM (1 nhịp = 0.5s = 30 khung), 88 nhịp = 44.0s = 2640 khung.
import {T,cl,mix,em,ra,vao,rnd,lx,kenh,san,nhua,bong,hop,taiPhong} from '../may.js';
import {deBong,lechLong} from '../de-bong.js';

const B=0.5, N=88, DAI=N*B;
const vong=t=>((t%DAI)+DAI)%DAI;
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const trong=(b,a,c)=>b>=a&&b<c;
const ss=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)};

let may, the, DE, skyMesh, skyUniforms, rimCyan, rimMag, glowLight;
let domeGroup, domeMat, ORBS=[];
let auraGroup, auraRing, auraMat, auraGems=[];
let wormGroup, wormMat, speedLines, speedData=[];
let sparkMesh, sparkData=[];
let shockRing, shockMat, prismRing, prismMat, boombox;
let clouds=[], floatStars=[], fairyLights=[];
let earL=null, earR=null, chainBell=null;
let KN;

const WH=(()=>{
  const pts=[];
  for(let i=0;i<=80;i++){
    const u=i/80;
    const x=Math.sin(u*Math.PI*2.5)*5.5*em(u*2);
    const y=4.0+u*42.0+Math.sin(u*Math.PI*3)*2.2;
    const z=-2.0-Math.cos(u*Math.PI*2.2)*5.0*em(u*2)+5.0*em(u*2);
    pts.push(V(x,y,z));
  }
  return {curve:new T.CatmullRomCurve3(pts), pts};
})();

const JUMP_BEATS=[2, 8, 10, 12, 14, 16, 28, 32, 40, 42, 44.5, 47, 56, 60, 72];

function dePos(b){
  if(b>=60&&b<72){
    const u=cl((b-60)/12);
    const p=WH.curve.getPointAt(u);
    const wobble=Math.sin(b*3.2)*0.45*(1-u*0.4);
    return [p.x+wobble, p.y, p.z+Math.cos(b*2.8)*0.35];
  }
  if(b>=72){
    const p72=WH.curve.getPointAt(1);
    if(b<80){
      const u=(b-72)/8;
      const arch=Math.sin(u*Math.PI)*3.8;
      return [
        mix(p72.x, 0, em(u*1.2))+Math.sin(b*1.6)*0.35,
        mix(p72.y, p72.y+4.5, ra(u))+arch*0.4,
        mix(p72.z, 0.4, em(u*1.2))
      ];
    } else {
      const u=(b-80)/8;
      const k=em(u);
      const y=mix(50.5, 11.5, Math.pow(u, 1.35));
      const x=Math.sin(u*Math.PI)*1.8*(1-u);
      const z=mix(0.4, 0.3, k);
      return [x, y, z];
    }
  }
  if(b<2){
    const u=b/2;
    const y=mix(11.5, 3.6, 1-Math.pow(1-u, 1.65));
    return [0, y, 0.3];
  }
  if(b<8){
    const u=(b-2)/6;
    const h=Math.sin(u*Math.PI)*5.4;
    return [Math.sin(u*Math.PI*2)*0.9, 3.6+h, 0.3+Math.sin(u*Math.PI)*0.6];
  }
  if(b<16){
    const hops=[[8,0,3.6,0.3],[10,-1.8,4.0,0.8],[12,1.8,4.2,0.7],[14,-1.2,4.4,1.0],[16,0,4.6,0.4]];
    let idx=0;while(idx<hops.length-2&&b>=hops[idx+1][0])idx++;
    const a=hops[idx], c=hops[idx+1];
    const u=(b-a[0])/(c[0]-a[0]);
    const arc=Math.sin(u*Math.PI)*(idx===2?3.6:2.4);
    return [mix(a[1],c[1],em(u)), mix(a[2],c[2],u)+arc, mix(a[3],c[3],em(u))];
  }
  if(b<24){
    const u=(b-16)/8;
    const baseY=mix(4.6, 8.6, em(u));
    return [Math.sin(u*Math.PI*2)*2.1, baseY+Math.sin(u*Math.PI*4)*0.75, 0.4+Math.cos(u*Math.PI*2)*0.85];
  }
  if(b<32){
    const u=(b-24)/8;
    if(u<0.5){
      const k=u*2;
      return [Math.sin(k*Math.PI)*2.4, mix(8.6, 6.2, em(k))+Math.sin(k*Math.PI)*2.2, 0.4+Math.sin(k*Math.PI)*1.1];
    } else {
      const k=(u-0.5)*2;
      return [Math.sin(k*Math.PI*2)*1.6, 6.2+Math.sin(k*Math.PI*2)*0.65, 0.5+Math.cos(k*Math.PI)*0.4];
    }
  }
  if(b<40){
    return [Math.sin(b*Math.PI)*0.55, 6.2+Math.abs(Math.sin(b*Math.PI))*0.7, 0.5];
  }
  if(b<48){
    const pts=[[40,0,6.2,0.5],[42,-2.2,3.4,0.9],[44.5,2.1,3.6,0.8],[47,-1.5,3.5,1.1],[48,0,4.2,0.6]];
    let idx=0;while(idx<pts.length-2&&b>=pts[idx+1][0])idx++;
    const a=pts[idx], c=pts[idx+1];
    const u=(b-a[0])/(c[0]-a[0]);
    return [mix(a[1],c[1],u), mix(a[2],c[2],u)+Math.sin(u*Math.PI)*2.8, mix(a[3],c[3],u)];
  }
  if(b<56){
    const u=(b-48)/8;
    const ang=u*Math.PI*4;
    const rad=mix(1.8, 0.25, em(u));
    return [Math.cos(ang)*rad, mix(4.2, 3.5, em(u))+Math.sin(b*3.5)*0.45, 0.5+Math.sin(ang)*rad*0.5];
  }
  const crouch=b>59.0?-0.45*em((b-59.0)/0.8):0;
  return [Math.sin(b*2)*0.06, 4.35+crouch, 0.85];
}

function auraValue(b){
  if(b<4)return 0;
  if(b<8)return Math.round(mix(0, 180, em((b-4)/3.5)));
  if(b<16)return Math.round(mix(180, 1500, em((b-8)/7.5)));
  if(b<24)return Math.round(mix(1500, 3500, em((b-16)/7.5)));
  if(b<32)return Math.round(mix(3500, 9999, em((b-24)/7.5)));
  if(b<40)return Math.round(mix(9999, 15000, em((b-32)/6.5)));
  if(b<48)return Math.round(mix(15000, 300, Math.pow(cl((b-40)/7.5), 0.7)));
  if(b<56)return Math.round(mix(300, 40, em((b-48)/7.5)));
  if(b<60)return 0;
  if(b<72)return Math.round(mix(0, 88000, Math.pow(cl((b-60)/12), 2.2)));
  if(b<75.5)return Math.round(mix(88000, 1000000, ra((b-72)/3.2)));
  if(b<82)return 1000000;
  return 0;
}

function taoKenh(){
  const landingPulse=(b,amp=1)=>{
    let s=0;
    for(const jb of JUMP_BEATS){
      const d=b-jb;
      if(d>=0&&d<0.55)s+=amp*Math.exp(-d*12)*Math.cos(d*26);
    }
    return s;
  };
  const daImp=JUMP_BEATS.map(jb=>[jb*B, -8.5]);
  KN=kenh(DAI, {
    sq:{p:b=>{const bb=b/B;if(bb>=59&&bb<60)return -0.35;if(bb>=56&&bb<59)return -0.22;return landingPulse(bb,-0.32)},f:5.2,z:.36,da:daImp},
    ear:{p:b=>{const bb=b/B;const vy=(dePos(bb+0.05)[1]-dePos(bb-0.05)[1])*10;return cl(-vy*0.08, -0.75, 0.75)},f:4.2,z:.28},
    chain:{p:b=>{const bb=b/B;const vy=(dePos(bb+0.05)[1]-dePos(bb-0.05)[1])*10;return cl(-vy*0.09, -0.6, 0.8)},f:3.6,z:.25},
    ao:{p:b=>{const bb=b/B;const vy=(dePos(bb+0.05)[1]-dePos(bb-0.05)[1])*10;return cl(-vy*0.1, -0.5, 0.9)},f:4.0,z:.32},
    fov:{p:b=>{
      const bb=b/B;
      if(trong(bb,56,59.5))return 24;
      if(trong(bb,60,72))return 38+Math.sin(bb*1.8)*3.0;
      if(trong(bb,72,74.5))return 44-em((bb-72)/2.5)*14;
      if(trong(bb,40,42))return 34;
      return 28;
    },f:3.8,z:.55}
  });
}

function makeFaceTex(mode){
  const c=document.createElement('canvas');c.width=256;c.height=256;const x=c.getContext('2d');
  x.clearRect(0,0,256,256);
  for(const sx of [-1,1]){
    const g=x.createRadialGradient(128+sx*62,154,6,128+sx*62,154,32);
    g.addColorStop(0,'rgba(255,75,145,0.85)');g.addColorStop(1,'rgba(255,75,145,0)');
    x.fillStyle=g;x.beginPath();x.arc(128+sx*62,154,32,0,6.283);x.fill();
  }
  x.strokeStyle='#2b0e24';x.fillStyle='#2b0e24';x.lineCap='round';x.lineWidth=14;
  if(mode===0){
    for(const sx of [-1,1]){
      x.beginPath();x.arc(128+sx*42,114,22,0,6.283);x.fill();
      x.fillStyle='#fff';x.beginPath();x.arc(128+sx*42-7,106,8.5,0,6.283);x.fill();
      x.beginPath();x.arc(128+sx*42+8,121,4.5,0,6.283);x.fill();
      x.fillStyle='#2b0e24';
    }
    x.beginPath();x.arc(128,136,15,0.15*Math.PI,0.85*Math.PI);x.stroke();
  } else if(mode===1){
    for(const sx of [-1,1]){
      x.beginPath();x.arc(128+sx*38,124,16,Math.PI*1.12,Math.PI*1.88);x.stroke();
    }
    x.beginPath();x.arc(128,140,13,0.15*Math.PI,0.85*Math.PI);x.stroke();
  } else {
    for(const sx of [-1,1]){
      x.fillStyle='#fff';x.beginPath();x.arc(128+sx*38,118,20,0,6.283);x.fill();
      x.stroke();
      x.fillStyle='#3d1d35';x.beginPath();x.arc(128+sx*38,118,9,0,6.283);x.fill();
      x.fillStyle='#fff';x.beginPath();x.arc(128+sx*38-3,114,3.5,0,6.283);x.fill();
    }
    x.fillStyle='#ff5e8e';x.beginPath();x.ellipse(128,154,11,14,0,0,6.283);x.fill();x.stroke();
  }
  const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;return tex;
}

function taoSky(){
  skyUniforms={uTime:{value:0}, uWorm:{value:0}, uZero:{value:0}, uPayoff:{value:0}};
  const vsh=[
    'varying vec3 vDir;',
    'void main(){ vDir=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }'
  ].join('\n');
  const fsh=[
    'varying vec3 vDir;',
    'uniform float uTime, uWorm, uZero, uPayoff;',
    'float hash(vec3 p){p=fract(p*0.3183099+0.1);p*=17.0;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}',
    'float noise(vec3 x){',
    '  vec3 i=floor(x), f=fract(x); f=f*f*(3.0-2.0*f);',
    '  return mix(mix(mix(hash(i+vec3(0,0,0)),hash(i+vec3(1,0,0)),f.x),',
    '                 mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),',
    '             mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),',
    '                 mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);',
    '}',
    'float fbm(vec3 p){ float v=0.0, a=0.5; for(int i=0;i<4;i++){v+=a*noise(p); p=p*2.02+vec3(1.7,-1.2,0.9); a*=0.5;} return v; }',
    'void main(){',
    '  vec3 d=normalize(vDir); float y=d.y*0.5+0.5; float t=uTime*0.22;',
    '  float n1=fbm(d*2.8+vec3(t,-t*0.7,t*0.5));',
    '  float n2=fbm(d*5.2+vec3(-t*1.1,n1*1.8,t*0.8));',
    '  vec3 cBot=vec3(0.95,0.58,0.75);',
    '  vec3 cMid=vec3(0.84,0.60,0.95);',
    '  vec3 cTop=vec3(0.45,0.54,0.92);',
    '  vec3 col=mix(cBot,cMid,smoothstep(0.15,0.58,y));',
    '  col=mix(col,cTop,smoothstep(0.55,0.95,y));',
    '  col=mix(col,vec3(1.0,0.42,0.80),smoothstep(0.38,0.76,n1)*0.48);',
    '  col=mix(col,vec3(0.32,0.85,0.98),smoothstep(0.48,0.82,n2)*0.42);',
    '  col=mix(col,vec3(1.0,0.78,0.45),smoothstep(0.62,0.88,n1*n2*1.9)*0.32);',
    '  vec3 wCol=mix(vec3(0.24,0.12,0.52),vec3(0.82,0.22,0.72),n1);',
    '  wCol=mix(wCol,vec3(0.12,0.82,0.98),smoothstep(0.45,0.78,n2)*0.65);',
    '  col=mix(col,wCol,uWorm*0.78);',
    '  col=mix(col,vec3(0.38,0.30,0.54),uZero*0.55);',
    '  col+=vec3(0.20,0.14,0.24)*uPayoff*smoothstep(0.3,0.85,n2);',
    '  vec3 st=floor(d*42.0); float sh=hash(st);',
    '  if(sh>0.94){ vec3 f=fract(d*42.0)-0.5; float tw=0.55+0.45*sin(uTime*4.5+sh*90.0); col+=vec3(1.15,1.05,1.25)*smoothstep(0.24,0.02,length(f))*tw*(0.9+uWorm*0.8+uPayoff*0.6); }',
    '  gl_FragColor=vec4(col,1.0);',
    '}'
  ].join('\n');
  const mat=new T.ShaderMaterial({side:T.BackSide, depthWrite:false, uniforms:skyUniforms, vertexShader:vsh, fragmentShader:fsh});
  skyMesh=new T.Mesh(new T.SphereGeometry(95, 48, 32), mat);
  skyMesh.frustumCulled=false;
  may.sc.add(skyMesh);
}

function taoCanh(){
  const cloudMat1=nhua('#ffb8de',{roughness:.75,emissive:'#ff6ec4',emissiveIntensity:.14});
  const cloudMat2=nhua('#c8b6ff',{roughness:.75,emissive:'#8c6bff',emissiveIntensity:.16});
  const cloudGeo=new T.SphereGeometry(1,24,18);
  for(let i=0;i<16;i++){
    const g=new T.Group, mat=i%2?cloudMat1:cloudMat2;
    for(let j=0;j<4;j++){
      const m=new T.Mesh(cloudGeo,mat), r=1.4+rnd(i*13+j)*1.5;
      m.scale.set(r*1.3,r*0.75,r*0.9);
      m.position.set((j-1.5)*1.3, Math.sin(j*2)*0.4, (rnd(i*7+j)-0.5)*0.9);
      g.add(m);
    }
    const ang=i/16*6.2832+0.3, dist=13+rnd(i+5)*14, y=-2+rnd(i+19)*48;
    g.position.set(Math.cos(ang)*dist, y, Math.sin(ang)*dist-6);
    the.add(g);
    clouds.push({g, baseY:y, ang, dist, spd:0.3+rnd(i)*0.5});
  }
  const starGeo=new T.OctahedronGeometry(0.45,0);
  const starColors=['#ff7de9','#5cf2ff','#ffe066','#c792ff'];
  for(let i=0;i<36;i++){
    const col=starColors[i%4];
    const m=new T.Mesh(starGeo, new T.MeshStandardMaterial({color:col, emissive:col, emissiveIntensity:0.85, roughness:0.15, metalness:0.2}));
    const ang=rnd(i*3.1)*6.2832, dist=6.5+rnd(i*5.7)*14, y=2+rnd(i*9.3)*52;
    m.position.set(Math.cos(ang)*dist, y, Math.sin(ang)*dist-2);
    const sc=0.55+rnd(i*11)*0.95; m.scale.setScalar(sc);
    the.add(m); floatStars.push({m, baseY:y, ang, dist, sc, ph:i*1.3});
  }
  const bulbGeo=new T.SphereGeometry(0.18,12,10);
  const bulbColors=['#fff0a8','#ffb8e6','#9ef7ff'];
  for(let row=0;row<2;row++){
    for(let i=0;i<14;i++){
      const u=i/13, x=mix(-10,10,u), y=12.5+row*18-Math.sin(u*Math.PI)*2.4, z=-7.5-row*2;
      const col=bulbColors[(i+row)%3];
      const m=new T.Mesh(bulbGeo, new T.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:1.5,roughness:0.1}));
      m.position.set(x,y,z); the.add(m); fairyLights.push({m, ph:i*0.7+row});
    }
  }
  domeGroup=new T.Group;
  const floorMat=nhua('#ff8ec8',{roughness:.28,metalness:.05,emissive:'#ff55aa',emissiveIntensity:.14});
  const baseDisc=bong(new T.Mesh(new T.CylinderGeometry(4.1,3.5,1.2,48),floorMat));
  baseDisc.position.y=0.6; domeGroup.add(baseDisc);
  const dvsh=['varying vec3 vN,vV;','void main(){ vec4 wp=modelMatrix*vec4(position,1.0); vN=normalize(mat3(modelMatrix)*normal); vV=normalize(cameraPosition-wp.xyz); gl_Position=projectionMatrix*viewMatrix*wp; }'].join('\n');
  const dfsh=[
    'varying vec3 vN,vV; uniform float uTime;',
    'void main(){',
    '  float f=pow(1.0-abs(dot(normalize(vN),normalize(vV))),2.3);',
    '  vec3 rim=mix(vec3(1.0,0.52,0.88),vec3(0.38,0.95,1.0),0.5+0.5*sin(vN.x*3.0+uTime*1.8));',
    '  rim=mix(rim,vec3(1.0,0.88,0.55),pow(f,2.0)*0.45);',
    '  float spec=pow(max(dot(reflect(-normalize(vV),normalize(vN)),normalize(vec3(-0.5,0.7,0.6))),0.0),28.0);',
    '  gl_FragColor=vec4(rim*1.15+vec3(1.0)*spec*1.4, clamp(0.06+f*0.62+spec*0.55,0.0,0.85));',
    '}'
  ].join('\n');
  domeMat=new T.ShaderMaterial({transparent:true, depthWrite:false, side:T.FrontSide, uniforms:{uTime:{value:0}}, vertexShader:dvsh, fragmentShader:dfsh});
  const wall=new T.Mesh(new T.CylinderGeometry(4.55,3.85,10.2,48,1,true), domeMat);
  wall.position.y=5.8; wall.renderOrder=5; domeGroup.add(wall);
  const rimMat=nhua('#ff5c93',{roughness:.18,metalness:.1,emissive:'#ff3d7f',emissiveIntensity:.22});
  const rimTop=bong(new T.Mesh(new T.TorusGeometry(4.55,0.18,16,64), rimMat));
  rimTop.rotation.x=Math.PI/2; rimTop.position.y=10.9; domeGroup.add(rimTop);
  const liqMat=new T.MeshStandardMaterial({color:'#ffb8e6', emissive:'#b36bff', emissiveIntensity:0.25, roughness:0.12, metalness:0.1, transparent:true, opacity:0.42});
  const liq=new T.Mesh(new T.CylinderGeometry(4.02,3.8,1.8,40), liqMat);
  liq.position.y=1.8; domeGroup.add(liq); the.add(domeGroup);

  const orbPalette=['#ff8ac9','#c59bff','#ffb870','#7ce8ff','#ffd966','#ff7eb3'];
  const faceTextures=[makeFaceTex(0), makeFaceTex(1), makeFaceTex(2)];
  const orbGeo=new T.SphereGeometry(1,28,22), faceGeo=new T.PlaneGeometry(1.58,1.58);
  for(let i=0;i<26;i++){
    const g=new T.Group, col=orbPalette[i%orbPalette.length];
    const r=i===0?1.18:(i<6?0.95:0.72+rnd(i+9)*0.28);
    const mat=new T.MeshStandardMaterial({color:col, roughness:0.16, metalness:0.06, emissive:col, emissiveIntensity:0.18, envMapIntensity:1.8});
    const body=bong(new T.Mesh(orbGeo, mat)); g.add(body);
    const fMat=new T.MeshBasicMaterial({map:faceTextures[i%2], transparent:true, depthWrite:false});
    const face=new T.Mesh(faceGeo, fMat); face.position.z=1.02; g.add(face);
    let bx, by, bz;
    if(i===0){bx=0; by=2.15; bz=0.3;}
    else if(i<5){const spots=[[-1.8,2.2,0.8],[1.8,2.3,0.7],[-1.2,2.4,1.0],[0.9,2.1,-0.9]]; [bx,by,bz]=spots[i-1];}
    else {const ang=(i*2.39996)%6.2832, rad=1.4+rnd(i+3)*2.05; bx=Math.cos(ang)*rad; by=1.6+rnd(i+7)*1.45; bz=Math.sin(ang)*rad;}
    g.position.set(bx,by,bz); g.scale.setScalar(r); the.add(g);
    ORBS.push({g, body, face, fMat, faceTextures, r, bx, by, bz, orbitR:2.6+rnd(i+11)*2.0, orbitH:(rnd(i+17)-0.5)*3.5, ph:i*0.95, isBonker:i===5});
  }
}

function taoFX(){
  auraGroup=new T.Group;
  auraMat=new T.MeshStandardMaterial({color:'#5cf2ff', emissive:'#00e5ff', emissiveIntensity:1.8, roughness:0.1, metalness:0.3, transparent:true, opacity:0.88});
  auraRing=new T.Mesh(new T.TorusGeometry(1.65, 0.08, 16, 64), auraMat); auraGroup.add(auraRing);
  const gemGeo=new T.OctahedronGeometry(0.18,0);
  for(let i=0;i<8;i++){const gm=new T.Mesh(gemGeo, auraMat), a=i/8*6.2832; gm.position.set(Math.cos(a)*1.95, Math.sin(a)*1.95, 0); auraGroup.add(gm); auraGems.push({gm, a});}
  the.add(auraGroup);

  prismMat=new T.MeshStandardMaterial({color:'#ff8ce8', emissive:'#ff4fd8', emissiveIntensity:1.6, roughness:0.1, metalness:0.3, transparent:true, opacity:0.9});
  prismRing=new T.Mesh(new T.TorusGeometry(2.6, 0.16, 16, 64), prismMat);
  prismRing.position.set(1.2, 7.6, 0.9); the.add(prismRing);

  wormGroup=new T.Group;
  const tubeGeo=new T.TubeGeometry(WH.curve, 140, 2.55, 24, false);
  const wvsh=['varying vec2 vUv; varying vec3 vN,vV;','void main(){ vUv=uv; vec4 wp=modelMatrix*vec4(position,1.0); vN=normalize(mat3(modelMatrix)*normal); vV=normalize(cameraPosition-wp.xyz); gl_Position=projectionMatrix*viewMatrix*wp; }'].join('\n');
  const wfsh=[
    'varying vec2 vUv; varying vec3 vN,vV; uniform float uTime, uAlpha;',
    'void main(){',
    '  float stripe=sin((vUv.x*38.0-uTime*12.0)+vUv.y*12.566); float rib=smoothstep(0.35,0.92,stripe);',
    '  float fres=pow(1.0-abs(dot(normalize(vN),normalize(vV))),1.6);',
    '  vec3 col=mix(vec3(0.18,0.72,0.95),vec3(0.92,0.22,0.76),0.5+0.5*sin(vUv.x*16.0-uTime*6.0));',
    '  col=mix(col,vec3(1.0,0.88,0.42),rib*0.55);',
    '  gl_FragColor=vec4(col*0.92, clamp((0.14+fres*0.48+rib*0.26)*uAlpha,0.0,0.76));',
    '}'
  ].join('\n');
  wormMat=new T.ShaderMaterial({transparent:true, depthWrite:false, side:T.DoubleSide, uniforms:{uTime:{value:0}, uAlpha:{value:0}}, vertexShader:wvsh, fragmentShader:wfsh});
  const tubeMesh=new T.Mesh(tubeGeo, wormMat); tubeMesh.renderOrder=4; wormGroup.add(tubeMesh);

  const slGeo=new T.CylinderGeometry(0.035, 0.035, 3.2, 6);
  const slMat=new T.MeshBasicMaterial({color:'#ffffff', transparent:true, opacity:0.85});
  speedLines=new T.InstancedMesh(slGeo, slMat, 140); speedLines.frustumCulled=false;
  const slCols=[new T.Color('#5cf2ff'), new T.Color('#ff66e0'), new T.Color('#ffe066'), new T.Color('#ffffff')];
  for(let i=0;i<140;i++){speedLines.setColorAt(i, slCols[i%4]); speedData.push({u0:rnd(i*3.7), ang:rnd(i*7.1)*6.2832, rad:1.35+rnd(i*11.3)*0.95, spd:0.45+rnd(i*13.7)*0.4});}
  speedLines.instanceColor.needsUpdate=true; wormGroup.add(speedLines); the.add(wormGroup);

  const spGeo=new T.OctahedronGeometry(0.16, 0), spMat=new T.MeshBasicMaterial({color:'#ffffff'});
  sparkMesh=new T.InstancedMesh(spGeo, spMat, 180); sparkMesh.frustumCulled=false;
  const spCols=[new T.Color('#70f8ff'), new T.Color('#ff7ce6'), new T.Color('#ffe36e'), new T.Color('#c996ff'), new T.Color('#ffffff')];
  for(let i=0;i<180;i++){
    sparkMesh.setColorAt(i, spCols[i%5]);
    const theta=rnd(i*2.9)*6.2832, phi=Math.acos(2*rnd(i*5.3)-1);
    sparkData.push({dx:Math.sin(phi)*Math.cos(theta), dy:Math.cos(phi), dz:Math.sin(phi)*Math.sin(theta), spd:3.5+rnd(i*8.1)*7.5, ph:rnd(i*4.7)*6.2832, sc:0.55+rnd(i*6.3)*1.1});
  }
  sparkMesh.instanceColor.needsUpdate=true; the.add(sparkMesh);

  shockMat=new T.MeshBasicMaterial({color:'#7cf7ff', transparent:true, opacity:0, side:T.DoubleSide});
  shockRing=new T.Mesh(new T.TorusGeometry(1.0, 0.14, 16, 64), shockMat); the.add(shockRing);

  boombox=new T.Group;
  const bbBody=bong(new T.Mesh(hop(1.25,0.68,0.55,0.12,0.1,6,6,4), nhua('#1e192b',{roughness:0.3,metalness:0.35})));
  boombox.add(bbBody);
  const ledRingMat=new T.MeshStandardMaterial({color:'#5cf2ff',emissive:'#00f0ff',emissiveIntensity:2.0,roughness:0.1});
  for(const sx of [-0.36, 0.36]){const spk=new T.Mesh(new T.TorusGeometry(0.22,0.04,10,24), ledRingMat); spk.position.set(sx,0,0.28); boombox.add(spk);}
  const handle=new T.Mesh(new T.TorusGeometry(0.32,0.045,8,20,Math.PI), nhua('#ffd23a',{metalness:0.5,roughness:0.2}));
  handle.position.set(0,0.32,0); boombox.add(handle); boombox.visible=false; the.add(boombox);
}

function mayQuay(b){
  const [px,py,pz]=dePos(b);
  const [nx,ny,nz]=dePos(Math.min(N-0.01, b+0.35));
  let tx=mix(px,nx,0.25), ty=mix(py,ny,0.25)+0.75, tz=mix(pz,nz,0.25);
  let dist=15.5, elev=0.06, orbit=Math.sin(b*0.22)*0.18, roll=0;
  if(b<4){dist=mix(16.5, 14.2, em(b/4)); elev=mix(0.12, 0.04, em(b/4)); orbit=mix(0.0, 0.12, em(b/4));}
  else if(b<16){dist=13.8+Math.sin(b*0.6)*1.1; orbit=Math.sin((b-4)*0.35)*0.28; elev=0.08;}
  else if(b<32){dist=14.5+Math.sin(b*0.4)*1.4; orbit=Math.sin((b-16)*0.45)*0.42; elev=0.04+Math.sin(b*0.3)*0.08; roll=Math.sin(b*0.5)*0.06;}
  else if(b<40){dist=mix(14.5, 11.8, em((b-32)/4)); orbit=Math.sin(b*0.5)*0.15; elev=0.03;}
  else if(b<48){dist=14.8; const sh=b<41.5?Math.exp(-(b-40)*4)*0.55:0; tx+=Math.sin(b*55)*sh; ty+=Math.cos(b*48)*sh; roll=Math.sin(b*2.5)*0.10;}
  else if(b<56){dist=13.5; orbit=Math.sin((b-48)*0.9)*0.35; roll=Math.sin(b*1.6)*0.12;}
  else if(b<60){const u=em((b-56)/2.5); dist=mix(14.5, 13.2, u); orbit=0; elev=0.04; roll=0; ty=py+1.25;}
  else if(b<72){
    const u=cl((b-60)/12), tangent=WH.curve.getTangentAt(u), blend=em((b-60)/1.4);
    const whCam=[px+tangent.x*2.6+Math.sin(b*0.9)*2.0, py+tangent.y*2.2-0.6+Math.cos(b*0.8)*0.9, pz+13.8];
    const baseCam=[tx, ty+0.5, tz+13.5];
    return {vi:[mix(baseCam[0],whCam[0],blend), mix(baseCam[1],whCam[1],blend), mix(baseCam[2],whCam[2],blend)], nhin:[px, py+0.5, pz], lan:Math.sin(b*1.4)*0.18*blend, fov:KN.fov(b*B), khau:0.06};
  } else if(b<80){
    const u=(b-72)/8, shake=b<73.5?Math.exp(-(b-72)*3.5)*0.6:0;
    dist=mix(14.2, 17.5, em(u)); orbit=Math.sin(u*Math.PI)*0.30; tx+=Math.sin(b*60)*shake; ty+=Math.cos(b*52)*shake+0.6; roll=Math.sin(u*Math.PI*2)*0.06;
  } else {
    const u=(b-80)/8, k=em(u); dist=16.5; elev=mix(0.06, 0.12, k); orbit=mix(0.15, 0.0, k); roll=0;
  }
  return {vi:[tx+Math.sin(orbit)*dist, ty+elev*dist, tz+Math.cos(orbit)*dist], nhin:[tx, ty, tz], lan:roll, fov:KN.fov(b*B), khau:0.08};
}

const m4=new T.Matrix4, q1=new T.Quaternion, v1=V(), v2=V(), e1=new T.Euler;
function dat(t){
  lechLong();
  const tt=vong(t), b=tt/B;
  const [px,py,pz]=dePos(b);
  const [px2,py2,pz2]=dePos(vong(t+0.04)/B);
  const vx=(px2-px)/0.04, vy=(py2-py)/0.04, vz=(pz2-pz)/0.04;

  skyUniforms.uTime.value=tt;
  const wormW=ss(59.2,61.0,b)*(1-ss(71.0,72.5,b));
  const zeroW=ss(55.5,56.5,b)*(1-ss(59.4,60.2,b));
  const payW=ss(71.8,72.5,b)*(1-ss(79.0,81.0,b));
  skyUniforms.uWorm.value=wormW; skyUniforms.uZero.value=zeroW; skyUniforms.uPayoff.value=payW;
  domeMat.uniforms.uTime.value=tt;

  const pulse=1.0+0.35*Math.sin(b*Math.PI*2);
  rimCyan.position.set(px-7, py+4, pz-5); rimCyan.intensity=(1.65+wormW*1.4+payW*1.6)*pulse*(1-zeroW*0.65);
  rimMag.position.set(px+7, py+3, pz-5); rimMag.intensity=(1.55+wormW*1.4+payW*1.6)*pulse*(1-zeroW*0.65);
  glowLight.position.set(px, py+2.5, pz+2.5); glowLight.intensity=0.9+payW*2.2+wormW*1.1;
  glowLight.color.set(zeroW>0.5?'#ff4466':payW>0.5?'#ffe270':'#ff9ce6');

  const sq=cl(KN.sq(tt), -0.36, 0.38);
  DE.root.position.set(px, py-1.35, pz);
  DE.root.scale.setScalar(0.88);

  let rx=0, ry=0, rz=0;
  if(b<2){rx=0.25; rz=Math.sin(b*5)*0.18; ry=Math.sin(b*3)*0.25;}
  else if(b<8){const u=em((b-2.3)/5.0); rx=-u*Math.PI*2; ry=Math.sin(u*Math.PI)*0.5;}
  else if(b<16){ry=Math.sin(b*1.57)*0.45; rz=-vx*0.035; rx=Math.sin(b*3.14)*0.15;}
  else if(b<24){ry=Math.sin((b-16)*0.95)*0.55; rx=Math.sin(b*1.2)*0.22; rz=Math.cos(b*1.2)*0.20;}
  else if(b<32){ry=Math.sin(b*0.9)*0.55; rx=b<28?0.45*Math.sin((b-24)*Math.PI/4):0.12*Math.sin(b*2); rz=-vx*0.04;}
  else if(b<40){ry=Math.sin(b*Math.PI)*0.32; rz=Math.sin(b*Math.PI*0.5)*0.12;}
  else if(b<48){rx=(b-40)*1.9; rz=Math.sin(b*4.5)*0.75; ry=(b-40)*2.4;}
  else if(b<56){rx=0.3+Math.sin(b*4)*0.35; ry=Math.sin(b*2.5)*0.65; rz=Math.cos(b*3.5)*0.45;}
  else if(b<60){rx=b>59?0.28:0.08; ry=Math.sin(b*1.2)*0.08;}
  else if(b<72){
    const seg=Math.floor((b-60)/3);
    if(seg===0){rx=0.75; ry=Math.sin(b*4)*0.3; rz=Math.sin(b*5)*0.25;}
    else if(seg===1){rx=0.55; ry=(b-63)*2.1; rz=0.35;}
    else if(seg===2){rx=0.35+Math.sin(b*6)*0.4; ry=Math.sin(b*3)*0.6; rz=Math.cos(b*5)*0.5;}
    else {rx=0.2; ry=(b-69)*2.6; rz=Math.sin(b*8)*0.2;}
  } else if(b<80){const u=(b-72)/8; rx=-0.18*Math.sin(u*Math.PI); ry=Math.sin(u*Math.PI*2)*0.45; rz=Math.sin(b*1.2)*0.1;}
  else {const u=(b-80)/8; rx=mix(0, 0.25, em(u)); ry=Math.sin(u*Math.PI)*0.4; rz=Math.sin(b*4)*0.12*u;}
  DE.root.rotation.set(rx, ry, rz);

  const wave=Math.sin(b*Math.PI*2), wave2=Math.cos(b*Math.PI*2);
  const panic=trong(b,40,56)?1:0, happy=trong(b,4,40)||trong(b,72,82)?1:0, sad=trong(b,56,59.2)?1:0, hyp=trong(b,60,72)?1:0;
  const coolGlass=(trong(b,33,39.5)||trong(b,73,80.5))?em(b<50?(b-33)/0.8:(b-73)/0.7):0;
  const tl=panic?[1.25+0.35*Math.sin(b*11),2.65+0.4*Math.cos(b*11),0.45]:sad?[0.85,1.25,0.4]:hyp?[1.15,2.85+0.25*Math.sin(b*7),0.55]:[1.18+0.22*wave,2.15+0.42*wave2,0.4+0.2*wave];
  const tr=panic?[1.25+0.35*Math.cos(b*11),2.65+0.4*Math.sin(b*11),0.45]:sad?[0.85,1.25,0.4]:hyp?[1.15,2.85+0.25*Math.cos(b*7),0.55]:[1.18-0.22*wave,2.15-0.42*wave2,0.4-0.2*wave];
  const legKick=panic?0.55*Math.sin(b*12):hyp?0.45*Math.sin(b*8):happy?0.25*wave:0.04;
  const clFoot=[0.42, Math.max(0,legKick)*0.45, 0.08+legKick*0.35, legKick*0.55];
  const crFoot=[0.42, Math.max(0,-legKick)*0.45, 0.08-legKick*0.35, -legKick*0.55];
  const blink=(b%7.5>7.22)?1:0;
  const vuiFlag=(trong(b,17,23)||trong(b,33,38.5)||trong(b,73,79.5))?1:0;
  const haVal=panic?0.58:trong(b,72,76)?0.52:trong(b,0,2.5)?0.42:sad?0.05:0.06;
  const earSp=KN.ear(tt), chainSp=KN.chain(tt), aoSp=KN.ao(tt);

  DE.dat({
    sq, nang:0,
    trx:Math.sin(b*2)*0.06, try_:Math.sin(b*1.5)*0.08, trz:-cl(vx*0.015,-0.2,0.2),
    drx:sad?0.18:Math.sin(b*2.5)*0.08, dry:Math.sin(b*1.2)*0.16, drz:Math.cos(b*1.8)*0.07,
    tai:earSp*0.75, taiy:Math.sin(b*3)*0.3,
    rau:chainSp*0.85, rauz:cl(-vx*0.04,-0.5,0.5)+Math.sin(b*4)*0.12,
    duoi:aoSp*0.7, duoiz:Math.sin(b*5)*0.35,
    vai:aoSp,
    tl, tr, cl:clFoot, cr:crFoot, voi:1.35,
    nhayl:blink, nhayr:blink,
    vui:vuiFlag,
    kinh:coolGlass,
    ha:haVal,
    nhinx:Math.sin(b*0.8)*0.45, nhiny:sad?-0.5:trong(b,38,40)?0.85:0.1,
    mi:sad?0.32:0, mato:panic?1.16:sad?1.14:1.0,
    mayl:panic?0.7:sad?-0.4:0.2, mayr:panic?0.7:sad?-0.4:0.2,
    nghieng:panic?0.8:sad?0.9:0,
    gio:[cl(-vx*0.04,-0.8,0.8), cl(-vy*0.05,-0.9,0.9), cl(-vz*0.04,-0.8,0.8)]
  });

  const zeroOrbit=ss(16,18.5,b)*(1-ss(31,33.5,b));
  for(let i=0;i<ORBS.length;i++){
    const o=ORBS[i];
    let ox=o.bx, oy=o.by+Math.sin(b*1.6+o.ph)*0.12, oz=o.bz, scX=o.r, scY=o.r, scZ=o.r;
    if(zeroOrbit>0.01){
      const ang=o.ph+b*0.85;
      const radX=Math.max(2.9, o.orbitR);
      ox=mix(ox, px+Math.cos(ang)*radX, zeroOrbit);
      oy=mix(oy, py+o.orbitH+Math.sin(b*1.8+o.ph)*0.6, zeroOrbit);
      oz=mix(oz, pz-1.4-Math.abs(Math.sin(ang))*2.4, zeroOrbit);
    }
    if(o.isBonker&&b>=37&&b<43){
      if(b<40){const u=em((b-37)/3); ox=mix(o.bx,px,u); oy=mix(14.0,py+1.55,vao(u)); oz=mix(o.bz,pz+0.2,u);}
      else {const u=em((b-40)/3); ox=mix(px,o.bx+2.2,u); oy=mix(py+1.55,o.by+3.5,ra(u)); oz=mix(pz+0.2,o.bz,u);}
    }
    const dist=Math.hypot(px-ox, py-1.3-oy, pz-oz);
    if(dist<2.1){const squish=(1-dist/2.1)*0.28; scY=o.r*(1-squish); scX=o.r*(1+squish*0.6); scZ=o.r*(1+squish*0.6);}
    o.g.position.set(ox,oy,oz); o.g.scale.set(scX,scY,scZ);
    o.g.rotation.set(Math.sin(b*1.5+o.ph)*0.12, Math.sin(b*1.2+o.ph)*0.22, Math.cos(b*1.4+o.ph)*0.08);
    const wantMode=(trong(b,40,56)||trong(b,0,2.2))?2:(i%2);
    if(o.fMat.map!==o.faceTextures[wantMode]){o.fMat.map=o.faceTextures[wantMode];o.fMat.needsUpdate=true;}
  }

  const auraVis=ss(3.5,4.8,b)*(1-ss(81,84,b));
  auraGroup.visible=auraVis>0.01;
  if(auraGroup.visible){
    auraGroup.position.set(px, py+0.35, pz-0.95);
    auraGroup.scale.setScalar((0.75+0.45*ss(16,36,b)+0.75*payW)*(1-zeroW*0.45)*auraVis);
    auraRing.rotation.z=tt*(1.6+wormW*4.0+payW*3.5); auraRing.rotation.x=0.35*Math.sin(tt*2.1);
    const col=zeroW>0.4?'#ff2e55':payW>0.3?'#ffe347':b>24?'#ff66e0':'#4ef6ff';
    auraMat.color.set(col); auraMat.emissive.set(col);
    auraMat.emissiveIntensity=zeroW>0.4?(0.8+0.6*Math.sin(tt*14)):(1.6+payW*1.8);
    for(const g of auraGems){const a=g.a+tt*(2.2+payW*3.0); g.gm.position.set(Math.cos(a)*1.95, Math.sin(a)*1.95, Math.sin(a*2+tt*4)*0.25); g.gm.rotation.set(tt*3, tt*2, 0);}
  }

  const prVis=ss(23,24.5,b)*(1-ss(31,32.5,b));
  prismRing.visible=prVis>0.01;
  if(prismRing.visible){prismRing.scale.setScalar(prVis*(1+0.08*Math.sin(b*6))); prismRing.rotation.set(0.35, b*1.2, b*0.8);}

  wormGroup.visible=wormW>0.01;
  if(wormGroup.visible){
    wormMat.uniforms.uTime.value=tt; wormMat.uniforms.uAlpha.value=wormW;
    for(let i=0;i<speedData.length;i++){
      const sd=speedData[i], u=(sd.u0-tt*sd.spd*0.65+100)%1;
      const p=WH.curve.getPointAt(u), tang=WH.curve.getTangentAt(u);
      v1.set(Math.cos(sd.ang)*sd.rad, Math.sin(sd.ang)*sd.rad, 0);
      q1.setFromUnitVectors(v2.set(0,1,0), tang); v1.applyQuaternion(q1).add(p);
      m4.compose(v1, q1, v2.set(1, 1.2+wormW*1.4, 1)); speedLines.setMatrixAt(i, m4);
    }
    speedLines.instanceMatrix.needsUpdate=true;
  }

  const p72=WH.curve.getPointAt(1);
  for(let i=0;i<sparkData.length;i++){
    const sp=sparkData[i];
    if(b>=72&&b<81){
      const u=(b-72)*B, dist=sp.spd*Math.pow(u,0.72)*1.6;
      v1.set(p72.x+sp.dx*dist, p72.y+2.5+sp.dy*dist, p72.z+sp.dz*dist);
      const sc=sp.sc*(1.6-u*0.28)*cl(u*10);
      q1.setFromEuler(e1.set(tt*4+sp.ph, tt*3, 0)); m4.compose(v1, q1, v2.setScalar(Math.max(0.001,sc)));
    } else {
      const lag=(i%24)*0.055, [tx,ty,tz]=dePos(Math.max(0, b-lag)), a=sp.ph+tt*2.8+(i%7), rad=1.1+(i%5)*0.55;
      v1.set(tx+Math.cos(a)*rad, ty+Math.sin(a*1.3)*rad*0.75, tz+Math.sin(a)*rad*0.6);
      const sc=sp.sc*(0.45+0.45*Math.sin(tt*6+sp.ph))*(1-zeroW*0.7);
      q1.setFromEuler(e1.set(tt*3+sp.ph, tt*2, 0)); m4.compose(v1, q1, v2.setScalar(Math.max(0.001,sc)));
    }
    sparkMesh.setMatrixAt(i, m4);
  }
  sparkMesh.instanceMatrix.needsUpdate=true;

  if(b>=72&&b<77){
    const u=(b-72)/5; shockRing.visible=true; shockRing.position.set(p72.x, p72.y+2.2, p72.z);
    shockRing.scale.setScalar(0.5+ra(u)*18.0); shockRing.rotation.set(0.3, u*2.5, u*1.5);
    shockMat.opacity=(1-u)*0.9; shockMat.color.setHSL((0.52+u*0.4)%1, 1.0, 0.72);
  } else shockRing.visible=false;

  if(b>=72&&b<80.5){
    const u=ss(72,73,b)*(1-ss(79,80.5,b)); boombox.visible=true;
    boombox.position.set(px+1.95, py-0.55+Math.sin(b*3)*0.3, pz+0.8);
    boombox.rotation.set(0.15, -0.45+Math.sin(b*2)*0.2, Math.sin(b*4)*0.12);
    boombox.scale.setScalar(u*(1.0+0.12*Math.abs(Math.sin(b*Math.PI*2))));
  } else boombox.visible=false;

  for(const c of clouds) c.g.position.y=c.baseY+Math.sin(tt*c.spd+c.ang)*0.9;
  for(const s of floatStars){s.m.rotation.set(tt*1.2+s.ph, tt*1.7+s.ph, 0); s.m.position.y=s.baseY+Math.sin(tt*1.4+s.ph)*0.45;}
  for(const f of fairyLights) f.m.material.emissiveIntensity=1.2+0.6*Math.sin(tt*4+f.ph);

  const camData=mayQuay(b);
  skyMesh.position.set(...camData.vi);
  return camData;
}

function veChu(t){
  const x=may.lop, b=vong(t)/B;
  x.clearRect(0,0,1080,1920);
  let topLabel='AURA', mainText='', color='#ffffff', glowColor='#00f0ff', scale=1.0;
  if(b<3.6 || b>=83.5){topLabel='THÊM'; mainText='1 GIẤC MƠ'; color='#ffffff'; glowColor='#ff66d9'; scale=b<1.2?1+0.12*Math.sin(b*6):1.0;}
  else if(trong(b,16.5,20.5)){topLabel='AURA +'+auraValue(b).toLocaleString('vi-VN'); mainText='MƠ MÀ TỈNH?!'; color='#7cf8ff'; glowColor='#ff4fd8'; scale=1+0.08*Math.sin((b-16.5)*5);}
  else if(trong(b,33,38.5)){topLabel='AURA +'+auraValue(b).toLocaleString('vi-VN'); mainText='TRÙM GIẤC MƠ'; color='#ffe259'; glowColor='#ff8c00'; scale=1+0.06*Math.sin(b*6);}
  else if(trong(b,49,54.5)){topLabel='AURA +'+auraValue(b).toLocaleString('vi-VN'); mainText='KẸT RỒI?!'; color='#ff9ec4'; glowColor='#ff2e63'; scale=1+0.08*Math.sin(b*10);}
  else if(trong(b,56,59.1)){topLabel='AURA'; mainText='0'; color='#ff3b5c'; glowColor='#ff0033'; scale=1+0.07*Math.sin(b*8);}
  else if(trong(b,59.1,60.4)){topLabel='LUCID MODE'; mainText='CHƯA ĐÂU!'; color='#5cf2ff'; glowColor='#ffd23a'; scale=1.12;}
  else if(trong(b,66,72)){topLabel='WORMHOLE'; mainText=b<68?'3...':b<70?'2...':'1...'; color='#ffe259'; glowColor='#ff4fd8'; scale=1.15+0.15*Math.exp(-((b%2)*6));}
  else if(trong(b,72,83.5)){topLabel='AURA'; mainText='+'+auraValue(b).toLocaleString('vi-VN'); color='#ffe44d'; glowColor='#ff4fd8'; scale=b<74?1.18+0.18*Math.exp(-(b-72)*4):1.06+0.04*Math.sin(b*6);}
  else {const val=auraValue(b); topLabel='AURA'; mainText=(val>0?'+':'')+val.toLocaleString('vi-VN'); color=b>=40&&b<56?'#ff8095':'#ffffff'; glowColor=b>=40&&b<56?'#ff1e4d':'#00f0ff'; scale=1.0+0.05*Math.exp(-((b%1)*8));}
  let subText=trong(b,56.3,59.0)?'TỈNH MỘNG RỒI...':'';

  x.save(); x.textAlign='center'; x.textBaseline='middle'; x.translate(540, 275); x.scale(scale, scale);
  if(topLabel){
    x.font='900 44px Dela, sans-serif'; x.lineJoin='round'; x.shadowColor=glowColor; x.shadowBlur=18; x.lineWidth=12; x.strokeStyle='#2b1038';
    x.strokeText(topLabel, 0, -88); x.fillStyle='#ffe875'; x.fillText(topLabel, 0, -88);
  }
  if(mainText){
    const fs=mainText.length>10?82:mainText.length>7?96:116;
    x.font='900 '+fs+'px Dela, sans-serif'; x.lineJoin='round'; x.shadowColor=glowColor; x.shadowBlur=28; x.lineWidth=18; x.strokeStyle='#240d33';
    x.strokeText(mainText, 0, 18); x.shadowBlur=0; x.fillStyle=color; x.fillText(mainText, 0, 18);
  }
  if(subText){
    x.font='900 46px Dela, sans-serif'; x.shadowColor='#ff3366'; x.shadowBlur=16; x.lineWidth=11; x.strokeStyle='#240d33';
    x.strokeText(subText, 0, 122); x.fillStyle='#ffd6e7'; x.fillText(subText, 0, 122);
  }
  x.restore();
}

window.ready=(async()=>{
  may=san(window.NHO?{w:540,h:960}:{w:1080,h:1920});
  await taiPhong('phong/dela.ttf','Dela');
  may.sc.children.filter(o=>o.isMesh).forEach(o=>may.sc.remove(o));
  may.sc.children.filter(o=>o.isHemisphereLight).forEach(o=>{o.color.set('#ffffff'); o.groundColor.set('#ffd2ec'); o.intensity=1.25;});
  rimCyan=new T.DirectionalLight('#00f0ff', 1.8);
  rimMag=new T.DirectionalLight('#ff4fd8', 1.7);
  glowLight=new T.PointLight('#ff9ce6', 1.0, 22, 1.5);
  may.sc.add(rimCyan, rimMag, glowLight);
  the=new T.Group; may.sc.add(the);
  taoKenh(); taoSky(); taoCanh(); taoFX();
  DE=deBong({do:{ao:'#1b1722', in:'#ffd23a', quan:'#6f9fe6'}});
  the.add(DE.root);
  const dauGroups=DE.dau.children.filter(c=>c.isGroup&&Math.abs(c.position.x)>0.8);
  if(dauGroups.length>=2){earL=dauGroups.find(c=>c.position.x<0)||dauGroups[0]; earR=dauGroups.find(c=>c.position.x>0)||dauGroups[1];}
  chainBell=DE.than.children.find(c=>c.isGroup&&c.position.z>0.8)||null;
  window.suKien={B, N, dai:DAI, jumps:JUMP_BEATS, bonk:40, silence:[56,60], wormhole:[60,72], countdown:[66,68,70], payoff:72, loop:88};
  seek(0, 2);
})();

window.soPhu=t=>{const b=vong(t)/B; return (b<2.0||(b>=60&&b<74))?5:4;};
window.seek=(t, n=6, so=0)=>{veChu(t); may.chup(t, n, dat, 0.6/60, so);};