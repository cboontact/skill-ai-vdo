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
// 1 close your eyes
t=>{const m=at(1,'มีใคร'),r=at(1,'รออยู่'),k=at(1,'เขารู้'),f=at(1,'คุณกลัว');
 SHO(t,[[0,u=>{const e=cl((t-1.3)/.9);nroom(t,{eye:cl((t-2)/.6)});lamT(170,1262,1.05,t,t<1.5?1:0);bedN(500,1330,1.12,WMZ,t,{shut:t>1.4,bl:'#c86a8a'});veil1(.34*e);for(let i=0;i<3;i++){const v=(t*.35+i/3)%1;txt('z',360+v*150+i*14,1090-v*330,60+v*50,`rgba(255,255,255,${Math.sin(v*3.14)})`,'center')}}],
 [m-.12,u=>{dreamB(t,{...DRG,c:['#020608','#08302c','#1c6a56'],f:'#06201c',fh:'#1c5a4a',mx:540,my:760,mr:230,eye:cl((t-m-.2)/.7)});const z=mix(.7,1.15,cl(u/2.4));cpR(540,1500,z,t,1.1,'#04100e');at0(540,1500,z,()=>{path('M-90 0 C-130 -200 -110 -380 -70 -400 C-90 -480 -110 -560 -120 -600 L-60 -580 L-40 -630 L0 -590 L40 -630 L62 -580 L120 -600 C110 -560 90 -480 70 -400 C110 -380 130 -200 90 0 Z','#04100e');for(const q of[-1,1]){glow(q*28,-470,70,'120,255,170',.95);ell(q*28,-470,17,8*blink(t),'#d8ffe0',q*-.25)}});for(let i=0;i<5;i++)eyeF(90+i*230,1560,.8,t+i,'#1c8a6a')}],
 [k-.12,u=>{gradB(['#04140f','#0f5a40','#6af0a0']);curlW(540,900,620,t*2,'rgba(200,255,220,.2)',26);closeH(540,960,2.5,NMC,t,{grin:t>f,look:Math.sin(t*1.4),smirk:1});if(t>f)for(let i=0;i<10;i++){const A=i*.628+t*.4;txt('?',540+Math.cos(A)*430,900+Math.sin(A)*560,90+30*Math.sin(t*3+i),['#ffdd57','#ff9ad0','#8ad8ff'][i%3],'center',LQ,16)}}]]);
 LB('หลับตาลง...',t,1.0,m-.1,VIO,140);LB('มีใครรออยู่',t,r,k-.1,EMB,142);LB('คุณกลัวอะไร?',t,f,99,RDM,136)},
// 2 the lord of the dream
t=>{const c=at(2,'จ้าวแห่ง'),e=at(2,'ศัตรู'),v=at(2,'จอมเวท'),s=at(2,'คลิปนี้');
 SHO(t,[[0,u=>{dreamB(t,{...DRG,mx:540,my:800,mr:330,eye:0});const k=eoo(u/.5);NMC(540,1480+(1-k)*500,1.42,t,{grin:1,la:[-.8,-1.2],ra:[-.8,-1.2],look:Math.sin(t)});shok(540,950,cl((t-.45)/.7),'150,255,190',900)}],
 [c-.12,u=>{dreamB(t,{mx:300,my:720,mr:130,eye:cl(u/.6)});for(const[X,Y,s,q]of[[860,760,.72,'#ffb84a'],[200,1000,.5,'#8ad8ff']])fshS(X-u*60,Y,s,t,q,-1);jelL(880,1050,.9,t,'#ff9ad0');jelL(130,1210,.7,t,'#b8a0ff');islF(540,1460,1.9,t,'#7a5ac8','#40307a');at0(540,1460+Math.sin(t*.9+540)*14,.86,()=>throneG(0,0,1.0,'#2f9a6a','#1a5a44'));NMC(540,1450+Math.sin(t*.9+540)*14,1.02,t,{smirk:1,la:[-.4,-.7],ra:[-1.3,-1.4]})}],
 [e-.12,u=>{const d=v-e;pan(-300,840,()=>{dreamB(t,{...DRG,mx:200,my:700,mr:100});});pan(540,900,()=>{gradB(['#5a1420','#d8602a','#ffe08a']);rays(840,900,t,'255,240,190',.16)});NMC(270,1480,1.12,t,{ang:1,grin:1,look:1,ra:[-1.5,-.2],wd:.8});STRG(810,1480,1.12,t,{ang:1,open:1,look:-1,la:[-1.5,-.2],ra:[-.3,-1.6]});for(const[X,q]of[[1,-1]])mandA(620,1130,96,t);path('M540 -300 L580 500 L505 820 L575 1130 L520 2300',null,'#fff',15);glow(540,1120,190,'255,255,255',.55)}],
 [s-.12,u=>{dreamB(t,{...DRR,mx:540,my:760,mr:240,eye:.9});for(let i=0;i<4;i++)eyeF(130+i*270,1560,1.1,t+i*2,['#ff6a9a','#ffb84a'][i%2]);NMC(540,1480,1.0,t,{la:[-.2,-2.2],smirk:1})}]]);
 LB('ไนท์แมร์',t,.35,c-.12,GRN,186,'#d8ffd8');LB('จ้าวแห่งฝัน',t,c+.05,e-.12,VIO,150);LB('ศัตรูเก่าแก่',t,e,s-.12,NVY,146);LB('มีสปอยล์!',t,s,99,RDM,156)},
// 3 his looks, his horse
t=>{const h=at(3,'ผมสี'),c=at(3,'ผ้าคลุม'),r=at(3,'เขาขี่'),d=at(3,'ท่อง');
 SHO(t,[[0,u=>{const q=t>h;gradB(q?['#2a1450','#8a4ac0','#ffc0e0']:['#1c3a4a','#5a9aa8','#e8fff0']);curlW(540,860,560,t,'rgba(255,255,255,.18)',24);closeH(540,980,2.35,NMR,t,{look:Math.sin(t*1.2),smirk:q});if(q)for(let i=0;i<9;i++)spark(200+rnd(i)*680,480+rnd(i+3)*300,16+8*Math.sin(t*5+i),'#b8ffc8')}],
 [c-.12,u=>{dreamB(t,{...DRB,mx:800,my:620,mr:110});windL(540,980,t,.7,'210,235,255',5);cpR(540,1470,1.45,t*1.6,1.25);NMR(540,1470,1.2,t,{nocape:0,la:[-.9,-.4],ra:[-.9,-.4],look:-1,grin:1})}],
 [r-.12,u=>{dreamB(t,{...DRR,mx:760,my:660,mr:170,eye:0,fl:0});cldD(300,1500,1.7,'#8a2040','#ff9a8a',t);cldD(850,1540,1.8,'#a02a48','#ff9a8a',t);NMH(mix(-200,500,eoo(u/.7)),1450,1.3,t)}],
 [d-.12,u=>{dreamB(t,{mx:540,my:660,mr:150,eye:.7,fl:0});for(let i=0;i<3;i++){const X=210+i*330,Y=1010+(i%2)*170;bubb(X,Y,140);g.save();g.beginPath();g.arc(X,Y,128,0,7);g.clip();gradB([['#ffb0c8','#ffe0c0'],['#8ad8f0','#e0fff0'],['#c8a0ff','#ffd8f0']][i]);[WMZ,ODZ,GRZ][i](X,Y+230,.62,t+i,{smile:1});g.restore()}NMH(mix(-260,1300,cl(u/2.6)),1540,.85,t);for(let i=0;i<4;i++){const X=mix(-260,1300,cl(u/2.6))-240-i*90;glow(X,1400,60,'120,255,170',.4*(1-i/4))}}]]);
 LB('ขาวเหมือนชอล์ก',t,.4,h-.05,SEA,122);LB('ผมสีเขียว',t,h,c-.12,GRN,152);LB('ผ้าคลุมขาดวิ่น',t,c+.05,r-.12,NVY,126);LB('ม้าสีดำมีเขา',t,r+.1,d-.12,RDM,140);LB('ท่องไปในฝัน',t,d+.05,99,VIO,140)},
// 4 a land where sleepers fall
t=>{const s=at(4,'จะหลุด'),b=at(4,'ที่ที่'),d=at(4,'และประตู'),o=at(4,'เปิดไป');
 SHO(t,[[0,u=>{gradB(['#0a1036','#26306e','#6a5aa0'],{st:50,t});drmM(820,600,90,0,t);const R=[[250,980,WMZ,'#c86a8a'],[760,1080,ODZ,'#4a9a8a'],[330,1370,GRZ,'#e0a04a'],[800,1480,PJM,'#5a7ad0']];R.forEach(([X,Y,F,c],i)=>bedN(X+40,Y+Math.sin(t*1.4+i)*16,.58,F,t+i,{bl:c}))}],
 [s-.12,u=>{fall(t,.8,540,900);[[WMZ,300,700,.62],[ODZ,760,960,.66],[GRZ,420,1240,.6]].forEach(([F,X,Y,s],i)=>at0(X+Math.sin(t*1.3+i)*40,Y+Math.sin(t+i*2)*50,1,()=>F(0,240,s,t,{noshadow:1,wide:1,la:[-2.2+sway(t,.3),-.3],ra:[-2.2-sway(t,.3),-.3]}),Math.sin(t*.9+i*2)*.7))}],
 [b-.12,u=>{dreamB(t,{mx:540,my:640,mr:120,eye:cl((u-.6)/.5),fl:0});stairZ(-60,1500,1.25,t,1,'#ffd8ec','#b05a9a',11);stairZ(1130,1130,.95,t+.5,-1,'#d8e4ff','#5a6ac0',11);GRZ(560+Math.sin(t)*6,1085,.62,t,{wide:1,look:1,la:[-.6,-.4]});jelL(890,850,.8,t,'#ffb86a')}],
 [d-.12,u=>{const k=eoo((t-o+.1)/.6);dreamB(t,{...DRB,mx:180,my:560,mr:80});[[210,1230,.86,'#e0607a'],[850,1190,.8,'#5ab08a'],[540,1480,1.45,'#8a5ad0']].forEach(([X,Y,s,c],i)=>{islF(X,Y,s*.95,t,'#6a80d0','#34408c');dorD(X,Y+Math.sin(t*.9+X)*14,s,t+i,cl(k*1.2-i*.1),c)});if(k>0)glow(540,1200,420*k,'255,240,200',.45)}]]);
 LB('คนที่หลับ',t,.4,s-.1,NVY,156);LB('ดินแดนของเขา',t,s+.3,b-.12,PUR,126);LB('ไม่มีวันสิ้นสุด',t,at(4,'ไม่มีวัน'),d-.12,MAG,130);LB('เปิดไปหาท้องฟ้า',t,o,99,SEA,122)},
// 5 what he eats
t=>{const a=at(5,'อาหาร'),p=at(5,'คือพลัง'),d=at(5,'ในดินแดน'),n=at(5,'แทบ');
 SHO(t,[[0,u=>{gradB(['#1a0a2a','#6a2a6a','#ff9a7a']);rr(-300,1300,1800,900,0,'#3a1440');NMC(540,1500,1.35,t,{ang:1,la:[.5,1.0],ra:[.5,1.0],look:Math.sin(t*2)});path('M60 1390 H1020 L1090 1480 H-10 Z','#f4e6d0',LQ,8);ell(540,1400,190,34,LQ);ell(540,1397,180,28,'#fff');for(let i=0;i<4;i++)cobw(0,'rgba(0,0,0,0)');txt('?',540,1412,60,'#c8a0b0','center')}],
 [a-.12,u=>{dreamB(t,{mx:840,my:560,mr:90});const k=cl((t-a)/1.6);[[250,1500,GRZ,'#e0a04a'],[800,1540,WMZ,'#c86a8a']].forEach(([X,Y,F,c],i)=>{bedN(X+30,Y,.66,F,t+i,{bl:c,smile:t<p});drmS(X-120,Y-130,540+(i?60:-60),690,t+i,cl(k*1.3-i*.2))});NMC(540,1370,.92,t,{grin:1,la:[-2.4,-.4],ra:[-2.4,-.4],wd:1.1});glow(540,610,170,'255,220,250',.85*k);circ(540,610,50*k+.1,'#fff');for(let i=0;i<3;i++)curlW(540,610,(60+i*30)*k,t*4+i,['#ff9ad0','#8ad8ff','#ffe08a'][i],8)}],
 [d-.12,u=>{dreamB(t,{...DRG,moon:0});const z=mix(1.2,2.5,eoo(u/1.2));NMC(540,1000+z*430,z,t,{grin:1,la:[-1.0,-1.2],ra:[-1.0,-1.2],wd:1.2});SPT(540,1560,.52,t,{a:1,wide:1,la:[-.8,-1.4],ra:[-.8,-1.4]});for(let i=0;i<8;i++){const A=i*.785+t;glow(540+Math.cos(A)*430,900+Math.sin(A)*430,70,'150,255,190',.6)}}]]);
 LB('หิวอยู่เสมอ',t,.5,a-.1,RDM,150);LB('จิตใต้สำนึก',t,at(5,'จิตใต้'),d-.12,PUR,146);LB('แทบไม่มีใครสู้ได้',t,n,99,GRN,118)},
// 6 a man at the door
t=>{const k=at(6,'มาเคาะ'),n=at(6,'เขานอน'),f=at(6,'ฝันร้ายเรื่อง'),e=at(6,'ตามหลอก');
 SHO(t,[[0,u=>{gradB(['#0c1430','#2a3a68','#6a6a90'],{st:20,t});drmM(850,520,70,0,t);rain31(t);sanc(560,1290,1.25,'#ffd98a');rr(-300,1285,1800,900,0,'#1c2444');MNK(mix(100,330,eoo(u/1.2)),1500,1.0,t,{sad:1,look:1,ra:t>k?[-1.5+.25*Math.sin(t*16),-.7]:[.1,.2]});if(t>k)for(let i=0;i<3;i++){const v=((t-k)*2.2-i*.3)%1;if(v>0)at0(560,1060,1,()=>{g.beginPath();g.arc(0,0,50+v*110,-1.1,1.1);g.strokeStyle=`rgba(255,235,170,${1-v})`;g.lineWidth=10;g.stroke()})}}],
 [n-.12,u=>{nroom(t,{c:['#1c1230','#3a2a5a','#6a4a70'],eye:1,cu:'#4a6a8a'});clkF(260,860,1.0,t);bedN(500,1360,1.12,MNK,t,{shut:0,wide:1,c:'#8aa8c8',bl:'#5a6a9a'})}],
 [f-.12,u=>{dreamB(t,{...DRR,mx:540,my:620,mr:130,eye:1});const w=Math.max(0,(t-e)*.5);for(let i=3;i>=0;i--){const z=cl((u-i*.28)/.4);if(z>0)al(z*(1-i*.18),()=>CHD(540+(i%2?1:-1)*i*140,1330-i*36,(.82-i*.1),t+i,0))}PJM(540,1560,.86,t,{noshadow:1,wide:1,sad:1,la:[-2.6,-1.9],ra:[-2.6,-1.9]});}]]);
 LB('ก๊อก ก๊อก!',t,k,n-.12,ORA,156);LB('นอนไม่หลับ',t,at(6,'ไม่หลับ')-.2,f-.12,NVY,152);LB('ฝันร้ายเรื่องเดิม',t,f+.1,99,RDM,122)},
// 7 out of the body, into a dream
t=>{const g0=at(7,'แล้วก้าว'),h=at(7,'ที่นั่น'),c=at(7,'ถูกล่าม');
 SHO(t,[[0,u=>{const k=eoo((t-.7)/1.3);gradB(['#2a1c4a','#6a4a8a','#ffb87a']);for(let i=0;i<4;i++){rr(-20+i*300,470,220,420,10,LQ);rr(-10+i*300,480,200,400,6,'#4a3050');for(let j=0;j<3;j++)for(let q=0;q<5;q++)rr(4+i*300+q*36,500+j*130+rnd(q+i)*20,28,100-rnd(q+i)*20,3,['#c84a5a','#4a8ab0','#d8a84a','#5aa07a'][(q+j+i)%4])}rr(-300,1290,1800,900,0,'#4a2c40');SBD(540,1500,1.16,t);if(k>0){for(let i=0;i<3;i++)ring(540,1000-k*170,150+i*70,k*.9,'#8ad8ff');SPT(540,1440-k*230,.95,t,{a:.78*k,la:[-.9,-1.0],ra:[-.9,-1.0],shut:k<.6})}}],
 [g0-.12,u=>{const X=mix(180,600,cl(u/1.6));gradB(['#141c4a','#3a4a90','#8a7ac0'],{st:40,t});PJMbed(t);doorS(740,930,340,t,()=>{dreamB(t,{...DRR,moon:0});});at0(0,0,1,()=>SPT(X,1420,mix(1.1,.86,cl(u/1.6)),t,{a:.85,look:1,ra:[-1.6,-.1],la:[.4,.3]}))}],
 [h-.12,u=>{const z=mix(.8,1.2,eoo(u/2));dreamB(t,{...DRR,mx:540,my:700,mr:260,eye:0});CHD(600,1460,1.18*z/1.1,t,1);SPT(190,1560,.7,t,{a:.85,wide:1,look:1,ra:[-1.2,-.6]})}]]);
 LB('ถอดวิญญาณ',t,.7,g0-.1,SEA,140);LB('เข้าไปในฝัน',t,g0+.2,h-.1,PUR,142);LB('ใครกันนะ?',t,h+.3,c-.1,RDM,146);LB('ล่ามด้วยโซ่',t,c,99,INKB,146)},
// 8 the wrong he hid
t=>{const h=at(8,'แล้วปิด'),d=at(8,'ฝันร้าย'),m=at(8,'มันมา'),e=at(8,'ใจของ');
 SHO(t,[[0,u=>{gradB(['#1a0a24','#5a1a4a','#c85a6a']);const k=eoo((t-.5)/.8);CHD(690,1450,1.25,t,1);MNK(270,1500,1.0,t,{sad:1,look:-1,la:[.2,.5],ra:[.2,.5]})}],
 [h-.12,u=>{const k=eoo(u/.7);gradB(['#2a2440','#5a4a78','#d8a8a0']);CHD(540,1420,1.05,t,0);for(const q of[-1,1])path(`M${540+q*620} 380 H${540+q*mix(520,-6,k)} Q${540+q*mix(470,20,k)} 900 ${540+q*mix(520,-6,k)} 1480 H${540+q*620} Z`,'#a03050',LQ,9);for(let i=0;i<8;i++)path(`M${540+(i-3.5)*mix(200,120,k)*1.1} 400 V1470`,null,'rgba(60,8,24,.35)',14);rr(-60,360,1200,36,16,'#d8a84a');MNK(540,1540,.96,t,{sad:1,look:Math.sin(t*4),la:[-1.4,-.2],ra:[-1.4,-.2]})}],
 [d-.12,u=>{gradB(['#2a1a10','#a05a2a','#ffe0a0']);const z=since(t,at(8,'ไม่ได้'));at0(540,1420,1.4,()=>devZ(t));if(z>.05){path(`M260 760 L820 1340 M820 760 L260 1340`,null,LQ,62*z);path(`M260 760 L820 1340 M820 760 L260 1340`,null,'#ff3a4a',42*z)}}],
 [m-.12,u=>{gradB(['#0c1430','#3a3a80','#e08ab0'],{st:30,t});MNK(540,1540,1.35,t,{sad:1,shut:t>e,la:[.3,1.2],ra:[.3,1.2]});const k=cl((t-m)/.8);hrt(540,1130,.8*k+.01,t,'#d8386a');path('M540 1080 L520 1120 L556 1150 L536 1190',null,LQ,8*k);for(let j=0;j<3;j++)whisp(t+j*2,k,[[540,900],[640-j*160,800],[430+j*110,690],[660-j*120,560]],'190,120,220')}]]);
 LB('คนที่เคยทำร้าย',t,at(8,'ทำร้าย'),h-.12,PLM,124);LB('ปิดบังไว้',t,h+.1,d-.12,RDD,152);LB('ไม่ใช่ปีศาจ',t,at(8,'ไม่ได้'),m-.12,ORA,146);LB('จากใจของเขา',t,e,99,PUR,134)},
