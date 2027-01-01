// Nâng cảnh vật ba thế giới tập 2, phủ lên the-gioi-2.js sau khi dựng xong. Gọi: dep1(W[0]), dep2(W[1]), dep3(W[2]) rồi W.datDep(b) mỗi khung.
import {T,rnd,mix,bong,nhua} from './may.js';
import {PI,V2,V,TAN} from './the-gioi.js';
import {net} from './chi-tiet.js';
const C=c=>new T.Color(c),nhom=cha=>{const g=new T.Group;cha.add(g);return g};
const tranh=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const phang=(cha,t,w,h,p,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,fog:false,toneMapped:false,depthWrite:false,...o}));m.position.set(...p);cha.add(m);return m};
const troi=(W,mau)=>{const v=W.g.children.find(x=>x.material&&x.material.uniforms&&x.material.uniforms.ms),u=v.material.uniforms;u.a.value.forEach((c,i)=>c.set(mau[i]));return v};
const may=(x,X,Y,R,k,mau)=>{for(let l=0;l<3;l++)for(let i=0;i<9;i++){const a=(i-4)/4,r=R*(.30+.24*(1-a*a)+.10*rnd(k+i)),cx=X+a*R*1.5,cy=Y-R*.34*(1-a*a)+R*.16*rnd(k+i*3);x.fillStyle=mau[l];x.beginPath();x.arc(cx+l*-R*.05,cy-l*R*.075,r*(1-l*.13),0,V2);x.fill()}};
// bụi nắng, hơi, đốm sáng bay: lặp đúng vòng 48 nhịp
function bui(W,n,hop,co,mau,k=1){const ds=[],T_=TAN();for(let i=0;i<n;i++){const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:T_,color:C(mau[i%mau.length]).multiplyScalar(k),transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false,fog:false}));const o={m,x:mix(hop[0],hop[3],rnd(i*3.1+1)),y:mix(hop[1],hop[4],rnd(i*5.3+2)),z:mix(hop[2],hop[5],rnd(i*7.7+3)),s:co*(.4+1.2*rnd(i*9.1)**2),p:rnd(i*2.3)*V2,a:1+Math.floor(rnd(i*4.9)*3)};W.g.add(m);ds.push(o)}
  return b=>{for(const o of ds){const u=b/48*V2*o.a+o.p;o.m.position.set(o.x+Math.sin(u)*.9,o.y+Math.sin(u*2+o.p)*.5,o.z+Math.cos(u)*.6);o.m.scale.setScalar(o.s*(.72+.28*Math.sin(u*3)))}}}

// nhà ống Sài Gòn vẽ tay; l: 0 gần, 1 giữa, 2 xa
const MA=['#f2b84b','#e8795a','#6fb7a5','#f6d98c','#7fa9d6','#ef9d7c','#b9cf86','#f3c6a0','#d9738a'];
const nha=(x,w,h,l)=>{ // l: 0 gần, 1 giữa, 2 xa
    let X=-30,k=l*91+7;
    while(X<w){
      const bw=[150,112,86][l]*(.8+.55*rnd(k+1)),bh=h*[.44,.60,.80][l]*(.72+.42*rnd(k+2)),y=h-bh,m=MA[Math.floor(rnd(k+3)*MA.length)],c=C(m).lerp(C(['#ffe2b8','#ffd9b8','#b9cfe8'][l]),[.10,.42,.74][l]),d=c.clone().multiplyScalar([.66,.78,.90][l]),s=c=>'#'+c.getHexString();
      const gr=x.createLinearGradient(X,0,X+bw,0);gr.addColorStop(0,s(d));gr.addColorStop(.55,s(c));gr.addColorStop(1,s(c.clone().lerp(C('#fff3d0'),.35)));x.fillStyle=gr;x.fillRect(X,y,bw,bh);
      // vữa loang, gạch lộ, gờ tường
      if(l<2){for(let i=0;i<46;i++){x.fillStyle=`rgba(${i%3?'88,48,30':'255,248,225'},${.03+.07*rnd(i+k)})`;x.fillRect(X+bw*rnd(i*3+k),y+bh*rnd(i*7+k),1+2.5*rnd(i),10+46*rnd(i*9+k))}
        for(let i=0;i<2;i++){const gx=X+bw*(.05+.75*rnd(k+i*5)),gy=y+bh*(.2+.6*rnd(k+i*9));for(let r=0;r<4;r++)for(let q=0;q<4;q++)if(rnd(r*5+q+k+i)>.35){x.fillStyle=`rgba(176,84,56,${l?.35:.6})`;x.fillRect(gx+q*9+(r%2)*4,gy+r*5,8,4)}}
        x.fillStyle='rgba(255,250,232,.7)';x.fillRect(X-2,y+6,bw+4,5);x.fillStyle='rgba(70,35,30,.28)';x.fillRect(X,y+11,bw,3)}
      // mái
      const mai=Math.floor(rnd(k+4)*4);x.fillStyle=s(C(['#b4523a','#8d4a3c','#5d7f8c','#c97a4a'][mai]).lerp(C('#ffd9b8'),[.08,.35,.68][l]));
      if(mai<2){x.beginPath();x.moveTo(X-8,y+3);x.lineTo(X+bw*.5,y-bw*.34);x.lineTo(X+bw+8,y+3);x.fill()}else if(mai==2)x.fillRect(X-6,y-10,bw+12,15);else{x.fillRect(X+bw*.14,y-34,bw*.42,36);x.fillStyle=s(d);x.beginPath();x.ellipse(X+bw*.76,y-20,bw*.11,20,0,0,V2);x.fill()}
      if(l<2&&mai<2){x.strokeStyle='rgba(60,18,10,.34)';x.lineWidth=1.3;for(let i=1;i<18;i++){x.beginPath();x.moveTo(X+bw*.5,y-bw*.34);x.lineTo(X-8+(bw+16)*i/18,y+3);x.stroke()}for(let i=1;i<7;i++){const u=i/7;x.beginPath();x.moveTo(X+bw*.5-(bw*.5+8)*u,y-bw*.34*(1-u)+3*u);x.lineTo(X+bw*.5+(bw*.5+8)*u,y-bw*.34*(1-u)+3*u);x.stroke()}}
      if(l<2&&mai==3){x.fillStyle='#c8d0d2';x.fillRect(X+bw*.62,y-44,bw*.26,32);x.beginPath();x.ellipse(X+bw*.75,y-44,bw*.13,6,0,0,V2);x.fill();x.strokeStyle='rgba(80,90,95,.7)';x.lineWidth=1.5;for(let i=1;i<5;i++){x.beginPath();x.moveTo(X+bw*.62,y-44+i*6.5);x.lineTo(X+bw*.88,y-44+i*6.5);x.stroke()}}
      if(l<2&&mai==2){x.strokeStyle='#5a5250';x.lineWidth=1.5;x.beginPath();x.moveTo(X+6,y-34);x.quadraticCurveTo(X+bw*.3,y-26,X+bw*.6,y-34);x.stroke();for(let i=0;i<6;i++){x.fillStyle=['#fff','#ff8fa8','#7fb6ff','#ffd24a'][(i+k)%4];x.fillRect(X+10+i*bw*.09,y-31+3*Math.sin(i),bw*.06,15+5*rnd(i+k))}}
      if(l<2&&rnd(k+5)>.4){x.strokeStyle='rgba(70,50,50,.55)';x.lineWidth=3;x.beginPath();x.moveTo(X+bw*.82,y);x.lineTo(X+bw*.82,y-62);for(let q=0;q<4;q++){x.moveTo(X+bw*.82-15+q*2,y-58+q*11);x.lineTo(X+bw*.82+15-q*2,y-58+q*11)}x.stroke()}
      // tầng: cửa lá sách, ban công, chậu cây, máy lạnh
      const th=[92,70,52][l],cot=Math.max(1,Math.round(bw/[74,56,42][l])),rw=bw/cot;
      for(let yy=y+20,r=0;yy<h-30;yy+=th,r++){x.fillStyle=`rgba(60,30,30,${[.20,.14,.07][l]})`;x.fillRect(X,yy+th-15,bw,4);
        for(let q=0;q<cot;q++){const cx=X+rw*(q+.5),ww=rw*.40,hh=th*.54,sg=rnd(k+r*7+q*3);
          x.fillStyle=sg>.72?'#ffe9a8':s(C('#33505f').lerp(C('#ffd9b8'),[.05,.35,.7][l]));x.fillRect(cx-ww/2,yy,ww,hh);
          if(l<2){x.fillStyle=s(C(['#2f6f5e','#8a4a34','#3f6f9a'][Math.floor(rnd(k+6)*3)]).lerp(C('#ffd9b8'),[.05,.4][l]));x.fillRect(cx-ww/2-ww*.42,yy-2,ww*.38,hh+4);x.fillRect(cx+ww/2+ww*.04,yy-2,ww*.38,hh+4);
            x.fillStyle='rgba(255,255,255,.20)';for(let e=0;e<11;e++){x.fillRect(cx-ww/2-ww*.40,yy+1+e*hh/11,ww*.34,1.4);x.fillRect(cx+ww/2+ww*.06,yy+1+e*hh/11,ww*.34,1.4)}
            if(sg<=.72){x.fillStyle='rgba(200,232,245,.45)';x.beginPath();x.moveTo(cx-ww/2,yy+hh);x.lineTo(cx-ww*.05,yy);x.lineTo(cx+ww*.25,yy);x.lineTo(cx-ww*.2,yy+hh);x.fill()}else{x.fillStyle='rgba(240,120,90,.55)';x.beginPath();x.moveTo(cx-ww/2,yy);x.quadraticCurveTo(cx-ww*.1,yy+hh*.3,cx-ww*.38,yy+hh);x.lineTo(cx-ww/2,yy+hh);x.fill()}
            x.fillStyle='rgba(255,246,220,.85)';x.fillRect(cx-ww/2,yy+hh*.48,ww,2);x.fillRect(cx-1,yy,2,hh);x.fillRect(cx-ww*.95,yy-7,ww*1.9,4);x.fillRect(cx-ww*.6,yy+hh,ww*1.2,3);x.fillStyle='rgba(60,30,30,.25)';x.fillRect(cx-ww*.95,yy-3,ww*1.9,2)}
          if(l==0&&sg>.45&&sg<.72){x.fillStyle='rgba(60,40,45,.75)';x.fillRect(cx-rw*.44,yy+hh+1,rw*.88,4);for(let e=0;e<9;e++)x.fillRect(cx-rw*.43+e*rw*.105,yy+hh-17,2.5,20);x.fillRect(cx-rw*.44,yy+hh-19,rw*.88,3);for(let e=0;e<5;e++){x.fillStyle=['#3f8f4a','#5fb257','#2f7a44'][e%3];x.beginPath();x.arc(cx-rw*.3+e*rw*.15,yy+hh-22-6*rnd(k+e),9+4*rnd(e+k),0,V2);x.fill()}if(rnd(k+r)>.5){x.fillStyle='#f0568a';for(let e=0;e<5;e++){x.beginPath();x.arc(cx-rw*.3+e*rw*.15,yy+hh-27-7*rnd(k*2+e),4,0,V2);x.fill()}}}
          else if(l==0&&sg<.14){x.fillStyle='#e9ecec';x.fillRect(cx-15,yy+hh+6,30,18);x.strokeStyle='#8b9496';x.lineWidth=2;x.beginPath();x.arc(cx-3,yy+hh+15,6.5,0,V2);x.stroke()}}}
      if(l==0&&rnd(k+8)>.45){const t=['PHỞ','CÀ PHÊ','BÁNH MÌ','CHÈ','HỦ TIẾU'][Math.floor(rnd(k+9)*5)].split(' '),c_=[['#c8362b','#fff1cf'],['#1f6b58','#ffe9a8'],['#2f5f9e','#fff6e0']][Math.floor(rnd(k+10)*3)],bx=X+bw-20,by=y+40;x.fillStyle=c_[0];x.fillRect(bx,by,34,34*t.length+12);x.strokeStyle=c_[1];x.lineWidth=2;x.strokeRect(bx+3,by+3,28,34*t.length+6);x.fillStyle=c_[1];x.font='400 15px Dela, sans-serif';x.textAlign='center';t.forEach((q,i)=>x.fillText(q,bx+17,by+28+i*34,26))}
      X+=bw+[3,2,1][l];k+=11}
    // sương nắng mỏng ở chân phố
    const gr=x.createLinearGradient(0,h*.55,0,h);gr.addColorStop(0,'rgba(255,214,150,0)');gr.addColorStop(1,`rgba(255,214,150,${[.38,.55,.72][l]})`);x.globalCompositeOperation='source-atop';x.fillStyle=gr;x.fillRect(0,0,w,h);x.globalCompositeOperation='source-over'};

// 1. Quán phở: phố Sài Gòn sáng sớm, nhà ống nhiều màu, trời trong
export function dep1(W){
  const g=W.g;troi(W,['#d9a87a','#ffb45e','#ffdca0','#a9dcf5','#4fa3e6','#1e66bd']);
  for(const o of g.children.slice())if(o.isMesh&&o.renderOrder<=-5&&o.renderOrder>=-7&&o.material.map)o.visible=false;
  Object.assign(W.den,{nang:'#ffd28a',kn:3.25,troi:'#a9cdff',kt:.82,vien:'#ffb765',kv:2.3,hem:['#cfe2ff','#a06a42'],kh:.58,ke:.62,suong:new T.Fog('#ffdcae',70,210)});
  for(let l=0;l<3;l++)phang(g,net(2048,1024,l<2?2:1,(x,w,h)=>nha(x,w,h,l)),[74,92,112][l],[37,46,56][l],[[2,15.2,-50],[-5,20,-60],[4,25,-70]][l],{}).renderOrder=-5-l;
  // tháp kính xa và mây
  W.may=phang(g,tranh(2048,1024,(x,w,h)=>{may(x,360,520,150,3,['#ffd9b4','#fff0dc','#ffffff']);may(x,1120,360,210,21,['#ffcfae','#ffeeda','#ffffff']);may(x,1760,600,130,44,['#ffd9b4','#fff0dc','#ffffff'])}),150,75,[0,40,-84]);W.may.renderOrder=-8;
  // dây cờ và bóng đèn tròn giăng ngang hẻm
  const B_=[];for(let d=0;d<3;d++){const P=[],z=-6-d*6.5,y0=9.2+d*1.5;for(let k=0;k<=24;k++){const u=k/24;P.push(V(mix(-7.2,8.2,u),y0-1.5*4*u*(1-u),z+Math.sin(u*PI)*.4))}const q=new T.CatmullRomCurve3(P);g.add(new T.Mesh(new T.TubeGeometry(q,40,.022,5),nhua('#2a2226',{roughness:.8})));
    for(let k=1;k<15;k++){const p=q.getPoint(k/15),o=new T.Mesh(new T.SphereGeometry(.15,16,12),new T.MeshBasicMaterial({color:C('#ffc661').multiplyScalar(2.1),toneMapped:false}));o.position.set(p.x,p.y-.2,p.z);g.add(o);B_.push(o)}}
  const d=bui(W,46,[-6.5,1.5,-9,7,9,5],.16,['#ffe2a0','#ffd07a','#fff3d8'],.55);
  W.datDep=b=>{d(b);W.may.position.x=3*Math.sin(b/48*V2);B_.forEach((o,i)=>o.material.color.set('#ffc661').multiplyScalar(1.9+.35*Math.sin(b/48*V2*6+i*1.7)))}}

// 2. Biển phở: nước lèo vàng óng, váng mỡ, hơi bay, trời xanh sâu
export function dep2(W,mNuoc){
  const g=W.g;troi(W,['#c98a45','#ffb54d','#ffe0a2','#a5ddf7','#459fe4','#175fb4']);
  Object.assign(W.den,{nang:'#ffdf9c',kn:2.55,troi:'#cfe2ff',kt:.74,vien:'#ffcf7a',kv:1.9,hem:['#e6efff','#d08a3a'],kh:.50,ke:.66,suong:new T.Fog('#ffe0ac',95,260)});
  const nuoc=g.children.find(x=>x.isMesh&&x.geometry.type=='CircleGeometry'&&x.renderOrder==2&&x.material.alphaMap);if(nuoc){nuoc.material.alphaMap=null;Object.assign(nuoc.material,{opacity:.80,roughness:.10,envMapIntensity:.9});nuoc.material.color.set('#c08606');nuoc.material.needsUpdate=true}
  g.traverse(o=>{const t=o.material&&o.material.map,c=t&&t.image;if(c&&c.width==4096&&c.getContext){const x=c.getContext('2d');x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='multiply';for(let i=0;i<8;i++){const top=i%2?590:535;x.fillStyle=['#ffc46a','#8fd0bd','#ff9f86','#a9c8f2'][i%4];x.fillRect(i*512,155+.485*(top-126),512,.485*138)}x.globalCompositeOperation='destination-over';x.translate(0,-70);nha(x,4096,560,0);x.restore();t.needsUpdate=true}});
  const M=new T.MeshBasicMaterial({map:tranh(256,256,x=>{const g1=x.createRadialGradient(128,128,20,128,128,122);g1.addColorStop(0,'rgba(255,196,60,.22)');g1.addColorStop(.74,'rgba(255,186,40,.34)');g1.addColorStop(.90,'rgba(255,232,150,.95)');g1.addColorStop(1,'rgba(150,84,0,0)');x.fillStyle=g1;x.fillRect(0,0,256,256);x.fillStyle='rgba(255,255,240,.95)';x.beginPath();x.ellipse(88,78,24,12,-.7,0,V2);x.fill()}),transparent:true,depthWrite:false,toneMapped:false}),V_=[];
  for(let i=0;i<120;i++){const a=rnd(i*3.7)*V2,r=3.2+20*Math.sqrt(rnd(i*5.9+1)),s=.16+.85*rnd(i*8.3)**2.4,o=new T.Mesh(new T.PlaneGeometry(2,2),M);o.rotation.x=-PI/2;o.scale.set(s,s*(.82+.3*rnd(i)),1);o.position.set(Math.cos(a)*r,.07,Math.sin(a)*r);o.renderOrder=3;g.add(o);V_.push({o,x:o.position.x,z:o.position.z,p:rnd(i*1.9)*V2})}
  const mm=phang(g,tranh(2048,1024,(x,w,h)=>{may(x,300,560,170,5,['#ffd6a8','#fff0da','#ffffff']);may(x,1020,420,230,31,['#ffcfa0','#ffeed6','#ffffff']);may(x,1740,590,160,57,['#ffd6a8','#fff0da','#ffffff'])}),170,85,[0,44,-86]);mm.renderOrder=-8;
  const d=bui(W,40,[-11,.6,-12,11,10,7],.30,['#fff1cf','#ffe0a0','#ffffff'],.42);
  W.datDep=b=>{d(b);mm.position.x=3*Math.sin(b/48*V2);for(const q of V_)q.o.position.set(q.x+.22*Math.sin(b/48*V2*4+q.p),.07,q.z+.18*Math.cos(b/48*V2*4+q.p))}}

// 3. Trang vở: trời tô màu, đồi bút chì, cầu vồng, cỏ hoa vẽ tay
export function dep3(W){
  const g=W.g;troi(W,['#e9dcc4','#fff1cf','#bfe3fb','#6fb9f0','#3a86d8'].slice(0,5));
  Object.assign(W.den,{nang:'#ffeec6',kn:2.55,troi:'#bcdcff',kt:.84,vien:'#fff3d6',kv:1.5,hem:['#dcecff','#d8bd94'],kh:.58,ke:.44,suong:new T.Fog('#dcefff',60,190)});
  const to=(x,pts,m,d,k)=>{x.save();x.beginPath();pts.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.closePath();x.fillStyle=m;x.fill();x.clip();x.lineWidth=5;x.lineCap='round';for(let i=0;i<900;i++){const a=rnd(i*3.1+k)*2100-30,b=rnd(i*5.7+k)*1024,l=30+60*rnd(i*7.3);x.strokeStyle=d[i%d.length];x.globalAlpha=.28+.3*rnd(i*1.3);x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+l*.4,b-l*.55,a+l,b-l*.7+6*rnd(i));x.stroke()}x.restore();x.strokeStyle='#2b303a';x.globalAlpha=.9;x.lineWidth=7;x.lineJoin='round';for(let q=0;q<2;q++){x.beginPath();pts.slice(0,-2).forEach(([a,b],i)=>{const j=(rnd(i*3+q*17+k)-.5)*6;i?x.lineTo(a,b+j):x.moveTo(a,b+j)});x.stroke();x.lineWidth=3}x.globalAlpha=1};
  const doi=(w,h,bi,cao,k)=>{const p=[];for(let i=0;i<=60;i++){const u=i/60;p.push([u*w,h-(bi+cao*(.5+.5*Math.sin(u*9+k))*(.6+.4*Math.sin(u*4+k*2)))])}p.push([w,h+20],[0,h+20]);return p};
  const lop=[[['#9fd38a',['#4f9d5a','#c9eda0','#6fb76a'],120,110,1.2],-30,84],[['#a6dcc0',['#6fbd9f','#d3f3e0','#86cbb0'],170,150,3.4],-38,100],[['#b9cdf6',['#8fabe8','#e3ecff','#a3bcf0'],230,190,5.1],-46,116]];
  lop.forEach(([a,z,w],i)=>{const m=phang(g,net(2048,1024,2,(x,W_,H_)=>to(x,doi(W_,H_,a[2],a[3],a[4]),a[0],a[1],i*77+3)),w,w*.34,[i*3-3,w*.17-1.2,z]);m.renderOrder=-4-i});
  // cầu vồng bút màu
  const cv=phang(g,tranh(2048,1024,(x,w,h)=>{['#f0645a','#f79a4b','#fbd34f','#7cc96a','#57aee8','#8d7be0'].forEach((c,i)=>{for(let q=0;q<16;q++){x.strokeStyle=c;x.globalAlpha=.34;x.lineWidth=13;x.beginPath();x.arc(w/2+(rnd(i*9+q)-.5)*9,h+40+(rnd(i*5+q*3)-.5)*9,900-i*44+(rnd(q*7+i)-.5)*26,PI*1.0,PI*2);x.stroke()}})}),84,42,[2,17,-52]);cv.renderOrder=-7.5;
  // mây giấy to xa
  const mm=phang(g,tranh(2048,1024,(x,w,h)=>{const ve=(X,Y,R,k)=>{may(x,X,Y,R*1.06,k,['#2b303a','#2b303a','#2b303a']);may(x,X,Y,R,k,['#dcecff','#f4f9ff','#ffffff'])};ve(330,420,150,4);ve(1180,300,190,24);ve(1790,520,130,48)}),130,65,[0,36,-62]);mm.renderOrder=-8;
  // nét vẽ tay bằng bút bi và điểm mười đỏ trên mặt giấy
  const vt=new T.Mesh(new T.PlaneGeometry(20,20),new T.MeshStandardMaterial({map:tranh(2048,2048,x=>{x.lineCap=x.lineJoin='round';const V3=(k,w,c,f)=>{for(let q=0;q<2;q++){x.strokeStyle=c;x.lineWidth=q?w*.5:w;x.globalAlpha=.8;x.beginPath();f(q,(a,b,d)=>{const X=a+(rnd(k+a+q*13)-.5)*6,Y=b+(rnd(k+b+q*29)-.5)*6;d?x.moveTo(X,Y):x.lineTo(X,Y)});x.stroke()}x.globalAlpha=1};
    const sao=(X,Y,R,c,k)=>V3(k,9,c,(q,p)=>{for(let i=0;i<=5;i++){const a=-PI/2+i*PI*4/5;p(X+Math.cos(a)*R,Y+Math.sin(a)*R,!i)}}),tim=(X,Y,R,c,k)=>V3(k,10,c,(q,p)=>{for(let i=0;i<=40;i++){const a=i/40*V2;p(X+R*1.0*Math.sin(a)**3,Y-R*(.82*Math.cos(a)-.32*Math.cos(2*a)-.13*Math.cos(3*a)),!i)}}),oc=(X,Y,R,c,k)=>V3(k,8,c,(q,p)=>{for(let i=0;i<=90;i++){const a=i/90*V2*3.2;p(X+Math.cos(a)*R*i/90,Y+Math.sin(a)*R*i/90,!i)}}),cuon=(X,Y,L,c,k)=>V3(k,8,c,(q,p)=>{for(let i=0;i<=60;i++)p(X+L*i/60+22*Math.sin(i*.9),Y+24*Math.cos(i*.9),!i)});
    const B1='#3b6fd6',TI='#8a5bd0',DO='#e5484d',LA='#35a06a';
    [[330,1180,74,B1],[1730,980,60,TI],[1500,1690,84,B1],[620,760,46,LA],[1260,640,40,DO],[240,1740,56,TI]].forEach((a,i)=>sao(...a,i));[[560,1420,62,DO],[1640,1340,70,DO],[1000,1850,54,TI],[1420,900,40,DO]].forEach((a,i)=>tim(...a,i+9));[[260,900,70,LA],[1780,1700,80,LA],[820,1690,60,B1]].forEach((a,i)=>oc(...a,i+20));cuon(1260,1880,420,B1,31);cuon(130,1500,300,LA,32);cuon(1480,1130,330,B1,33);
    x.save();x.translate(640,1090);x.rotate(-.12);x.fillStyle=DO;x.font='400 190px Dela, sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('10',0,0);x.restore();V3(50,11,DO,(q,p)=>{for(let i=0;i<=50;i++){const a=i/50*V2*1.06;p(640+Math.cos(a)*(190+q*8),1090+Math.sin(a)*(140+q*6),!i)}})}),transparent:true,depthWrite:false,roughness:.95,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));
  vt.rotation.x=-PI/2;vt.position.set(3.4,.012,-.9);vt.receiveShadow=true;g.add(vt);
  // cỏ và hoa vẽ tay cắt giấy, đứng hai bên lối
  const tc=[0,1,2].map(k=>tranh(512,512,(x)=>{x.lineCap='round';const net=(a,c,l)=>{x.strokeStyle='#24402c';x.lineWidth=l+9;x.beginPath();x.moveTo(a[0],a[1]);x.quadraticCurveTo(a[2],a[3],a[4],a[5]);x.stroke();x.strokeStyle=c;x.lineWidth=l;x.stroke()};for(let i=0;i<9;i++){const u=(i-4)/4;net([256+u*60,506,256+u*110,380,256+u*210,300-90*rnd(k*9+i)+60*Math.abs(u)],['#58b25f','#7cc96a','#3f9a55'][i%3],20)}if(k){const mh=['','#f0645a','#f7a93b'][k];for(const[X,Y,R]of[[256,150,40],[150,230,30],[360,215,32]]){net([256,506,256,360,X,Y],'#3f9a55',12);for(let p=0;p<6;p++){const a=p*PI/3;x.fillStyle='#2b303a';x.beginPath();x.arc(X+Math.cos(a)*R,Y+Math.sin(a)*R,R*.74,0,V2);x.fill()}for(let p=0;p<6;p++){const a=p*PI/3;x.fillStyle=mh;x.beginPath();x.arc(X+Math.cos(a)*R,Y+Math.sin(a)*R,R*.62,0,V2);x.fill()}x.fillStyle='#ffe27a';x.beginPath();x.arc(X,Y,R*.62,0,V2);x.fill()}}})),CO=[];
  for(let i=0;i<96;i++){const ben=i%2?1:-1,z=7-rnd(i*3.3)*32,x=ben*((z>-2.5?7.2:2.9)+rnd(i*5.1)*10+Math.max(0,-z)*.10),s=1.0+1.1*rnd(i*7.9),m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshStandardMaterial({map:tc[i%5==0?1:i%7==0?2:0],alphaTest:.4,side:T.DoubleSide,roughness:.9}));m.position.set(x,s*.48,z);m.scale.setScalar(s);m.rotation.y=(rnd(i)-.5)*.7;bong(m);g.add(m);CO.push({m,p:rnd(i*2.7)*V2})}
  W.datDep=b=>{mm.position.x=3*Math.sin(b/48*V2);for(const o of CO)o.m.rotation.z=.05*Math.sin(b/48*V2*8+o.p)}}
