// Thử mọi đường trả lời bằng cách bấm thật. node thu.js
const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:360,height:740}}),U='file://'+path.resolve(__dirname,'../index.html'),dem={},L=[];
p.on('pageerror',e=>L.push('JS '+e.message));await p.goto(U);
const r=await p.evaluate(()=>{const C=TRAM.CAU.map(q=>q[2].map(o=>o[0])),dem={},L=[],$=s=>document.querySelector(s);let n=0;
 for(const a of C[0])for(const q of C[1])for(const m of C[2])for(const d of C[3])for(const t of['0','1000','20000','70000','500000']){
  $('#lai')?$('#lai').click():$('#chay').click();for(const v of[a,q,m,d]){$(`.chon [data-v="${v}"]`).click()}
  const con=!$('#f').hidden;if(con){if(t=='0')$('.chon [data-v="0"]').click();else{$('#t').value=t;$('#t').oninput();$('#xong').click()}}
  if($('#kq').hidden){L.push('không ra kết quả '+[a,q,m,d,t]);continue}
  const T=$('#kq h2').textContent,mua=!!$('#mua'),hh=/hoa hồng/.test($('#kq').textContent),x=document.body.innerText;n++;dem[T]=(dem[T]||0)+1;
  if(/đừng|không nên|chưa nên/i.test(T)==mua)L.push('nút sai '+T+[a,q,m,d,t]);if(mua&&!hh)L.push('thiếu nhãn');if(/NaN|undefined|Infinity/.test(x))L.push('chữ hỏng '+[a,q,m,d,t]);if(document.documentElement.scrollWidth>innerWidth)L.push('tràn '+[a,q,m,d,t]);
  if(!con&&t!='0'){} }
 return{n,dem,L}});
console.log(r.n,r.dem,[...r.L,...L].slice(0,10));
for(const c of['1k-co-khong-nhan','10k-co-can-sheet-0','1k-co-can-email-20000','10k-co-can-sheet-70000','1k-khong-khong-email']){await p.goto(U+'?ca='+c);console.log(c,'|',await p.textContent('#kq h2'),'|',await p.textContent('.tinh'))}
await b.close()})()
