// 5 phút nữa, xưởng Raphael. Bản thử 40 giây, seek(t) không phụ thuộc thứ tự.
// Bám N2 và tap-05-nang-cap.md. Dùng lại Bé Dê chính thức, phòng do Raphael tạo.
import {T,cl,mix,em,ra,lx,nhua,san,bong,taiPhong,rnd} from '../may.js';
import {deBong,lechLong} from '../de-bong.js';
import {phongNgu} from '../phong-ngu-raphael.js';
const D=40,PI=Math.PI,M=2*PI,V=(x,y,z)=>new T.Vector3(x,y,z),range=(t,a,b)=>t>=a&&t<b,fade=(t,a,b)=>em((t-a)/(b-a)),hit=(t,a,d=.45)=>t<a?0:Math.exp(-(t-a)/d*3)*Math.sin((t-a)*M/d);
const path=(a,t)=>{if(t<=a[0][0])return a[0][1];for(let i=0;i<a.length-1;i++)if(t<a[i+1][0]){const u=fade(t,a[i][0],a[i+1][0]);return Array.isArray(a[i][1])?a[i][1].map((v,j)=>mix(v,a[i+1][1][j],u)):mix(a[i][1],a[i+1][1],u)}return a.at(-1)[1]};
const events={duration:40,bpm:120,alarm:[.38,.72,1.06,39.94],slap:[1.75],bandage:[3.7],whistle:[4.85],lamp:[6,6.5,7,7.5],slippers:[8,8.5,9,9.5],drawer:[10.5,11.25],kettle:[12,12.5,13,13.5],silence:[14,15.5,29.7,30.8],hoof:[14.5,15],burst:[16],brush:[17.75,18.25],groom:[18.75,19.25],shirt:[19.75,20.25],chain:[20.75,21.25],shoes:[22.75,23.25],bag:[23.75,24.25],door:[28.5],scratch:[29.55],drop:[30.95],reset:[35,36.5,38]};
window.suKien=events;
window.ready=(async()=>{
 await taiPhong('phong/dela.ttf','Dela');const small=window.NHO,may=san(small?{w:540,h:960}:{w:1080,h:1920}),sc=may.sc;sc.children.filter(o=>o.isMesh).forEach(o=>sc.remove(o));
 sc.background=new T.Color('#c5b1b5');const lights=sc.children.filter(o=>o.isLight),hemi=lights.find(l=>l.isHemisphereLight),dirs=lights.filter(l=>l.isDirectionalLight),main=dirs[0],fill=dirs[1];sc.environmentIntensity=.32;
 const R=phongNgu(sc),{box,ball,ann,make}=R;
 // Window light, narrow warm pool and cool ambient. Shadow maps are controlled by may.chup.
 const warm=new T.PointLight('#ffd0a0',17,19,2);warm.position.set(-3.7,5.4,-2);sc.add(warm);
 const PJ=deBong({do:{ao:'#d3c1ae',in:'#d3c1ae',quan:'#c0afa6',giay:'#e9ddce',vet:'#b9a18c'}}),
 GO=deBong({do:{ao:'#171421',in:'#ffd23a',quan:'#71a0d3',giay:'#fff6e7',vet:'#1b1722'}});
 sc.add(PJ.root,GO.root);
 const bootNodes=[GO.root.children[6],GO.root.children[8]];
 const bootSurfaces=bootNodes.map(g=>g.children.slice());
 const bare=bootNodes.map(g=>{const o=new T.Group();g.add(o);for(const i of [-1,1]){const h=new T.Mesh(new T.SphereGeometry(.19,20,12),nhua('#594037',{roughness:.82}));h.scale.set(.88,.95,1.5);h.position.set(i*.13,.15,.23);o.add(h)}return o});
 // Orange clock, real 6:00 hands/face and separately animated face parts.
 const clock=new T.Group();sc.add(clock);const orange=nhua('#e88836',{metalness:.28,roughness:.39}),yellow=nhua('#ffc65b',{metalness:.55,roughness:.3}),rim=nhua('#b55a26',{metalness:.43,roughness:.35}),dark=nhua('#523226',{roughness:.55}),face=nhua('#f6e5ca',{roughness:.81});
 const disk=(r,d,m,x=0,y=0,z=0)=>{const a=make(clock,new T.CylinderGeometry(r,r,d,56),m,x,y,z);a.rotation.x=PI/2;return a};
 disk(.77,.32,orange);disk(.69,.13,rim,0,0,.19);disk(.63,.05,face,0,0,.265);
 for(let i=0;i<12;i++){const a=i*M/12,q=box(clock,.034,i%3===0?.12:.075,.023,dark,.55*Math.sin(a),.55*Math.cos(a),.3,.005);q.rotation.z=-a}
 // hands show 6:00, clock face eyes above center
 const hour=box(clock,.055,.24,.026,dark,0,-.2,.338,.015),minute=box(clock,.037,.34,.026,dark,0,.20,.335,.01);
 const eyes=[-1,1].map(s=>ball(clock,dark,s*.235,.12,.342,.075,.11,.025)),mouth=ball(clock,dark,0,-.15,.343,.09,.067,.022);
 for(const i of [-1,1]){const q=ball(clock,yellow,i*.55,.7,0,.32,.17,.26);q.rotation.z=i*-.49;ball(clock,dark,i*.42,-.65,0,.11,.19,.12);const leg=box(clock,.08,.26,.08,rim,i*.42,-.56,0,.02);leg.rotation.z=i*.17}
 const arms=[-1,1].map(s=>{const g=new T.Group();g.position.set(s*.69,-.05,0);clock.add(g);const a=box(g,.41,.08,.09,dark,s*.18,0,0,.035);ball(g,dark,s*.4,0,0,.11,.11,.11);return g});
 const band=box(clock,.39,.16,.055,nhua('#fff1dc'),-.28,.43,.389,.045);band.rotation.z=.35;
 // Slippers, kettle and rubber duck are setup props with a single main action at a time.
 const slippers=[];for(const x of [-.55,.55]){const g=new T.Group();sc.add(g);box(g,.85,.18,1.3,nhua('#f2d5ad'),0,.12,0,.13);ball(g,R.cream,0,.29,.19,.40,.28,.56);ball(g,nhua('#a47c65'),0,.33,.63,.17,.09,.07);for(const q of [-1,1])ball(g,nhua('#725443'),q*.12,.36,.66,.04,.05,.025);slippers.push(g)}
 const kettle=new T.Group();kettle.position.set(-3.45,1.0,-.6);sc.add(kettle);box(sc,1.15,.14,1.25,R.woodM,-3.45,.93,-.6,.05);for(const x of [-3.82,-3.08])box(sc,.16,.93,.17,R.woodM,x,.46,-.6,.035);
 ball(kettle,nhua('#8aa8ad',{metalness:.38,roughness:.3}),0,.42,0,.43,.49,.38);ball(kettle,nhua('#d4bd95'),0,.93,0,.13,.08,.13);const handle=ann(kettle,dark,.37,.53,0,.32,.06);handle.scale.x=.6;const spout=box(kettle,.19,.53,.18,nhua('#8aa8ad',{metalness:.38,roughness:.3}),-.43,.52,0,.075);spout.rotation.z=-.88;
 const duck=new T.Group();duck.position.set(-3.22,1.05,-.01);sc.add(duck);ball(duck,nhua('#e7b23a'),0,.14,0,.25,.16,.20);ball(duck,nhua('#f7c94c'),0,.34,.12,.17,.18,.16);ball(duck,orange,0,.31,.28,.10,.06,.09);
 const shoes=[];for(let i of [-1,1]){const g=new T.Group();sc.add(g);box(g,.69,.13,1.12,nhua('#f8e8cf'),0,.10,0,.1);ball(g,nhua('#22202d'),0,.29,.04,.33,.27,.52);for(let j=0;j<3;j++)box(g,.39,.032,.052,nhua('#e6cba0'),0,.49,.02+j*.14,.015);shoes.push(g)}
 const bag=new T.Group();sc.add(bag);box(bag,1.28,1.55,.65,nhua('#322b40',{roughness:.93}),0,.8,0,.24);box(bag,1.0,.64,.20,nhua('#524259'),0,.48,.4,.18);const handle2=ann(bag,nhua('#d3b184'),0,1.59,.07,.19,.035);handle2.scale.y=.65;const zip=box(bag,.72,.04,.04,nhua('#d3b184'),0,.74,.51,.01);
 const brush=new T.Group();sc.add(brush);box(brush,.115,.70,.09,nhua('#4a8cb7'),0,0,0,.03);box(brush,.19,.22,.13,nhua('#a6b8d0'),0,.39,0,.05);box(brush,.19,.22,.13,nhua('#fcf4e6'),0,.39,.08,.03);
 const comb=new T.Group();sc.add(comb);box(comb,.65,.15,.07,nhua('#786457'),0,0,0,.03);for(let j=0;j<7;j++)box(comb,.035,.21,.06,nhua('#bfa88d'),-.28+j*.09,-.12,0,.012);
 const foam=new T.Group();sc.add(foam);for(let j=0;j<12;j++){ball(foam,nhua('#fff9f2',{roughness:.34}),.25*Math.sin(j*2.4),.2*Math.cos(j*2.4),.19+rnd(j)*.08,.10+rnd(j+6)*.06,.10,.09)}
 // separate brown hoof shown between pillows
 const toe=new T.Group();sc.add(toe);ball(toe,R.cream,0,.12,0,.25,.38,.24);for(let i of [-1,1])ball(toe,dark,i*.10,-.16,.12,.115,.17,.16);
 const bubble=ball(sc,new T.MeshStandardMaterial({color:'#d4e7ed',roughness:.16,transparent:true,opacity:.62}),0,0,0,.14,.16,.10);
 const basePose={sq:0,nang:0,vai:0,trx:0,trz:0,drx:0,dry:0,drz:0,tai:0,taiy:0,rau:0,rauz:0,duoi:0,duoiz:0,nhayl:0,nhayr:0,vui:0,kinh:0,ha:0,mi:.4,tl:[1.1,1.25,.5],tr:[1.1,1.25,.5],cl:[.46,0,.1],cr:[.46,0,.1],gio:[0,-.4,0]};
 // all animation derived from t; 3 main sections and final reset.
 const dat=(tm)=>{
  let t=((tm%D)+D)%D;lechLong();const daylight=fade(t,13.5,17.2)*(1-fade(t,34.5,39.6)),motion=range(t,16,26)?1:0,beat=t*2,step=Math.sin(beat*PI);
  hemi.intensity=mix(.69,1.0,daylight);hemi.color.set('#e4e9ff');hemi.groundColor.set('#be9b9c');main.intensity=mix(1.42,2.95,daylight);main.color.set(daylight>.5?'#ffe0b1':'#ffe9df');fill.intensity=.64;warm.intensity=mix(9,23,daylight);sc.environmentIntensity=.24;
  const sleep= t<16||t>=36.2;const stand=path([[0,[0,.94,-1.50]],[15.7,[0,.94,-1.50]],[16.65,[0,.16,3.1]],[25.5,[.3,.16,3.1]],[28.5,[4.75,.15,-1.94]],[34,[4.75,.15,-1.94]],[36.2,[0,.94,-1.50]],[40,[0,.94,-1.50]]],t);
  const g=t>=19.85&&t<35.8?GO:PJ;PJ.root.visible=g===PJ&&!(t>=12&&t<16);GO.root.visible=g===GO;g.root.position.set(...stand);g.root.rotation.y=path([[0,0],[16,0],[19.5,0],[20.3,0],[25.4,0],[27.4,-.45],[29.3,-.12],[31.4,0],[34,0],[36,0]],t);g.root.scale.setScalar(.90);
  let p={...basePose,mi:sleep?.8:.08,dry:sleep?.05:0,sq:sleep?.035*Math.sin(M*t):motion?.07*step:0,drz:motion?.095*step:0,tai:motion?.16*step:-.15,taiy:.1*Math.sin(M*t),rauz:motion?.15*step:0,gio:[motion?.35*step:0,-.35,.04]};
  if(t<3){const s=Math.max(0,Math.sin(cl((t-1.28)/.7)*PI));p.tr=[1.0+1.45*s,2.08+.6*s,.7];p.tl=[.65,1.18,.7];p.drz=-.12*s;p.mi=.92;p.vui=1}
  if(t>=3&&t<12){p.tl=[.65,1.18,.7];p.tr=[.65,1.18,.7];p.mi=.96;p.vui=1}
  if(t>=16&&t<17.5){g.root.position.y+=1.35*Math.sin(PI*cl((t-16)/1.4));p.tl=[1.65,2.7,.3];p.tr=[1.65,2.7,.3];p.vui=1}
  if(range(t,17.5,18.5)){p.tl=[.50,2.7,1.31];p.tr=[1.32,3.0,.6];p.dry=.05;p.vui=1}
  if(range(t,18.5,19.5)){p.tl=[.42,3.7,.2];p.tr=[1.42,2.5,.6];p.drz=.20;p.sq=.09;p.vui=1}
  if(range(t,19.5,20.5)){const u=fade(t,19.5,20.12);p.tl=[mix(.25,1.72,u),2.4,.7];p.tr=[mix(.25,1.72,u),2.4,.7];g.root.rotation.y=M*fade(t,19.5,20.12);p.vui=1}
  if(range(t,20.5,21.5)){p.tl=[.93,mix(3.5,2.5,fade(t,20.5,20.98)),.65];p.tr=[.93,p.tl[1],.65];p.vui=1}
  if(range(t,22.5,23.5)){const u=cl((t-22.5));g.root.position.y+=1.4*Math.sin(PI*u);p.tl=[1.75,2.68,.55];p.tr=[1.75,2.68,.55];p.cl=[.86,.02,.1];p.cr=[.86,.02,.1];p.vui=1}
  if(range(t,23.5,25.5)){p.tl=[.71,2.3,.9];p.tr=[.71,2.3,.9];p.kinh=fade(t,24,24.5);p.vui=1}
  if(range(t,25.5,29.6)){p.kinh=1;p.tl=[1.35,1.6,.6];p.tr=[1.25,2.7,.8];p.cl=[.52,.15*Math.max(0,step),.13];p.cr=[.52,.15*Math.max(0,-step),.13]}
  if(range(t,29.6,34.2)){p.kinh=1-.009*fade(t,30.1,30.5);p.mi=.46;p.nhinx=range(t,29.6,30.4)?.8:0;p.dry=range(t,29.6,30.4)?.17:0;p.tr=[.8,1.15,.6];p.tl=[.8,1.15,.6]}
  if(t>=36.2){p.mi=.96;p.vui=1;p.drz=0;p.tl=[.65,1.18,.7];p.tr=[.65,1.18,.7];p.sq=.035*Math.sin(M*t)}
  g.dat(p);
  const shoesOn=t>=23.35;bare.forEach((b,i)=>{b.visible=!shoesOn;bootSurfaces[i].forEach(q=>q.visible=shoesOn)});
  bubble.visible=(t<1.35||range(t,2.2,6)||t>37.2);const bsize=.08+.08*(.5+.5*Math.sin(M*t));bubble.scale.set(bsize,bsize*1.2,bsize*.7);bubble.position.set(.12,3.22,-.14);
  // quilt and 4 pillows, each arrives after a new instrument. 16s scattering arc, reset.
  R.quilt.visible=sleep;R.quilt.position.y=0;
  const reset=fade(t,34.8,37.5);
  R.pillows.forEach((p,i)=>{const initial=[i%2?1.02:-1.02,1.75,-1.9],begin=[6.7,8.7,10.9,12.7][i],u=fade(t,begin,begin+.45);let y=mix(initial[1],2.66+i*.61,u),x=mix(initial[0],0,u),z=mix(-1.9,-.64,u);if(t>=16&&t<35){const a=fade(t,16+i*.045,16.65+i*.08),b=(i%2?1:-1);x=b*mix(0,3.5+i*.2,a);y=mix(2.66+i*.61,.40,a)+2.5*Math.sin(PI*a);z=mix(-.64,2.1+i*.25,a);p.rotation.z=b*1.05*a}else p.rotation.z=0;if(t>=35){x=mix(x,initial[0],reset);y=mix(y,initial[1],reset);z=mix(z,-1.9,reset)}p.position.set(x,y,z);p.visible=(i<2||t>=begin)&&!(t>=38&&i>=2)});
  toe.visible=range(t,14,16);toe.position.set(.72,2.15,.45);toe.rotation.x=.2+.27*Math.sin(M*t*2)*(t<15.45?1:0);
  // clock, musical cast. Restore all at loop seam.
  clock.position.set(3.38-.96*Math.max(0,Math.sin(PI*cl((t-1.12)/1.15))),2.8,-.71-.8*fade(t,25,28)*(1-fade(t,34,35)));clock.rotation.z=0;clock.scale.setScalar(1);let ring=events.alarm.reduce((s,a)=>s+hit(t,a,.18),0);
  clock.rotation.z=.14*ring+.07*hit(t,16,.6);clock.scale.y=1-.26*hit(t,1.75,.25);clock.position.y+=.11*ring;band.visible=range(t,3.7,34.8);mouth.scale.y=range(t,4.5,5.7)?.20:range(t,14,16)?.035:.08;mouth.scale.x=.08;eyes.forEach(e=>e.scale.y=range(t,14,16)?.035:.10);
  arms[0].rotation.z=range(t,4.3,6)?-.55:range(t,16,26)?.6*step:0;arms[1].rotation.z=range(t,4.3,6)?-.75:range(t,16,26)?.6*step:0;
  if(range(t,35,38)){const u=fade(t,35,37.1);clock.position.set(mix(3.38,1.9,u),mix(2.8,2.0,u),mix(-.71,-1.55,u))}if(t>=38){const u=fade(t,38,39.95);clock.position.set(mix(1.9,3.38,u),mix(2,2.8,u),mix(-1.55,-.71,u))}
  R.lamp.rotation.z=range(t,6,14)?-.045*Math.sin(M*t*2):range(t,16,26)?.08*step:0;R.bulb.material.emissiveIntensity=range(t,6,14)?1.1+.6*Math.sin(M*t*2):.26;
  R.drawer.position.z=.75+events.drawer.reduce((a,b)=>a+.58*Math.max(0,hit(t,b,.35)),0);
  slippers.forEach((q,i)=>{q.position.set((i?1:-1)*mix(.62,2.58,fade(t,16,17)*(1-fade(t,34,36))),.035,3.36);const on=range(t,8,14)||range(t,16,26);if(on){q.position.y+=.48*Math.max(0,Math.sin(M*(t+.16)+i*PI));q.rotation.x=.23*Math.sin(M*(t+.16)+i*PI)}else q.rotation.x=0});
  kettle.rotation.z=range(t,12,14)?.11*Math.sin(M*4*t):0;duck.position.y=1.05+(range(t,12,14)?.12*Math.max(0,Math.sin(M*2*t)):0);
  shoes.forEach((q,i)=>{q.visible=range(t,21.5,23.4);q.position.set((i?1:-1)*.76,.05,3.16);q.rotation.y=(i?1:-1)*.08});
  bag.visible=range(t,23.5,35);if(t<29.9){bag.position.set(stand[0],stand[1]+1.3,stand[2]-.75);bag.rotation.set(0,0,.07*step)}else{bag.position.set(5.85,mix(1.3,.03,fade(t,30.72,31.15)),-1.36);bag.rotation.set(.3*fade(t,30.72,31.15),0,-.12)}
  brush.visible=range(t,17.5,18.5);brush.position.set(-.41,3.03,4.38);brush.rotation.z=1.2+.35*Math.sin(M*4*t);
  foam.visible=brush.visible;foam.position.set(.0,3.0,4.35);comb.visible=range(t,18.5,19.5);comb.position.set(-.34,3.93,3.38);comb.rotation.z=.45*Math.sin(M*4*t);
  const cam=path([[0,[1.08,4.9,18.9,1.05,3.25,-.4,32.5]],[2.7,[1.08,4.9,18.9,1.05,3.25,-.4,32.5]],[5,[2.0,4.4,15.9,2.65,3.0,-.7,24]],[6.3,[1.8,4.9,18,1.2,3.0,0,28]],[9,[.8,3.1,15,.0,1.4,2.2,24]],[10.2,[2.0,4.6,18,1.2,2.8,0,28]],[14.3,[.2,4.3,15.2,.1,3.0,-.1,24]],[16,[.2,4.3,15.2,.1,3.0,-.1,24]],[17.3,[.8,5.5,20,0,2.55,2.6,28]],[24.5,[.8,5.5,20,0,2.55,2.6,28]],[28.7,[5.3,5.0,17,5.4,3.3,-2.0,29]],[31,[5.3,5.3,16.1,5.45,3.5,-2.1,29]],[34,[5.3,5.3,16.1,5.45,3.5,-2.1,29]],[36.3,[1.08,4.9,18.9,1.05,3.25,-.4,32.5]],[40,[1.08,4.9,18.9,1.05,3.25,-.4,32.5]]],t);
  const L=may.lop;L.clearRect(0,0,1080,1920);
 if(t<3||t>=39.25){L.save();L.globalAlpha=t<3?1-fade(t,2.5,3):fade(t,39.25,39.8);L.textAlign='center';L.textBaseline='middle';L.font='1000 114px Dela, sans-serif';L.lineJoin='round';L.lineWidth=13;L.strokeStyle='#3d302e';L.fillStyle='#fff4d9';L.strokeText('6:00',540,260);L.fillText('6:00',540,260);L.restore()}
 return {vi:cam.slice(0,3),nhin:cam.slice(3,6),fov:cam[6],khau:.025,toi:.04};
 };
 window.soPhu=()=>8;window.seek=(t,n=1,so=0)=>may.chup(t,n,dat,.001,0);window.seek(0,1);
})();
