// Chạy nguyên các phép kiểm trong trang-mau/kiem.js kể cả khi file:// bị chặn.
// Chỉ thay cách Chromium đọc tài sản, không khởi động máy chủ.
const {chromium} = require('playwright')
const path = require('node:path')
const fs = require('node:fs')
const {fileURLToPath} = require('node:url')
const launch = chromium.launch.bind(chromium)
chromium.launch = async () => {
  const browser = await launch({executablePath:process.env.CHROMIUM})
  const newPage = browser.newPage.bind(browser)
  browser.newPage = async opts => {
    const page = await newPage(opts)
    const goto = page.goto.bind(page)
    page.goto = async (url, options) => {
      const root = path.dirname(fileURLToPath(url))
      await page.route('**/*', route => {
        const u = new URL(route.request().url())
        const file = path.join(root,u.pathname)
        if (u.origin !== 'http://localhost' || !fs.existsSync(file) ||
            !fs.realpathSync(file).startsWith(root + path.sep)) return route.abort()
        return route.fulfill({path:file})
      })
      return goto('http://localhost/index.html',options)
    }
    return page
  }
  return browser
}
require('../../kiem.js')
