// 6 squirrels beat Doom
t=>{const b=at(6,'โดรีน'),c=at(6,'กระรอกหลาย'),d=at(6,'แทะ'),e=at(6,'จอมวายร้าย');
 SHO(t,[[0,u=>{labR(t);light(MYLG,()=>{IRQ(300,1700,1.5,t,{p:'knees'});DMQ(780,1690,1.65,t,{p:'hips',flip:1})})}],
 [b-.12,u=>{sky(['#ff8a3a','#ffc04a','#fff4b0']);rays(540,950,t*3,'255,255,240',.4);light(SQL,()=>CLQ(SQG1,500,1020,2.1,t,{m:'anger',yell:1}));for(let r=0;r<3;r++){const v=(t*1.2+r/3)%1;g.strokeStyle=`rgba(255,255,255,${1-v})`;g.lineWidth=16;g.beginPath();g.arc(540,1080,160+v*460,0,7);g.stroke()}}],
 [c-.12,u=>{labR(t);light(MYLG,()=>DMQ(800,1690,1.6,t,{p:'stand',flip:1}));sqrS(t,46,1430,{h:480,v:.7})}],
 [d-.12,u=>{labR(t);light(MYLG,()=>DMQ(540,1690,1.9,t,{p:'hurt'}));for(let i=0;i<15;i++){const a=i*.42;sqr(540+Math.cos(a*3)*(90+i*9)+Math.sin(t*20+i)*5,800+i*58,.62,t+i,{flip:i%2,c:['#a8622a','#8a8a94','#c8803a'][i%3]})}for(let i=0;i<10;i++){const v=(t*1.3+rnd(i))%1;at0(540+(rnd(i+2)-.5)*700*v,1100+v*v*700,1,()=>poly([[-16,-10],[14,-18],[20,14],[-8,18]],'#a8b0c4',IK,4),v*8+i)}}],
 [e-.12,u=>{wodR(t);light(DY,()=>DMQ(mix(520,860,cl(u/2)),1650,1.45,t,{p:'run'}));sqrS(t,26,1600,{h:330,v:.6})}]]);
 LB('กองทัพกระรอก',t,at(6,'กระรอกหลาย')-.05,d-.12,ORA,155);LB('แทะพังหมด!',t,at(6,'แทะ')-.05,e-.12,RDD,170);LB('หนีกระรอก!',t,at(6,'ต้องหนี')-.05,99,GRN,175)},
// 7 the little team
t=>{const b=at(7,'เข้าทีม'),c=at(7,'กับกระรอก');
 SHO(t,[[0,u=>{streetD(t);light(SQL,()=>SQG1(mix(250,520,cl(u/2)),1690,1.7,t,{p:'walk',m:'joy'}));const X=mix(250,520,cl(u/2));sqr(X-190,1690,1.1,t,{run:1})}],
 [b-.12,u=>{sky(['#3a8ae8','#8ad0ff','#fff0c0']);light(DY,()=>{GLA0(170,1680,1.4,t,{p:'proud',m:'smile'});GLA1(560,1660,1.35,t,{p:'hips',m:'joy'});GLA2(920,1690,1.4,t,{p:'hips',m:'smile'})});light(SQL,()=>SQG1(370,1760,1.25,t,{p:'shout',m:'joy'}));const k=since(t,at(7,'ที่ไม่ค่อย'));k>0&&txt('ใครอะ?',800,760,110*k,'#fff','center',IK,26)}],
 [c-.12,u=>{sky(['#ffb04a','#ffe08a','#fff8d8']);glow(540,1000,560,'255,255,230',.6);sqr(570,1560,4.2,t,{nut:1})}]]);
 LB('ทีมฮีโร่เล็ก ๆ',t,at(7,'เข้าทีม')-.05,c-.12,SEA,160);LB('มังกี้โจ',t,at(7,'มังกี้โจ')-.05,99,ORA,205)},
// 8 goodbye
t=>{const b=at(8,'วันนั้น'),c=at(8,'แล้วตัวร้าย');
 SHO(t,[[0,u=>{sky(['#3a4a7a','#8a8ab0','#e8d0d0']);g.fillStyle='#5a7a5a';g.fillRect(-60,1440,1200,700);for(let i=0;i<24;i++){const v=(t*.9+rnd(i))%1;path(`M${rnd(i+2)*1080} ${v*1900} l-8 46`,null,'rgba(220,230,255,.5)',5)}at0(400,1560,1,()=>{cel('M-110 60 V-90 Q-110 -190 0 -190 Q110 -190 110 -90 V60 Z','#a8a8b4',{l:11,sx:14});nutQ(0,-90,.62)});light(CHL,()=>SQG1(740,1700,1.6,t,{p:'sad',m:'sad',tear:1}))}],
 [b-.12,u=>{sky(['#1c2444','#4a4a74','#a898b0']);light(NT,()=>CLQ(SQG1,540,1000,2.3,t,{m:'sad',tear:1,shut:u<1}))}],
 [c-.12,u=>{sky(['#14060c','#7a1c14','#ff8a2a']);glow(540,1000,620,'255,120,40',.5);light(RDL,()=>CLQ(SQG1,520,1020,2.15,t,{m:'anger'}));for(let i=0;i<11;i++){const X=-20+i*112;circ(X,1560+(i%2)*70,64,'#1c0c10');for(const q of[-1,1])circ(X+q*20,1552+(i%2)*70,9,'#ff5a3a')}}]]);
 LB('จากไป',t,at(8,'ก็จากไป')-.05,b-.12,NVY,210);LB('ไม่ยิ้ม',t,at(8,'ไม่ยิ้ม')-.05,c-.12,PUR,205);LB('น่ากลัวมาก!',t,at(8,'น่ากลัว')-.05,99,RDD,175)},
// 9 Tippy-Toe
t=>{const b=at(9,'กระรอกตัว'),c=at(9,'แล้วทั้งคู่');
 SHO(t,[[0,u=>{wodR(t,{sky:['#5a6ab0','#d89aa0','#ffe0b0']});light(WRM,()=>SQG1(420,1690,1.7,t,{p:'crouch',m:'smile'}));sqr(790,1690,1.4,t,{bow:1,flip:1})}],
 [b-.12,u=>{sky(['#ff9ac0','#ffc8d8','#fff4e8']);glow(540,1000,560,'255,255,240',.6);sqr(570,1560,4.2,t,{bow:1});for(let i=0;i<5;i++)heartQ(160+i*190,720+Math.sin(t*3+i)*40,.5)}],
 [c-.12,u=>{mooR(t);light(RDL,()=>TNS(660,1640,1.7,t,{p:'loom',m:'anger'}));light(SQL,()=>SQGQ(210,1740,1.05,t,{p:'hips',m:'smile'}));sqr(390,1740,.7,t,{bow:1})}]]);
 LB('ทิปปี้โท',t,at(9,'ทิปปี้โท')-.05,c-.12,RDD,205);LB('ธานอส!!',t,at(9,'ธานอส')-.05,99,PUR,210)},
// 10 the fight nobody saw
t=>{const b=at(10,'ไม่มีใคร'),c=at(10,'ภาพตัด'),d=at(10,'ส่วนเธอ');
 const LIE=()=>light(RDL,()=>at0(150,1560,1,()=>TNS(0,-YOF,1.35,t,{p:'stand',m:'shock',shut:1,noshadow:1}),1.45));
 SHO(t,[[0,u=>{mooR(t);for(let i=0;i<7;i++){circ(540+Math.cos(i*.9+t)*190,1180+Math.sin(i*.9+t)*130,150,IK)}for(let i=0;i<7;i++){circ(540+Math.cos(i*.9+t)*190,1180+Math.sin(i*.9+t)*130,140,'#f4ecdc')}for(let i=0;i<7;i++){const a=i*.9+t*3;at0(540+Math.cos(a)*300,1180+Math.sin(a)*220,1,()=>{const p=[];for(let k=0;k<10;k++){const r=k%2?24:58;p.push([Math.cos(k*.628)*r,Math.sin(k*.628)*r])}poly(p,['#ffd83a','#ff6a4a','#fff'][i%3],IK,8)},a)}}],
 [b-.12,u=>{g.fillStyle='#14141c';g.fillRect(-60,-60,1200,2100);at0(540,960,1,()=>{cel('M-400 -240 H400 V240 H-400 Z','#fff',{l:12,rim:0});txt('ตัดภาพแป๊บนะ',0,-20,112,IK,'center');sqr(-10,200,1.1,t,{bow:1})},-.03)}],
 [c-.12,u=>{mooR(t);LIE();for(let i=0;i<4;i++){const a=t*3+i*1.57;at0(800+Math.cos(a)*130,1300+Math.sin(a)*36,1,()=>{const p=[];for(let k=0;k<10;k++){const r=k%2?11:26;p.push([Math.cos(k*.628)*r,Math.sin(k*.628)*r])}poly(p,'#ffd83a',IK,5)})}}],
 [d-.12,u=>{mooR(t);light(SQL,()=>SQGQ(500,1560,1.75,t,{p:'hips',m:'joy'}));at0(0,140,1,LIE);sqr(900,1500,1.1,t,{bow:1,flip:1})}]]);
 LB('ไม่มีใครเห็น',t,at(10,'ไม่มีใคร')-.05,c-.12,NVY,165);LB('ธานอสแพ้!',t,at(10,'ก็นอน')-.05,d-.12,RDD,185);LB('แฉ่ง',t,at(10,'ยืนยิ้ม')-.05,99,ORA,215)},
