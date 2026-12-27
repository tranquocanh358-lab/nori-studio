const N='#2b1710',L='#cfe37a',S='#9fd0e6',H='#ff8fb0',man=[{t:0,a:'a0'},{t:3.75,a:'a1'},{t:4.5,a:'a2'},{t:5.25,a:'a3'}];
for(let i=0;i<=8;i++)man.push({t:6.75+i/30,a:'mo'+i});man.push({t:8.1,a:'tang'},{t:10.1,a:'xong'},{t:12.75,a:'a3'});
window.DU_AN={dai:16,anh:'anh/cafe/',may:'#d9dade',cham:H,ghi:'Demo app, not a real café',thanh:n=>/^(mo[2-8]|tang|xong)$/.test(n)?{nen:'#8a8078',chu:'#fff'}:{nen:'#faf6f0',chu:N},
 vao:{x:9,y:-14,rx:.5,ry:2.4,rz:-.5},
 canh:[{t:0,nen:L,ghi:N,may:{y:-6,s:1.62,rx:-.12,ry:.36,rz:-.1}},{t:3.1,nen:N,may:{y:-5.2,s:1.98,rx:-.05,ry:-.28,rz:.04}},{t:6.6,nen:S,ghi:N,may:{y:-3.9,s:1.72,rx:.03,ry:.26,rz:-.04}},{t:9.6,nen:H,ghi:N,may:{y:-3.9,s:1.72,rx:-.04,ry:-.24,rz:.03}},{t:12.6,nen:L,ghi:N,may:{x:-1.7,y:-7.4,s:1.5,rx:-.14,ry:.44,rz:-.1}}],
 man,cham_tay:[{t:3.7,x:340,y:425},{t:4.45,x:340,y:532},{t:5.2,x:340,y:319},{t:8.05,x:353,y:278},{t:10.05,x:195,y:749}],
 manh:[0,1,2].map((n,i)=>({a:'mon'+n,w:[7,6.4,7.4][i],cong:.05,t:.35+i*.42,d:2.5,vong:3,tu:[[9,1,5],[-10,3,3],[8,-9,8]][i],toi:[[-8,-12,10],[9,-11,7],[-10,-4,13]][i],q0:[-.4,.6,-.5],q1:[1.8,-1.4,[1.6,-1.9,1.2][i]]}))
  .concat([3,4,1].map((n,i)=>({a:'mon'+n,w:6,cong:.03,t:12.75+i*.14,d:9,dung:1,tu:[-1.7,-6,1],toi:[[2.2,-2.6,2.4],[2.6,-5.1,3.2],[2,-7.6,4]][i],q0:[.8,-1.2,-1],q1:[-.08,[-.25,-.18,-.3][i],[-.08,.06,-.05][i]]}))),
 chu:[{t:-1,den:3.1,y:250,mau:N,c:158,v:'You built|the app.'},{t:3.2,den:6.6,y:250,mau:'#fff',v:'Now show|it working.'},{t:6.7,den:9.6,y:250,mau:N,v:'Every tap,|every screen.'},{t:9.7,den:12.6,y:250,mau:N,v:'Ready for|launch day.'},
  {t:12.75,y:230,mau:N,c:150,v:'App launch|videos'},{t:13.2,y:560,mau:N,c:74,k:'nho',v:'From your screenshots'},{t:13.5,y:660,mau:N,c:56,k:'nho',v:'Vertical, ready to post'}]};
