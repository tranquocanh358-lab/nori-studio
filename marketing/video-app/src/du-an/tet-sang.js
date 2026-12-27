// Kiểu sang: sơn mài đỏ sẫm, chữ mảnh, máy quay chậm, cánh hoa rơi
const S1='radial-gradient(120% 80% at 30% 20%,#6b1018 0,#3a070d 55%,#1d0306 100%)',S2='radial-gradient(120% 80% at 75% 35%,#5a0d15 0,#30060b 55%,#170204 100%)',C='#f6e8d6',V='#dcb878',man=[{t:0,a:'xe2_00'}];
[4.9,6.2].forEach((t,n)=>{for(let i=0;i<16;i++)man.push({t:t+i/18,a:`xe${n+2}_${String(i).padStart(2,'0')}`});man.push({t:t+16/18,a:'dung'+(n+2)})});
for(let i=0;i<=14;i++)man.push({t:7.7+i/14,a:'cuon'+i});man.push({t:9.7,a:'dem2'},{t:11.2,a:'tin'},{t:14.1,a:'mo'});
const canh_hoa=[...Array(15)].map((_,i)=>{const r=n=>{const x=Math.sin(i*127.1+n*311.7)*43758.5453;return x-Math.floor(x)};const x=-6+12*r(1),z=r(2)*9-2;return{a:'canh'+i%3,w:.55+r(3)*.5,cong:.5,t:-6+i*1.35,d:8.5+r(4)*3,tu:[x,13,z],toi:[x+3*(r(5)-.3),-13,z],q0:[r(6)*6,r(7)*6,r(8)*6],q1:[r(9)*12,r(10)*12,r(11)*9]}});
window.DU_AN={dai:18,kieu:'mo',nhac:'sang',anh:'anh/tet/',may:'#c9a27a',cham:C,bong:.6,lac:.5,xoay_sang:.32,ghi:'Homestay trong video là mẫu',
 phong:{ten:'Viaoda Libre',css:'Viaoda+Libre',them:'.h{font-weight:400;letter-spacing:-.01em;line-height:1.12}.h.nho{font-weight:400;letter-spacing:0}#note{font-family:"Bricolage Grotesque"}'},
 thanh:n=>n=='tin'?{nen:'#05100c',chu:'#fff'}:{nen:'#12382b',chu:'#fff'},vao:{},vao_d:.01,
 canh:[{t:0,nen:S1,ghi:C,may:{x:1.1,y:-11.2,s:2.75,rx:-.42,ry:-.62,rz:.16},toi:{y:1.3,ry:.3,rx:.1}},{t:4.1,nen:S2,ghi:C,d:1.9,som:.9,ease:'em',may:{y:-5.4,s:1.9,rx:-.08,ry:.32,rz:0},toi:{ry:-.22}},{t:7.6,nen:S1,ghi:C,d:1.7,som:.7,ease:'em',may:{y:-5.4,s:1.9,rx:-.04,ry:-.3,rz:0},toi:{ry:.2}},{t:10.9,nen:S2,ghi:C,d:1.7,som:.7,ease:'em',may:{y:-5.3,s:1.86,rx:-.02,ry:.26,rz:0},toi:{ry:-.18}},{t:13.8,nen:S1,ghi:C,d:1.9,som:.7,ease:'em',may:{x:0,y:-7.4,s:1.62,rx:-.22,ry:-.36,rz:.05},toi:{ry:.26}}],
 man,cham_tay:[],manh:canh_hoa,
 chu:[{t:-1.7,den:4.1,y:250,mau:C,c:150,v:'Tết này,|chủ nhà cũng|được nghỉ.'},{t:4.5,den:7.6,y:270,mau:C,c:140,v:'Khách|tự chọn đêm.'},{t:8,den:10.9,y:270,mau:C,c:140,v:'Phòng nào,|giá nào, rõ ràng.'},{t:11.3,den:13.8,y:270,mau:C,c:140,v:'Lời giữ phòng|soạn sẵn.'},
  {t:14.2,y:240,mau:C,c:150,v:'Trang Nhận|Khách Tết'},{t:14.9,y:610,mau:V,c:72,k:'nho',v:'500.000đ cho 3 nơi đầu'},{t:15.3,y:710,mau:C,c:54,k:'nho',v:'Ưng bản nháp mới trả tiền'},{t:15.7,y:790,mau:C,c:54,k:'nho',v:'Nhắn mình chữ “TẾT”'}]};
