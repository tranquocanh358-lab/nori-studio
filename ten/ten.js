import { board } from './bang.js'
import { clean, error, warning } from './chu.js'

const byId = id => document.getElementById(id)
const canvas = byId('picture')
const save = byId('save')
const order = byId('order')
const messenger = order.href
const status = byId('status')
const copy = byId('copy')
const name = byId('name')
const wish = byId('wish')
let draw, revision = 0, message = '', savedFile, timer

function check(input, limit) {
  const text = clean(input.value)
  const problem = error(text, limit)
  byId(input.id + 'Count').textContent = [...text].length + '/' + limit
  byId(input.id + 'Error').textContent = problem
  input.setAttribute('aria-invalid', String(Boolean(problem)))
  return problem ? '' : text
}

function update() {
  const current = ++revision
  clearTimeout(timer)
  savedFile = null
  save.disabled = true
  order.removeAttribute('href')
  order.setAttribute('aria-disabled', 'true')
  status.textContent = ''
  copy.hidden = true
  copy.value = ''
  const a = check(name, 24)
  const b = check(wish, 28)
  const review = a && b ? warning(a, b) : ''
  byId('warning').textContent = review
  if (!draw) return
  if (!a || !b || review) {
    draw(null)
    canvas.setAttribute('aria-label', 'Bé Dê giơ bảng trống')
    return
  }
  draw(a, b)
  canvas.setAttribute('aria-label', `Bé Dê giơ bảng ghi ${a}, ${b}`)
  message = `Mình đặt clip Bé Dê: tên ${a}, câu ${b}`
  order.href = messenger
  order.removeAttribute('aria-disabled')
  // Chuẩn bị trước để navigator.share vẫn nằm ngay trong lần chạm trên iOS.
  timer = setTimeout(() => stamp(current), 160)
}

const sample = document.createElement('canvas')
sample.width = canvas.width
sample.height = canvas.height

function stamp(current) {
  const ctx = sample.getContext('2d')
  ctx.drawImage(canvas, 0, 0)
  ctx.save()
  ctx.translate(540, 960)
  ctx.rotate(-27 * Math.PI / 180)
  ctx.font = '38px Dela'
  ctx.textAlign = 'center'
  ctx.fillStyle = 'rgba(255,255,255,.41)'
  ctx.strokeStyle = 'rgba(46,0,14,.23)'
  ctx.lineWidth = 4
  for (let row = -7; row <= 7; row++) {
    for (let col = -3; col <= 3; col++) {
      const x = 480*col + (row%2)*240
      const label = (row + col)%2 ? 'BẢN XEM THỬ' : 'Mùi Aura'
      ctx.strokeText(label, x, row*164)
      ctx.fillText(label, x, row*164)
    }
  }
  ctx.restore()
  sample.toBlob(blob => {
    if (current !== revision) return
    if (!blob) {
      status.textContent = 'Chưa tạo được ảnh, bạn thử tải lại trang nhé.'
      return
    }
    savedFile = new File([blob], 'be-de-mui-aura.jpg', {type: blob.type})
    save.disabled = false
  }, 'image/jpeg', .95)
}

save.addEventListener('click', async () => {
  const file = savedFile
  if (!file) return
  status.textContent = ''
  try {
    if (navigator.share && navigator.canShare?.({files: [file]})) {
      await navigator.share({ files: [file] })
      return
    }
  } catch (err) {
    if (err.name === 'AbortError' || savedFile !== file) return
  }
  const link = document.createElement('a')
  link.href = URL.createObjectURL(file)
  link.download = file.name
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 60000)
})

order.addEventListener('click', async event => {
  if (!order.hasAttribute('href')) {
    event.preventDefault()
    return
  }
  const current = revision
  try {
    // Liên kết mở Messenger bằng thao tác bấm, không gắn nội dung vào URL.
    await navigator.clipboard.writeText(message)
    if (current === revision) status.textContent = 'Đã chép, dán vào khung chat nhé!'
  } catch {
    if (current !== revision) return
    status.textContent = 'Máy chưa cho chép tự động. Bạn chép dòng dưới rồi dán vào khung chat nhé.'
    copy.value = message
    copy.hidden = false
    copy.select()
  }
})

for (const field of [name, wish]) {
  field.addEventListener('focus', () => field.select(), {once: true})
  // Bộ gõ tiếng Việt có thể giữ trạng thái soạn cho đến khi đổi ô.
  field.addEventListener('input', update)
}
update()
board(canvas).then(render => {
  draw = render
  update()
  byId('loading').hidden = true
}).catch(() => {
  byId('loading').textContent = 'Chưa mở được bảng. Bạn tải lại trang nhé.'
})
