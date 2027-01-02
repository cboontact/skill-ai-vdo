// ---- clip 50
const ZMB={sh:'#0a2414',k:.5,rim:'#d8f08a',x:1};
const crdQ=(t,u,C)=>{sky(['#2a3a2a','#6a8a4a','#e8e8a0']);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');C.forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})};
const mistZ=(t,n=8,c='170,220,110')=>{for(let i=0;i<n;i++){const v=(t*.16+rnd(i))%1;ell(rnd(i+3)*1080+Math.sin(t+i)*60,1650-v*900,150+v*160,60+v*50,`rgba(${c},${.22*Math.sin(v*3.14)})`)}};
