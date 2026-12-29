// Dùng với ../../kiem.js trong máy chặn file://, không sửa các điều kiện chấm.
const {chromium}=require('playwright')
const path=require('node:path')
const launch=chromium.launch.bind(chromium)
chromium.launch=async opts=>{
  const b=await launch({...opts,executablePath:process.env.CHROMIUM||'/usr/bin/chromium'})
  const create=b.newPage.bind(b)
  b.newPage=async opts=>{
    const p=await create({...opts,offline:true,serviceWorkers:'block'})
    const go=p.goto.bind(p)
    await p.route('**/*',r=>{
      const u=new URL(r.request().url())
      return u.origin==='https://x3.test'?
        r.fulfill({path:path.join(process.argv[2],u.pathname)}):r.abort()
    })
    p.goto=(_,opts)=>go('https://x3.test/index.html',opts)
    return p
  }
  return b
}
