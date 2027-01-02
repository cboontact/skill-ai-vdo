// ---- clip 51
const ULR={sh:'#1a0a1a',k:.5,rim:'#ffb07a',x:1};
const crdQ=(t,u,C,S=['#3a1a24','#8a3a3a','#f0c08a'])=>{sky(S);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');C.forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})};
const wavU=(x0,y0,x1,y1,t,c='#ffb03a')=>{let d=`M${x0} ${y0}`;for(let i=1;i<=30;i++){const u=i/30;d+=` L${mix(x0,x1,u)} ${mix(y0,y1,u)+Math.sin(u*26-t*9)*34*Math.sin(u*3.14)}`}path(d,null,IK,18);path(d,null,c,9)};
