// 11 Bullseye
t=>{const b=at(11,'แล้วบูลส์อาย'),c=at(11,'เธอตาย');
 SHO(t,[[0,u=>{const f=at(11,'เธอทำไม่');alleyR(t);light(NT,()=>{FOGY(250,1690,1.6,t,{p:'hurt',m:'fear'});ELEK(770,1690,1.65,t,{p:t>f?'sad':'punch',m:t>f?'sad':'anger',flip:1})})}],
 [b-.12,u=>{sky(['#0c1430','#2a4a8a','#c8d8f0']);rays(540,950,t*2,'255,255,255',.2);light({sh:'#0a1030',k:.5,rim:'#fff',x:1},()=>BULS(540,1740,2,t,{p:u>1.4?'punch':'hips',m:'evil'}));if(u>1.4)for(let i=0;i<3;i++){const v=((u-1.4)*1.4+i*.3)%1;at0(mix(640,1100,v),900+i*90-v*120,1,()=>{cel('M-60 -44 H60 V44 H-60 Z','#fff',{l:7});txt('♠',0,26,74,IK,'center')},v*9)}}],
 [c-.12,u=>{alleyR(t,{rain:1,sky:['#0a0a18','#1a1830','#3a2a40']});light(NT,()=>{DDVL(430,1690,1.7,t,{p:'knees'});at0(560,1500,1,()=>ELEK(0,300-YOF,1.25,t,{p:'stand',shut:1,noshadow:1,m:'sad'}),1.25)})}]]);
 LB('ทำไม่ลง',t,at(11,'ทำไม่ลง')-.05,b-.12,PUR,200);LB('ไม่เคยพลาด',t,at(11,'ไม่เคย')-.05,c-.12,NVY,175);LB('ในอ้อมแขน',t,at(11,'ในอ้อมแขน')-.05,99,RDD,175)},
// 12 Karen sells the secret
t=>{const b=at(12,'ขายความลับ'),c=at(12,'และคน');
 SHO(t,[[0,u=>{alleyR(t,{rain:1});light(NT,()=>KARN(540,1690,1.9,t,{p:'sad',m:'sad',tear:1}))}],
 [b-.12,u=>{alleyR(t);light(NT,()=>{KARN(280,1690,1.6,t,{p:'reach',m:'sad'});THGQ(830,1690,1.5,t,{p:'reach',m:'smirk',flip:1})});at0(560,1200+Math.sin(t*3)*10,1,()=>{cel('M-120 -80 H120 V80 H-120 Z','#f4ecd8',{l:9});path('M-120 -80 L0 20 L120 -80',null,IK,7);circ(0,20,26,'#c8202c')},-.06)}],
 [c-.12,u=>{sky(['#0c0812','#2a1a34','#5a3a5a']);light(RDL,()=>CLQ(KGPN,540,960,2,t,{m:'evil'}));at0(540,1240,1,()=>{cel('M-250 -60 H250 V60 H-250 Z','#f4ecd8',{l:9});txt('แมตต์ = แดร์เดวิล',0,24,64,'#c8202c','center')},-.03)}]]);
 LB('คาเรน',t,at(12,'คาเรน')-.05,b-.12,SEA,200);LB('ขายความลับ',t,b,c-.12,RDD,170)},
// 13 a life taken apart
t=>{const b=at(13,'เขาแค่'),c=at(13,'แล้วก็ระเบิด');
 const A=[at(13,'งาน'),at(13,'เงิน'),at(13,'ชื่อเสียง')];
 SHO(t,[[0,u=>{offR(t,{w1:'#1a1a2a',w2:'#3a3a5a',sky:['#1a1420','#2a2030','#3a2a34']});light(RDL,()=>KGPN(540,1730,1.85,t,{p:'hips',m:'smirk'}))}],
 [b-.12,u=>{sky(['#14141f','#2a2438','#4a3a4a']);light(NT,()=>MATQ(540,1700,1.75,t,{p:'stand',m:t>A[1]?'shock':''}));['งาน','เงิน','ชื่อเสียง'].forEach((s,i)=>{const k=cl((t-A[i])/.5),X=[210,870,540][i],Y=[820,820,600][i];at0(X,Y+k*k*300,1,()=>al(1-k,()=>{circ(0,0,118,IK);circ(0,0,106,['#3a7ab0','#4a9a4a','#c8902a'][i]);txt(s,0,24,i==2?56:78,'#fff','center')}),k*1.2)})}],
 [c-.12,u=>{alleyR(t,{sky:['#1a0608','#5a1414','#ff8a3a']});const k=u>.45;if(!k)cel('M300 700 L540 520 L780 700 V1440 H300 Z','#7a5a4a',{l:12,sx:18});else{boom(540,1000,700,cl((u-.45)/1));for(let i=0;i<14;i++){const v=cl((u-.45)/1.1),a=i*.45;at0(540+Math.cos(a)*v*560,1000+Math.sin(a)*v*460+v*v*300,1,()=>cel('M-34 -24 H30 L38 20 H-28 Z','#7a5a4a',{l:7}),v*6+i)}for(let i=0;i<7;i++)glow(200+i*120,1420,150+30*Math.sin(t*9+i),'255,140,50',.7)}light(RDL,()=>MATQ(200,1760,1.3,t,{p:'hurt',m:'shock'}))}]]);
 LB('ทีละชิ้น',t,at(13,'ทีละชิ้น')-.05,A[2]-.12,NVY,190);LB('ระเบิดบ้าน!',t,at(13,'ระเบิดบ้าน')+.1,99,RDD,175)},
// 14 the nun
t=>{const b=at(14,'แล้วก็มี'),c=at(14,'เขาฟัง'),d=at(14,'แม่');
 SHO(t,[[0,u=>{alleyR(t,{rain:1,sky:['#0a0a18','#1a1830','#3a2a40']});light(NT,()=>at0(110,1620,1,()=>MATQ(0,-YOF,1.5,t,{p:'stand',m:'tired',noshadow:1}),1.45));glow(540,1500,500,'180,180,255',.1)}],
 [b-.12,u=>{churchI(t);light(WRM,()=>{NUNM(660,1690,1.75,t,{p:'plead',m:'smile',flip:1});MATQ(250,1700,1.55,t,{p:'crouch',m:'tired'})})}],
 [c-.12,u=>{radWQ(t,760,1000,'255,190,130');light(WRM,()=>{NUNM(790,1690,1.65,t,{p:'plead',m:'smile',flip:1});MATQ(270,1690,1.6,t,{p:'stand',m:u>1.5?'shock':''})});heartQ(780,1230,.8+.22*Math.abs(Math.sin(t*4)));hrtL(350,720,860,t*.8,'#ffc88a',110)}],
 [d-.12,u=>{sky(['#3a1a24','#a85a4a','#ffd8a0']);light(WRM,()=>{CLQ(MATQ,300,1000,1.75,t,{m:'sad',tear:1});CLQ(NUNM,800,1000,1.7,t,{m:'sad',tear:1,flip:1})});glow(540,800,500,'255,230,180',.3)}]]);
 LB('ไม่เหลืออะไรเลย',t,at(14,'ไม่เหลือ')-.05,b-.12,NVY,145);LB('แม่ ใช่ไหม?',t,d-.05,99,PUR,180)},
// 15 forgiveness
t=>{const b=at(15,'แล้วเมื่อ'),c=at(15,'เขาไม่ได้'),d=at(15,'บ้าน');
 SHO(t,[[0,u=>{cityN(t,{sky:['#3a1a3a','#c85a4a','#ffd08a']});roofT(1500);glow(540,900,600,'255,220,160',.4);light(WRM,()=>DDVL(540,1690,1.85,t,{p:u<.6?'crouch':'proud'}))}],
 [b-.12,u=>{alleyR(t,{sky:['#2a2444','#6a4a5a','#e0a07a']});light(WRM,()=>{KARN(300,1690,1.65,t,{p:'plead',m:'sad',tear:1});MATQ(790,1690,1.65,t,{p:'stand',m:'sad',flip:1})})}],
 [c-.12,u=>{sky(['#4a2a3a','#c87a5a','#ffe0b0']);const k=es(cl((u-.6)/1));light(WRM,()=>{KARN(mix(290,440,k),1690,1.75,t,{p:k>.5?'reach':'plead',m:'sad',shut:k>.8});MATQ(mix(800,630,k),1690,1.8,t,{p:k>.3?'reach':'stand',m:'smile',flip:1})});if(k>.9)heartQ(880,800,1.1+.1*Math.sin(t*5))}],
 [d-.12,u=>{sky(['#3a2a4a','#e0905a','#ffe8b0']);glow(540,760,640,'255,240,200',.5);light(WRM,()=>{MATQ(540,1690,1.65,t,{p:'proud',m:'smile'});KARN(220,1690,1.5,t,{m:'smile'});FOGY(880,1690,1.5,t,{p:'hips',m:'joy',flip:1})})}]]);
 LB('ขอโทษ',t,at(15,'ขอโทษ')-.05,c-.12,SEA,200);LB('กอดไว้',t,at(15,'เขากอด')-.05,d-.12,RDD,200);LB('คนที่รักยังอยู่',t,at(15,'คนที่รัก')-.05,99,ORA,150)},
// 16 the thought
t=>{const b=at(16,'แต่จริง'),c=at(16,'แค่ล้ม'),d=at(16,'เหมือนที่');
 SHO(t,[[0,u=>{cityN(t,{sky:['#14060c','#5a1420','#d8503a']});roofT(1500);light(DVL,()=>DDVL(540,1690,1.9,t,{p:'hips'}));spdL(t,'255,190,170',6)}],
 [b-.12,u=>{sky(['#14040a','#3a0c18','#8a2a34']);light(DVL,()=>CLQ(MATQ,540,960,2.4,t,{m:'fear'}))}],
 [c-.12,u=>{sky(['#2a0a14','#8a2a2a','#ff9a5a']);const k=es(cl((u-.7)/.8));glow(540,1000,560*k,'255,220,170',.5);light(DVL,()=>DDVL(540,1690,1.9,t,{p:k<.5?'knees':'proud'}))}],
 [d-.12,u=>{radWQ(t,540,1000,'255,190,110');light(WRM,()=>{al(.6,()=>JAKM(700,1620,1.7,t,{p:'shout',m:'joy'}));MAT0(300,1570,1.6,t,{blind:1,m:'smile'})});glow(700,900,400,'255,220,160',.35)}]]);
 LB('ก็กลัวครับ',t,at(16,'เขาก็กลัว')-.05,c-.12,PUR,180);LB('ล้มแล้วลุก',t,at(16,'ล้มกี่')-.05,d-.12,RDD,180);LB('เหมือนพ่อ',t,at(16,'เหมือนที่')-.05,99,ORA,185)},
