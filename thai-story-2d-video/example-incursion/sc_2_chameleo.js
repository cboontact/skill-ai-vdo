// 6 the blue baby
t=>{const b=at(6,'เด็กชาย'),c=at(6,'ชาวบ้าน'),d=at(6,'ถือคบไฟ');
 SHO(t,[[0,u=>{parlQ(t);light(WRM,()=>{MSTQ(340,1690,1.7,t,{p:'plead',m:'joy'});DSTY(790,1690,1.6,t,{p:'reach',m:'smile',flip:1})});babN(390,1270,.75,t,.3)}],
 [b-.12,u=>{sky(['#3a2a8a','#8a7ad8','#ffe0d0']);glow(540,1000,460,'255,250,230',.6);babN(540,960,2.3,t,Math.sin(t*2)*.05)}],
 [c-.12,u=>{villQ(t);light(RDL,()=>{TRCQ(190,1690,1.45,t,1,{p:'hurt',m:'shock',hold:0,yell:0});TRCQ(545,1690,1.5,t,0,{p:'stand',m:'shock',hold:0,yell:0});TRCQ(900,1690,1.45,t,2,{p:'stand',m:'anger',hold:0,yell:0,flip:1})})}],
 [d-.12,u=>{villQ(t);light(RDL,()=>{for(let i=0;i<5;i++)TRCQ([130,400,660,930,540][i],[1600,1620,1600,1620,1750][i],i==4?1.5:1.25,t+i*.3,i)})}]]);
 LB('มีลูกด้วยกัน',t,at(6,'มีลูก')-.05,b-.12,ORA,165);LB('มีหาง!',t,at(6,'มีหาง')-.05,c-.12,NVY,200);LB('ไล่ล่า!',t,at(6,'ออกไล่')-.05,99,RDD,205)},
// 7 lost
t=>{const b=at(7,'แล้วกลับ'),c=at(7,'แต่พอ'),d=at(7,'เด็กคนนั้น');
 SHO(t,[[0,u=>{forQ(t);light(NT,()=>MSTQ(360,1690,1.65,t,{p:'crouch',m:'sad'}));cel('M560 1560 Q720 1440 880 1560 L860 1660 H580 Z','#4a6a3a',{l:9});babN(720,1450,.9,t,.1)}],
 [b-.12,u=>{villQ(t);light(RDL,()=>{MSTQ(300,1690,1.6,t,{p:'run',m:'anger'});DSTY(800,1690,1.55,t,{p:'hurt',m:'fear',flip:1})});torch(960,1300,1.2,t);spdL(t,'255,220,180',7)}],
 [c-.12,u=>{forQ(t);const f=at(7,'เด็กก็');cel('M560 1560 Q720 1440 880 1560 L860 1660 H580 Z','#4a6a3a',{l:9});light(NT,()=>MSTQ(340,1690,1.7,t,{p:t>f?'knees':'walk',m:t>f?'shock':'',yell:t>f&&t<f+1}))}],
 [d-.12,u=>{sky(['#14103a','#4a2a5a','#d84a5a']);const k=since(u,.5);for(let i=0;i<16;i++){const a=i*.393,r=140+(u*340)%420;circ(540+Math.cos(a)*r,1050+Math.sin(a)*r,50*(1-((u*340)%420)/420)+4,'rgba(110,70,180,.55)')}if(k>0)light(MYL,()=>at0(540,1690,k,()=>NCRQ(0,-YOF,1.85,t,{p:'hips',m:'joy',noshadow:1})))}]]);
 LB('หายไปแล้ว!',t,at(7,'หายไป')-.05,d-.12,RDD,175);LB('ไนท์ครอว์เลอร์',t,at(7,'ไนท์ครอว์เลอร์')-.05,99,NVY,160)},
// 8 memory wiped
t=>{const b=at(8,'ทั้งคู่'),c=at(8,'ลบความ'),d=at(8,'หลายสิบ');
 SHO(t,[[0,u=>{sky(['#14101f','#2a2444','#5a5a7a']);light(NT,()=>{CLQ(MSTQ,290,1040,1.75,t,{m:'sad',tear:1});CLQ(DSTY,800,1040,1.75,t,{m:'sad',tear:1,flip:1})});for(let i=0;i<20;i++){const v=(t*1.5+rnd(i))%1;path(`M${rnd(i+2)*1080} ${v*1900} l-8 50`,null,'rgba(200,215,250,.4)',5)}}],
 [b-.12,u=>{manorR(t);light(DY,()=>PRXQ(540,1690,1.85,t,{p:'stand',m:'sad'}))}],
 [c-.12,u=>{sky(['#14103a','#3a3a9a','#a8a0ff']);light(MYL,()=>CLQ(MSTQ,540,1060,1.9,t,{shut:1}));const k=cl(u/1.6);for(let i=0;i<4;i++){const a=-2.4+i*.55;al(1-k,()=>at0(540+Math.cos(a)*380,960+Math.sin(a)*330-k*160,1,()=>{circ(0,0,92,IK);circ(0,0,80,'#ffe0c0');i%2?heartQ(0,0,.9):babN(0,10,.6,t)}))}for(let r=0;r<3;r++){g.strokeStyle=`rgba(200,210,255,${.7-((t*.8+r/3)%1)*.7})`;g.lineWidth=10;g.beginPath();g.arc(540,900,60+((t*.8+r/3)%1)*460,0,7);g.stroke()}}],
 [d-.12,u=>{cityN(t);roofT(1500);light(NT,()=>{MSTQ(290,1690,1.65,t,{p:'guard',m:'anger'});NCRQ(770,1690,1.6,t,{p:'stand',m:'sad',flip:1})});const k=since(t,at(8,'เคยรัก'));k>0&&at0(540,800,k,()=>{heartQ(0,0,1.3);path('M10 -60 L-14 -20 L14 10 L-6 60',null,IK,9)})}]]);
 LB('ลบความทรงจำ',t,at(8,'ลบความ')-.05,d-.12,PUR,165);LB('จำลูกไม่ได้',t,at(8,'โดยจำ')-.05,99,RDD,180)},
// 9 Rogue
t=>{const b=at(9,'แตะใคร'),c=at(9,'เธอกับ'),d=at(9,'ชื่อของ');
 SHO(t,[[0,u=>{forQ(t);light(NT,()=>ROGQ(540,1690,1.75,t,{plain:1,p:'sad',m:'sad'}))}],
 [b-.12,u=>{sky(['#14201f','#2a5a4a','#a8e08a']);light(MYL,()=>{ROGQ(300,1690,1.65,t,{plain:1,p:'reach',m:'shock'});TRCQ(800,1700,1.5,t,0,{p:'hurt',m:'shock',hold:0,yell:0,flip:1})});glow(560,1120,190,'160,255,140',.8);for(let i=0;i<12;i++){const v=(t*1.1+i/12)%1;circ(mix(770,330,v),1100+Math.sin(v*9+i)*50,13*(1-v*.5),'#d8ffb0')}}],
 [c-.12,u=>{parlQ(t);light(WRM,()=>{DSTY(190,1690,1.5,t,{m:'smile'});MSTQ(890,1690,1.5,t,{p:'reach',m:'smile',flip:1});ROGQ(540,1700,1.45,t,{plain:1,m:'smile'})});heartQ(540,860,1+.1*Math.sin(t*5))}],
 [d-.12,u=>{sky(['#1c3a2a','#3a9a5a','#ffe89a']);rays(540,950,t*2,'255,255,220',.35);light(DY,()=>ROGQ(540,1720,1.95,t,{p:'hips',m:'smirk'}))}]]);
 LB('ดูดพลัง!',t,at(9,'ก็ดูด')-.05,c-.12,GRN,195);LB('โร้ก',t,at(9,'โร้ก')-.05,99,SEA,220)},
// 10 her way
t=>{const b=at(10,'เธอเลือก'),c=at(10,'ตั้งกลุ่ม'),d=at(10,'ปลอมตัว'),e=at(10,'วางแผน');
 SHO(t,[[0,u=>{cityN(t,{sky:['#2a1a2a','#8a3a3a','#ffb07a'],mx:-300});light(RDL,()=>{for(let i=0;i<3;i++)TRCQ([190,540,890][i],1690,1.4,t+i*.4,i,{hold:0})});for(const[X,i]of[[190,0],[540,1],[890,2]])at0(X,780+i%2*60,1,()=>{cel('M-120 -70 H120 V70 H-120 Z','#fff',{l:9,rim:0});path('M-70 -40 L70 40 M70 -40 L-70 40',null,'#e8303a',20);path('M0 70 V260',null,IK,12)},Math.sin(t*2+i)*.06)}],
 [b-.12,u=>{sky(['#14103a','#5a1c4a','#ff5a4a']);light(MYL,()=>CLQ(MSTQ,540,1000,2.3,t,{m:'anger'}))}],
 [c-.12,u=>{sky(['#14101f','#3a1c3a','#a83a4a']);light(RDL,()=>{DSTQ(190,1660,1.45,t,{p:'proud'});ROGQ(890,1660,1.45,t,{p:'proud',m:'anger',flip:1});MSTQ(540,1710,1.65,t,{p:'hips',m:'smirk'})})}],
 [d-.12,u=>{hallQ(t);light(DY,()=>morphQ(t,(u-.1)/.8,540,1700,()=>MSTQ(540,1700,1.7,t,{p:'walk'}),()=>OFCQ(540,1700,1.7,t,{p:'walk',m:'smirk'})))}],
 [e-.12,u=>{sky(['#14101f','#2a2444','#5a3a4a']);glow(540,900,480,'255,210,140',.4);at0(540,1040,1,()=>{cel('M-380 -330 H380 V330 H-380 Z','#b08a5a',{l:13});phoQ(-200,-60,.72,-.08,['#3a4a7a','#a8b0d0'],()=>POLQ(0,300-YOF,.75,t,{}));cel('M10 -250 H330 V-40 H10 Z','#fff',{l:7,rim:0});path('M40 -200 H300 M40 -150 H240 M40 -100 H280',null,'#8a8a9a',12);cel('M10 20 H330 V250 H10 Z','#c8e0f0',{l:7,rim:0});path('M40 60 H140 V200 H290',null,'#e8303a',10);path('M-130 -20 L40 -140 M-130 -20 L40 130',null,'#e8303a',7);for(const[X,Y]of[[-200,-200],[40,-140],[40,130]])circ(X,Y,15,IK),circ(X,Y,10,'#e8303a')})}]]);
 LB('ตั้งกลุ่ม',t,c,d-.12,PUR,195);LB('ปลอมตัว',t,d,e-.12,SEA,195);LB('วางแผนสังหาร',t,e,99,RDD,165)},
