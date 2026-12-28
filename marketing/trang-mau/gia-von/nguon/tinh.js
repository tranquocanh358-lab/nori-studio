// Nguồn số duy nhất của trang. node tinh.js  -> kiểm mọi phép tính và soi xem index.html có đủ các số đó không
const so=x=>x.toLocaleString('vi-VN',{maximumFractionDigits:1});
function tinh(){
 // tên, lượng dùng, đơn vị, hao hụt %, đơn giá đ/đơn vị, hay quên?
 const dong=[['Cà phê','24','g',4,240],['Sữa đặc','38','g',5,70],['Đá viên','160','g',20,1.5,1],['Nước pha','150','ml',0,1,1],['Ly nhựa','1','cái',0,800,1],['Nắp','1','cái',0,400,1],['Ống hút','1','cái',0,100,1],['Quai xách','1','cái',0,200,1]]
  .map(([ten,dung,dv,hao,gia,quen])=>{dung=+dung;const mua=+(dung*100/(100-hao)).toFixed(6);return{ten,dung,dv,hao,gia,quen,mua,tien:mua*gia}});
 const ban=25000,von=dong.reduce((s,r)=>s+r.tien,0),nham=dong.filter(r=>!r.quen).reduce((s,r)=>s+r.dung*r.gia,0);
 const buoi=[[20,30],[25,40],[30,60],[25,45],[30,45],[20,30]];
 return{dong,ban,von,nham,lech:von-nham,thang:(von-nham)*80*30,muc:[25000,28000,31000].map(b=>({b,tl:von/b*100,con:b-von})),thit:Math.round(130000/.85),xem:buoi.reduce((s,b)=>s+b[0],0),lam:buoi.reduce((s,b)=>s+b[1],0)}}
if(typeof module!='undefined'&&require.main===module){const V=tinh(),fs=require('fs'),H=fs.readFileSync(__dirname+'/../index.html','utf8').replace(/<style[\s\S]*?<\/style>/,'').replace(/<[^>]+>/g,' ');
 console.table(V.dong);console.log({von:V.von,nham:V.nham,lech:V.lech,thang:V.thang,muc:V.muc,thit:V.thit,xem:V.xem,lam:V.lam});
 const can=[...V.dong.map(r=>so(r.tien)+'đ'),so(V.von)+'đ',so(V.nham)+'đ',so(V.lech)+'đ',so(V.thang)+'đ',...V.muc.flatMap(m=>[so(m.b)+'đ',so(m.tl)+'%',so(m.con)+'đ']),so(V.thit)+'đ',so(V.dong[0].tien+V.dong[3].tien)+'đ'],thieu=can.filter(x=>!H.includes(x));
 console.log(thieu.length?'THIẾU TRÊN TRANG: '+thieu.join(', '):'Mọi số trên trang khớp phép tính')}
