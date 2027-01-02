// ---- clip 54
const RDMQ={sh:'#1a040a',k:.5,rim:'#ffb0a0',x:1};
const crdQ=(t,u,C,S=['#14141c','#4a1420','#c8303a'])=>{sky(S);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');C.forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})};
const phoQ=(x,y,s,r,q,fn)=>at0(x,y,s,()=>{g.fillStyle='#fff';g.fillRect(-170,-190,340,400);g.save();g.beginPath();g.rect(-146,-166,292,300);g.clip();sky(q);fn();g.restore();g.strokeStyle=IK;g.lineWidth=7;g.strokeRect(-170,-190,340,400)},r);
