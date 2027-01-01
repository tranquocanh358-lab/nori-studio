// Ba thế giới của "Săn aura" tập 3: taoChoHoa, taoRungQuat, taoVuonDao.
// Cùng khuôn the-gioi-2.js: mỗi hàm trả {g, den, ct, dat(b)}, W.cong là mặt cổng dùng m.matCong.
// b = nhịp nhạc, 1 nhịp = 0,5 giây; cả phim 47 nhịp. Mọi chuyển động là hàm của b.
import {T,cl,mix,em,rnd,bong} from './may.js';
import {tam,nhieu} from './vat-lieu.js';
import {PI,V2,V,lopVo,batDen} from './the-gioi.js';
export {batDen};

const C=c=>new T.Color(c),NB=47;
const nhom=(cha,p=[0,0,0])=>{const g=new T.Group;g.position.set(...p);cha&&cha.add(g);return g};
const phat=(c,k=1)=>new T.MeshBasicMaterial({color:C(c).multiplyScalar(k),toneMapped:false});
const kh=(t,a,b)=>em((t-a)/(b-a));
const lap=b=>((b%NB)+NB)%NB;
const song=(b,k=1,p=0)=>Math.sin(lap(b)/NB*V2*k+p);

function vom(mau,{nang=[.4,.5,-.7],mn='#fff',R=95}={}){
  const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{a:{value:mau.map(e=>C(e[1]))},h:{value:mau.map(e=>e[0])},s:{value:V(...nang).normalize()},ms:{value:C(mn)}},
    vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:'varying vec3 d;uniform vec3 a['+mau.length+'];uniform float h['+mau.length+'];uniform vec3 s,ms;void main(){vec3 n=normalize(d);float y=n.y;vec3 c=a[0];for(int i=1;i<'+mau.length+';i++)c=mix(c,a[i],smoothstep(h[i-1],h[i],y));float k=max(dot(n,s),0.);c+=ms*(pow(k,380.)*1.2+pow(k,26.)*.25+pow(k,5.)*.10);gl_FragColor=vec4(c,1.);}'});
  const o=new T.Mesh(new T.SphereGeometry(R,48,32),m);o.frustumCulled=false;o.renderOrder=-9;return o;
}

// Hình dùng chung. Lá và cánh hoa mọc theo trục +Y, mặt hướng +Z.
function laHinh(canh=false){
  const P=[],U=[],I=[],N=5,K=2;
  for(let j=0;j<=N;j++){
    const t=j/N;
    const w=canh?.5*Math.pow(Math.sin(PI*Math.pow(t,.72)),.75):.29*Math.pow(Math.sin(PI*t),.85);
    for(let k=0;k<=K;k++){
      const s=k/K*2-1;
      const notch=canh&&j===N?-.10*(1-Math.abs(s)):0;
      P.push(s*w,t+notch,.13*Math.sin(PI*t)-.16*Math.abs(s)*w*Math.sin(PI*t));
      U.push(k/K,t);
      if(j<N&&k<K){const a=j*(K+1)+k,b=a+K+1;I.push(a,a+1,b,a+1,b+1,b);}
    }
  }
  const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g;
}
function quaHinh(){
  const g=new T.SphereGeometry(1,14,10),p=g.attributes.position;
  for(let i=0;i<p.count;i++){
    const x=p.getX(i),y=p.getY(i),z=p.getZ(i);
    const a=Math.atan2(z,x),d=1+.018*Math.sin(a*19+y*23)*Math.sin(y*31-a*7);
    p.setXYZ(i,x*d,y*1.12*d,z*d);
  }
  g.computeVertexNormals();return g;
}
let GEO=null;
function kho(){
  if(GEO)return GEO;
  const nom=(ds,seg=14)=>new T.LatheGeometry(ds.map(p=>new T.Vector2(p[0],p[1])),seg);
  GEO={
    cau:new T.SphereGeometry(1,10,8),
    hop:new T.BoxGeometry(1,1,1),
    tru:new T.CylinderGeometry(1,1,1,8),
    non:new T.ConeGeometry(1,1,16),
    la:laHinh(false),canh:laHinh(true),qua:quaHinh(),
    vanh:new T.TorusGeometry(1,.12,6,20),
    chau:nom([[0,0],[.62,0],[.70,.08],[.92,.88],[1.04,.90],[1.06,1.06],[.90,1.08],[.84,.90],[0,.90]]),
    than:nom([[0,0],[.30,.02],[.48,.12],[.43,.75],[.50,1.15],[.32,1.38],[0,1.40]],16),
  };
  return GEO;
}
let MAT=null;
function chat(){
  if(MAT)return MAT;
  const t=tam('san_aura_3_van',256,256,(u,w)=>{
    const a=nhieu(u*8,w*8,8,8,31),b=nhieu(u*32,w*32,32,32,37);
    const k=.88+.10*a+.08*b;return [[k,k,k],.35*a+.2*b,.78];
  },.45);
  const mk=(o)=>new T.MeshStandardMaterial({map:t.map,normalMap:t.normalMap,normalScale:new T.Vector2(.35,.35),roughness:.78,...o});
  MAT={
    thuong:mk({}),
    la:mk({side:T.DoubleSide,roughness:.48}),
    hoa:mk({side:T.DoubleSide,roughness:.62,emissive:'#2b101b',emissiveIntensity:.25}),
    qua:mk({roughness:.38}),
    sang:new T.MeshBasicMaterial({toneMapped:false}),
  };
  return MAT;
}

// Gom vật giống nhau thành InstancedMesh để giữ cảnh nhẹ.
const GOP_MAT={};
function lo(cha,gopLai=false){
  const ds=new Map(),G=kho(),Q=chat();let stack=[new T.Matrix4()];
  const L={};
  L.dat=(loai,p,s=1,c='#ffffff',r=[0,0,0],m='thuong')=>{
    const ss=Array.isArray(s)?V(...s):V(s,s,s);
    const e=new T.Matrix4().compose(V(...p),new T.Quaternion().setFromEuler(new T.Euler(...r)),ss);
    L.ma(loai,e,c,m);
  };
  L.ma=(loai,e,c='#ffffff',m='thuong')=>{
    const key=loai+'|'+m;if(!ds.has(key))ds.set(key,{loai,m,a:[]});
    ds.get(key).a.push({e:new T.Matrix4().multiplyMatrices(stack[stack.length-1],e),c});
  };
  L.trong=(p,ry,s,f)=>{
    const e=new T.Matrix4().compose(V(...p),new T.Quaternion().setFromEuler(new T.Euler(0,ry,0)),Array.isArray(s)?V(...s):V(s,s,s));
    stack.push(new T.Matrix4().multiplyMatrices(stack[stack.length-1],e));f(L);stack.pop();
  };
  L.que=(a,b,r1,r2,c,m='thuong')=>{
    const A=V(...a),B=V(...b),d=B.clone().sub(A),len=d.length();if(len<1e-6)return;
    const q=new T.Quaternion().setFromUnitVectors(V(0,1,0),d.multiplyScalar(1/len));
    // Chia đoạn ngắn để cành thuôn dần.
    const n=Math.abs(r1-r2)>.15*Math.max(r1,r2)?2:1;
    for(let i=0;i<n;i++){
      const t0=i/n,t1=(i+1)/n,rr=mix(r1,r2,(t0+t1)/2);
      const p=A.clone().lerp(B,(t0+t1)/2);
      L.ma('tru',new T.Matrix4().compose(p,q,V(rr,len/n+.015,rr)),c,m);
    }
  };
  L.duong=(pts,r1,r2,c)=>{
    const cv=new T.CatmullRomCurve3(pts.map(p=>V(...p))),n=Math.max(4,pts.length*3);
    let a=cv.getPoint(0).toArray();
    for(let i=1;i<=n;i++){const b=cv.getPoint(i).toArray();L.que(a,b,mix(r1,r2,(i-1)/n),mix(r1,r2,i/n),c);a=b;}
  };
  L.xong=()=>{
    const out=[];
    if(gopLai){
      // Gộp đồ nhỏ nhiều khối thành một mesh cho mỗi chất liệu.
      const by=new Map();
      for(const {loai,m,a} of ds.values()){if(!by.has(m))by.set(m,[]);by.get(m).push({loai,a});}
      for(const [m,arr] of by){
        let nv=0,ni=0;
        for(const {loai,a} of arr){const g=G[loai];nv+=g.attributes.position.count*a.length;ni+=(g.index?g.index.count:g.attributes.position.count)*a.length;}
        const P=new Float32Array(nv*3),N=new Float32Array(nv*3),U=new Float32Array(nv*2),K=new Float32Array(nv*3),I=new Uint32Array(ni);
        let vo=0,io=0;const v=new T.Vector3(),nm=new T.Matrix3();
        for(const {loai,a} of arr){
          const g=G[loai],gp=g.attributes.position,gn=g.attributes.normal,gu=g.attributes.uv;
          for(const d of a){
            const c=C(d.c);nm.getNormalMatrix(d.e);
            for(let i=0;i<gp.count;i++){
              v.fromBufferAttribute(gp,i).applyMatrix4(d.e);P.set([v.x,v.y,v.z],(vo+i)*3);
              v.fromBufferAttribute(gn,i).applyMatrix3(nm).normalize();N.set([v.x,v.y,v.z],(vo+i)*3);
              if(gu)U.set([gu.getX(i),gu.getY(i)],(vo+i)*2);
              K.set([c.r,c.g,c.b],(vo+i)*3);
            }
            if(g.index){for(let i=0;i<g.index.count;i++)I[io++]=vo+g.index.getX(i);}
            else{for(let i=0;i<gp.count;i++)I[io++]=vo+i;}
            vo+=gp.count;
          }
        }
        const geo=new T.BufferGeometry();
        geo.setAttribute('position',new T.BufferAttribute(P,3));geo.setAttribute('normal',new T.BufferAttribute(N,3));
        geo.setAttribute('uv',new T.BufferAttribute(U,2));geo.setAttribute('color',new T.BufferAttribute(K,3));
        geo.setIndex(new T.BufferAttribute(I,1));geo.computeBoundingSphere();
        if(!GOP_MAT[m]){GOP_MAT[m]=Q[m].clone();GOP_MAT[m].vertexColors=true;}
        const o=new T.Mesh(geo,GOP_MAT[m]);if(m!=='sang')bong(o);cha.add(o);out.push(o);
      }
      ds.clear();return out;
    }
    for(const {loai,m,a} of ds.values()){
      if(!a.length)continue;
      const o=new T.InstancedMesh(G[loai],Q[m],a.length);
      a.forEach((d,i)=>{o.setMatrixAt(i,d.e);o.setColorAt(i,C(d.c));});
      o.instanceMatrix.needsUpdate=true;if(o.instanceColor)o.instanceColor.needsUpdate=true;
      o.frustumCulled=false;if(m!=='sang')bong(o);cha.add(o);out.push(o);
    }
    ds.clear();return out;
  };
  return L;
}

function nen(m,cfg){
  const g=nhom(m.sc),W={g};
  const v=vom(cfg.troi,{nang:cfg.huong||[.4,.5,-.7],mn:cfg.nang});g.add(v);
  const env=lopVo(m.R,v,s=>{
    for(const [p,c,k] of [[[18,18,-14],cfg.nang,2.8],[[-20,10,16],'#e4dcff',1.6],[[0,28,4],'#fff4e8',1.6]]){
      const o=new T.Mesh(new T.PlaneGeometry(1,1),phat(c,k));o.scale.set(22,22,1);o.position.set(...p);o.lookAt(0,0,0);s.add(o);
    }
  });
  W.den={nang:cfg.nang,kn:cfg.kn||2.65,troi:cfg.denTroi,kt:1.05,vien:cfg.vien,kv:1.55,pv:[-8,9,-12],hem:[cfg.denTroi,cfg.dat],kh:1.05,env,ke:.72,bong:16,suong:new T.Fog(cfg.suong,38,115)};
  W.ct={nang:{huong:[10,15,10],mem:.05,dich:[0,2.5,0]},vom:{rong:.82,dich:[0,2.5,0]}};
  return W;
}
function matDat(W,ten,mau,kieu='dat'){
  const t=tam('tg3_'+ten,512,512,(u,w)=>{
    const a=nhieu(u*8,w*8,8,8,5),b=nhieu(u*64,w*64,64,64,9);
    let k=.82+.18*a+.10*(b-.5);
    if(kieu==='gach'){
      const y=w*4,row=Math.floor(y),x=u*4+(row%2)*.5;
      const fx=x-Math.floor(x),fy=y-row;
      k*=Math.min(fx,1-fx,fy,1-fy)<.035?.52:.92+.12*rnd(Math.floor(x)%4+row*7);
    }
    return [[k,k,k],k, .9];
  },.55);
  const map=t.map.clone(),normalMap=t.normalMap.clone();
  map.repeat.set(20,24);normalMap.repeat.set(20,24);map.needsUpdate=normalMap.needsUpdate=true;
  const o=new T.Mesh(new T.PlaneGeometry(120,140),new T.MeshStandardMaterial({map,normalMap,color:mau,roughness:.92}));
  o.rotation.x=-PI/2;o.position.z=-20;o.receiveShadow=true;W.g.add(o);return o;
}
const CHON=(a,i)=>a[Math.min(a.length-1,Math.floor(rnd(i)*a.length))];
const LA=['#145C3E','#1d7044','#2c8749','#3E9B4F','#174f36'];
const HONG=['#E84D8A','#f477aa','#FFB3D1','#ffc7dd','#f28fba'];

function hoaDao(L,p,s=1,seed=1,ry=0,rx=0){
  // Năm cánh nằm trong mặt phẳng XY, hướng ra +Z.
  for(let k=0;k<5;k++){
    const a=k/5*V2+seed*.7;
    const q=new T.Quaternion().setFromEuler(new T.Euler(rx,ry,0)).multiply(new T.Quaternion().setFromAxisAngle(V(0,0,1),a)).multiply(new T.Quaternion().setFromAxisAngle(V(1,0,0),.18));
    L.ma('canh',new T.Matrix4().compose(V(...p),q,V(s,s,s)),CHON(HONG,seed*11+k),'hoa');
  }
  L.dat('cau',p,[s*.18,s*.18,s*.12],'#d93670',[rx,ry,0]);
  for(let k=0;k<3;k++){
    const a=k/3*V2+seed;
    const o=V(Math.cos(a)*s*.12,Math.sin(a)*s*.12,s*.12).applyEuler(new T.Euler(rx,ry,0));
    L.dat('cau',[p[0]+o.x,p[1]+o.y,p[2]+o.z],s*.065,'#ffe08a');
  }
}
function cuc(L,p,s=1,seed=1){
  const mau=CHON(['#F6C945','#ffb51f','#fff0b8','#f39a26','#F6C945'],seed);
  for(let layer=0;layer<2;layer++)for(let k=0;k<10;k++){
    const a=k/10*V2+layer*.3;
    const q=new T.Quaternion().setFromAxisAngle(V(0,1,0),a).multiply(new T.Quaternion().setFromAxisAngle(V(1,0,0),layer?.65:1.25));
    L.ma('canh',new T.Matrix4().compose(V(p[0],p[1]+layer*s*.08,p[2]),q,V(s*.48,s*(layer?.68:1),s)),mau,'hoa');
  }
  L.dat('cau',[p[0],p[1]+s*.1,p[2]],[s*.29,s*.17,s*.29],'#c98216');
}
function chauHoa(L,p,s,mau,seed){
  L.trong(p,0,s,A=>{
    A.dat('chau',[0,0,0],1,mau);
    A.dat('vanh',[0,.77,0],[.94,.94,.94],'#e8c995',[PI/2,0,0]);
    A.dat('tru',[0,.91,0],[.85,.04,.85],'#493225');
    const n=7;
    for(let i=0;i<n;i++){
      const a=i*2.399+seed,r=i===0?0:.55*Math.sqrt(i/n),h=1.45+.65*rnd(seed*3+i);
      const x=Math.cos(a)*r,z=Math.sin(a)*r;
      A.que([0,.9,0],[x,h,z],.045,.035,'#28643b');
      A.dat('la',[x*.5,1.1,z*.5],[.8,.8,.8],CHON(LA,seed+i),[.7,0,-Math.cos(a)*1.1],'la');
      cuc(A,[x,h,z],.48,seed+i);
    }
  });
}
function cayQuat(L,p,s=1,seed=1,coChau=true){
  L.trong(p,seed*.8,s,A=>{
    if(coChau){
      A.dat('chau',[0,0,0],[1.25,1.25,1.25],CHON(['#a84332','#2b6f78','#b65a36','#315b8c'],seed));
      A.dat('vanh',[0,.95,0],[1.18,1.18,1.18],'#e5be7d',[PI/2,0,0]);
      A.dat('tru',[0,1.14,0],[1.06,.05,1.06],'#4c3526');
    }
    const y0=coChau?1.1:0;
    A.duong([[0,y0,0],[.12,y0+1.2,.02],[-.08,y0+2.5,0],[.1,y0+3.7,.05]],.24,.08,'#6b4b30');
    for(let j=0;j<7;j++){
      const a=j*2.399+seed,hh=y0+.8+j*.25,rr=1.25+.45*rnd(seed+j);
      const end=[Math.cos(a)*rr,y0+2.1+(j%3)*.55+.35*rnd(j+seed*2),Math.sin(a)*rr];
      const mid=[end[0]*.5,(hh+end[1])/2,end[2]*.5];
      A.duong([[0,hh,0],mid,end],.13,.035,'#705033');
      for(let k=0;k<12;k++){
        const b=k*2.399+j,t=.35+.65*rnd(seed*100+j*20+k);
        const x=end[0]*t+(rnd(seed+j*31+k)-.5)*1.25;
        const y=end[1]+(rnd(seed+j*17+k*3)-.35)*1.15;
        const z=end[2]*t+(rnd(seed+j*13+k*7)-.5)*1.25;
        A.dat('la',[x,y,z],[1.05,.95,1],CHON(LA,seed+j*12+k),[(rnd(k+j*3+seed)-.5)*2.2,b,(rnd(k*5+j+seed)-.5)*2.4],'la');
        if(k%2===0){
          A.dat('qua',[x,y-.18,z+.12],.20+.06*rnd(k+seed+j),CHON(['#FF8A1F','#ffa72e','#f27916','#ff9628'],seed+k+j),[0,0,0],'qua');
        }
      }
    }
  });
}
function nhanhDao(L,p,s=1,seed=1,ry=0){
  L.trong(p,ry,s,A=>{
    const than=[[0,0,0],[.15,1.5,0],[-.12,3,.05],[.18,4.6,-.05],[.05,6,0]];
    A.duong(than,.12,.025,'#5A3048');
    for(let j=0;j<6;j++){
      const side=j%2?1:-1,y=1.3+j*.7,w=(1.65-j*.17)*(side);
      const end=[w,y+1.15,.12*Math.sin(j+seed)];
      A.duong([[0,y,0],[w*.45,y+.4,.05],end],.065,.015,'#654054');
      for(let k=0;k<5;k++){
        const t=(k+1)/5;
        const x=mix(0,end[0],t),yy=mix(y,end[1],t)+.08;
        hoaDao(A,[x,yy,.10+.08*Math.sin(k*3+j)],.25+.09*rnd(seed*7+j*5+k),seed+j*5+k,(rnd(seed+j+k*3)-.5)*.8,(rnd(seed+k+j*2)-.5)*.5);
      }
    }
    hoaDao(A,[.05,6.05,.04],.3,seed+40);
  });
}
export function taoCanhDao(s=1){
  const g=new T.Group,L=lo(g,true);nhanhDao(L,[0,0,0],s,3);L.xong();return g;
}

// Cổng đứng: lòng cổng rộng 7,2, cao 10,4. Hai bên cùng một kiểu dùng cùng màu.
function cong(W,m,kieu,p,ry=0,vao=false){
  const root=nhom(W.g,p);root.rotation.y=ry;
  const L=lo(root,true),xanh=kieu==='quat';
  const R=3.6,H=6.8;
  const sh=new T.Shape;sh.moveTo(-R,0);sh.lineTo(R,0);sh.lineTo(R,H);
  for(let i=1;i<=40;i++){const a=i/40*PI;sh.lineTo(Math.cos(a)*R,H+Math.sin(a)*R);}
  sh.closePath();
  const face=new T.Mesh(new T.ShapeGeometry(sh,40),m.matCong);
  if(vao){
    face.visible=false;
    face.material=new T.MeshBasicMaterial({color:xanh?'#145C3E':'#FFB3D1',side:T.DoubleSide});
  }
  root.add(face);
  const mau=xanh?'#145C3E':'#E84D8A';
  const pts=[[-R,-0,0]];
  for(let y=1;y<=H;y+=1)pts.push([-R,y,0]);
  for(let i=1;i<24;i++){const a=PI-i/24*PI;pts.push([Math.cos(a)*(R+.05),H+Math.sin(a)*(R+.05),0]);}
  for(let y=H;y>=0;y--)pts.push([R,y,0]);
  L.duong(pts,.30,.30,xanh?'#285c35':'#5A3048');
  L.duong(pts.map(q=>[q[0]*1.07,q[1]===0?0:q[1]+.12,-.12]),.12,.12,mau);
  const curve=new T.CatmullRomCurve3(pts.map(q=>V(...q)));
  for(let i=0;i<70;i++){
    const t=(i+.5)/70,q=curve.getPoint(t);
    const out=V(q.x,Math.max(0,q.y-H),0).normalize();
    const a=Math.atan2(-out.x,out.y);
    for(let j=0;j<2;j++){
      const z=j?.28:-.22;
      if(xanh){
        L.dat('la',[q.x,q.y,z],[1.7,1.15+(i%3)*.15,1.4],CHON(LA,i*3+j+2),[0,j?0:PI,a+(j?-.6:.65)],'la');
      }else if(j===0&&i%2===0){
        hoaDao(L,[q.x+out.x*.15,q.y+out.y*.15,.35],.72+.15*rnd(i),i+4,0,0);
      }else{
        L.dat('canh',[q.x,q.y,z],[1.15,1.1,1.2],i%2?'#FFB3D1':'#E84D8A',[0,j?0:PI,a+(j?-.5:.5)],'hoa');
      }
    }
    if(xanh&&i%4===1)L.dat('qua',[q.x+out.x*.18,q.y+out.y*.18,.48],.34,'#FF8A1F',[0,0,0],'qua');
  }
  L.xong();

  // Hai cánh đóng mở: tâm bản lề nằm hai bên cổng.
  const canh=[];
  for(const side of [-1,1]){
    const hinge=nhom(root,[side*R,0,.08]),B=lo(hinge,true);
    for(let i=0;i<24;i++){
      const u=(i%4)/3,v=Math.floor(i/4)/5;
      const x=-side*(.25+u*(R-.5)),y=.6+v*8.6;
      if(y>H&&Math.hypot(x,y-H)>R-.3)continue;
      if(xanh)B.dat('la',[x,y,.05*Math.sin(i)],[4.0,2.25,2],CHON(LA,i+side+5),[0,0,side*(1.1+.3*Math.sin(i))],'la');
      else B.dat('canh',[x,y-.7,.05*Math.sin(i)],[3.1,2.5,2],CHON(HONG,i+side+5),[0,0,side*.25],'hoa');
    }
    B.xong();canh.push({hinge,side});
  }
  const den=new T.PointLight(xanh?'#8fe0a0':'#ff9dcb',0,15,2);den.position.set(0,5,1.5);root.add(den);
  const o={root,face,mau:xanh?'#145C3E':'#FFB3D1',mo:k=>{
    k=cl(k);
    for(const c of canh){c.hinge.rotation.y=c.side*k*1.45;c.hinge.visible=k<.995;}
    den.intensity=.0+k*8;
  }};
  o.mo(1);
  (W.cacCong||(W.cacCong=[])).push(o);
  return o;
}

function hatBay(W,loai,n,mau,seed,vung=[-18,18,-30,16]){
  const G=kho(),o=new T.InstancedMesh(G[loai],loai==='la'?chat().la:chat().hoa,n);
  for(let i=0;i<n;i++)o.setColorAt(i,C(CHON(mau,i+seed)));
  o.frustumCulled=false;W.g.add(o);
  const e=new T.Object3D;
  return b=>{
    for(let i=0;i<n;i++){
      const u=(rnd(i+seed)+lap(b)/NB*(1+i%2))%1;
      let x=mix(vung[0],vung[1],rnd(i*3+seed+1))+.6*song(b,2,i);
      const z=mix(vung[2],vung[3],rnd(i*7+seed+2));
      // Không để hạt bay sát máy hoặc che mặt nhân vật.
      if(Math.abs(x)<2.2&&z>-1)x+=x<0?-3.2:3.2;
      const s=(loai==='la'?.34:.25)*(.65+.6*rnd(i+seed+8))*Math.min(1,u*12,(1-u)*12);
      e.position.set(x,.15+(1-u)*12,z);
      e.rotation.set(song(b,3,i)*1.4,lap(b)/NB*V2+i,song(b,2,i+2)*1.3);
      e.scale.setScalar(Math.max(.001,s));e.updateMatrix();o.setMatrixAt(i,e.matrix);
    }
    o.instanceMatrix.needsUpdate=true;
  };
}

function bienHieu(cha,text,p,w=3.6,h=.9,nenMau='#8f302d',mauChu='#fff4d6',ry=0){
  const c=document.createElement('canvas');c.width=768;c.height=192;const x=c.getContext('2d');
  x.fillStyle=nenMau;x.fillRect(0,0,768,192);
  x.strokeStyle=mauChu;x.lineWidth=6;x.strokeRect(10,10,748,172);
  x.fillStyle=mauChu;x.font='700 92px sans-serif';x.textAlign='center';x.textBaseline='middle';
  x.fillText(text,384,99,700);
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;
  const g=nhom(cha,p);g.rotation.y=ry;
  const back=bong(new T.Mesh(new T.BoxGeometry(w+.12,h+.12,.16),new T.MeshStandardMaterial({color:'#5c3828',roughness:.8})));g.add(back);
  const front=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.7}));front.position.z=.085;g.add(front);
  return g;
}

// Mốc cúi né, đơn vị giây. Mỗi người giữ cúi ít nhất 1,2 giây.
export const MOC_CUI={lan1:.8,lan2:18.5};
function mucCui(t,i){
  const d=i*.035;
  const a=kh(t,.8+d,.98+d)*(1-kh(t,2.4+d,2.7+d));
  const b=kh(t,18.5,18.68)*(1-kh(t,22.0,22.8));
  return Math.max(a,b);
}

// Đúng 3 mẫu người đi chợ, mặt đơn giản, dùng lại hình và chất liệu.
const MAU_NGUOI=[
  {ao:'#b84742',quan:'#303e59',da:'#e8b88f',non:'la'},
  {ao:'#d5a441',quan:'#3d354b',da:'#d9a77e',non:'bun'},
  {ao:'#397f87',quan:'#4b4038',da:'#f0c9a3',non:'mu'},
];
const MAU_DA_DUNG=[];
function taoNguoi(cha,mau,p,s=1){
  if(MAU_DA_DUNG[mau]){
    const root=MAU_DA_DUNG[mau].root.clone(true);root.position.set(...p);root.scale.setScalar(s);cha.add(root);
    return {root,legs:root.children[0],body:root.children[1],mau};
  }
  const M=MAU_NGUOI[mau],root=nhom(cha,p);root.scale.setScalar(s);
  const legs=nhom(root),body=nhom(root,[0,1.55,0]),A=lo(legs,true),B=lo(body,true);
  for(const side of [-1,1]){
    A.que([side*.25,.18,0],[side*.25,1.65,0],.20,.23,M.quan);
    A.dat('cau',[side*.25,.14,.12],[.25,.14,.40],'#302a2b');
  }
  B.dat('than',[0,0,0],[1,1,.72],M.ao);
  B.dat('cau',[0,1.95,0],[.64,.72,.59],M.da);
  B.dat('cau',[0,2.22,-.12],[.66,.50,.53],'#302723');
  for(const side of [-1,1]){
    B.que([side*.48,1.15,0],[side*.72,.65,.22],.16,.14,M.ao);
    B.que([side*.72,.65,.22],[side*.38,.55,.65],.14,.12,M.da);
    B.dat('cau',[side*.21,2.02,.545],[.065,.085,.045],'#282322');
    B.dat('cau',[side*.36,1.82,.49],[.11,.065,.04],'#d99b80');
  }
  B.dat('cau',[0,1.91,.60],[.09,.10,.10],M.da);
  B.dat('cau',[0,1.72,.565],[.12,.035,.035],'#784737');
  if(mau===0){
    B.dat('non',[0,2.75,0],[1.15,.72,1.15],'#e6ce96');
    B.dat('vanh',[0,2.41,0],[1.13,1.13,1.13],'#c7aa70',[PI/2,0,0]);
    B.que([0,.1,.7],[0,1.0,.85],.10,.20,'#d8c49b');
    for(let k=0;k<4;k++)cuc(B,[(k-1.5)*.25,1.05+(k%2)*.18,.88],.34,k+8);
  }else if(mau===1){
    B.dat('cau',[0,2.65,-.20],.30,'#302723');
    B.que([0,.2,0],[0,1.5,.05],.08,.08,'#b84742');
    cayQuat(B,[0,-.12,.95],.25,4,true);
  }else{
    B.dat('cau',[0,2.43,-.02],[.66,.32,.59],'#314f62');
    B.dat('cau',[0,2.35,.48],[.55,.08,.43],'#314f62');
    for(let k=0;k<2;k++){
      B.dat('hop',[(k-.5)*.42,.8,.72],[.36,.55,.05],'#c93636',[0,0,(k-.5)*-.25]);
      B.dat('cau',[(k-.5)*.42,.82,.76],[.08,.08,.025],'#f2ce70');
    }
  }
  A.xong();B.xong();
  const o={root,legs,body,mau};MAU_DA_DUNG[mau]=o;return o;
}

// ================= 1. CHỢ HOA TẾT =================
export function taoChoHoa(m,font){
  const W=nen(m,{troi:[[-.2,'#302847'],[0,'#80618b'],[.14,'#5c4d83'],[.38,'#3D356E'],[1,'#211e48']],nang:'#ffe0b5',denTroi:'#d6d0ff',dat:'#684033',vien:'#b9a8ff',suong:'#51466f'});
  const g=W.g,L=lo(g);
  matDat(W,'cho','#8A4B3C','gach');

  // Sạp hai bên, chừa lối giữa và khoảng trước máy.
  const ten=['HOA ĐÀO','CÂY QUẤT','HOA CÚC'];
  for(const side of [-1,1])for(let j=0;j<3;j++){
    const x=side*(7.4+(j%2)*.5),z=-1.5-j*7.2,seed=10+j*13+(side>0?5:0);
    L.trong([x,0,z],-side*PI/2.8,1,A=>{
      for(const sx of [-1,1])for(const sz of [-1,1])A.que([sx*3,0,sz*1.8],[sx*3,sz>0?5.7:6.4,sz],.12,.12,'#765039');
      for(let k=0;k<8;k++){
        const xx=-2.8+k*.8;
        A.dat('hop',[xx,6.1,0],[.81,.12,4.5],k%2?'#e8d7b1':'#2E8C8A',[-.15,0,0]);
        A.dat('hop',[xx,5.55,2.25],[.81,.65,.08],k%2?'#e8d7b1':'#2E8C8A');
      }
      A.dat('hop',[0,2.5,-1.85],[6,5,.16],j%2?'#684653':'#594454');
      for(let k=0;k<12;k++)A.dat('hop',[-2.75+k*.5,2.5,-1.74],[.035,5,.04],'#3f3039');
      A.dat('hop',[0,1.0,.8],[5.6,.18,1.8],'#9a6844');
      for(const sx of [-1,1])A.dat('hop',[sx*2.4,.48,.8],[.16,.96,1.5],'#684631');
      for(let k=0;k<5;k++){
        A.dat('hop',[-2+k,4.8,-1.68],[.34,.53,.04],'#bd3434');
        A.dat('hop',[-2+k,4.8,-1.65],[.13,.13,.025],'#eac36d',[0,0,PI/4]);
      }
      const type=(j+(side>0?1:0))%3;
      if(type===0){
        for(let k=0;k<3;k++){
          const xx=-1.9+k*1.9;
          A.dat('tru',[xx,.55,-.4],[.52,1.1,.52],'#506c78');
          for(let q=0;q<2;q++)nhanhDao(A,[xx+(q-.5)*.25,.5,-.4+(q%2)*.1],.72,seed+k*3+q,(q-.5)*.5);
        }
      }else if(type===1){
        for(let k=0;k<3;k++)cayQuat(A,[-1.9+k*1.9,0,-.2],.78+.12*(k%2),seed+k);
      }else{
        for(let k=0;k<4;k++)chauHoa(A,[-2+k*1.3,0,-.2],.85,CHON(['#b9573c','#397d80','#a74752'],seed+k),seed+k);
      }
      for(let k=0;k<3;k++)chauHoa(A,[-1.8+k*1.8,1.09,.85],.43,'#b96b42',seed+20+k);
    });
    const type=(j+(side>0?1:0))%3;
    // Biển treo dưới mái phía trước sạp.
    const ry=-side*PI/2.8,lx=0,lz=2.33;
    const px=x+Math.sin(ry)*lz,pz=z+Math.cos(ry)*lz;
    bienHieu(g,ten[type],[px+lx,5.0,pz],2.8,.72,['#8c3437','#245e50','#3e527b'][type]);
  }

  // Dãy nhà phố phía xa.
  for(let i=0;i<12;i++){
    const x=-33+i*6,h=11+7*rnd(i+80),z=-39-3*rnd(i+90);
    L.dat('hop',[x,h/2,z],[5.6,h,5],CHON(['#51466d','#62506f','#45466d','#6c536c'],i+3));
    L.dat('hop',[x,h+.15,z],[6,.35,5.4],'#3b3155');
    for(let r=0;r<3;r++)for(let c=0;c<2;c++){
      const y=3+r*3.2;
      L.dat('hop',[x-1.3+c*2.6,y,z+2.53],[1.25,1.85,.08],(i+r+c)%3===0?'#e6b978':'#393552',[0,0,0],(i+r+c)%3===0?'sang':'thuong');
      L.dat('hop',[x-1.3+c*2.6,y-.98,z+2.72],[1.65,.12,.45],'#75617b');
    }
  }

  // Chậu hoa sát mép lối đi, không đặt trước máy.
  for(const side of [-1,1])for(let j=0;j<5;j++){
    chauHoa(L,[side*(4.9+(j%2)*.45),0,-7.5-j*3.1],.72,j%2?'#a94e38':'#356f75',100+j+(side>0?20:0));
  }

  // Dây đèn lồng bắc ngang, đủ cao để không che mặt.
  W.longDen=[];
  for(let j=0;j<4;j++){
    const z=-3-j*7,pts=[];
    for(let k=0;k<=12;k++){const x=-10+k*20/12;pts.push([x,10.2-1.15*Math.sin(k/12*PI),z]);}
    L.duong(pts,.035,.035,'#302936');
    for(let k=0;k<7;k++){
      const x=-7.5+k*2.5,y=10.2-1.15*Math.sin((x+10)/20*PI);
      const o=nhom(g,[x,y,z]),B=lo(o,true);
      B.que([0,0,0],[0,-.35,0],.025,.025,'#302936');
      B.dat('cau',[0,-.85,0],[.43,.52,.43],k%3===0?'#f3b74e':'#dc4d3d',[0,0,0],'sang');
      for(const yy of [-.34,-1.36])B.dat('tru',[0,yy,0],[.22,.12,.22],'#e7bd70');
      for(let q=0;q<6;q++){const a=q/6*V2;B.duong([[0,-.34,0],[Math.cos(a)*.43,-.85,Math.sin(a)*.43],[0,-1.36,0]],.018,.018,'#b83e34');}
      B.que([0,-1.4,0],[0,-1.8,0],.06,.09,'#efbd62');
      B.xong();W.longDen.push(o);
    }
  }
  // Rắc cánh hoa và lá nhỏ trên mặt chợ.
  for(let i=0;i<130;i++){
    const x=(rnd(i+300)-.5)*15,z=12-rnd(i+500)*43;
    L.dat(i%4?'canh':'la',[x,.025+(i%3)*.004,z],i%4?.22:.3,i%4?CHON(HONG,i):CHON(LA,i),[-PI/2,0,rnd(i+700)*V2],'hoa');
  }
  L.xong();

  // Sáu người đầu nằm sau Bé Dê, thấy cùng lúc ở góc máy rộng.
  const viTri=[[-4.0,0,-3.8],[-2.45,0,-5.1],[-.85,0,-6.0],[.9,0,-5.8],[2.5,0,-4.9],[4.05,0,-3.6],
               [-5.0,0,-10],[4.8,0,-11.5],[-1.0,0,-19],[1.0,0,-19]];
  W.nguoi=viTri.map((p,i)=>{
    const o=taoNguoi(g,i%3,p,i<6?1.02:.95);
    o.root.rotation.y=(i%2?-.12:.12)-p[0]*.035;
    return o;
  });

  const a=cong(W,m,'quat',[-4.7,0,-23],0,false);
  const b=cong(W,m,'dao',[4.7,0,-23],0,true);
  // Cổng về là vòm hoa đào cố định phía sau bên phải chợ.
  W.cong=a.face;W.congRa=a;W.congVao=b;
  W.mauCong={vao:b.mau,ra:a.mau};
  const bay=hatBay(W,'canh',65,HONG,21);
  W.dat=(n,opt={})=>{
    const t=lap(n)*.5;
    W.nguoi.forEach((o,i)=>{
      let k=mucCui(t,i<6?i:5+(i%2));
      if(opt.cui!=null)k=opt.cui;
      o.body.position.y=1.55-k*.65;
      o.body.rotation.x=k*1.05;
      o.body.position.z=k*.15;
      o.legs.scale.y=1-k*.40;
      o.root.position.y=0;
    });
    W.longDen.forEach((o,i)=>{o.rotation.z=.045*song(n,3,i*.7);});
    a.mo(opt.mo!=null?opt.mo:t<8?(t<1.5?0:kh(t,2.5,3.4)):1);
    // Cổng về chỉ mở khi Bé Dê quay lại chợ.
    const ve=t>=16&&t<18.5?1-kh(t,17.4,18.2):0;
    b.mo(opt.mo!=null?opt.mo:ve);
    b.face.visible=opt.mo!=null?false:ve>.001;
    bay(n);
  };
  W.dat(0);return W;
}

// ================= 2. RỪNG QUẤT KHỔNG LỒ =================
export function taoRungQuat(m,font){
  const W=nen(m,{troi:[[-.2,'#164c35'],[0,'#6FAE7A'],[.16,'#4d9868'],[.45,'#216847'],[1,'#103d32']],nang:'#fff0c4',denTroi:'#d9f5d5',dat:'#244e30',vien:'#ffc477',suong:'#6FAE7A'});
  const g=W.g,L=lo(g);
  matDat(W,'rung','#315f35');

  // Thân cây cao như cột, tán lá và quả khổng lồ.
  let count=0;
  for(let j=0;j<20;j++){
    const side=j%2?1:-1,row=Math.floor(j/2);
    const x=side*(8.5+5.5*rnd(j+20)+(row%2)*2),z=7-row*5.3-rnd(j+40)*2;
    const h=17+8*rnd(j+60),r=.75+.55*rnd(j+80);
    L.duong([[x,-.1,z],[x+.3,h*.3,z-.1],[x-.2,h*.65,z+.2],[x+.4,h,z]],r*1.25,r*.35,'#654b32');
    for(let k=0;k<5;k++){
      const a=k/5*V2+j;
      L.duong([[x,1.3,z],[x+Math.cos(a)*1.4,.35,z+Math.sin(a)*1.4],[x+Math.cos(a)*2.7,.02,z+Math.sin(a)*2.7]],r*.55,.08,'#60462f');
    }
    for(let k=0;k<4;k++){
      const y=h*(.48+k*.13),a=k*2.1+j;
      const ex=x-side*(2.5+2*rnd(j*4+k))+Math.cos(a)*1.4,ez=z+Math.sin(a)*2.6;
      L.duong([[x,y,z],[mix(x,ex,.5),y+.5,mix(z,ez,.5)],[ex,y+1.7,ez]],r*.48,.12,'#6b5034');
      for(let q=0;q<14;q++){
        const id=count++;
        const px=ex+(rnd(id+1000)-.5)*5.2,py=y+1.5+(rnd(id+2000)-.4)*3.0,pz=ez+(rnd(id+3000)-.5)*4.5;
        L.dat('la',[px,py,pz],[3.0+rnd(id+4)*1.6,2.5+rnd(id+5),3],CHON(LA,id+3),[(rnd(id+6)-.5)*2.4,rnd(id+7)*V2,(rnd(id+8)-.5)*2.5],'la');
        if(q%3===0){
          const s=.65+.65*rnd(id+9);
          L.que([px,py+.2,pz],[px,py-.45,pz],.07,.05,'#4e5930');
          L.dat('qua',[px,py-.45-s,pz],s,CHON(['#FF8A1F','#ffa331','#f47b12'],id),[0,0,0],'qua');
          L.dat('tru',[px,py-.43,pz],[s*.25,.10,s*.25],'#395e2d');
        }
      }
    }
  }
  // Hàng cây cuối rừng, chừa khe giữa cho cổng 2.
  for(let i=0;i<12;i++){
    const x=-32+i*5.8,z=-43-4*rnd(i+90);
    L.que([x,0,z],[x+.4,22,z],1.2,.5,'#3d5c39');
    for(let k=0;k<8;k++)L.dat('cau',[x+(rnd(i*9+k)-.5)*7,16+rnd(i*7+k+4)*10,z],[4,3,3],CHON(LA,i+k));
  }

  // Lá lớn làm bậc, rêu, cỏ và hoa quất trắng.
  for(const side of [-1,1])for(let j=0;j<5;j++){
    const x=side*(4.5+j*.65),z=-2-j*4.3;
    L.dat('cau',[x,.25,z],[2.0,.65,1.6],j%2?'#426f38':'#365f32');
    L.que([x,.2,z],[x-side*.3,1.0+j*.28,z],.2,.12,'#55713a');
    L.dat('la',[x+side*1.8,1.15+j*.28,z],[4.3,3.8,3.5],CHON(LA,j+2),[-PI/2+.08,0,side*PI/2],'la');
  }
  for(let i=0;i<220;i++){
    const x=(rnd(i+4000)-.5)*42,z=15-rnd(i+4500)*58;
    if(Math.abs(x)<3.3)continue;
    const s=.35+.8*rnd(i+5000);
    for(let k=0;k<3;k++)L.dat('la',[x,.02,z],[s,s*1.3,s],CHON(LA,i+k+1),[.25+(k*.12),k*2.1+i, (k-1)*.45],'la');
    if(i%8===0){
      for(let k=0;k<5;k++){
        const q=new T.Quaternion().setFromAxisAngle(V(0,1,0),k/5*V2).multiply(new T.Quaternion().setFromAxisAngle(V(1,0,0),-1.3));
        L.ma('canh',new T.Matrix4().compose(V(x,.35,z),q,V(.5,.5,.5)),'#fff3d7','hoa');
      }
    }
  }
  L.xong();

  function quaRoi(p,s){
    const o=nhom(g,p),B=lo(o,true);
    B.dat('qua',[0,0,0],[s,s/1.12,s],'#FF8A1F',[0,0,0],'qua');
    for(let k=0;k<5;k++){
      const q=new T.Quaternion().setFromAxisAngle(V(0,1,0),k/5*V2).multiply(new T.Quaternion().setFromAxisAngle(V(1,0,0),-1.45));
      B.ma('la',new T.Matrix4().compose(V(0,s*.98,0),q,V(s*.65,s*.65,s*.65)),'#285f32','la');
    }
    B.que([0,s*.95,0],[.08*s,s*1.3,0],s*.07,s*.05,'#5d5730');
    // Đốm vỏ nhỏ để thấy quả đang lăn.
    for(let k=0;k<16;k++){
      const y=1-2*(k+.5)/16,r=Math.sqrt(1-y*y),a=k*2.399;
      B.dat('cau',[Math.cos(a)*r*s,y*s,Math.sin(a)*r*s],s*.035,k%2?'#f47e16':'#ffab45');
    }
    B.xong();return o;
  }
  W.quaLan=quaRoi([0,.95,-3.6],.95);
  W.cacQua=[[-4.2,.8,-1, .8],[4.3,1.2,-5,1.2],[-5.3,1.5,-12,1.5],[5.5,.7,-14,.7],[-3.9,.55,-20,.55],[6.8,1.6,5,1.6]]
    .map(([x,y,z,s])=>quaRoi([x,y,z],s));

  const vao=cong(W,m,'quat',[0,0,11],PI,true);
  const ra=cong(W,m,'dao',[0,0,-24],0,false);
  // Hai góc thử phía sau vẫn thấy cổng; cổng vào được đặt lệch để không chắn máy mặc định.
  vao.root.position.set(-6.5,0,10);vao.root.rotation.y=PI-.48;
  W.cong=ra.face;W.congRa=ra;W.congVao=vao;W.mauCong={vao:vao.mau,ra:ra.mau};
  const bay=hatBay(W,'la',55,LA.slice(1),77),hoa=hatBay(W,'canh',30,['#fff1cc','#ffe6a0'],117);
  W.dat=(n,opt={})=>{
    const t=lap(n)*.5;
    const k=kh(t,6.6,7.5);
    W.quaLan.position.set(k*1.4,.95,-3.6);
    W.quaLan.rotation.set(0,0,-k*1.4/.95);
    // Trả quả về vị trí đầu khi Bé Dê đã rời rừng, không thấy trên hình.
    if(t>=10||t<4){W.quaLan.position.set(0,.95,-3.6);W.quaLan.rotation.set(0,0,0);}
    W.cacQua.forEach((o,i)=>{o.rotation.z=.025*song(n,2,i);});
    ra.mo(opt.mo!=null?opt.mo:kh(t,7.7,8.6)*(1-kh(t,23,23.5)));
    vao.mo(1);
    const hong=kh(t,7.8,9)*(t<10?1:0);
    W.den.suong.color.copy(C('#6FAE7A')).lerp(C('#d89fbe'),hong*.65);
    bay(n);hoa(n);
  };
  W.dat(0);return W;
}

// ================= 3. VƯỜN HOA ĐÀO HỒNG =================
export function taoVuonDao(m,font){
  const W=nen(m,{troi:[[-.2,'#8d527e'],[0,'#e7abc9'],[.16,'#d7b2dc'],[.45,'#B9A4E8'],[1,'#8875bd']],nang:'#fff0ef',denTroi:'#f5e6ff',dat:'#80506e',vien:'#ffe0ef',suong:'#dcb6d7',kn:2.55});
  const g=W.g,L=lo(g);
  matDat(W,'dao','#80516d');

  // Cầu cành đào rộng, mặt trên sát y=0 để Bé Dê đứng không lún.
  L.duong([[0,-.65,18],[.25,-.65,8],[-.2,-.65,-3],[.2,-.65,-14],[0,-.65,-27]],.65,.65,'#5A3048');
  for(let i=0;i<35;i++){
    const z=17-i*1.28,x=.14*Math.sin(i*.45);
    L.dat('hop',[x,-.10,z],[5.4+.35*Math.sin(i*.7),.24,1.20],CHON(['#795064','#6d465c','#82596a'],i+10),[0,.025*Math.sin(i),0]);
    if(i%3===0)for(const side of [-1,1]){
      L.duong([[side*2.6,-.2,z],[side*3.1,.65,z+.1],[side*2.9,1.25,z]],.13,.08,'#5A3048');
    }
  }
  for(const side of [-1,1]){
    const pts=[];for(let i=0;i<=12;i++){const z=17-i*3.7;pts.push([side*2.95,1.15+.12*Math.sin(i),z]);}
    L.duong(pts,.10,.10,'#654057');
  }

  // Cây đào hai bên, cành uốn vươn vào trong.
  for(let j=0;j<16;j++){
    const side=j%2?1:-1,row=Math.floor(j/2);
    const x=side*(7+4*rnd(j+120)),z=8-row*5.6,h=10+5*rnd(j+140);
    L.duong([[x,0,z],[x+side*.8,3,z+.2],[x-side*.2,6,z],[x-side*1.2,h,z-.3]],.8,.18,'#5A3048');
    for(let k=0;k<5;k++){
      const a=k*2.399+j;
      const start=[x-side*.3,4.5+k*1.05,z];
      const end=[x-side*(1.3+2.8*rnd(j*5+k))+Math.cos(a)*1.5,h-1.5+(k%3)*1.15,z+Math.sin(a)*3];
      const mid=[mix(start[0],end[0],.45)+side*.3,mix(start[1],end[1],.7),mix(start[2],end[2],.5)];
      L.duong([start,mid,end],.32,.07,'#654057');
      L.que(mid,[end[0]+side*1.8,end[1]+.7,end[2]+1.2],.13,.035,'#654057');
      for(let q=0;q<16;q++){
        const id=j*100+k*16+q,t=.25+.75*rnd(id+6000);
        const px=mix(mid[0],end[0],t)+(rnd(id+6100)-.5)*3.3;
        const py=mix(mid[1],end[1],t)+(rnd(id+6200)-.4)*2.5;
        const pz=mix(mid[2],end[2],t)+(rnd(id+6300)-.5)*3.1;
        hoaDao(L,[px,py,pz],.48+.38*rnd(id+6400),id+1,(rnd(id+6500)-.5)*1.5,(rnd(id+6600)-.5)*1.1);
        if(q%5===0)L.dat('cau',[px+.2,py-.3,pz],[.13,.22,.13],'#d83d7d');
      }
    }
  }
  // Núi xa màu tím hồng.
  for(let i=0;i<10;i++)L.dat('cau',[-45+i*10,-2,-55-5*rnd(i+200)],[11,12+9*rnd(i+210),8],i%2?'#b995ca':'#c5a2cf');

  // Đá và khóm hoa dưới cầu.
  for(let i=0;i<70;i++){
    const side=i%2?1:-1,x=side*(3.6+rnd(i+7000)*22),z=15-rnd(i+7100)*52;
    if(i%3===0)L.dat('cau',[x,.2,z],[.6+rnd(i)*1.1,.4+rnd(i+1)*.5,.7+rnd(i+2)],'#967087',[0,i,0]);
    else for(let k=0;k<3;k++)L.dat('la',[x,.02,z],[1.2,1.0+.5*rnd(i+k),1.2],k%2?'#657b59':'#4f6d59',[.3,k*2.1,0],'la');
  }
  for(let i=0;i<110;i++){
    const x=(rnd(i+8000)-.5)*5,z=16-rnd(i+8100)*42;
    L.dat('canh',[x,.035,z],.18+.15*rnd(i+8200),CHON(HONG,i),[-PI/2,0,rnd(i+8300)*V2],'hoa');
  }
  L.xong();

  // Bông đào lớn hình bát, nơi Bé Dê rơi vào ở lần thử 3.
  W.hoaBat=nhom(g,[0,.04,-3.5]);
  W.canhBat=[];
  {
    const B=lo(W.hoaBat);
    B.dat('cau',[0,.18,0],[1.25,.25,1.25],'#d93670');
    for(let k=0;k<12;k++){
      const a=k/12*V2;
      B.que([Math.cos(a)*.3,.3,Math.sin(a)*.3],[Math.cos(a)*.65,.85+(k%3)*.1,Math.sin(a)*.65],.035,.025,'#f3cf73');
      B.dat('cau',[Math.cos(a)*.65,.85+(k%3)*.1,Math.sin(a)*.65],.09,'#ffe59a');
    }
    B.xong();
    for(let k=0;k<5;k++){
      const pivot=nhom(W.hoaBat),tilt=nhom(pivot),P=lo(tilt);
      pivot.rotation.y=k/5*V2;
      P.dat('canh',[0,.15,0],[3.3,2.8,3.3],k%2?'#FFB3D1':'#f477aa',[0,0,0],'hoa');
      P.xong();W.canhBat.push(tilt);
    }
  }
  const vao=cong(W,m,'dao',[-6.5,0,10],PI-.48,true);
  const ra=cong(W,m,'dao',[0,0,-26],0,false);
  W.cong=ra.face;W.congRa=ra;W.congVao=vao;W.mauCong={vao:vao.mau,ra:ra.mau};
  const bay=hatBay(W,'canh',150,HONG,201);
  W.dat=(n,opt={})=>{
    const t=lap(n)*.5;
    const khep=kh(t,10.9,11.15)*(1-kh(t,11.25,11.5));
    W.canhBat.forEach((o,i)=>{o.rotation.x=mix(1.18,.48,khep)+.025*song(n,3,i);});
    ra.mo(opt.mo!=null?opt.mo:kh(t,15.2,16.1)*(1-kh(t,23,23.5)));
    vao.mo(1);bay(n);
  };
  W.dat(0);return W;
}
