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
// 1 three times the same wish
t=>{const a=at(1,'เด็กหนุ่ม'),n=at(1,'ไม่ได้'),c=at(1,'เขากำลัง'),r=at(1,'ร่าย');const q=Math.min(3,1+Math.floor(t/(a/3)));
 SHO(t,[[0,u=>{gradB(['#050a24','#12307a','#3a7ad0'],{st:40,t});moteL(540,1500,t,.8,'140,210,255',26,520,1000);spW(540,1060,250+q*50,t,'อยากเจอแม่',.4+.2*q,()=>closeH(540,920,1.75,BLY,t,{shut:t<a*.68,sad:1,pow:t>a*.68}),{n:q,z:66+q*8})}],
 [a-.12,u=>{gradB(['#ff9a7a','#ffcfa0','#fff2d0']);rays(540,900,t,'255,255,255',.16);const k=t>n;BLC(540,1450,1.32,t,{sad:!k,ang:k,la:k?[-.9,-1.5]:[.1,.1],ra:k?[-.9,-1.5]:[.1,.1]})}],
 [c-.12,u=>{gradB(['#0a0c3a','#2a2aa0','#6ab0ff'],{st:40,t});cir(540,940,430,t,cl(u/.6),'#8ad0ff');spW(540,1000,330,t,'อยากเจอแม่',cl(u/.5),()=>BLY(540,1470,1.3,t,{pow:1,la:[-1.7,-.5],ra:[-1.7,-.5]}),{n:2,z:78});if(t>r){for(const s of[-1,1])bltH(540+s*200,1020,540+s*430,420,t,cl((t-r)/.2));shok(540,980,cl((t-r)/1),'150,215,255')}}]]);
 LB('อยากเจอแม่!',t,.05,a-.1,'#143a9a',150);LB('ไม่ได้งอแง',t,n,c-.1,ORA,150);LB('ร่ายคาถา!',t,r,99,'#2a1f8a',168,'#bfe8ff')},
// 2 his name, his gift
t=>{const w=at(2,'ฉายา'),p=at(2,'ที่พูด'),d=at(2,'แล้วสิ่ง'),s=at(2,'มีสปอยล์');
 SHO(t,[[0,u=>{const k=ss((t-w)/.35);if(k<.5){gradB(['#2f8a8a','#7ad0b8','#fff0c0']);rays(540,900,t,'255,255,255',.14);BLC(540,1450,1.35,t,{smile:1,ra:[-2.2+.2*Math.sin(t*9),-.4]})}else{gradB(['#14104a','#3a2a9a','#d05a9a']);rays(540,900,t,'140,210,255',.16);cir(540,860,400,t,.8,'#8ad0ff');BLY(540,1450,1.35,t,{smile:1,la:[-.5,-1.3],ra:[-.5,-1.3]})}boom(540,960,700,cl((t-w)/.6))}],
 [p-.12,u=>{gradB(['#1c0f4a','#4a2a9a','#8ac0ff'],{st:20,t});BLY(300,1460,1.12,t,{shut:t<d,pow:t>d,smile:t>d,ra:[-1.4,-.3]});if(t<d)for(let i=0;i<4;i++){const v=since(t,p+.35+i*.38);thotB(720,1130-i*165,.95,'ขอดอกไม้',t+i,v,['#fff','#d8f0ff','#a8dcff','#7ac8ff'][i])}else{const k=eoo((t-d)/.7);glow(760,980,360,'255,200,240',.7);for(let i=0;i<9;i++){const X=620+(i%3)*130+(i/3|0)*20,Y=1420-(i/3|0)*170;at0(X,Y,(.9+rnd(i)*.4)*k,()=>{path('M0 0 Q10 -70 0 -130',null,'#2f9a5a',12);for(let j=0;j<6;j++){const A=j*1.047+t*.4;circ(Math.cos(A)*34,-150+Math.sin(A)*34,25,['#ff6a9a','#ffd24a','#8a6aff'][i%3])}circ(0,-150,18,'#fff2c0')})}sparkL(760,1050,cl((t-d)/1),28,'255,240,170')}}]]);
 LB('บิลลี',t,.2,w-.1,TEA,186);LB('วิคแคน',t,w+.05,p-.12,'#3a1f9a',176,'#bfe8ff');LB('พูดซ้ำ ๆ',t,p+.1,d-.06,NVY,156);LB('เกิดขึ้นจริง!',t,d,s-.1,MAG,150);LB('มีสปอยล์!',t,s,99,RDM,150)},
// 3 before he was born
t=>{const w=at(3,'วานด้า'),v=at(3,'กับวิชั่น'),m=at(3,'ใช้เวท'),b=at(3,'สร้างลูก'),n=at(3,'แต่ไม่นาน'),d=at(3,'ก็สลาย');
 SHO(t,[[0,u=>{gradB(['#ffb0a0','#ffd0b0','#fff4dc']);clockG&&0;at0(540,860,1.5,()=>{circ(0,0,190,LQ);circ(0,0,176,'#fff8e8');for(let i=0;i<12;i++){const A=i*.5236;rr(Math.cos(A)*148-6,Math.sin(A)*148-6,12,12,4,LQ)}for(const[l,v]of[[88,-1.2],[134,-9]]){const A=t*v-1.57;path(`M0 0 L${Math.cos(A)*l} ${Math.sin(A)*l}`,null,'#c4222e',13)}circ(0,0,13,LQ)})}],
 [w-.12,u=>{homeR(t,['#ffc8c0','#ffb0a0','#d87a78'],{k:'#c4405a',f:'#8a4a4c'});wd(t<v?540:340,1450,1.2,t,{plain:1,smile:1});if(t>v-.1)al(up1(t,v,.3),()=>vs(750,1450,1.2,t,{smile:1}))}],
 [m-.12,u=>{gradB(['#3a0626','#a01a4a','#ff9a7a']);rays(540,900,t,'255,170,190',.16);cir(540,900,400,t,cl(u/.5));wd(540,1500,1.0,t,{la:[-1.6,-.6],ra:[-1.6,-.6],pow:1});[TW0,TW1].forEach((F,i)=>{const k=since(t,b+.05+i*.2);if(k>0){glow(220+i*640,1080,260,'255,120,150',.7);F(220+i*640,1440,.9*k,t+i,{smile:1})}})}],
 [n-.12,u=>{homeR(t,['#28305a','#5a5a8a','#a89ab0'],{n:1,k:'#3a3a6a',f:'#2a2a44'});wd(270,1450,1.05,t,{plain:1,wide:t>d,shut:0,ra:t>d?[-1.4,-.2]:[-.3,-.2]});const k=ss((t-d)/1.3);[TW0,TW1].forEach((F,i)=>{const X=640+i*210;al(1-k,()=>F(X,1450,.78,t+i,{wide:1}));dust(X,1430,t,cl((t-d)/1.7-i*.08),44,i?'#a0f0c0':'#a0c0ff')})}]]);
 LB('ก่อนเขาเกิด',t,.2,w-.12,ORA,146);LB('วานด้า',t,w,v-.05,RDD,176);LB('วิชั่น',t,v,m-.12,GRN,172);LB('ลูกแฝด!',t,b,n-.12,MAG,168);LB('สลายหายไป',t,d,99,INKB,150)},
// 4 two lights, two homes
t=>{const l=at(4,'มันลอย'),h=at(4,'ในสอง'),b=at(4,'บิลลี'),p=at(4,'มีพ่อแม่');
 SHO(t,[[0,u=>{gradB(['#060a2a','#1f2a6a','#6a5ab0'],{st:50,t});for(const q of[-1,1])SOL(540+q*170+Math.sin(t*2+q)*20,960+Math.cos(t*1.6+q)*40,1.7,t+q,q<0?'130,200,255':'170,255,200',{happy:1})}],
 [l-.12,u=>{gradB(['#101a4a','#3a4a9a','#ffb0a0'],{st:36,t});city(1250,4,'#1c2450','#ffd87a',170,330);rr(-300,1240,1800,900,0,'#141a38');const k=ss(u/2.6),c=t>h;[[-1,250,'130,200,255'],[1,830,'170,255,200']].forEach(([q,X,C],i)=>{hous2(X,1440,1.25,['#5a8ad8','#5ab88a'][i],['#2a3a7a','#1f5a48'][i]);if(k<.98)SOL(mix(540+q*60,X,k),mix(560,1290,k*k)-Math.sin(k*3.14)*120,mix(1.2,.4,k),t+i,C,{happy:1});else{glow(X,1360,260,C,.8);hrt(X,1130,.7,t,'#ff6a8a')}});if(c)path('M540 760 V1500',null,'rgba(255,255,255,.8)',8)}],
 [b-.12,u=>{gradB(['#5ac0e8','#b8e6f0','#fff0d0']);sun(880,560,56,t);city(1330,2,'#4a7aa8','#d8f0ff',330,430);city(1420,8,'#2f5a88',1,150,230);rr(-300,1410,1800,900,0,'#24466a');BKD(540,1500,1.2,t,{smile:1,la:[-2.2,-.4],ra:[-2,-.5]})}],
 [p-.12,u=>{homeR(t,['#ffe0b0','#ffc890','#e89a6a'],{k:'#3a8a8a',f:'#8a5a3a'});KPD(270,1450,1.14,t,{smile:1,ra:[-.6,-.5]});KPM(810,1450,1.1,t,{smile:1,la:[-.6,-.5]});BKD(540,1460,.92,t,{smile:1});hrt(540,790,1.1*since(t,p+.4),t,'#ff4f7a')}]]);
 LB('ไม่ได้หายไป',t,.4,l-.12,NVY,146);LB('เกิดใหม่',t,l+.2,h-.06,VIO,170);LB('สองครอบครัว',t,h,b-.12,TEA,144);LB('นิวยอร์ก',t,b+.2,p-.12,SEA,162);LB('รักเขามาก',t,p,99,RDD,156)},
// 5 the shy one
t=>{const g0=at(5,'โดนแกล้ง'),w=at(5,'วันหนึ่ง'),h=at(5,'หน้าบ้าน'),m=at(5,'แล้วผู้หญิง'),c=at(5,'ก็เดิน');
 SHO(t,[[0,u=>{schC(t);if(t<g0)BLC(540,1450,1.2,t,{sad:1,la:[-.5,-1.6],ra:[-.5,-1.6],look:-1});else{const k=eoo((t-g0)/.35);BUL(mix(-160,300,k),1450,1.32,t,{ang:1,ra:[-1.5,-.1]});BLC(720+20*k,1450,1.08,t,{sad:1,wide:1,la:[-1.6,-1.2],ra:[-1.4,-1.4]});for(let i=0;i<4;i++){const v=cl((t-g0-.2)/1);if(v<1)at0(760+i*50+v*(i-1)*150,1000-Math.sin(v*3.14)*260+v*380,.8,()=>{rr(-46,-34,92,68,6,LQ);rr(-40,-28,80,56,4,['#ff8a4a','#4ab0ff','#ffd24a','#7ad08a'][i])},v*4+i)}}}],
 [w-.12,u=>{mansB(t);BLC(540,1530,1.05,t,{sad:1,tear:1,shut:t>h})}],
 [m-.12,u=>{mansB(t,{c:['#f0a070','#ffcf98','#fff0c8'],k:'#c89a88'});BLC(760,1500,1.12,t,{sad:t<c,tear:t<c,look:-1});const k=eoo((t-m)/2.2);wd(mix(-150,330,k),1500,1.22,t,{plain:1,smile:1});glow(mix(-150,330,k),1100,340,'255,140,160',.35)}]]);
 LB('เด็กขี้อาย',t,.2,g0-.06,TEA,156);LB('โดนแกล้งทุกวัน',t,g0,w-.12,RDM,130);LB('บ้านทีมฮีโร่',t,h,m-.12,NVY,146);LB('เธอเป็นใคร?',t,m+.2,99,MAG,150)},
// 6 face to face, not knowing
t=>{const r=at(6,'เธอรักษา'),b=at(6,'แล้วบอก'),j=at(6,'จงยืน'),m=at(6,'แม่กับลูก'),n=at(6,'โดยไม่มี');
 SHO(t,[[0,u=>{gradB(['#ff8a7a','#ffb890','#fff0c8']);rays(540,860,t,'255,255,255',.16);wd(540,1450,1.4,t,{plain:1,smile:1})}],
 [r-.12,u=>{gradB(['#ffd0a8','#ffe4c0','#fff8e4']);BLC(730,1460,1.2,t,{shut:1,smile:t>r+1});wd(320,1460,1.22,t,{plain:1,smile:1,ra:[-1.45,-.2]});wis(640,1060,120*cl(u/.5),t,.8*(1-cl((t-r-1.3)/.4)));sparkL(680,1040,cl((t-r-.7)/.9),20,'255,190,210')}],
 [b-.12,u=>{gradB(['#1f5a7a','#4aa0a8','#ffe0a0']);const k=t>j;rays(540,900,t,'255,255,220',k?.24:.08);BLC(540,k?1480:1500,k?1.42:1.15,t,{ang:k,look:k?0:-1,la:k?[-.7,-1.7]:[.1,.1],ra:k?[-.7,-1.7]:[.1,.1]});if(k)shok(540,1440,cl((t-j)/.9),'255,240,180',700);else wd(190,1470,1.05,t,{plain:1,ra:[-1.2,-.5]})}],
 [m-.12,u=>{gradB(['#3a2a7a','#a05a9a','#ffc0a0'],{st:14,t});const q=t>n;wd(290,1460,1.15,t,{plain:1,smile:1});BLC(790,1460,1.1,t,{smile:1,look:-1});const A=ss((t-m)/1.4);path(`M330 1190 Q540 ${1290} ${mix(330,750,A)} ${1190}`,null,'rgba(255,80,110,.85)',9);if(q)txt('?',540,980,250*since(t,n),'#fff','center',LQ,22)}]]);
 LB('วานด้า!',t,.3,r-.12,RDD,176);LB('รักษาแผลให้',t,r,b-.12,ORA,140);LB('จงยืนหยัดสู้!',t,j,m-.12,SEA,140);LB('แม่กับลูก',t,m,n-.06,MAG,160);LB('ไม่มีใครรู้',t,n+.1,99,PLM,152)},
// 7 the lightning
t=>{const n=at(7,'เขาไม่ยอม'),f=at(7,'สายฟ้า'),k0=at(7,'คนแกล้ง'),b=at(7,'บิลลี');
 SHO(t,[[0,u=>{schC(t,1);const q=t>n;BUL(270,1450,1.3,t,{ang:1,smirk:1,ra:q?[-.3,0]:[-1.4,-.2]});BLC(q?750:790,1450,1.12,t,{sad:!q,ang:q,pow:q,look:-1,la:q?[-.4,-.6]:[-1.2,-1.2]})}],
 [f-.1,u=>{schC(t,1);const k=cl((t-f)/.18);BLC(800,1460,1.2,t,{ang:1,yell:1,pow:1,la:[-1.5,-.05]});const z=eoo((t-f-.12)/.6);at0(mix(290,235,z),1460-Math.sin(z*3.14)*140,1,()=>BUL(0,0,1.15,t,{wide:1,yell:1,la:[-2.3,-.4],ra:[-2.3,-.4]}),-.35*z);bltH(610,1050,300,1010,t,k,22);flash(cl((t-f)/.35),'200,235,255')}],
 [k0-.12,u=>{schC(t,1);at0(380,1400,1.2,()=>{BUL(0,0,.9,t,{shut:1,sad:1,noshadow:1})},-1.45);for(let i=0;i<5;i++){const v=(t*.5+i/5)%1;circ(500+i*70+Math.sin(t*2+i)*16,1320-v*420,26+v*40,`rgba(190,205,230,${.4*(1-v)})`)}}],
 [b-.12,u=>{gradB(['#0a0a2a','#2a1a5a','#4a6ac0']);for(let i=0;i<4;i++){const A=i*1.57+.7;bltH(540+Math.cos(A)*130,1080+Math.sin(A)*90,540+Math.cos(A)*470,1000+Math.sin(A)*560,t+i,.8+.2*Math.sin(t*6+i),9)}BLC(540,1480,1.4,t,{wide:1,sad:1,la:[-1.0,-1.6],ra:[-1.0,-1.6]});for(const q of[-1,1])glow(540+q*170,1090,170,'110,190,255',.9)}]]);
 LB('ไม่ยอมถอย!',t,n,f-.08,NVY,150);LB('สายฟ้า!',t,f+.1,k0-.12,'#1f4ac8',186,'#fff6b0');LB('เกือบไม่รอด',t,k0,b-.12,WIN,144);LB('กลัวพลังตัวเอง',t,b+.1,99,PLM,130)},
// 8 a costume and a name
t=>{const f=at(8,'ตอนแรก'),c=at(8,'เลยแต่ง'),w=at(8,'ต่อมา'),v=at(8,'วิคแคน'),m=at(8,'ตามความ');
 SHO(t,[[0,u=>{gradB(['#ffb05a','#ffd890','#fff6d8']);city(1300,3,'#e8905a',1,200,320);rr(-300,1290,1800,900,0,'#b8683a');BLC(330,1450,1.15,t,{smile:1,ra:[-1.5,-.2],pow:1});at0(780,1020+Math.sin(t*2)*16,1,()=>{glow(0,0,250,'110,190,255',.8);bubb(0,0,170);at0(0,150,.62,()=>BKD(0,0,1,t,{smile:1,noshadow:1}))})}],
 [f-.12,u=>{gradB(['#141c4a','#3a5aa0','#a8c8e0']);for(let i=0;i<5;i++)ell(100+i*220,420+(i%2)*60,190,80,'#2a3a6a');if(t<c){BLC(540,1470,1.25,t,{pow:1,yell:1,la:[-2.6,-.1],ra:[-2.6,-.1]});for(const q of[-1,1])bltH(540+q*300,420,540+q*120,760,t+q,1,18)}else{const k=eoo((t-c)/.4);BLA(330,1460,1.2*k+.001,t,{smile:1,la:[-.6,-1.5],ra:[-.6,-1.5]});al(k,()=>THR(790,1460,1.2,t,{wide:1,la:[-.3,-.2]}));boom(330,1000,440,cl((t-c)/.5))}}],
 [w-.12,u=>{gradB(['#1a0f4a','#5a2a9a','#ff8ab0'],{st:22,t});rays(540,900,t,'150,215,255',.14);cir(540,900,420,t,cl(u/.6),'#8ad0ff');if(t>m){for(let i=0;i<8;i++){const A=i*.785+t*.3;at0(540+Math.cos(A)*420,900+Math.sin(A)*430,.8,()=>[()=>moon(0,0,34),()=>candle(0,30,.7,t),()=>star5(0,0,34,'#ffe08a'),()=>path('M0 40 C-60 0 -30 -60 0 -70 C30 -60 60 0 0 40 Z','#5ad08a',LQ,5)][i%4]())}}BLY(540,1470,1.35,t,{smile:1,pow:t>v,la:[-1.1,-.9],ra:[-1.1,-.9]})}]]);
 LB('ช่วยคนอื่น',t,.5,f-.12,ORA,158);LB('เรียกสายฟ้า!',t,f+.1,c-.06,SEA,146);LB('เลียนแบบธอร์',t,c,w-.12,RDM,138);LB('วิคแคน',t,v,m-.05,'#3a1f9a',180,'#bfe8ff');LB('แม่มดยุคใหม่',t,m,99,GRN,140)},
