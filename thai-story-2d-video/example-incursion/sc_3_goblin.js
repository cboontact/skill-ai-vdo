// 13 too late
t=>{const b=at(13,'แต่พอ'),c=at(13,'เขาช่วย');
 SHO(t,[[0,u=>{const f=at(13,'รับเธอ');brdQ(t);const k=cl((t-at(13,'ยิงใย')+.1)/.6);light(NT,()=>{SPD(880,1120,1.05,t,{p:'reach',noshadow:1,flip:1,hands:['fist','fist']});at0(500,mix(960,1260,eoo(u/1.4)),1,()=>GWS(0,110,.85,t,{p:'shout',shut:1,m:'',noshadow:1}),1.5)});webF(750,830,500,mix(980,1240,eoo(u/1.4)),k)}],
 [b-.12,u=>{brdQ(t,{sky:['#0a1024','#1a2444','#4a5478']});g.fillStyle='#2a2440';g.fillRect(-60,1400,1200,700);light(STL,()=>{SPUQ(600,1650,1.75,t,{p:'knees',m:'sad',tear:1});at0(370,1610,1,()=>light({x:-LIT.x},()=>GWS(0,0,1.15,t,{p:'stand',shut:1,m:'',noshadow:1})),1.5708)});for(let i=0;i<26;i++){const v=(t*.35+rnd(i))%1;path(`M${rnd(i+3)*1180-50} ${v*1900} l-6 44`,null,'rgba(200,215,255,.3)',4)}}],
 [c-.12,u=>{const f=at(13,'แต่ช่วย');if(t<f-.1){cityN(t,{sky:['#3a5a9a','#8ab0d8','#ffe0b0']});roofT(1500);light(DY,()=>{for(const[i,X]of[[0,130],[1,350],[2,740],[3,950]])CWD[i](X,1690,1.3,t+i,{p:'shout',m:'joy'});SPD(540,1650,1.6,t,{p:'proud'})})}else{sky(['#0a0e1c','#1a2238','#3a4460']);light(STL,()=>CLQ(SPUQ,540,920,2.6,t,{m:'sad',tear:1}))}}]]);
 LB('ยิงใย!',t,at(13,'ยิงใย')-.05,b-.12,NVY,200);LB('...ไม่ได้',t,at(13,'ไม่ได้')-.05,99,'#2a3048',185)},
// 14 the glider
t=>{const b=at(14,'แต่วินาที'),c=at(14,'กอบลิน'),d=at(14,'ปีเตอร์หลบ');
 SHO(t,[[0,u=>{sky(['#3a0408','#a81a1a','#ff8a4a']);rays(540,900,t*2,'255,200,150',.25);light(RDL,()=>CLQ(SPUQ,540,900,2.5,t,{m:'anger',yell:u>.4,tear:1}))}],
 [b-.12,u=>{hseR(t);light(RDL,()=>{GOB(790,1650,1.6,t,{p:'knees',m:'fear',flip:1});SPUQ(300,1650,1.75,t,{p:u<1.2?'punch':'sad',m:u<1.2?'anger':'sad',hands:['fist','fist']})})}],
 [c-.12,u=>{hseR(t);const f=at(14,'ให้พุ่ง');light(RDL,()=>{if(t<f-.1)CLQ(GOB,540,920,2.3,t,{m:'evil'});else{SPUQ(620,1650,1.75,t,{p:'stand',m:'sad'});gliQ(mix(-300,260,cl((t-f+.1)/1.5)),1130,mix(.7,1.2,cl((t-f)/1.5)),t,.12)}});if(t>f)spdL(t,'255,220,180',10)}],
 [d-.12,u=>{hseR(t);const f=at(14,'พุ่งใส่');light(RDL,()=>{if(t<f+.35){const k=eoo(cl(u/.5));at0(mix(560,300,k),mix(1650,1300,Math.sin(k*3.14)),1,()=>SPUQ(0,-YOF,1.6,t,{p:'crouch',m:'shock',noshadow:1}),k*-.7);GOB(830,1650,1.6,t,{p:'shout',m:'shock',yell:1,flip:1,hands:['open','open']});gliQ(mix(-200,700,cl((t-f+.7)/1)),1180,1.25,t,.05)}});if(t>=f+.35){const v=t-f-.35;g.fillStyle='#14060a';g.fillRect(-300,-300,1700,2600);rays(540,900,1,`160,230,90`,.35*(1-cl(v/1.4)));at0(540,mix(500,1500,cl(v/1.5)**2),2,()=>cel('M-78 34 C-92 -56 -30 -102 30 -88 C90 -122 170 -82 176 12 C150 -32 110 -42 84 -16 L78 34 Q0 -8 -78 34 Z','#6a2a9a',{l:9,sx:13}),v*1.4);if(v<.25)flash(1-v*4)}}]]);
 LB('หยุดมือ',t,at(14,'หยุดมือ')-.05,c-.12,SEA,190);LB('ข้างหลัง!',t,at(14,'จากข้าง')-.05,d-.1,RDD,180)},
// 15 Harry the second
t=>{const b=at(15,'เขาหยิบ'),c=at(15,'แล้วสูตร');
 SHO(t,[[0,u=>{const f=at(15,'แต่แฮร์');hseR(t);light(STL,()=>CLQ(HRY,540,920,t<f?2:2.5,t,{m:t<f?'shock':'sad',tear:t>f}))}],
 [b-.12,u=>{sky(['#14081a','#3a1a3a','#8ab03a']);rays(540,950,t,'220,255,150',.15);const k=es(cl((t-at(15,'กลายเป็น')+.3)/.8));light(NT,()=>halfsQ(540,950,k,()=>CLQ(HRY,540,950,2.3,t,{m:'anger'}),()=>CLQ(GO2Q,540,950,2.3,t,{m:'evil'})))}],
 [c-.12,u=>{sky(['#2a3a5a','#8a8ab0','#ffd8c0']);light(STL,()=>{HRY(560,1650,1.7,t,{p:'knees',m:'tired',shut:u>1.6});PET(230,1660,1.6,t,{p:'plead',m:'sad',tear:1})});for(let i=0;i<14;i++){const v=(t*.3+rnd(i))%1;circ(560+(rnd(i+3)-.5)*460,1500-v*1100,9*(1-v)+3,'rgba(180,255,140,.7)')}}]]);
 LB('กอบลินคนที่สอง',t,at(15,'กอบลิน')-.05,c-.12,GRN,135)},
// 16 Norman returns
t=>{const b=at(16,'เขากลับ'),c=at(16,'ยกเว้น');
 SHO(t,[[0,u=>{sky(['#05080a','#14241a','#2a4a2a']);glow(540,950,480,'120,255,90',.2+.1*Math.sin(t*5));light({sh:'#05080a',k:.7,rim:'#8aff6a',x:1},()=>CLQ(NRM,540,920,2.5,t,{m:u>1.4?'':'',shut:u<1.4}))}],
 [b-.12,u=>{offR(t,{w1:'#3a4a8a',w2:'#ffb07a'});for(let i=0;i<14;i++){const v=(t*.4+rnd(i))%1;at0(rnd(i+3)*1080,v*1950,1,()=>{g.fillStyle='#3a6a3a';g.fillRect(-46,-24,92,48);g.fillStyle='#a8d8a0';g.fillRect(-40,-18,80,36);circ(0,0,12,'#3a6a3a')},Math.sin(t+i)*.8)}light(WRM,()=>NRM(540,1650,1.95,t,{p:'proud',m:'smirk',hands:['fist','fist']}))}],
 [c-.12,u=>{offR(t,{w1:'#141838',w2:'#3a3a6a',sky:['#0a0a18','#1a1a2c','#2a2a40']});light(STL,()=>NRM(330,1660,1.6,t,{p:'sad',m:'sad'}));pstR(760,900,1.7,t,HRY,{m:'joy'},.05,'#8ab8d8');glow(760,900,330,'255,230,180',.25)}]]);
 LB('ยังไม่ตาย!',t,at(16,'ยังไม่ตาย')-.05,b-.12,GRN,175);LB('ได้ทุกอย่าง',t,at(16,'พร้อมทุก')-.05,c-.12,ORA,165);LB('ยกเว้นลูกชาย',t,at(16,'ลูกชาย')-.05,99,NVY,150)},
// 17 the thought
t=>{const b=at(17,'บางที');
 SHO(t,[[0,u=>{const k=es(cl((t-at(17,'โตมา'))/1.6));sky(['#14141c','#2a2a3a','#4a4a5a']);glow(540,700,430,'255,240,200',.35);light({sh:'#0a0a14',k:.4,rim:'#ffe8b0',x:1},()=>NR0(430,1660,1.75,t,{p:'sad',m:'sad'}));al(k*.8,()=>light({sh:'#05080a',k:.8,rim:'#8aff6a',x:1},()=>GOB(780,1650,2.05,t,{p:'guard',m:'evil',flip:1})))}],
 [b-.12,u=>{sky(['#ff9a6a','#ffd08a','#fff4d0']);glow(540,640,520,'255,245,190',.9);circ(540,640,140,'#fffbe8');rays(540,640,t*.5,'255,255,255',.22);path('M-60 1360 Q540 1280 1140 1370 V2000 H-60 Z','#6a8a6a');const k=es(u/2.4);light(WRM,()=>{NR0(mix(250,430,k),1520,1.6,t,{p:u<2.4?'walk':'sad',m:u>2.4?'smile':'sad',tear:1});SPUQ(760,1660,1.7,t,{p:u>2?'reach':'stand',m:'smile',flip:1,hands:['relax','open']})})}]]);
 LB('ยอมรับว่าเจ็บ',t,at(17,'การยอม')-.05,99,ORA,150)},
