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
const halfs=(x,y,s,A,B)=>{g.save();g.beginPath();g.rect(x-400,-300,400,2800);g.clip();A(x,y,s);g.restore();g.save();g.beginPath();g.rect(x,-300,400,2800);g.clip();B(x,y,s);g.restore()};
const hrt=(x,y,s,t,c)=>{heart(x,y,s*(1+.07*Math.sin(t*6)),c)};
// shots with a short dissolve: [[from, u=>draw, seconds of dissolve]]
const SHO=(t,Q)=>{for(let i=0;i<Q.length;i++){const z=i?up1(t,Q[i][0],Q[i][2]||.28):1,n=Q[i+1]?up1(t,Q[i+1][0],Q[i+1][2]||.28):0;if(z>0&&n<1)al(z,()=>Q[i][1](t-Q[i][0]))}};
const LB=(s,t,a,b,bg,z=96,fg='#fff')=>{const k=since(t,a)*(b<90?off(t,b):1);if(k>0)L(s,k,bg,z,fg)};
const NVY='#1c2a6a',RDD='#c4222e',PUR='#6a2a9a',INKB='#241c3a';
const blueN=(t,n=60)=>{gradB(['#0a1440','#1c4488','#4a90b8'],{st:n,t});for(let i=0;i<4;i++)ell((i*330+t*16)%1500-200,520+(i%2)*260,230,40,'rgba(150,200,240,.13)')};
const closeH=(x,y,s,F,t,o)=>F(x,y+446*s,s,t,{noshadow:1,...o});
// labels never wider than 800 px
const L=(s,k,bg,z=96,fg='#fff')=>{const w=tw(s,z)+z*1.3;lab(s,300,k,bg,fg,490,w>800?z*800/w:z)};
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
const S=[
// 1 sign here
t=>{const a=at(1,'ทุกอย่าง'),q=at(1,'ฟังดูดี'),b=at(1,'แต่คน'),d=at(1,'คือปีศาจ');
 SHO(t,[[0,u=>{gradB(['#3a0a1a','#8a1f28','#ffb060']);rays(540,900,t,'255,220,150',.14);const k=cl((t-.55)/1.1);CTR(540,880,2.1,t,{k});at0(mix(620,790,k),1150+Math.sin(t*14)*8*(k<1),1.6,()=>quil(),.2)}],
 [a-.1,u=>{gradB(['#1a2a7a','#5a4ac0','#ffb0c0']);rays(540,900,t,'255,240,180',.2);goldB(540,1200,34,((u*.7)%1),1.1);PTR(540,1430,1.25,t,{smile:1,wide:1,la:[-2.2,-.4],ra:[-2.2,-.4]});gem(230,760,90,'#5ae0ff',Math.sin(t*3)*.2);hrt(860,790,1.1,t,'#ff4f7a')}],
 [q-.1,u=>{gradB(['#1a2a7a','#5a4ac0','#ffb0c0']);PTR(330,1430,1.15,t,{smile:1,look:1});const k=eoo(u/.7);MES(mix(1200,760,k),1430,1.2,t,{smirk:1,la:[-1.35,-.1],lh:()=>at0(0,0,.75,()=>quil(),-.3)})}],
 [b-.1,u=>{const k=ss((t-d+.12)/.35);if(k<.5){gradB(['#120414','#4a0f2a','#a8302a']);MES(540,1980,2.1,t,{smirk:1,ang:1,pow:1,pc:'255,50,40',pw:'#ff2a1a'})}else{HEL2(t);glow(540,900,620,'255,120,40',.6);MEP(540,1960,2.0,t,{grin:1,ang:1});boom(540,900,700,cl((t-d)/.6))}}]]);
 LB('เซ็นตรงนี้!',t,.2,a-.1,RDM,160);LB('ได้ทุกอย่าง',t,a,q-.1,ORA,150);LB('ฟังดูดีใช่ไหม?',t,q,b-.1,NVY,132);LB('คือปีศาจ!',t,d,99,'#12060c',160,'#ffd24a')},
// 2 his name
t=>{const m=at(2,'เมฟิส'),j=at(2,'จ้าวนรก'),e=at(2,'ผู้กิน'),n=at(2,'เขาไม่ต้อง'),w=at(2,'แค่รอ'),s=at(2,'มีสปอยล์');
 SHO(t,[[0,u=>{HEL2(t);glow(540,860,620,'255,140,50',.55);MEP(540,1500,1.42,t,{smirk:1,la:[-.7,-.9],ra:[-.7,-.9]});flamesB(-60,1140,()=>1640,260,t,10)}],
 [e-.12,u=>{HEL2(t,'c');MEP(330,1470,1.3,t,{grin:1,ra:[-1.5,-.5]});for(let i=0;i<7;i++){const v=(t*.35+i/7)%1;SOL(mix(1100,520,v)+Math.sin(i*3)*40,mix(620+i*110,880,v),mix(.75,.15,v*v),t+i,['150,220,255','255,220,150','190,255,190'][i%3])}}],
 [n-.12,u=>{HEL2(t,'b');path('M300 1430 V760 L540 640 L780 760 V1430 Z','#3a0a18',LQ,10);path('M340 1430 V800 L540 700 L740 800 V1430 Z','#6a1424');MEP(540,1450,1.12,t,{smirk:1,shut:t<w,la:[-.5,-1.4],ra:[-.5,-1.4]});at0(850,1180,1,()=>{path('M-70 -120 H70 M-70 120 H70',null,LQ,26);path('M-70 -120 H70 M-70 120 H70',null,'#e8b23a',13);path('M-54 -112 Q-54 -30 -8 0 Q-54 30 -54 112 H54 Q54 30 8 0 Q54 -30 54 -112 Z','rgba(220,240,255,.45)',LQ,7);path('M-42 -60 Q0 -40 42 -60 Q30 -20 0 -2 Q-30 -20 -42 -60 Z','#ff7a3a');const h=cl(u/4);path(`M-46 108 Q0 ${100-60*h} 46 108 Z`,'#ff7a3a');path('M0 0 V100',null,'#ff7a3a',4)})}]]);
 LB('เมฟิสโต',t,m,e-.12,RDM,176,'#ffe08a');LB('กินวิญญาณ',t,e,n-.12,PLM,150);LB('ไม่ต้องใช้กำลัง',t,n+.05,w-.06,WIN,126);LB('แค่รอ...',t,w,s-.1,EMB,150);LB('มีสปอยล์!',t,s,99,RDM,150)},
// 3 any shape
t=>{const c=at(3,'คลุมผ้า'),v=at(3,'แต่เวลา'),a=at(3,'เป็นหนุ่ม'),b=at(3,'เป็นคุณยาย'),d=at(3,'หรือเป็น');
 SHO(t,[[0,u=>{HEL2(t);if(t<c){closeH(540,890,2.0,MEP,t,{smirk:1})}else{MEP(540,1450,1.35,t,{grin:1,la:[-1.2,-.3],ra:[-1.2,-.3]});ring(540,900,520,since(t,c),'#ff5a4a')}}],
 [v-.12,u=>{gradB(['#141c4a','#3a3a8a','#c87aa0'],{st:30,t});moon(850,560,70);town(0,1290,['#3a3a6a','#4a3a6a','#33406e'],['#241c44','#2a1c44'],'#ffd86a');rr(-300,1280,1800,900,0,'#2a2444');PTR(270,1440,.95,t,{sad:1,look:1});shadowM(760,1450,1.15,t,.92)}],
 [a-.12,u=>{gradB(['#0f3a3a','#1f7a6a','#ffd890']);rays(540,900,t,'255,255,220',.1);const q=t<b?0:t<d?1:2,T=[a,b,d][q],k=(t-T)/.45;[()=>MES(540,1450,1.32,t,{smirk:1,ra:[-1.1,-1]}),()=>GRM(540,1450,1.32,t,{smile:1,la:[-.4,-1.3],ra:[-.4,-1.3]}),()=>MJW(540,1450,1.32,t,{smile:1,pow:u>0&&Math.sin(t*3)>.2,pc:'255,50,40',pw:'#e01a1a',ra:[-1.3,-.6]})][q]();sparkL(540,900,k,26,'255,120,80');al(.35,()=>shadowM(890,1450,.72,t,.9))}]]);
 LB('ตัวจริง',t,.2,c-.06,RDM,160);LB('ผ้าคลุมสีเลือด',t,c,v-.12,WIN,130,'#ffd0a0');LB('ร่างไหนก็ได้',t,at(3,'จะมาใน'),a-.12,NVY,140);LB('หนุ่มใส่สูท',t,a,b-.06,'#1d1826',146);LB('คุณยายใจดี',t,b,d-.06,PLM,146);LB('คนที่ไว้ใจ!',t,d,99,RDM,150)},
// 4 the contract
t=>{const a=at(4,'ทำให้เขา'),s=at(4,'สัญญา'),p=at(4,'อ่านแล้ว'),b=at(4,'แต่คน'),w=at(4,'คือคน');
 SHO(t,[[0,u=>{HEL2(t,'c');const k=ss((t-a+.2)/1.1);MEP(540,1480,mix(.95,1.5,k),t,{grin:t>a,pow:t>a,pc:'255,220,60',pw:'#7a0610',la:[-1,-1.2],ra:[-1,-1.2]});for(let i=0;i<6;i++){const A=i*1.047+t*1.1,R=mix(430,250,k);SOL(540+Math.cos(A)*R,980+Math.sin(A)*R*.8,.5,t+i,['150,220,255','255,220,150'][i%2])}}],
 [s-.12,u=>{gradB(['#1f0c14','#5a2418','#e8a04a']);candR(t);for(let i=0;i<4;i++)CTR(170+i*245,1130+(i%2)*90,.72,t+i,{rot:-.2+i*.13});CTR(540,840,1.55,t,{})}],
 [p-.12,u=>{gradB(['#0f4a3a','#2f9a5a','#e8ffa0']);const h=t>b?ss((t-b)/.5):0;WZ2(270,1440,1.02,t,{smile:!h,wide:h>.5,glass:0});at0(700,960,1.15,()=>{CTR(0,0,1,t,{b:h});rr(-120,-176,240,24,6,'rgba(255,220,60,.55)');if(h<.4)txt('กำไร!',0,-20,96,'#1f7a3a','center','#fff',10);else{glow(0,60,240,'255,60,40',.7);txt('ขาดทุน',0,-10,84,'#c4141e','center','#fff',10)}});if(h>.3)al(h,()=>shadowM(700,1560,.7,t,.9))}],
 [w-.12,u=>{HEL2(t,'b');MEP(540,1500,1.36,t,{grin:1,ang:1,la:[-1.2,-.9],ra:[-1.25,-.8],rh:()=>at0(0,0,1.1,()=>quil('#ffcb3d'))});goldB(540,1300,24,(u*.6)%1,1)}]]);
 LB('แข็งแกร่งขึ้น',t,a,s-.12,RDM,136);LB('เขียนไว้อย่างดี',t,s+.1,p-.12,EMB,124);LB('เหมือนคุณได้',t,p,b-.06,NVY,136);LB('ใครได้กำไร?',t,b+.1,w-.1,WIN,136);LB('คือคนเขียน!',t,w,99,RDM,146)},
// 5 Johnny Blaze
t=>{const j=at(5,'จอห์น'),r=at(5,'นักขี่'),f=at(5,'พ่อที่'),c=at(5,'เพราะมะเร็ง'),x=at(5,'เขายอม'),h=at(5,'ขอแค่');
 SHO(t,[[0,u=>{arenB(t);BLZ(540,1450,1.3,t,{smirk:1,ra:[-2.2,-.3]});MOTO(820,1470,.75,0)}],
 [r-.1,u=>{arenB(t);const k=cl(u/1.7),X=mix(-60,1140,k),Y=1300-Math.sin(k*3.14)*270;path('M-40 1420 L300 1180 V1420 Z','#c4222e',LQ,8);path('M1120 1420 L800 1180 V1420 Z','#c4222e',LQ,8);for(let i=0;i<5;i++)flamelt(400+i*70,1420,170+30*Math.sin(t*9+i));at0(X,Y,1.05,()=>{BLZ(-30,30,.72,t,{yell:1,noshadow:1,la:[-.9,-.7],ra:[-1.1,-.5]});MOTO(0,0,1,t)},-.5+k)}],
 [f-.12,u=>{hospR(t);pulse(t);bedS(520,1360,1.2,CRS,t,{sad:1});BLZ(790,1500,.95,t,{sad:1,tear:t>c})}],
 [x-.12,u=>{HEL2(t,'b');BLZ(280,1460,1.05,t,{ang:t<h,sad:t>h,ra:[-1.3,-.2]});MEP(800,1470,1.15,t,{smirk:1,la:[-1.3,-.3]});CTR(530,980,.85,t,{k:cl((t-x)/1.2),b:cl((t-x-1.2)*1.5)});const v=cl((t-x-.3)/1.6);if(v>0)SOL(mix(290,740,v),mix(1000,800,v)-Math.sin(v*3.14)*160,.7,t)}]]);
 LB('จอห์นนี เบลซ',t,j,r-.1,NVY,140);LB('นักบิดผาดโผน',t,r,f-.12,EMB,132);LB('พ่อเป็นมะเร็ง',t,c,x-.12,WIN,132);LB('แลกวิญญาณ!',t,x+.05,h-.05,RDM,146);LB('ขอให้พ่อหาย',t,h,99,WIN,138)},
// 6 he kept his word
t=>{const c=at(6,'มะเร็ง'),n=at(6,'แต่ไม่นาน'),f=at(6,'ในการ'),s=at(6,'สัญญา'),z=at(6,'ไม่ได้บอก');
 SHO(t,[[0,u=>{HEL2(t);MEP(540,1960,2.0,t,{smile:1,la:[-.4,-2.2]});circ(540,1430,0.1,'#fff')}],
 [c-.12,u=>{gradB(['#5ab8d8','#b8ecd8','#fffbe0']);rays(540,900,t,'255,255,200',.2);rr(-300,1280,1800,900,0,'#6ab89a');CRS(400,1450,1.15,t,{smile:1,wide:1,la:[-2.2,-.4],ra:[-2,-.5]});BLZ(720,1450,1.1,t,{smile:1,la:[-1.4,-.4],ra:[-2.2,-.3]});sparkL(540,850,(u*.8)%1,20,'255,240,140')}],
 [n-.12,u=>{arenB(t,1);const k=cl((t-n)/1.0),X=mix(60,640,k),Y=1150-Math.sin(k*2.6)*300+k*160;path('M-40 1420 L260 1200 V1420 Z','#c4222e',LQ,8);if(k<.97)at0(X,Y,1,()=>{CRS(-30,30,.72,t,{yell:1,wide:1,noshadow:1});MOTO(0,0,1,t)},k*1.5);boom(650,1240,620,cl((t-n-.95)/.9));if(t>n+1.1){MOTO(700,1270,.9,0,{rot:2.7});for(let i=0;i<8;i++)flamelt(470+i*62,1450,150+50*Math.sin(t*8+i));BLZ(220,1450,.95,t,{sad:1,yell:1,ra:[-1.5,-.2]})}}],
 [s-.12,u=>{gradB(['#1f0c14','#5a2418','#e8a04a']);candR(t);at0(540,900,2.0,()=>{CTR(0,0,1,t,{k:1});rr(-122,-140,200,24,6,'rgba(90,220,120,.6)');if(t>z){const k=cl((t-z)/.5);rr(-122,24,220*k,24,6,'rgba(230,30,40,.65)')}});if(t>z){at0(560,1000,1.5*since(t,z),()=>{circ(0,0,120,'rgba(200,235,255,.35)');ellR(0,0,120,120,LQ,20);ellR(0,0,120,120,'#e8b23a',10);path('M86 86 L190 190',null,LQ,36);path('M86 86 L190 190',null,'#8a5a30',20)})}}]]);
 LB('รักษาคำพูด',t,.25,c-.12,RDM,146);LB('หายจริง ๆ!',t,c,n-.12,GRN,156);LB('แต่ไม่นาน...',t,n,f-.1,WIN,140);LB('พ่อตาย',t,f,s-.12,'#12060c',160);LB('แค่หายจากโรค',t,s+.2,z-.08,GRN,130);LB('ไม่ได้บอกว่ารอด',t,z,99,RDM,124)},
// 7 the rider
t=>{const l=at(7,'เขาถูก'),v=at(7,'ให้มี'),n=at(7,'พอตก'),h=at(7,'หัวก็'),k0=at(7,'เหลือแต่'),w=at(7,'คนทั้ง'),r=at(7,'โกสต์');
 const nite=()=>{gradB(['#0a0a2a','#2a1a4a','#8a2a3a'],{st:40,t});moon(830,600,80);city(1250,4,'#1a1434',1,200,280);rr(-300,1250,1800,900,0,'#1a1624');path('M-300 1520 H1400',null,'#e8b23a',14)};
 SHO(t,[[0,u=>{HEL2(t);BLZ(540,1470,1.15,t,{sad:t<l,wide:t>l,la:[-1.9,-.3],ra:[-1.9,-.3]});if(t>l)for(const q of[-1,1])for(let i=0;i<9;i++)ellR(540+q*(150+i*48),1000-i*52,30,20,'#c9ced8',10)}],
 [v-.12,u=>{HEL2(t,'c');const k=ss(u/1.4);BLZ(540,1470,1.25,t,{wide:1,yell:1});al(1-k*.6,()=>FAL(540,mix(1050,1500,k),mix(1.5,.7,k),t,{f:1}));glow(540,1130,300*k+1,'255,140,40',.8)}],
 [n-.12,u=>{nite();const k=t<h?0:1;if(!k)BLZ(540,1470,1.35,t,{ang:1,sad:1});else GHR(540,1470,1.35,t,{la:[-.6,-.6],ra:[-.6,-.6]});boom(540,870,600,cl((t-h)/.7))}],
 [k0-.1,u=>{nite();closeH(540,960,2.2,GHR,t,{})}],
 [w-.12,u=>{nite();for(let i=0;i<9;i++)flamelt(((i*150-t*620)%1400+1400)%1400-160,1500,130+40*Math.sin(t*9+i));at0(540,1440+Math.sin(t*16)*5,1.35,()=>{GHR(-30,20,.86,t,{noshadow:1,la:[-.9,-.7],ra:[-1.1,-.5]});MOTO(0,0,1,t,{fire:1,c:'#2a2030'})},-.05)}]]);
 LB('ถูกลงโทษ!',t,l,v-.12,RDM,150);LB('วิญญาณไฟ',t,v,n-.12,EMB,156);LB('ลุกเป็นไฟ!',t,h,k0-.1,EMB,156);LB('เหลือแต่กะโหลก',t,k0,w-.12,PLM,126);LB('โกสต์ไรเดอร์',t,r,99,RDM,146,'#ffe08a')},
// 8 the spider hero
t=>{const p=at(8,'สไปเดอร์'),a=at(8,'ป้าที่'),y=at(8,'ถูกยิง'),n=at(8,'และไม่มี'),d=at(8,'คราวนี้'),m=at(8,'แต่ขอ');
 SHO(t,[[0,u=>{gradB(['#2a4aa8','#5a9ae8','#ffe0c0']);city(1330,2,'#3a5aa8',1,300,420);city(1450,7,'#24387a',1,150,250);rr(-300,1445,1800,900,0,'#1c2c62');const X=540+Math.sin(t*1.8)*170;path(`M540 -100 Q${540+(X-540)*.4} 400 ${X+70} 830`,null,'#fff',9);at0(X,1400,1.15,()=>SPM(0,0,1,t,{fly:1,ra:[-2.7,-.1],la:[-1.2,-.7]}),Math.sin(t*1.8)*-.22)}],
 [a-.12,u=>{const q=t>y;homeR(t,q?['#3a1a4a','#7a2a4a','#c8604a']:undefined,q?{n:1,k:'#5a2a5a',f:'#3a2030'}:{});if(!q){AMY(390,1450,1.08,t,{smile:1,la:[-.5,-1.2]});PTR(690,1450,1.1,t,{smile:1})}else{AMY(560,1450,1.1,t,{wide:1,la:[-.7,-1.5],ra:[-.7,-1.5]});PTR(850,1450,1.0,t,{wide:1,yell:1,la:[-1.5,-.1]});const k=cl((t-y-.1)/.45);if(k<1)at0(mix(60,470,k),1100,1.3,()=>bull(0,0,1));boom(480,1100,360,cl((t-y-.5)/.5))}}],
 [n-.12,u=>{hospR(t);pulse(t,0);bedS(500,1360,1.2,AMY,t,{sad:1});PTR(790,1500,.95,t,{sad:1,tear:1});}],
 [d-.12,u=>{HEL2(t,'c');PTR(270,1460,1.05,t,{sad:1,look:1});MEP(800,1470,1.2,t,{smirk:t<m,grin:t>m,la:[-1.35,-.5]});if(t<m){SOL(530,850,1,t);const k=since(t,d+.8);if(k>0)at0(530,860,k,()=>path('M-120 -120 L120 120 M120 -120 L-120 120',null,'#ff2a2a',34))}else ringO(530,880,1.15*since(t,m),0)}]]);
 LB('สไปเดอร์แมน',t,p,a-.12,RDD,146);LB('ป้าถูกยิง!',t,y,n-.12,RDM,156);LB('หมอช่วยไม่ได้',t,n,d-.12,PLM,132);LB('ไม่ขอวิญญาณ',t,d,m-.08,PLM,136);LB('ขอชีวิตแต่งงาน',t,m,99,RDM,128)},
