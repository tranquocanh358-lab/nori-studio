// Thử điều hướng thật của trình duyệt, thay toàn bộ phản hồi bằng dữ liệu tại máy.
const {webkit,chromium}=require('playwright')
const assert=require('node:assert/strict')
const fs=require('node:fs'),path=require('node:path'),os=require('node:os')
const {execFileSync}=require('node:child_process')
const root=fs.mkdtempSync(path.join(os.tmpdir(),'x3-mo-'))
async function check(engine){
 const browser=await engine.launch(engine===chromium?{executablePath:process.env.CHROMIUM||'/usr/bin/chromium'}:{executablePath:webkit.executablePath()})
 try{
  for(const [channel,id,host] of [['messenger','Trang.Mau.X3','m.me'],['zalo-oa','3'.repeat(18),'zalo.me']]){
   const txt=path.join(root,'tin.txt')
   fs.writeFileSync(txt,'Tên: Tiệm <b> & Ví Dụ\nKhu: '+ 'M'.repeat(16)+'\nCăn hộ từ: 900.000đ')
   execFileSync('python3',[path.join(__dirname,'dung.py'),txt,root,'--'+channel,id],{env:{...process.env,X3_NO_SHOT:'1'}})
   const context=await browser.newContext({offline:engine===chromium,serviceWorkers:'block',viewport:{width:320,height:720}})
   const visits=[]
   await context.route('**/*',route=>{
    const req=route.request(),u=new URL(req.url())
    if(u.origin==='https://x3.test')return route.fulfill({path:path.join(root,u.pathname)})
    visits.push([req.method(),req.url()])
    return route.fulfill({contentType:'text/html',body:'<title>offline</title>'})
   })
   const p=await context.newPage()
   p.setDefaultTimeout(4000)
   await p.goto('https://x3.test/index.html')
   await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async s=>{window.copied=s}}}))
   await p.fill('#ten','Bạn Mẫu')
   await p.selectOption('#nha',{label:'Căn hộ'})
   await p.click('form button')
   const expected=['GET','https://'+host+'/'+id]
   for(let i=0;i<30&&!visits.length;i++)await p.waitForTimeout(50)
   assert.deepEqual(visits,[expected])
   const msg=await p.evaluate(()=>window.copied)
   assert.ok(msg.includes('<b> &')&&msg.includes('900.000đ')&&msg.includes('M'.repeat(16)))
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),320)
   await p.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:undefined}))
   await p.selectOption('#nha',{label:'Nhà khác'})
   await p.click('form button')
   assert.ok(!(await p.inputValue('#tin')).includes('900.000'))
   assert.equal(visits.length,1)
   await p.click('#mo')
   for(let i=0;i<30&&visits.length<2;i++)await p.waitForTimeout(50)
   assert.deepEqual(visits,[expected,expected])
   console.log(engine.name(),channel,'OK, mở và thử lại tại máy')
   await context.close()
  }
 }finally{await browser.close()}
}
;(async()=>{try{await check(chromium);await check(webkit)}finally{fs.rmSync(root,{recursive:true,force:true})}})().catch(e=>{console.error(e);process.exitCode=1})
