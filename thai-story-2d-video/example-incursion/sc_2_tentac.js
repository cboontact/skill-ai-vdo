// 6 the long war
t=>{const b=at(6,'เคยรวม'),c=at(6,'แล้วก็เคย'),d=at(6,'เรื่องจริง');
 SHO(t,[[0,u=>{const i=Math.floor(u/.62)%3;cityN(t,{sky:[['#0d0a2c','#3a1e6a','#b0407a'],['#1a3a6a','#4a8ac0','#ffe0b0'],['#2a0a1a','#8a2a2a','#ffb06a']][i]});roofT(1500);light([NT,DY,RDL][i],()=>{OCTQ([320,760,330][i],1660,1.45,t,{p:['punch','guard','swing'][i],m:'anger',ar:['grab','out','up'][i],flip:i==1});SPK([800,290,800][i],[1660,1500,1640][i],1.5,t,{p:['guard','swing','punch'][i],flip:i!=1,noshadow:i==1})})}],
 [b-.12,u=>{sky(['#1a0a2a','#5a1a4a','#e85a3a']);rays(540,950,t,'255,200,150',.25);light(RDL,()=>{VULQ(170,1440,1.15,t,{p:'proud',m:'evil'});SNDQ(910,1480,1.15,t,{p:'proud',m:'anger',flip:1});ELCQ(330,1610,1.2,t,{p:'hips'});MYSQ(770,1620,1.2,t,{p:'hips',flip:1});KRVQ(120,1780,1.25,t,{p:'proud',m:'anger'});OCTQ(560,1760,1.45,t,{p:'hips',m:'evil',ar:'up'})})}],
 [c-.12,u=>{churchI(t);light(WRM,()=>{OCTQ(300,1690,1.5,t,{p:'stand',m:'smile',ar:'up',suit:{c:'#2a2a3a',sl:'#2a2a3a',pt:'#2a2a3a',sk:'#f0c8a8',fo:'#2a2a3a',sh:'#14141c',deco:()=>{path('M-30 -192 L0 -90 L30 -192 Z','#fff',IK,4);path('M-22 -184 L0 -172 L22 -184 L22 -160 L0 -172 L-22 -160 Z','#c8303a',IK,3)}}});MAYQ(790,1690,1.5,t,{m:'smile',flip:1})});for(let i=0;i<4;i++)heartQ(540+Math.sin(t+i*2)*90,950-((t*110+i*150)%520),.6)}],
 [d-.12,u=>{sky(['#1a3a6a','#4a8ac0','#ffe0b0']);light(DY,()=>CLQ(SPK,540,950,2.3,t,{m:'shock'}));for(const[X,Y,r]of[[230,760,-.3],[860,720,.3]])txt('?!',X,Y,170,'#ffe86a','center',IK,30)}]]);
 LB('ซินิสเตอร์ซิกซ์',t,at(6,'ซินิส')-.05,c-.12,RDD,148);LB('แต่งงานกับ ป้าเมย์?!',t,at(6,'แต่งงาน')-.05,d-.12,PUR,118);LB('เรื่องจริง!',t,d-.05,99,ORA,180)},
// 7 the body gives up
t=>{const b=at(7,'ในที่สุด'),c=at(7,'หมอบอก');
 SHO(t,[[0,u=>{sky(['#2a0a1a','#8a2a2a','#ffb06a']);rays(540,950,t*4,'255,240,200',.35);light(RDL,()=>{OCTQ(400,1700,1.8,t,{p:'hurt',m:'shock',ar:'out'});SPK(880,1560,1.3,t,{p:'swing',flip:1,noshadow:1})});const v=(u*2.2)%1;boom(540,920,200,v)}],
 [b-.12,u=>{cityN(t,{sky:['#0c1020','#2a3050','#5a6080']});roofT(1500);light(NT,()=>OCTQ(540,1680,1.7,t,{p:'knees',m:'tired',ar:'down'}))}],
 [c-.12,u=>{hspQ(t);light(CHL,()=>{STMQ(880,1660,1.5,t,{p:'talk',m:'sad',flip:1});bdK(400,1330,.95,t,OCD,{m:'sad'})})}]]);
 LB('พังทั้งตัว',t,at(7,'พังทั้ง')-.05,c-.12,RDD,185);LB('เวลาไม่พอแล้ว',t,at(7,'เหลือเวลา')-.05,99,NVY,150)},
// 8 the swap
t=>{const b=at(8,'เพราะหุ่น'),c=at(8,'มันสลับ'),d=at(8,'คนที่นอน');
 SHO(t,[[0,u=>{cellR(t);light(CHL,()=>{bdK(540,1330,1.1,t,OCD,{m:t>at(8,'เขายิ้ม')?'evil':'tired',shut:u<1})})}],
 [b-.12,u=>{cityN(t);const k=es(cl(u/2));light(NT,()=>SPK(640,1690,1.8,t,{p:'stand'}));obB(mix(-100,640,k),mix(400,690,k),.75+.1*Math.sin(t*6),t);if(k>.95)for(let i=0;i<3;i++)bltH(640,760,500+i*140,980,t+i,1,9,'#ffd05a')}],
 [c-.12,u=>{sky(['#0a0a2a','#3a1a6a','#c04ab0']);const k=es(cl((u-.4)/1.5));light(NT,()=>{CLQ(OCD,mix(250,250,k),1060,1.6,t,{m:'evil',shut:1});CLQ(SPUQ,830,1060,1.6,t,{m:'shock',shut:1})});for(const[a,b2,c2]of[[250,830,'120,255,140'],[830,250,'255,110,110']]){const X=mix(a,b2,k),Y=760-Math.sin(k*3.14)*(a<500?230:60);glow(X,Y,140,c2,.9);circ(X,Y,44,'#fff')}path('M330 560 Q540 440 750 560 M750 1360 Q540 1480 330 1360',null,'rgba(255,255,255,.7)',12)}],
 [d-.12,u=>{hspQ(t,{sky:['#3a1a2a','#8a3a4a','#f0b0a0']});light(RDL,()=>CLQ(OCD,540,950,2.4,t,{m:'shock'}));const f=(at(8,'ตอนนี้')+.5);if(t>f)al(cl((t-f)/.4)*.75,()=>at0(790,700,1,()=>{circ(0,0,170,'#fff');g.save();g.beginPath();g.arc(0,0,158,0,7);g.clip();g.fillStyle='#4a8ac0';g.fillRect(-170,-170,340,340);CLQ(SPK,0,20,1,t,{m:'shock'});g.restore()}))}]]);
 LB('เขายิ้ม...',t,at(8,'เขายิ้ม')-.05,b-.12,GRN,185);LB('สลับจิต!',t,at(8,'สลับจิต')-.05,d-.12,PUR,200);LB('คือสไปเดอร์แมน!',t,(at(8,'ตอนนี้')+.5)-.05,99,RDD,135)},
// 9 the last breath
t=>{const b=at(9,'เขาแย่ง'),c=at(9,'แต่เขาทำ');
 SHO(t,[[0,u=>{cityN(t);roofT(1500);light(NT,()=>{OCTQ(330,1690,1.5,t,{p:'reach',m:'anger',ar:'down',suit:{head:ocH({sk:'#d8c4b4'})}});SUPQ(820,1670,1.6,t,{p:'proud',flip:1})})}],
 [b-.12,u=>{cityN(t,{sky:['#0c1020','#2a3050','#5a6080']});roofT(1500);light(NT,()=>{OCTQ(360,1700,1.5,t,{p:'knees',m:'sad',ar:'down',suit:{head:ocH({sk:'#d8c4b4'})}});SPK(820,1680,1.6,t,{p:'stand',flip:1})})}],
 [c-.12,u=>{sky(['#1a1a4a','#5a4a9a','#ffd0a0']);light(WRM,()=>{CLQ(OCD,230,1120,1.5,t,{m:'sad',shut:1});CLQ(SPK,870,1120,1.5,t,{m:'shock'})});for(let i=0;i<6;i++){const v=(t*.35+i/6)%1,X=mix(300,820,v),Y=940-Math.sin(v*3.14)*330;at0(X,Y,.55+.3*Math.sin(v*3.14),()=>{g.fillStyle='#fff';g.fillRect(-96,-76,192,152);g.fillStyle=['#8ac0e8','#ffb07a','#a0d08a','#e0a0c0'][i%4];g.fillRect(-84,-64,168,128);circ(-30,-4,26,'#f3c7a0');circ(30,-4,26,['#f9d7bd','#f6d8c8'][i%2]);path('M-62 56 Q-30 14 0 56 M0 56 Q30 14 62 56',null,['#c8343c','#2f8a72','#b87aa8'][i%3],20)},Math.sin(i*4)*.15)}}]]);
 LB('แย่งร่างไม่ได้',t,at(9,'แย่งร่าง')-.05,c-.12,RDD,160);LB('ส่งความทรงจำ',t,at(9,'ความทรง')-.05,99,PUR,155)},
// 10 the promise
t=>{const b=at(10,'ความรับผิด'),c=at(10,'ทุกครั้ง'),d=at(10,'อ็อตโตเห็น'),e=at(10,'เขาสัญญา');
 SHO(t,[[0,u=>{sky(['#1a1a2a','#3a3a4a','#7a7a8a']);light(NT,()=>PET(540,1680,1.8,t,{p:'knees',m:'sad',tear:1}));for(let i=0;i<22;i++){const v=(t*1.2+rnd(i))%1;path(`M${rnd(i+4)*1100} ${v*1950} l-12 50`,null,'rgba(190,210,255,.4)',5)}}],
 [b-.12,u=>{cityN(t);light(NT,()=>SWG(SPK,540,-60,700,Math.sin(t*2)*.24,1.4,t,{}))}],
 [c-.12,u=>{const f=at(10,'แล้วลุก');sky(['#3a2a3a','#9a5a4a','#ffd08a']);glow(540,1000,500*(t>f?1:.2),'255,240,200',.5);light(WRM,()=>SPK(540,1690,1.9,t,{p:t>f?'proud':'knees'}))}],
 [d-.12,u=>{cityN(t,{sky:['#0c1020','#2a3050','#5a6080']});light(NT,()=>CLQ(SPUQ,540,940,2.4,t,{m:'sad',tear:1}))}],
 [e-.12,u=>{cityN(t,{sky:['#1a2050','#6a4a7a','#ffb08a']});roofT(1500);light(WRM,()=>{OCD(330,1700,1.5,t,{p:'crouch',m:u>2.4?'smile':'sad',shut:u>3.2});SPUQ(760,1690,1.55,t,{p:'plead',m:'sad',flip:1})})}]]);
 LB('ความรับผิดชอบ',t,b,c-.12,NVY,145);LB('ลุกขึ้นมาอีก',t,at(10,'แล้วลุก')-.05,d-.12,SEA,165);LB('สัญญา',t,at(10,'เขาสัญญา')-.05,at(10,'ผมจะเป็น')-.1,GRN,200);LB('ผมจะเป็นให้เอง',t,at(10,'ผมจะเป็น')-.05,99,RDD,150)},
