// 6 the pharaoh from the future
t=>{const b=at(6,'ก็ส่ง'),c=at(6,'ฟาโรห์คนนี้'),d=at(6,'เขารู้');
 SHO(t,[[0,u=>{desR(t,{c:'dusk'});light(SNDQQ,()=>RMTQ(540,1690,1.85,t,{p:'proud',m:'smirk'}))}],
 [b-.12,u=>{desR(t,{c:'dusk',wind:1});for(let i=0;i<14;i++){const X=((i*97+t*60)%1260)-90,Y=1330+(i%3)*110,s=.9+(i%3)*.2;at0(X,Y,s,()=>{cel('M-26 0 L-22 -110 H22 L26 0 Z','#4a2a24',{l:6});circ(0,-130,25,IK);circ(0,-130,19,'#c8a05a');path('M40 10 V-230',null,IK,11);path('M40 10 V-230',null,'#c8a05a',5);poly([[30,-226],[40,-264],[50,-226]],'#e8eef8',IK,4);cel('M-44 -90 Q-20 -110 4 -90 V-30 Q-20 -4 -44 -30 Z','#a8342a',{l:6})})}}],
 [c-.12,u=>{const k=es(cl((t-at(6,'มาจากอนาคต'))/.7));sky(['#08142a','#1c4a7a','#5ad0e0']);for(let i=0;i<10;i++)path(`M${i*120} -60 V2000 M-60 ${i*200} H1140`,null,'rgba(140,240,255,.18)',4);light(APL,()=>CLQ((X,Y,s2,t2,o)=>RMTQ(X,Y,s2,t2,{...o,fut:k>.5}),540,1000,2.2,t,{m:'smirk'}));if(k>.05&&k<.95)for(let i=0;i<9;i++){g.fillStyle='rgba(140,240,255,.7)';g.fillRect(rnd(i+Math.floor(t*15))*900,700+rnd(i*3+Math.floor(t*15))*700,260,16)}}],
 [d-.12,u=>{sky(['#0c0c24','#22387a','#8a6ab0']);const k=es(cl((t-at(6,'จะกลายเป็น')+.1)/.9));light(APL,()=>{al(k*.8,()=>APOQ(640,1640,1.9,t,{p:'loom',m:'evil',eye:1,noshadow:1}));APOC(330,1600,1.6,t,{m:'fear'})})}]]);
 LB('รามาทัต',t,at(6,'รามาทัต')-.05,b-.12,ORA,200);LB('มาจากอนาคต!',t,at(6,'มาจากอนาคต')-.05,d-.12,SEA,165)},
// 7 the hidden cave
t=>{const b=at(7,'ข้างใน'),c=at(7,'ที่เรียก');
 SHO(t,[[0,u=>{desR(t,{c:'night',nop:1});cel('M540 1500 Q560 1060 760 1020 Q1000 1040 1040 1500 Z','#0a0a18',{l:12});light(NT,()=>{BAAQ(260,1690,1.55,t,{p:'sad',m:'tired'});APOY(600,1690,1.5,t,{p:'walk',m:'sad'})})}],
 [b-.12,u=>{cavQ(t);light(APL,()=>APOY(300,1700,1.4,t,{p:'stand',m:'shock'}));at0(740,1150,1,()=>{glow(0,0,380,'120,240,255',.6);cel('M-170 330 L-130 -170 H130 L170 330 Z','#4a6a7a',{l:12,sx:16});for(const r of[150,104,58]){g.strokeStyle=IK;g.lineWidth=20;g.beginPath();g.arc(0,-40,r,t*(r%3?1:-1),t*(r%3?1:-1)+5);g.stroke();g.strokeStyle='#8af0ff';g.lineWidth=10;g.stroke()}circ(0,-40,30,'#fff')})}],
 [c-.12,u=>{spcE(t);celG(540,1300,1.45,t);light(APL,()=>APOY(540,1760,.5,t,{p:'stand',noshadow:1}))}]]);
 LB('ถ้ำลับ',t,at(7,'ถ้ำลับ')-.05,b-.12,NVY,200);LB('เซเลสเชียล',t,at(7,'เซเลสเชียล')-.05,99,RDD,180)},
// 8 love and horror
t=>{const b=at(8,'แล้วก็ดัน'),c=at(8,'แต่พอ'),d=at(8,'คืนนั้น');
 const HD=(x,y,s,t2,o)=>{APOY(x,y,s,t2,{...o,suit:{c:'#8a7a5a',pt:'#8a7a5a'}});};
 SHO(t,[[0,u=>{desR(t,{});light(SNDQQ,()=>{HD(mix(300,480,cl(u/3)),1690,1.7,t,{p:'walk',m:''})});at0(mix(300,480,cl(u/3))-30,1190,1,()=>{cel('M-130 -60 H130 V60 H-130 Z','#c8a878',{l:11,sx:12})});light(SNDQQ,()=>RMTQ(920,1560,1.1,t,{p:'proud',flip:1}))}],
 [b-.12,u=>{desR(t,{c:'dusk'});light(SNDQQ,()=>{HD(290,1690,1.65,t,{p:'plead',m:'smile'});NFRQ(780,1690,1.6,t,{p:'hips',m:'smile',flip:1})});heartQ(540,820,1.3+.15*Math.sin(t*6))}],
 [c-.12,u=>{const f=at(8,'เธอก็');desR(t,{c:'night'});light(NT,()=>{if(t<f)CLQ(APOY,540,980,2.2,t,{m:'sad'});else{APOY(250,1690,1.6,t,{p:'reach',m:'sad'});NFRQ(mix(620,900,cl((t-f)/1.6)),1690,1.6,t,{p:'run',m:'shock',yell:1})}})}],
 [d-.12,u=>{const f=at(8,'ก็ระเบิด');desR(t,{c:'night',nop:1});for(let i=0;i<5;i++)bltH(540,1100,540+Math.cos(i*1.257+t)*520,1000+Math.sin(i*1.257+t)*620,t+i,1,9,'#8ac8ff');glow(540,1100,500,'90,160,255',.6);light(APL,()=>APOY(540,1690,1.9,t,{p:'shout',m:'anger',yell:1,hands:['fist','fist']}));if(t>f)boom(540,1100,800,(t-f)/1)}]]);
 LB('ปลอมเป็นทาส',t,at(8,'ปลอม')-.05,b-.12,NVY,165);LB('ตกหลุมรัก',t,at(8,'ตกหลุม')-.05,c-.12,RDD,185);LB('ระเบิดออกมา!',t,at(8,'ก็ระเบิด')-.05,99,ORA,160)},
// 9 the kind child is gone
t=>{const b=at(9,'เขาเรียก'),c=at(9,'แล้วก็พบ');
 SHO(t,[[0,u=>{desR(t,{c:'dusk',nop:1,wind:1});const k=cl((u-.6)/1.6);light(SNDQQ,()=>al(1-k,()=>APOC(540,1600,1.9,t,{m:'sad',p:'sad'})));for(let i=0;i<50;i++){const v=cl(k*1.4-rnd(i)*.4);if(v>0&&v<1)circ(540+(rnd(i+1)-.5)*240+v*500,1550-rnd(i+3)*480-v*120,7*(1-v)+2,'#d8b878')}}],
 [b-.12,u=>{cavQ(t);glow(540,1100,520,'90,160,255',.5);light(APL,()=>APOQ(540,1720,1.9,t,{p:'proud',m:'evil',eye:1}))}],
 [c-.12,u=>{sky(['#14102a','#3a3a6a','#c89a6a']);at0(540,930,1,()=>{const a=t*.9;cel('M-150 -250 H150 V-210 Q130 -60 30 0 Q130 60 150 210 V250 H-150 V210 Q-130 60 -30 0 Q-130 -60 -150 -210 Z','rgba(220,240,255,.55)',{l:12,rim:0});const v=(t*.35)%1;poly([[-110*(1-v*.8),-60-120*(1-v)],[110*(1-v*.8),-60-120*(1-v)],[0,0]],'#e8b85a');poly([[-120*v,230],[120*v,230],[0,230-150*v]],'#e8b85a');path(`M0 0 V220`,null,'#e8b85a',7);path('M-170 -256 H170 M-170 256 H170',null,IK,32);path('M-170 -256 H170 M-170 256 H170',null,'#8a5a34',20)});light(APL,()=>{APOQ(200,1700,1.2,t,{p:'stand',m:''});al(.55,()=>APOQ(880,1700,1.2,t,{p:'stand',m:''}))})}]]);
 LB('หายไปแล้ว',t,at(9,'หายไป')-.05,b-.12,NVY,180);LB('ไม่แก่ลงเลย',t,at(9,'ไม่แก่')-.05,99,RDD,175)},
// 10 thousands of years
t=>{const b=at(10,'หลอกคน'),c=at(10,'แล้วยุ'),d=at(10,'เพื่อดู');
 SHO(t,[[0,u=>{spcE(t);earth(540,1000,390,t);const a=t*1.2;light(APL,()=>APOQ(540+Math.cos(a)*300,1000+Math.sin(a)*110,.55,t,{p:'walk',noshadow:1}));const y=Math.floor(mix(0,3000,cl(u/2.6)));txt(y+' ปี',540,1560,0.01+120,'#ffe08a','center',IK,26)}],
 [b-.12,u=>{desR(t,{c:'dusk'});rays(540,900,t,'255,230,170',.35);light(APL,()=>APOQ(540,1560,1.75,t,{p:'shout',m:'smirk',hands:['open','open']}));light(SNDQQ,()=>{for(const[i,X]of[[0,150],[2,930]])EGQ(i,X,1760,1.2,t,{p:'knees',m:'joy'});NFRQ(540,1800,1.15,t,{p:'knees',m:'joy'})})}],
 [c-.12,u=>{desR(t,{c:'dusk',wind:1,nop:1});light(RDL,()=>{BAAQ(260,1690,1.5,t,{p:'punch',m:'anger',hold:(i,X,Y)=>i==1&&swdB(X,Y,.5,.9)});WRRQ(820,1690,1.5,t,2,{p:'punch',m:'anger',flip:1})});boom(540,1150,200,(t*1.4)%1);}],
 [d-.12,u=>{sky(['#0c0c24','#22387a','#8a6ab0']);light(APL,()=>CLQ(APOQ,540,1000,2.2,t,{m:'evil',eye:1}))}]]);
 LB('เป็นเทพ?',t,at(10,'เป็นเทพ')-.05,c-.12,ORA,190);LB('ยุให้รบกัน',t,at(10,'ยุให้')-.05,d-.12,RDD,180);LB('ใครจะเหลือ?',t,at(10,'ใครจะ')-.05,99,NVY,175)},
