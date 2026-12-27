// node render.js <thư mục ra> [--beats 1,2.5,...]   xem nhanh từng nhịp (ảnh rõ, không nhòe)
// node render.js <thư mục ra> [từ khung] [đến khung]  render có nhòe chuyển động (gộp nhiều khung phụ)
const {chromium}=require('playwright'),fs=require('fs');const [,,dir,a,b]=process.argv;fs.mkdirSync(dir,{recursive:true});
const FPS=30,BEAT=60/129.95,SHUTTER=.55,pv=a=='--beats';
const list=pv?b.split(',').map(Number):[...Array((b||0)-(a||0)).keys()].map(i=>i+ +a);let next=0;
(async()=>{await Promise.all([0,1,2,3].map(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']}),p=await br.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});await p.goto('file://'+__dirname+'/stage.html#'+(process.env.VAR||'cafe'));await p.evaluate(()=>window.ready);
  while(next<list.length){const i=next++;if(pv){await p.evaluate(t=>seek(t),list[i]*BEAT);await p.screenshot({path:`${dir}/b${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88});continue}
    const f=list[i],t=f/FPS,n=await p.evaluate(t=>sub(t),t);
    for(let k=0;k<n;k++){await p.evaluate(t=>seek(t),t+k/n*SHUTTER/FPS);await p.screenshot({path:`${dir}/${String(f).padStart(4,'0')}_${String(k).padStart(2,'0')}.jpg`,type:'jpeg',quality:93})}}
  await br.close()}))})();
