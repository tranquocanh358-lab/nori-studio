import { letter } from './chu.js'

function surface(width, height) {
  const canvas = document.createElement('canvas')
  canvas.width = width
  canvas.height = height
  return canvas.getContext('2d', { willReadFrequently: true })
}

async function load(src) {
  const image = new Image()
  image.src = src
  await image.decode()
  return image
}

// Nội suy bậc ba như OpenCV (a = -0,75), giữ phần lẻ để nét xiên mượt.
function cubic(t) {
  return [-.75 * t * (1-t)**2, 1 - 2.25*t*t + 1.25*t**3,
          1 - 2.25*(1-t)**2 + 1.25*(1-t)**3, -.75 * (1-t) * t*t]
}

// Tính một lần khi mở trang. Mỗi điểm trên bảng nhìn vào bốn điểm mực.
function project({box: [left, top, right, bottom], step, start, grid}, w, h) {
  const count = (right - left) * (bottom - top)
  const index = new Int32Array(count)
  const dx = new Float32Array(count)
  const dy = new Float32Array(count)
  const weights = Array.from({length: step}, (_, i) => cubic(i / step))
  let k = 0
  for (let y = top; y < bottom; y++) {
    const j = Math.floor(y / step) - start - 1
    const wy = weights[y % step]
    const row = grid[j].map((_, x) => [0, 1].map(axis =>
      wy.reduce((sum, f, i) => sum + f * grid[j+i][x][axis], 0)))
    for (let x = left; x < right; x++, k++) {
      const col = Math.floor(x / step) - 1
      const wx = weights[x % step]
      let a = 0, b = 0
      for (let n = 0; n < 4; n++) {
        a += wx[n] * row[col+n][0]
        b += wx[n] * row[col+n][1]
      }
      a = a * w / 10000 - .5
      b = b * h / 10000 - .5
      index[k] = Math.floor(b) * w + Math.floor(a)
      dx[k] = a - Math.floor(a)
      dy[k] = b - Math.floor(b)
    }
  }

  return (rgba, mask) => {
    const stride = 4*w
    for (let p = 0; p < count; p++) {
      const i = 4*index[p] + 3
      const u = dx[p], v = dy[p]
      mask[p] = (rgba[i]*(1-u) + rgba[i+4]*u)*(1-v)
              + (rgba[i+stride]*(1-u) + rgba[i+stride+4]*u)*v
    }
  }
}

// Ba lượt trung bình trượt xấp xỉ Gaussian σ = 6,5 trên tấm phẳng,
// tương đương 2,8 px trên khung 390. Vùng mực có lề trống quanh bốn cạnh.
function blur(src, tmp, dst, w, radius) {
  const span = 2*radius + 1
  let sum = 0
  for (let i = radius + 1; i < src.length - radius; i++) {
    sum += src[i+radius] - src[i-radius-1]
    tmp[i] = sum / span
  }
  for (let i = (radius+1)*w; i < src.length - radius*w; i++) {
    dst[i] = dst[i-w] + (tmp[i+radius*w] - tmp[i-(radius+1)*w]) / span
  }
}

export async function board(canvas) {
  const [red, gold, mesh] = await Promise.all([
    load('do.webp'), load('vang.webp'), fetch('luoi.json').then(r => r.json()),
    document.fonts.load('200px Dela', 'Bé Dê ươ Đ Ắ')
  ])
  const [x, y] = mesh.box
  const w = gold.width, h = gold.height
  const ctx = canvas.getContext('2d')
  ctx.drawImage(red, 0, 0)
  const base = ctx.getImageData(x, y, w, h).data
  const crop = surface(w, h)
  crop.drawImage(gold, 0, 0)
  const metal = crop.getImageData(0, 0, w, h).data
  const frame = new ImageData(w, h)
  const out = frame.data
  const flat = surface(1206, 1035)
  flat.scale(.6, .6)
  const warp = project(mesh, 1206, 1035)
  const mask = new Float32Array(w*h)
  const tmp = new Float32Array(w*h)
  const soft = new Float32Array(w*h)

  return (name, wish) => {
    if (!name) {
      ctx.drawImage(red, 0, 0)
      return
    }
    letter(flat, name, wish)
    warp(flat.getImageData(0, 0, 1206, 1035).data, mask)
    blur(mask, tmp, soft, w, 2)
    blur(soft, tmp, soft, w, 3)
    blur(soft, tmp, soft, w, 2)
    out.set(base)
    for (let i = 10*w; i < mask.length - 2*w; i++) {
      const shadow = Math.min(1, (soft[i-6*w-3] + .55*soft[i]) / 255)
      const ink = (.7*mask[i] + .075*(mask[i-1]+mask[i+1]+mask[i-w]+mask[i+w])) / 255
      if (ink === 0 && shadow < .001) continue
      const p = 4*i
      // Vật che trước bảng có màu giống nhau ở cả hai nền, giữ nguyên.
      const visible = Math.min(1, (metal[p+1] - base[p+1] - 14) / 46)
      if (visible <= 0) continue
      const slope = (.55*(soft[i+1] - soft[i-1]) + .85*(soft[i+w] - soft[i-w])) * .0175
      const edge = Math.max(-1, Math.min(1, slope))
      const r = (1 - .5*shadow*visible) * (1 - ink)
      const g = (1 - .42*edge*visible) * ink
      const glint = Math.max(-edge, 0)*visible*ink
      out[p]   = base[p]*r   + metal[p]*g   + 58*glint
      out[p+1] = base[p+1]*r + metal[p+1]*g + 52*glint
      out[p+2] = base[p+2]*r + metal[p+2]*g + 38*glint
    }
    ctx.putImageData(frame, x, y)
  }
}
