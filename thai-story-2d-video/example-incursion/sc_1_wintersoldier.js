const S=[
// 1 frozen
t=>{const b=at(1,'เขาจะถูกปลุก'),c=at(1,'มีใครบาง'),d=at(1,'เสร็จงาน');
 SHO(t,[[0,u=>{cryR(t);cryT(540,1500,1.18,t,()=>light(STL,()=>WSC(0,-YOF-20,1.28,t,{shut:1,m:'',noshadow:1,p:'stand'})))}],
 [b-.12,u=>{sky(['#0a2430','#2a7a94','#c8f4ff']);const f=at(1,'ก็ต่อ');light(STL,()=>CLQ(WSF,540,900,2.6,t,{m:t>f?'anger':'',shut:t<f}));if(t<f+.4){g.fillStyle=`rgba(200,245,255,${.45*(1-cl((t-f)/.4))})`;g.fillRect(-300,-300,1700,2600)}for(const[a,q]of[[-1,1],[1,-1]])for(let i=0;i<5;i++)path(`M${540+a*(560-i*30)} ${300+i*300} l${q*150} -60 l${-q*30} 90 Z`,'rgba(235,250,255,.8)')}],
 [c-.12,u=>{cityN(t,{sky:['#0a0408','#4a0a18','#c8282e']});roofT(1500);light(RDL,()=>WSO(540,1640,1.95,t,{p:'guard',m:'anger',hands:['fist','fist']}));}],
 [d-.12,u=>{cryR(t);const k=es(u/2);cryT(540,1500,1.18,t,()=>light(STL,()=>WSC(0,-YOF-20,1.28,t,{shut:1,m:'',noshadow:1,p:'stand'})),{ice:k>.4?1:0});g.fillStyle=`rgba(220,248,255,${k*.55})`;g.fillRect(-300,-300,1700,2600)}]]);
 LB('หลับในน้ำแข็ง',t,at(1,'ในน้ำแข็ง')-.05,b-.12,SEA,145);LB('ถูกปลุก!',t,at(1,'ก็ต่อ')-.05,c-.12,NVY,185);LB('มีใครต้องตาย',t,at(1,'ใครบาง')-.05,d-.12,RDD,145);LB('แช่แข็งต่อ',t,at(1,'แช่แข็ง')-.05,99,SEA,165)},
// 2 title
t=>{const b=at(2,'และเขา'),c=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#0a1420','#2a4a6a','#d8202c']);rays(540,940,t,'200,230,255',.14);const k=eoo(u/.4);light(STL,()=>WSO(540,mix(1150,1650,k),1.95,t,{p:'guard',m:'anger',hands:['fist','fist']}));for(let i=0;i<34;i++){const v=(t*.3+rnd(i))%1;circ(rnd(i+4)*1100+Math.sin(t+i)*30,v*1950,3+rnd(i)*6,'rgba(255,255,255,.75)')}}],
 [b-.12,u=>{campT(t);light(DY,()=>{CAMQ(320,1650,1.75,t,{p:'proud',m:'smile',hands:['fist','fist']});BUC(780,1650,1.65,t,{p:'hips',m:'joy',flip:1})})}],
 [c-.12,u=>{sky(['#3a6a9a','#8ab0d0','#f0e0c8']);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');[[60,540,460,540,-.03,['#c8b070','#f0e0b0'],()=>CLQ(BUC,290,780,1.4,t,{m:'joy'})],[560,570,460,510,.03,['#0a1420','#4a8aa0'],()=>CLQ(WSO,790,780,1.3,t,{m:'anger'})],[90,1110,920,310,0,['#d8202c','#f0a08a'],()=>CLQ(BCP,540,1230,1.25,t,{m:''})]].forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})}]]);
 LB('วินเทอร์โซลเจอร์',t,at(2,'วินเทอร์')-.05,b-.12,RDD,128);LB('เพื่อนที่ดีที่สุด',t,at(2,'เพื่อนที่')-.05,c-.12,NVY,140);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 orphan
t=>{const b=at(3,'แม่จาก'),c=at(3,'ส่วนพ่อ'),d=at(3,'เด็กกำพร้า');
 SHO(t,[[0,u=>{sky(['#c8b070','#f0e0b0']);rays(540,900,t,'255,255,255',.2);light(DY,()=>CLQ(BUC,540,900,2.6,t,{m:'smile'}))}],
 [b-.12,u=>{sky(['#8a7a6a','#c8b8a0']);pstR(540,900,2.6,t,BMM,{m:'smile',a:1},Math.sin(t)*.02,'#d8c8a8');veil1(.18,'60,40,30')}],
 [c-.12,u=>{campT(t,{sky:['#8a7a6a','#c8a888','#f0d8b0']});const f=at(3,'แล้วก็เสีย'),k=es((t-f)/.8);light(WRM,()=>{al(1-k*.92,()=>SLD[0](690,1640,1.7,t,{p:'talk',m:'smile',flip:1,hands:['relax','open'],noshadow:k>0}));BU0(300,1650,1.7,t,{p:k>0?'sad':'talk',m:k>0?'sad':'joy',tear:k>.6})})}],
 [d-.12,u=>{campT(t);const f=at(3,'เป็นขวัญใจ');light(DY,()=>{SLD[0](170,1620,1.45,t,{p:t>f?'shout':'stand',m:'smile'});SLD[1](910,1620,1.45,t,{p:t>f?'shout':'stand',m:'smile',flip:1});SLD[2](720,1560,1.3,t,{p:'stand',m:'smile',flip:1});BUC(480,1670,1.55,t,{p:'hips',m:'joy'})})}]]);
 LB('บัคกี้ บาร์นส์',t,at(3,'บัคกี้')-.05,b-.12,NVY,150);LB('เด็กกำพร้า',t,d,at(3,'เป็นขวัญ')-.1,PUR,165);LB('ขวัญใจทหาร',t,at(3,'ขวัญใจ')-.05,99,GRN,155)},
// 4 clumsy Steve
t=>{const b=at(4,'คืนหนึ่ง'),c=at(4,'เจอเขา'),d=at(4,'ทหารซุ่มซ่ามคนนั้น');
 SHO(t,[[0,u=>{campT(t);const w=Math.sin(t*9)*.08;light(DY,()=>at0(540,1640,1,()=>STP(0,-YOF,1.85,t,{p:'shout',m:'shock',hands:['open','open'],noshadow:1}),w));for(let i=0;i<5;i++){const v=(t*.8+i/5)%1;at0(300+i*120,900+v*800,.8,()=>cel(['M-40 -20 H40 V30 H-40 Z','M-30 -30 Q0 -50 30 -30 V30 H-30 Z','M-50 -8 H50 V8 H-50 Z'][i%3],['#c8c0a8','#8a8a60','#b0704a'][i%3],{l:7}),v*5+i)}}],
 [b-.12,u=>{campT(t,{night:1,sky:['#0a1030','#2a3a6a','#5a6a9a']});light(NT,()=>BUC(mix(250,420,es(u/1.6)),1650,1.75,t,{p:u<1.6?'walk':'reach',m:'smile',hands:['relax','open']}))}],
 [c-.12,u=>{sky(['#8a7a48','#c8b070','#e8d8a0']);path('M-60 -60 H540 L200 2000 H-60 Z','#a8985a',IK,10);path('M1140 -60 H540 L900 2000 H1140 Z','#a8985a',IK,10);glow(540,500,360,'255,220,140',.8);light(WRM,()=>{STP(700,1640,1.8,t,{p:'plead',m:'shock',flip:1,front:()=>{cel('M-70 -170 L70 -170 L84 10 L-84 10 Z','#2a5ac0',{l:8,sx:12});const p=[];for(let i=0;i<10;i++){const A=i*.628-1.571,q=i%2?17:42;p.push([Math.cos(A)*q,-100+Math.sin(A)*q])}poly(p,'#fff')}});BUC(230,1660,1.6,t,{p:'shout',m:'shock',yell:1,hands:['open','open']})})}],
 [d-.12,u=>{const k=es(cl((u-1.3)/.9));sky(['#2a5ac0','#8ac8f8','#fff']);rays(540,950,t,'255,255,255',.3);light(DY,()=>halfsQ(540,950,k,()=>CLQ(STP,540,950,2.3,t,{m:'smile'}),()=>CLQ(CAMQ,540,950,2.3,t,{m:'smile',shield:0})))}]]);
 LB('สตีฟ จอมซุ่มซ่าม',t,at(4,'ชื่อสตีฟ')-.05,b-.12,ORA,130);LB('เปิดเต็นท์...',t,at(4,'เปิดเต็นท์')-.05,c-.12,NVY,155);LB('กัปตันอเมริกา!',t,at(4,'กัปตัน')-.05,99,RDD,145)},
// 5 partners
t=>{const b=at(5,'ใคร'),c=at(5,'แต่ความ'),d=at(5,'งานเงียบ');
 SHO(t,[[0,u=>{warD(t,{sky:['#4a5a7a','#c88a6a','#ffd8a0']});light(WRM,()=>{CAMQ(320,1650,1.75,t,{p:'run',m:'anger'});BUC(780,1650,1.6,t,{p:'run',m:'smile'})})}],
 [b-.12,u=>{sky(['#d8c89a','#f0e4c0']);at0(540,770,since(u,.05),()=>{cel('M-370 -500 H370 V500 H-370 Z','#f4ecd8',{l:12,sx:10});g.save();g.beginPath();g.rect(-340,-470,680,760);g.clip();g.fillStyle='#d8402c';g.fillRect(-400,-500,800,900);rays(0,0,t,'255,255,255',.3);light(DY,()=>CLQ(BUC,0,-60,1.9,t,{m:'joy'}));g.restore();txt('ฮีโร่หนุ่มของเรา!',0,410,100,'#2a4a9a','center')},-.03)}],
 [c-.12,u=>{sky(['#0a0c14','#1a2430','#3a4a54']);glow(540,500,420,'200,220,240',.35);light(CHL,()=>BUC(540,1650,1.9,t,{p:'punch',m:'anger',hands:['fist','fist'],q:{h:[[-60,-330],[120+90*Math.abs(Math.sin(t*4)),-420]]}}))}],
 [d-.12,u=>{cityN(t,{sky:['#05060f','#101428','#2a2a4a'],mx:900});roofT(1480);light({sh:'#05060f',k:.78,rim:'#8ab0ff',x:1},()=>BUC(mix(200,560,es(u/2)),1620,1.7,t,{p:'crouch',m:'',hands:['open','fist']}))}]]);
 LB('คู่หู!',t,at(5,'คู่หู')-.05,b-.12,ORA,210);LB('ฝึกงานลับ',t,at(5,'ฝึกเขา')-.05,d-.12,'#2a3440',165);LB('ในความมืด',t,at(5,'ในความ')-.05,99,'#1c1c34',165)},
// 6 the plane
t=>{const b=at(6,'บัคกี้'),c=at(6,'สตีฟ');
 SHO(t,[[0,u=>{sky(['#1a2440','#4a5a8a','#d88a6a']);for(let i=0;i<6;i++)ell(1300-((i*290+t*340)%1700),420+(i%4)*260,240,60,'rgba(255,255,255,.35)');const f=at(6,'ของบารอน');light(NT,()=>{if(t<f-.1){planQ(620,760,1.15,t,-.12);CAMQ(200,1640,1.25,t,{p:'run',m:'anger'});BUC(460,1660,1.2,t,{p:'run',m:'anger'})}else ZEM(540,1650,1.9,t,{p:'hips',m:'evil'})})}],
 [b-.12,u=>{sky(['#1a2440','#4a5a8a','#d88a6a']);for(let i=0;i<8;i++)ell(1300-((i*290+t*620)%1700),320+(i%5)*280,240,50,'rgba(255,255,255,.4)');light(NT,()=>{at0(560,1230+Math.sin(t*5)*18,1,()=>{planQ(0,0,1.7,t,-.06)});BUC(500,1130+Math.sin(t*5)*18,1.15,t,{p:'crouch',m:'anger',noshadow:1,hands:['fist','fist']})});spdL(t,'255,255,255',14)}],
 [c-.12,u=>{const f=at(6,'ปล่อยมือ');sky(['#4a1420','#c8402a','#ffc88a']);rays(540,860,t,'255,230,200',.18);light(RDL,()=>CLQ(CAMQ,540,880,t>f?2.7:2.3,t,{m:'shock',yell:t>f-.1,shield:0,p:'reach',hands:['fist','open']}))}]]);
 LB('บารอนซีโม่',t,at(6,'บารอน')-.05,b-.12,PUR,165);LB('กับดัก!',t,at(6,'กับดัก')-.05,at(6,'ปล่อยมือ')-.1,ORA,190);LB('ปล่อยมือ!!',t,at(6,'ปล่อยมือ')-.05,99,RDD,180)},
