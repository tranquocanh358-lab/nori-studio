// node kiem-tin.js <thư mục ảnh>  (Playwright + python3)
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path');
const { execFileSync } = require('node:child_process');
const out = process.argv[2] || require('node:os').tmpdir();
const gen = path.resolve(__dirname, '../../don-nha/ban-nhap/dung.py');
const cases = [
  ['thuong', 'Quận 7'],
  ['trong-khu', ''],
  ['khu-14', 'Bình Chánh HCM'],
  ['khu-16', 'Thành phố Hà Nội'],
  ['trong-gia', 'Quận 7', 'Tiệm Ví Dụ', '', ''],
  ['ky-tu', 'Quận 7', '<b>A&B</b>', '1.200.000', ''],
  ['chu-dai', 'W'.repeat(16), 'W'.repeat(22)]
];

(async () => {
  const b = await chromium.launch();
  const tmp = fs.mkdtempSync(path.join(require('node:os').tmpdir(), 'kiem-tin-'));
  try {
    fs.mkdirSync(out, { recursive: true });
    const p = await b.newPage();
    const errors = [];
    p.on('pageerror', e => errors.push(e.message));
    await p.route('**/*', route => {
      const url = new URL(route.request().url());
      if (url.origin !== 'http://127.0.0.1') return route.abort();
      const dir = url.pathname.startsWith('/thu/') ? __dirname : tmp;
      const file = path.join(dir, path.basename(url.pathname));
      return fs.existsSync(file) ? route.fulfill({path: file}) : route.fulfill({status:404});
    });
    for (const [id, khu, ten='Tiệm Ví Dụ', g1='1.200.000', g2='2.300.000'] of cases) {
      await p.setViewportSize({width:390,height:844});
      await p.goto('http://127.0.0.1/thu/index.html');
      const next = () => p.click('form:not([hidden]) .nuts .nut');
      await p.fill('#ten', ten); await next();
      await p.fill('#khu', khu); await next();
      await p.fill('#g1', g1); await p.fill('#g2', g2); await next();
      await p.click('.mau button[value=troi]'); await next();
      const txt = await p.evaluate(() => tin());
      assert.equal(txt.includes('Khu:'), !!khu);
      const input = path.join(tmp, 'tin.txt');
      fs.writeFileSync(input, txt);
      // Chụp riêng qua route nội bộ, bỏ bước chụp file:// tùy chọn của dung.py.
      execFileSync('python3', [gen, input, tmp], {env:{...process.env, NODE_OPTIONS:'', NODE_PATH:''}, cwd:tmp});
      await p.goto('http://127.0.0.1/nhap/index.html');
      assert.equal(await p.textContent('.ten b'), ten);
      assert.equal(await p.textContent('.ten span'), khu ? 'Dọn nhà tại '+khu : 'Khu vực: hỏi tiệm');
      assert.equal(await p.locator('.gia').count(), g1 ? 1 : 0);
      for (const v of [g1,g2].filter(Boolean)) assert.ok((await p.textContent('.gia')).includes(v+'đ'));
      assert.ok(await p.evaluate(() => document.querySelector('.mo img').naturalWidth > 0));
      for (const width of [320,390]) {
        await p.setViewportSize({width,height:844});
        assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth &&
          [...document.querySelectorAll('.ten *')].every(el => el.scrollWidth <= el.clientWidth+1)), id+' tràn '+width);
        await p.screenshot({path:path.join(out,id+'-'+width+'.png')});
      }
      console.log('OK', id, 'khu', khu.length, 'chữ, 320/390');
    }
    assert.deepEqual(errors, []);
  } finally {
    await b.close();
    fs.rmSync(tmp, {recursive:true,force:true});
  }
})();
