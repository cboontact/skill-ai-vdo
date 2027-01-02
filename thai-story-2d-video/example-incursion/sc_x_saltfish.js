// ---- clip 62
const V2=(s,t,a,b)=>{const k=since(t,a)*off(t,b);if(k>0)hud(()=>at0(480,500,k,()=>{txt(s,0,0,fit(s,800,190),'#ffe23a','center',INK,40)}))};
const kf=(a,b,t,p,q)=>mix(a,b,ss((t-p)/(q-p)));
const CRI='#b8202e',JAD_y='#14786a',PLM='#6a2a7a',AMB='#b8641a',BLU2='#1f5ab0';
const nm=(s,x,y,k,bg,z=54)=>{if(k>0)hud(()=>pill(x,y,s,z,bg,'#fff',k))};
const beamL=(x,w,a=.5,c='255,240,180')=>{const q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},${a*.35})`);poly([[x-w*.5,-200],[x+w*.5,-200],[x+w*1.2,1300],[x-w*1.2,1300]],q)};
const OUT=[-1.45,-.1],UPA=[-2.5,-.2],FWD=[-.5,-1.9],HUG=[-.1,1.75],MTH=[.25,2.5];
// figure lying on its back, head to the left; x,y = middle of the body
const lieF=(F,x,y,s,t,o={})=>at0(x,y,1,()=>F(0,250*s,s,t,{noshadow:1,...o}),-1.5708);
const sidF=(F,x,y,s,t,r,o={})=>at0(x,y,1,()=>F(0,0,s,t,{noshadow:1,...o}),r);
// fire inside a chest
const coreF=(x,y,s,t,k=1)=>{if(k>0){glow(x,y-290*s,300*s*k,EMB,.85);at0(x,y-268*s,s*.55*k,()=>{fireU(0,40,1,t)})}};
const caveD=(t,c)=>{gradB(c||['#1a1030','#4a1c3c','#a8402e']);for(let i=0;i<6;i++){const X=-20+i*220;path(`M${X-90} -200 L${X+Math.sin(i)*30} ${360+rnd(i)*170} L${X+90} -200 Z`,'#160c26')}for(let i=0;i<4;i++){const X=60+i*320;path(`M${X-50} 1200 L${X-34} 300 H${X+34} L${X+50} 1200 Z`,'#2a1838',LKL,6)}ground2(1165,'#3a1c38','#120a1c')};
const chainS=(x0,y0,x1,y1,k=1)=>{for(let i=0;i<=11;i++){const u=i/11;if(u<=k)at0(mix(x0,x1,u),mix(y0,y1,u)+Math.sin(u*3.14)*40,1,()=>{ell(0,0,26,15,LKL);ell(0,0,20,10,'#b8a060');ell(0,0,10,4,LKL)},Math.atan2(y1-y0,x1-x0)+(i%2?.5:-.2))}};
const throneD=(x,y,s)=>at0(x,y,s,()=>{path('M-190 0 V-430 Q-180 -560 -90 -600 L0 -690 L90 -600 Q180 -560 190 -430 V0 Z','#241430',LKL,9);path('M-130 -20 V-420 Q-110 -510 0 -580 Q110 -510 130 -420 V-20 Z','#7a1424',LKL,6);for(const q of[-1,1]){rr(q*200-44,-250,88,250,14,LKL);rr(q*200-37,-243,74,240,11,'#3a2048');circ(q*200,-262,34,LKL);circ(q*200,-262,27,'#f0b83a')}});
const thkT=(s,z=70,c=LKL)=>()=>txt(s,0,z*.34,z,c,'center');
const two62=(A,B,s,t,a={},b={},xa=290,xb=790,y=1250)=>{A(xa,y,s,t,a);B(xb,y,s,t+1,b)};
const qm=(x,y,t,s=1,c='#ffe06a')=>at0(x,y+Math.sin(t*4)*10,s,()=>txt('?',0,60,190,c,'center',LKL,30),Math.sin(t*3)*.15);
const dropW=(t,x=540,n=12)=>{for(let i=0;i<n;i++){const u=(t*.9+i/n)%1;circ(x+(rnd(i)-.5)*190,880+u*330,7,`rgba(200,240,255,${1-u})`)}};
const vortD=(x,y,t,k,c='150,40,220')=>{for(let i=0;i<7;i++){const A=t*2.6+i*.9,r=(150+i*34)*k;g.beginPath();for(let j=0;j<=30;j++){const B=A+j*.11;g.lineTo(x+Math.cos(B)*r,y+Math.sin(B)*r*1.05)}g.strokeStyle=i%2?`rgba(${c},.85)`:'rgba(24,8,44,.9)';g.lineWidth=(i%2?11:26)*k+.1;g.lineCap='round';g.stroke()}};
const fireS=(x0,y0,x1,y1,t,k,n=26)=>{for(let i=0;i<n;i++){const u=(t*.8+i/n)%1;if(u<k){const X=mix(x0,x1,u),Y=mix(y0,y1,u)-Math.sin(u*3.14)*130+Math.sin(t*5+i)*20,r=34*(1-Math.abs(u-.5));glow(X,Y,r*3.4,EMB,.5);circ(X,Y,r,i%3?'#ff8a3a':'#ffe06a')}}};
const mixA=(a,b,k)=>{k=cl(k);return[mix(a[0],b[0],k),mix(a[1],b[1],k)]};
const CMa=(A,B,k)=>A.map((c,i)=>CM(c,B[i],k));
const flmk2=(x,y,s)=>at0(x,y,s,()=>path('M0 -46 Q34 -10 0 30 Q-34 -10 0 -46 Z','#ff4a3a',LKL,5));
const dust2=(x,y,k)=>{if(k>0&&k<1)for(let i=0;i<16;i++){const A=i*.393;circ(x+Math.cos(A)*(60+k*150*rnd(i+1)),y+Math.sin(A)*(50+k*120*rnd(i+2))-k*80,9*(1-k)+1,['#ffe08a','#fff','#c8a0f0'][i%3])}};
// sitting on a step: upper body of the office worker, knees in front
const stF=(x,y,t,o={})=>{g.save();g.beginPath();g.rect(-300,-300,1800,y+205);g.clip();LTO(x,y+130,1.2,t,{bags:1,la:[.1,1],ra:[.1,1],...o});g.restore();for(const q of[-1,1]){path(`M${x+q*36} ${y-118} Q${x+q*86} ${y-130} ${x+q*74} ${y-70} L${x+q*70} ${y+84}`,null,LKL,54);path(`M${x+q*36} ${y-118} Q${x+q*86} ${y-130} ${x+q*74} ${y-70}`,null,'#34508a',42);path(`M${x+q*74} ${y-78} L${x+q*70} ${y+84}`,null,'#f0cbaa',40);rr(x+q*70-42,y+74,84,34,14,LKL);rr(x+q*70-37,y+78,74,24,11,'#2a2440')}path(`M${x-92} ${y-122} Q${x} ${y-96} ${x+92} ${y-122} L${x+96} ${y-90} Q${x} ${y-60} ${x-96} ${y-90} Z`,'#34508a',LKL,6)};
