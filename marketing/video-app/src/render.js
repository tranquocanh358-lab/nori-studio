// VAR=<dự án> node render.js <thư mục> --s 0.5,1.2   xem nhanh từng giây
// VAR=<dự án> node render.js <thư mục> <từ khung> <đến khung>   render đủ, có nhòe chuyển động
const {chromium}=require('playwright'),fs=require('fs');const [,,dir,a,b]=process.argv;fs.mkdirSync(dir,{recursive:true});
const F=+(process.env.FPS||30),pv=a=='--s',L=pv?b.split(',').map(Number):[...Array(b-a).keys()].map(i=>i+ +a);let next=0;
(async()=>{await Promise.all([0,1,2,3].map(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await br.newPage({viewport:{width:1080,height:1920}});p.setDefaultTimeout(120000);
 p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});await p.goto('file://'+__dirname+'/stage.html#'+process.env.VAR);await p.evaluate(()=>window.ready);
 while(next<L.length){const i=next++;if(pv){await p.evaluate(t=>seek(t),L[i]);await p.screenshot({path:`${dir}/b${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88});continue}
  const t=L[i]/F,n=await p.evaluate(t=>nhanh(t),t);for(let k=0;k<n;k++){await p.evaluate(t=>seek(t),t+k/n*.5/F);await p.screenshot({path:`${dir}/${String(L[i]).padStart(4,'0')}_${String(k).padStart(2,'0')}.jpg`,type:'jpeg',quality:93})}}
 await br.close()}))})();
