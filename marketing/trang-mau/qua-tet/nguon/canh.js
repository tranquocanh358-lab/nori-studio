// Dựng cảnh hộp quà bằng three.js + rapier (cho đồ ăn rơi vào khay), xuất cảnh cho doi.cpp
// NM=<node_modules có three, rapier> node canh.js <cảnh> <thư mục hoa văn> <ra.bin>
const path=require('path'),fs=require('fs'),{execFileSync}=require('child_process'),{createRequire}=require('module'),{pathToFileURL}=require('url');
const NM=process.env.NM,[, ,CANH,HV,RA]=process.argv,KHO=JSON.parse(fs.readFileSync(HV+'/kho.json'));
(async()=>{const T=await import(pathToFileURL(NM+'/three/build/three.module.js')),{RoundedBoxGeometry}=await import(pathToFileURL(NM+'/three/examples/jsm/geometries/RoundedBoxGeometry.js')),{mergeVertices}=await import(pathToFileURL(NM+'/three/examples/jsm/utils/BufferGeometryUtils.js'));const RP=require(NM+'/@dimforge/rapier3d-compat');await RP.init();
const V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
let sd=7;const R=()=>{sd=(sd*1664525+1013904223)%4294967296;return sd/4294967296},rr=(a,b)=>a+(b-a)*R();
const bam=(x,y,z)=>{let h=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(z,1274126177)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967295};
const nh=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),f=t=>t*t*(3-2*t),a=f(x-X),b=f(y-Y),c=f(z-Z);let r=0;for(let i=0;i<8;i++)r+=bam(X+(i&1),Y+(i>>1&1),Z+(i>>2))*((i&1)?a:1-a)*((i&2)?b:1-b)*((i&4)?c:1-c);return r};
const fb=(x,y,z,n=4)=>{let s=0,a=.5;for(let i=0;i<n;i++){s+=a*nh(x,y,z);x=x*2.03+5.1;y=y*2.03+1.7;z=z*2.03+9.2;a*=.5}return s/(1-a*2)},go=(x,y,z,n)=>1-Math.abs(2*fb(x,y,z,n)-1); // go: gờ nhăn
const li=c=>{const k=new T.Color(c);return[k.r,k.g,k.b]};
// ---- vật liệu
const TEX=[],texi={};const tex=(n,s)=>{const k=n;if(!(k in texi)){texi[k]=TEX.length;TEX.push([n,s])}return texi[k]};
const MAT=[];const KIM=[.90,.66,.40];
const vl=(c,o={})=>{const q={nh:.5,kl:0,f0:.04,loai:0,mfp:0,map:-1,mask:-1,tan:0,go:0,kim:KIM,nhk:.24,dap:0,loang:0,muoi:0,mm:[.9,.88,.84],tl:1,ml:[0,0,0],tm:8,...o};c=typeof c=='string'?li(c):c;const ml=typeof q.ml=='string'?li(q.ml):q.ml,mm=typeof q.mm=='string'?li(q.mm):q.mm;MAT.push([...c,q.nh,q.kl,q.f0,q.loai,q.mfp,q.map,q.mask,q.tan,q.go,...q.kim,q.nhk,q.dap,q.loang,q.muoi,...mm,q.tl,...ml,0,q.tm,...Array(12).fill(0)]);return MAT.length-1};
const giay={tan:55,go:.05};// thớ giấy
const mMan=vl([.150,.0035,.026],{nh:.46,f0:.028,...giay}),mDao=vl('#F4B9BE',{nh:.62,...giay}),mDaoS=vl('#F8CDD0',{nh:.65,...giay}),mGiay=vl('#FBF3EA',{nh:.6,...giay}),mQuatG=vl('#F28C1E',{nh:.45,...giay});
const hv=(n,o={})=>vl([1,1,1],{nh:.44,f0:.028,map:tex(n,1),mask:tex(n+'-m',0),dap:-.012,...giay,...o});
const mNap=hv('nap',{dap:-.02});
const mKim=vl([.86,.66,.42],{nh:.27,kl:1}),mKimS=vl([.9,.7,.46],{nh:.2,kl:1});
const mQuat=vl([.93,.27,.004],{nh:.1,f0:.06,mfp:.4,loang:.7,tl:.7,ml:[.80,.135,.002],tan:9,go:.05}),mCuong=vl('#5b4a1c',{nh:.7});
const mMo=vl([.27,.024,.016],{nh:.17,f0:.055,mfp:.1,loang:.8,tl:1.1,ml:[.07,.008,.010],muoi:.24,mm:[.46,.20,.07],tm:16,tan:9,go:.22}),mGung=vl([.86,.58,.16],{nh:.4,mfp:.12,tan:14,go:.2});
const mDaoK=vl([1,1,1],{nh:.24,f0:.045,mfp:.26,map:tex('ruotdao',1),loang:.35,tl:1.1,ml:[.72,.12,.015],tan:7,go:.16,muoi:.10,mm:[.95,.85,.74],tm:26});
const mDieu=vl([.84,.54,.24],{nh:.42,mfp:.07,loang:.7,tl:1.25,ml:[.55,.23,.06],muoi:.27,mm:[.97,.96,.93],tm:12,tan:10,go:.12});
const mMat=vl([.90,.42,.03],{nh:.08,mfp:1.1}),mKinh=vl([.97,.985,.975],{loai:1});
const mNen=n=>vl(n,{nh:.8,f0:.02,loai:3});
// ---- gom tam giác
const TR=[];let ob=0;const v3=new T.Vector3;
function them(g,m,mt,uvf){ob++;g=g.index?g.toNonIndexed():g;if(!g.attributes.normal)g.computeVertexNormals();const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv,N=new T.Matrix3().getNormalMatrix(m),q=[];for(let i=0;i<p.count;i+=3){const b=Buffer.alloc(104);for(let k=0;k<3;k++){v3.fromBufferAttribute(p,i+k);const uv=uvf?uvf(v3):u?[u.getX(i+k),u.getY(i+k)]:[0,0];v3.applyMatrix4(m);b.writeFloatLE(v3.x,k*12);b.writeFloatLE(v3.y,k*12+4);b.writeFloatLE(v3.z,k*12+8);v3.fromBufferAttribute(n,i+k).applyMatrix3(N).normalize();b.writeFloatLE(v3.x,36+k*12);b.writeFloatLE(v3.y,40+k*12);b.writeFloatLE(v3.z,44+k*12);b.writeFloatLE(uv[0],72+k*8);b.writeFloatLE(uv[1],76+k*8)}b.writeInt32LE(mt,96);b.writeInt32LE(ob,100);TR.push(b)}}
const M=(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1)=>new T.Matrix4().compose(V(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz,'YXZ')),V(s,s,s)),X=(a,b)=>a.clone().multiply(b);
const hop=(w,h,d,r=.06)=>new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01));
const tien=(p,n=96)=>{const g=new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),n);return g};
// ---- hộp: W x D, gốc ở giữa đáy
const W=34,D=25,H=8.2,ng=mM=>mM;
function de(G){const t=.26;for(const s of[1,-1]){them(hop(W,H,t),X(G,M(0,H/2,s*(D/2-t/2))),mMan);them(hop(t,H,D-.02),X(G,M(s*(W/2-t/2),H/2,0)),mMan);them(hop(W-2*t,H-.9,.08,.03),X(G,M(0,(H-.9)/2+.2,s*(D/2-t-.03))),mDao);them(hop(.08,H-.9,D-2*t,.03),X(G,M(s*(W/2-t-.03),(H-.9)/2+.2,0)),mDao)}them(hop(W-.05,.3,D-.05),X(G,M(0,.15,0)),mMan)}
const WL=W+.6,DL=D+.6,HL=3.6;
function nap(G,m=mNap){ // mặt nắp ở y=0 hướng lên, thành rủ xuống
 them(hop(WL,.3,DL,.09),X(G,M(0,-.15,0)),m,p=>[cl(p.x/WL+.5),cl(.5-p.z/DL)]);for(const s of[1,-1]){them(hop(WL,HL,.26,.09),X(G,M(0,-HL/2,s*(DL/2-.13))),mMan);them(hop(.26,HL,DL,.09),X(G,M(s*(WL/2-.13),-HL/2,0)),mMan)}them(hop(WL-.5,.06,DL-.5,.02),X(G,M(0,-.33,0)),mDao)}
const dong=(G,m)=>{de(G);nap(X(G,M(0,H+.32,0)),m)};
// ---- lòng hộp: tấm lót khoét ô
const SAU=2.7,YP=5.3,xs=[-11,0,11],zs=[-6.05,6.05],OW=9.9,OD=10.9;
const bo=(w,h,r,P=T.Shape)=>{const s=new P,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const dich=(p,x,y)=>{const q=new T.Path(p.getPoints(20).map(a=>new T.Vector2(a.x+x,a.y+y)));return q};
const VT={tra:[0,0],quat:[1,0],man:[2,0],dao:[0,1],dieu:[1,1],mat:[2,1]},RT=4.69,RM=3.76;
function lot(G){const s=bo(W-.62,D-.62,.1);for(const k in VT){const x=xs[VT[k][0]],y=-zs[VT[k][1]];s.holes.push(k=='tra'||k=='mat'?new T.Path().absarc(x,y,k=='tra'?RT:RM,0,Math.PI*2,true):dich(bo(OW,OD,1.5,T.Path),x,y))}
 const g=new T.ExtrudeGeometry(s,{depth:.16,bevelEnabled:true,bevelThickness:.05,bevelSize:.05,bevelOffset:-.05,bevelSegments:3,curveSegments:48});them(g,X(G,M(0,YP-.2,0,-Math.PI/2)),mDao);
 for(const k in VT){const x=xs[VT[k][0]],z=zs[VT[k][1]];if(k=='tra'||k=='mat')continue;
  // khay giấy có vành
  const out=bo(OW+.55,OD+.55,1.75);out.holes.push(dich(bo(OW-.35,OD-.35,1.35,T.Path),0,0));them(new T.ExtrudeGeometry(out,{depth:.03,bevelEnabled:true,bevelThickness:.05,bevelSize:.05,bevelOffset:-.05,bevelSegments:4,curveSegments:32}),X(G,M(x,YP+.09,z,-Math.PI/2)),mGiay);
  const w=bo(OW-.2,OD-.2,1.4);w.holes.push(dich(bo(OW-.36,OD-.36,1.34,T.Path),0,0));them(new T.ExtrudeGeometry(w,{depth:SAU+.1,bevelEnabled:false,curveSegments:32}),X(G,M(x,YP-SAU,z,-Math.PI/2)),mGiay);
  them(new T.ExtrudeGeometry(bo(OW-.2,OD-.2,1.4),{depth:.1,bevelEnabled:false,curveSegments:32}),X(G,M(x,YP-SAU-.03,z,-Math.PI/2)),mGiay)}}
// ---- đồ ăn
const cau=(n,f)=>{let g=new T.IcosahedronGeometry(1,n);g.deleteAttribute('uv');g.deleteAttribute('normal');g=mergeVertices(g,1e-5);const p=g.attributes.position;for(let i=0;i<p.count;i++){v3.fromBufferAttribute(p,i);const q=f(v3.x,v3.y,v3.z);p.setXYZ(i,...q)}g.computeVertexNormals();return g};
const quat=s=>{const k=5+s%2,ph=s*1.3,bep=.74+.06*(s%3);return cau(44,(x,y,z)=>{const a=Math.atan2(z,x)+ph,h=Math.hypot(x,z);let d=((a/(Math.PI*2)*k)%1+1)%1-.5;d*=Math.PI*2/k;const w=.04+.04*(1-y*y),kh=Math.exp(-(d*d*h*h)/(w*w))*ss(.12,.55,h)*ss(-.95,-.5,-Math.abs(y)*1);let r=1-.11*kh+.018*Math.cos(d*k)*h;r*=1+.05*(fb(x*1.6+s,y*1.6,z*1.6,3)-.5)+.012*(fb(x*9+s,y*9,z*9,2)-.5);const dt=Math.exp(-h*h/.03);return[x*r*1.6,(y*bep-(y>0?1:-1)*.10*dt-(y>0?.05:.0)*Math.exp(-h*h/.2))*r*1.6,z*r*1.6]})};
const mo=s=>cau(44,(x,y,z)=>{const g1=go(x*1.7+s*3,y*1.2+s,z*1.7,2),g2=go(x*4.2+s,y*2.6,z*4.2+s,3);const h=Math.hypot(x,z),dt=Math.exp(-h*h/.05);const r=1+.20*(g1-.6)+.10*(g2-.6)+.03*(fb(x*12,y*12,z*12,2)-.5);return[x*r*1.32*(1+.12*Math.sin(s)),(y*.86-(y>0?.16*dt:0))*r*1.32,z*r*1.3]});
const mieng=s=>cau(44,(x,y,z)=>{ // đào cắt đôi sấy dẻo: đĩa dày, lõm chỗ bỏ hạt, mép nhăn và hơi cong
  const a=Math.atan2(z,x),l=Math.hypot(x,z),h=Math.pow(Math.min(1,l),1.25),nm=fb(Math.cos(a)*1.3+s*4,Math.sin(a)*1.3,s,3)-.5,ne=fb(Math.cos(a)*4+s,Math.sin(a)*4,s*2,2)-.5,rg=h*(1+.30*nm+.10*ne*h);
  const X=x/(l||1)*rg*2.15,Z=z/(l||1)*rg*1.95,day=.50*Math.sign(y)*Math.pow(Math.abs(y),.75);const lom=y>0?.44*Math.exp(-Math.pow(h/.40,2)):-.14*Math.exp(-Math.pow(h/.6,2));
  const nhan=(go(x*2.6+s*3,z*2.6,y*.6+s,3)-.6)*.20*ss(.25,.7,h),dv=y>0?.16*Math.exp(-Math.pow((h-.68)/.22,2)):0;
  return[X,day+dv-lom*.72+nhan+.30*h*h*Math.cos(2*a+s*1.7)+.14*ne*h*h*2,Z]});
const dieu=s=>{const c=1+.12*Math.sin(s*3.1);return cau(22,(x,y,z)=>{const a=x*1.42*c,Rm=.82,t=Math.pow(Math.max(0,1-Math.pow(Math.abs(x),2.8)),.42)*(1+.22*x);const l=Math.hypot(y,z)||1,yy=y/l*Math.min(1,l*1.3)*.44*t,zz=z/l*Math.min(1,l*1.3)*.47*t;const ran=.07*Math.exp(-Math.pow(y/.13,2))*(z>0?1:.6)*t;const q=Rm+zz-ran*Math.sign(z)+.03*(fb(x*3+s,y*3,z*3,2)-.5);return[Math.sin(a)*q,yy+.05*Math.sin(x*3+s),Math.cos(a)*q-Rm]})};
function roi(kieu,n,k,OX,h0,bk,hinh,them2){ // thả n món vào ô, trả ma trận
 const w=new RP.World({x:0,y:-9.8*30,z:0});w.timestep=1/240;const day=YP-SAU+.08;const co=(a,b,c,x,y,z)=>w.createCollider(RP.ColliderDesc.cuboid(a,b,c).setTranslation(x,y,z).setFriction(.55));co(9,.5,9,0,day-.5,0);for(const s of[1,-1]){co(.5,30,9,s*(OW/2-.2+.5),30,0);co(9,30,.5,0,30,s*(OD/2-.2+.5));for(const q of[1,-1])w.createCollider(RP.ColliderDesc.cuboid(.5,30,2).setTranslation(s*(OW/2-.2),30,q*(OD/2-.2)).setRotation(new T.Quaternion().setFromAxisAngle(V(0,1,0),s*q*Math.PI/4)).setFriction(.5))}
 const B=[];for(let i=0;i<n;i++){const q=new T.Quaternion().setFromEuler(new T.Euler(rr(-1,1)*(them2||3),rr(0,6.28),rr(-1,1)*(them2||3)));const b=w.createRigidBody(RP.RigidBodyDesc.dynamic().setTranslation(rr(-OW/2+bk+.4,OW/2-bk-.4),h0+i*OX,rr(-OD/2+bk+.4,OD/2-bk-.4)).setRotation(q).setLinearDamping(.6).setAngularDamping(1.5).setCcdEnabled(true));for(const c of hinh(i))w.createCollider(c.setFriction(.45).setDensity(1).setRestitution(0),b);B.push(b)}
 for(let i=0;i<2600;i++)w.step();return B.map(b=>{const p=b.translation(),r=b.rotation();return new T.Matrix4().compose(V(p.x,p.y,p.z),new T.Quaternion(r.x,r.y,r.z,r.w),V(1,1,1))})}
const bao=g=>{const p=g.attributes.position,a=[];for(let i=0;i<p.count;i+=Math.max(1,Math.floor(p.count/260)))a.push(p.getX(i)*.985,p.getY(i)*.985,p.getZ(i)*.985);return RP.ColliderDesc.convexHull(new Float32Array(a))};
function doAn(G){const o=k=>X(G,M(xs[VT[k][0]],0,zs[VT[k][1]]));
 {const L=[0,1,2,3,4].map(quat);sd=11;roi('q',16,0,2.4,9,1.6,i=>[bao(L[i%5])],.7).forEach((m,i)=>{const k=X(o('quat'),m);them(L[i%5],k,mQuat);const c=new T.CylinderGeometry(.13,.2,.1,7);them(c,X(k,M(0,(.74+.06*(i%5%3)-.16)*1.6,0)),mCuong)})}
 {const L=[0,1,2,3,4,5].map(mo);sd=23;roi('m',21,0,2.2,9,1.4,i=>[bao(L[i%6])],1).forEach((m,i)=>them(L[i%6],X(o('man'),m),mMo));
  }
 {const L=[0,1,2,3,4].map(mieng);sd=5;roi('d',13,0,2.2,8,2.3,i=>[bao(L[i%5])],.55).forEach((m,i)=>them(L[i%5],X(o('dao'),m),mDaoK,p=>[p.x/4.9+.5,p.z/4.6+.5]))}
 {const L=[0,1,2,3,4,5].map(dieu);sd=31;roi('h',135,0,.75,8,1.1,i=>{const a=[];for(let j=-2;j<=2;j++){const t=j/2*1.12;a.push(RP.ColliderDesc.ball(Math.abs(j)==2?.33:.43).setTranslation(Math.sin(t)*.82,0,(Math.cos(t)-1)*.82))}return a}).forEach((m,i)=>them(L[i%6],X(o('dieu'),m),mDieu))}
 // hộp thiếc trà
 {const g=o('tra'),y=.5,h=6.7,r=4.5;them(tien([[0,0],[r-.1,0],[r,.1],[r,h-1.3],[r,h-1.3]]),X(g,M(0,y,0)),vl('#6B1030',{nh:.3}));
  const mT=hv('thantra',{nh:.3,go:0});them(new T.CylinderGeometry(r+.012,r+.012,5,128,1,true),X(g,M(0,y+2.9,0,0,.4)),mT);
  const c=.16,R2=r+.1,P=[];P.push([R2-.02,h-1.55]);P.push([R2,h-1.5]);P.push([R2,h-c]);for(let i=1;i<=8;i++){const a=i/8*Math.PI/2;P.push([R2-c+Math.cos(a)*c,h-c+Math.sin(a)*c])}P.push([R2-.42,h],[R2-.46,h-.05],[R2-.5,h-.07]);const G2=[];P.forEach((p,i)=>{G2.push(p)});them(tien(P,160),X(g,M(0,y,0)),mKim);
  them(new T.CircleGeometry(R2-.49,160),X(g,M(0,y+h-.068,0,-Math.PI/2)),hv('tra',{nh:.34,go:0}))}
 // hũ mật ong
 {const g=o('mat'),y=.5,r=3.55;them(tien([[0,.02],[r-.5,.02],[r-.1,.15],[r,.5],[r,4.6],[r-.12,5.1],[r-.55,5.55],[r-.6,5.9],[r-.6,6.2]]),X(g,M(0,y,0)),mKinh);them(tien([[0,.2],[r-.6,.2],[r-.3,.3],[r-.18,.6],[r-.18,4.5],[r-.32,5],[0,5]]),X(g,M(0,y,0)),mMat);
  const lr=3.62,y0=5.45,hh=1.55;const P=[[lr-.16,0],[lr-.05,-.02],[lr,.06],[lr-.03,.16],[lr-.03,hh-.2]];for(let i=1;i<=8;i++){const a=i/8*Math.PI/2;P.push([lr-.23+Math.cos(a)*.2,hh-.2+Math.sin(a)*.2])}P.push([lr-.38,hh],[lr-.42,hh-.05],[0,hh-.05]);
  const L=tien(P,240),p=L.attributes.position;for(let i=0;i<p.count;i++){const yy=p.getY(i),x=p.getX(i),z=p.getZ(i);if(yy>.12&&yy<hh-.12){const a=Math.atan2(z,x),k=1+.007*Math.sin(a*60);p.setX(i,x*k);p.setZ(i,z*k)}}L.computeVertexNormals();them(L,X(g,M(0,y+y0,0)),mKimS);
  them(new T.CircleGeometry(lr-.5,160),X(g,M(0,y+y0+hh-.035,0,-Math.PI/2)),hv('mat',{nh:.5}))}}
const mo1=G=>{de(G);lot(G);doAn(G);them(new T.PlaneGeometry(11,3),X(G,M(0,H/2-.1,D/2+.004)),hv('ten'))};
// ---- cảnh
let cam,den,env,nen;const am=(k)=>[1*k,.94*k,.88*k],mat_=(k)=>[.93*k,.97*k,1*k];
const DEN=(vt,nh,w,h,e)=>{const a=V(...vt),d=V(...nh).sub(a).normalize(),u=V(0,1,0).cross(d).normalize(),v=d.clone().cross(u);return[...vt,...u.multiplyScalar(w/2).toArray(),...v.multiplyScalar(h/2).toArray(),...e]};
const PHONG=o=>[...(o.c||[.52,.50,.50]),...(o.t||[.62,.62,.64]),o.x||0,o.z||0,0,0,0,0,0,0,0,0];
const S={
 mo(){nen=mNen('#F28C1E');const g=M(-1,0,7,0,-.10);mo1(g);
  const s=M(4.5,0,-33.6,0,.13);dong(s);dong(X(s,M(-.6,H+.32,.4,0,-.05)));
  // nắp tựa vào chồng hộp
  const ng=1.12,L=DL;const a=M(-3.5,0,-7.1,0,.05);nap(X(a,X(M(0,Math.sin(ng)*L/2+.05,-Math.cos(ng)*L/2),M(0,0,0,ng))));
  const th=M(22.5,0,11,0,-.42);them(hop(10,.09,14.5,.03),X(th,M(0,.62,0,.0,0,.075)),hv('thiep',{dap:-.008}),p=>[p.x/10+.5,.5-p.z/14.5]);them(hop(10,.09,14.5,.03),X(th,M(0,.05,0)),mGiay);
  cam={vt:[9,106,118],nhin:[3.0,8.2,-6.4],fov:21.6,kh:.3,net:0,sx:0,sy:0};
  den=[DEN([-58,64,8],[0,4,0],38,38,am(17)),DEN([52,40,-50],[0,5,0],46,26,mat_(7)),DEN([30,70,90],[0,0,0],50,24,am(1.2))];env=PHONG({c:[.34,.32,.33],t:[.42,.42,.44]})},
};
// nhìn thẳng từ trên: bản đồ sáu món
S.tren=()=>{nen=mNen('#FBDFBC');mo1(M());cam={vt:[0,170,.01],nhin:[0,0,.6],fov:10.6,kh:.1,up:[0,0,-1]};den=[DEN([-52,70,-30],[0,4,0],40,40,am(15)),DEN([50,60,40],[0,5,0],50,40,mat_(3.2))];env=PHONG({c:[.42,.41,.41],t:[.46,.46,.47]})};
// hộp mẫu đóng nắp, dán đai niêm phong
S.mau=()=>{nen=mNen('#F6C6C8');const g=M(0,0,0,0,.32);dong(g);const y=H+.32,z=8.1,b=6.4;them(hop(WL+.1,.05,b,.02),X(g,M(0,y+.03,z)),hv('dai',{nh:.5,dap:0}),p=>[cl(p.x/WL+.5),.5-p.z/b]);
 for(const k of[1,-1]){them(hop(.05,y+.06,b,.02),X(g,M(k*(WL/2+.03),(y+.06)/2,z)),mGiay);for(const e of[1,-1])them(hop(.06,y+.05,.5,.02),X(g,M(k*(WL/2+.035),(y+.05)/2,z+e*(b/2-.25))),mQuatG)}
 cam={vt:[-6,74,96],nhin:[0,3.6,.6],fov:19.5,kh:.25};den=[DEN([-58,60,4],[0,4,0],38,38,am(17)),DEN([54,40,-44],[0,5,0],46,26,mat_(7))];env=PHONG({c:[.36,.35,.35],t:[.42,.42,.44]})};
// cận cảnh logo ép kim
S.logo=()=>{nen=mNen('#6B1030');dong(M());const y=H+.32;cam={vt:[-15,y+17,25],nhin:[.3,y,.1],fov:26,kh:.42,net:[-.6,y,1.2]};den=[DEN([18,38,-46],[0,y,0],46,16,am(6.5)),DEN([-50,46,10],[0,y,0],26,26,am(12))];env=PHONG({c:[.12,.11,.12],t:[.30,.30,.32],z:-.3})};
// chia hàng về nhiều địa chỉ
S.giao=()=>{nen=mNen('#F28C1E');const chong=(x,z,a,n,p)=>{let g;for(let i=0;i<n;i++){g=M(x+Math.sin(i*2.1+x)*.35,i*(H+.34),z+Math.cos(i*1.7+x)*.3,0,a+Math.sin(i*2.7+x)*.035);dong(g)}const L=10.5,h=n*(H+.34),q=n>1?1.2:.98,t=X(M(x,0,z,0,a),X(M(n>1?-3:-1.5,Math.sin(q)*L/2+.03,DL/2+(n>1?.5:.1)+Math.cos(q)*L/2+.6,0,.03),M(0,0,0,q)));them(hop(19,.08,L,.03),t,hv(p,{nh:.5,dap:0}),k=>[cl(k.x/19+.5),.5-k.z/L])};
 chong(-24,-9,.20,4,'p1');chong(13,-7,-.14,2,'p2');chong(37,17,-.32,1,'p3');cam={vt:[4,132,186],nhin:[6.5,13,2],fov:23,kh:.3};den=[DEN([-85,95,62],[0,4,0],62,62,am(17)),DEN([84,60,-70],[0,5,0],70,40,mat_(7))];env=PHONG({c:[.36,.34,.35],t:[.42,.42,.44]})};
S[CANH](process.argv[5]);
{const q=600,g=new T.PlaneGeometry(q,q);them(g,M(0,0,0,-Math.PI/2),nen)}
// ---- ghi
const fd=fs.openSync(RA,'w'),w=b=>fs.writeSync(fd,b),F=a=>Buffer.from(new Float32Array(a).buffer);w(Buffer.from(new Int32Array([MAT.length,den.length,TEX.length,TR.length]).buffer));
w(F([...cam.vt,...cam.nhin,cam.fov,cam.kh,cam.net?V(...cam.net).sub(V(...cam.vt)).dot(V(...cam.nhin).sub(V(...cam.vt)).normalize()):0,...(cam.up||[0,1,0]),cam.sx||0,cam.sy||0,0,0,0,0]));w(F(env));MAT.forEach(m=>w(F(m)));den.forEach(d=>w(F(d)));
for(const[n,s]of TEX){const f=`${HV}/${n}.png`,r=`${HV}/${n}.rgb`;if(!fs.existsSync(r)||fs.statSync(r).mtimeMs<fs.statSync(f).mtimeMs)execFileSync('python3',['-c',`from PIL import Image,ImageFilter\nimport sys\ni=Image.open(sys.argv[1]).convert('RGB')\nif sys.argv[1].endswith('-m.png'):\n r,g,b=i.split();i=Image.merge('RGB',(r,g.filter(ImageFilter.GaussianBlur(1.6)),b))\nopen(sys.argv[2],'wb').write(i.tobytes());print(*i.size)`,f,r]);const b=fs.readFileSync(f);w(Buffer.from(new Int32Array([b.readUInt32BE(16),b.readUInt32BE(20),s,0]).buffer));w(fs.readFileSync(r))}
for(let i=0;i<TR.length;i+=20000)w(Buffer.concat(TR.slice(i,i+20000)));fs.closeSync(fd);console.log(CANH,'tam giác',TR.length);process.exit(0)})();
