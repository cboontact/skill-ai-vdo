// 11 Hannibal King
t=>{const b=at(11,'นักสืบ'),c=at(11,'เป็นครั้งแรก'),d=at(11,'แวมไพร์ไม่ได้');
 SHO(t,[[0,u=>{alleyR(t,{rain:1});light(NT,()=>HNKG(540,1690,1.85,t,{p:'stand',m:'smirk'}))}],
 [b-.12,u=>{offR(t,{w1:'#2a2434',w2:'#4a3a4a',sky:['#14142a','#2a2a4a','#4a3a5a']});light(CHL,()=>HNKG(330,1690,1.7,t,{p:'reach',m:'sad'}));at0(790,1290,1,()=>{cel('M-60 -140 H60 L50 120 H-50 Z','rgba(220,235,250,.8)',{l:9,rim:0});cel('M-54 -60 H54 L48 112 H-48 Z','#c8202c',{l:0,sx:0,rim:0})});const k=since(t,at(11,'ไม่ยอม'));if(k>0)at0(790,1290,k,()=>{path('M-120 -120 L120 120 M120 -120 L-120 120',null,IK,46);path('M-120 -120 L120 120 M120 -120 L-120 120',null,'#ff4a4a',28)})}],
 [c-.12,u=>{sky(['#1c0810','#4a1a2a','#a85a4a']);light(BLQ,()=>CLQ(BLDE,540,960,2.3,t,{m:''}));txt('...',540,620,170,'#fff','center',IK,28)}],
 [d-.12,u=>{lonR(t,{sky:['#3a2a5a','#a85a6a','#ffc88a']});light(WRM,()=>{BLDE(300,1690,1.65,t,{p:'reach',m:'smile'});HNKG(790,1690,1.65,t,{p:'reach',m:'smile',flip:1})})}]]);
 LB('ฮันนิบาล คิง',t,at(11,'ฮันนิบาล')-.05,b-.12,PUR,165);LB('ไม่กัดใคร',t,at(11,'ไม่ยอม')-.05,c-.12,SEA,190);LB('ไม่ได้เลวทุกตัว',t,d,99,ORA,150)},
// 12 the old debt
t=>{const b=at(12,'จนตาม'),c=at(12,'คนที่'),d=at(12,'แล้วเบลด');
 SHO(t,[[0,u=>{crypR(t);light(BLQ,()=>{BLDE(330,1690,1.65,t,{p:'walk',m:'anger'});HNKG(760,1690,1.6,t,{p:'walk',m:'anger'})})}],
 [b-.12,u=>{crypR(t);light(BLQ,()=>FRSQ(540,1740,2,t,{p:'proud',m:'evil'}))}],
 [c-.12,u=>{sky(['#14060e','#4a0e1e','#b82a3a']);light(BLQ,()=>{CLQ(FRSQ,790,1000,1.75,t,{m:'shock',flip:1});CLQ(BLDE,290,1000,1.75,t,{m:'anger'})});path('M560 -60 L500 2000',null,'#fff',16)}],
 [d-.12,u=>{crypR(t);const k=cl((u-.3)/.2);if(u<1.6)light(BLQ,()=>{FRSQ(780,1690,1.6,t,{p:'hurt',m:'shock',flip:1});BLDE(300,1700,1.65,t,{p:'swing',m:'anger',nosw:1,hold:(i,X,Y)=>i==1&&swdB(X,Y,.7,.9)});if(k>0&&u<.9)path(`M${mix(200,1000,k)} ${mix(700,1400,k)} L200 700`,null,'#fff',26)});else{glow(540,900,600,'255,210,150',.5);light(WRM,()=>BLDE(540,1700,1.85,t,{p:'proud',m:'',shut:1,nog:1}));for(let i=0;i<20;i++){const v=(u*.5+rnd(i))%1;circ(rnd(i+2)*1080,1600-v*1100,6+rnd(i)*8,`rgba(255,180,90,${1-v})`)}}}]]);
 LB('เจอตัวแล้ว',t,at(12,'ฟรอสต์')-.05,c-.12,RDD,185);LB('ปิดบัญชี!',t,at(12,'ปิดบัญชี')-.05,99,ORA,190)},
// 13 Morbius
t=>{const b=at(13,'มาจากรอย'),c=at(13,'แวมไพร์ที่'),d=at(13,'เลือดสอง');
 SHO(t,[[0,u=>{sky(['#14060c','#7a1420','#ff7a4a']);light(BLQ,()=>CLQ(BLDE,540,980,2.2,t,{m:''}));txt('?',850,760,200,'#fff','center',IK,32)}],
 [b-.12,u=>{cityN(t);roofT(1500);light(NT,()=>{MRBU(720,1680,1.7,t,{p:'reach',m:'anger',hands:['claw','claw'],flip:1});BLDE(310,1700,1.6,t,{p:'hurt',m:'shock'})});if(u>.6)boom(450,1080,180,(u-.6)/.8)}],
 [c-.12,u=>{labT(t);light(CHL,()=>MRBU(540,1690,1.85,t,{p:'proud',m:'anger',hands:['claw','claw']}));for(let i=0;i<8;i++){const v=(t*.5+i/8)%1;circ(120+rnd(i)*840,1700-v*1200,12+rnd(i)*12,'rgba(150,255,190,.5)')}}],
 [d-.12,u=>{sky(['#1c0610','#5a0e1e','#d83a3a']);const k=es(cl(u/1.3));for(const q of[-1,1])for(let i=0;i<9;i++){const v=(t*.6+i/9)%1;ell(540+q*(1-k*.9)*360*(1-v)+Math.sin(v*9+i)*30,560+v*1000,24,18,q<0?'#ff4a5a':'#8a5aff')}glow(540,1050,420*k,'255,130,220',.7);circ(540,1050,170*k+6,IK);circ(540,1050,170*k,'#d83a8a');ell(490,990,50*k,30*k,'rgba(255,255,255,.5)')}]]);
 LB('มอร์เบียส',t,at(13,'มอร์เบียส')-.05,c-.12,PUR,190);LB('ไม่เคยมีมาก่อน',t,at(13,'ไม่เคยมี')-.05,99,RDD,155)},
// 14 Daywalker
t=>{const b=at(14,'หายเร็ว'),c=at(14,'แต่เดิน'),d=at(14,'พวกมัน');
 SHO(t,[[0,u=>{crypR(t);const k=eoo(cl(u/.5));light(BLQ,()=>{BLDE(340,1690,1.7,t,{p:'punch',m:'anger'});VMPA(mix(760,990,k),1600-k*200,1.4,t,2,{p:'hurt',m:'shock',flip:1,noshadow:1})});boom(660,1080,220,(u%.9)/.9)}],
 [b-.12,u=>{sky(['#1c0810','#5a1a2a','#d86a5a']);light(BLQ,()=>CLQ(BLDE,540,980,2.3,t,{m:'smirk'}));const k=1-cl((u-.3)/.9);if(k>0)al(k,()=>{for(let i=0;i<3;i++)path(`M${620+i*26} 960 l-22 74`,null,'#c8142a',9)});else for(let i=0;i<4;i++){const v=(u*.8+i/4)%1;txt('+',640+Math.sin(i*3)*60,1000-v*260,90,'#8affa8','center',IK,16)}}],
 [c-.12,u=>{sunR(t);light(SUQ,()=>BLDE(540,1690,1.85,t,{p:'walk',m:'smirk'}))}],
 [d-.12,u=>{const f=at(14,'เดย์วอล์กเกอร์');alleyR(t,{sky:['#e8b06a','#ffe0a0','#fff4d0']});g.fillStyle='rgba(20,8,30,.6)';g.fillRect(-60,-60,1200,2100);light(BLQ,()=>{for(let i=0;i<4;i++)VMPA([140,420,690,950][i],1690+(i%2)*40,1.35,t+i,i,{p:'hurt',m:'fear'})});if(t>f){sky(['#4a9ae0','#a8daf8','#fff0c0']);rays(540,900,t*2,'255,255,220',.5);light(SUQ,()=>BLDE(540,1740,2,t,{p:'hips',m:'smirk'}))}}]]);
 LB('แรงเท่าแวมไพร์',t,.15,b-.12,RDD,155);LB('หายเร็ว',t,b,c-.12,SEA,195);LB('เดย์วอล์กเกอร์',t,at(14,'เดย์วอล์กเกอร์')-.05,99,ORA,160)},
// 15 the thirst
t=>{const b=at(15,'มันอยู่'),c=at(15,'เขาแค่');
 SHO(t,[[0,u=>{sky(['#14040a','#5a0814','#c81c2a']);light(BLQ,()=>CLQ(BLDE,540,980,2.3,t,{m:'anger',nog:1}));const b2=.5+.5*Math.sin(t*6);glow(540,980,640,'255,20,40',.25*b2);for(let i=0;i<6;i++){const v=(t*.35+rnd(i))%1;ell(60+i*195,-40+v*1100,18,26,'#e01c30')}}],
 [b-.12,u=>{bedR(t);light(NT,()=>BLDE(330,1690,1.6,t,{p:'sad',m:'tired',nog:1,nosw:1}));al(.55,()=>{cel(`M640 1690 Q600 1100 760 820 Q820 740 880 820 Q1040 1100 1000 1690 Z`,'#3a0814',{l:10});for(const q of[-1,1])path(`M${820+q*16} 960 L${820+q*64} 926 L${820+q*56} 974 Z`,'#ff3a4a',IK,5);path('M770 1030 L790 1060 L810 1030 L830 1060 L850 1030 L870 1060',null,'#ff3a4a',8)})}],
 [c-.12,u=>{lonR(t,{sky:['#141c34','#4a3a5a','#d88a6a']});roofT(1500);light(NT,()=>BLDE(540,1690,1.85,t,{p:'proud',m:'',shut:u<2}))}]]);
 LB('ความหิวเลือด',t,at(15,'ความหิว')-.05,b-.12,RDD,165);LB('เลือกไม่ฟังมัน',t,at(15,'ที่จะไม่')-.05,99,SEA,160)},
// 16 chooses the light
t=>{const b=at(16,'แต่เขา'),c=at(16,'ของแสง');
 SHO(t,[[0,u=>{sky(['#14141f','#3a2034','#8a4a4a']);light(NT,()=>{al(.45,()=>{MUMQ(200,1600,1.5,t,{m:'sad'});FRSQ(890,1600,1.5,t,{m:'evil',flip:1})});BLDC(540,1610,1.8,t,{m:'sad'})})}],
 [b-.12,u=>{const X=540;sky(['#14060e','#2a0c1c','#5a1428']);poly([[X,-60],[1140,-60],[1140,2000],[X,2000]],'#8ad0f4');glow(1000,560,520,'255,250,200',.9);light(BLQ,()=>{VMPA(120,1720,1.2,t,0);VMPA(300,1640,1.1,t,3)});light(SUQ,()=>BLDE(mix(470,740,es(cl(u/2))),1690,1.7,t,{p:'walk',m:''}))}],
 [c-.12,u=>{sunR(t);rays(840,420,t*2,'255,255,220',.35);light(SUQ,()=>BLDE(540,1740,1.95,t,{p:'proud',m:'smile',nog:u>.9}))}]]);
 LB('เลือกไม่ได้',t,at(16,'เลือกไม่ได้')-.05,b-.12,NVY,180);LB('ฝั่งของแสง',t,c,99,ORA,185)},
