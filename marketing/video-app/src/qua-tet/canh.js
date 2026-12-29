// Khung 0 là gốc. Các phím, tiếng và con trỏ cùng dùng một đồng hồ.
const fs=require('node:fs'), vm=require('node:vm')
const fps=60, frames=26*fps, picks=[78,394,685,810,1158,1440]
const events=[]
function click(frame,target){events.push({frame,type:'click',target})}
function type(frame,target,s,steps){
  for(const [i,key] of [...s].entries()){
    events.push({frame,type:'key',target,key})
    frame+=steps[i]||7
  }
}
click(180,'ten')
type(191,'ten','Gánh Chạp',[7,6,8,10,6,8,6,7])
click(278,'b1')
type(311,'khu','Quận 7',[7,9,7,10,7])
click(409,'b2')
type(436,'g1','520000',[])
click(520,'g2')
type(536,'g2','490000',[])
click(672,'doi')
click(900,'b3')
click(938,'hong')
click(982,'vang')
click(1035,'b4')
click(1440,'ket')

// Cùng phép chiếu và đường cong như san.js. Đơn vị UI là CSS px ở 390 × 844.
const K=(frame,d,x,y,s,cy,rx,ry,rz,tr={})=>({t:frame/fps,d:d/fps,x,y,s,cy,rx,ry,rz,em:true,tr})
const MAY=[
 K(0,0,195,440,1.38,1030,12,-22,3),
 K(135,44,195,250,2.16,820,1,-7,-2),
 K(205,58,195,417,1.92,1000,3,9,2),
 K(280,62,195,416,1.94,984,3,-8,-2,{ry:1.7}),
 K(410,26,195,278,2.26,835,1,6,1.5),
 K(494,34,195,276,2.26,820,1,-6,-1.4),
 K(584,29,195,288,2.22,820,2,6,1.5),
 K(625,40,195,390,1.82,875,-3,9,2.5),
 K(710,52,194,567,4.6,970,9,-12,-6),
 K(852,46,195,420,1.91,980,2,7,1),
 K(904,30,195,266,2.19,819,3,-5,-2),
 K(990,40,195,417,1.89,978,4,7,2),
 K(1036,53,195,364,1.90,1036,2,-5,-1.4,{ry:2}),
 K(1170,47,195,618,2.18,990,-1,4,1),
 K(1250,62,195,410,1.66,956,0,-8,-3)
]
const L=(f,d,x,y,c=0)=>({t:f/fps,d:d/fps,x,y,c})
const TRO=[
 L(0,0,437,600),L(180,63,252,234,-48),L(214,27,331,257,14),
 L(278,31,306,301,-16),L(308,23,332,256,8),L(354,27,339,248,-8),
 L(409,32,298,301,12),L(435,21,173,253,-8),
 L(520,32,304,238,10),L(545,20,343,256,4),L(617,28,339,300,-12),
 L(672,48,344,741,54),L(900,42,301,300,-34),
 L(938,26,338,250,-4),L(982,37,81,252,25),
 L(1035,31,326,303,-18),L(1088,44,348,402,-8),
 L(1153,49,347,435,-8),L(1220,48,337,624,32)
]
const src=fs.readFileSync(__dirname+'/../huong-dan/san.js','utf8').split('let w,d,GO')[0]
const stage=vm.runInNewContext(src+`
 ;({may,tro,cuon,chieu,matrix:m=>nh(T(512,m.cy),Ps(3000),Rz(m.rz*RAD),Rx(m.rx*RAD),
   Ry(m.ry*RAD),Sc(m.s),T(-m.x,-m.y))})`,{MAY,TRO,CUON:[{t:19.5,d:.8,y:287}]})
// Thẻ giá dùng hệ tọa độ của khung 1080, tách khỏi màn hình X1.
const KET=[L(1320,0,1120,1520),L(1435,62,789,1184,58)]
const troKet=vm.runInNewContext(src+';tro',{TRO:KET})
function at(frame){
 const t=frame/fps,m=stage.may(t),M=stage.matrix(m)
 const cursor=frame>=1320?troKet(t):stage.chieu(M,...stage.tro(t))
 return {frame,M,cursor,scroll:stage.cuon(t)}
}
const plan={fps,frames,picks,events,MAY,TRO,KET}
if(require.main===module)process.stdout.write(JSON.stringify(plan,null,2))
module.exports={at,plan}
