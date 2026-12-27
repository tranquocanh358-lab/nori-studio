// Kiểu cợt nhả: điện thoại là nhân vật, bị hỏi dồn tới xỉu, đeo kính râm rồi để khách tự lo
const H='#ff86c8',N='#17131f',L='#c9ff45',B='#3f5bff',D='#e3202c',Y='#ffe14a',man=[{t:0,a:'hoang0'}];
for(let i=1;i<20;i++)man.push({t:i*.16,a:'hoang'+i%2});man.push({t:3.1,a:'xiu'},{t:5.1,a:'xe1_00'});
[6.5,7.1,7.7].forEach((t,n)=>{for(let i=0;i<13;i++)man.push({t:t+i/30,a:`xe${n+1}_${String(i).padStart(2,'0')}`});man.push({t:t+13/30,a:'dung'+(n+1)})});
for(let i=0;i<=14;i++)man.push({t:8.7+i/30,a:'cuon'+i});man.push({t:9.6,a:'dem2'},{t:10.4,a:'tin'});for(let i=0;i<12;i++)man.push({t:11.6+i*.22,a:'nhai'+i%2});man.push({t:14.1,a:'nhai0'});
const VT=[[-2.9,1.2,.1],[2.7,.2,-.12],[-3.1,-2,-.08],[2.9,-2.9,.1],[-2.3,-5,.12],[2.5,-5.9,-.1],[-3,-7.8,-.05],[2.8,-8.4,.14],[0,-1.2,.05],[-.6,-6.8,-.12],[1.2,-3.9,.08]],TT=[.5,.95,1.3,1.55,1.78,1.98,2.15,2.3,2.44,2.56,2.67];
window.DU_AN={dai:17,kieu:'lay',nhac:'lay',anh:'anh/tet/',may:'#2a2a32',cham:Y,ghi:'Homestay trong video là mẫu',
 phong:{ten:'Dela Gothic One',css:'Dela+Gothic+One',them:'.h{font-weight:400;letter-spacing:-.03em;line-height:1.12}.h.nho{font-weight:400;letter-spacing:-.02em}#note{font-family:"Bricolage Grotesque"}'},
 thanh:n=>/hoang|nhai/.test(n)?{nen:'#ffd53d',chu:'#17131f'}:n=='xiu'?{nen:'#b9c4cf',chu:'#17131f'}:n=='tin'?{nen:'#05100c',chu:'#fff'}:{nen:'#12382b',chu:'#fff'},
 vao:{y:-18},vao_ease:'bat',vao_d:.5,
 canh:[{t:0,nen:H,ghi:N,rung:1,may:{y:-3.9,s:1.32,rz:.04,ry:-.12}},{t:3.1,nen:N,cat:1,ease:'nay',som:0,d:.95,may:{x:.2,y:-3.8,s:1.2,rz:-1.5,rx:-.25,ry:0}},{t:5.1,nen:L,ghi:N,cat:1,ease:'bat',som:0,d:.45,may:{y:-5.3,s:1.9,rz:.03,ry:-.16,rx:-.04}},{t:8.6,nen:B,may:{y:-5.3,s:1.9,rz:-.03,ry:.2}},{t:11.6,nen:Y,ghi:N,cat:1,ease:'bat',som:0,d:.45,may:{x:.3,y:-4.4,s:1.5,rz:-.3,ry:.2,rx:-.1}},{t:14.1,nen:D,ease:'bat',may:{x:1.6,y:-7.3,s:1.4,rz:.16,ry:-.3,rx:-.1}}],
 man,cham_tay:[{t:6.45,x:268,y:566},{t:7.05,x:268,y:566},{t:7.65,x:268,y:566},{t:9.55,x:348,y:500}],
 nhanh:[[6.5,6.95],[7.1,7.55],[7.7,8.15],[8.7,9.2],[3.1,4.1]],kinh:{t:5.75,y:2.95,nghieng:-.05},
 manh:TT.map((t,i)=>({a:'chat'+i,w:[4.6,4.4,3.4,4.7,3.2,2,3.4,4.4,2.6,4.6,4.2][i],cong:0,bat:1,t,d:4.3-t,roi:3.15,tu:VT[i],toi:[VT[i][0],VT[i][1],1.6+i*.22],q0:[0,0,0],q1:[0,0,VT[i][2]]})),
 chu:[{t:-1,den:3.1,y:235,mau:N,c:126,v:'Chủ|homestay|ngày Tết:'},{t:3.45,den:5.1,y:300,mau:'#fff',c:190,v:'Xỉu|ngang.'},{t:5.15,den:8.6,y:235,mau:N,c:122,v:'Để khách|tự xé lịch.'},{t:8.7,den:11.6,y:235,mau:'#fff',c:122,v:'Tự chọn.|Tự soạn tin.'},{t:11.65,den:14.1,y:235,mau:N,c:132,v:'Còn mình?|Ăn mứt.'},
  {t:14.2,y:225,mau:'#fff',c:124,v:'Trang Nhận|Khách Tết'},{t:14.7,y:540,mau:Y,c:60,k:'nho',v:'500.000đ cho 3 nơi đầu'},{t:15,y:632,mau:'#fff',c:44,k:'nho',v:'Ưng bản nháp mới trả tiền'},{t:15.3,y:704,mau:'#fff',c:44,k:'nho',v:'Nhắn mình chữ “TẾT”'}]};
