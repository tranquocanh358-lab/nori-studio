// node kiem-x3.js   (Playwright + Chromium, toàn bộ dữ liệu thử là giả)
const fs = require('node:fs'), path = require('node:path'), os = require('node:os');
const {spawnSync, execFileSync} = require('node:child_process');
const assert = require('node:assert/strict');
const {chromium} = require('playwright');

process.chdir(__dirname);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'x3-'));
const sample = require('./khach-mau.json');
sample.loi = 'Căn hộ từ 900.000đ, nhà 2 tầng từ 1.700.000đ. Hỏi tiệm để chốt giờ và giá.';
sample.cac_buoc = ['Bạn gửi video nhà qua tin nhắn.', 'Tiệm báo giá và xác nhận giờ dọn.'];
const pageID = '1'.repeat(14), oa = '2'.repeat(20), user = 'Tiem.ViDu';
const phone = '09' + '0'.repeat(8);
let passed = 0;
function build(name, data, args = [], invalid = false, old = false) {
  const txt = typeof data === 'string';
  const input = path.join(tmp, name + (txt ? '.txt' : '.json'));
  fs.writeFileSync(input, txt ? data : JSON.stringify(data));
  const out = path.join(tmp, name);
  let script = 'dung.py';
  if (old) {
    // Bản cũ tự gọi node để chụp. Ngăn trình duyệt ngoài luồng kiểm tra.
    const base = path.join(tmp, 'moc/marketing/trang-mau/don-nha');
    fs.mkdirSync(path.join(base,'ban-nhap'), {recursive:true});
    script = path.join(base,'ban-nhap/dung.py');
    fs.writeFileSync(script, execFileSync('git',['show','7012763:marketing/trang-mau/don-nha/ban-nhap/dung.py']));
    for (const item of ['index.html','bep-sau.jpg','nha-tam.jpg','../ladipage'])
      fs.symlinkSync(path.resolve('..',item), path.join(base,item));
    fs.writeFileSync(path.join(tmp, 'node'), '#!/bin/sh\nexit 1\n', {mode:0o700});
  }
  const r = spawnSync('python3',[script,input,out,...args], {
    env:{...process.env, X3_NO_SHOT:'1', PATH:tmp+':'+process.env.PATH}, encoding:'utf8'
  });
  const file = path.join(out,'index.html');
  if (invalid) {
    assert.ok(r.status > 0 && !fs.existsSync(file) && !r.stderr.includes('Traceback'), name+r.stderr);
    passed++;
  } else {
    assert.equal(r.status,0,name+' '+r.stderr);
    assert.ok(fs.existsSync(file));
    return "https://x3.test/"+name+"/index.html";
  }
}
async function test(browser) {
  for (const [i, args] of [
    ['--messenger',phone], ['--zalo-oa',phone], ['--messenger','https://m.me/'+user],
    ['--zalo-oa','https://zalo.me/'+oa], ['--messenger','abcd'], ['--messenger','x_y12'],
    ['--messenger','1'.repeat(13)], ['--messenger','1'.repeat(21)],
    ['--zalo-oa','2'.repeat(14)], ['--zalo-oa','2'.repeat(21)],
    ['--messenger',user,'--zalo-oa',oa]
  ].entries()) build('sai-'+i,sample,args,true);
  build('thieu-ten','Khu: Cần Thơ',[],true);
  build('qua-dai',{...sample,ten:'M'.repeat(23)},[],true);
  build('ten-co-so',{...sample,ten:'Tiệm '+phone},[],true);
  build('khu-co-so',{...sample,khu_vuc:phone},[],true);
  build('gia-loi',{...sample,gia:[['Căn hộ','','90đ0']]},[],true);
  build('gia-trong',{...sample,gia:[['Căn hộ','','']]},[],true);
  const old = build('claude',sample,[],false,true);
  const demo = build('demo',sample);
  const mess = build('messenger',sample,['--messenger',user]);
  const noPrice = build('thieu-gia','Tên: Tiệm Ví Dụ',['--messenger',pageID]);
  const zalo = build('zalo',{...sample,ten:'M'.repeat(22)},['--zalo-oa',oa]);
  const context = await browser.newContext({locale:'vi-VN',locale:'vi-VN',deviceScaleFactor:3,offline:true,serviceWorkers:'block'});
  const errors = [];
  await context.route('**/*',route=>{
    const url = route.request().url();
    if (url.startsWith("https://x3.test/")) return route.fulfill({path:path.join(tmp,new URL(url).pathname)});
    if (!url.startsWith('https://fonts.')) errors.push(new URL(url).origin);
    return route.abort();
  });
  await context.addInitScript(()=>{
    window.log = [];
    window.open = (url,target)=>{log.push(['open',url,target]);return null};
    Object.defineProperty(navigator,'clipboard',{configurable:true,value:{async writeText(text){
      log.push(['copy',text]);
      if (window.deny) throw new DOMException('Denied','NotAllowedError');
    }}});
  });
  const p = await context.newPage();
  p.setDefaultTimeout(2500);
  p.on('pageerror',e=>errors.push(e.message));
  const el = s=>p.locator(s), log = ()=>p.evaluate(()=>window.log);
  async function fit(){
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,p.url());
  }
  async function shot(name, anchor){
    await el(anchor).evaluate(x=>window.scrollBy(0,x.getBoundingClientRect().top-(x.id==='dat-lich'?0:32)));
    if(anchor==='#tin')await el('form button').evaluate(x=>window.scrollBy(0,x.getBoundingClientRect().top-40));
    await p.mouse.move(0,0);
    await p.screenshot({path:'kiem-x3/'+name+'.png'});
  }
  await p.setViewportSize({width:390,height:844});
  await p.goto(old);
  assert.equal(await el('#sdt').count(),1);
  await shot('claude','#dat-lich');
  for(const width of [390,320]){
    await p.setViewportSize({width,height:844});
    for(const [file,dest,deny] of [
      [mess,'https://m.me/'+user,false],[zalo,'https://zalo.me/'+oa,true],
      [noPrice,'https://m.me/'+pageID,false],[zalo,'https://zalo.me/'+oa,false],[demo,null,false],[mess,'https://m.me/'+user,true]
    ]){
      await p.goto(file);
      await p.evaluate(v=>window.deny=v,deny);
      await fit();
      assert.equal(await el('#sdt,input[type=tel]').count(),0);
      assert.equal(await el('#nha').count(),file===noPrice?0:1);
      assert.ok(await el('a[href="#dat-lich"]').count()>0);
      for (const cta of await el('a[href="#dat-lich"]').all()){
        await cta.click();
        assert.ok(p.url().endsWith('#dat-lich'));
      }
      if(file===mess && !deny) await shot(width===390?'x3':'x3-320','#dat-lich');
      if(width===320 && file===demo) await shot('demo-320','#dat-lich');
      await el('#ten').fill('Bạn Ví Dụ');
      await el('#ngay').fill('2000-01-01');
      await el('form button').click();
      assert.ok(await el('#ngay').evaluate(x=>x.validity.rangeUnderflow));
      assert.deepEqual(await log(),[]);
      await el('#ngay').fill('');
      if(file!==noPrice) await el('#nha').selectOption({label:'Nhà 2 tầng'});
      for(const bad of ['', '   ',phone, 'An '+phone.slice(0,4)+' '+phone.slice(4)]){
        await el('#ten').fill(bad);
        await el('form button').click();
        assert.deepEqual(await log(),[],bad.length+' ký tự');
        assert.equal(await el('#tin').isVisible(),false);
      }
      await el('#ten').fill('Bạn Ví Dụ');
      if (file!==noPrice) await el('#ngay').fill('2032-12-24');
      await el('#ten').focus();
      await p.keyboard.press('Tab');
      if(file!==noPrice) await p.keyboard.press('Tab');
      assert.ok(await el('#ngay').evaluate(x=>x===document.activeElement));
      for(let i=0;i<8 && !(await el('form button').evaluate(x=>x===document.activeElement));i++) await p.keyboard.press('Tab');
      assert.ok(await el('form button').evaluate(x=>x===document.activeElement));
      await p.keyboard.press('Enter');
      await el('#tin').waitFor();
      assert.ok(await el('#tin').evaluate(x=>x.readOnly));
      const text = await el('#tin').inputValue();
      assert.ok(text.includes('Bạn Ví Dụ'),text);
      if (file===noPrice) assert.ok(text.includes('Khu vực: hỏi tiệm'),text);
      if (file!==noPrice) assert.ok(text.includes('Nhà 2 tầng') && text.includes('2032'),text);
      const calls = await log();
      if(dest){
        assert.equal(await el('#mo').getAttribute('href'),dest);
        assert.equal(await el('#mo').getAttribute('target'),'_blank');
        assert.ok(await el('#mo').isVisible());
        assert.deepEqual(calls,deny?[['copy',text]]:[['copy',text],['open',dest,'_blank']]);
      } else {
        assert.deepEqual(calls,[]);
        assert.equal(await el('#mo').isVisible(),false);
      }
      assert.deepEqual(await p.evaluate(()=>[localStorage.length,sessionStorage.length]),[0,0]);
      await fit();
      if(file===mess && deny) await shot(width===390?'chep-tay':'chep-tay-320','#tin');
      if(width===320 && file===zalo && !deny)await shot('zalo-320','#tin');
      if(deny) assert.ok(await el('#tin').evaluate(x=>x.selectionStart===0 && x.selectionEnd===x.value.length));
      passed++;
      console.log(width,file.split('/').at(-2),await el('#nhap').innerText());
      await el('#ten').fill('Tên mới');
      assert.equal(await el('#tin').inputValue(),'');
      assert.equal(await el('#mo').isVisible(),false);
    }
  }
  assert.deepEqual(errors,[]);
  console.log('Qua',passed,'ca');
}
(async()=>{
  let b;
  try {
    b = await chromium.launch({executablePath:process.env.CHROMIUM || '/usr/bin/chromium'});
    await test(b);
  } finally {
    if (b) await b.close();
    fs.rmSync(tmp,{recursive:true,force:true});
  }
})().catch(e=>{console.error(e);process.exitCode=1});
