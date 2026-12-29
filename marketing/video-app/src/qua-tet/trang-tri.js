// Nếp giấy, nhũ và hoa mai. Seed cố định để các hạt không nhấp nháy.
function paint(index,frame){
 let seed=721
 const random=()=>((seed=1664525*seed+1013904223>>>0)/4294967296)
 const ctx=el('deco').getContext('2d')
 const t=frame/60
 const tau=2*Math.PI
 function flower(x,y,r,angle,soft){
   const tile=document.createElement('canvas'),s=Math.ceil(r*1.22)
   tile.width=tile.height=s*2
   const ctx=tile.getContext('2d')
   ctx.translate(s,s);ctx.rotate(angle)
   for(let k=0;k<5;k++){
     ctx.rotate(tau/5)
     ctx.beginPath();ctx.moveTo(0,0)
     ctx.bezierCurveTo(-.73*r,-.85*r,-.31*r,-1.14*r,0,-.94*r)
     ctx.bezierCurveTo(.37*r,-1.2*r,.68*r,-.46*r,0,0)
     const color=ctx.createLinearGradient(0,0,-.38*r,-r)
     color.addColorStop(0,'#f67905');color.addColorStop(.57,'#ffbe21');color.addColorStop(1,'#fff0a4')
     ctx.fillStyle=color;ctx.fill()
     ctx.strokeStyle='#fff3c474';ctx.lineWidth=1;ctx.stroke()
   }
   for(let k=0;k<15;k++){
     ctx.rotate(tau/15);let l=(.16+.2*random())*r
     ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(l,0)
     ctx.strokeStyle='#96300c';ctx.stroke()
     ctx.beginPath();ctx.arc(l,0,r*.034,0,tau);ctx.fillStyle='#a02a0d';ctx.fill()
   }
   const paper=el('deco').getContext('2d')
   paper.save();paper.filter='blur('+soft+'px)'
   paper.drawImage(tile,x-s,y-s);paper.restore()
 }
 for(let [x,y,r] of [[-243,210,437],[1180,1785,384]]){
   ctx.save();ctx.translate(x,y);ctx.scale(1,.96)
   for(let k=0;k<9;k++){
     ctx.beginPath();ctx.arc(0,0,r-k*27,0,tau)
     ctx.strokeStyle='rgba(255,198,86,'+(.10+random()*.21)+')'
     ctx.lineWidth=k===0?3:1.4;ctx.stroke()
   }
   ctx.restore()
 }
 for(let k=0;k<106;k++){
   const x=random()*1080,y=(random()*2000+2000-t*11)%2000,r=1+random()**5*13
   ctx.fillStyle='rgba(255,231,143,'+(.06+random()*.53)+')'
   ctx.beginPath();ctx.ellipse(x,y,r,r*.58,x,0,tau);ctx.fill()
 }
 for(const [x,y,r,d] of [[1056,143,129,1],[947,213,53,1],[38,1624,112,3],[114,1710,48,1],[1080,1250,83,6]]){
   flower(x,y+8*Math.sin(t),r,x+t*.04,d)
 }
 const c=el('grain').getContext('2d'),a=c.createImageData(540,960)
 for(let i=0;i<a.data.length;i+=4){a.data[i]=a.data[i+1]=a.data[i+2]=255*random();a.data[i+3]=255}
 c.putImageData(a,0,0)
}
