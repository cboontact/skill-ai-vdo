// 11 Rogue as a weapon
t=>{const b=at(11,'ให้ไป'),c=at(11,'ผลคือ'),d=at(11,'ค้าง');
 SHO(t,[[0,u=>{sky(['#14101f','#3a1c3a','#a83a4a']);light(RDL,()=>{MSTQ(720,1690,1.75,t,{p:'shout',m:'anger',yell:1,flip:1});ROGQ(290,1700,1.5,t,{p:'sad',m:'fear'})})}],
 [b-.12,u=>{cityN(t);roofT(1500);light(NT,()=>{HERQ(780,1690,1.65,t,{p:'hurt',m:'shock',flip:1});ROGQ(310,1690,1.65,t,{p:'reach',m:'anger'})});glow(540,1100,230,'255,230,120',.9);for(let i=0;i<16;i++){const v=(t*1.3+i/16)%1;circ(mix(770,320,v),1080+Math.sin(v*8+i)*70,15*(1-v*.5),i%2?'#ffe06a':'#fff')}}],
 [c-.12,u=>{sky(['#1c1440','#5a3a8a','#ffb07a']);light(MYL,()=>CLQ(ROGQ,540,1040,2,t,{m:'fear'}));for(let i=0;i<5;i++){const v=(t*.4+i/5)%1,a=-2.7+i*.56;at0(mix(540+Math.cos(a)*520,540,v),mix(980+Math.sin(a)*520,900,v),1.05*(1-v*.75),()=>{circ(0,0,96,IK);circ(0,0,86,['#8ad0ff','#ffd08a','#ff9ab0'][i%3]);g.save();g.beginPath();g.arc(0,0,84,0,7);g.clip();CLQ(HERQ,0,-22,.6,t,{m:'smile'});g.restore()})}}],
 [d-.12,u=>{sky(['#14101f','#3a2a5a','#8a5a8a']);light(MYL,()=>halfsQ(540,950,1+.12*Math.sin(t*4),()=>CLQ(ROGQ,540,980,2.2,t,{m:'fear'}),()=>CLQ(HERQ,540,980,2.2,t,{m:'anger'})))}]]);
 LB('เป็นอาวุธ',t,at(11,'เป็นอาวุธ')-.05,b-.12,RDD,185);LB('ความทรงจำคนอื่น',t,at(11,'ความทรงจำ')-.05,99,PUR,140)},
// 12 let go
t=>{const b=at(12,'มิสทีค'),c=at(12,'แต่ลูก'),d=at(12,'เธอเลย');
 SHO(t,[[0,u=>{manorR(t);light(DY,()=>{ROGQ(300,1690,1.6,t,{p:'plead',m:'sad'});PRXQ(790,1690,1.6,t,{p:'reach',m:'smile',flip:1})})}],
 [b-.12,u=>{manorR(t);g.fillStyle='rgba(40,8,40,.35)';g.fillRect(-60,-60,1200,2100);light(RDL,()=>MSTQ(540,1710,1.9,t,{p:'run',m:'anger'}));spdL(t,'255,200,220',9)}],
 [c-.12,u=>{sky(['#1c3a2a','#4a8a5a','#ffe0b0']);light(WRM,()=>CLQ(ROGQ,540,980,2.3,t,{m:'sad',tear:1}))}],
 [d-.12,u=>{const f=at(12,'ปล่อย');manorR(t);light(WRM,()=>{ROGQ(t>f?mix(700,850,cl((t-f)/1.5)):700,1660,1.4,t,{p:t>f?'walk':'stand',m:'sad'});MSTQ(300,1700,1.7,t,{p:t>f?'sad':'reach',m:'sad',tear:t>f})})}]]);
 LB('"หนูเลือกเอง"',t,at(12,'หนูเลือก')-.05,d-.12,GRN,165);LB('ปล่อยไป',t,at(12,'ปล่อย')-.05,99,NVY,200)},
// 13 Destiny dies
t=>{const b=at(13,'เดสทินี'),c=at(13,'ผู้หญิง'),d=at(13,'เมื่อไม่');
 SHO(t,[[0,u=>{sky(['#1c0c1c','#6a2434','#ff8a4a']);for(let i=0;i<4;i++)boom(150+i*260,800+(i%2)*330,230,(t*.9+i*.27)%1);light(RDL,()=>{DSTQ(330,1690,1.6,t,{p:'guard'});MSTQ(760,1690,1.6,t,{p:'punch',m:'anger'})})}],
 [b-.12,u=>{sky(['#14101f','#3a3a6a','#a8a0c8']);glow(540,900,560,'230,225,255',.5);const k=cl((u-.5)/1.8);al(1-k*.9,()=>light(MYL,()=>DSTQ(540,1680-k*120,1.8,t,{nom:1,p:'proud',m:'smile',shut:1,noshadow:1})));for(let i=0;i<30;i++){const v=(u*.5+rnd(i))%1;circ(rnd(i+2)*1080,1700-v*1300,4+rnd(i)*7,`rgba(255,235,170,${(1-v)*.9})`)}}],
 [c-.12,u=>{const i=Math.floor(u/.35)%5;sky(['#14103a','#2a2a5a','#5a5a8a']);light(MYL,()=>{[STUQ,DETQ,OFCQ,POLQ,MSTQ][u<2.6?i:4](540,1710,1.85,t,{p:'sad',m:'sad'})});if((u/.35)%1<.3&&u<2.6)for(let k=0;k<7;k++){g.fillStyle='rgba(120,160,255,.55)';g.fillRect(200+rnd(k+Math.floor(t*14))*500,700+rnd(k*3+Math.floor(t*14))*900,220,18)}}],
 [d-.12,u=>{parlQ(t);g.fillStyle='rgba(10,10,40,.5)';g.fillRect(-60,-60,1200,2100);light(NT,()=>MSTQ(330,1700,1.6,t,{p:'knees',m:'sad',tear:1}));al(.3,()=>DSTY(790,1680,1.6,t,{m:'smile',flip:1,noshadow:1}))}]]);
 LB('จากไป',t,at(13,'ก็จากไป')-.05,c-.12,NVY,210);LB('ไม่มีเธอ',t,at(13,'เมื่อไม่')-.05,99,RDD,195)},
// 14 betrays all
t=>{const b=at(14,'อยู่กับฮีโร่'),c=at(14,'อยู่กับตัว'),d=at(14,'ไม่มีใคร');
 SHO(t,[[0,u=>{sky(['#14103a','#5a1c4a','#ff5a4a']);rays(540,950,t*2,'255,180,190',.2);light(MYL,()=>MSTQ(540,1710,1.9,t,{p:'proud',m:'evil'}))}],
 [b-.12,u=>{const f=at(14,'ก็หักหลัง');cityN(t,{sky:['#3a8ad8','#9ad0f4','#fff0c8'],mx:-300});roofT(1500);light(DY,()=>{PRXQ(200,1680,1.45,t,{p:t>f?'hurt':'hips',m:t>f?'shock':'smile'});ROGQ(890,1680,1.45,t,{p:t>f?'hurt':'hips',m:t>f?'shock':'smile',flip:1});MSTQ(540,1700,1.6,t,{p:t>f?'swing':'hips',m:t>f?'evil':'smile'})});if(t>f)boom(790,1080,190,(t-f)/.8)}],
 [c-.12,u=>{sky(['#14060c','#4a1420','#a83a3a']);light(RDL,()=>{BULS(200,1680,1.45,t,{p:u>1?'hurt':'hips',m:u>1?'shock':'evil'});APOQ(880,1680,1.35,t,{p:u>1?'hurt':'proud',m:u>1?'shock':'evil',flip:1});MSTQ(540,1700,1.6,t,{p:u>1?'punch':'hips',m:'evil'})});if(u>1)boom(330,1080,190,(u-1)/.8)}],
 [d-.12,u=>{sky(['#3a8ad8','#9ad0f4','#fff0c8']);g.fillStyle='#4a1420';g.fillRect(540,-60,620,2100);light(MYL,()=>CLQ(MSTQ,540,1000,2.2,t,{m:'smirk'}));txt('?',180,760,210,'#fff','center',IK,32);txt('?',900,760,210,'#fff','center',IK,32)}]]);
 LB('หักหลังทุกคน',t,at(14,'หักหลัง')-.05,b-.12,RDD,160);LB('อยู่ข้างไหน?',t,at(14,'เธออยู่')-.05,99,PUR,170)},
// 15 the truth to her son
t=>{const b=at(15,'เธอไปยืน'),c=at(15,'ว่าเขา'),d=at(15,'เป็นลูก');
 SHO(t,[[0,u=>{sky(['#14103a','#3a3a9a','#ffd0b0']);light(MYL,()=>CLQ(MSTQ,540,1060,1.95,t,{m:'shock',tear:u>1}));for(let i=0;i<5;i++){const v=(t*.4+i/5)%1,a=-2.7+i*.56;at0(mix(540+Math.cos(a)*560,540,v),mix(980+Math.sin(a)*560,900,v),1.05*(1-v*.75),()=>{circ(0,0,94,IK);circ(0,0,84,'#ffe0c0');i%2?heartQ(0,0,.9):babN(0,10,.62,t)})}}],
 [b-.12,u=>{churchI(t);light(WRM,()=>{MSTQ(300,1690,1.65,t,{p:'talk',m:'sad'});NCRQ(770,1690,1.6,t,{p:'stand',m:'shock',flip:1})})}],
 [c-.12,u=>{forQ(t);glow(620,1300,460,'255,210,160',.45);light(WRM,()=>MSTQ(500,1690,1.7,t,{p:'plead',m:'sad',shut:1}));babN(550,1250,.85,t,.3)}],
 [d-.12,u=>{sky(['#3a2a5a','#e08a7a','#fff0d0']);glow(540,950,640,'255,240,210',.6);light(WRM,()=>{NCRQ(700,1690,1.7,t,{p:'sad',m:'smile',tear:1,flip:1});MSTQ(360,1690,1.7,t,{p:'plead',m:'smile',shut:1,tear:1})});heartQ(540,780,1.3+.14*Math.sin(t*5))}]]);
 LB('จำได้แล้ว',t,at(15,'กลับมา')-.05,b-.12,PUR,185);LB('ไม่เคยถูกทิ้ง',t,at(15,'ไม่เคยถูก')-.05,d-.12,NVY,165);LB('ลูกที่ถูกรัก',t,at(15,'ลูกที่')-.05,99,RDD,175)},
// 16 the real face
t=>{const b=at(16,'แต่จะมี'),c=at(16,'หน้าจริง');
 SHO(t,[[0,u=>{sky(['#1c1440','#3a3a8a','#8a8ad8']);const i=Math.floor(u/.55)%4;for(let k=0;k<5;k++){const a=k*1.257+t*.8;mskP(540+Math.cos(a)*400,960+Math.sin(a)*440,.8,t,k+i,Math.sin(t+k)*.15)}light(MYL,()=>CLQ([STUQ,POLQ,OFCQ,DETQ][i],540,1060,1.6,t,{m:'smile'}))}],
 [b-.12,u=>{parlQ(t);light(WRM,()=>{al(.55,()=>DSTY(190,1680,1.5,t,{m:'smile',noshadow:1}));NCRQ(900,1680,1.45,t,{p:'stand',m:'smile',flip:1});MSTQ(540,1700,1.65,t,{p:'stand',m:''})})}],
 [c-.12,u=>{sky(['#3a2a8a','#c87ab0','#ffe8d0']);glow(540,900,640,'255,245,225',.6);light(WRM,()=>CLQ(MSTQ,540,1000,2.3,t,{m:'smile',shut:u>1&&u<1.5}))}]]);
 LB('มีหลายหน้าได้',t,at(16,'มีหลาย')-.05,b-.12,NVY,155);LB('หน้าจริง',t,c,99,ORA,200)},
