// 13 memory floods back
t=>{const b=at(13,'ทั้งใบหน้า'),c=at(13,'บัคกี้'),d=at(13,'แล้วหาย');
 SHO(t,[[0,u=>{sky(['#1a2a5a','#6a8ac8','#fff0c8']);rays(540,960,t*2,'255,255,255',.25);light(WRM,()=>CLQ(WSF,540,1240,1.6,t,{m:'shock'}));[[STP,210,690,'#c8b070'],[SLD[0],540,640,'#a8b890'],[BMM,870,690,'#d8c8a8'],[SLD[2],160,1040,'#b8c0a0'],[BUC,930,1040,'#c8b070']].forEach(([F,X,Y,c],i)=>{const k=since(u,.1+i*.25);k>0&&pstR(X,Y,k*.95,t,F,{m:'joy'},(i-2)*.07,c)})}],
 [b-.12,u=>{sky(['#0a0408','#3a0a14','#8a1a24']);for(let i=0;i<9;i++){const k=cl((u-i*.18)/.4),X=180+(i%3)*360,Y=520+Math.floor(i/3)*330;al(k*.85,()=>light({sh:'#14040a',k:.93,rim:'#ff8a8a',x:1},()=>CLQ([CWD[0],CWD[1],SLD[0],CWD[2],AJX,CWD[3],SLD[1],SLD[2],CWD[1]][i],X,Y,.95,t,{m:'sad'})))}light(RDL,()=>CLQ(WSF,540,1240,1.4,t,{m:'fear',tear:1}))}],
 [c-.12,u=>{const f=at(13,'จนแตก');cityN(t,{sky:['#0a1a3a','#2a4a8a','#8ab0d8']});roofT(1480);const k=cl((t-f)/1);light(STL,()=>{WSF(540,1650,1.85,t,{p:'knees',m:t>f?'anger':'sad',tear:1,yell:t>f&&k<.8})});cubeC(560,1290,.62,t,k);if(k>0&&k<.3)flash(1-k*3)}],
 [d-.12,u=>{cityN(t,{sky:['#0a1a3a','#2a4a8a','#8ab0d8']});roofT(1480);light(STL,()=>{CAMQ(400,1650,1.6,t,{p:'reach',m:'sad',shield:0,hands:['relax','open']});al(1-cl(u/.9),()=>WSF(840,1650,1.6,t,{p:'walk',m:'sad'}))});for(let i=0;i<20;i++){const v=cl(u/1.4);circ(840+(rnd(i)-.5)*300,1000+(rnd(i+3)-.5)*600-v*140,12*(1-v),'#bfeeff')}}]]);
 LB('จำได้แล้ว',t,at(13,'ไหลกลับ')-.05,b-.12,ORA,175);LB('ทุกคนที่เคยฆ่า',t,at(13,'เขาเคย')-.05,c-.12,RDD,145);LB('จนแตก!',t,at(13,'จนแตก')-.05,d-.12,NVY,190)},
// 14 making it right
t=>{const b=at(14,'เขาออก'),c=at(14,'ข้าง');
 SHO(t,[[0,u=>{memR(t);light(STL,()=>BKM(540,1650,1.9,t,{p:'sad',m:'sad'}))}],
 [b-.12,u=>{sky(['#3a3428','#6a5c40']);at0(540,940,1,()=>{cel('M-350 -450 H350 V450 H-350 Z','#f4ecd8',{l:12,sx:10});for(let i=0;i<6;i++){path(`M-270 ${-330+i*130} H${190-(i%3)*60}`,null,'#8a8a94',16);if(u>.5+i*.4){path(`M-290 ${-330+i*130} H${210-(i%3)*60}`,null,'#d8202c',11);path(`M240 ${-340+i*130} l20 24 l42 -54`,null,'#3a9a5a',14)}}},.03);light(WRM,()=>BKM(850,1760,1.25,t,{p:'talk',m:'',flip:1,hands:['relax','point']}))}],
 [c-.12,u=>{const f=at(14,'อดีตสาย');cityN(t,{sky:['#1a0a1a','#6a1a34','#e86a4a']});roofT(1500);light(RDL,()=>{if(t<f+.6)WDQ(540,1650,1.95,t,{p:'hips',m:'smirk'});else{BKM(300,1650,1.7,t,{p:'stand',m:'sad'});WDQ(770,1650,1.65,t,{p:'reach',m:'smile',flip:1,hands:['relax','open']})}})}]]);
 LB('ตามแก้ทีละเรื่อง',t,at(14,'ทีละเรื่อง')-.05,c-.12,GRN,135);LB('แบล็กวิโดว์',t,at(14,'แบล็ก')-.05,at(14,'อดีตสาย')+.4,'#1c1c26',165);LB('เคยเป็นอาวุธเหมือนกัน',t,at(14,'เป็นอาวุธ')-.05,99,PUR,112)},
// 15 the shield
t=>{const b=at(15,'ทั้งโลก'),c=at(15,'คนที่');
 SHO(t,[[0,u=>{const f=at(15,'ถูกยิง');sky(['#3a4a6a','#8a8ab0','#d8c8c8']);for(let i=0;i<5;i++)cel(`M${i*240-10} 560 H${i*240+80} V1240 H${i*240-10} Z`,'#d8d4dc',{l:8,sx:18});cel('M-60 480 H1140 V570 H-60 Z','#c8c4d0',{l:9});for(let i=0;i<5;i++)cel(`M-60 ${1230+i*46} H1140 V${1280+i*46} H-60 Z`,['#d0ccd8','#c4c0ce'][i%2],{l:6,rim:0});light(STL,()=>CAMQ(540,1640,1.75,t,{p:t>f?'hurt':'walk',m:t>f?'shock':'',shield:t>f?0:1}));if(t>f)shldC(mix(420,240,cl(t-f)),1690,76);if(t>f&&t<f+.35)flash(1-(t-f)/.35)}],
 [b-.12,u=>{memR(t);light(STL,()=>{for(const[i,X]of[[0,130],[1,370],[2,710],[3,950]])CWD[i](X,1690,1.3,t+i,{p:'sad',m:'sad',tear:i%2})});at0(540,860,1.15,()=>{cel('M-300 -210 H300 V210 H-300 Z','#2a2a34',{l:12});g.fillStyle='#e8ecf4';g.fillRect(-272,-184,544,368);light(STL,()=>{g.save();g.beginPath();g.rect(-272,-184,544,368);g.clip();CLQ(CAMQ,0,20,1.35,t,{m:'smile',shield:0});g.restore()});path('M-272 60 L-120 184 M272 60 L120 184',null,'#17131c',26)})}],
 [c-.12,u=>{sky(['#1a1a34','#4a3a5a','#e89a6a']);glow(540,1050,520,'255,230,170',.6);const k=es((u-.5)/1.2);light(WRM,()=>BKM(540,1650,1.75,t,{p:'plead',m:'sad'}));shldC(540,mix(1620,1290,k),170)}]]);
 LB('ถูกยิง!',t,at(15,'ถูกยิง')-.05,b-.12,RDD,195);LB('ใครจะถือโล่?',t,at(15,'หยิบโล่')-.05,99,NVY,155)},
// 16 the new captain
t=>{const b=at(16,'แค่ไม่'),c=at(16,'และวันที่'),d=at(16,'นายเก็บ');
 SHO(t,[[0,u=>{sky(['#2a2a44','#5a4a6a','#c89a8a']);light(STL,()=>CLQ(BKM,540,900,2.5,t,{m:'sad'}))}],
 [b-.12,u=>{cityN(t,{sky:['#0a1a4a','#3a5ab0','#ffd0a0']});rays(540,1000,t,'255,255,255',.12);light(NT,()=>BCP(540,1650,1.95,t,{p:'proud',m:'',hands:['fist','fist']}))}],
 [c-.12,u=>{sky(['#ffb07a','#ffd8a0','#fff0d8']);circ(540,560,130,'#fff8e0');glow(540,560,360,'255,240,190',.7);path('M-60 1330 Q540 1240 1140 1340 V2000 H-60 Z','#8a9a6a');light(WRM,()=>{STP(280,1650,1.7,t,{p:t>d-.3?'reach':'talk',m:'smile',hands:['relax','open']});BCP(780,1650,1.65,t,{p:'stand',m:t>d?'smile':'shock',flip:1})})}]]);
 LB('กัปตันคนใหม่',t,b+.1,c-.12,NVY,145);LB('"เก็บไว้เถอะ"',t,at(16,'นายเก็บ')-.05,99,ORA,150)},
// 17 tomorrow
t=>{const b=at(17,'แต่คน'),c=at(17,'ยังมี');
 SHO(t,[[0,u=>{sky(['#0a1420','#2a4a6a','#8ab0c8']);for(let i=0;i<40;i++){const v=(t*.22+rnd(i))%1;circ(rnd(i+4)*1100+Math.sin(t+i)*30,v*1950,3+rnd(i)*6,'rgba(255,255,255,.8)')}g.fillStyle='#d8ecf8';g.fillRect(-60,1440,1200,700);light(STL,()=>{al(.4,()=>WSO(800,1600,1.75,t,{p:'stand',noshadow:1}));BKM(360,1650,1.65,t,{p:'sad',m:'sad'})})}],
 [b-.12,u=>{sky(['#2a2a54','#8a6a9a','#ffc8a0']);light(WRM,()=>CLQ(BKM,540,900,2.5,t,{m:u>1?'smile':'',look:-.4}))}],
 [c-.12,u=>{sky(['#ff9a6a','#ffd08a','#fff4d0']);const y=mix(1250,820,es(u/2.6));glow(540,y,560,'255,245,190',.9);circ(540,y,150,'#fffbe8');rays(540,y,t*.5,'255,255,255',.22);path('M-60 1330 Q300 1230 620 1320 T1140 1290 V2000 H-60 Z','#6a8a6a');path('M480 1310 Q560 1500 380 2000 H760 Q700 1500 600 1310 Z','#e8d0a0',IK,7);light(WRM,()=>BKM(540,1630,mix(1.6,1.35,es(u/3)),t,{p:'walk',m:'smile'}))}]]);
 LB('ลบไม่ได้',t,at(17,'ลบไม่')-.05,b-.12,NVY,180);LB('วันพรุ่งนี้',t,at(17,'วันพรุ่ง')-.05,99,ORA,175)},
