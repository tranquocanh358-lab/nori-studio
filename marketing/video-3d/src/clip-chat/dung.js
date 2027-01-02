// node dung.js <thư mục hình LED: 1-001.jpg ...> <thư mục ra> [--s 0.5,2.1]
// Clip "Nhắn tên nào, màn hình lên tên đó": 16 giây, 60 hình mỗi giây, 1080x1920. Ba phim LED lấy từ ghep-genz.py.
const{chromium}=require('playwright'),fs=require('fs'),[,,V,O,f,s]=process.argv;
(async()=>{fs.mkdirSync(O,{recursive:true});const xem=f=='--s',A=xem?s.split(',').map(x=>Math.round(x*60)):[...Array(960).keys()],N=xem?1:4,b=await chromium.launch({args:['--allow-file-access-from-files']}),T='file://'+fs.realpathSync(V)+'/';
 await Promise.all([...Array(N).keys()].map(async w=>{const B=A.slice(Math.floor(w*A.length/N),Math.floor((w+1)*A.length/N)),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
  await p.goto('file://'+__dirname+'/clip.html');await p.evaluate(async([t,a])=>{window.THU=t;await nap(a);ve(a[0]/60)},[T,B]);await p.waitForTimeout(300);
  for(const n of B){await p.evaluate(n=>ve(n/60),n);await p.screenshot({path:`${O}/${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:96})}}));await b.close()})();
