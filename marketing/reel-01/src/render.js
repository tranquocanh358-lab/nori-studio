// node render.js <thư mục frame> [t1,t2,...]  — không có danh sách t thì render hết 30fps
const {chromium}=require('playwright'),fs=require('fs');const [,,dir,list]=process.argv;fs.mkdirSync(dir,{recursive:true});
const FPS=30,N=Math.round(22.5*FPS),fr=list?list.split(',').map(Number):[...Array(N).keys()].map(i=>i/FPS);let next=0;
(async()=>{await Promise.all([0,1,2,3].map(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
  await p.goto('file://'+__dirname+'/stage.html');await p.evaluate(()=>window.ready);
  while(next<fr.length){const i=next++;await p.evaluate(t=>seek(t),fr[i]);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}
  await b.close()}))})();
