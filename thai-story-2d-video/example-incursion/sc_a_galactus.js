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
// clip 38 helpers
const SKB='#1d5fa0',FOR='#2a7a46';
const pageB=(t,fn)=>{gradB(['#3a2414','#7a4a24','#d8a058']);path('M-60 470 Q260 400 540 470 Q820 400 1140 470 V1420 Q820 1350 540 1420 Q260 1350 -60 1420 Z','#f4e4bc',LQ,10);path('M540 470 V1420',null,'#b89058',9);for(const q of[-1,1])for(let i=0;i<3;i++)path(`M${540+q*600} ${1440+i*14} Q${540+q*280} ${1370+i*14} 540 ${1438+i*14}`,null,'#a87a44',5);fn&&fn()};
const lnsB=(x,y,w,n)=>{for(let i=0;i<n;i++)rr(x,y+i*46,w-(i==n-1?w*.4:0)-(i%3)*14,9,4,'#a8885a')};
const S=[
// 1 a planet is a meal
t=>{const e=at(1,'คนที่กิน'),h=at(1,'เขาแค่');
 SHO(t,[[0,u=>{gradB(['#07041c','#2a1458','#6a3a9a'],{st:90,t});GLC(540,1900,1.42,t,{glow:1,bare:1,la:[.5,-1.75],ra:[.5,-1.75]});EATP(540,1190,250,t,cl((t-at(1,'มื้อ'))/3)*.3)}],
 [e-.12,u=>{gradB(['#1a0838','#5a2a8a','#c86ab0'],{st:40,t});const k=cl(u/1.2);GLH(540,910,2.1,t,{glow:1,open:t>at(1,'ไม่ได้')});for(const X of[250,540,830])strmS(X,1700,540+(X-540)*.12,1080,t+X,k);EATP(540,1840,420,t,.5+.4*k)}],
 [h-.12,u=>{gradB(['#0a0618','#2a1a4a','#5a3a7a'],{st:50,t});GLH(540,970,2.25,t,{sad:1,shut:u>.5});earth(540,1560,130,t,4)}]]);
 LB('มื้ออาหาร',t,at(1,'มื้อ'),e-.12,RDM,150);LB('ไม่ได้เกลียดใคร',t,at(1,'และไม่ได้'),h-.12,NVY,120);LB('แค่หิว',t,at(1,'หิว'),99,VIO,190)},
// 2 his name; once a man
t=>{const b=at(2,'แต่ก่อน'),c=at(2,'วันนี้');
 SHO(t,[[0,u=>{gradB(['#120630','#5a2496','#e08ad0'],{st:60,t});rays(540,800,t,'255,200,255',.12);for(let i=0;i<4;i++){const A=t*.4+i*1.57;earth(540+Math.cos(A)*470,980+Math.sin(A)*150,60+i*10,t,[3,1,5,2][i])}GLC(540,1900,1.2,t,{bare:1,la:[.5,.5],ra:[.5,.5]})}],
 [b-.12,u=>{const k=eoo((t-at(2,'เขาเคย')+.1)/.8);gradB(['#0c2a3a','#2a7a7a','#ffd890'],{st:26,t});glow(540,1000,700,'255,230,170',.5);GLC(540,1900,1.2,t,{bare:1,a:1-.82*k});al(k,()=>GLN(540,1560,1.45,t,{smile:1}))}],
 [c-.12,u=>{gradB(['#3a1a5a','#a03a78','#ffb27a']);rays(540,900,t,'255,240,200',.14);at0(540,1010,1,()=>{path('M-420 -330 Q-200 -400 0 -330 V330 Q-200 270 -420 330 Z','#fff6e4',LQ,11);path('M420 -330 Q200 -400 0 -330 V330 Q200 270 420 330 Z','#f4e6cc',LQ,11);clipR(-380,-290,340,560,()=>{rr(-380,-290,340,560,0,'#2a1a5a');GLH(-210,20,.72,t,{})});clipR(40,-290,340,560,()=>{rr(40,-290,340,560,0,'#3a8a8a');at0(210,0,1,()=>closeH(0,40,1.25,GLN,t,{}))})},Math.sin(t*1.4)*.03)}]]);
 LB('กาแลคตัส',t,at(2,'กาแลคตัส')-.05,b-.12,VIO,180);LB('คนธรรมดา',t,at(2,'คนธรรมดา'),c-.12,TEA,160);LB('มีสปอยล์',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 Galan of Taa, the universe before ours
t=>{const b=at(3,'ในจักรวาล'),c=at(3,'ตอนนั้น');
 const taa=()=>{for(const[X,h]of[[80,420],[270,600],[800,560],[1000,420]]){path(`M${X-70} 1420 L${X-50} ${1420-h} Q${X} ${1330-h} ${X+50} ${1420-h} L${X+70} 1420 Z`,'#c8862a',LQ,8);for(let i=0;i<3;i++)circ(X,1420-h+70+i*110,18,'#fff2b0')}rockF(1400,'#8a5a2a','#6e4620')};
 SHO(t,[[0,u=>{gradB(['#1a5a5a','#7ac0a0','#ffe8b0']);circ(250,560,90,'#fff2d0');circ(850,470,54,'#ffd8a0');taa();TSH(780,1130,.7,t,-.5);GLN(430,1580,1.45,t,{smile:1,ra:[-1.5-sway(t,.15),-.4]})}],
 [b-.12,u=>{gradB(['#04281e','#0f6a4a','#b0c85a'],{st:100,t});const k=eoo((t-at(3,'ที่มีมา')+.1)/.9);uni(mix(540,310,k),mix(900,820,k),mix(360,215,k),t,1);for(let i=0;i<26;i++){const A=i*2.4+t*.3,R=30+i*7;circ(mix(540,310,k)+Math.cos(A)*R,mix(900,820,k)+Math.sin(A)*R*.6,7,['#fff2b0','#8affc0'][i%2])}if(k>0){al(k,()=>uni(770,820,205*k+3,t,2));txt('ก่อน',310,985,76,'#fff','center');txt('ของเรา',770,985,70,'#fff','center')}}],
 [c-.12,u=>{gradB(['#050c10','#12302c','#3a4a2a']);for(let i=0;i<28;i++){const X=60+rnd(i)*960,Y=440+rnd(i+30)*760,T0=at(3,'ดาวดับ')-.6+i*.07,k=cl((t-T0)/.3);glow(X,Y,60,'255,230,160',.7*(1-k));circ(X,Y,(5+rnd(i+9)*11)*(1-k*.7),k>=1?'#3a3a3a':'#ffe8b0')}rockF(1420,'#2a2418','#1c1810');GLN(540,1590,1.3,t,{sad:1,look:Math.sin(t),noshadow:1})}]]);
 LB('กาลัน',t,at(3,'กาลัน')-.05,b-.12,ORA,190);LB('จักรวาลก่อนเรา',t,b,c-.12,GRN,118);LB('ดาวดับทีละดวง',t,at(3,'ดาวดับ')-.05,99,INKB,118)},
// 4 the last flight
t=>{const b=at(4,'พวกเขาขับ'),c=at(4,'ทุกคนจาก');
 const cab=()=>{rr(-300,-300,1800,2600,0,'#4a2e1a');rr(90,430,900,520,60,LQ);rr(110,450,860,480,50,'#0a1a1a');path('M-300 1500 H1400 V2300 H-300 Z','#33200f');for(let i=0;i<7;i++)circ(120+i*140,1660,22,['#ff7a4a','#7af0ff','#ffe08a'][i%3])};
 SHO(t,[[0,u=>{cab();clipR(110,450,860,480,()=>{strs(t,40);glow(540,690,300,'255,240,190',.9);circ(540,690,40+u*6,'#fff')});CRW(0,230,1610,1.2,t,{ang:1,look:1});CRW(1,850,1610,1.2,t,{ang:1,look:-1});GLN(540,1660,1.4,t,{ang:1,ra:[.4,-2],la:[.3,-1.4]})}],
 [b-.12,u=>{const k=cl((t-at(4,'พุ่งเข้า')+.1)/1.8);gradB(['#1a1206','#8a4a12','#ffd87a']);rays(600,760,t*2,'255,250,220',.2);glow(600,760,900,'255,250,210',.8+.2*k);circ(600,760,150+k*260,'#fffbe8');for(let i=0;i<24;i++){const A=i*2.4,v=(t*.8+rnd(i))%1,R=1100*(1-v)+80;path(`M${600+Math.cos(A)*R} ${760+Math.sin(A)*R} L${600+Math.cos(A)*R*1.14} ${760+Math.sin(A)*R*1.14}`,null,'rgba(255,255,255,.7)',6)}TSH(mix(330,590,k),mix(1330,800,k),mix(1.25,.25,k),t,-1.05)}],
 [c-.12,u=>{cab();clipR(110,450,860,480,()=>{rr(0,300,1080,800,0,'#fff6d8')});glow(540,800,800,'255,245,200',.6);const k=cl((t-c)/1.3);if(k<1)al(1-k,()=>{CRW(0,230,1610,1.2,t,{shut:1,smile:1});CRW(1,850,1610,1.2,t,{shut:1,smile:1})});dust(230,1600,t,k,44,'#fff2c0');dust(850,1600,t,k,44,'#fff2c0');GLN(540,1660,1.4,t,{sad:1,tear:t>at(4,'เหลือแค่'),shut:t>at(4,'เหลือแค่')+.7})}]]);
 LB('ไม่ยอมรอความตาย',t,at(4,'ไม่ยอม'),b-.12,ORA,104);LB('แสงสุดท้าย',t,at(4,'แสงสุด')-.05,c-.12,'#9a5a10',146);LB('เหลือแค่กาลัน',t,at(4,'เหลือแค่'),99,INKB,128)},
// 5 the spirit of the old universe; the new one begins
t=>{const b=at(5,'จากนั้น'),x=at(5,'ก็ระเบิด'),c=at(5,'กาลันจึง');
 SHO(t,[[0,u=>{const k=cl((t-at(5,'ก็เข้ามา')+.1)/2);gradB(['#0a0a34','#4a2a8a','#ffb0d0'],{st:70,t});FMT(540,mix(720,1010,k),mix(.95,.3,k),t,{a:1-k*.75,shut:k>.4});GLN(540,1600,1.35,t,{shut:k<.8,noshadow:1,la:[-.9,-.2],ra:[-.9,-.2]});if(k>0){moteL(540,1500,t,k,'255,210,255',40,340,760);glow(540,1100,420,'255,190,255',k*.7);for(const q of[-1,1])strmS(540+q*420,520,540+q*40,1220,t+q,k,'220,150,255')}}],
 [b-.12,u=>{const k=(t-x)/1.9;if(k<=0){sky(['#04020c','#04020c']);glow(540,900,300,'255,255,255',.9);circ(540,900,18+Math.sin(t*30)*5,'#fff')}else{gradB(['#1a0a5a','#d0408a','#ffd85a'],{st:90,t});rays(540,900,t*2,'255,255,255',.2);boom(540,900,900,cl(k));shok(540,900,cl(k),'255,240,200',1300);for(let i=0;i<34;i++){const A=i*2.4,R=1100*(1-(1-cl(k))**2)*(.3+.7*rnd(i));i%4?circ(540+Math.cos(A)*R,900+Math.sin(A)*R,8+rnd(i+3)*14,['#fff','#ffe08a','#8ad8ff'][i%3]):earth(540+Math.cos(A)*R,900+Math.sin(A)*R,30*cl(k)+2,t,i%5)}flash(cl((t-x)/.5))}}],
 [c-.12,u=>{space(t);earth(190,560,70,t,1);earth(900,1300,100,t,5);glow(540,950,560,'255,220,140',.6);circ(540,950,400,'rgba(255,230,170,.22)');ring(540,950,400,1,'#ffe08a');at0(540,1320+fl(t,3,14),1,()=>GLN(0,0,1.2,t,{wide:t<at(5,'ที่รอด'),smile:t>at(5,'ที่รอด'),noshadow:1,la:[-1,-.3],ra:[-1,-.3]}),Math.sin(t)*.07)}]]);
 LB('จิตของจักรวาล',t,at(5,'จิตของ'),b-.12,VIO,124);LB('จักรวาลใหม่',t,x,c-.12,RDD,140);LB('รอดข้ามจักรวาล',t,at(5,'ที่รอด'),99,ORA,116)},
// 6 asleep in the egg; the Watcher
t=>{const b=at(6,'ผู้เฝ้า'),c=at(6,'แต่เขา'),d=at(6,'จึงได้แต่');
 SHO(t,[[0,u=>{SPU(t,['#0a0626','#2a1a6a','#8a4ab0'],90);for(let i=0;i<4;i++){const A=t*(.8+i*.2)+i*1.6;earth(540+Math.cos(A)*(440+i*20),900+Math.sin(A)*170,26+i*7,t,i)}CEG(540,920,1.02,t,0)}],
 [b-.12,u=>{const q=t>at(6,'และรู้');gradB(q?['#1a0a2a','#7a2a5a','#ff9a7a']:['#0a1a3a','#2a5a9a','#b0d8f0'],{st:60,t});CEG(790,860,.62,t,0);rockF(1440,'#4a4a6a','#3a3a56');UAT(330,1600,1.7,t,{look:1,wide:q,ra:q?[.6,-2]:[.12,.1]})}],
 [c-.12,u=>{gradB(['#101a4a','#3a4a9a','#c0b0e8'],{st:40,t});rays(540,800,t,'220,230,255',.12);UAT(540,1690,2,t,{shut:1,ra:[.6,-2.3],la:[-.2,-2]})}],
 [d-.12,u=>{SPU(t,['#0a0626','#1a2a5a','#5a4a9a'],90);CEG(330,900,.8,t,0);const k=cl(u/2.2);rockF(1450,'#4a4a6a','#3a3a56');UAT(mix(700,900,k),1590,mix(1.35,1,k),t,{sad:1,look:-1,a:1-.7*cl(k*2-1)})}]]);
 LB('หลายพันล้านปี',t,at(6,'นานหลาย'),b-.12,VIO,124);LB('ผู้เฝ้ามอง',t,b,at(6,'และรู้')-.1,NVY,150);LB('อันตรายมาก',t,at(6,'สิ่งนี้'),c-.12,RDM,140);LB('สาบานไว้แล้ว',t,at(6,'สาบาน'),d-.12,NVY,130);LB('ปล่อยไป',t,d,99,INKB,170)},
// 7 he wakes, he is hungry
t=>{const b=at(7,'เขาคือ'),c=at(7,'พร้อมกับ'),d=at(7,'เขาต้อง');
 SHO(t,[[0,u=>{const k=cl((t-.3)/1.6);SPU(t,['#1a0630','#6a1a6a','#ff8a6a'],60);at0(Math.sin(t*46)*9*k,0,1,()=>CEG(540,920,1.05,t,k,{open:t>at(7,'เขาไม่ใช่')}));flash(cl((t-b+.35)/.6))}],
 [b-.12,u=>{gradB(['#1a0640','#7a2ab0','#ffb0e0'],{st:50,t});rays(540,900,t,'255,220,255',.16);const k=eoo(u/.7);GLC(540,1900,mix(.9,1.2,k),t,{glow:1,bare:1,la:[1.1,-1.9],ra:[1.1,-1.9]});shok(540,900,cl(u/.9),'230,160,255',1100)}],
 [c-.12,u=>{const q=t>at(7,'ที่อาหาร');gradB(['#1a1030','#4a3a6a','#c08a6a'],{st:20,t});GLH(540,800,1.75,t,{sad:1,look:0,shut:q&&Math.sin(t*3)>.2});if(!q)for(let i=0;i<3;i++)shok(540,1260,((t*.7+i/3)%1),'255,150,90',360);else{path('M100 1310 H980 L930 1500 H150 Z','#7a4a2a',LQ,9);for(let i=0;i<5;i++){const X=190+i*175,k=since(t,at(7,'ที่อาหาร')+i*.1);at0(X,1300,k,()=>{ell(0,6,74,18,LQ);ell(0,2,68,14,'#f4f0e8');if(i%3==0){circ(0,-40,42,'#e0483a');path('M0 -80 q10 -26 30 -26',null,'#3a7a2a',8)}else if(i%3==1){path('M-52 -6 Q0 -90 52 -6 Z','#f4d08a',LQ,5);path('M-36 -20 H36',null,'#4a9a3a',9)}else{path('M-44 -40 H44 L30 0 H-30 Z','#4a8ad0',LQ,5);path('M-14 -60 q8 -14 0 -30 M14 -60 q8 -14 0 -30',null,'#fff',6)}})}}}],
 [d-.12,u=>{gradB(['#1a0420','#8a1a4a','#ff9a4a'],{st:40,t});const k=cl((t-at(7,'พลังชีวิต')+.2)/2);GLC(540,1660,1.03,t,{glow:1,open:1,bare:1,la:[.9,-2],ra:[.9,-2]});EATP(540,1760,430,t,k);for(const X of[330,540,750])strmS(X,1560,540+(X-540)*.15,850,t+X,cl(k*2.5))}]]);
 LB('ไม่ใช่กาลันแล้ว',t,at(7,'เขาไม่ใช่'),b-.12,INKB,116);LB('กาแลคตัส',t,at(7,'กาแลคตัส')-.05,c-.12,VIO,176);LB('ความหิว',t,at(7,'ความหิว'),at(7,'ที่อาหาร')-.1,RDM,180);LB('ช่วยไม่ได้',t,at(7,'ช่วยไม่ได้'),d-.12,NVY,160);LB('กินดาวทั้งดวง',t,at(7,'ของดาว')-.05,99,RDD,130)},
// 8 every people sees its own kind
t=>{const b=at(8,'มนุษย์เห็น'),c=at(8,'ส่วนเผ่า');
 const Q=[['#3a6ab0',0],['#6a8a2a',1],['#1a8a8a',2],['#c0702a',3]];
 SHO(t,[[0,u=>{gradB(['#2a1a5a','#7a4ab0','#ffc0d8'],{st:30,t});const f=Math.floor(t/.62)%5;GLC(540,1690,1.2,t,{bare:1,f});if(t%.62<.2)glow(540,620,300,'255,255,255',.8*(1-(t%.62)/.2))}],
 [b-.12,u=>{gradB(['#2a4a8a','#8ab0e0','#ffe0c0']);cityQ(t,0,'#6a86b8','#54709f');GLC(640,1920,1.25,t,{bare:1,look:-1,tilt:-.06});rr(-300,1400,1800,1000,0,'#3a4460');folk(200,1640,1.15,t,{});guy(420,1680,1.15,t,{up:1})}],
 [c-.12,u=>{sky(['#14102a','#14102a']);Q.forEach(([c1,f],i)=>{const k=since(t,c-.05+i*.22);if(k<=0)return;const X=i%2?550:30,Y=i<2?460:950;at0(X+250,Y+230,k,()=>{rr(-250,-235,500,470,30,LQ);rr(-238,-223,476,446,22,c1);clipR(-238,-223,476,446,()=>{GLH(0,74,.8,t,{f:[1,2,3,4][i]})})})})}]]);
 LB('หน้าไม่เหมือนกัน',t,at(8,'เห็นหน้า'),b-.5,VIO,108);LB('มนุษย์เห็นมนุษย์',t,b,c-.12,NVY,110);LB('พวกเดียวกัน',t,at(8,'เป็นพวก'),99,TEA,142)},
