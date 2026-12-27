// Chụp từng trạng thái thật của 3 demo + toạ độ nút bấm -> states/*.png, states.js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'../../..'),out=path.join(__dirname,'states');
const T={};
(async()=>{
  const b=await chromium.launch();
  const mk=async d=>{const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:4,timezoneId:'Asia/Ho_Chi_Minh',locale:'vi-VN'});
    const p=await c.newPage();await p.goto('file://'+root+'/demo/'+d+'/index.html');await p.evaluate(()=>document.fonts.ready);
    p.at=async s=>{const r=await p.locator(s).first().boundingBox();return [r.x+r.width/2,r.y+r.height/2]};
    p.snap=async n=>{await p.waitForTimeout(550);await p.screenshot({path:`${out}/${n}.png`});
      T[n]={sheet:await p.evaluate(()=>{const s=document.querySelector('.sheet.on');return s?s.getBoundingClientRect().top:null})}};
    p.to=async s=>p.evaluate(s=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-64)},s);
    p.tap=async(n,s)=>{T[n].tap=await p.at(s);await p.locator(s).first().click()};
    return p};
  const cafe=async()=>{const p=await mk('cafe');await p.snap('cafe0');await p.tap('cafe0','[data-add="3"]');await p.snap('cafe1');await p.tap('cafe1','[data-add="4"]');await p.snap('cafe2');
    await p.tap('cafe2','#cartbar');await p.snap('cafe3');await p.tap('cafe3','#confirm');await p.snap('cafe4')};
  const spa=async()=>{const p=await mk('spa');await p.to('#lieu-trinh');await p.snap('spa0');await p.tap('spa0','[data-pick="0-1"]');await p.waitForTimeout(900);await p.snap('spa1');
    await p.tap('spa1','[data-day="1"]');await p.snap('spa2');await p.evaluate(()=>document.querySelector('[data-time="19:00"]').scrollIntoView({block:'nearest',inline:'center'}));
    await p.snap('spa2b');await p.tap('spa2b','[data-time="19:00"]');await p.snap('spa3');
    await p.fill('#name','Chị Lan');await p.fill('#phone','0900 000 000');await p.evaluate(()=>{document.activeElement.blur();const e=document.querySelector('#book');scrollTo(0,e.getBoundingClientRect().top+scrollY-560)});
    await p.snap('spa4');await p.tap('spa4','#book');await p.snap('spa5')};
  const shop=async()=>{const p=await mk('shop');await p.to('#filters');await p.snap('shop0');await p.tap('shop0','[data-open="4"]');await p.snap('shop1');await p.tap('shop1','[data-size="M"]');await p.snap('shop2');
    await p.tap('shop2','#addCart');await p.waitForTimeout(1700);await p.snap('shop3')};
  await Promise.all([cafe(),spa(),shop()]);
  fs.writeFileSync(path.join(__dirname,'states.js'),'window.ST='+JSON.stringify(T)+';');console.log(T);await b.close();
})();
