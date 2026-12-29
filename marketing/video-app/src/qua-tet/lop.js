// Chụp một lần các lớp chữ, hoa và hộp theo sân khấu của bộ sáu khung.
const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright')
const D=path.resolve(process.argv[2]),root=path.resolve(__dirname,'../../../trang-mau/qua-tet')
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium'})
 try{
 const p=await b.newPage({viewport:{width:1080,height:1920}})
 const sources={'/':__dirname+'/san.html','/trang-tri.js':__dirname+'/trang-tri.js','/hop-mo.jpg':root+'/hop-mo.jpg'}
 for(const f of fs.readdirSync(root+'/thu/font'))sources['/font/'+f]=root+'/thu/font/'+f
 await p.route('**/*',r=>{
   const f=sources[new URL(r.request().url()).pathname]
   return f?r.fulfill({path:f}):r.abort()
 })
 await p.goto('https://x2.test/')
 await p.addStyleTag({content:`
 body{background:transparent}
 #screen> *{display:none!important}#screen>.active{display:block!important}
 #headline{top:228px;left:80px}
 #headline .meta{font:700 56px/1.3 Be;letter-spacing:-2px}
 #headline h1{margin-top:34px;font-size:85px}
 #headline .ask{font-size:119px}
 #headline .minh{position:absolute;left:3px;top:-57px;font:700 34px Phudu;letter-spacing:2px;color:#fff7e2}
 #offer .fee{font:600 46px/1.32 Be;letter-spacing:-1px;margin-top:36px}
 #macro{background:linear-gradient(180deg,#330017e0,#3c011598 19%,transparent 39%)}
 #macro .text{top:202px}#macro b{font-size:85px}
 #plate{transform:scale(3);height:48px;background:none;box-shadow:none;border-radius:0}
 #plate:after{display:none}
 #plate header{background:#41091e;color:#fff4d3}
 [data-i="5"] #plate{height:48px}
 #cursor{left:20px;top:20px}
 `})
 await p.evaluate(async()=>{
  el('headline').querySelector('.meta').innerText='Dựng trang cho tiệm quà Tết'
  el('headline').insertAdjacentHTML('beforeend','<div class="minh">QUẢNG CÁO　/　ẢNH MINH HỌA</div>')
  el('screen').querySelectorAll('[hidden]').forEach(e=>e.removeAttribute('hidden'))
  await Promise.all([...document.fonts].map(f=>f.load()))
  await el('pack').querySelector('img').decode()
  paint(1,0)
 })
 const snap=async(name,ids,i=1,clip)=>{
  const boxes=await p.evaluate(({ids,i})=>{
   el('screen').dataset.i=i
   ;[...el('screen').children].forEach(e=>e.classList.toggle('active',ids.includes(e.id)))
   if(ids.includes('pack'))el('pack').setAttribute('class','active '+(i===1?'open':'tray'))
   el('plate').querySelector('header').textContent=i===5?'Màu vàng　/　Dữ liệu ví dụ':'Tên, khu vực và giá là ví dụ'
   return [...document.querySelectorAll('#headline>*,#offer>*,#macro .text')].filter(e=>e.offsetWidth).map(e=>{
    const {x,y,width,height}=e.getBoundingClientRect()
    return [e.className,x,y,width,height]})
  },{ids,i})
  if(boxes.length)console.log(name,boxes)
  await p.screenshot({path:D+'/'+name+'.png',omitBackground:true,clip})
 }
 if(!process.argv.includes('--header')){for(const i of [1,2,3,5,6])await snap('bg'+i,['art','deco','grain'],i)
 for(const i of [1,6])await snap('box'+i,['pack'],i)
 for(const id of ['headline','offer','macro','result'])await snap(id,[id])
 await snap('cursor',['cursor'],1,{x:0,y:0,width:130,height:145})
 }
 await p.addStyleTag({content:'#screen{width:1170px}'})
 await p.setViewportSize({width:1170,height:156})
 for(const i of [2,5])await snap('head'+i,['plate'],i,{x:0,y:0,width:1170,height:144})
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
