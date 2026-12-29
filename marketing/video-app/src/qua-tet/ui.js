// Replay X1 trong Chromium, chỉ chụp lớp UI dùng để duyệt khung.
const {chromium}=require('playwright')
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto')
const {plan,at}=require('./canh.js')
const root=path.resolve(__dirname,'../../../trang-mau/qua-tet')
const cache=path.resolve(process.argv[2])
const full=process.argv[3]==='--phim'
const hash=crypto.createHash('sha256')
for(const f of [__filename,__dirname+'/canh.js',root+'/thu/index.html',root+'/thu/hop.webp',root+'/sau-mon.jpg',
 ...fs.readdirSync(root+'/thu/font').map(f=>root+'/thu/font/'+f)])hash.update(fs.readFileSync(f))
if(full)hash.update(fs.readFileSync(cache+'/tren.png'))
const key=hash.digest('hex'), stamp=cache+'/ui-key'
const shots={249:'name',351:'area',571:'price',672:'photo',938:'pink',982:'color',1035:'result'}
if(full){
 for(const e of plan.events)if(e.target!=='ket')shots[e.frame]='ui'+e.frame
 shots[0]='ui0'
}
fs.mkdirSync(cache,{recursive:true})
if(fs.existsSync(stamp)&&fs.readFileSync(stamp,'utf8')===key&&Object.values(shots).every(k=>fs.existsSync(cache+'/'+k+'.png'))) process.exit(0)
;(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium'})
 try {
 const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,reducedMotion:'reduce'})
 const errors=[], hits=[]
 page.on('pageerror',e=>errors.push(e.message))
 await page.route('**/*',r=>{
   const u=new URL(r.request().url()),p=path.resolve(root,'.'+u.pathname)
   if(full&&u.href==='https://x2.test/tren.png')return r.fulfill({path:cache+'/tren.png'})
   if(u.origin!=='https://x2.test'||r.request().method()!=='GET'||!p.startsWith(root+'/')||!fs.existsSync(p)){
     errors.push(u.pathname);return r.abort()
   }
   return r.fulfill({path:p})
 })
 await page.goto('https://x2.test/thu/index.html')
 // Chỉ bỏ thanh công cụ của chủ tiệm ra khỏi bản xem. Giữ nguyên các trường và nút mẫu.
 await page.addStyleTag({content:'.chot{display:none!important}*{animation:none!important;transition:none!important;caret-color:transparent!important}'})
 await page.evaluate('document.fonts.ready')
 // Tạo ảnh thử dọc tại máy từ hình sáu món của kho. Chừa giấy ở hai đầu cho khung 10:9.
 const portrait=await page.evaluate(async full=>{
   const im=new Image();im.src=full?'/tren.png':'/sau-mon.jpg';await im.decode()
   const c=document.createElement('canvas');c.width=1600;c.height=2000
   const x=c.getContext('2d')
   if(full){
     x.drawImage(im,80,160,1600,1440,0,280,1600,1440)
   }else{
     x.drawImage(im,0,0,1600,1,0,0,1600,410)
     x.drawImage(im,0,410)
     x.drawImage(im,0,1179,1600,1,0,1590,1600,410)
   }
   return c.toDataURL('image/png').split(',')[1]
 },full)
 if(full)await page.screenshot({path:cache+'/ui0.png'})
 const map={b1:'form:visible .nut',b2:'form:visible .nut',b3:'form:visible .nut',b4:'#xem',doi:'label[for=anh-file]',hong:'[value=hong]',vang:'[value=vang]'}
 for(const e of plan.events){
   if(e.target==='ket')continue
   if(e.type==='key'){
     if(await page.evaluate(()=>document.activeElement.id)!==e.target)throw Error('Sai ô '+e.target)
     await page.keyboard.insertText(e.key)
   }else{
     const loc=page.locator(map[e.target]||'#'+e.target),r=await loc.boundingBox()
     const p=at(e.frame)
     const border=await loc.evaluate(el=>[el.clientLeft,el.clientTop])
     // Đối chiếu điểm bấm trước phép chiếu với kích thước DOM.
     const {x,y}=plan.TRO.find(k=>Math.round(k.t*60)===e.frame)
     const inside=x>=r.x&&x<=r.x+r.width&&y>=r.y&&y<=r.y+r.height
     hits.push({target:e.target,frame:e.frame,x,y,r,inside,screen:p.cursor.slice(0,2)})
     if(e.target==='doi'){
       const picker=page.waitForEvent('filechooser',{timeout:8000})
       await loc.click({position:{x:x-r.x-border[0],y:y-r.y-border[1]}})
       await (await picker).setFiles({name:'khay.png',mimeType:'image/png',buffer:Buffer.from(portrait,'base64')})
       await page.waitForFunction(()=>document.querySelector('.nha img').naturalWidth===1200)
       const size=await page.evaluate(()=>document.querySelector('.nha img').naturalHeight)
       if(size!==1080)throw Error('Sai ảnh sau cắt')
     }else await loc.click({position:{x:x-r.x-border[0],y:y-r.y-border[1]}})
   }
   if(shots[e.frame]){
     await page.evaluate(async()=>{await document.fonts.ready;await document.querySelector('.nha img').decode()})
     await page.screenshot({path:cache+'/'+shots[e.frame]+'.png',animations:'disabled',fullPage:full&&e.frame===1035})
     if(full&&e.frame===672)console.log('Khay',await page.locator('.nha img').boundingBox())
   }
 }
 const info=await page.evaluate(()=>({title:$('v-ten').textContent,desc:$('v-loi').textContent,price:[$('v-g1').textContent,$('v-g2').textContent],mau}))
 if(info.title!=='Gánh Chạp'||!info.desc.includes('Quận 7')||info.mau!=='vang'||info.price.join()!=='520.000đ,490.000đ')throw Error(JSON.stringify(info))
 const imageBox=await page.evaluate(()=>{const {x,y,width,height}=document.querySelector(".nha img").getBoundingClientRect();return [x,y,width,height]})
 fs.writeFileSync(cache+"/ui.json",JSON.stringify({hits,errors,info,imageBox},null,2))
 console.log(info,hits.filter(x=>!x.inside),errors)
 if(hits.some(x=>!x.inside)||errors.length)throw Error('Kiểm lại vị trí chuột hoặc trang')
 fs.writeFileSync(stamp,key)
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
