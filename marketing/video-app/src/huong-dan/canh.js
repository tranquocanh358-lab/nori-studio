// Kịch bản: mọi thứ theo giây, 120 nhịp/phút (1 nhịp = .5 giây). Toạ độ tính theo điểm ảnh của trang (rộng 390), 0,0 là góc trên trái trang.
const TEN='Nhà Thơm Cô Hạnh',KHU='Quận 7',G1='1100000',G2='2300000';
const go=(o,s,t,L)=>[...s].map((c,i)=>({t:t+L[i],o,c,i}));
const deu=(n,d,x=[])=>{let a=0;return[...Array(n)].map((_,i)=>{const r=a;a+=d*(x.includes(i)?2:1);return r})};
const PHIM=[...go('ten',TEN,3,deu(16,.125,[3,8])),...go('khu',KHU,8.25,deu(6,.125)),...go('g1',G1,12.25,deu(7,.125)),...go('g2',G2,13.75,deu(7,.125))];
// bấm chuột: x,y trên trang; viec: điều xảy ra
const BAM=[{t:2.5,x:150,y:150,v:'ten'},{t:6,x:214,y:216,v:'b1'},{t:9.5,x:236,y:216,v:'b2'},{t:13.5,x:292,y:150,v:'g2'},{t:15,x:236,y:216,v:'b3'},
 {t:18,x:62,y:146,v:'vang'},{t:19,x:330,y:146,v:'hong'},{t:19.5,x:152,y:146,v:'xanh'},{t:20,x:240,y:146,v:'troi'},{t:21,x:236,y:216,v:'b4'},{t:28,x:0,y:0,v:'ket'}];
// con trỏ: tới nơi lúc t, mất d giây, cong c
const TRO=[{t:0,x:470,y:560},{t:2.35,d:1.5,x:150,y:150,c:-90},{t:3.3,d:.55,x:338,y:186,c:-18},{t:5.85,d:.6,x:214,y:216,c:20},{t:6.9,d:.7,x:330,y:300,c:-20},{t:8.2,d:.6,x:330,y:176,c:-16},{t:9.38,d:.5,x:236,y:216,c:-20},{t:10.6,d:.8,x:60,y:300,c:24},{t:12,d:.7,x:120,y:194,c:20},{t:13.4,d:.36,x:292,y:152,c:-16},{t:13.85,d:.3,x:338,y:192,c:10},{t:14.88,d:.4,x:236,y:216,c:14},
 {t:16.4,d:.9,x:300,y:330,c:-30},{t:17.8,d:.9,x:62,y:146,c:-40},{t:18.9,d:.4,x:330,y:146,c:-34},{t:19.44,d:.3,x:152,y:146,c:22},{t:19.94,d:.26,x:240,y:146,c:-14},{t:20.85,d:.5,x:236,y:216,c:14},{t:22.2,d:.9,x:352,y:420,c:-20},{t:24,d:.6,x:214,y:404,c:14},{t:25.6,d:.7,x:300,y:470,c:-20}];
// máy quay: từ lúc t, trong d giây, tới tâm x,y phóng s nghiêng rx ry rz; cy: tâm nằm ở đâu trên khung; lui: lùi ra giữa đường; tr: trôi tiếp mỗi giây
const RONG={x:195,y:300,s:1.93,cy:1010};
const MAY=[{t:0,d:0,...RONG,s:1.86,rx:9,ry:-19,rz:1.5,tr:{s:.045,ry:3}},
 {t:1.9,d:.9,x:150,y:178,s:3.5,rx:5,ry:-9,rz:1,cy:760,tr:{s:.05}},{t:3.25,d:2.1,x:205,y:262,s:2.72,rx:2,ry:7,rz:-.6,cy:860,em:1,tr:{ry:2}},
 {t:6.06,d:.62,x:188,y:560,s:4.3,rx:-5,ry:13,rz:-1.6,cy:1070,lui:.12,tr:{x:14,s:.1,ry:-4}},
 {t:7.2,d:.8,...RONG,rx:7,ry:17,rz:-1.4,tr:{ry:-3,s:.03}},{t:8.02,d:.55,x:172,y:172,s:3.5,rx:3,ry:8,rz:-.6,cy:800,tr:{s:.05,ry:-3}},
 {t:9.56,d:.62,x:232,y:478,s:3.95,rx:4,ry:-13,rz:1.6,cy:1000,lui:.12,tr:{x:10,s:.12,ry:5}},
 {t:10.7,d:.8,...RONG,rx:7,ry:-17,rz:1.4,tr:{ry:3,s:.03}},{t:11.55,d:.6,x:188,y:176,s:2.98,rx:3,ry:-9,rz:.8,cy:800,tr:{s:.05,ry:2}},{t:13.3,d:.5,x:197,y:178,s:2.86,rx:3,ry:8,rz:-.7,cy:800,tr:{ry:2,s:.05}},
 {t:15.06,d:.62,x:262,y:548,s:4.1,rx:-3,ry:-12,rz:1.4,cy:1010,lui:.12,tr:{x:-12,s:.1,ry:5}},
 {t:16.1,d:.8,...RONG,rx:7,ry:14,rz:-1.2,tr:{ry:-4,s:.04}},{t:16.95,d:1,x:193,y:160,s:2.92,rx:4,ry:9,rz:-1,cy:840,tr:{s:.16,x:-6}},
 {t:18.02,d:.75,x:195,y:330,s:2.05,rx:6,ry:-12,rz:1.2,cy:985,ra:1,tr:{ry:8,s:.02}},
 {t:20.35,d:.55,x:205,y:215,s:2.9,rx:3,ry:5,rz:-.5,cy:860,tr:{s:.04}},{t:21.02,d:.95,x:195,y:347,s:2.77,rx:0,ry:0,rz:0,cy:960,tr:{}},
 {t:23.1,d:.9,x:203,y:330,s:2.9,rx:5,ry:-10,rz:1.2,cy:900,tr:{ry:6,s:.05}},{t:24.7,d:.9,x:195,y:347,s:2.77,rx:0,ry:0,rz:0,cy:960,tr:{}},
 {t:26,d:1,x:195,y:330,s:1.66,rx:7,ry:-14,rz:1.3,cy:1585,tr:{ry:2.5}}];
// cuộn trang
const CUON=[{t:0,y:0},{t:23.05,d:.95,y:600},{t:24.55,d:1,y:925},{t:25.75,d:.95,y:0}];
// chữ lớn đặt trong cảnh, phía trên cửa sổ
const CHU=[{t:-1,den:1.72,v:'Xem thử trang web|trong 4 bước',c:42},{t:1.78,den:3.3,v:'<em>1</em> Gõ tên tiệm',c:58},{t:7.3,den:9.4,v:'<em>2</em> Điền khu vực',c:55},{t:10.8,den:13.2,v:'<em>3</em> Điền giá',c:58},{t:16.2,den:18,v:'<em>4</em> Chọn màu',c:58},{t:26.45,den:99,v:'Tới lượt|tiệm của bạn',c:60,m:1}];
// đèn: từ ảnh nào sang ảnh nào, sóng sáng lan từ đâu (toạ độ trên ảnh 0..1)
const DEN=[{t:3.42,a:0,b:1,u:.63,v:.13,k:'bien'},{t:6.12,a:1,b:2,u:.33,v:.70},{t:9.64,a:2,b:3,u:.55,v:.46},{t:15.12,a:3,b:4,u:.72,v:.68},{t:18,a:4,b:5,u:.1,v:-.5,k:'ngay'}];
const DAI=30,BAY=.42;
if(typeof module!=='undefined')module.exports={PHIM,BAM,TRO,MAY,CUON,CHU,DEN,DAI,BAY};
