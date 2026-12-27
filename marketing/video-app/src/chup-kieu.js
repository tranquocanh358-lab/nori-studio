// Vẽ mặt biểu cảm, bong bóng chat, cánh hoa cho hai kiểu video Tết
const {chromium}=require('playwright');const O=__dirname+'/anh/tet/';
const mat=(nen,m)=>`<body style="margin:0;background:${nen}"><svg width="390" height="790" viewBox="0 0 390 790" fill="none" stroke="#17131f" stroke-width="16" stroke-linecap="round" stroke-linejoin="round">${m}</svg>`;
const giot='<path d="M338 210c-16 26-24 40-24 54a24 24 0 0048 0c0-14-8-28-24-54z" fill="#5cc8ff" stroke-width="8"/>';
const M={hoang0:mat('#ffd53d',`<circle cx="120" cy="300" r="56" fill="#fff"/><circle cx="270" cy="300" r="56" fill="#fff"/><circle cx="112" cy="296" r="9" fill="#17131f"/><circle cx="262" cy="296" r="9" fill="#17131f"/><path d="M110 500q21-34 42 0t42 0 42 0 42 0"/><path d="M62 210l70-26M328 210l-70-26"/>${giot}`),
hoang1:mat('#ffd53d',`<circle cx="120" cy="300" r="62" fill="#fff"/><circle cx="270" cy="300" r="62" fill="#fff"/><circle cx="130" cy="308" r="8" fill="#17131f"/><circle cx="280" cy="308" r="8" fill="#17131f"/><ellipse cx="195" cy="500" rx="54" ry="70" fill="#17131f"/><path d="M58 196l74-20M332 196l-74-20"/>${giot.replace('<path','<path transform="translate(0 46)"')}`),
xiu:mat('#b9c4cf',`<path d="M78 256l84 84M162 256l-84 84M228 256l84 84M312 256l-84 84"/><path d="M130 500q65-46 130 0"/><path d="M206 484v64a27 27 0 0054 0v-58" fill="#ff7a9c"/>`),
nhai0:mat('#ffd53d',`<path d="M110 372q85 70 170-14"/><ellipse cx="300" cy="322" rx="34" ry="26" fill="#ff9d5c" stroke-width="0"/>`),
nhai1:mat('#ffd53d',`<path d="M120 392q70 34 150-6"/><ellipse cx="292" cy="332" rx="44" ry="36" fill="#ff9d5c" stroke-width="0"/>`)};
const chat=['còn phòng ko ạ','còn phòng hong','alo alo','mùng 3 còn hong','shop ơi','???','rep em đi','bớt xíu nha','giá sao á','có đậu xe hơi hong','còn phòng k ??'];
const hoa=['#f6b9c4','#f9d3d6','#f0a3b2'];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:790},deviceScaleFactor:2});
for(const n in M){await p.setContent(M[n]);await p.screenshot({path:O+n+'.jpg',type:'jpeg',quality:94})}
await p.goto('about:blank');await p.setContent('<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600&display=block"><body style="margin:20px;background:transparent">',{waitUntil:'networkidle'});
for(let i=0;i<chat.length;i++){await p.evaluate(([t,i])=>{document.body.innerHTML=`<div id=x style="display:inline-block;padding:2px"><div style="font:600 34px 'Bricolage Grotesque';white-space:nowrap;padding:14px 24px 17px;border-radius:30px;border-bottom-${i%2?'right':'left'}-radius:6px;background:${['#fff','#3f5bff','#fff','#c9ff45'][i%4]};color:${i%4==1?'#fff':'#17131f'}">${t}</div></div>`},[chat[i],i]);await p.evaluate(()=>document.fonts.ready);await p.locator('#x').screenshot({path:O+'chat'+i+'.png',omitBackground:true})}
for(let i=0;i<3;i++){await p.evaluate(c=>{document.body.innerHTML=`<svg id=x width="200" height="220" viewBox="0 0 200 220"><defs><radialGradient id=g cx=".5" cy="1" r="1"><stop offset="0" stop-color="#d9607c"/><stop offset=".6" stop-color="${c}"/><stop offset="1" stop-color="#fff0ee"/></radialGradient></defs><path d="M100 214C30 160 6 96 34 40 52 6 84 8 100 32c16-24 48-26 66 8 28 56 4 120-66 174z" fill="url(#g)"/></svg>`},hoa[i]);await p.locator('#x').screenshot({path:O+'canh'+i+'.png',omitBackground:true})}
await b.close()})()
