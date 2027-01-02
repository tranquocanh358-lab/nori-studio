// [TRANG=su-that] node dung.js <thư mục hình: 1-001.jpg ... hoặc 00000.jpg ...> <thư mục ra> [--s 0.5,2.1]   (bị cắt ngang thì chạy lại, chỉ dựng khung thiếu)   TRANG: tên file .html trong thư mục này, mặc định clip
// Clip "Nhắn tên nào, màn hình lên tên đó": 16 giây, 60 hình mỗi giây, 1080x1920. Ba phim LED lấy từ ghep-genz.py.
const{chromium}=require('playwright'),fs=require('fs'),[,,V,O,f,s]=process.argv;
const TR=process.env.TRANG||'clip',KH={clip:960,'su-that':960,'ao-me-mua':1740}[TR];
(async()=>{fs.mkdirSync(O,{recursive:true});const xem=f=='--s',A=xem?s.split(',').map(x=>Math.round(x*60)):[...Array(KH).keys()],N=xem?1:4,b=await chromium.launch({args:['--allow-file-access-from-files']}),T='file://'+fs.realpathSync(V)+'/';
 await Promise.all([...Array(N).keys()].map(async w=>{const B=A.slice(Math.floor(w*A.length/N),Math.floor((w+1)*A.length/N)),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
  await p.goto('file://'+__dirname+'/'+TR+'.html');const LO=120;for(let o=0;o<B.length;o+=LO){const L=B.slice(o,o+LO);if(!xem&&L.every(n=>fs.existsSync(`${O}/${String(n).padStart(4,'0')}.jpg`)))continue;await p.evaluate(async([t,a])=>{window.THU=t;await nap(a);ve(a[0]/60)},[T,L]);await p.waitForTimeout(300);
  for(const n of L){const g=`${O}/${String(n).padStart(4,'0')}.jpg`;if(!xem&&fs.existsSync(g))continue;await p.evaluate(n=>ve(n/60),n);fs.writeFileSync(g+'.tam',await p.screenshot({type:'jpeg',quality:96}));fs.renameSync(g+'.tam',g)}}}));await b.close()})();
