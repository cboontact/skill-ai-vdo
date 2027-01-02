// 13 Kaine alone
t=>{const b=at(13,'พลัง'),c=at(13,'แล้วเขาก็'),d=at(13,'แต่ศึก');
 SHO(t,[[0,u=>{hallL(t);light(RDL,()=>KNE(540,mix(1500,1640,es(u/1.4)),mix(1.3,1.95,es(u/1.4)),t,{p:u<1.4?'run':'guard',hands:['fist','fist'],m:'anger'}))}],
 [b-.12,u=>{const f=at(13,'เป็นแมง'),k=eoo((t-f+.4)/1);sky(['#14040c','#6a0a1a','#ff4a3a']);rays(540,1000,t,'255,140,120',.16);gSpd(540,840,mix(.7,1.12,k),t,k);light(RDL,()=>KNE(540,1660,mix(1.9,1.25,k),t,{p:'shout',m:'anger',hands:['fist','fist']}))}],
 [c-.12,u=>{const f=at(13,'ล้มพ่อ'),k=eoo((t-f)/.6);hallL(t);veil1(.25,'80,0,20');gSpd(790,820,.72,t,1);light(RDL,()=>{at0(mix(300,700,k),1660,1,()=>SLS(0,-YOF,mix(1.6,1.2,k),t,{noshadow:1,m:'shock',p:'shout'}),-k*1.2);KNE(830,1620,1.2,t,{flip:1,p:'punch',m:'anger',hands:['fist','fist']})});if(k>0&&k<1)flash(1-k)}],
 [d-.12,u=>{hallL(t);veil1(.35,'20,0,30');light(RDL,()=>{KNE(540,1650,1.6,t,{p:'knees',m:'sad',tilt:.2});MLN(180,1600,1.55,t,{p:'proud',m:'anger',hands:['fist','fist']});DMS(910,1600,1.3,t,{m:'anger',flip:1})})}]]);
 LB('บุกเดี่ยว!',t,at(13,'บุกเดี่ยว')-.05,b-.12,RDD,165);LB('แมงมุมยักษ์!',t,at(13,'แมงมุมยักษ์')-.05,c-.12,'#5a1428',145);LB('ล้มพ่อได้!',t,at(13,'ล้มพ่อ')-.05,d-.12,ORA,160)},
// 14 radiation world
t=>{const b=at(14,'แล้วเธอ'),c=at(14,'เพราะรังสี');
 SHO(t,[[0,u=>{radW(t);light(WRM,()=>SLK(mix(200,540,es(u/3)),1640,1.75,t,{p:u<3?'run':'crouch',m:'fear',hands:['open','open']}))}],
 [b-.12,u=>{radW(t);const k=eoo(u/.8);hexP(790,960,mix(30,270,k),t,()=>{sky(['#3a0a1a','#a8203a','#ffb0a0']);light(RDL,()=>MLN(790,1290,1.15,t,{noshadow:1,p:'guard',m:t>at(14,'ไม่กล้า')?'fear':'anger',hands:['claw','claw'],flip:1}))},'255,70,90');light(WRM,()=>SLK(260,1650,1.7,t,{p:'crouch',m:'shock',look:1}))}],
 [c-.12,u=>{sky(['#2a2a04','#8a8a1a','#fff08a']);rays(540,900,t,'255,255,200',.18);at0(540,860,since(u,.02)*(1+.05*Math.sin(t*8)),()=>radS(0,0,2.6));light(WRM,()=>SLK(540,1760,1.35,t,{p:'shout',m:'smile',hands:['fist','fist']}))}]]);
 LB('โลกที่ร้าง',t,at(14,'โลกที่')-.05,b-.12,'#5a6414',160);LB('ไม่กล้าเข้ามา',t,at(14,'ไม่กล้า')-.05,c-.12,PUR,145);LB('รังสี = พิษ',t,at(14,'พิษ')-.2,99,'#6a5a08',160)},
// 15 the last raid
t=>{const b=at(15,'สไปเดอร์แฮม'),c=at(15,'อ็อตโต'),d=at(15,'แล้วปีเตอร์');
 SHO(t,[[0,u=>{hallL(t);ARMY(t,mix(1740,1620,es(u/1)),mix(.8,1.05,es(u/1)))}],
 [b-.12,u=>{hallL(t);light(RDL,()=>{VRN(230,1640,1.5,t,{p:'plead',m:'smile',look:1});const h=t>at(15,'หลอก');at0(690,1130,1.35,()=>{cel('M-170 60 Q-190 200 0 210 Q190 200 170 60 Q0 120 -170 60 Z','#8a5a34',{l:10,sx:16});});HAM(690,1470,1.9,t,{p:'plead',noshadow:1,front:()=>{cel('M-92 -190 Q-100 -90 0 -80 Q100 -90 92 -190 Q0 -150 -92 -190 Z','#8ac8f0',{l:8,sx:10})}});at0(690,1470+YOF-545,1.45,()=>{cel('M-96 -40 Q-60 -140 0 -140 Q60 -140 96 -40 Q50 -90 0 -90 Q-50 -90 -96 -40 Z','#fff0f6',{l:8,sx:9});circ(24,176,20,IK);circ(24,176,13,'#ffdd57')})})}],
 [c-.12,u=>{const f=at(15,'ตัดเส้น'),k=cl((t-f)/.6);webW(t,['#0a0418','#3a0a3a','#c8304a']);for(let i=0;i<7;i++){const A=i*.9+.3;path(`M540 900 L${540+Math.cos(A)*mix(1200,900,k)} ${900+Math.sin(A)*mix(1200,900,k)}`,null,i%2?'#ffb0e0':'#fff',k>0?12*(1-k)+1:12)}light(RDL,()=>OTT(540,1650,1.95,t,{p:'punch',m:'anger',hands:['fist','claw']}));slsh2(t,f)}],
 [d-.12,u=>{const f=at(15,'ไปทิ้ง');if(t<f-.1){webW(t);hexP(560,760,300,t,()=>{sky(['#5a6a1a','#d0d05a']);radS(560,700,.9)},'220,240,90');light(NT,()=>{SPD(420,1500,1.4,t,{p:'punch',noshadow:1,hands:['fist','fist'],r:.3});MLN(700,1460,1.4,t,{p:'hurt',noshadow:1,m:'shock',hands:['claw','claw'],r:.5})})}else{radW(t);const k=eoo((t-f)/.5);light(WRM,()=>{MLN(560,1650,1.8,t,{p:'shout',m:'fear',hands:['claw','claw'],sweat:1})});hexP(880,650,mix(150,40,k),t,()=>{g.fillStyle='#2a3a8a';g.fillRect(700,450,400,400)},'255,120,200')}}]]);
 LB('บุกถึงบ้าน!',t,at(15,'บุกถึง')-.05,b-.12,RDD,155);LB('ปลอมตัว!',t,at(15,'ปลอมตัว')-.05,c-.12,MAG,175);LB('ตัดเส้นทาง',t,at(15,'ตัดเส้น')-.05,d-.12,NVY,160);LB('ทิ้งไว้ที่นี่!',t,at(15,'ไปทิ้ง')-.02,99,'#5a6414',155)},
// 16 going home
t=>{const b=at(16,'ทุกคน'),c=at(16,'ไปใช้');
 SHO(t,[[0,u=>{webW(t,['#1a2a6a','#8a5ac8','#ffd0a0']);rays(540,900,t,'255,255,230',.16);light(DY,()=>{SPD(290,1640,1.55,t,{p:'shout',hands:['fist','open']});GWN(790,1640,1.5,t,{p:'shout',hands:['open','fist'],flip:1});HAM(540,1680-Math.abs(Math.sin(t*6))*80,1.5,t,{p:'shout',hands:['open','open']})})}],
 [b-.12,u=>{webW(t);[[GWN,220,740,'120,240,255','#2a8a9a'],[MLS,830,740,'255,90,110','#5a1a4a'],[HAM,220,1240,'255,190,210','#ff9ac8'],[NOR,830,1240,'210,210,225','#3a3a44']].forEach(([F,X,Y,c,q],i)=>{const k=es((u-.3-i*.2)/1.3);hexP(X,Y,200*(1-cl((u-2.2-i*.1)/.5)*.9),t+i,()=>{g.fillStyle=q;g.fillRect(X-240,Y-240,480,480);light(NT,()=>F(X,Y+mix(330,160,k),mix(1.1,.4,k),t,{noshadow:1,p:'walk',a:1-cl(k*1.4-.6)}))},c)})}],
 [c-.12,u=>{streetD(t);light(DY,()=>{PET(540,1650,1.75,t,{p:'walk',m:'smile',hands:['relax','relax']});CWD[1](140,1600,1.35,t,{p:'stand',m:'',flip:1});CWD[2](930,1600,1.35,t,{p:'walk',m:''})})}]]);
 LB('ศึกจบแล้ว!',t,.1,b-.12,ORA,160);LB('กลับโลกตัวเอง',t,at(16,'กลับโลก')-.05,c-.12,NVY,140);LB('ไม่มีใครรู้เลย',t,at(16,'ไม่มีใคร')-.05,99,PUR,145)},
// 17 not alone
t=>{const b=at(17,'จนได้'),c=at(17,'ในโลก'),d=at(17,'แล้วลุก');
 SHO(t,[[0,u=>{cityN(t,{sky:['#0a1030','#1a2a5a','#4a5a8a'],mr:90});roofT(1460);light(STL,()=>SPD(540,1600,1.35,t,{p:'crouch',hands:['open','open'],m:'sad'}))}],
 [b-.12,u=>{webW(t);light(NT,()=>{SPD(290,1650,1.7,t,{p:'reach',hands:['fist','open'],m:'shock'});MLO(790,1650,1.6,t,{p:'reach',flip:1,m:'joy',hands:['relax','open']})});glow(540,960,200,'255,240,180',.8)}],
 [c-.12,u=>{for(let i=0;i<3;i++)pan(i*360,360,()=>{[()=>cityN(t,{sky:['#0a2a4a','#2a8a9a','#ff9ac8']}),()=>cityN(t,{sky:['#0a0a2a','#5a1a6a','#ff6a5a'],mx:-300}),()=>noirC(t)][i]();light(NT,()=>[GWN,MLS,NOR][i](180+i*360,1620,1.4,t+i,{p:'knees',m:'sad',tilt:.12}))});for(const X of[360,720])path(`M${X} -60 V2000`,null,'#fff',16)}],
 [d-.12,u=>{for(let i=0;i<3;i++)pan(i*360,360,()=>{[()=>cityN(t,{sky:['#1a5a8a','#5ac0c8','#ffd0e0']}),()=>cityN(t,{sky:['#3a1a6a','#c83a6a','#ffc06a'],mx:-300}),()=>noirC(t)][i]();const k=eoo((u-i*.18)/.5);light(NT,()=>[GWN,MLS,NOR][i](180+i*360,1620,1.45,t+i,{p:k<.3?'crouch':'proud',hands:['fist','fist']}))});for(const X of[360,720])path(`M${X} -60 V2000`,null,'#fff',16);const f=at(17,'เหมือน'),z=eoo((t-f-.6)/.8);if(z>0)al(z,()=>{webW(t,['#1a2a6a','#c85a9a','#ffe0a0']);rays(540,1000,t,'255,250,220',.16);ARMY(t,1600,1.02)})}]]);
 LB('คิดว่าอยู่ลำพัง',t,at(17,'สู้อยู่')-.05,b-.12,NVY,140);LB('ไม่ได้อยู่คนเดียว',t,at(17,'เหมือน')+.7,99,ORA,130)},
