// Phần sau của clip "23:40" (Trạm 0 Đồng, nghề dọn nhà). Khung 0 trùng khung cuối phim căn nhà: hình căn nhà trong trang nằm đúng chỗ căn nhà 3D.
// Chụp ảnh: node chup-don-nha.js <2 bản nháp phụ>. Phim căn nhà: marketing/trang-mau/don-nha/nguon/phim.py. Ghép: hau-ky.py cạnh file đó.
const N='#2B1916',V='#F7C643',man=[{t:0,a:'trang0'}];
for(let i=1;i<=48;i++)man.push({t:1.75+i/40,a:'gia'+i});
for(let i=1;i<=30;i++)man.push({t:4.1+i/36,a:'xuong'+i});
for(let i=1;i<=8;i++)man.push({t:4.95+i*.06,a:'go'+i});
man.push({t:5.6,a:'sdt'},{t:6,a:'nha'},{t:6.4,a:'tuan'},{t:7.3,a:'lich'},{t:9.7,a:'trang0'});
for(let i=1;i<=48;i++)man.push({t:11.6+i/40,a:'gia'+i});
const ngay='url(anh/don-nha/nen-ngay.jpg) center/cover',dem='url(anh/don-nha/nen-dem.jpg) center/cover';
window.DU_AN={dai:14.4,anh:'anh/don-nha/',may:'#2b2f33',cham:V,ghi:'',gio:'23:52',kieu:'mo',lac:.5,bong:.42,mau_deu:t=>t<1.7||[4,7,9.4].some(a=>t>a-.35&&t<a+1)?6:2,
 phong:{ten:'Be Vietnam Pro',css:'Be+Vietnam+Pro:wght@600;700',them:'.h{font-weight:700!important;letter-spacing:-.045em;line-height:1.14}.h.nho{line-height:1.35;font-weight:600!important;letter-spacing:-.02em}'},
 thanh:n=>n=='lich'?{nen:'#126A64',chu:'#fff',gio:'7:05'}:/^trang0/.test(n)||(+(n.match(/^gia(\d+)/)||[0,99])[1]<32)?{nen:V,chu:N}:{nen:/^(go|sdt|nha|tuan)/.test(n)||+(n.match(/^xuong(\d+)/)||[0,0])[1]>22?V:'#fff',chu:N},
 vao:{y:3.48,s:2.857,rx:-.01,ry:0,rz:0},vao_d:1.7,vao_ease:'io',
 canh:[{t:0,nen:ngay,may:{y:-4.4,s:1.9,rx:.02,ry:.24,rz:-.03},toi:{ry:-.08}},{t:4.1,nen:ngay,may:{y:-4.5,s:1.94,rx:-.03,ry:-.24,rz:.025},toi:{ry:.08}},{t:7.1,nen:ngay,may:{y:-4.5,s:1.9,rx:.02,ry:.18,rz:-.03},toi:{ry:-.06}},{t:9.5,nen:dem,may:{y:-6.1,z:.6,s:1.34,rx:-.06,ry:-.14,rz:.015},toi:{ry:.22,s:.05}}],
 man,cham_tay:[{t:1.7,x:200,y:600},{t:5.58,x:190,y:262},{t:5.98,x:190,y:370},{t:6.38,x:190,y:477},{t:6.85,x:190,y:558},{t:11.55,x:200,y:600}],
 manh:[0,1].map(i=>({a:'nhap'+i,w:4.5,t:9.9+i*.18,d:9,dung:1,cong:.05,tu:[0,-14,0],toi:[[-2.8,-6,-1.4],[2.8,-6,-1.4]][i],q0:[.6,0,0],q1:[-.05,[.3,-.3][i],[.1,-.1][i]]})),
 chu:[{t:1.1,den:4.05,y:225,mau:N,c:132,v:'Khách tự|xem giá'},{t:4.3,den:7.05,y:225,mau:N,c:132,v:'Tự chọn|tuần dọn'},{t:7.35,den:9.45,y:225,mau:N,c:132,v:'Sáng ra,|bạn gọi chốt'},
  {t:9.9,y:215,mau:'#fff',c:112,v:'Trang riêng|cho tiệm bạn'},{t:10.4,y:478,mau:V,c:112,v:'1.490.000đ'},{t:10.8,y:626,mau:'#fff',c:52,k:'nho',v:'Xem thử màn đầu, không tốn tiền'},{t:11.2,y:702,mau:'#fff',c:52,k:'nho',v:'Bấm link, gõ tên tiệm là thấy'}]};
