const V='#dbe7e2',X='#12382b',D='#cf1f2b',M='#f4b400',man=[{t:0,a:'xe0_00'}];
[3.5,4.25,5,5.75].forEach((t,n)=>{for(let i=0;i<16;i++)man.push({t:t+i/30,a:`xe${n}_${String(i).padStart(2,'0')}`});man.push({t:t+16/30,a:'dung'+n})});
for(let i=0;i<=14;i++)man.push({t:6.75+i/30,a:'cuon'+i});
man.push({t:8.35,a:'dem2'},{t:10.1,a:'tin'},{t:13.2,a:'mo'});
window.DU_AN={dai:16,anh:'anh/tet/',may:'#30343a',cham:M,ghi:'Homestay trong video là mẫu',
 thanh:n=>n=='tin'?{nen:'#05100c',chu:'#fff'}:{nen:X,chu:'#fff'},
 vao:{y:-17,rx:-.9,ry:-1.9,rz:.35},
 canh:[{t:0,nen:D,may:{y:-6.1,s:1.62,rx:-.12,ry:-.34,rz:.09}},{t:3.1,nen:X,may:{y:-5.2,s:1.98,rx:.02,ry:.26,rz:-.03}},{t:6.6,nen:V,ghi:X,may:{y:-5,s:1.98,rx:-.06,ry:-.26,rz:.02}},{t:9.6,nen:M,ghi:X,may:{y:-5.2,s:1.98,rx:.02,ry:.2,rz:-.04}},{t:12.6,nen:D,may:{x:1.9,y:-7.6,s:1.5,rx:-.14,ry:-.42,rz:.1}}],
 man,cham_tay:[{t:3.45,x:268,y:566},{t:4.2,x:268,y:566},{t:4.95,x:268,y:566},{t:5.7,x:268,y:566},{t:8.3,x:348,y:500},{t:10.02,x:307,y:752}],
 nhanh:[[3.5,4],[4.25,4.75],[5,5.5],[5.75,6.25],[6.75,7.25]],
 manh:[27,28,29].map((n,i)=>({a:'to'+n,w:[4.6,4.1,5][i],t:.35+i*.42,d:2.5,vong:4,tu:[[-9,2,5],[8.5,4,3],[-7,-9,8]][i],toi:[[7.5,-13,10],[-8,-12,7],[9,-3,13]][i],q0:[.4,-.6,.5],q1:[2.2,1.4,[-1.9,2.3,-1.2][i]]}))
  .concat([1,2,3].map((n,i)=>({a:'m'+n,w:3.5,t:12.75+i*.14,d:9,dung:1,tu:[1.5,-6,1],toi:[[-2.9,-2.2,1.5],[-2.3,-5.9,2.6],[-2.9,-9.2,3.4]][i],q0:[.8,1.2,1],q1:[-.1,[.3,.2,.35][i],[.12,-.09,.07][i]]}))),
 chu:[{t:-1,den:3.1,y:250,mau:'#fff',c:158,v:'Đêm mùng 3|còn phòng|không?'},{t:3.2,den:6.6,y:250,mau:'#fff',v:'Khách xé lịch|là thấy liền'},{t:6.7,den:8.45,y:250,mau:X,v:'Chọn phòng,|chọn số đêm'},{t:8.45,den:9.6,y:250,mau:X,v:'2 đêm hết|1.900.000đ'},{t:9.7,den:12.6,y:250,mau:X,v:'Tin giữ phòng|soạn sẵn'},
  {t:12.75,y:230,mau:'#fff',c:150,v:'Trang Nhận|Khách Tết'},{t:13.2,y:560,mau:M,c:74,k:'nho',v:'500.000đ cho 3 nơi đầu'},{t:13.5,y:660,mau:'#fff',c:56,k:'nho',v:'Ưng bản nháp mới trả tiền'},{t:13.8,y:745,mau:'#fff',c:56,k:'nho',v:'Nhắn mình chữ “TẾT”'}]};
