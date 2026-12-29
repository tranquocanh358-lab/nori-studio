// Chỉ xuất 6 ảnh. Không có vòng lặp dựng phim.
const fs=require('node:fs'),path=require('node:path')
const {chromium}=require('playwright'),{plan,at}=require('./canh')
const cache=path.resolve(process.argv[2]),out=path.resolve(process.argv[3])
const shop=path.resolve(__dirname,'../../../trang-mau/qua-tet')
const files={'/':__dirname+'/san.html','/trang-tri.js':__dirname+'/trang-tri.js','/hop-mo.jpg':shop+'/hop-mo.jpg'}
for(const f of fs.readdirSync(shop+'/thu/font'))files['/font/'+f]=shop+'/thu/font/'+f
for(const f of ['khay','area','photo','result'])files['/cache/'+f+'.png']=cache+'/'+f+'.png'
;(async()=>{
 fs.mkdirSync(out,{recursive:true})
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium'})
 try{
 const rects=[]
 for(const [n,frame] of plan.picks.entries()){
   const i=n+1
   if(process.argv[4]&&!process.argv[4].includes(String(i))) continue
   const p=await browser.newPage({viewport:{width:1080,height:1920}})
   const errors=[]
   p.on('pageerror',e=>errors.push(e.message))
   await p.route('**/*',r=>{
     const url=new URL(r.request().url())
     const f=files[url.pathname]
     if(url.hostname!=='phim.test'||!f||!fs.existsSync(f)){errors.push(url.pathname);return r.abort()}
     return r.fulfill({path:f})
   })
   await p.goto('https://phim.test/')
   const boxes=await p.evaluate(state=>view(state),{i,...at(frame)})
   const id='0'+i+'-'+String(frame).padStart(4,'0')
   rects.push({id,boxes})
   await p.screenshot({path:out+'/'+id+'.png'})
   console.log(id,boxes)
   if(errors.length)throw Error(errors)
   await p.close()
 }
 fs.writeFileSync(cache+'/boxes.json',JSON.stringify(rects,null,2))
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
