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
// clip 24 helpers
// labels never wider than 800 px
const L=(s,k,bg,z=96,fg='#fff')=>{const w=tw(s,z)+z*1.3;lab(s,300,k,bg,fg,490,w>800?z*800/w:z)};
// clip 25 helpers
const fgB=(t,k,n=12)=>{for(let i=0;i<n;i++){const q=i%2?1:-1,j=i>>1,a=540+q*(760+j*70),b=540+q*(46+j*92);stalk(mix(a,b,cl(k*1.25-j*.05)),60-j*2,i%3?'#48a850':'#7ac850',i%3?'#8ad870':'#c4ec80',t,i+20,q*.02)}};
const mapT=(t,k)=>at0(540,900,1,()=>{path('M-430 -300 Q0 -340 430 -300 L440 300 Q0 260 -440 300 Z','#ecd8a4',LK9,10);path('M-440 -300 q-40 20 0 50 M440 300 q30 -20 0 -50',null,'#b08a50',12);for(const d of['M-360 -160 C-300 -240 -160 -220 -150 -140 C-170 -60 -250 -60 -230 40 C-240 120 -300 60 -320 -40 Z','M-60 -200 C40 -250 260 -240 340 -170 C360 -80 250 -80 240 0 C180 40 140 -40 80 -20 C20 40 60 130 0 170 C-60 120 -60 20 -100 -40 Z','M220 90 C280 60 350 90 340 150 C290 190 220 170 220 90 Z'])path(d,'#a8b878','#7a7a48',6);for(let i=0;i<4;i++)path(`M${-420} ${-180+i*110} Q0 ${-210+i*110} 420 ${-180+i*110}`,null,'rgba(120,90,50,.25)',4)});
const windL=(x,y,t,k,c='190,255,220',n=5)=>{for(let i=0;i<n;i++){const A=t*2.4+i*1.257,r=130+i*46;g.beginPath();for(let j=0;j<=26;j++){const B=A+j*.12;g.lineTo(x+Math.cos(B)*r*1.25,y+Math.sin(B)*r*.8)}g.strokeStyle=`rgba(${c},${.75*k})`;g.lineWidth=11-i;g.lineCap='round';g.stroke()}};
const leafW=(x,y,t,k,c='#8ae08a',n=16)=>{for(let i=0;i<n;i++){const A=i*.8+t*(2+rnd(i)),r=(120+rnd(i+3)*330)*k;ell(x+Math.cos(A)*r*1.2,y+Math.sin(A)*r*.85,22,9,i%3?c:'#ffd0dc',A*2)}};
const soundW=(x,y,t,k,c='150,230,200',dir=1)=>{for(let i=0;i<5;i++){const u=(t*.55+i/5)%1;g.beginPath();g.arc(x,y,80+u*560,dir>0?-.7:2.44,dir>0?.7:3.84);g.strokeStyle=`rgba(${c},${.8*k*Math.sin(u*3.14)})`;g.lineWidth=12;g.stroke()}};
const ghostY=(x,y,s,t,k,o={})=>{glow(x,y-300*s,360*s,JAD,.6*k);al(.72*k,()=>YING(x,y,s,t,{noshadow:1,fly:1,...o}))};
const armV=(i,x,y,s,t,o={})=>VTL(i,x,y,s,t,{c:'#b8303a',d:'#6a1c24',...o});
const flyRg=(x0,y0,x1,y1,k,t,c,r=46)=>{for(let i=0;i<10;i++){const u=ss(k*1.7-i*.07);if(u>0)ringT(mix(x0,x1,u)+Math.sin(i*2.1+t*3)*(120*Math.sin(u*3.14)+20)*(u<1?1:.2),mix(y0,y1,u)+Math.cos(i*1.7+t*3)*(110*Math.sin(u*3.14)+30)*(u<1?1:.2)-Math.sin(u*3.14)*120,r,t+i,c,1)}};
const shadM=(x,y,s,t,o={})=>sp(x,y,s,t,{big:1,ang:1,sk:'#4a4460',skd:'#38344c',hair:'short',hc:'#34304a',eye:'#d8402e',c:'#3e3a56',d:'#322e46',pants:'#322e46',...o});
const scaleD=()=>{path('M-90 -70 Q0 -110 90 -70 Q100 40 0 110 Q-100 40 -90 -70 Z','#f0f2f6',LK9,8);path('M0 -82 V92 M-44 -76 Q-46 10 -22 62 M44 -76 Q46 10 22 62',null,'#c8d2e2',7);path('M-74 -58 Q0 -92 74 -58',null,'#ff8a7a',9)};
const S=[
// 1 the forest that eats cars
t=>{const m=at(1,'ขยับ'),w=at(1,'ใครเลี้ยว'),c=at(1,'ปิดล้อม'),e=at(1,'กลืนหาย');
 const sway=t>m-.1&&t<w?Math.abs(Math.sin((t-m)*3.4))*.34:0,k=t<w?sway:mix(0,.86,ss((t-c+.35)/1.1)),f=ss((t-e+.15)/.8);
 bambB(t,k);const sh=t>c?Math.sin(t*34)*7*(1-f):0;carV(540+sh,1290,mix(.62,.98,ss(t/(w+.2)))*(1-.12*f),t,{face:1,sp:t>c?22:9});fgB(t,f);if(f>.6)leafW(540,900,t,1-(f-.6),'#8ae08a',14);if(f>0)veil1(.32*f,'4,30,26');
 LB('ป่าไผ่ขยับได้!',t,m,w-.1,GRN,126);LB('กลืนทั้งคัน!',t,e,99,RDD,138)},
// 2 the hidden village
t=>{const n=at(2,'ต้าหลัว'),m=at(2,'ที่ไม่มี'),d=at(2,'นี่คือ'),s=at(2,'มีสปอยล์');
 SHO(t,[[0,u=>{talB(t);VTL(1,300,1260,.72,t);VTL(2,760,1260,.72,t);fgB(t,1-ss((t-.5)/1.3))}],
 [m-.1,u=>{gradB(['#12384a','#2f7a86','#c8e8c8']);rays(540,900,t,'255,255,255',.1);mapT(t);const q=since(t,m+.7);at0(350,860,q,()=>{glow(0,0,170,'255,90,70',.7);txt('?',0,86,250,'#e0402e','center','#fff6e0',30)},Math.sin(t*4)*.09);at0(760,1010,since(t,m+1.1),()=>txt('?',0,60,180,'#e0402e','center','#fff6e0',26),-Math.sin(t*4)*.1)}],
 [d-.1,u=>{talB(t,{sky:['#5a3a8a','#f08a8a','#ffe0a8']});SCI(280,1250,1.08,t,{smile:1,la:[-.9,-.9],ra:[-.4,-.7]});MORR(740,1230,1.05,t);warn(740,720,.92,since(t,s-.2))}]]);
 if(t>n-.1&&t<m-.15)V('ต้าหลัว',210*since(t,n-.05),'#ffdd57',400,490);LB('ไม่มีบนแผนที่ไหน',t,m,d-.15,RDD,112);LB('ดินแดนลับจากเรื่องชางชี',t,d+.1,s-.15,PUR,96);LB('มีสปอยล์นะครับ',t,s,99,RDD,108)},
// 3 beasts of legend
t=>{const d=at(3,'อีกมิติ'),f=at(3,'เต็มไป'),q=at(3,'กิเลน'),h=at(3,'นกหงส์'),x=at(3,'จิ้งจอก'),l=at(3,'และสิงโต'),e=at(3,'ที่คอย');
 SHO(t,[[0,u=>{space(t);earth(170,1180,190,t);const k=eoo((t-d+.5)/.8);at0(610,840,Math.max(.01,k),()=>{glow(0,0,520,JAD,.9);circ(0,0,352,LK9);circ(0,0,342,'#e8b84a');g.save();g.beginPath();g.arc(0,0,318,0,7);g.clip();g.translate(-430,-690);g.scale(.8,.8);talB(t);g.restore();for(let i=0;i<12;i++){const A=i*.5236+t*.3;circ(Math.cos(A)*331,Math.sin(A)*331,9,'#fff2c8')}})}],
 [f-.1,u=>{talB(t);FENX(470,620,.62,t);QILI(250,1230,.72,t);FOXN(590,1240,.8,t);LIOG(870,1240,.72,t)}],
 [q-.1,u=>{gradB(['#1f4a8a','#6ab0d8','#e8f4d8']);karst(130,1140,1.1,'#7ab8b0','#5a9a9a');karst(960,1140,1,'#7ab8b0','#5a9a9a');ground2(1130,'#8ad07a','#2f7a5a');QILI(520,1240,1.42,t)}],
 [h-.1,u=>{gradB(['#5a2a7a','#e86a7a','#ffd08a']);sun(300,520,70,t);cloud(220,1150,1.2,'#ffe4d0',.9);cloud(860,1230,1.4,'#ffd8c4',.9);FENX(640,1010,1.35,t)}],
 [x-.1,u=>{gradB(['#0a1a4a','#2a4a8a','#7a9ac8'],{st:70,t});moon(820,500,80);ground2(1140,'#3a6a7a','#122a3a');FOXN(540,1240,1.75,t)}],
 [l-.1,u=>{talB(t,{sky:['#e86a3a','#ffb06a','#fff0c0']});LIOG(540,1260,1.52,t);if(t>e-.1){VTL(1,130,1270,.6,t,{smile:1});VTL(0,950,1270,.6,t,{smile:1})}}]]);
 LB('อยู่ในอีกมิติ',t,d,f-.15,PUR,126);LB('กิเลน',t,q,h-.15,TEA,150);LB('นกหงส์',t,h,x-.15,RDD,150);LB('จิ้งจอกเก้าหาง',t,x,l-.15,SEA,126);LB('สิงโตผู้พิทักษ์',t,l,99,ORA,122)},
// 4 Morris
t=>{const n=at(4,'ฮุ่นตุ้น'),b=at(4,'ตัวกลม'),l=at(4,'หกขา'),w=at(4,'สี่ปีก'),f=at(4,'แต่ไม่'),m=at(4,'ตัวนี้'),r=at(4,'และมัน');
 SHO(t,[[0,u=>{gradB(['#1a7a8a','#6ad0c0','#fff0b8']);rays(540,900,t,'255,255,255',.18);ground2(1160,'#8ad07a','#2f7a5a');const k=eoo((t-n+.5)/.5),fly=t>w-.2&&t<f;MORR(540,mix(1700,fly?1130:1250,k),1.6,t,{fly:fly});
   if(t>l-.1&&t<w-.15)for(let i=0;i<6;i++)at0(372+i*67,1196,.82*since(t,l+i*.07),()=>{circ(0,0,31,LK9);circ(0,0,27,'#ffdd57');txt(String(i+1),0,15,42,INK)});
   if(t>f)at0(540,1010,since(t,f+.1),()=>txt('?',0,70,230,'#fff','center',INK,30),Math.sin(t*4)*.12)}],
 [m-.1,u=>{const z=ss((t-r)/1);talB(t);if(z<1)al(1-z,()=>{MORR(520,1220,1.35,t);hrt(790,820,.6*since(t,m+.7),t,'#ff5a7a')});if(z>0)al(z,()=>{bambB(t,.12);const v=cl((t-r)/2.6);for(let i=0;i<7;i++)if(v*8>i)ell(mix(300,760,i/7),1300-i*42,15,9,'#fff2b8');MORR(mix(260,720,v),mix(1310,1080,v),mix(1.2,.72,v),t);glow(760,860,280,'255,240,170',v)})}]]);
 if(t>n-.1&&t<l-.15)V('ฮุ่นตุ้น',190*since(t,n-.05),'#ffdd57',400,490);LB('หกขา',t,l,w-.15,TEA,150);LB('สี่ปีก',t,w,f-.15,PUR,150);LB('ไม่มีหน้า!',t,f,m-.15,RDD,146);LB('ชื่อ มอร์ริส',t,m+.1,r-.15,ORA,136);LB('จำทางกลับบ้านได้',t,r,99,GRN,108)},
// 5 the gate
t=>{const d=at(5,'หน้าที่'),g0=at(5,'คือเฝ้า'),k0=at(5,'ที่ขัง'),y=at(5,'มานาน');
 SHO(t,[[0,u=>{talB(t,{sky:['#3a5a9a','#a8a0d0','#ffe0c0']});for(const [i,X,s] of[[0,190,.98],[3,430,.9],[2,660,.98],[1,890,.9]])VTL(i,X,1250,s,t,{ang:t>d,rh:i%2?null:spearT,ra:i%2?undefined:[-.5,-1.1]})}],
 [g0-.1,u=>{cliffG(t);gateD(540,900,mix(310,290,ss(u/2)),t);for(const [i,X] of[[0,130],[4,950]])armV(i,X,1290,.78,t,{ang:1,ra:[-.5,-1.1],rh:spearT})}],
 [k0-.1,u=>{gradB(['#08061a','#2a1236','#6a1f4a']);const k=ss(u/1);glow(540,860,620,'200,60,120',.6);al(k,()=>DWEL(540,960,.98,t,{}));for(const [X,Y,s] of[[170,1190,.62],[910,1210,.66],[300,620,.42],[800,600,.46]])SEAT(X,Y,s,t+X,{soul:1});for(let i=0;i<7;i++){rr(110+i*138,-100,26,2100,6,LK9);rr(114+i*138,-100,18,2100,4,'#a8443e')}}],
 [y-.1,u=>{cliffG(t,{sky:['#0a1030','#2a2a5a','#6a4a7a']});gateD(540,890,290,t,.05+.04*Math.sin(t*6));const D2=(t*2)%6.28;moon(540+Math.cos(-1.57+u*.9)*430,430+u*20,42);for(let i=0;i<3;i++)SEAT(260+i*280,660,.0001,t);armV(1,130,1290,.78,t,{});armV(2,950,1290,.78,t,{ra:[-.5,-1.1],rh:spearT})}]]);
 LB('หน้าที่ของหมู่บ้าน',t,d,g0-.15,SEA,112);LB('ประตูผนึก',t,g0+.2,k0-.15,RDD,140);LB('ปีศาจกินวิญญาณ',t,k0+.1,y-.15,INKB,112,'#ffb0c0');LB('เฝ้ามาหลายพันปี',t,y,99,PUR,116)},
// 6 the dragon
t=>{const m=at(6,'มังกร'),c=at(6,'ปิดประตู'),s=at(6,'แล้วเกล็ด'),a=at(6,'ก็กลาย'),f=at(6,'ที่ใช้');
 SHO(t,[[0,u=>{cliffG(t,{sky:['#1a2a6a','#4a7ab8','#ffd8a0'],w:['#3ab0c0','#14506a']});const k=eoo((t-m+.6)/1.1);g.save();g.translate(0,(1-k)*900);DRAG([[540,2000],[420,1700],[760,1480],[880,1200],[640,1050],[330,1130],[200,900],[330,690],[600,720],[760,800]],74,t,{roar:t>m?1:0});g.restore();for(let i=0;i<12;i++){const v=(t*1.2+i/12)%1,A=-2.7+i*.2;ell(650+Math.cos(A)*v*420,1240+Math.sin(A)*v*340+v*v*260,16*(1-v)+3,20*(1-v)+3,'rgba(220,245,255,.85)')}}],
 [c-.25,u=>{const z=ss((t-c)/.5);cliffG(t,{sky:['#1a2a6a','#4a7ab8','#ffd8a0']});gateD(540,820,290,t,0,{open:z<.5});if(z<.5)al(1-z*2,()=>{DWEL(540,860,.42,t,{})});if(z>.5){rays(540,820,t,'255,240,190',.22*(1-cl((t-c-.5)/1.4))+.04)}DRAG([[-200,1500],[60,1330],[420,1290],[820,1330],[1010,1150],[930,960],[760,1000]],54,t,{flip:1});if(z>.3&&z<1)boom(540,820,420,z)}],
 [s-.1,u=>{gradB(['#5a1a2a','#c8503a','#ffce8a']);rays(540,900,t,'255,255,230',.2);const k=eoo(u/.6);for(let j=0;j<4;j++)for(let i=0;i<5-(j%2);i++){const X=540+(i-2+(j%2)*.5)*190,Y=640+j*150;at0(X,Y,k*(1+.04*Math.sin(t*4+i+j)),()=>scaleD())}}],
 [a-.1,u=>{gradB(['#2a4a3a','#6aa87a','#f0f0b8']);rays(540,900,t,'255,255,255',.14);ground2(1170,'#8a6a4a','#3a2a1e');armV(1,250,1250,1.05,t,{});armV(0,800,1250,1.05,t,{ra:[-.5,-1.1],rh:spearT});for(const [X,Y] of[[250,1250],[800,1250]])for(let r=0;r<3;r++)for(let i=0;i<3;i++)path(`M${X-54+i*36} ${Y-300+r*34} q18 24 36 0`,null,'#ffc0a8',6);glow(540,900,200,'255,240,200',.7);at0(540,960,.95,()=>scaleD())}],
 [f-.1,u=>{cliffG(t,{sky:['#3a1a4a','#a84a6a','#ffb08a']});const h=(t-f)%1.1,q=cl(h/.3);armV(0,250,1270,1.08,t,{ang:1,ra:[mix(-.6,-1.5,q),mix(-1.2,-.05,q)],rh:()=>at0(0,0,1,spearT,mix(.1,1.4,q))});SEAT(760+(h>.3?(h-.3)*160:0),820,1.5,t,{});if(h>.26&&h<.6)star5(640,860,90*(1-(h-.26)/.34)+1,'#fff2b8',LK9,6)}]]);
 LB('มังกรผู้พิทักษ์',t,m,c-.4,SEA,124);LB('เกล็ดมังกร',t,s,a-.15,RDD,140);LB('ชุดเกราะและอาวุธ',t,a+.1,f-.15,GRN,112);LB('ใช้สู้กับปีศาจ',t,f,99,PUR,124)},
// 7 Wenwu
t=>{const n=at(7,'เหวินอู่'),y=at(7,'หนึ่งพัน'),r=at(7,'เขาพบ'),p=at(7,'มันให้'),l=at(7,'และชีวิต');
 SHO(t,[[0,u=>{gradB(['#3a1a14','#a84a2a','#ffbe6a']);sun(780,540,80,t);mount(180,1140,1.3,'#7a3a2a','#5a2a22');mount(900,1140,1.2,'#7a3a2a','#5a2a22');ground2(1130,'#a8603a','#3a1a14');at0(540,mix(1700,1265,eoo((t-n+.6)/.6)),1.06,()=>WENW(0,0,1,t,{old:1,ang:1,cape:'#4a2024'}))}],
 [r-.25,u=>{gradB(['#07101e','#14304a','#2a6a8a'],{st:30,t});path('M-60 -100 H300 C200 300 260 700 100 1200 L-60 1300 Z','#1a2a3e',LK9,6);path('M1140 -100 H800 C900 300 820 700 980 1200 L1140 1300 Z','#1a2a3e',LK9,6);ground2(1160,'#2a4a5a','#0a1420');glow(540,800,560,BLR,.8);rays(540,800,t,'150,210,255',.14);orbR(540,800,320,t,BLR,eoo((t-r+.1)/.8),10,66);WENW(540,1300,.72,t,{old:1,la:[-2.3,-.3],ra:[-2.3,-.3],wide:1})}],
 [p-.1,u=>{const k=ss(u/.7);gradB(['#0a0a34','#2a3a9a','#7ab0ff'],{st:40,t});rays(540,860,t*3,'170,215,255',.2);ground2(1170,'#2a3a7a','#0c1034');for(let i=0;i<4;i++)bolt(540,900,540+Math.cos(i*1.57+t*2+.5)*560,840+Math.sin(i*1.57+t*2+.5)*440,t+i,'#9ad0ff');WENW(540,1260,1.24,t,wRg({old:1,ang:1,la:[-1.35,-.25],ra:[-1.35,-.25]},BLR,k))}],
 [l-.1,u=>{gradB(['#1a1040','#5a3a8a','#e8a0a0'],{st:40,t});for(let i=0;i<3;i++){const X=205+i*325,k=since(t,l+i*.42);rr(X-140,560,280,720,20,LK9);rr(X-132,568,264,704,16,['#c8783a','#3a7a8a','#4a5a9a'][i]);if(k>0)at0(X,1230,k*.86,()=>[()=>WENW(0,0,1,t,{old:1}),()=>WENW(0,0,1,t,{c:'#4a4a3a',d:'#2e2e24'}),()=>WENW(0,0,1,t,{})][i]());if(i<2)path(`M${X+146} 920 h26 m-14 -16 l16 16 l-16 16`,null,'#ffdd57',10)}}]]);
 if(t>n-.1&&t<r-.4)V('เหวินอู่',200*since(t,n-.05),'#ffdd57',400,490);LB('วงแหวนสิบวง',t,r,p-.15,SEA,132);LB('พลังที่ยิ่งใหญ่',t,p+.1,l-.15,NVY,124);LB('ไม่แก่ ไม่ตาย',t,l,99,PUR,134)},
// 8 the army
t=>{const a=at(8,'เท็นริงส์'),c=at(8,'ยึดเมือง'),k0=at(8,'ล้มอาณา'),e=at(8,'มาทุกยุค'),h=at(8,'มีทุกอย่าง'),n=at(8,'แต่ก็');
 SHO(t,[[0,u=>{gradB(['#1a0a1e','#6a1f2e','#e8703a']);rays(540,780,t,'255,200,140',.12);ground2(1140,'#5a2a2a','#1a0a10');for(const X of[170,910]){rr(X-6,560,12,620,4,'#3a2018');path(`M${X} 570 h${X<540?150:-150} q${X<540?-20:20} ${70+Math.sin(t*4)*10} 0 150 h${X<540?-150:150} Z`,'#c4222e',LK9,6);circ(X+(X<540?66:-66),646,34,GDK);circ(X+(X<540?66:-66),646,22,'#c4222e')}WENW(540,1180,.92,t,wRg({old:1,ang:1,la:[-.7,-.5],ra:[-.7,-.5]},BLR));armyT(t,1290,8)}],
 [c-.1,u=>{gradB(['#1c0c14','#8a2a1c','#ff9a4a']);for(let i=0;i<5;i++){pagd(110+i*215,1140,1.05-(i%2)*.2,1+(i%3),'#5a2a24')}for(let i=0;i<4;i++)fire(180+i*240,1130,.9+(i%2)*.3,t+i);ground2(1150,'#4a201a','#14080a');armyT(t,1280,8);for(let i=0;i<6;i++){const v=(t*.9+i/6)%1;path(`M${mix(-60,1140,v)} ${820-Math.sin(v*3.14)*330} l-46 ${-20+v*40}`,null,'#ffd08a',8)}}],
 [k0-.1,u=>{const q=cl((t-k0-.1)/.7);gradB(['#2a1040','#8a3a7a','#ffb08a']);rays(540,1100,t,'255,255,255',.1);ground2(1170,'#5a2a5a','#1c0c24');const b=q<1?1-(1-q)**2:1;at0(mix(540,600,q),q<.75?mix(640,1130,(q/.75)**2):1130-Math.sin((q-.75)/.25*3.14)*40,1.9,()=>{path('M-90 0 L-110 -100 L-54 -50 L0 -130 L54 -50 L110 -100 L90 0 Z',GDK,LK9,8);rr(-92,-16,184,30,6,'#c8902a');for(const X of[-54,0,54])circ(X,-2,10,'#e0405a')},q*1.9);if(q>.74)for(let i=0;i<6;i++)star5(600+Math.cos(i)*200,1130+Math.sin(i)*110,24*(1-cl((t-k0-.8)/.5))+1,'#fff2b8')}],
 [e-.1,u=>{gradB(['#101a3a','#3a4a8a','#d0a0a8'],{st:40,t});for(let i=0;i<4;i++){const z=since(t,e+i*.16);at0(170+i*245,900,z,()=>{rr(-108,-250,216,500,16,LK9);rr(-101,-243,202,486,12,['#b8643a','#7a8a4a','#4a7a9a','#5a4a8a'][i]);at0(0,200,.5,()=>TRW(0,0,1,t+i,{c:['#8a3a2a','#5a5a34','#33506a','#33384a'][i],ra:[-.5,-1.2],rh:spearT}))})}}],
 [h-.1,u=>{hallR(t);for(let i=0;i<9;i++)ell(150+i*98,1220+(i%3)*24,64,24,i%2?'#e8b84a':'#ffd65a');for(let i=0;i<14;i++)circ(110+i*66,1196-(i%4)*20,17,i%3?'#ffd65a':'#ff7a6a');rr(380,760,320,450,18,LK9);rr(388,768,304,440,14,'#5a1c24');WENW(540,1235,1.12,t,wRg({sad:t>n,shut:t>n+.6},BLR,.4))}]]);
 LB('กองทัพเท็นริงส์',t,a,c-.15,RDD,120);LB('ยึดเมือง',t,c,k0-.15,ORA,140);LB('ล้มอาณาจักร',t,k0,e-.1,PUR,128);LB('ทุกยุคทุกสมัย',t,e+.05,h-.15,NVY,124);LB('มีทุกอย่าง',t,h,n-.15,ORA,138);LB('แต่ยังไม่พอ',t,n,99,INKB,136)},
