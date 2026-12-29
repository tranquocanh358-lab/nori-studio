// Cùng cách chuẩn hóa và xét duyệt với sach(), kiem() trong ghep-ten.py.
const allowed = new Set(' !"%+,-./0123456789:?“”abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
  + 'àáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ'
  + 'ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬĐÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ')
const review = `địt đụ đéo đếch lồn cặc buồi đĩ điếm cave dâm hiếp nứng cứt đái chó ngu khốn đểu súc_vật óc_chó mất_dạy con_lợn thằng_chó mẹ_mày bố_mày cha_mày bà_mày
đm dm đmm dmm đcm dcm vcl vkl vl vãi clm clgt cc cl loz lìn cẹc đ!t d!t fuck shit bitch dick pussy sex porn nude nazi hitler
chết giết đâm_chết tự_tử tự_sát ma_túy cần_sa thuốc_lắc cờ_bạc cá_độ lô_đề nhà_cái phản_động khủng_bố chính_phủ đảng lật_đổ
mập béo_ú xấu_xí bệnh_hoạn tâm_thần bê_đê pê_đê ung_thư nợ_tiền đòi_nợ trả_nợ lừa_đảo`.split(/\s+/).map(w => w.replace(/_/g, ' '))

export function clean(value) {
  return value.normalize('NFC').replace(/[‘’]/g, "'").replace(/\s+/g, ' ').trim()
}

export function error(text, limit) {
  if (!text) return 'Bạn điền thêm chỗ này nhé.'
  if ([...text].length > limit) return `Bạn viết gọn lại trong ${limit} ký tự nhé.`
  for (const ch of text) {
    if (!allowed.has(ch)) return `Bảng chưa in được “${ch}”. Bạn đổi ký tự này nhé.`
  }
  if (!/[\p{L}\p{N}]/u.test(text)) return 'Bạn thêm chữ hoặc số nhé.'
  return ''
}

export function warning(name, wish) {
  const text = (name + ' | ' + wish).toLowerCase()
  const words = ' ' + (text.match(/[\p{L}\p{N}]+|!/gu) || []).join(' ') + ' '
  const joined = text.replace(/[\s.,\-\/:!]+/g, '')
  if ((joined.match(/\d/g) || []).length >= 7) return 'Bạn bỏ dãy số dài để giữ riêng tư nhé.'
  if (/https?:|www\.|\.(com|vn|net|org|shop|xyz)(?![\p{L}\p{N}_])/u.test(text))
    return 'Bạn bỏ đường dẫn khỏi bảng nhé.'
  if (review.some(w => words.includes(' ' + w + ' ') || (w.includes('!') && text.includes(w)))
      || /địt|lồn|cặc|đụmá|đéo|fuck|vcl|đcm/.test(joined))
    return 'Có từ cần được xem lại. Bạn thử đổi cách viết để lưu ảnh nhé.'
  return ''
}

// Thử mọi cách ngắt dòng như _chia, kể cả từ dài viết liền.
function* splits(words, count, start = 0) {
  function line(end) {
    return words.slice(start, end).join(' ').replace(/ \u200b/g, '').replace(/^\u200b/, '')
  }
  if (count === 1) {
    yield [line(words.length)]
    return
  }
  for (let end = start + 1; end <= words.length - count + 1; end++) {
    for (const rest of splits(words, count - 1, end)) yield [line(end), ...rest]
  }
}

function fit(ctx, text, width, height, maxSize, maxLines, penalty) {
  const words = []
  for (const word of text.split(' ')) {
    const pieces = word.length > 13 ? Math.ceil(word.length / 11) : 1
    const step = Math.ceil(word.length / pieces)
    for (let i = 0; i < word.length; i += step)
      words.push((i ? '\u200b' : '') + word.slice(i, i + step))
  }
  const cache = new Map()
  function layout(lines, size) {
    ctx.font = size + 'px Dela'
    let baseline = 0
    const rows = lines.map((line, i) => {
      if (size !== 200 || !cache.has(line)) cache.set(line, ctx.measureText(line))
      const m = cache.get(line)
      const top = m.actualBoundingBoxAscent
      if (i) {
        const gap = cache.get(lines[i - 1]).actualBoundingBoxDescent + top + size * .075
        baseline += Math.max(size * .9, gap)
      }
      return { line, m, baseline }
    })
    const ascent = rows[0].m.actualBoundingBoxAscent
    return { rows, size, ascent, height: ascent + baseline + rows[rows.length - 1].m.actualBoundingBoxDescent }
  }

  let best = -1, chosen, fontSize
  for (let n = 1; n <= Math.min(words.length, maxLines); n++) {
    for (const lines of splits(words, n)) {
      const trial = layout(lines, 200)
      const longest = Math.max(...trial.rows.map(row => row.m.width))
      const size = Math.min(maxSize, 200 * width / longest, 200 * height / trial.height)
      const lengths = lines.map(line => line.length)
      const imbalance = 1 - Math.min(...lengths) / Math.max(...lengths)
      const score = size * (1 - penalty * (n - 1)) * (1 - .1 * imbalance)
      if (score > best) {
        best = score
        chosen = lines
        fontSize = Math.floor(size)
      }
    }
  }
  return layout(chosen, fontSize)
}

// Tọa độ tấm phẳng 2010 × 1725. Tính cả dấu khi căn giữa theo chiều dọc.
export function letter(ctx, name, wish) {
  const lower = fit(ctx, wish, 1690, 300, 158, 2, .24)
  const upper = fit(ctx, name, 1710, 1409 - lower.height - 116, 620, 4, .07)
  const y = (1725 - upper.height - lower.height - 116) / 2
  const mid = y + upper.height + 58
  function write(block, start) {
    ctx.font = block.size + 'px Dela'
    for (const {line, m, baseline} of block.rows) {
      const left = Math.min(0, -m.actualBoundingBoxLeft)
      const right = Math.max(m.width, m.actualBoundingBoxRight)
      ctx.fillText(line, 1005 - (left + right) / 2, start + block.ascent + baseline)
    }
  }
  ctx.clearRect(0, 0, 2010, 1725)
  write(upper, y)
  write(lower, mid + 58)
  ctx.lineWidth = 8
  ctx.lineCap = 'round'
  for (const s of [-1, 1]) {
    ctx.beginPath()
    ctx.moveTo(1005 + s * 50, mid)
    ctx.lineTo(1005 + s * 326, mid)
    ctx.stroke()
    ctx.beginPath()
    ctx.arc(1005 + s * 352, mid, 9, 0, 2 * Math.PI)
    ctx.fill()
  }
  ctx.beginPath()
  ctx.moveTo(1005, mid - 22)
  ctx.lineTo(1027, mid)
  ctx.lineTo(1005, mid + 22)
  ctx.lineTo(983, mid)
  ctx.fill()
}
