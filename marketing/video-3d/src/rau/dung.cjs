const fs=require('fs'),{chromium}=require('playwright-core'),path=require('path');
(async()=>{
const [dir,w,frames,step='1']=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});
const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--use-gl=angle','--use-angle=gl-egl','--disable-vulkan','--enable-webgl','--ozone-platform=headless','--ignore-gpu-blocklist','--disable-dev-shm-usage']})
try{
const pg=await browser.newPage();pg.on('pageerror',e=>console.log('err',e.stack));pg.on('console',m=>{if(!m.text().includes('nhung'))console.log(m.text().slice(0,900))});
await pg.evaluate(x=>window.W=x,+w);await pg.addScriptTag({path:'/tmp/rau.js'})
const s=Date.now();let n=0
const L=frames.includes(':')?Array.from({length:(+frames.split(':')[1]-frames.split(':')[0])/step},(_,i)=>+frames.split(':')[0]+i*step):frames.split(',').map(Number);
for(const i of L){
 const name=dir+'/'+String(i).padStart(4,'0')+'.jpg';if(fs.existsSync(name))continue
 const d=await pg.evaluate(i=>window.ready.then(()=>window.seek(i/60)),i);fs.writeFileSync(name,Buffer.from(d.split(',')[1],'base64'));n++
 if(n<6||n%15===0||i==L.at(-1))console.log(i,n,((Date.now()-s)/1000).toFixed(2))
}
}finally{await browser.close()}
})()
