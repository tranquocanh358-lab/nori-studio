// Kiểm một trang mẫu: node kiem.js <thư mục> [thư mục chứa ảnh chụp]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const D=path.resolve(process.argv[2]),O=path.resolve(process.argv[3]||D+'/.kiem');fs.mkdirSync(O,{recursive:true});
const H=fs.readFileSync(D+'/index.html','utf8'),L=[],C=[];
const ma=H.replace(/<(script|style)[\s\S]*?<\/\1>/g,'');
if(!/name="ladipage-rules" content="v2"/.test(H))L.push('thiếu thẻ ladipage-rules');
if(!/name="robots" content="noindex"/.test(H))L.push('thiếu noindex cho trang mẫu');
if(!/trang mẫu/i.test(ma))L.push('không ghi trang mẫu');
// Riêng thư mục ladipage: trang nói về chính hãng nên được nhắc tên trong bài, nhưng hãng cấm đặt vào tên trang
if(path.basename(D)=='ladipage'){if(/<title>[^<]*ladipage/i.test(H))L.push('tên trang có chữ LadiPage')}
else if(/ladipage/i.test(ma.replace(/<meta[^>]*>/g,'')))L.push('có chữ LadiPage trên trang');
if(/<ul/i.test(ma)&&!/list-style:\s*none/.test(H))C.push('ul còn dấu chấm mặc định, LadiPage sẽ làm teo');
if((H.match(/<form/g)||[]).length!==1)C.push('nên có đúng một form');
if(/—/.test(ma))C.push('còn dấu gạch dài trong chữ');
(async()=>{const b=await chromium.launch();
await Promise.all([['pc',1280,800],['bang',820,1180],['dt',390,844],['nho',360,740]].map(async([n,w,h])=>{
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:n=='dt'?2:1});
 p.on('requestfailed',r=>L.push(n+': tải hỏng '+r.url().slice(0,90)));p.on('pageerror',e=>L.push(n+': lỗi JS '+e.message.slice(0,90)));
 await p.goto('file://'+D+'/index.html',{waitUntil:'networkidle',timeout:30000});await p.evaluate(()=>document.fonts.ready);
 const r=await p.evaluate(([w,h,n])=>{const L=[],C=[],hien=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!='hidden'&&+s.opacity>0};
  if(document.documentElement.scrollWidth>w)L.push('tràn ngang '+document.documentElement.scrollWidth);
  for(const i of document.images){if(!i.naturalWidth)L.push('ảnh hỏng '+i.getAttribute('src'));if(!i.alt)L.push('ảnh thiếu mô tả '+i.getAttribute('src'));const r=i.getBoundingClientRect();if(r.width&&i.naturalWidth&&i.naturalWidth<r.width*1.4&&!/svg/.test(i.src))C.push('ảnh sẽ mờ trên iPhone '+i.getAttribute('src')+' '+i.naturalWidth+'/'+Math.round(r.width))}
  const lum=c=>{const m=c.match(/[\d.]+/g).map(Number),f=x=>(x/=255)<=.03928?x/12.92:((x+.055)/1.055)**2.4;return[.2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2]),m[3]??1]};
  const nen=e=>{for(;e;e=e.parentElement){const s=getComputedStyle(e);if(s.backgroundImage!='none')return null;if(lum(s.backgroundColor)[1]>.95)return s.backgroundColor}return'rgb(255,255,255)'};
  const tw=document.createTreeWalker(document.body,4);let nho=0;const mo=new Set;while(tw.nextNode()){const t=tw.currentNode,e=t.parentElement;if(!t.data.trim()||!hien(e))continue;const s=getComputedStyle(e),z=parseFloat(s.fontSize);if(z<15)nho++;const bg=nen(e);if(bg){const a=lum(s.color)[0],c=lum(bg)[0],k=(Math.max(a,c)+.05)/(Math.min(a,c)+.05);if(k<(z>=24||(z>=18.6&&+s.fontWeight>=700)?3:4.5))mo.add(k.toFixed(1)+' "'+t.data.trim().slice(0,30)+'"')}}
  if(nho)C.push(nho+' đoạn chữ dưới 15px');mo.forEach(x=>L.push('chữ khó đọc, tương phản '+x));
  if(n=='dt'){for(const e of document.querySelectorAll('a,button,input,select,summary'))if(hien(e)&&e.getBoundingClientRect().height<40&&getComputedStyle(e).display!='inline')L.push('chỗ bấm thấp hơn 40px: '+(e.textContent||e.name).trim().slice(0,30));
   const nut=[...document.querySelectorAll('a,button')].filter(hien).map(e=>e.getBoundingClientRect());if(!nut.some(r=>r.top>=0&&r.bottom<=h))L.push('màn đầu điện thoại không thấy trọn một nút');
   const a=[...document.querySelectorAll('a[href^="#"]')].filter(e=>e.hash.length<2||!document.getElementById(e.hash.slice(1)));if(a.length)L.push('nút trỏ vào chỗ không có: '+a.map(e=>e.hash))
   const o=document.querySelectorAll('form input,form select,form textarea').length;if(o>4)C.push('form '+o+' ô, nên tối đa 4')}
  return{L,C,cao:document.documentElement.scrollHeight}},[w,h,n]);
 r.L.forEach(x=>L.push(n+': '+x));r.C.forEach(x=>C.push(n+': '+x));
 await p.screenshot({path:O+'/'+n+'.png',fullPage:true});if(n=='dt')await p.screenshot({path:O+'/dt-dau.png'});
 console.log(n,'cao',r.cao);}));await b.close();
C.length&&console.log('NHẮC:\n- '+[...new Set(C)].join('\n- '));console.log(L.length?'CHƯA ĐẠT:\n- '+[...new Set(L)].join('\n- '):'ĐẠT','\nẢnh chụp:',O);process.exit(L.length?1:0)})();
