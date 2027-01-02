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
const S=[
// 1 the palm
t=>{const d=at(1,'ดูดพลัง'),h=at(1,'ไปได้หมด'),b=at(1,'แต่คน'),o=at(1,'เจ้าของ');
 SHO(t,[[0,u=>{gradB(['#081a4a','#1a4a9a','#5aa8d8'],{st:60,t});rays(540,900,t,'255,120,90',.10);const z=mix(.55,1.12,eo5(t/1.1));blkq(540,900,t,430*z,1,'255,70,50',11);palmY(540,900,z,t,ss((t-.35)/.8),{r:Math.sin(t*1.3)*.04})}],
 [d-.1,u=>{bambR(t,{c:['#0f4a5a','#2a9a90','#c0f0d0']});const k=cl((t-d)/2.2);vicT((...a)=>ASN(0,...a),215,1240,1.04,t,k,{hc:CM('#1c1826','#e8ecf4',k),hl:'#fff',la:[-.7,-.4],ra:[-.7,-.4]});MCL(840,1240,1.1,t,{la:OUTL,lh:()=>hnY(t),wind:1.2,ang:1});blkq(...hd(840,1240,1.1,-1),t,120,.9);drnS(270,900,...hd(840,1240,1.1,-1),t,1-ss((t-h-.9)/.5))}],
 [b-.12,u=>{redN(t,{c:['#1a1450','#5a3a9a','#f0a0a0'],m:'#2c2060',f:'#5a4a90',f2:'#1a1238'});const k=ss((t-o+.5)/.7);yamaG(540,560,1.12,t,k*.95);SCH(540,1250,1.12,t,{ang:t<o,wide:t>=o,smirk:0,ra:[-.5,-2.2],rh:()=>hnY(t,DKY,'255,60,40',1.1),vein:k>.3})}]]);
 LB('ดูดพลังได้ทั้งชีวิต',t,d,b-.15,NAV,100);LB('ใครจ่ายแพงที่สุด?',t,b+.1,o-.12,PLM,108);LB('เจ้าของฝ่ามือเอง!',t,o,99,CRI,110)},
// 2 the title
t=>{const n=at(2,'หัตถ์'),w=at(2,'วิชา'),d=at(2,'ตำนาน'),s=at(2,'ซีรีส์'),x=at(2,'คลิปนี้');
 SHO(t,[[0,u=>{gradB(['#0a3a4a','#1f8a88','#c0f0d0'],{st:30,t});rays(540,820,t,'255,250,210',.16);yamaG(540,690,1.12,t,1,{a:1});palmY(540,1090,.84,t,1);for(let i=0;i<10;i++){const v=(t*.35+rnd(i))%1;al(Math.sin(v*3.14),()=>fireU(90+rnd(i*3)*900,1300-v*500,.22,t))}}],
 [d-.12,u=>{riverB(t,0);mnL(540,800,290);lilies(1190,t,18,.62);SMU(250,1250,.92,t,1,{wind:.4});MCL(835,1250,.96,t,{rh:()=>sabY(.72,.35),ra:[-.5,-.5]});SCH(540,1260,1.06,t,{smirk:1});petals(t,12,'#ff6a7a')}],
 [x-.1,u=>{capB(t,{c:['#2a5ab0','#7ac0e0','#fff0c0'],m:'#5a9ab0',g:'#e0b07a'});petals(t,14);SMY(300,1240,1.1,t,{smile:1});SCH(780,1240,1.1,t,{la:[-.7,-1.9],lh:()=>dagg(0,0,.9,-.2)})}]]);
 if(t>n-.05&&t<d-.1){const k=Math.min(1.06,since(t,n-.05));V('หัตถ์พญายม',165*Math.max(.05,k),'#ffdd57',430)}
 if(t>d-.1&&t<x)V('ตำนานนทีมืด',140*Math.max(.05,Math.min(1,since(t,d))),'#ffdd57',420);LB('มีสปอยล์!',t,x+.15,99,CRI,130)},
// 3 only for the leader
t=>{const h=at(3,'องค์กร'),r=at(3,'ที่รวม'),v=at(3,'วิชานี้'),l=at(3,'ผู้นำสูงสุด'),b=at(3,'แต่ขนาด'),n=at(3,'ไม่กล้า');
 SHO(t,[[0,u=>{riverB(t,0);mnL(540,700,180);for(let i=0;i<5;i++)ASN(i,120+i*210,1190-(i%2)*36,.74,t+i,{noshadow:1,rh:i%2?()=>jian(0,0,.6,.5):0,lh:i%2?0:()=>dagg(0,0,.8,-.4)})}],
 [r-.1,u=>{hallI(t);for(let i=0;i<3;i++){const k=since(t,r+i*.22);if(k>0)CLN(i,215+i*322,1240,.98*Math.min(1,k),t+i)}}],
 [v-.1,u=>{hallN(t);rays(540,760,t,'255,220,150',.12);bokY(540,800,1.25*Math.min(1,Math.max(.01,since(t,v))),t,{gl:'255,90,60',r:Math.sin(t)*.03});const k=ss((t-l+.4)/.5);al(k,()=>OLDL(540,1330,.86,t,{la:[-1.0,-2.0],ra:[-1.0,-2.0]}));for(const i of[0,1,2,3])ASN(i,[110,970,250,830][i],1290+(i>1?-70:0),.7,t+i,{shut:1,noshadow:1})}],
 [b-.1,u=>{hallI(t,{c:['#4a2a10','#c8823a','#ffe0a0'],p:'#a84a2a',b:'#6a2a1a',g:'#b87a4a',g2:'#4a2418'});const k=ss((t-n+.15)/.45);bokY(790,850,.95,t,{gl:'255,60,40',r:.08});blkq(790,850,t,240,.55);OLDL(330+(-30)*k,1240,1.14,t,{sad:k>.3,shut:k>.6,tilt:-.12*k,ra:[mix(-1.1,-.5,k),mix(-.5,-2.1,k)]});if(k>0)at0(790,850,Math.min(1,k),()=>{for(const q of[-1,1]){path(`M${-150*q} -190 L${150*q} 190`,null,LKL,46);path(`M${-150*q} -190 L${150*q} 190`,null,'#e0303a',26)}})}]]);
 LB('องค์กรนักฆ่า',t,h-.05,r-.15,PLM,120);LB('สามตระกูล',t,r+.2,v-.15,CRI,124);if(t<v-.1){nm('ซู',215,1140,since(t,r+.2),'#2a54b0',74);nm('มู่',537,1140,since(t,r+.45),'#8a2aa0',74);nm('เซี่ย',850,1140,since(t,r+.7),'#c4601a',74)}LB('เฉพาะผู้นำสูงสุด',t,l-.05,b-.15,NAV,108);LB('ผู้นำคนเก่ายังไม่กล้า!',t,n-.4,99,CRI,92)},
// 4 nine levels
t=>{const e=at(4,'ขั้นแปด'),f=at(4,'จะมองเห็น'),n=at(4,'ขั้นเก้า'),s=at(4,'ตัวเรา'),z=at(4,'ฟ้าดิน');
 SHO(t,[[0,u=>{skyY(t,0);cldY(180,560,.9,'rgba(255,255,255,.7)');cldY(880,1130,1,'rgba(255,255,255,.7)');const k=cl((t-.4)/(e-.4))*.8;stepsY(t,k+.03);const i=Math.min(7,k*9),X=230+i/8*560,Y=1190-i*66;ADP(X,Y-Math.abs(Math.sin(t*7))*12,.5,t,{noshadow:1})}],
 [f-.35,u=>{const k=ss((t-f+.2)/.9);skyY(t,.0);sky(['#2a7ad0','#8ad0f0','#fff4c8']);glow(540,640,640,'255,250,210',.9);mtnC(1080,'#6ab0a0',3,260);mtnC(1140,'#3a8a78',7,170);path('M540 1140 C480 1200 640 1260 520 1420 C440 1560 560 1720 380 1980 H860 C900 1700 740 1560 760 1420 C780 1270 620 1210 600 1140 Z','#a8e8f8');for(const [X,Y,q] of[[230,1130,.34],[860,1140,.4]])hallC(X,Y,q,{});ell(540,1290,250,50,'#4a5a5a');ADP(540,1270,.92,t,{smile:1,wide:0,wind:1,la:[-1.2,-.3],ra:[-1.2,-.3]});for(let i=0;i<4;i++){const q=i%2?1:-1;cldY(540+q*(150+k*420),620+i*130,1.5)}}],
 [n-.12,u=>{skyY(t,1);rays(540,740,t,'255,255,235',.35);const k=ss((t-n)/1.6);mtnC(1130,'#c87a4a',4,120);for(let i=0;i<9;i++){g.beginPath();g.arc(540,760,(150+i*52)*(.4+.6*k),0,7);g.strokeStyle=`rgba(255,120,50,${.55-i*.05})`;g.lineWidth=9;g.stroke()}al(.25+.5*k,()=>yamaG(540,640,1.0,t,1,{c:'#c8502a',e:'#e8843a',gl:'255,220,120'}));ground2(1190,'#d8945a','#7a3a2a');ADP(540,1250,mix(.8,1.2,k),t,{pow:'255,220,120',wind:1.2,ang:1,la:[-1.0,-.7],ra:[-1.0,-.7],lh:()=>hnY(t,DKY,'255,120,40'),rh:()=>hnY(t,DKY,'255,120,40')})}]]);
 LB('วิชานี้มี 9 ขั้น',t,.5,f-.45,NAV,116);LB('ขั้น 8 : เห็นฟ้าดิน',t,f-.2,n-.15,JAD_y,104);LB('ขั้น 9 : คือฟ้าดิน!',t,s-.1,99,CRI,110)},
// 5 the backlash
t=>{const y=at(5,'พลังยิ่ง'),h=at(5,'ทำร้าย'),q=at(5,'ต้องใช้'),p=at(5,'กดมัน'),e=at(5,'พอของ'),n=at(5,'ก็ต้อง');
 SHO(t,[[0,u=>{gradB(['#103a6a','#3a8ac0','#d8f0f0']);mtnC(1120,'#5a9ab0',5,200);ground2(1180,'#6aa8a8','#1c4a5a');const k=ss((t-y)/1.2),b=t>h-.05;ADP(500,1240,1.16,t,{ang:!b,sad:b,shut:b,blood:b,vein:b,smirk:0,ra:[mix(-1.45,-1.0,k),mix(-.1,-1.9,k)],rh:()=>hnY(t,DKY,'255,60,40',1.2),tilt:b?-.1:0});if(t<h)blkq(mix(hd(500,1240,1.16)[0],520,k),mix(hd(500,1240,1.16)[1],960,k),t,190,1);else{blkq(510,960,t,300,cl(1.2-(t-h)));sparkL(510,960,(t-h)/.7,18,'255,120,90')}}],
 [q-.1,u=>{cavY(t);const k=ss((t-p+.2)/.5),j=Math.sin(t*22)*5*(1-k*.6);ADP(540,1240,1.14,t,{ang:1,shut:k>.5,la:[-.25,1.15-.2*k],ra:[-.25,1.15-.2*k],noshadow:1});blkq(540+j,1010+j,t,mix(230,130,k),1);glow(540,960-k*10,250,'140,210,255',.75*k);for(let i=0;i<3;i++){g.beginPath();g.ellipse(540,900+i*22+k*26,170-i*18,40,0,0,7);g.strokeStyle=`rgba(170,230,255,${.9*k})`;g.lineWidth=10;g.stroke()}}],
 [e-.1,u=>{gradB(['#4a2a7a','#b86ab0','#ffd0c0']);ground2(1180,'#8a5a98','#2c1a48');const k=ss((t-e)/1.0);rr(300,560,480,84,42,LKL);rr(312,572,456,60,30,'#3a2458');if(k<.93)rr(312,572,Math.max(60,456*(1-k)),60,30,CM('#5ac8f4','#ff5a4a',k));ADP(540,1250,.98,t,{sad:1,wide:t>e+.5,la:[-.6,-1.3],ra:[-.6,-1.3]})}],
 [n-.12,u=>{redN(t);const k=cl((t-n)/1.6);for(const q of[-1,1]){vicT((...a)=>ASN(q>0?1:0,...a),540+q*400,1240,.94,t,k,{});}ADP(540,1250,1.12,t,{ang:1,pow:'255,80,50',wind:1.2,la:[-1.25,-.1],ra:[-1.25,-.1],lh:()=>hnY(t),rh:()=>hnY(t)});for(const q of[-1,1])drnS(540+q*430,900,540+q*285,980,t,1,'140,220,255',5,170);blkq(540,980,t,150,.4)}]]);
 LB('ยิ่งสูง ยิ่งย้อนทำร้าย',t,y-.1,q-.15,CRI,96);LB('ใช้ลมปราณกดไว้',t,q+.2,e-.15,NAV,108);LB('ลมปราณหมด!',t,e+.3,n-.15,PLM,116);LB('ต้องดูดจากคนอื่น!',t,n,99,CRI,108)},
// 6 one part in ten
t=>{const d=at(6,'ดูดมา'),r=at(6,'เหลือใช้'),l=at(6,'เลยต้อง'),s=at(6,'เหมือนคน'),y=at(6,'ยิ่งดื่ม'),z=at(6,'ยิ่งหิว');
 SHO(t,[[0,u=>{gradB(['#1a1a5c','#4a3aa8','#a88ae0'],{st:34,t});const k=cl((t-r+.05)/1.5);orbsY(t,k);if(t>r)glow(840,890,190,'255,210,110',.5+.2*Math.sin(t*5))}],
 [l-.1,u=>{bambR(t,{c:['#3a2a10','#c88a3a','#ffe8a8']});for(let i=2;i>=0;i--){const k=cl((t-l-i*.35)/1.0);vicT((...a)=>ASN(i,...a),640+i*175,1240-i*22,.92-i*.05,t+i,k,{la:[-.8,-.5]})}ADP(225,1245,1.02,t,{ang:1,pow:'255,80,50',ra:OUTR,rh:()=>hnY(t)});drnS(700,900,...hd(225,1245,1.02),t,1);blkq(...hd(225,1245,1.02),t,110,.7)}],
 [s-.12,u=>{seaY(t);const k=ss((t-s-.5)/.8),b=t>z-.15;at0(540,1290,1,()=>ADP(0,0,1.24,t,{shut:!b&&k>.4,wide:b,sad:b,blush:1,tilt:b?.08:-.12*k,la:b?[-1.0,2.5]:[-1.05,2.75*k],ra:b?[-1.0,2.5]:[-1.05,2.75*k],noshadow:1}));if(!b&&k>.2){path('M478 850 Q540 890 602 850 Q592 916 540 920 Q488 916 478 850 Z','#5ad0e8',LKL,6);for(let i=0;i<5;i++){const v=(t*1.4+i/5)%1;circ(500+i*20,880+v*130,7*(1-v),'#8ae8f8')}}if(b)for(let i=0;i<7;i++){const v=(t*.9+i/7)%1;ell(420+i*40+Math.sin(i*4)*30,760-v*120,7,11,`rgba(120,220,255,${1-v})`)}}]]);
 LB('ดูดมา 10 ส่วน',t,d-.05,r-.12,NAV,122);LB('เหลือไม่ถึง 1 ส่วน!',t,r+.1,l-.15,CRI,108);LB('ต้องดูดไม่หยุด',t,l+.1,s-.15,PLM,118);LB('เหมือนดื่มน้ำทะเล',t,s+.5,y-.15,NAV,106);LB('ยิ่งดื่ม ยิ่งหิว',t,y,99,CRI,126)},
// 7 Mu Ciling
t=>{const n=at(7,'มู่ฉือ'),a=at(7,'เขาแอบ')-.25,f=at(7,'ไฟเข้า'),c=at(7,'คลุ้มคลั่ง'),r=at(7,'ตระกูล'),w=at(7,'ฝังพิษ'),k0=at(7,'แล้วขัง'),z=at(7,'โลงศพ');
 SHO(t,[[0,u=>{nightR(t,{my:720,mr:290,c:['#101a5c','#3a5ab8','#9ac8f0'],g:'#4a62a8'});petals(t,12,'#ffb0a0');MCL(540,1250,1.2,t,{ra:[-.55,-.5],rh:()=>sabY(.95,.3),wind:.8})}],
 [a-.1,u=>{hallI(t,{c:['#0c1440','#22408a','#4a78b8'],p:'#22306e',b:'#161f52',g:'#3a4a86',g2:'#10163a'});candle(230,1180,1.5,t);glow(300,900,480,'255,200,110',.5);MCL(500,1250,1.12,t,{la:[-.35,1.2],ra:[-.6,-1.6],smile:0,look:1});bokY(770,900,.82,t,{gl:'255,80,50',r:.1})}],
 [f-.1,u=>{gradB(['#5a0f30','#e0483a','#ffc85a']);rays(540,820,t,'255,230,150',.22);const j=Math.sin(t*31)*6;for(const [X,s] of[[110,1],[330,.7],[760,.75],[980,1.05]])fireU(X,1230,s,t);ground2(1200,'#8a2a30','#300c18');blkq(540,900,t,420,.8,'255,190,70',10);MCL(540+j,1250,1.2,t,{yell:1,ang:1,pow:'255,60,30',vein:1,wind:1.8,la:[-2.1,-.5],ra:[-2.1,-.5],lh:()=>hnY(t),rh:()=>hnY(t),tilt:Math.sin(t*9)*.09})}],
 [r-.1,u=>{gradB(['#0f3a34','#2a8a6a','#c8f09a']);ground2(1180,'#3a7a5a','#0f302c');const k=ss((t-w)/1.1);MZZ(200,1240,.98,t,{ra:[-1.3,-.2],smirk:0,ang:1});CLN(1,890,1240,.96,t,{la:[-1.3,-.2]});MCL(545,1245,1.08,t,{sad:1,shut:k>.7,vein:1,pow:0,la:[-.5,.4],ra:[-.5,.4]});for(let i=0;i<4;i++){const q=i%2?1:-1,v=cl(k*1.5-i*.16);if(v<1)wormY(545+q*mix(270,20,v),900-i*24-Math.sin(v*3.14)*110,1-.5*v,t+i,q>0?3.14:0)}glow(545,960,240*k,'150,255,90',.6)}],
 [k0-.12,u=>{cavY(t);const k=ss((t-k0-.05)/.75);coffY(540,1235,1.12,(1-k)*.95,t,()=>MCL(0,26,.96,t,{noshadow:1,yell:1,ang:1,la:[-.5,-1.9],ra:[-.5,-1.9]}),{ch:ss((t-k0-.8)/.8)});if(t>k0+.75)sparkL(540,860,(t-k0-.78)/.6,14)}]]);
 nm('มู่ฉือหลิง',480,1160,(t>n&&t<a-.15)?since(t,n):0,PLM,76);LB('คนฝ่าฝืนกฎ',t,.4,a-.15,CRI,120);LB('แอบฝึกคนเดียว',t,a,f-.15,NAV,112);LB('ธาตุไฟเข้าแทรก!',t,f,r-.15,CRI,112);LB('ฝังพิษกู่ในตัว',t,w-.1,k0-.15,JAD_y,118);LB('ขังในโลงดำ!',t,z-.3,99,PLM,124)},
// 8 the coffin opens
t=>{const w=at(8,'เปิดศึก'),s=at(8,'กระบี่'),b=at(8,'พี่ชาย'),o=at(8,'เปิดโลง'),d=at(8,'แล้วยื่น'),q=at(8,'ไปชิง'),h=at(8,'แล้วจะ');
 SHO(t,[[0,u=>{redN(t,{c:['#4a1030','#d0484a','#ffc06a'],m:'#7a2040',f:'#8a3a4a',f2:'#2c0f20'});const k=ss((t-s+.3)/.5);mrkS(540,900,1.1*Math.max(.01,k),Math.sin(t)*.06,t,1);for(let i=0;i<3;i++)CLN(i,[200,880,540][i],[1240,1240,1300][i],[1.02,1.02,.9][i],t+i,{yell:t>w-.1,ra:i==0?[-1.2-.2*Math.sin(t*8),-.3]:undefined,rh:i==0?()=>jian(0,0,.85,.7):0,la:i==1?[-1.2+.2*Math.sin(t*8),-.3]:undefined,lh:i==1?()=>jian(0,0,.85,-.7):0});if(t>w)sparkL(540,960,((t-w)%.9)/.6,16)}],
 [b-.1,u=>{cavY(t);const k=ss((t-b-.35)/1.0);coffY(mix(610,520,k),1235,1.1,k*1.22,t,()=>{MCL(0,26,.96,t,{noshadow:1,shut:k<.5,smirk:1,pow:k>.5?'255,70,40':0});},{ch:cl(1-(t-b)*2.6)});if(k<.25)eyeY(610,820,3.2*k*(1-k*4)+.01,t);for(let i=0;i<7;i++){const v=(t*.5+rnd(i))%1;al(k*(1-v),()=>circ(440+i*60,1200-v*300,34*v+12,'rgba(200,200,240,.5)'))}MZZ(190,1240,.95,t,{ra:[-.7,-.5],wide:t>o})}],
 [d-.1,u=>{gradB(['#1a5a5a','#4ab0a0','#e8f8d0']);mtnC(1120,'#3a8a80',4,190);ground2(1180,'#5aa090','#174440');MZZ(290,1240,1.1,t,{smirk:1,ra:[-1.25,-.5],rh:()=>vialY(0,-30,1.0)});MCL(800,1240,1.1,t,{smirk:0,ang:t<q,la:[-.6,-.5]});const k=since(t,q-.05),k2=t<h-.1?1:off(t,99);if(k>0&&t<h)at0(560,650,Math.min(1.05,k),()=>{ell(0,0,176,120,LKL);ell(0,0,168,112,'#fff');circ(110,136,20,LKL);circ(110,136,14,'#fff');at0(-120,52,.7,()=>mrkS(0,0,.8,1.25,0,0));});if(t>=h){const z=since(t,h);at0(560,650,Math.min(1.05,z),()=>{ell(0,0,176,120,LKL);ell(0,0,168,112,'#fff');vialY(-60,6,1.1);path('M20 10 L62 50 L130 -44',null,'#2aa06a',24)})}}]]);
 LB('ศึกชิงกระบี่ผู้นำ',t,w,b-.15,CRI,110);LB('พี่ชายเปิดโลง',t,b+.3,d-.15,PLM,118);LB('ชิงกระบี่ แลกยาถอนพิษ',t,d+.2,99,JAD_y,86)},
