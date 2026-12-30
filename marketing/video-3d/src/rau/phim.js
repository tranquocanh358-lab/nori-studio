// Bộ ria biết nhảy • thời gian theo giây, 120 bpm
import {T,em,mix,nhua} from '../may.js'
import {deBong,phuLong,vatLong} from '../de-bong.js'
import {taoPhong} from '../phong-ngu.js'
import {vai,uvLap} from '../vat-lieu.js'
const W=window.W,H=W*16/9,R=new T.WebGLRenderer({preserveDrawingBuffer:true}),S=new T.Scene,C=new T.PerspectiveCamera(32,9/16,.1,80)
R.setSize(W,H)
const V=(...a)=>new T.Vector3(...a),G=p=>{let g=new T.Group;p.add(g);return g}
function mesh(p,g,m,x=0,y=0,z=0){let a=new T.Mesh(g,m);p.add(a);a.position.set(x,y,z);return a}
function lights(s){
 s.add(new T.HemisphereLight(0xffefed,0xf3c4de,1.07))
 for(const [x,y,z,c,k] of [[-6,8,-4,0xffdf93,3.25],[5,4,4,0xffd5b6,1.55],[-4,3,5,0xcedcff,.68]]){
 let d=new T.DirectionalLight(c,k);s.add(d);d.position.set(x,y,z)}
}
function room(){
 const B=new T.Scene;lights(B);let p=taoPhong(B,{it:true})
 p.veCho();p.troi(.84)
 C.position.set(-2,4.4,12);C.lookAt(-2,4.3,-4);R.render(B,C)
 const c=document.createElement('canvas');c.width=W;c.height=H
 const x=c.getContext('2d');x.filter='blur('+W*.009+'px) brightness(.73)';x.drawImage(R.domElement,-W*.04,-H*.04,W*1.08,H*1.08)
 let tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;S.background=tex
}
lights(S);room()
const D=deBong({matdep:1,do:{ao:'#1b1722',in:'#fff6e6',quan:'#6f9fe6',vaiTay:vai('#211c28',{n:40,side:T.DoubleSide}),vaiQuan:vai('#4f78b8',{n:110,side:T.DoubleSide})}})
S.add(D.root)
const y=1.65,z=2.03,pi=Math.PI,{sin,cos}=Math
const rug=mesh(S,uvLap(new T.BoxGeometry(8,.7,2.75),6,3),vai('#493564',{n:52}),0,y-.35,2.49)
for(let k=0;k<2;k++)for(let j=-23;j<=23;j++)mesh(S,new T.BoxGeometry(.084,.009,.014),nhua('#efa65b'),j*.133,y+.004,3.32+k*.06)
const rod=G(S),jade=nhua('#37cec5'),aqua=nhua('#13646b'),white=nhua('#fff8e8')
function cyl(p,m,r,h,Y){return mesh(p,new T.CylinderGeometry(r,r,h,48),m,0,Y,0)}
const roll=cyl(rod,white,.31,1.22,0)
for(let j of [-1,1]){cyl(rod,jade,.28,.055,.63*j);cyl(rod,aqua,.13,.065,.65*j)}
cyl(rod,aqua,.067,.43,.84);cyl(rod,jade,.114,.78,1.31)
mesh(rod,new T.TorusGeometry(.101,.033,10,30),jade,0,1.72)
for(let k=0;k<4;k++)cyl(rod,aqua,.119,.018,1.5+.042*k)
const crumbs=[]
for(let i=0;i<13;i++){
 let g=G(S),m=nhua(i%2?'#f1a7c7':'#fedcab'),r=.086+.042*(i%3)
 let a=mesh(g,new T.SphereGeometry(r,16,12),m)
 phuLong(a,vatLong({mau:i%2?'#f1a7c7':'#fedcab',dai:.09,day:14,lop:6}))
 crumbs.push(g)
}
const stache=[],eyes=[]
for(let s of [-1,1]){
 const eye=mesh(crumbs[12],new T.SphereGeometry(.032,12,8),nhua('#2c1724'),.042*s,.01,.08);eyes.push(eye)
 mesh(eye,new T.SphereGeometry(.01,8,8),new T.MeshBasicMaterial({color:'white'}),0,.011,.025)
}
for(let j=1;j<=7;j++)for(let s of [-1,1]){
 const m=crumbs[12].children[0].clone()
 m.position.set(.097*j*s,-.078*sin(j*.58)+.13*(j/7)**5,-.17*(j/7)**2)
 crumbs[12].add(m);stache.push(m)
}
mesh(S,new T.BoxGeometry(8,2,2.75),vai('#493564',{n:52}),0,y-1.7,2.49)
const shadow=(w,h)=>{
 let c=document.createElement('canvas');c.width=c.height=128;let x=c.getContext('2d'),a=x.createRadialGradient(64,64,0,64,64,64);a.addColorStop(0,'#150828ec');a.addColorStop(1,'#15082800');x.fillStyle=a;x.fillRect(0,0,128,128)
 let p=mesh(S,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false}));p.rotation.x=-pi/2;return p}
let shade=shadow(.93,2.4),spots=crumbs.map(()=>shadow(.55,.45))
function frame(t){
 const E=(a,b)=>em((t-a)/(b-a)),P=(a,b,c)=>E(a,b)-E(b,c),wave=sin(4*pi*t)
 const tick=P(.3,.83,1.1)+P(1.1,1.58,1.86),blast=P(1.83,2,2.54),lean=E(2,2.7)-E(9,10),cool=E(12.9,13.38)
 const move=E(5,6.75),raise=E(3.65,4.48)-E(7.62,8.13),down=E(4.48,5)-E(7,7.65)
 let X=1.38-2.74*move-2.65*E(7.45,8.45)+2.6*(1-E(3.65,4.48)),Y=y+.31+1.02*(1-down)-2.4*E(7.5,8.44)
 rod.position.set(X,Y,z);rod.rotation.set(-pi/2+.28*(1-down),0,-.42*down+.12*(1-down));roll.rotation.y=-move*2.74/.31
 rod.updateMatrixWorld();let grip=rod.localToWorld(V(0,1.32,0))
 shade.position.set(X,y+.01,z);shade.material.opacity=.84*down
 let mi=.52+.46*tick+.6*blast-.47*lean+.48*P(9.5,10,10.4)-.46*E(10.5,11)+P(3,3.08,3.17)+P(7,7.1,7.2)+P(12,12.1,12.2)
 let bob=.026*wave+.055*cool*wave
 D.dat({nang:bob,sq:.04*tick-.16*blast-.055*down,trx:.16*blast,trz:.15*raise-.29*move*raise,drx:-.22*tick+.26*blast+.25*lean-.13*cool,dry:.11*raise-.23*move*raise+.22*(E(8.1,8.6)-E(9.5,10.64))+.25*cool*sin(2*pi*t),drz:.1*sin(pi*t)+.16*tick-.22*cool,tai:.05*wave+.3*blast,taiy:tick,rau:bob,rauz:bob,duoi:0,duoiz:0,nhayl:0,nhayr:0,mi,nhiny:-1+cool,nhinx:raise*(1-2*move)+.92*(E(8.1,8.5)-E(9.6,10.84)),mato:1+.2*lean,mayl:lean,mayr:tick,nghieng:tick-.6*down,kinh:cool,ha:.9*tick+.7*blast+.57*lean+.6*P(11,11.5,12.4),vui:0,voi:3.5,tl:[1.3-.28*cool,2.11+.14*wave+.51*cool+.39*P(11.37,12.15,12.78),1.2+.48*cool],tr:[mix(1.34-2.5*P(7.62,8.14,8.95),grip.x,raise),mix(2.1-1.16*P(7.62,8.14,8.95),grip.y,raise),mix(1.12,grip.z,raise)],cl:[.54,0,0],cr:[.54,0,0],gio:[.03*wave,.01,0]})
 for(let [i,g] of crumbs.entries()){
  let j=i-6,x=j*.17,Z=z+.185*sin(13*i),r=.086+.042*(i%3),a=E(2,2.54+i*.041),b=i==12?0:E(5,6.75)
  let loc=D.dau.localToWorld(V(j*.097,-.4+.16*Math.pow(j/6,4)+.04*sin(i*7+t*13),1.49-.14*(j/6)**2))
  let to=V(x,y+r,Z);to.y+=1.25*a*(1-a)
  if(i==12){
    let u=E(4.88,5.46);to.x+=.6*u;to.y+=.94*sin(pi*u)
    let v=E(9.5,10.18),w=E(10.43,11.21);to.x-=.86*v;to.y+=.61*sin(pi*v)+.88*sin(pi*w)
    to.lerp(D.dau.localToWorld(V(0,-.37,1.53)),w)
    g.quaternion.copy(D.dau.getWorldQuaternion(new T.Quaternion()));g.scale.setScalar(1+.16*sin(pi*w))
    for(const [j,m] of stache.entries())m.scale.setScalar(E(11.19+(j>>1)*.073,11.43+(j>>1)*.073))
    for(let e of eyes)e.visible=t>3.2&&t<11.21
  }else if(b>0 && X<x+.24){
    let angle=(1.38-2.74*move-x-.24)/.31;to.set(X+.31*sin(angle)*cos(.42)-(Z-z)*sin(.42),Y-.31*cos(angle),z+(Z-z)*cos(.42)+.31*sin(angle)*sin(.42));g.scale.setScalar(.54)
  }else g.scale.setScalar(1)
  g.position.copy(loc.lerp(to,a));spots[i].position.set(to.x,y+.008,Z);spots[i].material.opacity=.78*em(1-(g.position.y-y-r)*3)
 }
 let close=1-E(1.85,2.58)+E(10.46,11.4)-.56*E(13,14),macro=E(4.08,4.94)-E(7.25,8.21)
 C.position.set(-.25+.85*sin(.65*t)+4.7*macro,5.23+2.1*macro-1.65*close,12.55-4.6*close-4.25*macro)
 C.lookAt(.54*macro*(1-2*move),2.78+.48*close-.69*macro,1.48)
 R.render(S,C);return R.domElement.toDataURL('image/jpeg',.965)
}
window.ready=Promise.resolve();window.seek=frame
