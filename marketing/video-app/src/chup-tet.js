// Chụp trang mẫu homestay thành từng khung: node chup-tet.js
const {chromium}=require('playwright'),fs=require('fs');const O=__dirname+'/anh/tet/';fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:790},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/../../../tet/mau-homestay/index.html',{waitUntil:'networkidle'});await p.addStyleTag({content:'.note{display:none}'});
const s=n=>p.screenshot({path:O+n+'.jpg',type:'jpeg',quality:93});
for(const i of [0,1,2,3,4,5]){await p.evaluate(i=>{day=i;$('pages').replaceChildren(page(i))},i);await p.locator('.pg').screenshot({path:O+(['to27','to28','to29','m1','m2','m3'][i])+'.png'})}
await p.evaluate(()=>{day=1;$('pages').replaceChildren(page(1));fix();draw()});
for(let n=0;n<4;n++){await p.evaluate(()=>{$('next').click();window.A=document.getAnimations();A.forEach(a=>a.pause())});for(let i=0;i<16;i++){await p.evaluate(i=>A.forEach(a=>a.currentTime=Math.min(519,i*1000/30)),i);await s(`xe${n}_${String(i).padStart(2,'0')}`)}await p.evaluate(()=>A.forEach(a=>a.finish()));await p.waitForTimeout(60);await s('dung'+n)}
const y=await p.evaluate(()=>$('t').getBoundingClientRect().top+scrollY-24);for(let i=0;i<=14;i++){const k=i/14,e=k<.5?4*k**3:1-Math.pow(-2*k+2,3)/2;await p.evaluate(v=>scrollTo(0,v),y*e);await s('cuon'+i)}
console.log('nút +',await p.locator('#plus').boundingBox(),'giữ',await p.locator('#hold').boundingBox());await p.click('#plus');await s('dem2');await p.click('#hold');await s('tin');await p.click('#close');await p.evaluate(()=>scrollTo(0,0));await s('mo');
await p.setViewportSize({width:390,height:790});console.log('xé',await p.locator('#next').boundingBox());await b.close()})()
