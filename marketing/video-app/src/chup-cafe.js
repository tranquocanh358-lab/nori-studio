const {chromium}=require('playwright'),fs=require('fs');const O=__dirname+'/anh/cafe/';fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:790},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/../../../demo/cafe/index.html',{waitUntil:'networkidle'});
const s=n=>p.screenshot({path:O+n+'.jpg',type:'jpeg',quality:93}),box=async(n,q)=>{const r=await p.locator(q).first().boundingBox();console.log(n,Math.round(r.x+r.width/2),Math.round(r.y+r.height/2))};
for(let i=0;i<5;i++)await p.locator('.item').nth(i).screenshot({path:O+'mon'+i+'.png'});
await s('a0');for(const[i,n]of[[1,4],[2,5],[3,3]]){await box('thêm'+i,`[data-add="${n}"]`);await p.click(`[data-add="${n}"]`);await p.waitForTimeout(400);await s('a'+i)}
await box('giỏ','#cartbar');await p.evaluate(()=>{document.getElementById('cartbar').click();document.body.offsetHeight;window.A=document.getAnimations();A.forEach(a=>a.pause())});
for(let i=0;i<=8;i++){await p.evaluate(i=>A.forEach(a=>a.currentTime=Math.min(i*1000/30,a.effect.getComputedTiming().endTime-1)),i);await s('mo'+i)}
await p.evaluate(()=>A.forEach(a=>a.finish()));await box('tăng','[data-inc]');await p.click('[data-inc]');await p.waitForTimeout(300);await s('tang');await box('đặt','#confirm');await p.click('#confirm');await p.waitForTimeout(400);await s('xong');await b.close()})()
