// ---- clip 52
const OCL={sh:'#0c1a2a',k:.5,rim:'#b8f0c0',x:1};
const crdQ=(t,u,C,S=['#1f4a34','#4a9a5a','#f0e0a0'])=>{sky(S);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');C.forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})};
const SPK=(x,y,s,t,o={})=>SPD(x,y,s,t,o);
const haQ=(x,y,t,u,s=1,c='#ffe86a')=>{for(let i=0;i<5;i++){const k=since(u,.08+i*.16);k>0&&at0(x+[-270,-90,120,280,20][i]*s,y+[0,-110,-40,90,130][i]*s+Math.sin(t*7+i)*12,k*s,()=>txt('ฮ่า',0,0,[130,170,120,150,110][i],c,'center',IK,26),[-.2,.1,-.08,.18,.05][i])}};
