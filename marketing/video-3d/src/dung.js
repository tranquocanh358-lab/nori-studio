// VAR=<dự án> node dung.js <thư mục> --s 0.5,1.2        xem nhanh (8 khung phụ)
// VAR=<dự án> node dung.js <thư mục> <từ> <đến>          dựng đủ 60 khung/giây
// VAR=<dự án> node dung.js <thư mục> --e                xuất sự kiện cho nhạc
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');const [,,dir,a,b]=process.argv;fs.mkdirSync(dir,{recursive:true});
const KI={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.jpg':'image/jpeg','.png':'image/png','.ttf':'font/ttf'};
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(decodeURIComponent(q.url.split('?')[0])));if(!f.startsWith(__dirname)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':KI[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1',async()=>{
 const pv=a=='--s',ev=a=='--e',L=ev?[]:pv?b.split(',').map(Number):[...Array(b-a).keys()].map(i=>i+ +a);let next=0;const t0=Date.now();
 await Promise.all([...Array(+process.env.TAB||(pv?Math.min(3,L.length):ev?1:4)).keys()].map(async w=>{const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await br.newPage({viewport:{width:1080,height:1920}});p.setDefaultTimeout(300000);
  p.on('pageerror',e=>{console.error('ERR',e.message,(e.stack||'').slice(0,600));process.exit(1)});p.on('console',m=>m.type()=='error'&&console.error('C',m.text().slice(0,900)));await p.goto(`http://127.0.0.1:${sv.address().port}/khung.html?da=${process.env.VAR||'tet-lay2'}${process.env.NHO?(process.env.NHO=='2'?'&nho2':'&nho'):''}`);await p.evaluate(()=>window.ready);
  if(ev)fs.writeFileSync(dir+'/su-kien.json',JSON.stringify(await p.evaluate(()=>window.suKien)));
  if(ev&&await p.evaluate(()=>!!window.luoi))fs.writeFileSync(dir+'/luoi.json',JSON.stringify(await p.evaluate(()=>luoi())));
  if(!w)console.log('sẵn sàng',((Date.now()-t0)/1000).toFixed(1)+'s');
  while(next<L.length){const i=next++,f=pv?`${dir}/b${String(i).padStart(3,'0')}.jpg`:`${dir}/${String(L[i]).padStart(5,'0')}.jpg`;if(!pv&&fs.existsSync(f))continue;const d=await p.evaluate(([t,n,s])=>{seek(t,n||(NHO?3:soPhu(t)),s);return document.querySelector('canvas').toDataURL('image/jpeg',.96)},[pv?L[i]:L[i]/60,pv?8:0,L[i]*(pv?60:1)]);const g=await p.evaluate(()=>window.coHai&&coHai()?(veHai(),document.querySelector('canvas').toDataURL('image/jpeg',.96)):0);if(g)fs.writeFileSync(f.replace('.jpg','g.jpg'),Buffer.from(g.slice(23),'base64'));fs.writeFileSync(f+'.tam',Buffer.from(d.slice(23),'base64'));fs.renameSync(f+'.tam',f)}
  await br.close()}));console.log('xong',L.length,((Date.now()-t0)/1000).toFixed(1)+'s');sv.close();process.exit(0)});
