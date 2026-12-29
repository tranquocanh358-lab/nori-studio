// Sân khấu: seek(t) dựng lại đúng khung hình ở giây t. Trang trong cửa sổ là trang thật, chỉ căn nhà và biển hiệu được nhấc ra làm lớp riêng cho nổi khối.
const PT=4,SS=2,W=1080,H=1920,$=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const io=k=>(k=cl(k))<.5?16*k**5:1-Math.pow(-2*k+2,5)/2,em=k=>(k=cl(k),k*k*(3-2*k)),ra=k=>1-Math.pow(1-cl(k),4),vuot=k=>(k=cl(k),1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2));
// ma trận 4x4 theo cột, giống matrix3d của CSS
const I=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],nh=(...L)=>L.reduce((a,b)=>{const r=Array(16).fill(0);for(let c=0;c<4;c++)for(let d=0;d<4;d++)for(let k=0;k<4;k++)r[c*4+d]+=a[k*4+d]*b[c*4+k];return r});
const T=(x,y,z=0)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1],Sc=(s,q=s)=>[s,0,0,0,0,q,0,0,0,0,s,0,0,0,0,1],Rx=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1]},Ry=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1]},Rz=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1]};
const Ps=d=>[1,0,0,0,0,1,0,0,0,0,1,-1/d,0,0,0,1],css=m=>`matrix3d(${nh([.25,0,0,0,0,.25,0,0,0,0,.25,0,0,0,0,1],m).map(v=>+v.toFixed(9)).join()})`,chieu=(m,x,y,z=0)=>{const w=m[3]*x+m[7]*y+m[11]*z+m[15];return[(m[0]*x+m[4]*y+m[8]*z+m[12])/w,(m[1]*x+m[5]*y+m[9]*z+m[13])/w,w]};
function be([p0,p1,p2,p3],w,h){const sx=p0[0]-p1[0]+p2[0]-p3[0],sy=p0[1]-p1[1]+p2[1]-p3[1],a1=p1[0]-p2[0],a2=p3[0]-p2[0],b1=p1[1]-p2[1],b2=p3[1]-p2[1],D=a1*b2-a2*b1,g=(sx*b2-a2*sy)/D,k=(a1*sy-sx*b1)/D;
 return[(p1[0]-p0[0]+g*p1[0])/w,(p1[1]-p0[1]+g*p1[1])/w,0,g/w,(p3[0]-p0[0]+k*p3[0])/h,(p3[1]-p0[1]+k*p3[1])/h,0,k/h,0,0,1,0,p0[0],p0[1],0,1]}
const RAD=Math.PI/180,DM={x:0,y:0,s:1,rx:0,ry:0,rz:0,cy:960},KM=Object.keys(DM);
const kM=(m,t)=>{const o={},u=Math.max(0,t-m.t-(m.d||0)*.55);for(const q of KM){o[q]=m[q]??DM[q];if(m.tr&&q in m.tr)o[q]+=m.tr[q]*u}return o};
function may(t){let i=0;while(i+1<MAY.length&&t>=MAY[i+1].t)i++;const m=MAY[i],B=kM(m,t);if(!i||t>=m.t+m.d)return B;const A=kM(MAY[i-1],t),r=(t-m.t)/m.d,k=m.em?em(r):m.ra?ra(r):io(r),o={};
 for(const q of KM)o[q]=q=='s'?Math.exp(mix(Math.log(A.s),Math.log(B.s),k))*(1-(m.lui||0)*Math.sin(Math.PI*k)):mix(A[q],B[q],k);return o}
function tro(t){let i=0;while(i+1<TRO.length&&t>=TRO[i+1].t-TRO[i+1].d)i++;const b=TRO[i];if(!i||t>=b.t)return[b.x,b.y];const a=TRO[i-1],k=io((t-b.t+b.d)/b.d),dx=b.x-a.x,dy=b.y-a.y,L=Math.hypot(dx,dy)||1,q=(b.c||0)*Math.sin(Math.PI*k);return[mix(a.x,b.x,k)-dy/L*q,mix(a.y,b.y,k)+dx/L*q]}
const cuon=t=>{let y=0;for(const c of CUON)y=mix(y,c.y,io((t-c.t)/(c.d||1)));return y};
let w,d,GO,VIEC=[],vi=0,CH=[],SU=[],gl,U={},TX=[],SAUZ,hB=[0,0,0,0],P3,fsT=150,mauA='#0c1534',nen=[],CX;
const js=s=>w.eval(s);
const GOC=[[.34279,.05389],[.91964,.09337],[.91468,.21967],[.34544,.20605]];
function lam(v){if(v=='ten')d.getElementById('ten').focus({preventScroll:true});if(v=='g2')d.getElementById('g2').focus({preventScroll:true});
 if(/^b[1-4]$/.test(v))js(`toi(${v[1]})`);
 if(v in{vang:1,hong:1,xanh:1,troi:1})js(`mau='${v}';ve()`)}
function gan(te){for(const a of d.getAnimations())if(!a.TE){a.TE=te+1e-6;a.pause()}}
async function anh(u){const r=await fetch(u);return createImageBitmap(await r.blob(),{premultiplyAlpha:'premultiply'})}
const VS=`#version 300 es
in vec2 p;uniform mat4 M;uniform vec4 R;uniform float Z;out vec2 uv,q;void main(){uv=p;q=R.xy+p*R.zw;vec4 s=M*vec4(q,Z,1.);gl_Position=vec4(s.x/540.-s.w,s.w-s.y/960.,0.,s.w);}`;
// Tia đi từ gần tới xa. Gặp mặt vật thì lấy màu ở đó. Chui ra sau một vật thì coi mặt vừa bay qua là kéo dài tiếp phía sau, lấy hình soi gương qua mép, nên chỗ khuất lộ ra vẫn có hình.
const FS=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 uv,q;out vec4 o;uniform sampler2D A,B,S,H;uniform vec2 k,C;uniform float song,nhay,ngay,clipY,hmin,hmax,vien;uniform vec3 L;
vec2 kt;float th(vec2 c){return texelFetch(H,ivec2(clamp(c,0.,.99999)*kt),0).x;}
float mi(vec2 c){vec2 g=clamp(c,0.,.99999)*kt-.5;ivec2 i=ivec2(max(floor(g),0.)),m=ivec2(kt)-1;vec2 f=g-floor(g);float a=texelFetch(H,i,0).x,b=texelFetch(H,min(i+ivec2(1,0),m),0).x,c0=texelFetch(H,min(i+ivec2(0,1),m),0).x,d=texelFetch(H,min(i+1,m),0).x;
 float lo=min(min(a,b),min(c0,d)),hi=max(max(a,b),max(c0,d));return hi-lo<.12?mix(mix(a,b,f.x),mix(c0,d,f.x),f.y):th(c);}
void main(){if(q.y>clipY)discard;kt=vec2(textureSize(H,0));vec2 p=vec2(-1.);float n=100.,dh=(hmax-hmin)/n,ph=hmax,zA=hmin;bool sau=false;vec2 cE=uv,lui=k/max(length(k*kt),1e-6);
 for(float i=0.;i<n;i++){float h=hmax-dh*i;vec2 c=uv+h*k;float z=th(c);
  if(z>=h){if(!sau){float lo=h,hi=ph;for(int j=0;j<8;j++){float g=.5*(lo+hi);if(mi(uv+g*k)>=g)lo=g;else hi=g;}vec2 e=uv+lo*k;if(mi(e)-lo<.16){p=e;break;}sau=true;cE=uv+hi*k+lui*2.5;zA=min(mi(cE),h);}
   if(h<=zA){vec2 g=2.*cE-c;p=abs(mi(g)-zA)<.5?g:cE;break;}}
  else sau=false;
  ph=h;}
 if(p.x<0.||p.y<0.||p.x>1.||p.y>1.)discard;
 vec4 a=textureLod(A,p,muc),b=textureLod(B,p,muc);float d;if(ngay>.5)d=distance(gl_FragCoord.xy,C)/(900.*SS.);else d=distance(texture(S,p).yzw,L)/6.;
 float m=smoothstep(0.,.22,song-d)*nhay,e=exp(-pow((song-d-.05)/.09,2.))*vien;vec4 c=mix(a,b,m);c.rgb+=b.rgb*e*1.1+vec3(1.,.8,.45)*e*.16*b.a;o=c;}`.replace('SS.',SS+'.').replace('uniform vec3 L;','uniform vec3 L;uniform float muc;');
function tex(src,mm){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);for(const s of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,s,gl.CLAMP_TO_EDGE);return x}
window.ready=(async()=>{
 const f=$('trang');await new Promise(r=>{f.onload=r;f.src='/trang/thu/index.html'});w=f.contentWindow;d=w.document;$('cua').style.zoom=PT;await d.fonts.ready;await document.fonts.ready;
 await Promise.all(['700 100px Phudu','600 44px Phudu','700 50px "Be Vietnam Pro"','500 25px "Be Vietnam Pro"'].map(x=>document.fonts.load(x,'Nhà Thơm Cô Hạnh Quận ĐTừ')));
 const st=d.createElement('style');st.textContent='.nha img,.quang,.bien{visibility:hidden}.canh::before{background:linear-gradient(#0a1130,#16245a 80%,#111b45)!important}.canh::after{display:none}.vA,.vB{position:absolute;inset:0;z-index:-1;pointer-events:none}html{scrollbar-width:none}input{caret-color:transparent!important}.nut:hover{background:var(--den)}';d.head.append(st);
 for(const c of['vA','vB']){const e=d.createElement('div');e.className=c;d.querySelector('.canh').append(e)}
 js("matchMedia=()=>({matches:false})");GO=d.createElement('canvas').getContext('2d');GO.font='600 18px "Be Vietnam Pro"';GO.letterSpacing='-0.187px';
 // căn nhà: 6 ảnh ánh sáng và bản đồ độ sâu
 $('nha').width=W*SS;$('nha').height=H*SS;gl=$('nha').getContext('webgl2',{premultipliedAlpha:true,antialias:false,preserveDrawingBuffer:true});gl.getExtension('OES_texture_float_linear');gl.getExtension('EXT_color_buffer_float');
 const pr=gl.createProgram();for(const[k,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));gl.attachShader(pr,x)}gl.linkProgram(pr);gl.useProgram(pr);
 const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 for(const u of['M','R','Z','A','B','S','k','C','song','nhay','ngay','clipY','hmin','hmax','vien','L','H','muc'])U[u]=gl.getUniformLocation(pr,u);
 gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);for(let i=0;i<6;i++)TX.push(tex(await anh(`/nha/${i}.png`)));gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
 const sj=await(await fetch('/nha/sau.json')).json(),sb=new Float32Array(await(await fetch('/nha/sau.bin')).arrayBuffer());SAUZ=sj;P3={a:sb,w:sj.w,h:sj.h};const x=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,sj.w,sj.h,0,gl.RGBA,gl.FLOAT,sb);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
 gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.uniform1i(U.A,0);gl.uniform1i(U.B,1);gl.uniform1i(U.S,2);gl.uniform1i(U.H,3);
 {const z=new Uint16Array(await(await fetch('/nha/cao.bin')).arrayBuffer());gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R16F,sj.W,sj.H,0,gl.RED,gl.HALF_FLOAT,z);for(const m of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,m,gl.NEAREST)}
 hB=GOC.map(([u,v])=>lay(u,v)[0]);
 // chữ trên biển: từng chữ một ô riêng để đáp xuống đúng chỗ
 const B=$('bien').firstChild;for(const c of PHIM.filter(p=>p.o=='ten')){const i=document.createElement('i');i.textContent=c.c;B.append(i);c.e=i}B.style.fontSize='150px';let r=B.offsetWidth;fsT=r>900?150*900/r:150;B.style.fontSize=fsT+'px';const bw=B.offsetWidth;B.style.left=(1000-bw)/2+'px';
 for(const c of PHIM.filter(p=>p.o=='ten')){c.X=(1000-bw)/2+c.e.offsetLeft+c.e.offsetWidth/2;c.e.style.opacity=0;if(c.c==' ')continue;const e=document.createElement('div');e.className='bay';e.textContent=c.c;e.style.cssText='position:absolute;left:0;top:0;transform-origin:0 0';$('lop').append(e);c.b=e;c.w=e.offsetWidth}
 for(const c of CHU){const e=document.createElement('div');e.className='cd';e.style.cssText=`position:absolute;left:0;top:0;transform-origin:0 0;font-size:${c.c}px;${c.m?'color:#10283A':''}`;e.innerHTML=c.v.split('|').map(l=>`<span class="l"><span>${l}</span></span>`).join('');$('lop').append(e);c.e=e;c.h=e.offsetHeight}
 for(const b of BAM.filter(b=>b.v!='ket')){const e=document.createElement('div');e.className='gon';e.style.cssText+='position:absolute;left:0;top:0;transform-origin:0 0';$('lop').append(e);b.e=e}
 VIEC=[...PHIM.map(p=>({t:p.t,p})),...BAM.map(b=>({t:b.t+.05,b}))].sort((a,b)=>a.t-b.t);gan(-9);await new Promise(r=>setTimeout(r,300))})();
const lay=(u,v)=>{const x=Math.min(P3.w-1,u*P3.w|0),y=Math.min(P3.h-1,v*P3.h|0),i=(y*P3.w+x)*4;return P3.a.slice(i,i+4)};
const MAUN={vang:'#F7C643',xanh:'#BFE3D6',troi:'#BBDDF2',hong:'#F8C9C4'},DO={vang:'#CB1F34',xanh:'#0E6B52',troi:'#0F5C96',hong:'#B3233F'};
const CAMON=BAM.filter(b=>b.v in MAUN);
window.seek=t=>{
 while(vi<VIEC.length&&VIEC[vi].t<=t){const e=VIEC[vi++];if(e.p){const o=d.getElementById(e.p.o),L=PHIM.filter(p=>p.o==e.p.o&&p.i<=e.p.i).map(p=>p.c).join('');o.value=L;o.oninput()}else lam(e.b.v);gan(e.t-(e.b&&e.b.v=='b4'?.3:0))}
 for(const a of d.getAnimations({subtree:true}))if(a.TE!==undefined)a.currentTime=Math.max(0,(t-a.TE)*1000);
 const b=js('b'),m=may(t),M=nh(T(540,m.cy),Ps(2600),Rz(m.rz*RAD),Rx(m.rx*RAD),Ry(m.ry*RAD),Sc(m.s),T(-m.x,-m.y)),y=b==4?cuon(t):0;w.scrollTo(0,y);window.scrollTo(0,0);
 // nền và màu ngày: vòng tròn lan ra từ con trỏ
 let ci=-1;CAMON.forEach((c,i)=>{if(t>=c.t+.03)ci=i});const vA=d.querySelector('.vA'),vB=d.querySelector('.vB');
 const cu=ci>0?MAUN[CAMON[ci-1].v]:'';if(ci>=0){const c=CAMON[ci],R=ra((t-c.t-.03)/(ci?.5:.8)),q=chieu(M,c.x,c.y),n=MAUN[c.v];$('nenB').style.cssText=`background:radial-gradient(120% 80% at 50% 60%,color-mix(in srgb,${n} 82%,#fff),${n} 60%,color-mix(in srgb,${n} 88%,#23303a));clip-path:circle(${R*2100}px at ${q[0]}px ${q[1]}px)`;
  $('nenA').style.cssText=cu?`background:radial-gradient(120% 80% at 50% 60%,color-mix(in srgb,${cu} 82%,#fff),${cu} 60%,color-mix(in srgb,${cu} 88%,#23303a))`:'';vA.style.background=cu||'none';vB.style.cssText=`background:${n};clip-path:circle(${R*900}px at ${c.x}px ${c.y}px)`}else{$('nenA').style.cssText=$('nenB').style.cssText='';vA.style.background='none';vB.style.cssText=''}
 const ng=ci>=0?ra((t-CAMON[0].t-.03)/.6):0;$('thanh').style.background=ng>.3?'rgba(255,255,255,.72)':'';$('thanh').style.color=ng>.3?'#33424e':'';document.querySelectorAll('#thanh i').forEach(e=>e.style.background=ng>.3?'#a9b4bc':'');
 $('ngoai').style.transform=css(nh(M,T(0,-40),Sc(1/PT)));
 // căn nhà
 const nr=d.querySelector('.nha').getBoundingClientRect(),noi=(1-em((t-21)/.9))*46+(t>26?em((t-26.1)/.9)*46:0),k=[Math.tan(m.ry*RAD),-Math.tan(m.rx*RAD)],kh=SAUZ.k*.5;
 let di=0;while(di+1<DEN.length&&t>=DEN[di+1].t)di++;const D=DEN[di],u=t-D.t;let song=u<0?0:D.k=='ngay'?ra(u/.8)*2.6:u*3.1,nhay=1,vien=D.k?0:Math.exp(-u*1.7);
 if(D.k=='bien'){song=u<0?0:9;nhay=u<0?0:u<.06?.8:u<.13?.1:u<.2?1:u<.31?.16:u<.36?.9:u<.42?.45:1}
 if(D.k==undefined&&u>0)nhay=u<.05?.75:u<.1?.25:1;
 gl.viewport(0,0,W*SS,H*SS);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.uniformMatrix4fv(U.M,false,M);gl.uniform4f(U.R,nr.left,nr.top,nr.width,nr.height);gl.uniform1f(U.Z,noi);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TX[D.a]);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,TX[D.b]);
 gl.uniform2f(U.k,k[0]*kh,k[1]*kh*(nr.width/nr.height));gl.uniform1f(U.hmin,SAUZ.min);gl.uniform1f(U.hmax,SAUZ.max);gl.uniform1f(U.song,song);gl.uniform1f(U.nhay,nhay);gl.uniform1f(U.vien,vien);gl.uniform1f(U.ngay,D.k=='ngay'?1:0);const pL=lay(D.u,Math.max(0,D.v));gl.uniform3f(U.L,pL[1],pL[2],pL[3]);const cq=chieu(M,62,146);gl.uniform2f(U.C,cq[0]*SS,(H-cq[1])*SS);gl.uniform1f(U.muc,Math.max(0,Math.log2(2160/(nr.width*m.s*SS))));
 const cb=d.querySelector('.chot'),ck=b==4?cb.getBoundingClientRect().top:1e5;gl.uniform1f(U.clipY,ck);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 // biển hiệu: bốn góc xê dịch theo độ sâu y như căn nhà
 const G=GOC.map(([u,v],i)=>[nr.left+(u-hB[i]*k[0]*kh)*nr.width,nr.top+(v-hB[i]*k[1]*kh*nr.width/nr.height)*nr.height]),MB=nh(M,T(0,0,noi),be(G,1000,280));
 const sp=d.getElementById('b-khu'),co=sp.textContent,tk=em((t-8.25)/.4),yb=mix(140,100,tk);$('bien').style.transform=css(MB);const bb=$('bien').firstChild,ss=$('bien').lastChild;bb.style.top=yb-fsT*.65+'px';$('cho').style.opacity=t<3.4?.42:0;ss.textContent=co;ss.style.fontSize=sp.style.fontSize||'60px';const dn=ci>=0?DO[CAMON[ci].v]:'#c4192d';$('bien').style.color=dn;
 // chữ bay từ ô nhập lên biển
 for(const c of PHIM.filter(p=>p.o=='ten')){const u=(t-c.t-.03)/BAY,on=u>=1;c.e.style.opacity=on?1:0;const x=t-c.t-.03-BAY;c.e.style.color=on&&x<.3?`color-mix(in srgb,#ff9d1e ${100*(1-x/.3)}%,${dn})`:'';if(!c.b)continue;c.b.style.display=u>0&&!on?'':'none';if(u<=0||on)continue;
  const x0=16+24+GO.measureText(TEN.slice(0,c.i)).width+GO.measureText(c.c).width/2,A=nh(M,T(x0,158,8),Sc(.19),T(-c.w/2,-65)),Z=nh(MB,T(c.X,yb),Sc(fsT/100),T(-c.w/2,-65)),q=em(u),N=A.map((v,i)=>mix(v/A[15],Z[i]/Z[15],q)),lx=(c.i%2?1:-1)*(50+c.i*5)*Math.sin(Math.PI*q)*m.s/3,sz=1+.75*Math.sin(Math.PI*q);c.b.style.transform=css(nh(T(lx,-26*Math.sin(Math.PI*q)*m.s),N,T(c.w/2,65),Sc(sz),T(-c.w/2,-65)))}
 // vệt sáng quanh biển
 const bs=t<3.42?0:nhay*(D.k=='bien'?1:1)*(1-ng),bc=chieu(nh(M,T(0,0,noi)),nr.left+nr.width*.63,nr.top+nr.height*.13);$('am').style.opacity=bs;$('am').style.transform=css(nh(T(bc[0],bc[1]),Sc(m.s/1.9*.92),T(-380,-380)));
 // con trỏ soạn thảo trong ô
 const oo=b<3?d.activeElement:null,cr=$('caret');if(oo&&oo.tagName=='INPUT'&&t>2.55){const r=oo.getBoundingClientRect(),cuoi=Math.max(...PHIM.filter(p=>p.t<=t).map(p=>p.t),2.55);cr.style.display=(t-cuoi)%1<.55?'':'none';cr.style.transform=css(nh(M,T(r.left+16+GO.measureText(oo.value).width+1,r.top+29.5)))}else cr.style.display='none';
 // con trỏ chuột, vòng loang và nút lún xuống
 let nhan=0;for(const c of BAM){const x=t-c.t;if(x>-.09&&x<.2)nhan=Math.max(nhan,x<0?1+x/.09:1-x/.2);if(!c.e)continue;const r=x/.55;c.e.style.display=x>0&&r<1?'':'none';if(x>0&&r<1){const s=(8+70*ra(r))/100,bk=c.t>=18;c.e.style.opacity=(1-r)*.9;c.e.style.borderColor=bk?'#fff':'#FFD34D';c.e.style.transform=css(nh(M,T(c.x,c.y,4),Sc(s),T(-50,-50)))}}
 let tx,ty;const kt=t>26?1:0;if(kt){const q=io((t-26.7)/1.15),qx=mix(1180,640,q),qy=mix(1500,KET+22,q);tx=qx-140*Math.sin(Math.PI*q);ty=qy}else{const p=tro(t);[tx,ty]=chieu(M,p[0],p[1],10)}
 const v0=kt?0:(()=>{const a=tro(t-.03),c=tro(t+.03);return cl((c[0]-a[0])/.06/900,-1,1)})(),cs=(2.15+.42*(m.s-1.9))*(1-.17*nhan)*(kt?1.25:1);$('tro').style.transform=css(nh(T(tx,ty),Rz(v0*.3),Sc(cs),T(-3,-2)));$('tro').style.opacity=t>=24&&t<24?0:1;
 d.querySelectorAll('.nut,.mau button').forEach(e=>e.style.transform='');const gn=BAM.find(c=>Math.abs(t-c.t)<.25);if(gn&&b<4&&nhan){const e=gn.v[0]=='b'?d.querySelector('form:not([hidden]) .nut'):gn.v in MAUN?d.querySelector(`.mau button[value=${gn.v}]`):null;if(e)e.style.transform=`scale(${1-.045*nhan})`}
 // chữ lớn
 for(const c of CHU){const on=t>=c.t&&t<c.den+.05;c.e.style.display=on?'':'none';if(!on)continue;const lui=c.m?0:0;c.e.style.transform=c.m?`translate(21px,${KY/4}px) scale(.5)`:css(nh(M,T(4,-58-c.h,34)));[...c.e.querySelectorAll('.l>span')].forEach((s,i)=>{const a=ra((t-c.t-i*.09)/.55),z=em((t-c.den+.22-i*.03)/.24);s.style.transform=`translateY(${(1-a)*118-z*118}%)`})}

 {const c=BAM[BAM.length-1],r=(t-c.t)/.6,e=$('gc');e.style.display=r>0&&r<1?'':'none';if(r>0&&r<1){e.style.opacity=(1-r)*.8;e.style.transform=css(nh(T(640,KET+22),Sc(.4+3*ra(r)),T(-50,-50)))}}
 ket(t)};
const KET=640,KY=196;
const K=document.createElement('div');K.id='ket';K.innerHTML=`<div id="ko" style="position:absolute;left:84px;top:${KET-68}px;width:912px;height:172px;border-radius:32px;background:#fff"><span style="position:absolute;left:44px;top:26px;font:400 36px/48px 'Be Vietnam Pro';letter-spacing:-.01em;color:#5d6575">Tên tiệm</span><i id="kc" style="position:absolute;left:44px;top:86px;width:5px;height:56px;background:#12182a"></i></div><div id="kg" style="position:absolute;left:84px;top:${KET+136}px;font:600 41px/58px 'Be Vietnam Pro';letter-spacing:-.03em">Bấm link ở bài này, xem thử miễn phí.<br><span style="font-weight:400">Dựng thật 1.490.000đ, ưng bản nháp mới cọc.</span></div>`;document.body.insertBefore(K,$('tro'));
function ket(t){const on=t>26.3;K.style.display=on?'':'none';const g=$('ghi'),a=t<26?em((t-3)/.4)*(1-em((t-6)/.3)):em((t-27.4)/.4);g.style.opacity=a*.85;g.style.color=t>18?'#10283A':'#fff';g.style.top=t<26?'460.5px':(KET+266)/4+'px';g.style.fontSize=t<26?'25px':'29px';g.style.textAlign=t<26?'center':'left';g.style.paddingLeft=t<26?0:'84px';g.textContent=t<26?'Tên tiệm, giá và khu trong clip là ví dụ.':'Trạm 0 Đồng. Tên tiệm và giá trong clip là ví dụ.';if(!on)return;
 const x=t-28,k=vuot((t-26.8)/.42);$('ko').style.transform=`scale(${k})`;$('ko').style.transformOrigin='12% 50%';$('ko').style.boxShadow=x>0?`0 0 0 ${6*ra(x/.2)}px #bbddf2,0 0 0 ${12*ra(x/.2)}px #10283A`:'0 20px 50px rgba(16,40,58,.16)';$('kc').style.opacity=x>0&&x%1<.55?1:0;const q=em((t-27.15)/.35);$('kg').style.opacity=q;$('kg').style.transform=`translateY(${(1-q)*24}px)`}
// số khung phụ theo tốc độ: máy quay, con trỏ, chữ bay
window.nhanh=t=>{const e=1/120,a=may(t),b=may(t+e),v=Math.hypot((b.x-a.x)*a.s,(b.y-a.y)*a.s,b.cy-a.cy)+Math.abs(b.s/a.s-1)*620+Math.abs(b.ry-a.ry)*9+Math.abs(b.rx-a.rx)*9,p=tro(t),q=tro(t+e),c=Math.hypot(q[0]-p[0],q[1]-p[1])*a.s+(t>23&&t<27?Math.abs(cuon(t+e)-cuon(t))*a.s:0)+(PHIM.some(x=>x.o=='ten'&&t>x.t&&t<x.t+.5)?7:0);const n=Math.max(v,c);return n<1.2?1:n<4?3:n<9?5:n<20?8:11};
