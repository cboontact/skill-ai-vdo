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
const CRI='#b8202e',JDE='#14786a',NAV='#1f2f78',PLM='#6a2a7a',AMB='#b8641a';
// Su Muyu under his umbrella: k 0 shut .. 1 open
const SMU=(x,y,s,t,k=1,o={},r=-.13)=>{at0(x,y,s,()=>umb(136,-346,1.3,r+Math.sin(t*1.2)*.02,k,t));SMY(x,y,s,t,{ra:[-.35,-2.55],...o});at0(x,y,s,()=>{circ(136,-346,18,LKL);circ(136,-346,14.5,'#f4d0b0')})};
const nm=(s,x,y,k,bg,z=54)=>{if(k>0)hud(()=>pill(x,y,s,z,bg,'#fff',k))};
const mir=(x,fn)=>at0(x,0,1,()=>{g.scale(-1,1);fn()});
const down=(F,x,y,s,t,k,d=1,o={})=>at0(x+d*120*k,y-30*Math.sin(k*3.14)*4,1,()=>F(0,0,s,t,{noshadow:1,shut:k>.5,wide:0,yell:k>0&&k<.5,...o}),d*1.45*ss(k));
const poisn=(x,y,t,n=12,c='150,230,90')=>{for(let i=0;i<n;i++){const u=(t*.45+rnd(i))%1,X=x+(rnd(i*3)-.5)*230+Math.sin(t*2+i)*14;al(Math.sin(u*3.14),()=>{circ(X,y-u*420,9+rnd(i*5)*15,`rgba(${c},.55)`);circ(X-4,y-u*420-4,4,'rgba(255,255,255,.7)')})}};
const swirl=(t,x=540,y=820,c=['255,170,240','150,220,255','255,220,150'])=>{for(let i=0;i<9;i++){const u=(t*.28+i/9)%1,r=40+u*u*1150;g.beginPath();for(let j=0;j<=60;j++){const A=j*.105+t*.8+i;g.lineTo(x+Math.cos(A)*r*(1+.09*Math.sin(A*3+i+t*2)),y+Math.sin(A)*r*(1+.09*Math.cos(A*4+i)))}g.strokeStyle=`rgba(${c[i%3]},${.65*Math.sin(u*3.14)})`;g.lineWidth=6+u*36;g.stroke()}};
const beamL=(x,w,a=.5,c='255,240,180')=>{const q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},${a*.35})`);poly([[x-w*.5,-200],[x+w*.5,-200],[x+w*1.2,1300],[x-w*1.2,1300]],q)};
const S=[
// 1 the umbrella
t=>{const a=at(1,'แต่ใคร'),k0=at(1,'กางออก'),m=at(1,'มัก');
 SHO(t,[[0,u=>{nightR(t,{my:820,mr:330});rainF(t,70,.4);umbF(540,850,mix(300,360,ss(t/2.6)),.12+t*.22);rainF(t+9,60,.8);for(let i=0;i<12;i++){const v=(t*1.6+rnd(i))%1,A=-2.9+i*.24;circ(540+Math.cos(A)*(370+v*70),850+Math.sin(A)*(370+v*70)+v*v*90,6*(1-v),'#dff0ff')}}],
 [a-.1,u=>{nightR(t,{my:760,mr:300});const k=ss((t-k0+.05)/.5),h=cl((t-k0-.35)/.7);ASN(0,150,1210,.92,t,{ra:[-.9,-1.0],rh:()=>jian(0,0,.62,.3)});ASN(2,930,1210,.92,t,{la:[-.9,-1.0],lh:()=>jian(0,0,.62,-.3)});if(k>0)glow(540,800,560*k,ICE,.6);SMU(520,1240,1.0,t,1-k*.999,{ang:1});if(k>0){blds(540,840,k,t,{R:390,s:.72,sp:.9})}rainF(t,80,.7)}],
 [m-.12,u=>{nightR(t,{my:760,mr:300});const k=cl((t-m-.05)/.55);down(ASN.bind(0,0),190,1230,.9,t,k,-1);down(ASN.bind(0,2),890,1230,.9,t,k,1);slashA(540,900,380,-.3,(t-m)/.55,'200,230,255',90);SMU(520,1240,1.05,t,cl((t-m-.5)/.5),{});rainF(t,100,.8)}]]);
 LB('ร่มกันฝนธรรมดา?',t,.7,a-.15,NAV,104);LB('กระบี่ 18 เล่ม!',t,k0+.1,m-.1,CRI,128)},
// 2 its owner and the title
t=>{const n=at(2,'ซูมู่'),c=at(2,'ฉายา'),d=at(2,'ตัวเอก'),x=at(2,'คลิปนี้'),z=at(2,'สปอยล์');
 SHO(t,[[0,u=>{nightR(t,{my:740,mr:340,c:['#1a1a5c','#4a4ab0','#b08ad0'],g:'#5a4a9a',g2:'#1c1640'});petals(t,16);SMU(500,1240,1.06,t,1,{wind:.4})}],
 [d-.12,u=>{riverB(t,0);mnL(540,820,300);lilies(1180,t,18,.62);petals(t,14,'#ff5a6a');SMU(500,1250,.86,t,1,{wind:.5});}],
 [x-.1,u=>{capB(t,{c:['#2a5ab0','#7ac0e0','#fff0c0'],m:'#5a9ab0',g:'#e0b07a'});petals(t,14);SCH(230,1240,1.0,t,{lh:()=>dagg(0,0,.8,-.3)});BHH(850,1240,.98,t,{});SMY(540,1250,1.06,t,{});}]]);
 LB('ซูมู่อวี่',t,n-.05,c-.1,NAV,130);LB('“ผีถือร่ม”',t,c,d-.15,CRI,130);if(t>d-.1&&t<x)V('ตำนานนทีมืด',150*Math.min(1,since(t,d+.3)),'#ffdd57',420);LB('เล่าจนจบ มีสปอยล์!',t,x+.1,99,CRI,98)},
// 3 the Dark River
t=>{const h=at(3,'องค์กร'),r=at(3,'คนข้างใน'),s0=at(3,'ซู'),s1=at(3,'มู่'),s2=at(3,'และเซี่ย'),w=at(3,'รับงาน'),n=at(3,'และไม่เคย');
 SHO(t,[[0,u=>{riverB(t,0);mnL(540,700,170);for(let i=0;i<5;i++)ASN(i,120+i*210,1180-(i%2)*36,.72,t+i,{noshadow:1,rh:i%2?()=>jian(0,0,.6,.5):0,lh:i%2?0:()=>dagg(0,0,.8,-.4)});al(.8,()=>lilies(1190,t,20,.6))}],
 [r-.1,u=>{hallI(t);[s0,s1,s2].forEach((q,i)=>{const k=Math.max(.001,since(t,Math.min(q,r+.5+i*.2)-.2));al(cl(k),()=>CLN(i,215+i*322,1240,.96,t+i))})}],
 [w-.1,u=>{sky(['#0a0e34','#1c2460','#34407a']);ground2(1190,'#2a3468','#0c1030');beamL(850,240,.6*ss((t-n+.4)/.8));for(let i=0;i<3;i++)hallC(120+i*300,1190,.6,{wall:'#141a40',pil:'#0e1230',win:i==1?'#ffb850':'#1c2450',roof:'#10163a',roofd:'#0a0e28'});beamL(850,240,.35*ss((t-n+.4)/.8));SMY(400,1240,1.04,t,{sad:t>n,look:1,ra:t>n?[-1.35,-.1]:undefined,rh:0});if(t>n)for(let i=0;i<14;i++)circ(760+rnd(i)*200,((rnd(i*3)*800-t*40)%800+800)%800+350,4,'rgba(255,240,180,.8)')}]]);
 LB('องค์กรนักฆ่า',t,h-.05,r-.15,PLM,120);if(t<w-.1){nm('ซู',215,1130,since(t,s0),'#2a54b0',78);nm('มู่',537,1130,since(t,s1),'#8a2aa0',78);nm('เซี่ย',850,1130,since(t,s2),'#c4601a',78)}LB('สามตระกูล',t,r+.2,w-.15,CRI,120);LB('ไม่เคยได้ยืนใต้แสงแดด',t,n,99,AMB,92)},
// 4 two nameless boys
t=>{const b=at(4,'หลังบ้าน'),f=at(4,'เขาได้'),c=at(4,'ซูชาง'),e=at(4,'แล้วทั้ง'),x=at(4,'สิบคน'),y=at(4,'รอดได้');
 SHO(t,[[0,u=>{sky(['#3a1240','#c8404a','#ffb05a']);mtnC(1040,'#8a2a4a',4,180);for(const [X,s] of[[140,.72],[540,.9],[950,.74]])hallC(X,1130,s,{wall:'#4a1c30',pil:'#2e1020',win:'#ff9a3a',roof:'#3a1830',roofd:'#240e20'});const k=.35+.65*ss((t-b+.5)/1);for(const [X,Y,s] of[[90,1140,1.0],[300,1150,.8],[560,900,.8],[780,1150,.85],[1000,1140,1.1]])fireU(X,Y,s,t,k);ground2(1150,'#7a3040','#2a1020');KSM(540,1250,1.35,t,{sad:1,tear:t>b});for(let i=0;i<26;i++)circ((rnd(i)*1100+Math.sin(t+i)*30),((rnd(i*3)*1300-t*150)%1300+1300)%1300,3+rnd(i)*4,'#ffc85a')}],
 [f-.1,u=>{bambR(t);KSM(kf(100,370,t,f-.1,f+.9),1240,1.42,t,{});KSC(kf(980,720,t,f-.1,f+.9),1240,1.42,t,{smile:t>c-.1,la:t>c?[-1.2,-.3]:undefined});}],
 [e-.1,u=>{hallI(t,{c:['#141a4a','#2a4a8a','#5a8ab0'],p:'#2c3a7a',b:'#1c2658',g:'#4a5a90',g2:'#141a40'});ell(540,1130,520,110,'#e8c27a');ell(540,1130,480,94,'#c89a54');const q=ss((t-x+.05)/.5),z=ss((t-y+.05)/.5);for(let i=0;i<10;i++){const A=i*.6283+.3,X=540+Math.cos(A)*400,Y=1130+Math.sin(A)*96,keep=i==4||i==9;al(keep?1:1-z*.82,()=>(i%2?KSC:KSM)(X,Y,.86,t+i,{ang:1,c:['#5a7a9a','#9a5a5a','#6a8a5a','#8a6a9a','#31488a','#9a7a4a','#4a8a8a','#8a5a7a','#6a6a8a','#a82434'][i],rh:()=>jian(0,0,.62,.2),noshadow:1}))}}]]);
 LB('เด็กกำพร้า ไร้บ้าน',t,b,f-.15,CRI,104);nm('ซูชางเหอ',720,1160,(t>c&&t<e-.1)?since(t,c):0,CRI,66);LB('เพื่อนคนแรก',t,f+.3,e-.15,JDE,116);LB('10 คน รอดได้ 1 คน',t,x,99,NAV,106)},
// 5 the promise
t=>{const r=at(5,'พวกเขา'),d=at(5,'และฝัน'),s=at(5,'สักวัน'),o=at(5,'อีกฝั่ง'),l=at(5,'ฝั่งที่มี');
 SHO(t,[[0,u=>{sky(['#2a1a6a','#6a4ab0','#e89ac0']);strs(t,30);mnL(540,740,240);ground2(1180,'#6a5aa0','#241a50');for(let i=0;i<6;i++)at0(120+i*170,1210+(i%2)*40,.62,()=>jian(0,0,1,3.14+(i%3-1)*.4));KSM(450,1240,1.55,t,{ang:t<1.2,tilt:-.05,la:[-.9,-.7],lh:()=>jian(0,0,.7,-.4)});KSC(640,1240,1.55,t,{ang:t<1.2,smile:t>=1.2,tilt:.05,ra:[-.9,-.7],rh:()=>dagg(0,0,.9,.4)});sparkL(545,900,(t-.5)/.6,12)}],
 [r-.1,u=>{sky(['#ff8a6a','#ffc080','#fff0c0']);glow(540,800,700,'255,250,210',.9);rr(150,330,780,900,10,'#3a2450');path('M260 1230 V640 Q540 380 820 640 V1230 Z','#fff6d0',LKL,8);ground2(1200,'#c87a5a','#5a2a40');rays(540,860,t,'255,250,210',.16);const z=mix(1.0,1.36,ss((t-r)/2.4));KSM(440,1250,z,t,{smile:1,ra:[-1.1,.5]});KSC(650,1250,z,t,{smile:1,la:[-1.1,.5]})}],
 [s-.12,u=>{const k=ss((t-o+.6)/(l-o+1.4));riverB(t,k);for(let i=0;i<7;i++)lant(80+i*156,1060+(i%2)*36,.36,t+i);if(k>.3)al((k-.3)*1.4,()=>{for(let i=0;i<4;i++)hallC(180+i*240,1008,.3,{roof:'#a85a3a',roofd:'#7a3a24',wall:'#e8a070'})});SMY(370,1260,1.02,t,{smile:t>l,wind:.5});SCH(710,1260,1.02,t,{smile:t>l,wind:.5});petals(t,14,'#ffd0b0')}]]);
 LB('ไม่ยอมฆ่ากัน!',t,.4,r-.15,CRI,120);LB('ความฝันเดียวกัน',t,d,o-.3,PLM,112);LB('“อีกฝั่ง” ที่มีแสง',t,o-.1,99,AMB,112)},
// 6 the leader falls
t=>{const p=at(6,'ถูกพิษ'),s=at(6,'สามตระกูล'),w=at(6,'เปิดศึก'),r=at(6,'กติกา'),m=at(6,'กระบี่'),n=at(6,'ผู้นำคนใหม่');
 SHO(t,[[0,u=>{hallI(t);const k=ss((t-p+.1)/.6);glow(540,840,460,'160,240,100',.45*k);rr(330,640,420,560,30,LKL);rr(338,648,404,544,26,'#e0a83a');rr(372,690,336,470,20,'#7a1c30');OLDL(540,1240,1.12,t,{sad:t>p,shut:t>p+.8,tilt:.16*k,blood:t>p+.3,la:[-.35,-1.9*k+.1]});if(t>p)poisn(540,1000,t)}],
 [s-.1,u=>{hallI(t,{c:['#4a1030','#b0303a','#ff9a4a'],p:'#5a1428'});const k=ss((t-w+.15)/.35);for(let i=0;i<3;i++)CLN(i,210+i*330,1240,1.05,t+i,{yell:t>w,ra:i<2?[-.5-k*1.4,-.8*k]:undefined,rh:i<2?()=>jian(0,0,.8,.2):0,la:i==2?[-.5-k*1.4,-.8*k]:undefined,lh:i==2?()=>jian(0,0,.8,-.2):0});if(t>w)sparkL(540,760,(t-w-.1)/.7,18)}],
 [r-.1,u=>{gradB(['#0a3a4a','#1f8a80','#b0f0c8'],{st:40,t});rays(540,860,t,'220,255,230',.16);const k=eoo((t-r-.1)/.8);mtnC(1130,'#14606a',5,200);ground2(1180,'#2a7a70','#0c2c38');glow(540,820,480*k,'150,255,220',.8);mrkS(540,1060,1.62*Math.max(.01,k),Math.sin(t*1.2)*.05,t,1);if(t>n-.3)for(let i=0;i<3;i++)at0([140,940,540][i],1290,1,()=>path('M-46 200 L-34 10 Q-52 -70 -30 -76 Q-16 -76 -14 -30 L-10 -110 Q4 -124 12 -106 L14 -34 L30 -96 Q46 -104 48 -84 L38 10 L46 200 Z',['#f4d0b0','#d8a078','#f0d8cc'][i],LKL,7),[.35,-.35,0][i])}]]);
 LB('ผู้นำถูกพิษ',t,p,s-.15,JDE,124);LB('ศึกแย่งบัลลังก์!',t,w,r-.15,CRI,112);LB('กระบี่มังกรนิทรา',t,m,99,JDE,108)},
// 7 friend against friend
t=>{const l=at(7,'เพราะ'),s=at(7,'แต่'),j=at(7,'ชิงกระบี่'),f=at(7,'เพื่อนรัก'),c=at(7,'หันคมดาบ');
 SHO(t,[[0,u=>{bambR(t,{c:['#0f3a5a','#2a8a90','#b0e8d0']});OLDL(790,1230,.96,t,{sad:1,tilt:.08});SMU(380,1250,1.04,t,1,{ang:1,wind:.3});}],
 [l-.1,u=>{gradB(['#e8a05a','#ffd08a','#fff4d0']);mtnC(1000,'#e0a070',3,200);ground2(1170,'#c89058','#7a4a34');petals(t,14,'#ff8a5a');OLDL(400,1240,1.1,t,{smile:0,ra:[-1.0,-.3],c:'#7a5a9a'});KSM(700,1240,1.5,t,{smile:1});}],
 [s-.1,u=>{strC(t);SCH(540,1250,kf(1.0,1.24,t,s,s+2.2),t,{ang:0,la:[-.8,-1.1],lh:()=>dagg(0,0,1,-.2),ra:[-.8,-1.1],rh:()=>dagg(0,0,1,.2),wind:.5})}],
 [f-.12,u=>{sky(['#1a1a5a','#5a4ab0','#ff9a8a']);strs(t,30);mnL(540,780,310);mtnC(1130,'#3a2c7a',8,160);ground2(1180,'#5a4a98','#1c1440');const k=ss((t-c+.35)/.4),X=mix(150,290,k);SMY(X,1240,1.04,t,{ang:1,wind:.9*k,ra:[-1.25,-.35],rh:()=>jian(0,0,.9,.75)});SCH(1080-X,1240,1.04,t,{ang:1,wind:-.9*k,la:[-1.25,-.35],lh:()=>dagg(0,0,1.15,-.8)});if(t>c+.02){sparkL(540,800,(t-c)/.7,20);sparkL(540,800,((t-c-.8)%1.1)/.6,12)}petals(t,16)}]]);
 LB('ปกป้องผู้มีพระคุณ',t,.5,s-.15,NAV,100);LB('คนที่ถูกส่งมาชิงกระบี่',t,s+.5,f-.15,CRI,86);LB('เพื่อนรัก ปะทะกัน!',t,f+.2,99,PLM,104)},
// 8 the healer
t=>{const n=at(8,'หมอเทวดา'),b=at(8,'ไป๋'),u0=at(8,'เธอใช้'),m=at(8,'ในจิตใจ'),f=at(8,'แล้วก็'),p=at(8,'พ่อ'),k0=at(8,'นักฆ่า');
 SHO(t,[[0,u=>{clinB(t);petals(t,8);BHH(540,1250,1.13,t,{ra:[-.6,-1.9],rh:()=>gourd(0,-20,.95,.2)})}],
 [u0-.1,u=>{gradB(['#2a1460','#8a3aa8','#ff9ad0'],{st:50,t});swirl(t,540,860);const k=ss((t-m+.5)/.8);al(1-k*.75,()=>OLDL(760,1240,1.05,t,{shut:1}));al(1,()=>BHH(mix(330,540,k),1240-k*70,1.1,t,{shut:t<m,wide:0,wind:.8,noshadow:k>.2,la:[-1.0,-.4],ra:[-1.0,-.4]}));glow(mix(330,540,k),900,300,'255,240,255',.4);for(let i=0;i<4;i++){al(k,()=>at0([170,910,190,890][i]+Math.sin(t+i)*12,[600,570,1000,960][i]+Math.sin(t*1.4+i*2)*20,.9,()=>{rr(-100,-80,200,160,20,LKL);rr(-93,-73,186,146,16,['#ffd89a','#9ad8ff','#ffb0c8','#c8f0a0'][i]);[()=>jian(0,50,.36,.4),()=>hallC(0,60,.26),()=>lilyF(0,60,.7,t),()=>SZH(0,64,.23,t,{noshadow:1})][i]()}))}}],
 [f-.1,u=>{strC(t);SZH(770,1240,1.08,t,{sad:t>p,la:[-.5,-.4]});BHH(310,1240,1.04,t,{wide:t<k0,sad:t>=k0,tear:t>k0,ra:[-1.0,-.3]});if(t>p&&t<k0)heart(540,820,.9*since(t,p),'#ff6a7a')}]]);
 nm('ไป๋เฮ่อหวย',480,1150,(t>b&&t<u0-.1)?since(t,b):0,JDE,70);LB('หมอเทวดา',t,n,u0-.15,JDE,126);LB('วิชาดำดิ่งจิตใจ',t,u0+.2,f-.15,PLM,112);LB('พ่อ... คือนักฆ่า!',t,p,99,CRI,116)},
