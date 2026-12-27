const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1500}});await p.goto('file://'+__dirname+'/kenh.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const i of['avatar','bia-facebook','bia-youtube'])await p.locator('#'+i).screenshot({path:__dirname+'/'+i+'.png'});await b.close()})()
