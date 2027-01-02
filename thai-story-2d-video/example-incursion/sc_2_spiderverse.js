// 7 Morlun arrives
t=>{const b=at(7,'มอร์ลัน'),c=at(7,'ยิ่งเหยื่อ'),d=at(7,'และเขา');
 SHO(t,[[0,u=>{cityN(t,{sky:['#0a0418','#2a0a2a','#7a1a3a']});const k=eoo(u/1);hexP(540,1040,mix(40,430,k),t,()=>{sky(['#3a0a1a','#a8203a','#ffb0a0']);light({sh:'#0a0410',k:.95,rim:'#ff9aa0',x:1},()=>MLN(540,1560,1.7,t,{noshadow:1,p:'walk',m:'evil'}))},'255,70,90')}],
 [b-.12,u=>{hallL(t);light(RDL,()=>MLN(540,1660,2.05,t,{p:'hips',m:'smirk'}))}],
 [c-.12,u=>{sky(['#14041a','#4a0a3a','#b8284a']);light(RDL,()=>{const k=.5+.5*Math.sin(t*3);SPD(790,1650,1.6,t,{p:'hurt',m:'shock',flip:1,hands:['open','open']});MLN(300,1650,1.75,t,{p:'reach',m:'evil',hands:['relax','claw']})});SUCK(760,1140,520,960,t)}],
 [d-.12,u=>{hallL(t);const f=at(7,'ทั้งบ้าน');light(RDL,()=>{const E=[[SLS,540,1550,1.6],[DMS,870,1620,1.35],[VRN,190,1620,1.4]];E.forEach(([F,X,Y,s],i)=>{const k=eoo((t-at(7,'เขาพา')-i*.25)/.5);k>0&&F(X,Y+(1-k)*120,s,t+i,{a:k,...(F==DMS?{flip:1}:{}),...(F==VRN?{p:'hips',m:'smirk'}:{})})});MLN(430,1700,1.65,t,{p:'proud',m:'evil',hands:['fist','fist']})})}]]);
 LB('มอร์ลัน',t,b,c-.12,'#5a1428',185);LB('ดูดพลังชีวิต',t,c+.2,d-.12,PUR,145);LB('มาทั้งบ้าน!',t,at(7,'ทั้งบ้าน')-.05,99,RDD,155)},
// 8 the first time
t=>{const b=at(8,'ต่อย'),c=at(8,'เขาเลย'),d=at(8,'มอร์ลัน');
 SHO(t,[[0,u=>{cityN(t,{px:40});roofT(1500);light(NT,()=>{SPD(290,1640,1.6,t,{p:'guard',hands:['fist','fist']});MLN(790,1640,1.75,t,{p:'stand',m:'evil',flip:1})})}],
 [b-.12,u=>{cityN(t,{px:80});roofT(1500);const h=Math.abs(Math.sin(t*5.5));light(NT,()=>{MLN(740,1640,1.75,t,{p:'proud',m:'smirk',flip:1});SPD(330,1640,1.55,t,{p:'punch',hands:['fist','fist'],q:{h:[[-60,-330],[120+90*h,-420]]}})});if(h>.85)at0(600,960,h,()=>{const p=[];for(let i=0;i<14;i++){const A=i*.4488,r=i%2?50:110;p.push([Math.cos(A)*r,Math.sin(A)*r])}poly(p,'#fff3b0')})}],
 [c-.12,u=>{const f=at(8,'แล้วปล่อย');labT(t);if(t<f)light(LBT,()=>{radS(850,720,1);SPD(480,1640,1.9,t,{p:'guard',m:'anger',hands:['fist','fist'],hold:(i,x,y,a,t,fr)=>{if(i==1&&fr)at0(x,y,1.2,()=>{cel('M-16 -90 H16 V-10 H-16 Z','#dfe8f4',{l:6});rr(-11,-60,22,46,3,'#ffe03a');path('M0 -10 V44',null,IK,5)},.6)}})});else{glow(700,1100,400,'255,240,90',.5);light(LBT,()=>{SPD(790,1650,1.6,t,{p:'hurt',flip:1,hands:['open','open'],m:'anger'});MLN(300,1650,1.75,t,{p:'reach',m:'evil',hands:['relax','claw']})});SUCK(760,1140,520,960,t,'255,240,80')}}],
 [d-.12,u=>{const k=cl((t-at(8,'สลาย')+.3)/1.7);sky(['#2a2a04','#8a8a1a','#fff08a']);rays(540,1000,t,'255,255,200',.18);light(WRM,()=>dstM(540,1650,t,k,()=>MLN(540+Math.sin(t*38)*6,1650,2.0,t,{p:'shout',m:'shock',hands:['claw','claw']})))}]]);
 LB('ไม่สะเทือน!',t,at(8,'ไม่สะเทือน')-.05,c-.12,NVY,150);LB('ฉีดรังสี',t,at(8,'ฉีด')-.05,at(8,'แล้วปล่อย')-.05,'#8a6a10',165);LB('กลายเป็นฝุ่น!',t,at(8,'สลาย')-.05,99,ORA,140)},
// 9 they vanish one by one
t=>{const b=at(9,'โลกแล้ว'),c=at(9,'คนที่'),d=at(9,'มารวม');
 SHO(t,[[0,u=>{sky(['#0a0418','#3a0a2a','#8a1a3a']);light(RDL,()=>{for(const[F,X,s]of[[VRN,190,1.5],[DMS,850,1.4],[SLS,560,1.65]])F(X,1640,s,t,{m:'evil',...(F==DMS?{flip:1}:{})});})}],
 [b-.12,u=>{webW(t,['#0a0418','#2a0a3a','#6a1a4a']);const Q=[[IND,280,680],[NOR,800,680],[MLS,280,1180],[SPD,800,1180]];Q.forEach(([F,X,Y],i)=>{const k=cl((u-.4-i*.5)/.5);hexP(X,Y,210,t+i,()=>{g.fillStyle=k>.5?'#140410':['#8a4a1a','#3a3a44','#3a1a4a','#2a3a8a'][i];g.fillRect(-300+X,-300+Y,600,600);light(NT,()=>al(1-k,()=>CLQ(F,X,Y,1.35,t,{m:'shock',p:'guard'})));if(k>0){al(k,()=>{path(`M${X-80} ${Y-80} L${X+80} ${Y+80} M${X+80} ${Y-80} L${X-80} ${Y+80}`,null,'#ff3048',26)})}},k>.5?'150,40,60':'255,190,230')})}],
 [c-.12,u=>{webW(t);const k=es(u/2.6);for(const[i,F,X,Y]of[[0,GWN,230,720],[1,MLS,850,800],[2,HAM,300,1240]])hexP(X,Y,190,t+i,()=>{g.fillStyle=['#2a8a9a','#5a1a4a','#ff9ac8'][i];g.fillRect(X-220,Y-220,440,440)},['120,240,255','255,90,110','255,190,210'][i]);light(NT,()=>{GWN(mix(230,400,k),mix(900,1420,k),mix(.6,1.2,k),t,{p:'swing',noshadow:1});MLS(mix(850,740,k),mix(980,1440,k),mix(.6,1.2,k),t,{p:'swing',flip:1,noshadow:1});HAM(mix(300,540,k),mix(1400,1640,k),mix(.6,1.3,k),t,{p:'run',noshadow:1})})}],
 [d-.12,u=>{webW(t,['#0a1040','#2a2a90','#ff8a5a']);rays(540,1000,t,'255,230,180',.12);ARMY(t,1600,mix(.92,1.02,es(u/1.2)))}]]);
 LB('หายไปทีละคน',t,at(9,'หายไป')-.05,c-.12,RDD,145);LB('รวมทัพ!',t,at(9,'มารวม')-.05,99,NVY,190)},
// 10 who leads
t=>{const b=at(10,'แล้วใคร'),c=at(10,'ปีเตอร์'),d=at(10,'ศัตรูเก่า');
 SHO(t,[[0,u=>{webW(t);light(NT,()=>{[[NOR,150,1.15],[GWN,410,1.25],[MLS,680,1.25],[IND,930,1.15]].forEach(([F,X,s],i)=>{F(X,1620,s,t+i,{p:i%2?'hips':'proud',hands:['fist','fist']});const k=since(u,.8+i*.15);k>0&&at0(X,1620-640*s,k,()=>{path('M-50 30 L-60 -30 L-24 0 L0 -46 L24 0 L60 -30 L50 30 Z','#ffd23a',IK,8)})})})}],
 [b-.12,u=>{webW(t);light(NT,()=>{HAM(540,1640,2.0,t,{p:'shout',hands:['point','point']});});for(const[X,Y,i]of[[250,720,0],[540,650,1],[830,720,2]])txt('?',X,Y+Math.sin(t*4+i)*20,230,['#ffdd57','#ff8ab0','#8ae0ff'][i],'center',IK,30)}],
 [c-.12,u=>{webW(t,['#0a1040','#3a1a5a','#d0304a']);const h=Math.sin(t*6)*8;light(NT,()=>{SPD(290+h,1650,1.75,t,{p:'talk',m:'anger',hands:['fist','point']});OTT(790-h,1650,1.75,t,{p:'talk',m:'anger',flip:1,hands:['fist','point']})});for(let i=0;i<3;i++)path(`M${540+Math.sin(t*20+i)*14} ${720+i*70} l-24 40 l34 6 l-26 44`,null,'#ffdd57',12)}],
 [d-.12,u=>{sky(['#0c0420','#3a0a3a','#a82a3a']);const k=es(cl((u-1)/1));light(RDL,()=>{al(.4,()=>CLQ(OTT,540,660,2.4,t,{m:'evil'}));halfsQ(540,1010,k,()=>CLQ(PET,540,1010,2.0,t,{m:'evil'}),()=>CLQ(OTT,540,1010,2.0,t,{m:'evil'}))})}]]);
 LB('ใครเป็นหัวหน้า?',t,at(10,'จะเป็น')-.05,c-.12,PUR,130);LB('อ็อตโต',t,at(10,'อ็อตโต')-.05,d-.12,RDD,185);LB('เคยขโมยร่าง!',t,at(10,'ขโมย')-.05,99,'#5a1428',145)},
// 11 the prophecy
t=>{const b=at(11,'นอกจาก'),c=at(11,'เพราะมี');
 SHO(t,[[0,u=>{hallL(t);light(RDL,()=>{SLS(540,1600,1.8,t,{m:''});});}],
 [b-.12,u=>{sky(['#14040c','#4a0a20','#a8203a']);const f=at(11,'พวกเขา');light(RDL,()=>CLQ(MLN,540,900,2.5,t,{m:t<f?'evil':'fear',sweat:t>f}))}],
 [c-.12,u=>{hallL(t);veil1(.3);const k=since(u,.2);at0(540,1010,k,()=>{glow(0,0,560,'255,210,120',.5);cel('M-360 -330 H360 V330 H-360 Z','#e8d4a0',{l:11,sx:20});for(const q of[-1,1])cel(`M-400 ${q*330-34} H400 V${q*330+34} H-400 Z`,'#8a5a34',{l:10});for(let i=0;i<3;i++){const z=since(t,at(11,'แมงมุมสาม')+i*.25);at0((i-1)*220,-60,z,()=>{circ(0,0,96,IK);circ(0,0,86,['#f4f0f6','#b81626','#8ac8f0'][i]);spdE(0,0,1.6,IK)})}for(let i=0;i<3;i++)path(`M-290 ${120+i*52} H${290-i*80}`,null,'#a88a5a',11);const x=cl((t-at(11,'จุดจบ')+.05)/.4);if(x>0)al(x,()=>{path('M-70 150 L70 290 M70 150 L-70 290',null,'#d0202c',30)})},Math.sin(t*1.2)*.02)}]]);
 LB('หิว...และกลัว',t,at(11,'ยังกลัว')-.05,c-.12,RDD,150);LB('คำทำนาย',t,at(11,'คำทำนาย')-.05,at(11,'จะเป็น')-.1,'#8a5a20',165);LB('จุดจบของตระกูล',t,at(11,'จุดจบ')-.05,99,'#5a1428',135)},
// 12 the three
t=>{const b=at(12,'คนที่สองคือ'),c=at(12,'ส่วนคน');
 SHO(t,[[0,u=>{cityN(t,{sky:['#0a1a3a','#2a5a8a','#c8d8f0'],px:u*60});roofT(1500);light(STL,()=>SLK(540,1640,1.95,t,{p:'hips',m:'smirk'}));al(cl(u-1),()=>at0(870,740,1,()=>{path('M0 -500 V-30',null,'#fff',4);spdE(0,0,1.9,'#1a1a2a')}))}],
 [b-.12,u=>{sky(['#14040c','#5a0a1a','#d8402a']);light(RDL,()=>{const f=at(12,'ร่างโคลน'),k=eoo((t-f)/.6);al(.75*k,()=>PET(mix(540,250,k),1600,1.5,t,{m:''}));KNE(mix(540,700,k),1650,1.95,t,{p:'proud',hands:['fist','fist'],m:'anger'});if(k>0)at0(440,1000,k,()=>path('M-50 0 H50 M22 -26 L52 0 L22 26',null,'#ffdd57',16))})}],
 [c-.12,u=>{hallL(t);const f=at(12,'และถูก');light(RDL,()=>{if(t>f-.1){VRN(540,1650,1.95,t,{p:'plead',m:'evil',front:()=>babyB(6,-300,.62,t,{m:'sad',tear:1})})}else{glow(540,1080,360,'160,220,255',.7);babyB(540,1090,2.1,t,{m:'joy'})}})}]]);
 LB('ซิลค์',t,at(12,'ซิลค์')-.05,b-.12,NVY,200);LB('เคน',t,at(12,'เคน')-.05,c-.12,RDD,210);LB('ทารก',t,at(12,'ทารก')-.05,at(12,'และถูก')-.1,SEA,200);LB('ถูกจับไปแล้ว!',t,at(12,'ถูกจับ')-.05,99,RDD,140)},
