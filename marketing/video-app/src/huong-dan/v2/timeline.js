// Kế thừa các phím, nút và đèn từ bản Claude. Dùng chung đồng hồ cho hình và nhac.py.
const fs = require('node:fs')
const vm = require('node:vm')
const root = __dirname + '/..'
const {PHIM, BAM, TRO, DEN, BAY} = require('../canh.js')
const DAI = 32
const fps = 30
const clicks = BAM.filter(p=>p.v!=='ket').concat({t:29.5, v:'ket', x:618, y:1430})
const key = (t,d,x,y,s,cy,rx,ry,rz,tr={})=>({t,d,x,y,s,cy,rx,ry,rz,tr,em:true})
// Khoá ở mục nhập, sau mỗi nút tiến về phía phòng vừa sáng.
const MAY = [
  key(0,0,195,300,1.69,1012,8,-15,1.1,{ry:3,s:.035}),
  key(1.95,.92,195,180,2.58,850,3,-5,.5,{ry:1.8}),
  key(3.65,1.60,195,255,2.28,930,1,6,-.6,{ry:1.4}),
  key(5.96,.9,200,476,2.72,1010,-4,9,-1.2,{ry:-3,y:16}),
  key(7.26,.8,195,276,1.99,969,6,12,-.9,{ry:-3}),
  key(8.06,.58,195,195,2.58,877,3,4,-.4,{s:.025}),
  key(9.5,.85,198,465,2.65,1010,2,-9,.85,{x:5,ry:2}),
  key(10.82,.86,195,260,2.08,943,5,-12,1,{ry:1.7}),
  key(11.68,.58,184,177,2.64,842,2,-3,.5,{s:.02}),
  key(13.11,.65,207,177,2.65,842,2,4,-.6,{ry:.9}),
  key(15,.85,199,485,2.68,1030,-3,-8,1.3,{x:-5,ry:3}),
  key(16.15,.85,195,260,2.05,941,6,12,-1.1,{ry:-1.8}),
  key(17.03,.8,195,185,2.60,873,3,4,-.3,{x:-2}),
  key(18,.91,195,315,1.96,1010,5,-9,1.1,{ry:4,s:.04}),
  key(20.32,.66,195,218,2.38,903,2,4,-.4),
  key(21.05,.87,195,347,2.13,1060,1,-4,.6,{ry:2,s:.021}),
  key(23,.98,195,355,2.22,928,1,4,-.6,{s:.018,ry:-1.8}),
  key(25.15,1.27,195,525,1.63,453,4,-8,.6,{ry:1.5,s:.008})
]
const CUON = [{t:0,y:0},{t:23.03,d:1.08,y:336},{t:25.16,d:1.24,y:0}]
const tro = TRO.filter(p=>p.t<22).concat([
 {t:22.12,d:.96,x:349,y:413,c:-25},
 {t:23.55,d:.68,x:341,y:226,c:20},
 {t:24.72,d:.76,x:343,y:187,c:-20},
 {t:25.91,d:.7,x:510,y:400,c:-12}])
// Điểm nóng của mũi tên ở rìa nhãn, vòng click nằm đúng đầu mũi tên.
tro[0].x=424
const aim={ten:[170,165],b1:[278,228],b2:[291,229],g2:[316,164],b3:[294,228],
           vang:[86,164],hong:[350,164],xanh:[172,164],troi:[262,164],b4:[335,227]}
for (const c of clicks.slice(0,-1)) {
  const p=tro.filter(p=>p.t<=c.t).at(-1)
  const [x,y]=aim[c.v]
  p.x=c.x=x; p.y=c.y=y
}
// Phần thuần hàm trong san.js tạo cùng ma trận camera phối cảnh cho hai bản.
const stage = fs.readFileSync(root+'/san.js','utf8').split('let w,d,GO')[0]
const {may,position,cuon,matrix} = vm.runInNewContext(stage+`
  ;({may,position:tro,cuon,matrix:m=>nh(T(540,m.cy),Ps(2600),Rz(m.rz*RAD),Rx(m.rx*RAD),
      Ry(m.ry*RAD),Sc(m.s),T(-m.x,-m.y))})`, {TRO:tro, MAY, CUON})
const J = {DAI,BAY,DEN,BAM:clicks,PHIM,mq:[],tr:[],cu:[],fps,frames:[]}
for(let i=0; i<DAI*200; i++){
  const t=i/200, e=.004, a=may(t), b=may(t+e), p=position(t), q=position(t+e)
  J.mq.push(Math.hypot((b.x-a.x)*a.s,(b.y-a.y)*a.s,b.cy-a.cy,Math.log(b.s/a.s)*900,(b.ry-a.ry)*12)/e)
  J.tr.push(Math.hypot(q[0]-p[0],q[1]-p[1])*a.s/e)
  J.cu.push(cuon(t))
}
for(let i=0;i<DAI*fps;i++){
  let t=i/fps, m=may(t)
  J.frames.push({t,...m,M:matrix(m),scroll:cuon(t),cursor:position(t)})
}
process.stdout.write(JSON.stringify(J))
