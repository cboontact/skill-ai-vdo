const VIO='#5f34a0',GRN='#1f7a5a',SEA='#0f6aa8',TEA='#0e7f86',MAG='#b0287e',ORA='#c25a12';
const up1=(t,t0,d=.4)=>ss((t-t0)/d);
const ring=(x,y,r,k,c='#ffdd57')=>{if(k>0)at0(x,y,k,()=>{g.beginPath();g.arc(0,0,r,0,7);g.strokeStyle='#0c1420';g.lineWidth=20;g.stroke();g.strokeStyle=c;g.lineWidth=11;g.stroke()})};
const veil1=(k,c='4,2,18')=>{if(k>0){g.fillStyle=`rgba(${c},${k})`;g.fillRect(-300,-300,1800,2800)}};
// falling through rings of light
const fall=(t,sp=1,x=540,y=800)=>{qbg(t,2,2);for(let i=0;i<11;i++){const u=((t*.42*sp+i/11)%1),r=40+u*u*1300;g.beginPath();for(let j=0;j<=40;j++){const A=j*.15708;g.lineTo(x+Math.cos(A)*r*(1+.06*Math.sin(A*5+i*2+t*2)),y+Math.sin(A)*r*(1+.06*Math.cos(A*4+i)))}g.strokeStyle=['rgba(55,224,255,','rgba(255,79,184,','rgba(255,178,74,'][i%3]+(u*.75)+')';g.lineWidth=8+u*46;g.stroke()}for(let i=0;i<26;i++){const u=(t*.9*sp+rnd(i))%1,A=i*2.4,r=60+u*u*1200;path(`M${x+Math.cos(A)*r} ${y+Math.sin(A)*r} L${x+Math.cos(A)*r*1.12} ${y+Math.sin(A)*r*1.12}`,null,`rgba(255,255,255,${u*.7})`,3+u*7)}glow(x,y,260,'255,255,255',.75)};
const shrinkRings=(x,y,t,k,c='255,90,90')=>{if(k>0&&k<1)for(let i=0;i<3;i++){const u=cl(k*1.3-i*.15);g.beginPath();g.arc(x,y,Math.max(1,300*(1-u)),0,7);g.strokeStyle=`rgba(${c},${.9*(1-u)})`;g.lineWidth=14;g.stroke()}};
const dust=(x,y,t,k,n=46,c='#8a6a58')=>{if(k>0&&k<1)for(let i=0;i<n;i++){const u=cl(k*1.6-rnd(i)*.6);if(u>0&&u<1){const X=x+(rnd(i+5)-.5)*170+u*(160+rnd(i+9)*190),Y=y-rnd(i+2)*480-u*(60+rnd(i+7)*150);al(1-u,()=>at0(X,Y,1,()=>rr(-8,-8,16,16,3,c),u*5+i))}}};
const eoo=x=>1-(1-cl(x))**4;
const L=(s,k,bg,z=96,fg='#fff')=>lab(s,300,k,bg,fg,490,z);
const pan=(x0,w,fn)=>{g.save();g.beginPath();g.rect(x0,-300,w,2800);g.clip();fn();g.restore()};
const rays=(x,y,t,c='255,230,170',a=.12)=>{for(let i=0;i<14;i++){const A=i*.4488+t*.1;poly([[x,y],[x+Math.cos(A)*1700,y+Math.sin(A)*1700],[x+Math.cos(A+.2)*1700,y+Math.sin(A+.2)*1700]],`rgba(${c},${a})`)}};
const sword=()=>{rr(-9,-300,18,290,6,'#dfe6f2');rr(-2,-290,5,270,2,'#8a94a8');rr(-40,-22,80,16,6,GDK);rr(-9,-8,18,46,6,'#6a3f1a')};
const cvar=[[ '#1f7a4e','#4a2a86'],['#8a2a3a','#3a1a5a'],['#2a4a9a','#c9872a'],['#c9872a','#4a2a1c'],['#7a2a8a','#1c5a6a'],['#2a7a8a','#6a2a3a'],['#5a5a6a','#a02a3a']];
const KV=(i,x,y,s,t,o={})=>KG(x,y,s,t,{c:cvar[i%7][0],d:cvar[i%7][1],...o});
const dagger=()=>{path('M-7 -10 L0 -130 L7 -10 Z','#dfe8f4','#0e0b18',4);rr(-22,-14,44,10,4,GDK);rr(-6,-6,12,34,4,'#2a4a34')};
const sway=(t,a=.3,w=8)=>Math.sin(t*w)*a;
const clipR=(x,y,w,h,fn)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();fn();g.restore()};
const chnk=(x0,y0,x1,y1,n=9)=>{for(let i=0;i<=n;i++){const u=i/n;at0(mix(x0,x1,u),mix(y0,y1,u)+Math.sin(u*3.14)*34,1,()=>{ell(0,0,17,10,HGK);ell(0,0,11,5,'#a8b0c0')},i%2?.9:-.3)}};
const halfs=(x,y,s,A,B)=>{g.save();g.beginPath();g.rect(x-400,-300,400,2800);g.clip();A(x,y,s);g.restore();g.save();g.beginPath();g.rect(x,-300,400,2800);g.clip();B(x,y,s);g.restore()};
const hrt=(x,y,s,t,c)=>{heart(x,y,s*(1+.07*Math.sin(t*6)),c)};
// shots with a short dissolve: [[from, u=>draw, seconds of dissolve]]
const SHO=(t,Q)=>{for(let i=0;i<Q.length;i++){const z=i?up1(t,Q[i][0],Q[i][2]||.28):1,n=Q[i+1]?up1(t,Q[i+1][0],Q[i+1][2]||.28):0;if(z>0&&n<1)al(z,()=>Q[i][1](t-Q[i][0]))}};
const LB=(s,t,a,b,bg,z=96,fg='#fff')=>{const k=since(t,a)*(b<90?off(t,b):1);if(k>0)L(s,k,bg,z*Math.min(1,840/(tw(s,z)+z*1.3)),fg)};
const NVY='#1c2a6a',RDD='#c4222e',PUR='#6a2a9a',INKB='#241c3a';
const blueN=(t,n=60)=>{gradB(['#0a1440','#1c4488','#4a90b8'],{st:n,t});for(let i=0;i<4;i++)ell((i*330+t*16)%1500-200,520+(i%2)*260,230,40,'rgba(150,200,240,.13)')};
const closeH=(x,y,s,F,t,o)=>F(x,y+446*s,s,t,{noshadow:1,...o});
// clip 24 helpers
const flaskK=c=>{path('M-34 -220 H34 V-140 L110 20 Q112 60 70 60 H-70 Q-112 60 -110 20 L-34 -140 Z','rgba(225,245,255,.55)',LK9,10);path('M-66 -60 H66 L98 18 Q98 46 66 46 H-66 Q-98 46 -98 18 Z',c);glow(0,0,120,'220,200,255',.5)};
const ingK=(x,y,s,t)=>at0(x,y,s,()=>{path('M-170 0 L-130 -110 H130 L170 0 Z','#9ab8cc',LK9,8);path('M-130 -110 L-90 -150 H170 L130 -110 Z','#eefaff',LK9,6);path('M130 -110 L170 -150 L210 -40 L170 0 Z','#6a8aa0',LK9,6);path('M-120 -28 L-96 -88 M-84 -28 L-66 -78',null,'#fff',9)});
const shelfK=t=>{for(let r=0;r<2;r++){rr(-40,560+r*230,1160,26,6,LK9);rr(-40,564+r*230,1160,16,4,'#8a5a3a');for(let i=0;i<9;i++){const X=60+i*124+r*40,c=['#ff8a5a','#6ae0c0','#ffd65a','#8a9aff','#ff8ab8'][(i+r*2)%5];if((i+r)%3==2){rr(X-40,470+r*230,30,90,4,LK9);rr(X-36,474+r*230,22,86,3,c);rr(X-6,484+r*230,30,76,4,LK9);rr(X-2,488+r*230,22,72,3,'#e8dcc0')}else at0(X,540+r*230,.42,()=>flaskK(c))}}glow(540,320,420,'255,240,200',.5)};
const wcitS=t=>{mount(180,850,1.1,'#7aa8b8','#6a98a8');mount(920,850,1.2,'#7aa8b8','#6a98a8');for(let i=0;i<9;i++){const X=170+i*92,h=120+rnd(i+2)*170,c=['#e0b060','#c8904a','#f0cc84'][i%3];path(`M${X-34} 850 V${850-h} Q${X} ${800-h} ${X+34} ${850-h} V850 Z`,c,LK9,6);for(let r=0;r<(h/54|0);r++)rr(X-16,866-h+r*50,32,22,5,'#7ae0ff')}acac(60,870,.7);acac(1020,872,.75)};
const cradleO=(t,k)=>{for(let i=0;i<10;i++){const A=i*.628+.3,R=k*(300+rnd(i)*260);at0(540+Math.cos(A)*R,900+Math.sin(A)*R+k*k*120,1-k*.4,()=>poly([[-40,-22],[34,-34],[20,40]],'rgba(200,240,255,.85)',LK9,5),A+k*3)}};
const psnP=(x,y,s,t,o={})=>MACL(x,y,s,t,{sk:'#c88a5c',skd:'#9a6440',brow:'#2a1a12',c:'#4a6ab0',d:'#3a3e48',hat:()=>{slickh('#d8d4cc','#fff');roundg()},...o});
// rings that close in on the block: force and sound go in
const inK=(x,y,t,k,c='190,150,255',R=560)=>{for(let i=0;i<6;i++){const u=(t*.75+i/6)%1,r=R*(1-u)+20;g.beginPath();for(let j=0;j<=90;j++){const A=j*.0698,q=r+9*(1-u)*Math.sin(A*16-t*12);g.lineTo(x+Math.cos(A)*q,y+Math.sin(A)*q*.86)}g.strokeStyle=`rgba(${c},${.85*k*Math.sin(u*3.14)})`;g.lineWidth=4+9*u;g.stroke()}};
// strength bar
const meterK=(x,y,k,t)=>at0(x,y,1,()=>{rr(-300,-34,600,68,34,LK9);rr(-290,-24,580,48,24,'#2c2468');if(k>.02){rr(-290,-24,Math.max(48,580*k),48,24,CM('#7a6aff','#ff8ae0',k));rr(-272,-16,Math.max(12,544*k),10,5,'rgba(255,255,255,.55)')}});
const swingK=(px,py,s,r)=>at0(px,py,1,()=>sledge(0,-560*s,s,0),r);
const bulK=(x,y,r=0,s=1)=>at0(x,y,s,()=>{path('M-120 0 H-26',null,'rgba(255,220,120,.55)',12);path('M-26 -11 H10 Q34 -8 40 0 Q34 8 10 11 H-26 Z','#ffd060',LK9,5)},r);
const fistK=(x,y,s,r=0)=>at0(x,y,s,()=>{path('M-420 -70 H-80 V80 H-420 Z','#4a5668',LK9,8);path('M-110 -92 Q-60 -110 40 -100 Q110 -90 112 -40 V44 Q106 96 40 102 H-60 Q-110 100 -110 70 Z','#e8b48c',LK9,8);for(let i=0;i<3;i++)path(`M40 ${-48+i*46} H108`,null,LK9,6);path('M-60 -20 Q0 -36 30 6 Q20 34 -40 26','#e8b48c',LK9,6)},r);
const eqK=(s,x,y,z,c='#fff')=>txt(s,x,y,z,c,'center',INK,22);
// clip 25 helpers
const kf=(a,b,t,p,q)=>mix(a,b,ss((t-p)/(q-p)));
const CRI='#b8202e',JAD_y='#14786a',NAV='#1f2f78',PLM='#6a2a7a',AMB='#b8641a';
// Su Muyu under his umbrella: k 0 shut .. 1 open
const SMU=(x,y,s,t,k=1,o={},r=-.13)=>{at0(x,y,s,()=>umb(136,-346,1.3,r+Math.sin(t*1.2)*.02,k,t));SMY(x,y,s,t,{ra:[-.35,-2.55],...o});at0(x,y,s,()=>{circ(136,-346,18,LKL);circ(136,-346,14.5,'#f4d0b0')})};
const nm=(s,x,y,k,bg,z=54)=>{if(k>0)hud(()=>pill(x,y,s,z,bg,'#fff',k))};
const mir=(x,fn)=>at0(x,0,1,()=>{g.scale(-1,1);fn()});
const down=(F,x,y,s,t,k,d=1,o={})=>at0(x+d*120*k,y-30*Math.sin(k*3.14)*4,1,()=>F(0,0,s,t,{noshadow:1,shut:k>.5,wide:0,yell:k>0&&k<.5,...o}),d*1.45*ss(k));
const poisn=(x,y,t,n=12,c='150,230,90')=>{for(let i=0;i<n;i++){const u=(t*.45+rnd(i))%1,X=x+(rnd(i*3)-.5)*230+Math.sin(t*2+i)*14;al(Math.sin(u*3.14),()=>{circ(X,y-u*420,9+rnd(i*5)*15,`rgba(${c},.55)`);circ(X-4,y-u*420-4,4,'rgba(255,255,255,.7)')})}};
const swirl=(t,x=540,y=820,c=['255,170,240','150,220,255','255,220,150'])=>{for(let i=0;i<9;i++){const u=(t*.28+i/9)%1,r=40+u*u*1150;g.beginPath();for(let j=0;j<=60;j++){const A=j*.105+t*.8+i;g.lineTo(x+Math.cos(A)*r*(1+.09*Math.sin(A*3+i+t*2)),y+Math.sin(A)*r*(1+.09*Math.cos(A*4+i)))}g.strokeStyle=`rgba(${c[i%3]},${.65*Math.sin(u*3.14)})`;g.lineWidth=6+u*36;g.stroke()}};
const beamL=(x,w,a=.5,c='255,240,180')=>{const q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},${a*.35})`);poly([[x-w*.5,-200],[x+w*.5,-200],[x+w*1.2,1300],[x-w*1.2,1300]],q)};
// clip 27 helpers: hd = where a hand stretched out sideways is (q 1 right, -1 left)
const hd=(x,y,s,q=1)=>[x+q*270*s,y-316*s],OUTR=[-1.45,-.1],OUTL=[-1.45,-.1];
const DKY='#1c1020';
const vicT=(F,x,y,s,t,k,o={})=>F(x,y+k*26,s,t,{wide:k<.55,shut:k>=.55,sad:1,tilt:.12*k,...o});
const stepsY=(t,k,o={})=>{for(let i=0;i<9;i++){const u=i/8,X=230+u*560,Y=1190-i*66,w=130-i*3,on=k*9>i;if(on)glow(X,Y,120,i==8?'255,240,170':'255,200,120',.55);rr(X-w/2-5,Y-5,w+10,50,8,LKL);rr(X-w/2,Y,w,38,6,on?(i==8?'#ffe27a':i==7?'#ffc06a':'#f0a060'):'#6a76b0');txt('一二三四五六七八九'[i],X,Y+31,30,on?'#5a1a18':'#26305a')}};
const orbsY=(t,k,x=540,y=800)=>{for(let i=0;i<10;i++){const X=x-300+(i%5)*150,Y=y-90+(i/5|0)*180,last=i==9,u=last?0:cl(k*3.2-i*.24);if(u<1){glow(X,Y+u*220,96*(1-u*.6),last?'255,200,90':'110,200,255',.7*(1-u));circ(X,Y+u*260,54*(1-u*.5),LKL);al(1-u,()=>{circ(X,Y+u*260,48*(1-u*.5),last?mix(1,0,0)&&'#ffc24a':'#5ac0f4');circ(X-14,Y-16+u*260,12*(1-u*.5),'rgba(255,255,255,.85)')})}if(u>0&&!last){g.beginPath();g.arc(X,Y,50,0,7);g.setLineDash([16,14]);g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=5;g.stroke();g.setLineDash([])}}};
const hallN=t=>hallI(t,{c:['#101a50','#2a4a9a','#6aa0d8'],p:'#2a3a86',b:'#1a2460',g:'#4a62a8',g2:'#141a46'});
const redN=(t,o={})=>{gradB(o.c||['#2a0f40','#8a2050','#ff8a5a'],{st:24,t});mtnC(1130,o.m||'#4a1848',6,190);ground2(1180,o.f||'#6a2a5a',o.f2||'#200c2a')};
// clip 28 helpers
const ICB='#1f3f8a',NGT=['#0a1440','#28468e','#8ab4dc'],DAY=['#4a8ad0','#a8d4f0','#f4fbff'],DUSK=['#3a2a7a','#a05aa8','#ffb8a0'];
const riverish=t=>{path('M-200 1060 Q540 1010 1400 1060 V2300 H-200 Z','#2a1a58');for(let i=0;i<16;i++){const Y=1080+i*i*3;path(`M${((rnd(i)*1500+t*(20+i*4))%1500)-200} ${Y} q50 -10 ${110+i*8} 0`,null,i%3?'#6a3a98':'#ff9a8a',5)}};
const two=(t,k,a,b)=>{if(k<1)al(1-k,a);if(k>0)al(k,b)};
const S=[
// 1 the name is a poem
t=>{const b=at(1,'แต่คน'),d=at(1,'แทบ');
 SHO(t,[[0,u=>{gradB(['#141a5a','#4a4ab0','#f0a8c8'],{st:60,t});mnL(700,760,190);mtnC(1130,'#5a5ab0',3,200);ground2(1200,'#dfe8ff','#6a7ac8');brA(-30,1080,1.62,t,cl((t+.5)/1.9),0,{sn:1});snowF(t,80);plmP(t,9)}],
 [b-.12,u=>{yardS(t,{c:['#1a0f4a','#5a2a90','#d870a8'],g:'#d8c8f0',g2:'#5a3a90',r:'#3a2468',w:'#a890d0',m:'#5a3a90'});const k=ss((t-b-.1)/1.4);OLDL(540,1270,1.24,t,{sad:1,wide:t<d&&t>b+.4,shut:t>d+.35,blood:t>d,tilt:t>d?-.1:0,la:[-.3,-.9]});pvn(540,1270,1.24,t,k);snowF(t,60)}]]);
 LB('สวยเหมือนบทกวี',t,at(1,'สวย')-.05,b-.15,MAG,112);LB('แทบไม่มีทางรอด!',t,d-.05,99,CRI,112)},
// 2 it is not a sword art
t=>{const f=at(2,'ฟัง'),m=at(2,'แต่จริง'),p=at(2,'ยาพิษ'),w=at(2,'จากตำนาน'),x=at(2,'คลิปนี้');
 SHO(t,[[0,u=>{yardS(t,{c:DAY,m:'#9ac0e0'});plmT(540,1230,.94,t,cl(t/1.0+.2),{sn:.95});snowF(t,80);plmP(t,14)}],
 [f-.1,u=>{gradB(['#12306a','#3a8ac0','#d8f0fa']);mtnC(1120,'#7ab0d8',5,240);ground2(1190,'#eaf6ff','#6a9ac8');plmP(t,20,'#e8304a',2);SMY(520,1250,1.14,t,{ang:1,wind:1.2,la:[-1.0,-.3],ra:[-1.35,-.4],rh:()=>jian(0,0,.95,.7+Math.sin(t*3)*.3)});for(let i=0;i<3;i++)slashA(560,860,330+i*40,-.4+i*.9,cl((t-f-.2-i*.42)/.6),'220,245,255',70);snowF(t,50)}],
 [m-.1,u=>{gradB(['#2a0f50','#9a2a70','#ff9a8a'],{t});rays(540,820,t,'255,190,210',.14);const k=Math.min(1.04,Math.max(.02,since(t,m-.05)));botP(540,985,1.2*k,t,{r:Math.sin(t*1.6)*.05,k:cl((t-m)/1.0)});vapP(540,540,t,ss((t-p)/.4),'190,90,255',7,300);if(t>p)poisn(540,1180,t,10,'255,110,170')}],
 [w-.12,u=>{riverB(t,0);mnL(540,800,280);lilies(1190,t,16,.62);SMU(240,1250,.92,t,1,{wind:.4});BHH(845,1250,.96,t,{});SCH(545,1262,1.06,t,{});snowF(t,40,.7)}],
 [x-.1,u=>{capB(t,{c:['#2a5ab0','#7ac0e0','#fff0c0'],m:'#5a9ab0',g:'#e0b07a'});plmP(t,14);SMY(290,1240,1.1,t,{smile:1});BHH(790,1240,1.12,t,{ra:[-.5,-2.2]})}]]);
 if(t<f-.08){const k=Math.min(1,since(t,.3));V('หิมะร่วง',150*Math.max(.05,k),'#d81f3c',400);if(t>.75)V('หนึ่งกิ่งเหมย',150*Math.max(.05,Math.min(1,since(t,.75))),'#ffdd57',560)}
 LB('วิชากระบี่?',t,at(2,'วิชา')-.05,m-.15,ICB,130);LB('จริงๆ คือยาพิษ!',t,p-.12,w-.15,CRI,118);
 if(t>w&&t<x-.1)V('ตำนานนทีมืด',140*Math.max(.05,Math.min(1,since(t,w+.15))),'#ffdd57',420);LB('มีสปอยล์!',t,x+.2,99,CRI,130)},
// 3 the maker
t=>{const n=at(3,'นายท่าน'),h=at(3,'สำนักที่'),w=at(3,'ว่ากัน'),r=at(3,'อันดับ');
 SHO(t,[[0,u=>{tangR(t);TGE(300,1262,1.1,t,{ra:[-1.0,-.4],rh:()=>{path('M0 -30 L60 150',null,LKL,20);path('M0 -30 L60 150',null,'#a8703a',11)}});cauP(775,1130,.95,t);vapP(775,1000,t,1,'255,120,190',6,460);if(t>1.2)plmF(775,1010-Math.abs(Math.sin(t*2))*60,1.8,'#e8304a',t)}],
 [h-.1,u=>{gradB(['#103a5a','#2a9a90','#d8f0b8']);mtnC(1080,'#4aa088',4,220);hallC(540,1130,1.42,{two:1,wall:'#2a7a5a',pil:'#0e4a3a',roof:'#1c4a5a',roofd:'#0e2a38',win:'#c8ff9a'});ground2(1130,'#7ab07a','#1c4a3a');for(const [i,X] of[[0,130],[1,950]]){at0(X,1160,1.5,()=>vialS(0,0,1,i?'#8a6ae0':'#d84a6a'));vapP(X,1070,t+i,1,i?'170,120,255':'255,110,160',5,420)}txt('唐門',540,760,86,'#ffe08a','center',LKL,18)}],
 [w-.1,u=>{gradB(['#1a1a5c','#5a3aa8','#e89ad0'],{st:30,t});rays(540,800,t,'255,210,240',.12);for(const [X,H,z] of[[250,360,0],[620,250,1]]){rr(X-155,1210-H,310,H+60,10,LKL);rr(X-146,1219-H,292,H+60,6,z?'#e8b440':'#7a6ab8');txt(z?'2':'1',X,1220-H+150,150,'#fff','center',LKL,18)}path('M150 850 C150 660 350 660 350 850 Z','#2a2050',LKL,8);txt('?',250,835,130,'#a89ae0');glow(620,800,300,'255,120,170',.6);const k=Math.min(1.05,Math.max(.02,since(t,w+.2)));at0(620,960,k,()=>botP(0,-128,.8,t,{}));TGE(895,1250,.92,t,{la:[-1.15,-.5]})}]]);
 LB('คนปรุงพิษ',t,at(3,'ปรุง')-.05,h-.15,JAD_y,130);if(t<h-.1)nm('นายท่านรอง สำนักถัง',400,1150,since(t,n),'#14493e',52);LB('สำนักแห่งพิษ',t,at(3,'ขึ้นชื่อ')-.1,w-.15,PUR,126);LB('ว่ากันว่า...',t,w+.05,r-.12,NVY,110);LB('อันดับ 2 ในใต้หล้า!',t,r-.05,99,CRI,100)},
// 4 the poisoned one
t=>{const n=at(4,'มู่หมิง'),l=at(4,'ผู้นำ'),o=at(4,'องค์กร'),z=at(4,'หวาดกลัว');
 SHO(t,[[0,u=>{hallI(t,{c:['#0f2a4a','#2a7a90','#b8e8d8'],p:'#1f5a78',b:'#123a58',g:'#4a90a0',g2:'#0f2a40'});for(const q of[-1,1])ASN(q>0?0:2,540+q*375,1215,.82,t+q,{shut:1,noshadow:1});const k=ss((t-at(4,'โดนพิษ')+.1)/1.2)*(1-ss((t-l+.3)/.4));OLDL(540,1262,1.22,t,{ang:t>l-.1,sad:k>.3&&t<l,ra:t>l-.1?[-.75,-.3]:undefined,rh:t>l-.1?()=>swdM(0,0,.62,t,.2):0});pvn(540,1262,1.22,t,k)}],
 [o-.1,u=>{gradB(['#1c0f48','#7a2a7a','#ff9a6a'],{st:30,t});al(.95,()=>at0(540,1080,1,()=>OLDL(0,420,1.75,t,{ang:1,pow:'255,120,60',noshadow:1})));riverish(t);for(let i=0;i<5;i++)ASN(i,110+i*215,1235-(i%2)*30,.84,t+i,{noshadow:1,rh:i%2?()=>jian(0,0,.62,.5):0,lh:i%2?0:()=>dagg(0,0,.8,-.4),pow:t>z-.1?'255,60,60':0})}]]);
 LB('คนที่โดนพิษ',t,at(4,'โดนพิษ')-.05,l-.15,PUR,126);if(t<o-.1)nm('มู่หมิงเช่อ',540,1150,since(t,n),'#4a2a7a',64);LB('ผู้นำของนทีมืด',t,l-.05,o-.15,NVY,116);LB('องค์กรนักฆ่า',t,o,z-.15,PLM,122);LB('ทั้งยุทธภพหวาดกลัว',t,z-.1,99,CRI,96)},
// 5 the promise
t=>{const g0=at(5,'แล้วสัญญา'),y=at(5,'อีกสาม'),r=at(5,'จะกลับ'),z=at(5,'ตัดสิน');
 SHO(t,[[0,u=>{gradB(['#c4502a','#ffa040','#fff0b0']);mtnC(1090,'#d8783a',4,220);ground2(1180,'#c8803a','#5a2a1a');for(let i=0;i<14;i++){const v=(t*.35+rnd(i))%1;at0((rnd(i*3)*1300+t*90)%1300-100,v*1300,1,()=>path('M0 -16 Q20 0 0 18 Q-20 0 0 -16 Z','#d83a1a'),t*2+i)}const d=Math.sin(t*7)*16;OLY(290+d,1245,1.12,t,{ang:1,wind:1.1,ra:[-1.2,-.4],rh:()=>swdM(0,0,.62,t,.85)});TGY(800-d,1245,1.1,t,{ang:1,wind:1.1,smirk:0,la:[-1.2,-.4],lh:()=>jian(0,0,.85,-.85)});sparkL(545,790,(t*1.7)%1,14)}],
 [g0-.1,u=>{gradB(['#5a2a7a','#ff7a5a','#ffe08a']);glow(540,820,520,'255,240,180',.9);circ(540,820,150,'#fff4c0');mtnC(1090,'#8a4a80',7,150);ground2(1180,'#7a4a70','#2a1638');OLY(300,1245,1.12,t,{la:[-.25,1.15],ra:[-.25,1.15],smile:1});TGY(790,1245,1.1,t,{la:[-.25,1.15],ra:[-.25,1.15],smile:1})}],
 [y-.12,u=>{const v=cl((t-y)/(r-y-.1)),w=v*2.999,i=w|0,f=w-i,Q=[['#3a8ad0','#a8e0f0','#fff8d8','#8ad07a','#2a6a4a'],['#2a9ab0','#8ae0b0','#f0ffd0','#5ab06a','#1c5a3a'],['#c8582a','#ffb050','#fff0c0','#d89a4a','#6a3a1a'],['#2a4a90','#8ab8e8','#f0f8ff','#f0f8ff','#7a9ac8']],c=Q[i].map((x,j)=>CM(x,Q[i+1][j],f));gradB(c.slice(0,3));ground2(1190,c[3],c[4]);plmT(540,1230,1.15,t,w<1.2?1-w/1.2:cl((w-2.2)/.7),{lf:Math.max(0,Math.sin(Math.min(1,w/2.2)*3.14)),sn:cl(w-1.9)});al(cl(w-1.9),()=>snowF(t,60));txt(String(Math.max(1,Math.round(30*v))),540,1010,330,'#fff','center',LKL,44)}],
 [r-.1,u=>{yardS(t,{c:['#2a2a6a','#6a7ac8','#f0c8d8'],g:'#f0f4ff'});TGE(790,1250,1.12,t,{ang:1,wind:.8});OLDL(290,1250,1.12,t,{ang:1,wind:.8,ra:[-.7,-.3],rh:()=>swdM(0,0,.6,t,.25)});snowF(t,80)}]]);
 LB('เคยสู้กันมาแล้ว',t,at(5,'เคยสู้')-.05,g0-.15,ORA,112);LB('สัญญากันไว้',t,g0+.1,y-.15,PLM,122);LB('อีก 30 ปี',t,y-.02,r-.15,NVY,140);LB('ตัดสินกันอีกครั้ง!',t,z-.25,99,CRI,108)},
// 6 bolts from the dark
t=>{const h=at(6,'บาดเจ็บ'),a=at(6,'แล้วจู่'),l=at(6,'ลูกธนู'),m=at(6,'มีคน');
 SHO(t,[[0,u=>{yardS(t,{c:['#1c2a78','#5a6ac8','#f0a8b8'],m:'#6a7ac0'});plmT(975,1190,.95,t,1,{sn:.9});const b=t>h-.1,d=b?0:Math.sin(t*8)*26;OLDL(262+d,1250,1.1,t,{ang:!b,sad:b,blood:b,tilt:b?.12:0,wind:1,ra:b?[-.5,-.2]:[-1.15,-.35],rh:()=>swdM(0,0,.62,t,.9)});TGE(812-d,1250,1.1,t,{ang:!b,sad:b,blood:b,smirk:0,tilt:b?-.12:0,wind:1,la:b?[-.35,-1.7]:[-1.3,-.2],lh:()=>{glow(0,0,110,'255,80,140',.9);plmF(0,-20,1.6)}});if(!b){slashA(500,840,300,.2,cl((t*1.25)%1),'190,255,240',64);for(let i=0;i<4;i++){const v=(t*1.6+i/4)%1;plmF(700-v*380,850+Math.sin(i*2+v*4)*60,1.0,'#e8304a',t*6)}}else sparkL(540,860,(t-h+.1)/.6,20,'255,150,160');snowF(t,80)}],
 [a-.1,u=>{gradB(['#070a26','#182458','#3a5a90']);for(let i=0;i<7;i++){const X=-20+i*180;path(`M${X} 1300 C${X-150} 1150 ${X-120} 900 ${X-20} 840 C${X+110} 880 ${X+150} 1130 ${X+40} 1300 Z`,i%2?'#0c1438':'#101c48',LKL,6)}ground2(1210,'#8aa4d0','#1c2c60');for(let i=0;i<4;i++)eyeY(170+i*250,980+(i%2)*90,1.05,t+i);const k=(t-l+.05)/.5;if(k>0)for(let i=0;i<9;i++){const v=cl((t-l+.05-(i%5)*.13)/.42);if(v<1&&v>0)arO(1240-v*1500,640+i*72+v*40,1.15,3.05,330)}snowF(t,60,.8)}],
 [m-.12,u=>{gradB(['#1c0f40','#5a2a7a','#f08a8a'],{st:20,t});mnL(560,740,230,'#ffe0d8');roofC(540,1200,560,230,'#2a2250','#16102e');path('M250 970 Q540 950 830 970',null,'#fff',20);for(let i=2;i>=0;i--)ASN(i,175+i*290,1010+(i==1?-14:0),.78,t+i,{noshadow:1,pow:'255,70,60',ra:[-1.2,-.3],rh:()=>at0(0,0,1.0,()=>xbow(t))});snowF(t,60)}]]);
 LB('เจ็บสาหัสทั้งคู่',t,h-.05,a-.15,PUR,112);LB('ลูกธนูจากเงามืด!',t,l-.05,m-.15,CRI,108);LB('มีคนรอเก็บทั้งคู่!',t,m+.2,99,NVY,104)},
// 7 the umbrella
t=>{const p=at(7,'พุ่ง'),h=at(7,'ช่วย'),d=at(7,'ศึกนี้'),x=at(7,'สิ้นใจ'),q=at(7,'แต่พิษ'),i0=at(7,'เข้าไปอยู่');
 SHO(t,[[0,u=>{gradB(['#0f2a6a','#3a80c8','#d0ecff'],{st:30,t});mnL(560,720,230);ground2(1200,'#eaf4ff','#5a80c0');const k=eo5(t/.7);SMU(500,mix(700,1255,k),1.14,t,1,{ang:1,wind:1.2});snowF(t,80)}],
 [p-.12,u=>{yardS(t,{c:['#1c3a8a','#5a9ad8','#e0f4ff']});OLDL(265,1255,1.02,t,{sad:1,blood:1,tilt:.1});SMY(520,1250,1.12,t,{ang:1,wind:1.4,ra:[-1.35,-.25]});umbF(790,870,235,t*7);for(let i=0;i<5;i++){const v=((t-p)*1.5+i/5)%1;if(v<.5)arO(1300-v*2*330,690+i*90,1.05,3.14,220);else{const w=(v-.5)*2;al(1-w,()=>arO(970+w*180,690+i*90+w*w*260,1.05,3.14+w*5))}}sparkL(970,860,((t-p)*2)%1,10);snowF(t,60)}],
 [d-.1,u=>{yardS(t,{c:['#3a2a7a','#8a6ac0','#ffc8d0'],g:'#f4f0ff'});plmT(910,1200,1.05,t,1,{sn:.9});const k=ss((t-x+.35)/.8);down(TGE,850,1250,1.08,t,k,-1,{sad:1,smirk:0});snowF(t,70);plmP(t,18)}],
 [q-.1,u=>{gradB(['#1a0f48','#6a2a98','#ff8ab0'],{st:20,t});const k=ss((t-q-.15)/1.7);OLDL(540,1470,1.62,t,{sad:t<i0,wide:t>=i0,blood:1,noshadow:1});pvn(540,1470,1.62,t,k);poisn(540,1150,t,10,'220,90,255');snowF(t,40)}]]);
 if(t<p-.1)nm('ซูมู่อวี่ นักฆ่าถือร่ม',540,1150,since(t,.45),'#24408e',54);LB('ช่วยไว้ได้ทัน!',t,h-.05,d-.15,ICB,122);LB('นายท่านรองสิ้นใจ',t,x-.15,q-.15,PLM,104);LB('แต่พิษเข้าตัวแล้ว!',t,i0-.1,99,CRI,102)},
// 8 the only one who could cure it
t=>{const c=at(8,'คนที่แก้'),o=at(8,'มีแค่'),d=at(8,'ซึ่ง'),e=at(8,'ตายไป');
 SHO(t,[[0,u=>{gradB(['#0f4a5a','#3aa8a0','#f0f8c8']);rays(540,780,t,'255,255,230',.14);ground2(1190,'#5aa898','#12404a');OLDL(300,1250,1.14,t,{sad:1,la:[-.3,-1.6]});pvn(300,1250,1.14,t,.9);botP(770,960,.95,t,{r:Math.sin(t*2)*.05});for(let i=0;i<3;i++){const k=since(t,c+i*.25);if(k>0)txt('?',600+i*165,590-(i%2)*50,150*k,'#fff','center',LKL,22)}}],
 [o-.1,u=>{gradB(['#0a2a3a','#1f6a62','#e8d070']);beamL(540,330,.55,'255,245,190');ground2(1190,'#3a7a62','#0c2a2a');ell(540,1255,260,34,'rgba(255,245,190,.6)');TGE(540,1250,1.2,t,{ra:[-.9,-1.5],rh:()=>vialS(0,-34,1.1,'#7ae0a0')})}],
 [d-.1,u=>{yardS(t,{c:['#4a5a80','#8a9ab8','#dfe4ee'],m:'#8a98b4',r:'#48506a',w:'#c4cad8'});rr(300,960,250,300,60,LKL);rr(311,971,228,300,52,'#8a92a8');txt('唐',425,1130,120,'#3a4056');path('M306 1000 Q340 930 425 938 Q510 930 544 1000 Q425 966 306 1000 Z','#fff',LKL,6);ell(425,1262,190,30,'#fff');const k=Math.min(1,Math.max(0,since(t,e-.1)));plmF(425,1236,1.6*k);OLDL(800,1252,1.08,t,{wide:1,la:[-.8,-1.7],ra:[-.8,-1.7]});snowF(t,80)}]]);
 LB('ใครแก้พิษนี้ได้?',t,c-.05,o-.15,TEA,112);LB('คนปรุงคนเดียว',t,at(8,'คนปรุง')-.1,d-.15,JAD_y,116);LB('เพิ่งตายไป!',t,e-.1,99,CRI,130)},
