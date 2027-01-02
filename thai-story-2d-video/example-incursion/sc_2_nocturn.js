// 6 Stick
t=>{const b=at(6,'สอนให้ฟัง'),c=at(6,'และสอน');
 SHO(t,[[0,u=>{alleyR(t);light(NT,()=>{STIK(700,1690,1.8,t,{p:'hips',m:'',flip:1});MAT0(290,1700,1.55,t,{blind:1,m:''})});caneQ(560,1230,460,-.1)}],
 [b-.12,u=>{const f=at(6,'สอนให้สู้');if(t<f){radWQ(t,780,900);light(DVL,()=>{MAT0(330,1610,1.7,t,{blind:1,m:''});STIK(790,1690,1.6,t,{p:'stand',m:'',flip:1})});txt('ชู่ว...',560,760,120,'#ffb0a0','center',IK,24)}else{alleyR(t);light(NT,()=>{STIK(760,1690,1.7,t,{p:'punch',m:'anger',flip:1});MAT0(320,1690,1.7,t,{blind:1,p:'guard',m:'anger'})});const v=(t*2)%1;boom(530,1230,150,v)}}],
 [c-.12,u=>{sky(['#06040a','#0c0812','#140c1c']);const k=es(cl(u/1.8));glow(540,1150,520*k,'255,120,100',.5);light(DVL,()=>MAT0(540,1690,2,t,{blind:1,m:'smile',p:k<.4?'knees':'proud'}))}]]);
 LB('สติ๊ก',t,at(6,'สติ๊ก')-.05,b-.12,ORA,210);LB('ฟัง',t,b,at(6,'สอนให้สู้')-.1,SEA,210);LB('สู้',t,at(6,'สอนให้สู้')-.05,c-.12,RDD,210);LB('ยืนในความมืด',t,at(6,'ยืนได้')-.05,99,PUR,160)},
// 7 the fixed fight
t=>{const b=at(7,'แต่แมตต์'),c=at(7,'พ่อเลย'),d=at(7,'แล้วคืนนั้น');
 SHO(t,[[0,u=>{offR(t,{w1:'#2a2030',w2:'#4a3440',sky:['#1a1018','#2a1a20','#3a2424']});light(RDL,()=>{THGQ(270,1690,1.55,t,{p:'talk',m:'anger'});JAKM(770,1690,1.65,t,{p:'sad',m:'sad',home:1,flip:1})});cel('M420 1080 l150 -34 l20 80 l-150 34 Z','#8ac86a',{l:8});txt('$',505,1112,74,'#2a5a2a','center')}],
 [b-.12,u=>{ringR(t);light(WRM,()=>MAT0(540,1590,2,t,{blind:1,m:'smile'}));}],
 [c-.12,u=>{ringR(t);const f=at(7,'ให้ลูก');light(WRM,()=>{if(t<f){JAKM(330,1690,1.7,t,{p:'punch',m:'anger'});FTK(800,1690,1.5,t,{p:'hurt',m:'shock',flip:1,suit:{c:'#c88a68',pt:'#3a5aa8',deco:()=>{}}})}else JAKM(540,1800,1.9,t,{p:'shout',m:'joy',hands:['fist','fist']})});if(t<f){const v=(t*2)%1;boom(590,1080,210,v)}else for(let i=0;i<22;i++){const v=(t*.5+rnd(i))%1;at0(rnd(i+2)*1080,v*1900,1,()=>{g.fillStyle=['#ffd84a','#ff6a5a','#8ad8ff'][i%3];g.fillRect(-10,-6,22,13)},t*3+i)}}],
 [d-.12,u=>{alleyR(t,{rain:1});light(NT,()=>MAT0(540,1700,1.8,t,{blind:1,p:'sad',m:'sad',tear:1}));cel('M700 1660 q40 -50 110 -40 q70 10 60 60 q-90 40 -170 -20 Z','#c8202c',{l:8})}]]);
 LB('สั่งให้ล้มมวย',t,at(7,'ล้มมวย')-.3,b-.12,NVY,160);LB('สู้จนชนะ!',t,at(7,'สู้จน')-.05,d-.12,RDD,190);LB('ไม่ได้กลับบ้าน',t,at(7,'ไม่ได้กลับ')-.05,99,NVY,150)},
// 8 lawyer by day
t=>{const b=at(8,'แต่กลางคืน'),c=at(8,'จะได้เจอ');
 SHO(t,[[0,u=>{courtR(t);light(WRM,()=>{MATQ(600,1700,1.9,t,{p:'talk',m:'smile'});FOGY(210,1700,1.5,t,{p:'proud',m:'smile'})})}],
 [b-.12,u=>{alleyR(t);light(NT,()=>THGQ(540,1690,1.8,t,{p:'walk',m:'smirk',flip:1}))}],
 [c-.12,u=>{alleyR(t,{sky:['#1a0408','#4a0a14','#a82020']});light(DVL,()=>DDVL(540,1480,1.55,t,{p:'crouch',noshadow:1}));cel('M-60 1480 H1140 V1540 H-60 Z','#2a1a24',{l:10});light(DVL,()=>THGQ(860,1900,1.25,t,{p:'hurt',m:'fear'}))}]]);
 LB('เป็นทนาย',t,at(8,'เป็นทนาย')-.05,b-.12,SEA,190);LB('เจอปีศาจ!',t,at(8,'ปีศาจ')-.3,99,RDD,190)},
// 9 the suit
t=>{const b=at(9,'ไม้เท้า'),c=at(9,'แล้วเขารู้');
 SHO(t,[[0,u=>{sky(['#1a040a','#8a1420','#ff7a4a']);light(DVL,()=>CLQ(DDVL,540,960,2.4,t,{}))}],
 [b-.12,u=>{cityN(t,{sky:['#14060c','#5a1420','#d8503a']});roofT(1500);const k=t>at(9,'ที่กลาย');light(DVL,()=>DDVL(480,1690,1.75,t,{p:k?'punch':'stand'}));if(!k)caneQ(660,1260,440,.08);else{const A=t*16;at0(840,960,1,()=>{path('M-170 0 H170',null,IK,38);path('M-170 0 H170',null,'#d8303a',24);path('M-170 0 h40 M130 0 h40',null,'#fff',24)},A);glow(840,960,240,'255,120,100',.5)}}],
 [c-.12,u=>{radWQ(t,790,1000);light(DVL,()=>{MATQ(280,1690,1.6,t,{p:'hips',m:'smirk'});THGQ(800,1690,1.55,t,{p:'talk',m:'fear',flip:1})});hrtL(360,760,900,t*1.7,'#ffd05a',120);const k=since(t,at(9,'ใครโกหก'));if(k>0)at0(820,700,k,()=>{rr(-170,-70,340,140,40,IK);rr(-160,-60,320,120,36,'#d8303a');txt('โกหก!',0,30,92,'#fff','center')})}]]);
 LB('ไม้เท้า = อาวุธ',t,at(9,'กลายเป็น')-.05,c-.12,ORA,150);LB('ฟังออกว่าโกหก',t,at(9,'แค่ฟัง')-.05,99,RDD,150)},
// 10 Elektra and Kingpin
t=>{const b=at(10,'ตอนนี้'),c=at(10,'ที่ทำงาน');
 SHO(t,[[0,u=>{cityN(t,{sky:['#1a0a2a','#5a2a4a','#e8807a']});roofT(1500);light(WRM,()=>{DDVL(280,1690,1.6,t,{p:'stand'});ELEK(mix(1000,770,es(u/1.2)),1690,1.65,t,{p:'stand',m:'smile',flip:1})});heartQ(530,1000,.9+.1*Math.sin(t*6))}],
 [b-.12,u=>{sky(['#14040a','#6a0e1a','#e8503a']);rays(540,950,t,'255,180,150',.2);light(DVL,()=>ELEK(540,1740,2,t,{p:'guard',m:'anger',hands:['fist','fist']}));for(const q of[-1,1])at0(540+q*330,900,1,()=>{path('M0 150 V-150 M-50 30 Q-50 -10 -40 -70 M50 30 Q50 -10 40 -70 M-50 30 H50',null,IK,26);path('M0 150 V-150 M-50 30 Q-50 -10 -40 -70 M50 30 Q50 -10 40 -70 M-50 30 H50',null,'#d8e0ec',13)},q*.18+Math.sin(t*2)*.05)}],
 [c-.12,u=>{offR(t,{w1:'#1a1a2a',w2:'#3a3a5a',sky:['#1a1420','#2a2030','#3a2a34']});light(RDL,()=>KGPN(540,1730,1.85,t,{p:'proud',m:'anger'}))}]]);
 LB('เอเล็กตร้า',t,at(10,'เอเล็กตร้า')-.05,b-.12,RDD,180);LB('นักฆ่า',t,at(10,'นักฆ่า')-.05,c-.12,NVY,210);LB('คิงพิน',t,at(10,'คิงพิน')-.05,99,PUR,210)},
