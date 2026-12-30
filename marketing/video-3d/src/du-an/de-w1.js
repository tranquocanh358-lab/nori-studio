// W1 · Một hạt trời / 480 ticks · 120 BPM
import {T,cl,em,lx,mix,rnd,nhua} from '../may.js'
import cue from '../w1/events.json'
import {deBong} from '../de-bong.js'
const W=window.W,H=W*16/9,pi=Math.PI,S=Math.sin,C=Math.cos,V=(...a)=>new T.Vector3(...a)
const R=new T.WebGLRenderer({alpha:true,preserveDrawingBuffer:true,antialias:false})
R.setSize(W,H);R.setClearColor(0x000000,0);document.body.appendChild(R.domElement)
const scene=new T.Scene(),camera=new T.PerspectiveCamera(46,9/16,.04,100)
const group=(p=scene)=>{let g=new T.Group;p.add(g);return g}
const shop=group(),street=group(),G=group()
const flat=color=>new T.MeshBasicMaterial({color,side:T.DoubleSide})
function obj(p,g,m,x,y,z){const a=new T.Mesh(g,m.isMaterial?m:flat(m));p.add(a);a.position.set(x,y,z);return a}
const box=(p,x,y,z,w,h,d,m)=>obj(p,new T.BoxGeometry(w,h,d),m,x,y,z)
const orb=(p,x,y,z,r,m)=>obj(p,new T.SphereGeometry(r,24,16),m,x,y,z)
const rod=(p,x,y,z,r,b,h,m)=>obj(p,new T.CylinderGeometry(r,b,h,24),m,x,y,z)
function tex(w,h,f){
 let a=document.createElement('canvas');a.width=w;a.height=h;let q=a.getContext('2d');f(q,w,h)
 let m=new T.CanvasTexture(a);m.colorSpace=T.SRGBColorSpace;return m
}
const plane=(p,x,y,z,w,h,map)=>obj(p,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,transparent:true,side:T.DoubleSide}),x,y,z)
function halo(q,x,y,r,c){
 const d=q.createRadialGradient(x,y,0,x,y,r);d.addColorStop(0,c);d.addColorStop(1,'transparent')
 q.fillStyle=d;q.fillRect(x-r,y-r,2*r,2*r)
}
const blur=tex(128,128,q=>halo(q,64,64,64,'#fff'))
function glow(p,x,y,z,r,col,o=.7){
 let m=new T.SpriteMaterial({map:blur,blending:T.AdditiveBlending,color:col,opacity:o,depthWrite:false})
 let a=new T.Sprite(m);a.position.set(x,y,z);a.scale.set(r,r,1);p.add(a);return a
}
const cosmos=tex(1024,1536,(q,w,h)=>{
 let grad=q.createLinearGradient(0,0,460,h)
 ;['#070d38','#233276','#306aac','#8864aa','#df99ae'].forEach((c,i)=>grad.addColorStop(i/4,c));q.fillStyle=grad;q.fillRect(0,0,w,h)
 for(let i=0;i<1700;i++){
  const x=rnd(i)*w,y=rnd(i+55)*h
  if(i<630)halo(q,x,900-.58*x+330*(rnd(i+62)-.5),80*rnd(i+.32)+32,i%2?'#86eaff23':'#bcaaff31')
  const r=.4+2.1*rnd(i+.4)**6;q.fillStyle=i%4?'#b5f6ff':'#fff9ba';q.beginPath();q.arc(x,y,r,0,2*pi);q.fill()
  if(r>2.24){halo(q,x,y,22,'#adeeffaa');q.fillRect(x-7,y-.65,14,1.3);q.fillRect(x-.6,y-11,1.2,22)}
 }
 halo(q,259,276,176,'#9cffff88')
 q.fillStyle='#fff2b2';q.beginPath();q.arc(259,276,76,-.8,3.8);q.bezierCurveTo(223,300,304,314,312,221);q.fill()
})
scene.background=cosmos
// A tiny midnight bakery with hand-painted layers of glass, shelves and bread.
const win=tex(1536,1100,(q,w,h)=>{
 const f=(x,y,w,h,c)=>{q.fillStyle=c;q.fillRect(x,y,w,h)}
 let g=q.createLinearGradient(0,0,0,h);['#612c49','#e27b58','#ffc878','#9e4d48'].forEach((c,i)=>g.addColorStop(i/3,c));f(0,0,w,h,g)
 for(let i=0;i<3;i++){
  let y=510+i*225;f(0,y,w,40,'#73383e');f(0,y,w,6,'#ffdc8f')
  for(let j=0;j<12;j++){
   let x=30+j*135,r=30+42*rnd(i*19+j)
   if(i!=1){
    f(x,y-r*2,91,r*2,['#ad4c49','#f4a14f','#307277','#933d59'][j%4]);f(x-5,y-r*2-11,101,15,'#ffd599');f(x+9,y-r,74,r*.58,'#ffe0a6')
   }else{
    q.fillStyle='#a04f33';q.beginPath();q.ellipse(x+40,y-48,67,48,-.1,0,pi*2);q.fill()
    for(let k=0;k<3;k++){q.fillStyle='#ffd37c';q.beginPath();q.ellipse(x+7+31*k,y-70,7,20,.5,0,pi*2);q.fill()}
   }
  }
 }
 for(let x=180;x<1540;x+=396){
  f(x,0,6,245,'#482e38');q.fillStyle='#2f4849';q.beginPath();q.arc(x,307,88,pi,2*pi);q.fill()
  f(x-92,304,184,12,'#ffdd89');halo(q,x,324,248,'#fff3b6');halo(q,x,375,250,'#ffd774bd')
 }
 q.transform(1,0,-.42,1,0,0);for(let x=180;x<w+650;x+=512){f(x,0,88,h,'#ffebbb20');f(x+112,0,24,h,'#fff0b123')}
})
const brass=nhua('#e39a52'),pine=nhua('#116065'),trim=nhua('#12344b')
box(shop,-2,3.36,-3.5,12,6.72,.48,trim);plane(shop,-2,3.12,-3.18,11.6,5.6,win).material.color.set(0xc5aec7)
for(let x=-7.8;x<4;x+=1.92){box(shop,x,3,-3.05,.16,6,.2,pine);box(shop,x+.07,3,-2.94,.024,6,.02,brass)}
for(let y of [.4,1.12,4.8,5.8])box(shop,-2,y,-3,11.8,.14,.24,pine)
box(shop,-2,.55,-3.05,12,1,.34,pine)
for(let x=-7.4;x<3.9;x+=.28)box(shop,x,.54,-2.86,.045,.84,.06,trim)
box(shop,-2,.12,-2.74,12,.24,.9,trim)
for(let i=0;i<19;i++){
 let x=-7.67+.64*i,m=i%2?'#bf3949':'#ffd1a0'
 box(shop,x,6,-2.48,.64,.16,1.9,m).rotation.x=.38
 rod(shop,x,5.55,-1.61,.322,.322,.11,m).rotation.x=pi/2
 orb(shop,x,5.23,-1.6,.061,'#fff3af');glow(shop,x,5.23,-1.48,.79,'#ffae48')
}
for(let i=0;i<12;i++)box(shop,-2,6.42+i*.023,-3.02,.05+i*.8,.035,.14,brass)
for(let side of [-4,3.18]){
 rod(shop,side,.63,-1.3,.49,.34,1,'#b34f42');rod(shop,side,1.14,-1.3,.55,.55,.16,'#ff985f')
 for(let i=0;i<18;i++){const a=rnd(i)*6.28,l=rnd(i+4)*.8+.33
 const leaf=orb(shop,side+.48*C(a),1.12+l*.54,-1.3+.47*S(a),1,nhua(['#249977','#15817e','#7ac173'][i%3]));leaf.scale.set(.2,l,.1);leaf.rotation.set(.53*S(a),a,-.64*C(a))}
}
for(let i=0;i<24;i++){
 const h=4+4*rnd(i+25),x=-23+i*2.1,z=-10-rnd(i)*5
 box(shop,x,h/2,z,2.1,h,2,'#171e46')
 for(let k=0;k<10;k++)box(shop,x+(k%2-.5)*.9,h-.68-Math.floor(k/2)*1.25,z+1.016,.45,.64,.02,rnd(k+5*i)<.45?'#ffa279':'#304777')
}
function cord(points){
 const path=new T.CatmullRomCurve3(points.map(p=>V(...p)));obj(shop,new T.TubeGeometry(path,36,.028,6),trim,0,0,0)
 for(let j=0;j<=18;j++){const p=path.getPoint(j/18);orb(shop,p.x,p.y-.1,p.z,.072,'#ffe394');glow(shop,p.x,p.y-.1,p.z,.62,'#ffb353')}
}
cord([[-7,8,-4],[1,6.9,-4],[10,8.6,-5]])
const post=group(street);post.position.set(2.48,0,.18)
rod(post,0,3.48,0,.087,.14,6.96,trim)
for(const [y,r,h] of [[.21,.34,.42],[.61,.23,.44],[.89,.24,.08],[5.96,.16,.09],[6.94,.14,.16]])rod(post,0,y,0,r*.82,r,h,brass)
const arc=new T.CatmullRomCurve3([[0,6.8,0],[-.1,7.25,0],[-.84,7.33,0],[-1.14,6.91,0]].map(a=>V(...a)))
obj(post,new T.TubeGeometry(arc,36,.082,8),trim,0,0,0)
rod(post,-1.14,6.83,0,.18,.64,.4,pine);rod(post,-1.14,6.62,0,.68,.68,.062,brass)
const bulb=orb(post,-1.14,6.56,0,.33,'#657893'),lampGlow=glow(post,-1.14,6.45,.3,5.6,'#ffb452')
const sun=orb(post,-1.14,6.5,0,.24,'#fffec3')
const light=(x,y,z,c,n,dist)=>{let l=new T.PointLight(c,n,dist,1.6);l.position.set(x,y,z);scene.add(l);return l}
scene.add(new T.HemisphereLight(0xffe5fb,0x9484d9,1.02))
const key=new T.DirectionalLight(0xffcfad,1.78);key.position.set(-4,6,5);scene.add(key)
const rim=new T.DirectionalLight(0x80cdff,2.3);rim.position.set(3,3,-4);scene.add(rim)
const amber=light(1.35,6.32,.36,0xffac43,0,10),bounce=light(0,.46,1,0xff9c31,2,4)
const goat=deBong({do:{ao:'#191827',in:'#ffcc3c',quan:'#567ab7'}});G.add(goat.root)
goat.root.traverse(o=>{if(o.isInstancedMesh)o.count=8})
const original=new Map(goat.than.children.map(o=>[o,o.visible]))
const bead=group(),core=orb(bead,0,0,0,.181,'#ffbc25')
const shell=orb(bead,0,0,0,.205,nhua('#ffb91e',{transparent:true,opacity:.54,roughness:.2,emissive:'#ff7e00',emissiveIntensity:.7}))
const star=group(bead)
for(let k=0;k<4;k++){const a=orb(star,0,0,.185,.038,'#fffed6');a.scale.y=k%2?2:4;a.rotation.z=k*pi/4}
const aura=glow(bead,0,0,.1,1.6,'#ffa115',.96)
aura.material.depthTest=false
const draft=Array.from({length:7},(_,j)=>{
 const g=group()
 const a=orb(g,0,0,0,1,j%2?'#f19b47':'#ffd173')
 a.scale.set(.15,.018,.055)
 return g
})
const ray=tex(256,512,(q,w,h)=>{
 for(let i=0;i<h;i++){
 const f=i/h,r=16+f*112
 const a=q.createLinearGradient(128-r,0,128+r,0)
 a.addColorStop(0,'transparent');a.addColorStop(.5,'rgba(255,218,126,'+((1-f)**1.7*.45)+')');a.addColorStop(1,'transparent')
 q.fillStyle=a;q.fillRect(0,i,256,1)
 }
})
const beam=plane(post,-1.14,3.48,.4,4.45,6.21,ray)
beam.material.blending=T.AdditiveBlending;beam.material.depthWrite=false
orb(bead,-.07,.09,.155,.035,'#ffffff')
const motes=Array.from({length:46},(_,i)=>{let g=obj(scene,new T.OctahedronGeometry(.014+.014*rnd(i+1)),flat('#ffdf72'),0,0,0);if(i%3==0)glow(g,0,0,0,.22,'#ffbb46');return g})
const stones=tex(1024,1024,(q,w,h)=>{
 q.fillStyle='#141633';q.fillRect(0,0,w,h)
 for(let i=0;i<8;i++)for(let j=-1;j<4;j++){
  let x=j*256+(i%2)*128,y=i*128
  q.fillStyle=['#34375d','#343d67','#393963','#2f3857'][(rnd(i*10+j)*4)|0]
  q.beginPath();q.roundRect(x+2,y+2,252,124,7);q.fill()
  q.fillStyle='#776e94';q.fillRect(x+9,y+2,238,2)
 }
 const u=q.getImageData(0,0,w,h);for(let i=0;i<u.data.length;i+=4){let v=(rnd(i)-.5)*18;for(let k=0;k<3;k++)u.data[i+k]+=v}q.putImageData(u,0,0)
})
stones.wrapS=stones.wrapT=T.RepeatWrapping
const rt=new T.WebGLRenderTarget(W,H),U={clock:{value:0},orbPos:{value:V()},coat:{value:0},lamp:{value:0},pov:{value:0},rock:{value:stones},sky:{value:cosmos},ref:{value:rt.texture},res:{value:new T.Vector2(W,H)}}
const asphalt=new T.ShaderMaterial({uniforms:U,vertexShader:`
varying vec3 P;
void main(){P=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
fragmentShader:`
uniform float clock,coat,lamp,pov;uniform vec2 res;uniform vec3 orbPos;
uniform sampler2D rock,sky,ref;varying vec3 P;
void main(){
 vec2 uv=gl_FragCoord.xy/res,p=P.xz;
 float d=length(p-vec2(.59,1.05)),b=length(p-orbPos.xz);
 vec3 c=texture2D(rock,p/7.).rgb;
 c+=vec3(.42,.128,.032)*exp(-abs(p.y+2.85)*1.03)*(.45+.55*pow(abs(sin(p.x*1.54)),7.));
 c+=vec3(.42,.19,.045)*lamp*exp(-length(p-vec2(1.36,0.))*.77);
 c*=1.-.83*exp(-length((p-vec2(-.49,0.))*vec2(.76,1.6))*2.);
 for(int i=0;i<2;i++)c*=1.-.94*exp(-3.*length((p-vec2(-1.01+1.04*float(i),.16))*vec2(1.8,1.1)));
 float r=(clock-3.)*3.5-d;
 float open=smoothstep(-.03,.25,r)*coat;
 float wave=sin(19.*r)*exp(-max(r,0.)*1.3)*open;
 vec2 k=uv+.024*wave*normalize(p-vec2(.59,1.05));
 vec3 space=texture2D(sky,mix(.24+.43*fract(p/14.+.42),.08+.83*k,pov)).rgb;
 space+=vec3(.19,.34,.88)*pow(abs(sin(length(k-.5)*44.-clock*7.)),28.)*.26*pov;
 vec4 mirror=texture2D(ref,vec2(1.-k.x,k.y));
 vec3 night=mix(space,mirror.rgb+.024*vec3(.2,.55,.9),min(.96,mirror.a)*pov*smoothstep(.12,.39,uv.y));
 c=mix(c,night,open);
 c+=vec3(.14,.68,.94)*(.55*exp(-abs(r)*15.)+.16*abs(wave))*coat;
 c+=vec3(.86,.33,.018)*exp(-b*4.)*exp(-max(0.,orbPos.y-.24)*2.);
 c+=vec3(.7,.35,.04)*exp(-abs(b-.245)*45.)*.46*exp(-abs(orbPos.y-.2)*4.);
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
}`})
const flash=glow(scene,0,0,0,1,'#ffe8ac')
flash.material.depthTest=false;flash.renderOrder=10
const ground=obj(scene,new T.PlaneGeometry(100,100),asphalt,0,0,0);ground.rotation.x=-pi/2
const reflected=camera.clone()
function frame(t){
 const E=(a,b)=>em((t-a)/(b-a)),pulse=(a,d)=>S(pi*cl((t-a)/d)),blink=a=>pulse(a,.18)**2
 for(const [i,o] of draft.entries()){
  const k=(t+i*.112)/1.49
  o.visible=k<1
  o.position.set(-4.1+8*k,.25+(.52+.18*i)*S(k*pi)**2+.13*C(t*12+i),2.4-.26*i)
  o.rotation.set(k*17+i,k*18,i+7*k)
 }
 const wind=pulse(-.2,1.53),bend=E(1.43,2.94)-E(4.54,5.68),reach=E(2.32,3.04)-E(4.49,5.67)
 const gaze=E(.23,.65)-E(5.55,6.3),up=E(5.53,6.21),lightOn=cl(lx(t-cue.on,3,.53))-.4*pulse(6.63,.13)
 const heave=S(t*pi*1.04),turn=.32*pulse(.37,1.35)-.51*pulse(.14,.86),jump=pulse(6.5,.54)
 const sq=.016*heave-.29*bend+.048*pulse(1.21,.34)-.076*pulse(6.26,.24)+.06*jump
 let hoof=[1.29-.13*reach+.22*pulse(2.26,.73)+.26*pulse(5,1.4),1.33-.96*reach+.12*wind+1.35*pulse(5.1,1.54)+.09*heave*(1-reach),.33+.79*reach+.45*pulse(4.95,1.67)]
 const face=E(2.64,3.37)-E(4.38,5.04)
 goat.root.position.set(-.49,0,0)
 goat.dat({sq,nang:-.21*bend+.17*jump,trx:.51*bend-.09*up,trz:.052*heave-.095*bend,
 drx:.22*gaze+.51*face-(t>=cue.match?.78*(1-E(4.5,5.14)):0)-.36*up+.032*heave,dry:turn+.2*gaze-.17*face+.42*up,drz:-.13*wind+.16*pulse(3.08,1.26)+.07*up,
 tai:.11*S(5*t)+wind*.33+.32*jump,taiy:wind,rau:.29*S(4*t)+.41*wind,rauz:.12*S(t*4),duoi:heave,duoiz:.16*S(t*4),vai:.65*wind+.12*heave-.52*bend,
 nhinx:.93*(gaze+up)-face-1.68*pulse(.04,.82),nhiny:-gaze+up,mi:.29*(1-E(.18,.41))+.23*E(7.52,7.97),mato:1+.13*pulse(.35,.63)+.15*pulse(3.18,1.03)+.11*jump,
 mayl:.95*pulse(.28,1.38)+.79*face,mayr:-.46*pulse(.28,1.38)+.79*face,nghieng:.48*face,
 nhayl:blink(.12)+blink(1.55)+blink(4.41)+blink(6.43),nhayr:blink(.14)+blink(1.56)+blink(4.43)+blink(6.45),
 vui:E(7.06,7.19)-E(7.61,7.78),kinh:0,ha:.58*pulse(.38,.86)+.47*face+.69*jump,
 tl:[1.31+.26*wind+.27*bend,1.31+.25*wind+.24*bend+.2*jump+.07*heave,.43-.55*bend],tr:hoof,
 cl:[.45,.016*jump,.02],cr:[.45,.04*pulse(1.24,.41),.14+.09*pulse(1.1,1.8)],gio:[.62*wind,.11*S(4*t),-.24*wind]})
 const roll=1-em(t/1.65),fly=E(cue.release,6.52),catching=E(4.4,4.68)
 const pos=V(.59-1.88*roll+.15*pulse(1.09,.56)**2,.206+.15*pulse(.12,.38)+.086*pulse(.5,.33)+.04*pulse(.83,.2),1.05+1.04*roll)
 pos.lerp(V(hoof[0]-.48,hoof[1]+.14,hoof[2]+.23),catching)
 pos.lerp(V(1.34,6.52,.18),fly);pos.x+=.52*S(fly*pi)
 bead.position.copy(pos);bead.scale.setScalar(1+.18*pulse(3,1.15)-.98*E(6.49,6.65));star.rotation.z=roll*17+.8*t
 star.rotation.x=-1.23*(E(1.8,2.22)-E(4.44,4.75));aura.material.opacity=.88+.13*S(t*8)
 bounce.position.copy(pos);bounce.position.y+=.23;bounce.intensity=(1.6+1.7*pulse(2.7,1.54))*(1-lightOn)
 bulb.material.color.set('#51607e').lerp(new T.Color('#fff099'),lightOn);sun.visible=lightOn>.25;lampGlow.material.opacity=lightOn*1.33;amber.intensity=lightOn*31;beam.material.opacity=lightOn;key.intensity=1.48+.38*lightOn;rim.intensity=2.02+.55*lightOn
 for(let i=0;i<motes.length;i++){
  const g=motes[i],a=rnd(i+34)*6.28,u=(rnd(i+42)+t*.73)%1
  if(t<2){
   g.position.set(-4+((rnd(i+66)+t*.41)%1)*9,.27+2.74*rnd(i+78)+.33*S(i+t*5),rnd(i+33)*3);g.scale.set(1+3*wind,.6,.6).multiplyScalar(wind)
  }else{
   const d=u*(.4+2*lightOn)
   g.position.set(pos.x+d*C(a),pos.y+u*(t<5.62?1.27:-2.8)+.19*S(a),pos.z+d*S(a));g.scale.setScalar(S(u*pi)*E(2.9,3.38)*(1+.9*lightOn))
  }
 }
 U.clock.value=t-cue.touch+3;U.orbPos.value.copy(pos);U.lamp.value=lightOn;U.coat.value=E(2.98,3.17)-E(5.52,7.7)
 bead.visible=true;const pov=t>=cue.pov&&t<cue.match;U.pov.value=+pov
 for(const o of goat.root.children)o.visible=true
 for(const [o,show] of original)o.visible=show
 shop.visible=street.visible=!pov;ground.visible=true;goat.dau.visible=true
 const cam=(x,y,z,X,Y,Z,f)=>{camera.position.set(x,y,z);camera.up.set(0,1,0);camera.lookAt(X,Y,Z);camera.fov=f;camera.updateProjectionMatrix()}
 if(t<cue.pov){
  let k=E(0,2.25),l=E(1.58,2.5)
  cam(1.52-1.14*k,2.03+.55*k,10.34-.84*k-.87*l,-.16+.25*k,2.28-.94*l,.12+.61*l,44-3*l)
 }else if(pov){
  const eye=goat.dau.localToWorld(V(0,.1,1.21)),v=E(2.97,4.48)
  const aim=V(.44-.93*v,0,1.18+.2*v)
  camera.position.copy(eye);camera.up.set(0,0,1);camera.lookAt(aim);camera.fov=74+21*v;camera.updateProjectionMatrix()
  if(t>=2.97){
   reflected.position.copy(eye);reflected.position.y*=-1;reflected.up.set(0,0,-1);reflected.lookAt(aim)
   for(const o of goat.root.children)o.visible=o===goat.than
   for(const o of goat.than.children)o.visible=o===goat.dau
   reflected.fov=111-4*v
   const target=goat.dau.localToWorld(V(0,0,.46))
   reflected.up.set(0,0,-1);reflected.lookAt(aim.lerp(target,E(3.23,4.16)))
   reflected.rotateZ(pi*E(3.57,4.43));reflected.updateProjectionMatrix()
   scene.background=null;ground.visible=false;bead.visible=false;R.setRenderTarget(rt);R.render(scene,reflected);R.setRenderTarget(null);scene.background=cosmos;ground.visible=true;bead.visible=true
  }
  goat.than.visible=false
  for(const [j,o] of goat.root.children.entries())o.visible=(j===3||j===4) && t<4.5

 }else{
  const k=E(4.5,6.52),h=E(6.52,8),a=goat.dau.getWorldPosition(V())
  cam(-.49+1.95*k-.54*h,.22+1.42*k,4.7+7.76*k-.69*h,mix(a.x,.28,k),mix(a.y,3.63,k)-.11*h,mix(a.z,.13,k),61-17*k)
  if(t<5.18){
    const f=E(4.5,5.18),target=goat.dau.localToWorld(V(0,0,.46))
    const focus=target.lerp(a,f)
    cam(mix(-.49,camera.position.x,f),mix(.22,camera.position.y,f),mix(5,camera.position.z,f),focus.x,focus.y,focus.z,mix(87,camera.fov,f))
  }
 }
 flash.position.copy(camera.position).add(camera.getWorldDirection(V()).multiplyScalar(.4))
 flash.scale.setScalar(1.52);flash.material.opacity=.47*pulse(4.421,.18)+.46*pulse(6.45,.18)
 R.render(scene,camera)
}
window.seek=t=>{frame(t);return R.domElement.toDataURL('image/jpeg',.97)}
