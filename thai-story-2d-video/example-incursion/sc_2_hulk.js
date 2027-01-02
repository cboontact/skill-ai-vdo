// 7 Ross and Betty
t=>{const b=at(7,'คนที่ไล่'),c=at(7,'พ่อของ');
 SHO(t,[[0,u=>{desD(t,{sky:['#8a4a3a','#e88a4a','#ffd08a']});for(let i=0;i<3;i++){const X=200+i*340+Math.sin(t*2+i)*30,Y=620+(i%2)*120;at0(X,Y,.9,()=>{path(`M-130 -60 H130`,null,IK,9);cel('M-80 -30 Q-60 -60 20 -56 Q80 -50 90 0 Q60 40 -20 36 L-160 0 L-160 -20 Z','#5a6a3a',{l:8,sx:10});cel('M30 -44 Q74 -36 80 0 H34 Z','#8ae0f0',{l:6,rim:0})})}light(WRM,()=>HLK(540,1650,1.55,t,{p:'run',m:'anger',flip:1}))}],
 [b-.12,u=>{warD(t,{});light(WRM,()=>GRS(540,1650,1.95,t,{p:'shout',m:'anger',hands:['fist','point']}))}],
 [c-.12,u=>{sky(['#ff9ab0','#ffd0c0','#fff0d8']);const f=at(7,'ผู้หญิง');for(let i=0;i<9;i++){const v=(t*.16+i/9)%1;heartQ(rnd(i+2)*1000+40,1700-v*1500,.35+rnd(i)*.3,`rgba(255,110,140,${.7*Math.sin(v*3.14)})`)}light(DY,()=>{if(t<f){GRS(300,1650,1.55,t,{p:'hips',m:'anger'});BTY(760,1650,1.65,t,{p:'hips',m:'sad',flip:1})}else{BNR(300,1650,1.7,t,{p:'reach',m:'smile',hands:['relax','open']});BTY(740,1650,1.65,t,{p:'reach',m:'smile',flip:1,hands:['relax','open']})}})}]]);
 LB('นายพลรอสส์',t,at(7,'นายพล')-.05,c-.12,'#4a5a30',155);LB('เบ็ตตี้',t,at(7,'เบ็ตตี้')-.05,99,RDD,180)},
// 8 the council
t=>{const b=at(8,'พวกเขาเห็น'),c=at(8,'เลยหลอก'),d=at(8,'หวังส่ง');
 SHO(t,[[0,u=>{secR(t);light(LBT,()=>{DSR(360,1500,1.35,t,{p:'proud'});RDR(720,1500,1.35,t,{p:'proud',flip:1});IRQ(150,1620,1.4,t,{p:'talk'});BBL(930,1620,1.4,t,{p:'proud',flip:1})});tblR(t)}],
 [b-.12,u=>{secR(t);const f=at(8,'ไม่มีฮัลค์');light(LBT,()=>{IRQ(180,1640,1.5,t,{p:'talk',hands:['relax','open']});RDR(900,1640,1.5,t,{p:'plead',m:'sad',flip:1})});tblR(t,()=>{at0(540,1060,1+.03*Math.sin(t*3),()=>{glow(0,0,260,'90,220,255',.5);circ(0,0,180,'#1a5a9a');for(const[a,b,r]of[[-50,-60,70],[60,30,76],[-80,70,40]])ell(a,b,r,r*.7,'#5ac8a0');g.beginPath();g.arc(0,0,180,0,7);g.strokeStyle='#8af0ff';g.lineWidth=7;g.stroke()});if(t>f-.1)at0(540,1060,since(t,f-.1),()=>{CLQ(HLK,0,0,.8,t,{m:'anger'});path('M-130 -130 L130 130 M130 -130 L-130 130',null,'#ff3048',24)})})}],
 [c-.12,u=>{labT(t);const k=es(u/1.6);light(LBT,()=>{shipQ(770,1290,1.9,t,0,0);HLK(mix(200,420,k),1660,1.35,t,{p:k<1?'walk':'stand',m:'',hands:['relax','relax']});});}],
 [d-.12,u=>{sky(['#7ad0e8','#c8f0e0','#fff8d0']);circ(820,480,80,'#fff');path('M-60 1200 Q300 1000 620 1160 T1140 1090 V2000 H-60 Z','#7ad08a');path('M-60 1400 Q540 1300 1140 1420 V2000 H-60 Z','#5ab86a');for(let i=0;i<8;i++){const X=i*150+30,Y=1420+(i%3)*90;path(`M${X} ${Y} v-60`,null,'#2a7a4a',8);for(let k=0;k<5;k++)circ(X+Math.cos(k*1.257)*20,Y-76+Math.sin(k*1.257)*20,13,['#ff8ab0','#ffd05a','#b08aff'][i%3]);circ(X,Y-76,10,'#fff')}const k=es(u/2.4);light(DY,()=>shipQ(mix(1000,400,k),mix(260,900,k),.75,t,-.35,1))}]]);
 LB('แอบประชุม',t,at(8,'แอบ')-.05,b-.12,PUR,165);LB('ถ้าไม่มีฮัลค์...',t,at(8,'ไม่มีฮัลค์')-.05,c-.12,NVY,150);LB('หลอกขึ้นยาน!',t,at(8,'หลอก')-.05,d-.12,RDD,145);LB('ดาวสงบ',t,at(8,'ดาวสงบ')-.05,99,SEA,180)},
// 9 Sakaar
t=>{const b=at(9,'ไปตก'),c=at(9,'เขาหมด'),d=at(9,'แล้วถูก');
 SHO(t,[[0,u=>{wormR(t);light(NT,()=>shipQ(540+Math.sin(t*9)*40,900,.95,t,t*2.2,0,()=>CLQ(HLK,0,-95,.34,t,{m:'shock'})))}],
 [b-.12,u=>{const k=cl(u/.7),k2=k*k;desD(t,{sky:['#5a1a2a','#d8502a','#ffb04a']});if(k<1){light(WRM,()=>shipQ(mix(1000,560,k2),mix(100,1360,k2),1,t,-2.5,1))}else{boom(540,1300,1.2,u-.7);light(WRM,()=>{at0(540,1450,1.1,()=>shipQ(0,0,1,t,2.2,0));});for(let i=0;i<7;i++){const v=(t*.3+i/7)%1;circ(560+Math.sin(i*2)*80*v,1300-v*800,50+v*110,`rgba(60,40,50,${.4*(1-v)})`)}}}],
 [c-.12,u=>{warD(t,{sky:['#5a1a2a','#d8502a','#ffb04a']});light(WRM,()=>{HKA(540,1640,1.55,t,{p:'knees',m:'tired',hands:['fist','fist'],tilt:.12});RKG(880,1560,1.3,t,{p:'proud',m:'evil',flip:1})});const f=at(9,'โดนจับ');if(t>f-.1){const z=since(t,f-.1);for(const q of[-1,1])for(let i=0;i<9;i++)at0(540+q*(110+i*62*z),1420+i*18,1,()=>{g.beginPath();g.ellipse(0,0,34,19,q*.3+(i%2)*1.2,0,7);g.strokeStyle=IK;g.lineWidth=20;g.stroke();g.strokeStyle='#c8ccd8';g.lineWidth=11;g.stroke()})}}],
 [d-.12,u=>{arenA(t,{wild:1});light(WRM,()=>HKA(540,mix(1540,1640,es(u/1)),mix(1.1,1.6,es(u/1)),t,{p:u<1?'walk':'loom',m:'anger'}))}]]);
 LB('หลุดเข้ารูหนอน!',t,at(9,'หลุด')-.05,b-.12,PUR,130);LB('ดาวซาคาร์',t,at(9,'ซาคาร์')-.05,c-.12,ORA,165);LB('สู้จนตาย!',t,at(9,'สู้จน')-.05,99,RDD,170)},
// 10 friends
t=>{const b=at(10,'เพื่อน'),c=at(10,'มีค'),d=at(10,'พวกเขาสาบาน');
 SHO(t,[[0,u=>{arenA(t);light(WRM,()=>HKA(540,1640,1.6,t,{p:'stand',m:'',hands:['relax','relax'],look:1}))}],
 [b-.12,u=>{arenA(t);light(WRM,()=>{t<at(10,'คอร์ก')?(HKA(270,1660,1.3,t,{p:'reach',m:'smile',hands:['relax','open']}),KRG(820,1660,1.3,t,{p:'reach',m:'smile',flip:1,hands:['relax','open']})):KRG(540,1660,1.75,t,{p:'proud',m:'smile'})})}],
 [c-.12,u=>{arenA(t,{sky:['#4a2a6a','#c86a9a','#ffd08a']});light(WRM,()=>MIK(540,1650,1.95,t,{p:'shout',hands:['open','open']}))}],
 [d-.12,u=>{sky(['#0a0a24','#3a1a3a','#8a3a2a']);for(let i=0;i<50;i++)circ(rnd(i)*1080,rnd(i+30)*1000,2+rnd(i)*2,'rgba(255,255,255,.7)');g.fillStyle='#4a2a24';g.fillRect(-60,1400,1200,700);light(WRM,()=>{KRG(190,1600,1.2,t,{p:'proud',m:''});MIK(880,1600,1.35,t,{p:'proud'});HKA(540,1610,1.4,t,{p:'proud',m:'smile'})});glow(540,1640,420,'255,150,60',.7);for(let i=0;i<3;i++){const f=Math.sin(t*9+i*2)*22;path(`M${470+i*24} 1730 Q${440+i*40+f} 1600 ${540+f*.6} ${1480+i*50} Q${640-i*40+f} 1600 ${610-i*24} 1730 Z`,['#ff6a2a','#ffb03a','#fff0a0'][i])}}]]);
 LB('เพื่อน!',t,b,at(10,'คอร์ก')-.12,SEA,210);LB('คอร์ก',t,at(10,'คอร์ก')-.05,c-.12,ORA,200);LB('มีค',t,c,d-.12,PUR,220);LB('พี่น้องร่วมสาบาน',t,at(10,'สาบาน')-.05,99,RDD,130)},
// 11 king
t=>{const b=at(11,'ฮัลค์ล้ม'),c=at(11,'ฝูงชน'),d=at(11,'แต่เพราะ');
 SHO(t,[[0,u=>{sakC(t,{sky:['#5a1a2a','#d8502a','#ffb04a']});light(WRM,()=>{KRG(220,1600,1.25,t,{p:'shout',m:'anger',yell:1});MIK(870,1600,1.35,t,{p:'shout',hands:['fist','fist']});HKA(540,1690,1.45,t,{p:'run',m:'anger',yell:1})})}],
 [b-.12,u=>{const f=at(11,'ล้ม'),k=eoo((t-f)/.6);arenA(t,{wild:1});light(WRM,()=>{HKA(300,1650,1.45,t,{p:'punch',m:'anger',yell:1});at0(mix(720,700,k),mix(1650,1700,k),1,()=>RKG(0,-YOF,mix(1.5,1.35,k),t,{noshadow:1,p:'shout',m:'shock',flip:1,hands:['open','open']}),k*.42)});if(k>0&&k<.9)at0(620,1000,1-k*.5,()=>{const p=[];for(let i=0;i<16;i++){const A=i*.3927,r=i%2?90:210;p.push([Math.cos(A)*r,Math.sin(A)*r])}poly(p,'#fff3b0')})}],
 [c-.12,u=>{arenA(t,{wild:1,sky:['#3a7ac8','#ffc88a','#fff0c0']});light(DY,()=>HKA(540,1640,1.55,t,{p:'proud',m:''}));for(let i=0;i<40;i++){const v=(t*.35+rnd(i))%1;at0(rnd(i+3)*1100,-40+v*1900,1,()=>{g.fillStyle=['#ffd23a','#ff6a8a','#6ae0c0','#fff'][i%4];g.fillRect(-9,-5,18,10)},t*3+i)}}],
 [d-.12,u=>{sakC(t);rays(540,900,t,'255,240,180',.2);light(WRM,()=>HKA(540,1650,1.75,t,{crown:1,p:'proud',m:'smirk'}))}]]);
 LB('ลุกขึ้นสู้!',t,at(11,'ลุกขึ้น')-.05,b-.12,RDD,170);LB('ล้มทรราช!',t,at(11,'ล้ม')-.05,c-.12,ORA,165);LB('ราชาฮัลค์!',t,at(11,'เขาคือ')-.05,99,GRN,165)},
// 12 Caiera
t=>{const b=at(12,'เธอรัก'),c=at(12,'และเธอ'),d=at(12,'ครั้งแรก');
 SHO(t,[[0,u=>{sakC(t);const f=at(12,'นักรบ');light(WRM,()=>{t<f?(HKA(300,1650,1.5,t,{crown:1,p:'reach',m:'smile',hands:['relax','open']}),CAI(790,1650,1.65,t,{p:'reach',m:'smile',flip:1,hands:['relax','open']})):CAI(540,1650,1.95,t,{p:'proud',m:'smirk',hands:['fist','fist']})})}],
 [b-.12,u=>{sky(['#7a2a6a','#ff8a8a','#ffe0b0']);for(let i=0;i<9;i++){const v=(t*.16+i/9)%1;heartQ(rnd(i+2)*1000+40,1700-v*1500,.35+rnd(i)*.3,`rgba(255,110,140,${.7*Math.sin(v*3.14)})`)}light(WRM,()=>{CLQ(HKA,300,860,1.5,t,{crown:1,m:'smile'});CLQ(CAI,790,960,1.75,t,{m:'smile',flip:1})})}],
 [c-.12,u=>{sakC(t);const p=.5+.5*Math.sin(t*4);light(WRM,()=>CAI(540,1650,1.95,t,{p:'plead',m:'smile',front:()=>{glow(0,-190,90+p*30,'255,240,150',.8);at0(0,-190,1,()=>heartQ(0,0,.5+p*.08,'#ff6a8a'))}}))}],
 [d-.12,u=>{sakC(t,{sky:['#2a3a8a','#e88aa0','#ffe0a0']});light(WRM,()=>{HKA(420,1640,1.6,t,{crown:1,p:'stand',m:'smile',shut:1,hands:['relax','relax']});CAI(790,1650,1.5,t,{p:'stand',m:'smile',flip:1})})}]]);
 LB('ไคเอร่า',t,at(12,'ไคเอร่า')-.05,b-.12,SEA,180);LB('กำลังจะมีลูก',t,at(12,'กำลังจะ')-.05,d-.12,MAG,145);LB('ไม่อยากโกรธใคร',t,at(12,'ไม่อยาก')-.05,99,NVY,135)},
