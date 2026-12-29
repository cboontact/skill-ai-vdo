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
const LB=(s,t,a,b,bg,z=96,fg='#fff')=>{const k=since(t,a)*(b<90?off(t,b):1);if(k>0)L(s,k,bg,z,fg)};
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
const S=[
// 1 the silent blow
t=>{const h=at(1,'ฟาด')+.3,q0=at(1,'เงียบ'),b=at(1,'เพราะ'),w=at(1,'กลืน'),e=at(1,'เข้าไป');
 SHO(t,[[0,u=>{gradB(['#0a1a4a','#2456a8','#6ab8e8']);rays(420,960,t,'190,225,255',.13);ground2(1180,'#e0a45a','#7a4a24');const r=t<h-.24?mix(.1,.34,ss(t/(h-.3))):t<h?mix(.34,-1.3,((t-h+.24)/.24)**2):-1.3+.07*Math.sin((t-h)*9)*Math.exp(-(t-h)*4);blkV(370,1200,1.35,t,t>h?.9*Math.exp(-(t-h)*.6)+.2:0,t>h?1-.14*Math.exp(-(t-h)*7):1);if(t>h)inK(370,1060,t,Math.min(1,(t-h)*3));swingK(930,935,1.0,r)}],
 [b-.1,u=>{gradB(['#120c3a','#3a2a92','#7a5ad0'],{st:50,t});const k=ss((t-w+.1)/.8);inK(540,900,t,k,'255,225,150',640);blkV(540,1050,1.75,t,k,1+.03*Math.sin(t*8)*k);for(let i=0;i<8;i++){const v=(t*.8+i/8)%1,A=i*.785+.4,r=520*(1-v)+60;al(k*Math.sin(v*3.14),()=>at0(540+Math.cos(A)*r,890+Math.sin(A)*r*.8,1-v*.5,()=>i%2?note(0,0,1.1,'#fff'):star5(0,0,26,'#ffdd57',LK9,5)))}}]]);
 LB('เงียบสนิท!',t,q0,b-.15,NVY,150);LB('กลืนทั้งเสียงและแรง',t,w,99,PUR,96)},
// 2 its name
t=>{const n=at(2,'ไวเบร'),l=at(2,'ล้ำค่า'),m=at(2,'ในโลก'),x=at(2,'คลิปนี้'),z=at(2,'สปอยล์');
 SHO(t,[[0,u=>{gradB(['#0a2a5a','#1f7aa8','#7ad8d8']);rays(540,900,t,'255,255,255',.14);const k=eoo(t/.6);glow(540,900,520,VBK,.9);ore(540,960,1.7*k,t,0,Math.sin(t*.7)*.06);for(let i=0;i<8;i++)star5(540+Math.cos(i*.785+t*.6)*420,900+Math.sin(i*.785+t*.6)*330,20+8*Math.sin(t*5+i),'#fff')}],
 [m-.15,u=>{gradB(['#ff8a3a','#ffc05a','#fff0b8']);rays(540,900,t,'255,255,255',.2);ground2(1170,'#e07a3a','#8a3a1a');BP(250,1250,1.05,t,{hot:.6});KT(540,1200,.01,t);CAPT(850,1250,1.05,t,{la:[-.35,-1.0],lh:()=>rshield(0,0,86)});ore(540,1120,.62,t,0,0)}],
 [x-.1,u=>{gradB(['#1a1040','#4a2a8a','#a86ac8']);warn(540,800,1.15,since(t,z-.4));SU(190,1240,1.0,t,{smile:1});MACL(890,1240,.98,t,{})}]]);
 if(t<m-.3)V('ไวเบรเนียม',180*Math.min(1,since(t,n-.05)),'#ffdd57',400,500);LB('ล้ำค่าที่สุดชนิดหนึ่ง',t,m,x-.15,RDD,96);LB('มีสปอยล์นะครับ',t,z,99,RDD,104)},
// 3 from the sky
t=>{const a=at(3,'คอมิก'),y=at(3,'หนึ่งหมื่น'),m=at(3,'อุกกาบาต'),d=at(3,'พุ่งลง'),w=at(3,'แล้วแหล่ง'),v=at(3,'วาคานด้า');
 SHO(t,[[0,u=>{space(t);earth(820,1130,210,t);const v2=t/3.8;ore(mix(120,420,v2),mix(520,760,v2),1.0,t,0,t*.8);for(let i=0;i<5;i++)at0(mix(20,330,v2)+[-60,330,480,150,-190][i],mix(560,780,v2)+[230,-40,210,330,60][i],.3+rnd(i)*.2,()=>path('M-70 20 L-50 -50 L20 -66 L72 -16 L48 48 L-30 60 Z','#8a7a9a',LK9,7))}],
 [m-.6,u=>{gradB(['#0c0a34','#5a2a7a','#ff8a5a'],{st:60,t});mount(200,1120,1.2,'#4a2a5a','#341c44');mount(860,1120,1.1,'#5a3264','#3e2250');ground2(1080,'#6a4a3a','#241420');acac(160,1190,.8,'#2a3a2a','#1c2a22');acac(960,1200,1,'#2a3a2a','#1c2a22');const k=cl((t-m+.2)/(d-m+.55));meteor(mix(1060,470,k*k),mix(520,1090,k*k),.95,t,.62);const q=cl((t-d-.36)/1.1);if(q>0&&q<1){boom(470,1080,520,q)}for(let i=0;i<3;i++)cow(230+i*120-u*70,1240+i*14,.5,t)}],
 [w-.1,u=>{gradB(['#4ab0ec','#bfe8f4','#ffe9b8']);const k=ss(u/1.4);sun(860,430,60,t);wcitS(t);path('M-60 850 Q540 800 1140 850 V2000 H-60 Z','#8a5a34',LK9,8);path('M-60 850 Q540 800 1140 850 V890 Q540 838 -60 890 Z','#6aa84a');path('M-60 1010 Q540 970 1140 1010 V2000 H-60 Z','#6a4028');path('M-60 1420 Q540 1390 1140 1420 V2000 H-60 Z','#40241c');glow(540,1130,520*k,VBK,.95);ore(540,1190,1.75*k,t,0,0);for(const [X,Y,s] of[[130,1060,.4],[950,1080,.45],[210,1290,.36],[890,1300,.34]])ore(X,Y,s*k,t,0,.4)}]]);
 LB('มาจากนอกโลก',t,a-.9,m-.75,NVY,118);LB('อุกกาบาตจากอวกาศ',t,m,w-.2,RDD,100);LB('ใต้ดินแดนวาคานด้า',t,v-.2,99,GRN,100)},
// 4 the secret
t=>{const d=at(4,'แต่มันดูด'),k0=at(4,'เก็บไว้ข้างใน'),h=at(4,'ยิ่งโดน'),g0=at(4,'ยิ่งแกร่ง'),r=at(4,'ก็ปล่อย'),e=at(4,'และพอ');
 SHO(t,[[0,u=>{gradB(['#0e4a6a','#1f9aa8','#a8ecd8']);rays(540,900,t,'255,255,255',.12);const p=Math.abs(Math.sin(t*4.2));fistK(mix(60,240,p),960,1,0);at0(1080-mix(60,240,p),960,1,()=>{g.scale(-1,1);fistK(0,0,1)});blkV(540,1100,1.25,t,p*.6)}],
 [d-.1,u=>{gradB(['#120c3a','#3a2a92','#7a5ad0'],{st:40,t});at0(540,900,1,()=>{path('M-330 180 L-380 -40 L-220 -230 L210 -250 L380 -60 L330 180 L0 260 Z','#2a2460',LK9,12);path('M-300 160 L-346 -36 L-206 -206 L196 -224 L346 -52 L300 160 L0 232 Z','#4a4296')});const n=Math.min(1,(t-d)/1.9);for(let j=0;j<4;j++)for(let i=0;i<6;i++){const X=350+i*76,Y=760+j*76,z=cl(n*1.6-rnd(i*4+j)*.8);circ(X,Y,20,LK9);circ(X,Y,15,CM('#6a62b8','#ffd86a',z));if(z>.3)glow(X,Y,54,'255,210,110',.6*z);if(i<5)path(`M${X+20} ${Y} H${X+56}`,null,'#8a82d8',6);if(j<3)path(`M${X} ${Y+20} V${Y+56}`,null,'#8a82d8',6)}for(let i=0;i<10;i++){const v=(t*.9+i/10)%1,A=i*.628;al(Math.sin(v*3.14),()=>star5(540+Math.cos(A)*(560-v*330),900+Math.sin(A)*(480-v*280),22,'#ffd86a',LK9,5))}}],
 [h-.1,u=>{const p=Math.max(0,Math.sin(u*5.2)),k=cl(.15+u/2.4);gradB(['#5a1a4a','#c4406a','#ffb06a']);rays(540,900,t,'255,240,190',.14);ground2(1170,'#8a3a4a','#3a1430');blkV(480,1190,mix(1.0,1.4,k),t,k);swingK(980,1010,.9,mix(-.35,-1.24,p*p));meterK(520,1255,k,t)}],
 [e-.1,u=>{gradB(['#120c3a','#3a2a92','#7a5ad0'],{st:40,t});const k=t>r?1:ss(u/1);blkV(540,1050+(t<r?Math.sin(t*60)*5*k:0),1.45,t,k*1.5);if(t>r){const q=cl((t-r)/1.2);rays(540,920,t*4,'255,220,255',.3*(1-q)+.08);boom(540,920,760,q);waveK(540,920,t,1,'240,190,255',5,820);for(let i=0;i<4;i++)bolt(540,920,540+Math.cos(i*1.57+t*2+.6)*520,920+Math.sin(i*1.57+t*2+.6)*460,t+i,'#d8a0ff')}}]]);
 LB('ดูดแรงเข้าไป',t,d,h-.15,PUR,126);LB('ยิ่งโดน ยิ่งแกร่ง',t,h+.1,e-.15,RDD,120);LB('ปล่อยคืนทีเดียว!',t,r,99,ORA,112)},
// 5 the suit
t=>{const w=at(5,'ทอขึ้น'),s=at(5,'ศัตรู'),c=at(5,'ชุดก็'),gl=at(5,'เรืองแสง'),b=at(5,'แล้วเขา'),r=at(5,'กลับไป');
 SHO(t,[[0,u=>{sav(t,['#ff9a4a','#ffc87a','#ffe9b8']);ground2(1150,'#c88a3a','#6a3a1a');BP(540,1260,1.32,t,{hot:.15})}],
 [w-.1,u=>weavK(t,ss((t-w)/1.6))],
 [s-.1,u=>{const k=ss((t-s)/3);gradB(['#0e4a5a','#2a9aa0','#c8f0d0']);city(1160,3,'#1a5a6a','#ffe9a8',140,220);ground2(1160,'#5a8a8a','#1a3a44');for(let i=0;i<2;i++)trooper(110+i*150,1240+i*20,.82,t+i,{la:[-1.2,-.3],ra:[-1.5,-.05],rh:()=>gun(0,0,1)});for(let i=0;i<7;i++){const v=(t*1.9+i/7)%1,X=mix(330,660,v);bulK(X,900+i*42%190,0,.9);if(v>.9)star5(676,900+i*42%190,30,'#ffe27a',LK9,5)}BP(780,1250,1.22,t,{hot:k*1.2,la:[-.9,-.9],ra:[-.9,-.9]});if(t>gl)glow(780,960,430,VBK,.5)}],
 [b-.1,u=>{const q=cl((t-r+.1)/1.4);gradB(['#2a0e4a','#7a2a9a','#ff8ac0']);ground2(1160,'#5a2a6a','#1c0c30');const go=t>r-.1;for(let i=0;i<3;i++){const X=130+i*90,f=go?q:0;at0(X-f*330,1240-Math.sin(Math.min(1,f)*3.14)*340-i*14,.86,()=>trooper(0,0,1,t+i,{wide:1,la:[-2.3,-.3],ra:[-2.3,-.3],noshadow:1}),-f*2.4)}if(go){boom(690,960,600,q);waveK(700,960,t,1-q*.5,'225,160,255',5,900)}else glow(720,960,460,VBK,.8);BP(720,1250,1.25,t,{hot:go?.2:1.4,la:[-1.5,-.1],ra:[-1.0,-.8]});}]]);
 LB('ทอจากไวเบรเนียม',t,w,s-.15,PUR,108);LB('ยิ่งโดนยิง ยิ่งเก็บพลัง',t,c,b-.15,TEA,90);LB('ส่งคืนให้คนยิง!',t,r,99,RDD,116)},
// 6 the shield
t=>{const c=at(6,'กัปตัน'),h=at(6,'ในหนัง'),s=at(6,'แข็งแรง'),l=at(6,'แต่หนัก'),p=at(6,'จะรับ'),b=at(6,'หรือรับ'),n=at(6,'ก็ไม่');
 SHO(t,[[0,u=>{const k=eoo((t-c+.3)/.6);gradB(['#3aa0e0','#a8dcf0','#fff0c8']);rays(540,820,t,'255,255,255',.2);if(t<c-.25)rshield(540,880,300,t*1.6);else{ground2(1170,'#8ad06a','#2f7a4a');CAPT(540,mix(1500,1260,k),1.22,t,{la:[-1.0,-1.2],lh:()=>rshield(0,0,118),ra:[-.7,-1.5]})}}],
 [h-.1,u=>{const w=t<l?.0:mix(0,1,ss((t-l)/.7));gradB(['#5a2a7a','#b05a9a','#ffc89a']);rays(540,820,t,'255,255,255',.1);ground2(1200,'#7a3a6a','#2c1230');scalq(540,1230,1.28,w,t,()=>rshield(0,-60,60),()=>{rr(-60,-66,120,66,6,LK9);rr(-54,-60,108,56,4,'#8a94a8');rr(-54,-60,108,14,4,'#c4cee0')})}],
 [p-.1,u=>{const v=cl((t-p)/.35),hit=t>p+.3?Math.exp(-(t-p-.3)*5):0;gradB(['#7a1a2a','#e05a3a','#ffd07a']);rays(560,900,t,'255,240,180',.16);ground2(1170,'#a04a3a','#4a1a1c');CAPT(700+hit*14,1260,1.18,t,{ang:1,la:[-1.35,-.2]});rshield(530+hit*14,1010,195,0);if(t<b-.1){fistK(mix(-260,250,v)-hit*30,960,1.15);if(hit>.02)for(let i=0;i<6;i++)star5(330+Math.cos(i)*150*(1.3-hit),960+Math.sin(i)*150*(1.3-hit),30*hit+4,'#fff')}else for(let i=0;i<8;i++){const q=(t*1.8+i/8)%1,Y=820+(i*73)%300;if(q<.7)bulK(mix(-60,330,q/.7),Y,0,1);else{const z=(q-.7)/.3;bulK(330-z*230,Y-z*240*(i%2?1:-1),2.6*z*(i%2?1:-1)+3.14,.8);if(z<.4)star5(338,Y,34,'#ffe27a',LK9,5)}}}]]);
 LB('โล่กัปตันอเมริกา',t,c,h-.15,SEA,112);LB('แข็งแรงกว่าเหล็ก',t,s,l-.15,PUR,112);LB('หนักแค่ 1 ใน 3',t,l,p-.15,PUR,124);LB('ไม่สะเทือน!',t,n,99,NVY,140)},
// 7 by accident
t=>{const a=at(7,'ความบัง'),n=at(7,'นักวิทยา'),m=at(7,'ผสม'),x=at(7,'โลหะอีก'),r=at(7,'เขาพยา'),y=at(7,'หลายสิบ'),f=at(7,'แต่ไม่');
 SHO(t,[[0,u=>{comicB(t,['#2aa8d8','#b8ecd0']);for(let i=0;i<10;i++){const A=i*.628;poly([[540,860],[540+Math.cos(A)*900,860+Math.sin(A)*900],[540+Math.cos(A+.22)*900,860+Math.sin(A+.22)*900]],'rgba(255,255,255,.28)')}const k=eoo(t/.5);poly(Array.from({length:24},(_,i)=>{const A=i*.2618,R=(i%2?330:440)*k;return[540+Math.cos(A)*R,890+Math.sin(A)*R]}),'#ffdd57',LK9,9);rshield(540,890,215*k,Math.sin(t*2)*.08)}],
 [n-.1,u=>{sky(['#2a4a6a','#4a7a9a','#a8cccc']);shelfK(t);MACL(500,1240,1.3,t,{wide:t>x,la:[-1.35,-.7],ra:[-1.35,-.7],lh:()=>at0(0,0,.5,()=>flaskK('#9a6aff')),rh:()=>at0(0,0,.5,()=>flaskK('#b8c4d4'))});deskB(1190);at0(500,1190,1,()=>{path('M-150 0 L-120 -130 H120 L150 0 Z','#4a3a34',LK9,9);ell(0,-130,120,24,LK9);ell(0,-130,108,17,CM('#ff8a3a','#ffe9ff',ss((t-x)/.6)));glow(0,-150,230,t>x?'235,190,255':'255,150,60',.9)});for(let i=0;i<6;i++){const v=(t*.8+i/6)%1;al((1-v)*.6,()=>circ(440+rnd(i)*120,1040-v*260,18+v*34,t>x?'#e0c8ff':'#ffd0a0'))}}],
 [r-.1,u=>{gradB(['#3a2a5a','#7a5a9a','#e8b8b0']);ground2(1160,'#5a4470','#1e1430');for(let i=0;i<9;i++){const z=since(t,r+.1+i*.22);if(z>0)at0(150+(i%3)*150+(i>5?40:0),1230-(i/3|0)*120,.62*z,()=>{at0(0,0,1,()=>{circ(0,0,104,LK9);circ(0,0,95,['#7a7a88','#8a7466','#6a7a80'][i%3]);circ(0,0,50,['#5a5a68','#6a5446','#4a5a60'][i%3]);path('M-60 -70 L-10 -20 L-30 20 L30 80 M-10 -20 L50 -50',null,LK9,8)},rnd(i)*2)})}MACL(800,1250,1.2,t,{sad:1,la:[-.6,-1.6],ra:[-.6,-1.6]});const q=since(t,y-.1);if(q>0)at0(290,680,q,()=>{circ(0,0,92,LK9);circ(0,0,82,'#fff7e2');path(`M0 0 L${Math.cos(t*9)*50} ${Math.sin(t*9)*50} M0 0 L${Math.cos(t*1.2)*34} ${Math.sin(t*1.2)*34}`,null,'#3a2a5a',9)});if(t>f)cross(300,1080,150,since(t,f))}]]);
 LB('เกิดจากความบังเอิญ',t,a,n-.15,RDD,96);LB('ไวเบรเนียม + โลหะลึกลับ',t,m,r-.15,SEA,80);LB('ไม่เคยทำซ้ำได้',t,f-.1,99,INKB,116,'#ffd0c0')},
// 8 adamantium
t=>{const b=at(8,'กลับให้'),n=at(8,'ชื่อว่า'),d=at(8,'อดาแมน'),l=at(8,'โลหะที่ต่อมา'),c=at(8,'หุ้ม'),w=at(8,'วูล์ฟ');
 SHO(t,[[0,u=>{sky(['#2a4a6a','#4a7a9a','#a8cccc']);shelfK(t);const k=ss((t-b)/.6);MACL(250,1240,1.1,t,{sad:t<b,wide:t>b+.2,ra:t>b?[-1.3,-.3]:[-.2,-.2]});deskB(1200);if(k>0){glow(690,1040,430*k,'200,235,255',.95);rays(690,1060,t,'255,255,255',.2*k);ingK(690,1200,1.35*k,t)}}],
 [n-.15,u=>{gradB(['#0a2038','#2a6a8a','#c8f0f4']);rays(540,900,t,'255,255,255',.18);glow(540,930,460,'200,240,255',.8);ingK(530,1080,1.7,t);for(let i=0;i<5;i++)star5(300+i*120,700+((i*97)%140),(22+10*Math.sin(t*6+i*2)),'#fff')}],
 [l-.1,u=>{const k=eoo((t-c-.05)/.3);gradB(['#3a1208','#b8401a','#ffb43a']);rays(540,840,t,'255,230,150',.18);ground2(1170,'#6a2a1a','#240c0a');WOLV(540,1255,1.16,t,{k:t<c?.02:Math.max(.02,k),la:[-1.25,-1.45],ra:[-1.25,-1.45],sad:0})}]]);
 LB('ได้โลหะตัวใหม่',t,b,n-.2,SEA,122);LB('อดาแมนเทียม',t,d,l-.15,NVY,136,'#d8f4ff');LB('กรงเล็บวูล์ฟเวอรีน',t,w-.5,99,INKB,100,'#ffdd57')},
