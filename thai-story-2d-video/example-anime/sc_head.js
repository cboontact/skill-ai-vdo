const VIO='#5f34a0',GRN='#1f7a5a',SEA='#0f6aa8',TEA='#0e7f86',MAG='#b0287e',ORA='#c25a12';
const up1=(t,t0,d=.4)=>ss((t-t0)/d);
const ring=(x,y,r,k,c='#ffdd57')=>{if(k>0)at0(x,y,k,()=>{g.beginPath();g.arc(0,0,r,0,7);g.strokeStyle='#0c1420';g.lineWidth=20;g.stroke();g.strokeStyle=c;g.lineWidth=11;g.stroke()})};
const veil1=(k,c='4,2,18')=>{if(k>0){g.fillStyle=`rgba(${c},${k})`;g.fillRect(-300,-300,1800,2800)}};
// falling through rings of light
const fall=(t,sp=1,x=540,y=800)=>{qbg(t,2,2);for(let i=0;i<11;i++){const u=((t*.42*sp+i/11)%1),r=40+u*u*1300;g.beginPath();for(let j=0;j<=40;j++){const A=j*.15708;g.lineTo(x+Math.cos(A)*r*(1+.06*Math.sin(A*5+i*2+t*2)),y+Math.sin(A)*r*(1+.06*Math.cos(A*4+i)))}g.strokeStyle=['rgba(55,224,255,','rgba(255,79,184,','rgba(255,178,74,'][i%3]+(u*.75)+')';g.lineWidth=8+u*46;g.stroke()}for(let i=0;i<26;i++){const u=(t*.9*sp+rnd(i))%1,A=i*2.4,r=60+u*u*1200;path(`M${x+Math.cos(A)*r} ${y+Math.sin(A)*r} L${x+Math.cos(A)*r*1.12} ${y+Math.sin(A)*r*1.12}`,null,`rgba(255,255,255,${u*.7})`,3+u*7)}glow(x,y,260,'255,255,255',.75)};
const shrinkRings=(x,y,t,k,c='255,90,90')=>{if(k>0&&k<1)for(let i=0;i<3;i++){const u=cl(k*1.3-i*.15);g.beginPath();g.arc(x,y,Math.max(1,300*(1-u)),0,7);g.strokeStyle=`rgba(${c},${.9*(1-u)})`;g.lineWidth=14;g.stroke()}};
const dust=(x,y,t,k,n=46,c='#8a6a58')=>{if(k>0&&k<1)for(let i=0;i<n;i++){const u=cl(k*1.6-rnd(i)*.6);if(u>0&&u<1){const X=x+(rnd(i+5)-.5)*170+u*(160+rnd(i+9)*190),Y=y-rnd(i+2)*480-u*(60+rnd(i+7)*150);al(1-u,()=>at0(X,Y,1,()=>rr(-8,-8,16,16,3,c),u*5+i))}}};
const eoo=x=>1-(1-cl(x))**4;
const pan=(x0,w,fn)=>{g.save();g.beginPath();g.rect(x0,-300,w,2800);g.clip();fn();g.restore()};
const rays=(x,y,t,c='255,230,170',a=.12)=>{for(let i=0;i<14;i++){const A=i*.4488+t*.1;poly([[x,y],[x+Math.cos(A)*1700,y+Math.sin(A)*1700],[x+Math.cos(A+.2)*1700,y+Math.sin(A+.2)*1700]],`rgba(${c},${a})`)}};
const sway=(t,a=.3,w=8)=>Math.sin(t*w)*a;
const clipR=(x,y,w,h,fn)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();fn();g.restore()};
const halfs=(x,y,s,A,B)=>{g.save();g.beginPath();g.rect(x-900,-300,900,2800);g.clip();A(x,y,s);g.restore();g.save();g.beginPath();g.rect(x,-300,900,2800);g.clip();B(x,y,s);g.restore()};
const hrt=(x,y,s,t,c)=>{heart(x,y,s*(1+.07*Math.sin(t*6)),c)};
// shots with a short dissolve: [[from, u=>draw, seconds of dissolve]]
const SHO=(t,Q)=>{for(let i=0;i<Q.length;i++){const z=i?up1(t,Q[i][0],Q[i][2]||.28):1,n=Q[i+1]?up1(t,Q[i+1][0],Q[i+1][2]||.28):0;if(z>0&&n<1)al(z,()=>Q[i][1](t-Q[i][0]))}};
const LB=(s,t,a,b,bg,z=96,fg='#fff')=>{const k=since(t,a)*(b<90?off(t,b):1);if(k>0)L(s,k,bg,z,fg)};
const NVY='#1c2a6a',RDD='#c4222e',PUR='#6a2a9a',INKB='#241c3a';
const blueN=(t,n=60)=>{gradB(['#0a1440','#1c4488','#4a90b8'],{st:n,t});for(let i=0;i<4;i++)ell((i*330+t*16)%1500-200,520+(i%2)*260,230,40,'rgba(150,200,240,.13)')};
const closeH=(x,y,s,F,t,o)=>F(x,y+446*s,s,t,{noshadow:1,...o});
// anime caption tag: slanted bar with outlined words, clear of the app's tabs
const L=(s,k,bg,z=96,fg='#fff')=>hud(()=>{let q=Math.min(118,z*1.16);const w0=tw(s,q);if(w0>700)q*=700/w0;const w=tw(s,q);g.save();g.translate(490-(1-Math.min(1,k))*900,352);g.scale(k>1?k:1,k>1?k:1);g.transform(1,0,-.16,1,0,0);g.fillStyle='#12101c';g.fillRect(-w/2-44,-q*.72,w+88,q*1.44);g.fillStyle=bg;g.fillRect(-w/2-34,-q*.72+9,w+68,q*1.44-18);g.fillStyle='rgba(255,255,255,.22)';g.fillRect(-w/2-34,-q*.72+9,w+68,q*.3);txt(s,0,q*.36,q,fg,'center','#12101c',q*.16);g.restore()});
const windL=(x,y,t,k,c='190,255,220',n=5)=>{for(let i=0;i<n;i++){const A=t*2.4+i*1.257,r=130+i*46;g.beginPath();for(let j=0;j<=26;j++){const B=A+j*.12;g.lineTo(x+Math.cos(B)*r*1.25,y+Math.sin(B)*r*.8)}g.strokeStyle=`rgba(${c},${.75*k})`;g.lineWidth=11-i;g.lineCap='round';g.stroke()}};
// clip 30 helpers
const HOLD={la:[.12,.75],ra:[.12,.75]};
const moteL=(x,y,t,k,c='255,230,150',n=22,w=300,h=620)=>{for(let i=0;i<n;i++){const u=(t*(.16+rnd(i)*.16)+rnd(i+5))%1;circ(x+(rnd(i+2)-.5)*2*w+Math.sin(t*1.6+i)*24,y-u*h,3+rnd(i+8)*7,`rgba(${c},${k*Math.sin(u*3.14)})`)}};
const whisp=(t,k,pts,c=SHV)=>{for(let j=0;j<4;j++){g.beginPath();for(let i=0;i<=46;i++){const u=i/46*k,n=pts.length-1,a=Math.min(n-1,Math.floor(u*n)),f=u*n-a,p0=pts[Math.max(0,a-1)],p1=pts[a],p2=pts[a+1],p3=pts[Math.min(n,a+2)],CR9=i=>.5*(2*p1[i]+(p2[i]-p0[i])*f+(2*p0[i]-5*p1[i]+4*p2[i]-p3[i])*f*f+(3*p1[i]-p0[i]-3*p2[i]+p3[i])*f*f*f),X=CR9(0),Y=CR9(1);g.lineTo(X+Math.sin(u*9+t*3+j*1.5)*(16+j*13),Y+Math.cos(u*8+t*2.4+j*2)*(18+j*12))}g.strokeStyle=j%2?`rgba(${c},.75)`:'rgba(25,18,40,.92)';g.lineWidth=j%2?7:22-j*3;g.lineCap='round';g.stroke()}};
const goldB=(x,y,n,k,s=1,sd=0)=>{for(let i=0;i<n;i++){const A=-2.8+rnd(i+sd)*2.6,v=300+rnd(i+sd+4)*520,X=x+Math.cos(A)*v*k*s,Y=y+(Math.sin(A)*v*k+620*k*k)*s,r=(9+rnd(i+sd+8)*15)*(1-k*.6);circ(X,Y,r+3,'#a86a12');circ(X,Y,r,'#ffd24a');circ(X-r*.3,Y-r*.3,r*.3,'#fff6c8')}};
// clip 31 helpers
const PNK='#a03a78',GEMC=['#7a3ac8','#1f62c0','#c4222e','#c25a12','#1f7a4a','#9a7410'];
const rockF=(y,c,d,s=1)=>{path(`M-300 ${y+20} Q100 ${y-50} 420 ${y} T1000 ${y-10} T1500 ${y+10} V2400 H-300 Z`,c);for(let i=0;i<9;i++)ell(-60+i*150+rnd(i+s)*60,y+70+rnd(i+s+3)*240,60+rnd(i+s+6)*50,16,d)};
const orbO=(x,y,r,t,k=1)=>at0(x,y,r/100,()=>{glow(0,0,230,GMR[0],.6*k);circ(0,0,104,LQ);circ(0,0,97,'#9aa0b0');g.save();g.beginPath();g.arc(0,0,97,0,7);g.clip();ell(30,40,90,80,'#767c90');for(let i=-2;i<3;i++)path(`M-100 ${i*34} Q0 ${i*34+26} 100 ${i*34}`,null,'#565c70',6);path('M-60 -100 Q-10 0 -60 100 M60 -100 Q10 0 60 100',null,'#565c70',6);g.restore();circ(0,0,40*k+.1,LQ);if(k>.1)gemG(0,0,0,30*k,t);path('M-62 -56 Q-40 -78 -12 -84',null,'#e8ecf4',9)},Math.sin(t*1.3)*.12);
const shok=(x,y,k,c,R=900)=>{if(k>0&&k<1)for(let i=0;i<3;i++){const u=cl(k*1.25-i*.12);if(u>0&&u<1){g.beginPath();g.arc(x,y,R*u,0,7);g.strokeStyle=`rgba(${c},${.85*(1-u)})`;g.lineWidth=30*(1-u)+4;g.stroke()}}};
const sixR=(x,y,R,r,t,k=1,q=0)=>{for(let i=0;i<6;i++){const A=-1.571+i*1.0472+q,z=cl(k*6-i);if(z>0)gemG(i,x+Math.cos(A)*R,y+Math.sin(A)*R*.9+Math.sin(t*2+i)*8,r*eoo(z),t)}};
const liq=(t,k,pts,w=34,c='#e0182c')=>{const Q=n=>{g.beginPath();for(let i=0;i<=50;i++){const u=i/50*k,m=pts.length-1,a=Math.min(m-1,Math.floor(u*m)),f=u*m-a,p=pts[a],q=pts[a+1],e=f*f*(3-2*f),X=mix(p[0],q[0],f)+Math.sin(i*.42+t*4)*16,Y=mix(p[1],q[1],e)+Math.cos(i*.36+t*3.4)*18;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.lineCap='round';g.lineJoin='round';g.strokeStyle=['#3a0410',c,'#ff8a8a'][n];g.lineWidth=[w+12,w,w*.24][n];g.stroke()};if(k>.01){for(const n of[0,1,2])Q(n);const e=pts[Math.min(pts.length-1,Math.round(k*(pts.length-1)))];glow(e[0],e[1],160,GMR[2],.6)}};
const bubb=(x,y,r)=>{circ(x,y,r,'rgba(210,240,255,.28)');g.beginPath();g.arc(x,y,r,0,7);g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=5;g.stroke();g.beginPath();g.arc(x,y,r*.72,3.5,4.6);g.strokeStyle='#ffc0e8';g.lineWidth=6;g.stroke();circ(x+r*.35,y+r*.35,r*.12,'#fff')};
const bull=(x,y,s=1)=>at0(x,y,s,()=>{path('M-46 -16 H16 Q46 -12 50 0 Q46 12 16 16 H-46 Z','#d8a848',LQ,5);path('M-26 -16 V16',null,'#8a6420',6);for(let i=0;i<3;i++)path(`M${-70-i*8} ${-14+i*14} h-50`,null,'rgba(255,255,255,.7)',5)});
const doorS=(x,y,r,t,fn)=>{glow(x,y,r*1.7,GMR[1],.7);g.save();g.beginPath();g.ellipse(x,y,r*.72,r,0,0,7);g.clip();fn();g.restore();for(let i=0;i<3;i++){g.beginPath();g.ellipse(x,y,r*.72+i*12,r+i*12+6*Math.sin(t*5+i),0,0,7);g.strokeStyle=['#dff4ff','#5ab0ff','rgba(70,130,255,.5)'][i];g.lineWidth=12-i*3;g.stroke()}};
const rain31=t=>{for(let i=0;i<40;i++){const X=rnd(i)*1200-60,Y=(rnd(i+3)*1900+t*1300)%1900;path(`M${X} ${Y} l-10 46`,null,'rgba(200,230,240,.35)',4)}};
// clip 32 helpers
const LIM='#3d7a12',HOTP='#c01a7a';
const noClock=(x,y,s,t,k)=>at0(x,y,s,()=>{const m=k;path(`M-170 0 C-170 -230 170 -230 170 0 C170 ${90+m*120} ${120} ${170+m*200} 60 ${160+m*60} C30 ${160+m*220} -20 ${170+m*250} -50 ${165+m*70} C-120 ${160+m*150} -170 ${100+m*100} -170 0 Z`,'#e8b23a',LQ,10);path(`M-132 0 C-132 -176 132 -176 132 0 C132 ${80+m*70} 60 ${130+m*70} 0 130 C-70 ${130+m*50} -132 ${80+m*50} -132 0 Z`,'#fffaf0');for(let i=0;i<12;i++){const A=i*.5236;rr(Math.cos(A)*104-5,Math.sin(A)*100-5+m*Math.max(0,Math.sin(A))*60,10,10,4,LQ)}path(`M0 0 Q${20*m} ${-40} ${10+m*30} ${-86+m*150} M0 0 Q40 ${10+m*20} ${64} ${20+m*70}`,null,LQ,11)});
const manyS=(L,Y,s,t,o)=>L.forEach(([F,X,k],i)=>F(X,Y,s*(k||1),t+i,typeof o=='function'?o(i):o));
const tower=(x,y,s,c,d)=>at0(x,y,s,()=>{path('M-70 0 L-50 -420 L0 -520 L50 -420 L70 0 Z',c,LQ,7);for(let i=0;i<4;i++)rr(-16,-390+i*92,32,50,14,d)});
const tinyP=(L,y,s,t,o={})=>L.forEach(([F,X],i)=>F(X,y,s,t+i*.7,typeof o=='function'?o(i):o));
// clip 38 helpers
const SKB='#1d5fa0',FOR='#2a7a46';
const pageB=(t,fn)=>{gradB(['#3a2414','#7a4a24','#d8a058']);path('M-60 470 Q260 400 540 470 Q820 400 1140 470 V1420 Q820 1350 540 1420 Q260 1350 -60 1420 Z','#f4e4bc',LQ,10);path('M540 470 V1420',null,'#b89058',9);for(const q of[-1,1])for(let i=0;i<3;i++)path(`M${540+q*600} ${1440+i*14} Q${540+q*280} ${1370+i*14} 540 ${1438+i*14}`,null,'#a87a44',5);fn&&fn()};
const lnsB=(x,y,w,n)=>{for(let i=0;i<n;i++)rr(x,y+i*46,w-(i==n-1?w*.4:0)-(i%3)*14,9,4,'#a8885a')};
