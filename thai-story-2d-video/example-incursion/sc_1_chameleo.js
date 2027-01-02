const S=[
// 1 three people one woman
t=>{const b=at(1,'สามคน'),c=at(1,'เพราะ'),n=at(1,'นายทหาร'),p=at(1,'นักการเมือง');
 SHO(t,[[0,u=>{const i=t<n?0:t<p?1:2;sky([['#3a8ad8','#9ad0f4','#fff0c8'],['#3a4a3a','#7a8a5a','#e8e0b0'],['#2a3a6a','#6a7ab0','#e8d8e0']][i]);rays(540,950,t*2,'255,255,255',.25);light(DY,()=>[STUQ,OFCQ,POLQ][i](540,1720,1.95,t,{p:['hips','proud','talk'][i],m:['smile','','smile'][i]}))}],
 [b-.12,u=>{sky(['#14101f','#2a2444','#6a5a8a']);light(MYL,()=>{STUQ(190,1690,1.45,t,{m:'smile'});OFCQ(545,1690,1.45,t,{p:'proud'});POLQ(890,1690,1.45,t,{p:'hips',m:'smile'})})}],
 [c-.12,u=>{sky(['#14103a','#3a2a8a','#d84a5a']);rays(540,950,t*2,'200,210,255',.25);const k=(u-.3)/1.3;light(MYL,()=>morphQ(t,k,540,1700,()=>POLQ(540,1720,1.9,t,{p:'hips',m:'smirk'}),()=>MSTQ(540,1720,1.9,t,{p:'hips',m:'smirk'})))}]]);
 LB('คนเดียวกัน!',t,at(1,'คือผู้หญิง')-.05,99,RDD,175)},
// 2 title
t=>{const b=at(2,'ที่แปลง'),c=at(2,'แต่ไม่เคย'),d=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#14103a','#3a2a8a','#ff8a7a']);rays(540,950,t*1.5,'210,220,255',.3);light(MYL,()=>MSTQ(540,mix(2300,1740,eoo(u/.5)),2,t,{p:'hips',m:'smirk'}))}],
 [b-.12,u=>{sky(['#1c1440','#3a3a8a','#8a8ad8']);for(let i=0;i<6;i++){const a=i*1.047+t*.6;mskP(540+Math.cos(a)*380,960+Math.sin(a)*440,.85,t,i,Math.sin(t+i)*.15)}light(MYL,()=>CLQ(MSTQ,540,1060,1.7,t,{m:'smile'}))}],
 [c-.12,u=>{sky(['#14103a','#2a2a5a','#5a5a8a']);light(MYL,()=>CLQ(MSTQ,540,1000,2.2,t,{m:'sad'}));}],
 [d-.12,u=>crdQ(t,u,[[60,540,460,540,-.03,['#3a5a8a','#a8c0e0'],()=>CLQ(DSTQ,290,830,1.35,t,{})],[560,570,460,510,.03,['#5a1c2a','#d86a5a'],()=>CLQ(NCRQ,790,830,1.35,t,{m:'smile'})],[90,1110,920,310,0,['#2a6a3a','#a8d88a'],()=>CLQ(ROGQ,540,1270,1.3,t,{m:'smirk'})]])]]);
 LB('มิสทีค',t,at(2,'มิสทีค')-.05,b-.12,NVY,210);LB('ใครก็ได้',t,at(2,'แปลงเป็น')-.05,c-.12,PUR,190);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 over a hundred years
t=>{const b=at(3,'เธออยู่'),c=at(3,'เปลี่ยนชื่อ'),d=at(3,'จนนับ');
 const ER=[['#8a6a44','#e8d0a0','#fff0d0'],['#4a5a6a','#a8b0b8','#e8e4d8'],['#3a8ad8','#9ad0f4','#fff0c8']];
 SHO(t,[[0,u=>{sky(['#14101f','#2a2444','#6a5a8a']);light(MYL,()=>CLQ(MSTQ,540,1000,2.1,t,{m:''}));txt('?',850,720,200,'#fff','center',IK,32)}],
 [b-.12,u=>{const i=Math.floor(u/.8)%3;sky(ER[i]);at0(540,980,1,()=>{cel('M-340 -460 H340 V460 H-340 Z',['#8a5a34','#3a3a44','#f4f4f8'][i],{l:13});g.save();g.beginPath();g.rect(-290,-410,580,820);g.clip();sky(ER[i]);light(DY,()=>CLQ(MSTQ,0,40,1.7,t,{m:'smirk'}));g.restore();path('M-290 -410 H290 V410 H-290 Z',null,IK,8)});txt(['1900','1950','2000'][i],540,1600,130,'#fff','center',IK,24)}],
 [c-.12,u=>{const q=t>at(3,'เปลี่ยนชีวิต')?2:t>at(3,'เปลี่ยนบ้าน')?1:0;if(q==0){sky(['#3a2a8a','#8a6ad8','#ffd0c0']);for(let i=0;i<5;i++){const k=since(u,i*.12);at0(540+(i-2)*26,1000+(i-2)*120,k,()=>{cel('M-270 -80 H270 V80 H-270 Z','#fff',{l:10,rim:0});cel('M-250 -60 H-130 V60 H-250 Z','#c8d0e0',{l:6,rim:0});path(`M-100 -24 H${100+rnd(i)*120} M-100 24 H${60+rnd(i+4)*100}`,null,'#5a5a7a',15)},(i-2)*.06)}}else if(q==1){lonR(t);light(NT,()=>DETQ(540,1690,1.7,t,{p:'walk'}))}else{sky(['#14103a','#3a2a8a','#ff8a7a']);light(MYL,()=>morphQ(t,(t-at(3,'เปลี่ยนชีวิต'))/.7,540,1700,()=>DETQ(540,1700,1.8,t,{}),()=>STUQ(540,1700,1.8,t,{m:'smile'})))}}],
 [d-.12,u=>{sky(['#1c1440','#3a3a8a','#8a8ad8']);for(let i=0;i<24;i++){const k=since(u,i*.03);mskP(130+(i%5)*205,560+((i/5)|0)*240,.7*k+.01,t,i,Math.sin(i)*.2)}}]]);
 LB('100 กว่าปี',t,at(3,'นานกว่า')-.05,c-.12,ORA,180)},
// 4 Destiny
t=>{const b=at(4,'ที่นั่น'),c=at(4,'ที่มอง'),d=at(4,'และเห็น');
 SHO(t,[[0,u=>{lonR(t);light(NT,()=>DETQ(540,1690,1.85,t,{p:'proud',m:'smirk'}))}],
 [b-.12,u=>{parlQ(t);light(WRM,()=>DSTY(540,1690,1.8,t,{p:'stand',m:'smile'}))}],
 [c-.12,u=>{sky(['#14103a','#4a3aa0','#a8a0ff']);light(MYL,()=>CLQ(DSTY,540,1140,1.9,t,{m:''}));for(let i=0;i<5;i++){const a=-2.5+i*.47;at0(540+Math.cos(a)*400,1060+Math.sin(a)*420,.9+.06*Math.sin(t*3+i),()=>{circ(0,0,92,IK);circ(0,0,82,['#ffd08a','#8ad0ff','#ff9ab0','#a8f0b0','#d8b0ff'][i]);[()=>at0(0,40,.6,()=>babN(0,0,1,t)),()=>txt('!',0,40,110,IK,'center'),()=>heartQ(0,0,.8),()=>circ(0,0,34,'#fff8c0'),()=>txt('?',0,40,110,IK,'center')][i]()})}}],
 [d-.12,u=>{parlQ(t);light(WRM,()=>{DSTY(290,1690,1.65,t,{p:'reach',m:'smile'});al(.35,()=>DETQ(790,1690,1.65,t,{flip:1}));al(.75,()=>MSTQ(790,1690,1.65,t,{p:'stand',m:'shock',flip:1,noshadow:1}))})}]]);
 LB('นักสืบ',t,at(4,'นักสืบ')-.05,b-.12,NVY,200);LB('เดสทินี',t,at(4,'เดสทินี')-.05,c-.12,PUR,205);LB('เห็นตัวจริง',t,at(4,'ตัวจริง')-.05,99,RDD,180)},
// 5 together
t=>{const b=at(5,'คนที่ไม่'),c=at(5,'ไว้ใจผู้หญิง');
 SHO(t,[[0,u=>{parlQ(t);light(WRM,()=>{MSTQ(300,1690,1.7,t,{p:'stand',m:'smile'});DSTY(770,1690,1.65,t,{p:'stand',m:'smile',flip:1})});heartQ(540,840,1.3+.14*Math.sin(t*5))}],
 [b-.12,u=>{sky(['#14101f','#2a2444','#5a4a7a']);light(MYL,()=>CLQ(MSTQ,540,1000,2.2,t,{m:'anger'}))}],
 [c-.12,u=>{sky(['#3a2a5a','#c86a7a','#ffe0c0']);glow(540,950,600,'255,230,200',.6);light(WRM,()=>{CLQ(MSTQ,290,1040,1.75,t,{m:'smile',shut:u>.8&&u<1.5});CLQ(DSTY,800,1040,1.75,t,{m:'smile',flip:1,shut:1})});heartQ(545,660,1+.12*Math.sin(t*5))}]]);
 LB('รักกัน',t,at(5,'รักกัน')-.05,b-.12,RDD,210);LB('ไว้ใจแค่คนเดียว',t,at(5,'ไว้ใจผู้หญิง')-.05,99,ORA,145)},
