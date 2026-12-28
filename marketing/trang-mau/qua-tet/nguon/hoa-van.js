// Vẽ hoa văn, nhãn, chữ ép kim cho hộp. node hoa-van.js <thư mục ra>   Mỗi hình ra 2 tấm: <tên>.png (màu in) và <tên>-m.png (đỏ: ép kim, lục: độ dập)
const {chromium}=require('playwright'),fs=require('fs');const O=process.argv[2];fs.mkdirSync(O,{recursive:true});
const C={dao:'#F6C0C4',daodam:'#E2536F',man:'#6B1030',mandam:'#490820',mansang:'#A62A4E',quat:'#F28C1E',giay:'#FFF7F0'};
const P=(cx,cy,r,a)=>[cx+r*Math.cos(a),cy+r*Math.sin(a)],n=x=>x.toFixed(2);
// f = tô ép kim, s = nét ép kim
const la=(x,y,l,a)=>{const[p,q]=P(x,y,l,a),[c1,d1]=P(x,y,l*.6,a-.55),[c2,d2]=P(x,y,l*.6,a+.55);return`<path class="f" d="M${n(x)} ${n(y)}Q${n(c1)} ${n(d1)} ${n(p)} ${n(q)}Q${n(c2)} ${n(d2)} ${n(x)} ${n(y)}Z"/>`};
const hoa=(R,canh,nhi='f',tam)=>{let s='';for(let i=0;i<5;i++){const[x,y]=P(0,0,R*.54,i*1.2566-1.5708);s+=`<circle cx="${n(x)}" cy="${n(y)}" r="${n(R*.44)}" fill="${canh}"/>`}for(let i=0;i<10;i++){const a=i*.6283-1.5708+.314,k=i%2?.62:.44,[x,y]=P(0,0,R*k,a),[u,v]=P(0,0,R*.16,a);s+=`<path class="s" d="M${n(u)} ${n(v)}L${n(x)} ${n(y)}" stroke-width="${n(R*.032)}"/><circle class="${nhi}" cx="${n(x)}" cy="${n(y)}" r="${n(R*.055)}"/>`}return s+`<circle cx="0" cy="0" r="${n(R*.13)}" ${tam?`fill="${tam}"`:'class="f"'}/>`};
const o={
 dao:t=>`<rect x="${-t/2}" y="${-t/2}" width="${t}" height="${t}" fill="${C.dao}"/>`+hoa(t*.43,C.daodam),
 quat:t=>`<rect x="${-t/2}" y="${-t/2}" width="${t}" height="${t}" fill="${C.man}"/><circle cy="${t*.06}" r="${t*.31}" fill="${C.quat}"/>`+la(0,-t*.24,t*.3,-.55)+la(0,-t*.24,t*.3,-2.6)+`<circle class="f" cx="${-t*.11}" cy="${-t*.05}" r="${t*.028}"/><circle class="f" cx="${-t*.17}" cy="${t*.04}" r="${t*.018}"/>`,
 man:t=>`<rect x="${-t/2}" y="${-t/2}" width="${t}" height="${t}" fill="${C.quat}"/><circle cy="${t*.05}" r="${t*.33}" fill="${C.man}"/><path class="s" d="M0 ${-t*.28}C${t*.13} ${-t*.1} ${t*.13} ${t*.2} 0 ${t*.38}" stroke-width="${t*.022}"/>`+la(0,-t*.28,t*.27,-.45),
 phao:t=>{let s=`<rect x="${-t/2}" y="${-t/2}" width="${t}" height="${t}" fill="${C.mandam}"/>`;for(let i=0;i<4;i++)s+=`<path class="s" d="M${-t/2+t*(.24+i*.22)} ${t/2}A${t*(.24+i*.22)} ${t*(.24+i*.22)} 0 0 0 ${-t/2} ${t/2-t*(.24+i*.22)}" stroke-width="${t*.024}"/>`;return s},
};
const X=(k,x,y,t,q=0)=>`<g transform="translate(${n(x)} ${n(y)}) rotate(${q*90})">${o[k](t)}</g>`;
// Mặt nắp 34.6 x 25.6 cm: gạch hoa 4.2 cm viền quanh, giữa để trơn cho logo
function nap(logo){const t=4.2,nx=8,ny=6,x0=(34.6-t*(nx-1))/2,y0=(25.6-t*(ny-1))/2;let s=`<rect width="34.6" height="25.6" fill="${C.man}"/>`;const D=['dao','quat','phao','man'];
 const B=['dqpdmpqd','qp____dm','mdp__pdq'.replace(/_/g,'_'),'pq____md','dm____qp','qdpmdqpd'];const K={d:'dao',q:'quat',m:'man',p:'phao'};
 const L=['dqpdmpqd','mp____dq','qd____mp','pm____qd','dq____pm','mpdqpdmq'];
 L.forEach((h,j)=>[...h].forEach((c,i)=>{if(c!='_')s+=X(K[c],x0+i*t,y0+j*t,t+.004,c=='p'?(i*3+j)%4:0)}));
 // ô logo
 s+=`<rect class="s" x="${n(x0+1.5*t+.55)}" y="${n(y0+.5*t+.55)}" width="${n(4*t-1.1)}" height="${n(4*t-1.1)}" rx=".25" stroke-width=".07"/>`;
 return s+`<g transform="translate(17.3 12.8)">${logo}</g>`}
// Logo minh họa, không phải công ty nào
const cg=(x,y,q)=>`<path class="f" transform="translate(${x} ${y}) rotate(${q*90})" d="M-.92 -.92A1.84 1.84 0 0 1 .92 .92H-.92Z"/>`;
const logo=`<g transform="translate(0 -2.45)">${cg(-1,-1,1)}${cg(1,-1,0)}${cg(1,1,3)}${cg(-1,1,2)}</g><text class="f" y="1.75" font-size="1.95" text-anchor="middle" font-family="Montagu Slab" font-weight="700">Công ty bạn</text><text class="f" y="3.6" font-size="1.05" text-anchor="middle" font-family="Montagu Slab" font-weight="500">Tết Đinh Mùi 2027</text>`;
const T=(x,y,z,t,c,w=700,a='middle',f='Montagu Slab')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="${a}" font-family="${f}" font-weight="${w}" ${c=='f'?'class="f"':`fill="${c}"`}>${t}</text>`;
const tron=(R,nen,m,t1,t2,g,c)=>`<rect width="${2*R}" height="${2*R}" fill="${nen}"/><g transform="translate(${R} ${R})"><circle class="s" r="${R*.93}" stroke-width="${R*.018}"/><circle class="s" r="${R*.885}" stroke-width="${R*.007}"/><g transform="translate(0 ${-R*.4})">${m}</g>${T(0,R*.2,R*.27,t1,c)}${t2?T(0,R*.47,R*.27,t2,c):''}${T(0,R*.72,R*.15,g,c,500)}</g>`;
const ky='M0 0c.5-1.5 1.1-2 1.2-1.3c.1.7-1 1.9-.5 1.9c.6 0 1-1.4 1.4-1.4c.4 0-.2 1.2.2 1.2c.5 0 .7-1 1.1-1c.4 0-.1.9.4.8c.7-.1 1-2.6 1.6-2.4c.5.2-.9 2.3-.3 2.4c.7.1 1.1-.9 1.6-.9c.4 0 0 .7.5.6c.6-.1 1.4-.6 2.6-.5';
// phiếu địa chỉ dán trên nắp
const phieu=(a,b)=>`<rect width="19" height="10.5" fill="${C.giay}"/><rect width="1.4" height="10.5" fill="${C.quat}"/>${T(2.6,3.7,2.2,a,C.man,700,'start')}${T(2.6,8.2,3.8,b,C.man,700,'start')}`;
const V={
 nap:[34.6,25.6,120,nap(logo)],
 tra:[8.8,8.8,150,tron(4.4,C.man,hoa(1.35,C.dao),'Trà nhài','','100 g','f')],
 mat:[7,7,150,tron(3.5,C.quat,`<path fill="${C.man}" d="M0 -.95L.82 -.47V.47L0 .95L-.82 .47V-.47Z"/><path class="f" d="M0 -.5L.43 -.25V.25L0 .5L-.43 .25V-.25Z"/>`,'Mật ong','hoa nhãn','200 g',C.man)],
 thantra:[27.7,5,90,(()=>{let s=`<rect width="27.7" height="5" fill="${C.dao}"/>`;const t=27.7/8;for(let i=0;i<8;i++)s+=X(['dao','man','quat','phao'][i%4],t*(i+.5),2.5,t);return s+`<rect width="27.7" height=".77" fill="${C.man}"/><rect y="4.23" width="27.7" height=".77" fill="${C.man}"/>`})()],
 // đai niêm phong hộp mẫu: 8 cm rộng, chạy ngang nắp
 dai:[34.6,6.4,120,`<rect width="34.6" height="6.4" fill="${C.giay}"/><rect width="34.6" height=".5" fill="${C.quat}"/><rect y="5.9" width="34.6" height=".5" fill="${C.quat}"/>${T(1.7,2.95,1.9,'Hộp mẫu đối chứng',C.man,700,'start')}${T(1.7,4.75,1.05,'Sáu món, 980 g. Chỉ mở khi hàng về.',C.mandam,500,'start','Commissioner')}<path d="M24.6 4.1H32.6" stroke="${C.man}" stroke-width=".05"/><g transform="translate(24.7 3.6) scale(.9)"><path d="${ky}" fill="none" stroke="#1D3FA0" stroke-width=".17" stroke-linecap="round" stroke-linejoin="round"/></g>${T(28.6,5.2,.85,'Người đặt ký niêm phong',C.mandam,500,'middle','Commissioner')}`],
 p1:[19,10.5,100,phieu('Hà Nội','60 hộp')],
 p2:[19,10.5,100,phieu('Đà Nẵng','35 hộp')],
 p3:[19,10.5,100,phieu('Nhà chị Lan','1 hộp')],
 // ruột đào sấy: đỏ quanh chỗ bỏ hạt, tia tỏa ra mép
 ruotdao:[4,4,150,`<defs><radialGradient id="g"><stop offset="0" stop-color="#B8421F"/><stop offset=".22" stop-color="#C9501F"/><stop offset=".46" stop-color="#F08F2C"/><stop offset=".8" stop-color="#F79A30"/><stop offset="1" stop-color="#E9822A"/></radialGradient></defs><rect width="4" height="4" fill="url(#g)"/>`+[...Array(46).keys()].map(i=>{const a=i*.1366+Math.sin(i*7)*.05,r=.85+.35*Math.abs(Math.sin(i*3.7)),[x,y]=P(2,2,.42,a),[u,v]=P(2,2,r,a+.04);return`<path d="M${n(x)} ${n(y)}L${n(u)} ${n(v)}" stroke="#C4481E" stroke-opacity=".5" stroke-width="${n(.03+.03*Math.abs(Math.sin(i*5)))}" stroke-linecap="round" fill="none"/>`}).join('')],
 ten:[11,3,120,`<rect width="11" height="3" fill="${C.man}"/>${T(5.5,2.05,1.55,'Gánh Chạp','f')}`],
 thiep:[10,14.5,110,`<rect width="10" height="14.5" fill="${C.giay}"/><g transform="translate(5 5)">${hoa(3.1,C.daodam)}</g>${T(5,10.6,1.25,'Chúc Tết',C.man)}${T(5,12.1,1.25,'Đinh Mùi',C.man)}`],
};
(async()=>{const b=await chromium.launch(),p=await b.newPage();for(const[k,[w,h,d,s]]of Object.entries(V)){if(process.argv[3]&&!process.argv[3].split(',').includes(k))continue;for(const m of[0,1]){const W=Math.round(w*d),H=Math.round(h*d);await p.setViewportSize({width:W,height:H});
 const css=m?'*{fill:#000!important;stroke:none}path[fill=none]{fill:none!important;stroke:#000!important}.f{fill:#ff0!important}.s{fill:none!important;stroke:#ff0!important}':`.f{fill:#D9B27A}.s{fill:none;stroke:#D9B27A}`;
 await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=Montagu+Slab:opsz,wght@16..144,500;16..144,700&family=Commissioner:wght@500;700&display=block" rel="stylesheet"><style>*{margin:0}svg{display:block}${css}</style><svg width="${W}" height="${H}" viewBox="0 0 ${w} ${h}">${s}</svg>`,{waitUntil:'networkidle'});await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.waitForTimeout(150);await p.screenshot({path:`${O}/${k}${m?'-m':''}.png`})}}await b.close();
 fs.writeFileSync(O+'/kho.json',JSON.stringify(Object.fromEntries(Object.entries(V).map(([k,v])=>[k,v.slice(0,3)]))))})();
module.exports={hoa,la,o,C};
