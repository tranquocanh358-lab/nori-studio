// node kiem-gia.js   ba lỗi Raphael bắt ngày 29/12: đọc giá, máy không cho chép, nút mẫu bấm không ra gì
const{chromium}=require('playwright'),http=require('http'),fs=require('fs');let L=0;const sai=(d,m)=>{if(d){L++;console.log('SAI',m)}};
(async()=>{const V=http.createServer((q,r)=>{let f=__dirname+q.url.split('?')[0];if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',{html:'text/html',webp:'image/webp'}[f.split('.').pop()]||'text/plain');r.end(fs.readFileSync(f))}).listen(0,"127.0.0.1"),b=await chromium.launch();
const mo=async()=>{const p=await b.newPage({viewport:{width:390,height:664}});p.on('pageerror',e=>sai(1,'lỗi trang '+e.message));await p.route('https://m.me/**',r=>r.fulfill({body:'chat'}));await p.goto('http://127.0.0.1:'+V.address().port+'/');return p};
let p=await mo();const nut=()=>p.locator('form:not([hidden]) .nuts .nut').click();
const CA=[['1200000',1200000],['1.200.000',1200000],['1,200,000',1200000],['1,2 triệu',1200000],['1.5tr',1500000],['1tr2',1200000],['1tr250',1250000],['900k',900000],['900 nghìn',900000],['1200000đ',1200000],['',0],['-1200000',NaN],['1,2',NaN],['12 triệu mấy',NaN],['abc',NaN],['1.2.3',NaN]];
CA.push(['900000 đồng',900000],['900 nghìn đồng',900000],['1,2 triệu VNĐ',1200000],['9đ00k',NaN],
 ['1đ2tr',NaN],['900000 VND',900000],['đồng',NaN],['900000đđ',NaN],['1VND2tr',NaN]);
for(const[v,k]of CA){const n=await p.evaluate(v=>doc(v),v);sai(!Object.is(n,k),`đọc "${v}" ra ${n}, đúng là ${k}`)}
console.log(CA.length+' ca đọc giá, '+L+' lỗi');
await p.fill('#ten','Nhà Thơm Cô Hạnh');await nut();await p.fill('#khu','Quận 7');await nut();
for(const v of['-1200000','1,2','12','abc','100000000','9đ00k','1đ2tr','đồng']){await p.fill('#g1',v);await nut();sai(!await p.locator('#g1').isVisible(),`giá "${v}" mà vẫn qua bước`);sai(!(await p.textContent('#loigia')),`giá "${v}" không nhắc gì`)}
await p.fill('#g1','900 nghìn đồng');await p.click('#g2');
sai(await p.inputValue('#g1')!=='900.000','không chuẩn hóa giá đồng');
await p.click('form:not([hidden]) .lui');sai(await p.inputValue('#khu')!=='Quận 7','mất khu khi quay lại');await nut();
sai(await p.inputValue('#g1')!=='900.000','mất giá khi quay lại');
await p.press('#g1','Control+a');await p.press('#g1','Backspace');
sai(await p.inputValue('#g1')!==''||/900/.test(await p.evaluate(()=>tin())),'còn giá đã xóa');
await p.fill('#g1','1,2 triệu');await p.fill('#g2','2tr4');await nut();sai(await p.locator('#g1').isVisible(),'"1,2 triệu" không qua được');
{const q=await mo(),n=()=>q.locator('form:not([hidden]) .nuts .nut').click();await q.fill('#ten','A');await n();await q.fill('#khu','B');await n();await q.fill('#g1','1100000');await q.click('#g2');await q.keyboard.type('230000');sai(/230/.test(await q.evaluate(()=>document.querySelector('.bien').textContent)),'đang gõ dở giá hai mà biển đã đổi');await q.close()}
await p.click('.mau button[value=troi]');await nut();await p.waitForTimeout(1300);sai(!/1\.200\.000đ/.test(await p.textContent('#v-loi')),'giá trên trang sai: '+await p.textContent('#v-loi'));
await p.locator('.dau .dat').click();sai(!/bản thật mới chạy/.test(await p.textContent('#bao')),'nút mẫu bấm không nói gì');
await p.evaluate(()=>{Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()}});document.execCommand=()=>false});await p.click('#nhan');await p.waitForTimeout(1700);
sai(!p.url().includes('127.0.0.1'),'chép thất bại mà vẫn tự chuyển trang');const t=await p.inputValue('#tin').catch(()=>'');for(const x of['Nhà Thơm Cô Hạnh','Quận 7','1.200.000đ','2.400.000đ','Trời'])sai(!t.includes(x),'nội dung thiếu '+x);sai(!await p.locator('#tin').isVisible(),'không hiện nội dung để chép tay');await p.screenshot({path:(process.argv[2]||require('os').tmpdir())+'/chep-tay.png'});
await p.click('#sua');sai(await p.locator('#tin').isVisible(),'sửa lại mà nội dung cũ còn');
await b.close();V.close();process.exitCode=L?1:0;console.log(L+' lỗi giá và chép')})()
