const S=[
// 1 father and son
t=>{const b=at(1,'แต่พอ'),c=at(1,'คือฆ่า');
 SHO(t,[[0,u=>{labT(t);light(CHL,()=>{HPM(330,1660,1.8,t,{p:'reach',m:'smile'});al(.96,()=>ULT(780,1660,1.7,t,{p:'stand',shut:1,flip:1}))});for(let i=0;i<5;i++){const v=(t*2+i*.3)%1;circ(600+rnd(i+Math.floor(t*6))*80,1180+rnd(i+3)*60,6+v*8,`rgba(255,220,120,${1-v})`)}}],
 [b-.12,u=>{sky(['#14080c','#4a1a14','#e8702a']);light(ULR,()=>CLQ(ULT,540,950,2.6+u*.06,t,{shut:u<.55}));if(u>.5&&u<.8)flash(1-(u-.5)/.3,'255,160,80')}],
 [c-.12,u=>{facU(t);light(RDL,()=>{ULT(700,1720,2.1,t,{p:'swing',m:'anger',flip:1,yell:1});HPM(230,1720,1.7,t,{p:'hurt',m:'shock'})})}]]);
 LB('ฆ่าพ่อตัวเอง!',t,c,99,RDD,165)},
// 2 title
t=>{const b=at(2,'หุ่นยนต์'),c=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#1a0a1a','#6a2030','#ffb04a']);rays(540,950,t*1.5,'255,220,160',.28);light(ULR,()=>ULT(540,mix(2300,1780,eoo(u/.5)),2.1,t,{p:'hips',m:'evil'}))}],
 [b-.12,u=>{facU(t);light(ULR,()=>{for(let i=0;i<5;i++)ULT([90,960,290,770,540][i],[1480,1480,1580,1580,1720][i],[1.05,1.05,1.3,1.3,1.65][i],t+i*.4,{p:'walk',flip:i%2})})}],
 [c-.12,u=>crdQ(t,u,[[60,540,460,540,-.03,['#7a1a2a','#e8a06a'],()=>CLQ(ANTM,290,800,1.35,t,{m:'smirk'})],[560,570,460,510,.03,['#1a5a4a','#8ad0a0'],()=>CLQ(VISN,790,810,1.35,t,{m:''})],[90,1110,920,310,0,['#3a3a6a','#a8b0e0'],()=>CLQ(JOCA,540,1260,1.3,t,{m:'smile'})]])]]);
 LB('อัลตรอน',t,at(2,'อัลตรอน')-.05,b-.12,RDD,210);LB('ฆ่าไม่ตาย',t,at(2,'ก็ไม่ตาย')-.05,c-.12,ORA,180);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 Hank Pym
t=>{const b=at(3,'เป็นแอนท์'),c=at(3,'แต่ข้างใน');
 SHO(t,[[0,u=>{offR(t);light(DY,()=>HPM(540,1690,2,t,{p:'proud',m:'smile'}));['H₂O','ΔE','∞','Σ'].forEach((s,i)=>txt(s,[190,880,180,890][i],[760,740,1080,1060][i]+Math.sin(t*2+i)*16,[90,100,140,120][i],'#fff','center',IK,20))}],
 [b-.12,u=>{const f=at(3,'และร่วม');if(t<f){sky(['#3a7a3a','#8ac85a','#e8f0a0']);for(let i=0;i<9;i++)path(`M${i*140-40} 2000 Q${i*140-20+Math.sin(t+i)*30} 1100 ${i*140+60+Math.sin(t+i)*50} ${500+rnd(i)*300}`,null,'#2f6a2a',50);light(DY,()=>ANTM(540,1640,1.5,t,{p:'hips',m:'smirk'}));for(let i=0;i<2;i++)at0(200+i*700,1620,1,()=>{for(const q of[-1,0,1])path(`M${q*30} 0 l${q*30-20} 50 M${q*30} 0 l${q*30+30} 46`,null,IK,9);ell(-60,-14,54,38,IK);ell(0,-10,34,26,IK);ell(56,-16,40,34,IK);circ(68,-24,8,'#fff')})}else{sky(['#2a5ab0','#8ac0f0','#fff0d0']);rays(540,950,t,'255,255,255',.3);light(DY,()=>{HLK(860,1560,1.25,t,{m:'smirk'});CAMQ(230,1600,1.5,t,{p:'hips',m:'smile'});JANT(740,1700,1.3,t,{p:'hips',m:'smile'});ANTM(500,1700,1.5,t,{p:'proud',m:'smile'})})}}],
 [c-.12,u=>{sky(['#10182a','#26344a','#4a5a6a']);cel('M220 420 H860 V1240 H220 Z','#6a5a48',{l:12,sx:14});g.fillStyle='#8aa4b8';g.fillRect(260,460,560,740);g.save();g.beginPath();g.rect(260,460,560,740);g.clip();light(CHL,()=>CLQ(HPM,540,880,1.9,t,{m:'sad'}));g.fillStyle='rgba(20,30,50,.28)';g.fillRect(260,460,560,740);path('M560 460 L510 660 L600 780 L540 960 L620 1200',null,'rgba(255,255,255,.8)',6);g.restore();light(NT,()=>HPM(900,1900,1.5,t,{p:'sad',m:'sad',flip:1}))}]]);
 LB('แฮงค์ พิม',t,at(3,'แฮงค์')-.05,b-.12,SEA,185);LB('แอนท์แมน คนแรก',t,at(3,'แอนท์แมน')-.05,at(3,'และร่วม')-.1,RDD,145);LB('ไม่เคยดีพอ?',t,at(3,'ตัวเองดี')-.05,99,NVY,165)},
// 4 his own brain
t=>{const b=at(4,'เลยลอก'),c=at(4,'ทั้งความฉลาด');
 SHO(t,[[0,u=>{labT(t);at0(680,900,since(u,.05),()=>{cel('M-270 -330 H270 V330 H-270 Z','#1a4a8a',{l:12,sx:10});for(let i=-4;i<5;i++)path(`M${i*56} -320 V320 M-260 ${i*66} H260`,null,'rgba(255,255,255,.14)',3);path('M-60 -240 H60 V-130 H-60 Z M-110 -110 H110 L80 110 H-80 Z M-60 110 V270 M60 110 V270 M-110 -90 L-170 60 M110 -90 L170 60',null,'#fff',9);circ(0,0,26,'#8ae0ff')},.04);light(CHL,()=>HPM(230,1690,1.75,t,{p:'talk',m:'joy',hands:['open','relax']}))}],
 [b-.12,u=>{labT(t);wavU(330,800,790,800,t);light(CHL,()=>{HPM(270,1690,1.6,t,{p:'stand',m:'',shut:1});ULT(820,1690,1.55,t,{p:'stand',flip:1,shut:Math.sin(t*9)<.2})});for(const X of[280,815]){cel(`M${X-96} ${800} Q${X} 640 ${X+96} 800 L${X+80} 820 Q${X} 700 ${X-80} 820 Z`,'#c8a04a',{l:8});for(let i=0;i<3;i++)circ(X-50+i*50,742-(i==1)*18,11,Math.sin(t*8+i)>0?'#ff5a3a':'#ffe08a')}}],
 [c-.12,u=>{sky(['#1a0a14','#4a1a24','#c85a3a']);const A=[c,at(4,'ทั้งความโกรธ'),at(4,'ทั้งทุกอย่าง')];light(ULR,()=>al(1,()=>CLQ(ULT,540,930,2.3,t,{shut:t<A[2]})));['ฉลาด','โกรธ','???'].forEach((s,i)=>{const k=since(t,A[i]);if(k>0)at0([210,830,540][i],[790,790,1290][i]-(i==2?120:0)+Math.sin(t*3+i)*12,k,()=>{circ(0,0,118,IK);circ(0,0,108,['#2a7ac8','#d8382a','#4a2a6a'][i]);txt(s,0,26,i==2?100:76,'#fff','center')})})}]]);
 LB('ลอกคลื่นสมอง',t,at(4,'คลื่นสมอง')-.05,c-.12,PUR,155);LB('ที่ซ่อนไว้',t,at(4,'ซ่อนไว้')-.05,99,RDD,180)},
// 5 grows up
t=>{const b=at(5,'มันเรียก'),c=at(5,'แล้วก็ยิง');
 SHO(t,[[0,u=>{labT(t);const k=cl(u/3.4);light(CHL,()=>{const s=mix(.55,1.85,es(k));k<.55?UL1(600,1690,s*.95,t,{}):ULT(600,1690,s*.98,t,{p:'proud'});HPM(180,1780,1.2,t,{p:'guard',m:'shock',hands:['open','open']})});if(Math.abs(k-.55)<.06)flash(.4);for(let i=0;i<4;i++)path(`M900 ${1560-i*250} l-30 40 M900 ${1560-i*250} l30 40`,null,'#9affd0',12)}],
 [b-.12,u=>{labT(t);light(CHL,()=>{ULT(740,1680,1.95,t,{p:'reach',talk:1,flip:1});HPM(250,1700,1.6,t,{p:'stand',m:'fear'})});const k=since(u,.25);at0(560,640,k,()=>{rr(-190,-96,380,170,60,IK);rr(-180,-86,360,150,54,'#fff');txt('พ่อ',0,34,130,'#c8303a','center')})}],
 [c-.12,u=>{labT(t,{});light(RDL,()=>{ULT(800,1700,1.9,t,{p:'punch',yell:1,flip:1});HPM(mix(330,180,cl(u/.3)),1720,1.6,t,{p:'hurt',m:'shock'})});path(`M560 1040 L250 1130`,null,'rgba(255,90,40,.5)',70);path(`M560 1040 L250 1130`,null,'#ffe0a0',26);boom(240,1130,360,cl(u/.7))}]]);
 LB('ไม่กี่นาที',t,at(5,'ไม่กี่นาที')-.05,b-.12,ORA,180);LB('ยิงใส่!',t,at(5,'ยิงใส่')-.05,99,RDD,210)},
