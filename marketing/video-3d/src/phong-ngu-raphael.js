// Tập 5, xưởng Raphael: phòng dùng lại, vật liệu thủ tục, không dùng ảnh ngoài.
import {T,nhua,bong,rnd} from './may.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const V=(x,y,z)=>new T.Vector3(x,y,z);
function tex(draw,repeat=[1,1],size=512){
 const c=document.createElement('canvas');c.width=c.height=size;const x=c.getContext('2d');draw(x,size);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...repeat);t.anisotropy=4;return t;
}
const wood=(base,light,dark)=>tex((x,n)=>{
 x.fillStyle=base;x.fillRect(0,0,n,n);for(let i=0;i<260;i++){const y=rnd(i)*n;x.strokeStyle=i%4===0?dark:light;x.globalAlpha=.15+rnd(1000+i)*.3;x.lineWidth=.4+rnd(i+20)*2;x.beginPath();for(let a=0;a<=n;a+=5){const b=y+4*Math.sin(a/62+i)+2*Math.sin(a/15+i*3);a?x.lineTo(a,b):x.moveTo(a,b)}x.stroke()}x.globalAlpha=1;
});
const woven=(base,light,dark)=>tex((x,n)=>{
 x.fillStyle=base;x.fillRect(0,0,n,n);
 for(let i=0;i<n;i+=5){x.globalAlpha=.27;x.strokeStyle=i%10?light:dark;x.lineWidth=1;x.beginPath();x.moveTo(i,0);x.lineTo(i,n);x.stroke();x.globalAlpha=.22;x.beginPath();x.moveTo(0,i);x.lineTo(n,i);x.stroke()}
 x.globalAlpha=1;for(let i=0;i<2500;i++){x.fillStyle=i%2?'rgba(255,255,255,.12)':'rgba(0,0,0,.06)';x.fillRect(rnd(i+870)*n,rnd(i+301)*n,1,3)}
});
const mat=(map,roughness=.85,bumpScale=.025)=>new T.MeshStandardMaterial({map,bumpMap:map,bumpScale,roughness,color:0xffffff});
export function phongNgu(sc){
 const group=new T.Group();sc.add(group);const make=(p,g,m,x=0,y=0,z=0)=>{const v=bong(new T.Mesh(g,m));v.position.set(x,y,z);p.add(v);return v};
 const box=(p,w,h,d,m,x=0,y=0,z=0,r=.06)=>make(p,new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2,h/2,d/2)),m,x,y,z);
 const ball=(p,m,x,y,z,sx,sy,sz)=>{let m1=make(p,new T.SphereGeometry(1,24,16),m,x,y,z);m1.scale.set(sx,sy,sz);return m1};
 const ann=(p,m,x,y,z,r,rad=.04)=>make(p,new T.TorusGeometry(r,rad,12,48),m,x,y,z);
 const w=wood('#c18b5e','#f8c591','#865434'),flo=wood('#7d5d68','#c4a19c','#573f4b'),woodM=mat(w,.71,.017),floorM=mat(flo,.84,.035),mint=nhua('#619e87',{roughness:.5}),mintD=nhua('#488477',{roughness:.56}),cream=mat(woven('#f3e4cd','#fff1df','#bba78c'),.95,.047),quiltM=mat(woven('#d8a033','#f4cf66','#94661e'),.9,.04),lav=mat(woven('#9f88af','#c1b5d6','#705b86'),1,.055),pink=mat(woven('#cf91a5','#f6c4d1','#9f6177'),.96,.035),blue=mat(woven('#7da3c0','#c7e2ee','#547292'),.95,.035);
 const wall=mat(tex((x,n)=>{x.fillStyle='#e1c6b9';x.fillRect(0,0,n,n);for(let i=0;i<18;i++){x.strokeStyle='rgba(255,247,233,.20)';x.lineWidth=2;x.beginPath();x.moveTo(i*n/18,0);x.lineTo(i*n/18,n);x.stroke()}for(let i=0;i<7000;i++){x.fillStyle='rgba(101,70,56,.04)';x.fillRect(rnd(i)*n,rnd(i+300)*n,1,1)}}),.97,.025);
 // Wide room with stable axis: sun left, door right, bed center.
 for(let i=0;i<19;i++)box(group,1.02,.16,16,floorM,-9+i*1.03,-.09,1,.01);
 box(group,19,10,.18,wall,0,5,-4.5,.02);box(group,19,.2,.17,woodM,0,.25,-4.35,.025);box(group,.18,10,16,wall,-9.5,5,1,.015);
 // window with sunrise pane + wood moulding
 const sky=tex((x,n)=>{const g=x.createLinearGradient(0,0,0,n);g.addColorStop(0,'#516997');g.addColorStop(.48,'#b0a1ca');g.addColorStop(1,'#ffd49b');x.fillStyle=g;x.fillRect(0,0,n,n);x.fillStyle='#fff1b5';x.beginPath();x.arc(n*.65,n*.77,n*.13,0,7);x.fill();for(let i=0;i<5;i++){x.fillStyle='rgba(255,236,223,.58)';x.beginPath();x.ellipse(n*(.08+i*.21),n*(.57+.05*Math.sin(i)),n*.12,n*.027,0,0,7);x.fill()}});
 box(group,3.55,4.1,.11,new T.MeshBasicMaterial({map:sky}),-4.1,6.1,-4.28,.015);
 const wn=nhua('#e6c7a0',{roughness:.56});for(const a of [-1,1]){box(group,3.93,.17,.35,wn,-4.1,6.1+a*2.14,-4.18,.025);box(group,.17,4.25,.35,wn,-4.1+a*1.88,6.1,-4.18,.025)}box(group,.14,4.15,.25,wn,-4.1,6.1,-4.17,.02);box(group,3.74,.15,.25,wn,-4.1,6.1,-4.17,.02);box(group,4.2,.28,.75,woodM,-4.1,3.87,-4.02,.06);
 // floor rug thick woven oval (slightly elevated)
 const rug=make(group,new T.CylinderGeometry(1,1,.045,80),lav,0,.035,3.4);rug.scale.set(4.2,1,2.6);
 const r2=ann(group,cream,0,.063,3.4,1,.012);r2.rotation.x=-Math.PI/2;r2.scale.set(4,2.43,1);
 // bed frame with turned posts and upholstered headboard, real stitch detail.
 const bed=new T.Group();group.add(bed);for(const x of [-2.3,2.3])for(const z of [-2.6,2.5]){box(bed,.36,1.65,.36,mintD,x,.83,z,.16);ball(bed,mint,x,1.78,z,.24,.24,.24)}
 box(bed,4.95,.55,5.6,mintD,0,.83,0,.18);box(bed,4.75,.54,5.3,cream,0,1.32,0,.25);box(bed,4.9,2.4,.35,mint,0,2.38,-2.65,.32);box(bed,4.35,1.92,.18,mintD,0,2.41,-2.43,.27);
 for(let i=0;i<5;i++){const s=box(bed,.055,1.45,.06,mint,(-2+i)*.68,2.45,-2.29,.02)}box(bed,4.9,.85,.32,mint,0,.93,2.6,.24);
 const pillow=(m)=>{const p=new T.Group();box(p,2.05,.58,1.48,m,0,0,0,.28);
 const seam=nhua('#f4e3ca',{roughness:.9});for(let i=0;i<10;i++){box(p,.11,.025,.025,seam,-.78+i*.17,.12,.718,.01)}return p};
 const pillows=[pillow(cream),pillow(pink),pillow(blue),pillow(quiltM)];pillows.forEach((p,i)=>{bed.add(p);p.position.set(i%2?1.04:-1.04,1.69,-1.95);p.rotation.x=.12;p.visible=i<2});
 const quilt=new T.Group();bed.add(quilt);box(quilt,4.62,.38,3.42,quiltM,0,1.7,.74,.16);
 for(let z=0;z<4;z++)for(let x=0;x<5;x++){box(quilt,.88,.075,.8,quiltM,-1.79+.895*x,1.89,-.46+.81*z,.11)}
 const stitch=nhua('#b37b27',{roughness:.9});for(let i=0;i<5;i++)for(let j=0;j<24;j++){box(quilt,.047,.017,.018,stitch,-2.08+j*.18,1.94,-.9+i*.8,.006)}
 box(quilt,4.6,.66,.16,quiltM,0,1.38,2.4,.08);
 // bedside cabinet with three panel faces, trim and drawer
 const cabinet=new T.Group();cabinet.position.set(3.45,0,-1.4);group.add(cabinet);box(cabinet,1.75,1.72,1.48,woodM,0,.97,0,.1);box(cabinet,1.95,.21,1.68,woodM,0,1.91,0,.09);
 for(const a of [-1,1])for(const b of [-1,1])box(cabinet,.16,.4,.16,woodM,a*.65,.18,b*.53,.045);
 const drawer=new T.Group();cabinet.add(drawer);drawer.position.set(0,1.34,.75);box(drawer,1.47,.57,.17,woodM,0,0,.02,.055);ball(drawer,nhua('#d9ba71',{metalness:.5,roughness:.33}),0,0,.16,.105,.105,.09);box(cabinet,1.45,.58,.12,woodM,0,.63,.75,.055);ball(cabinet,nhua('#d9ba71'),0,.63,.84,.09,.09,.07);
 // lamp behind on shelf
 const lamp=new T.Group();lamp.position.set(3.6,2.03,-2.1);group.add(lamp);make(lamp,new T.CylinderGeometry(.34,.45,.1,32),woodM,0,.05,0);make(lamp,new T.CylinderGeometry(.06,.08,.85,24),woodM,0,.5,0);const shadeMat=mat(woven('#e8c398','#f6ddbd','#b89070'),.9,.02);const shade=make(lamp,new T.CylinderGeometry(.39,.68,.77,32,1,true),shadeMat,0,1.18,0);shade.material.side=T.DoubleSide;const bulb=ball(lamp,new T.MeshStandardMaterial({color:'#ffe6b0',emissive:'#ffc477',emissiveIntensity:.3}),0,1.1,0,.21,.25,.21);
 // wall decor grouped at edges, not behind face
 const shelf=new T.Group();shelf.position.set(-6.7,3.4,-4.1);group.add(shelf);box(shelf,2.55,.17,.64,woodM,0,0,0,.04);
 for(let i=0;i<7;i++){let b=box(shelf,.25,.9+rnd(i)*.4,.45,nhua(['#617c9e','#ac786a','#698e7d','#e7ba73'][i%4]),-1+i*.31,.52,0,.02);b.rotation.z=i===6?-.12:0}
 const pot=make(shelf,new T.CylinderGeometry(.28,.2,.39,24),nhua('#bd8568'),.95,.3,.12);for(let i=0;i<7;i++){const leaf=ball(shelf,nhua('#789f6b'),.95+Math.sin(i*2.4)*.2,.65+rnd(i+20)*.3,.1+Math.cos(i*2.4)*.2,.12,.33,.07);leaf.rotation.z=Math.sin(i)*.68;}
 const frame=box(group,1.42,1.15,.15,woodM,1.4,6.5,-4.27,.05);box(group,1.23,.96,.08,nhua('#f6d88f'),1.4,6.5,-4.15,.02);ball(group,nhua('#b77c68'),1.4,6.53,-4.08,.24,.29,.025);
 // Door and paper calendar
 const door=new T.Group();door.position.set(6.15,0,-4.23);group.add(door);box(door,2.83,6.66,.28,woodM,0,3.33,0,.045);box(door,2.42,6.27,.22,woodM,0,3.18,.18,.04);
 for(const y of [1.56,4.25]){box(door,1.86,2.4,.08,woodM,0,y,.32,.075)}ball(door,nhua('#c5a568',{metalness:.75,roughness:.27}),-.88,2.7,.48,.16,.16,.13);
 const calendarTex=tex((x,n)=>{x.fillStyle='#f5efe0';x.fillRect(0,0,n,n);x.fillStyle='#b24845';x.fillRect(0,0,n,n*.22);x.textAlign='center';x.fillStyle='#b24845';x.font='bold 75px sans-serif';x.fillText('CHỦ NHẬT',n/2,n*.46);x.font='bold 124px sans-serif';x.fillText('27',n/2,n*.78);x.fillStyle='#b24845';x.font='bold 27px sans-serif';x.fillText('DEC  •  SUN',n/2,n*.91)},[1,1],512);
 const calendar=box(door,1.72,1.7,.08,new T.MeshStandardMaterial({map:calendarTex,roughness:.97}),.03,4.62,.45,.035); // canvas on front; panel held in shot
 for(let j=0;j<5;j++){const q=ann(door,nhua('#a07a56',{roughness:.45}),-.63+j*.32,5.42,.52,.09,.025);q.rotation.x=.3}
 return {group,bed,pillows,quilt,lamp,bulb,drawer,door,calendar,make,box,ball,ann,woodM,cream,quiltM,pink,blue,lav};
}
