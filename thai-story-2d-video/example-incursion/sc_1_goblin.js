const S=[
// 1 laughter
t=>{const b=at(1,'เสียงหัวเราะ'),c=at(1,'แล้วทุกคน');
 SHO(t,[[0,u=>{sky(['#0a1a0a','#2a5a1a','#a8d83a']);rays(540,900,t*2,'200,255,120',.2);light({sh:'#0a1408',k:.6,rim:'#d8ff7a',x:1},()=>CLQ(GOB,540,960,2.2+u*.1,t,{m:'evil',talk:1}));haha(500,470,t,u,.9)}],
 [b-.12,u=>{cityN(t,{sky:['#0a0c24','#3a2a5a','#d87a3a']});light(NT,()=>GFL(GOB,mix(-200,620,eoo(u/1.4)),1130,1.35,t,{m:'evil',talk:1,hands:['open','fist']},mix(.35,-.08,cl(u/1.4))));spdL(t,'255,240,180',8)}],
 [c-.12,u=>{cityN(t,{sky:['#1a0c24','#6a2a3a','#ff9a3a']});g.fillStyle='#2a2438';g.fillRect(-60,1400,1200,700);light(RDL,()=>{for(const[i,X]of[[0,120],[1,400],[2,700],[3,980]])CWD[i](X+Math.sin(t+i)*20,1660,1.45,t+i*.3,{p:'run',m:i%2?'shock':'fear',flip:i<2})});for(let i=0;i<3;i++){const v=(t*.7+i/3)%1;v<.75?pmkB(200+i*340,500+v*800,.75,t,v*6):boom(200+i*340,1130,1.1,(v-.75)*2)}}]]);
 LB('วิ่งหนีตาย!',t,at(1,'วิ่งหนี')-.05,99,RDD,175)},
// 2 title
t=>{const b=at(2,'ศัตรู'),c=at(2,'แต่ใต้'),d=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#1a0a2a','#5a2a8a','#8ad84a']);rays(540,900,t,'220,255,160',.2);const k=eoo(u/.5);light(NT,()=>GFL(GOB,540,mix(1950,1500,k),1.7,t,{m:'evil',hands:['open','fist']}))}],
 [b-.12,u=>{cityN(t);roofT(1500);light(NT,()=>{SPD(270,1660,1.65,t,{p:'guard',hands:['fist','fist']});GFL(GOB,790,1330,1.35,t,{m:'evil',flip:1})})}],
 [c-.12,u=>{const k=es(cl((u-1)/.9));sky(['#2a4a2a','#6a8a5a','#f0d8a0']);rays(540,950,t,'255,255,220',.2);light(WRM,()=>halfsQ(540,950,k,()=>CLQ(GOB,540,950,2.2,t,{m:'evil'}),()=>CLQ(NRM,540,950,2.2,t,{m:'smile'})))}],
 [d-.12,u=>{sky(['#5a2a8a','#8a6ab0','#d8e8a0']);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');[[60,540,460,540,-.03,['#c8b070','#f0e0b0'],()=>CLQ(NRM,290,790,1.35,t,{m:''})],[560,570,460,510,.03,['#3a2a5a','#b07a9a'],()=>CLQ(GWS,790,800,1.35,t,{m:'smile'})],[90,1110,920,310,0,['#2a5a1a','#a8d83a'],()=>CLQ(GO2Q,540,1250,1.2,t,{m:'evil'})]].forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})}]]);
 LB('กรีนกอบลิน',t,at(2,'กรีน')-.05,b-.12,GRN,165);LB('พ่อของเพื่อน?!',t,at(2,'พ่อของ')-.05,d-.12,RDD,145);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 the child
t=>{const b=at(3,'ตอนเด็ก'),c=at(3,'เด็กคนนั้น'),d=at(3,'ว่าจะต้อง');
 SHO(t,[[0,u=>{offR(t);light(WRM,()=>CLQ(NRM,540,900,2.5,t,{m:''}))}],
 [b-.12,u=>{hseR(t);const f=at(3,'แล้วมาลง');light(CHL,()=>{FTR(760,1650,1.8,t,{p:t>f?'shout':'sad',m:t>f?'anger':'tired',yell:t>f,flip:1,hands:['fist','fist']});NR0(280,1660,1.65,t,{p:'sad',m:t>f?'fear':'sad'})});if(t<f)for(let i=0;i<6;i++){const v=(t*.5+i/6)%1;at0(620+rnd(i)*340,700+v*800,1,()=>{g.fillStyle='#f4ecd8';g.fillRect(-34,-44,68,88);path('M-22 -18 L-4 4 L6 -8 L24 26',null,'#d83a3a',6)},v*4+i)}}],
 [c-.12,u=>{sky(['#0a0a14','#1a1a2a','#3a3040']);light({sh:'#0a0a14',k:.6,rim:'#8ac0ff',x:1},()=>CLQ(NR0,540,820,2.5,t,{m:u<1?'sad':'anger',tear:u<1.2}))}],
 [d-.12,u=>{sky(['#2a2410','#8a7a2a','#ffe07a']);for(let i=0;i<16;i++){const v=(t*.5+rnd(i))%1;at0(rnd(i+3)*1080,v*1950,.9,()=>{circ(0,0,38,IK);circ(0,0,31,'#ffc83a');txt('$',0,18,50,'#a86a1a','center')},i)}light(WRM,()=>NR0(540,1660,2.1,t,{p:'proud',m:'anger',hands:['fist','fist']}))}]]);
 LB('นอร์แมน ออสบอร์น',t,at(3,'นอร์แมน')-.05,b-.12,GRN,122);LB('ห้ามอ่อนแอ',t,at(3,'ห้ามอ่อน')-.05,99,NVY,165)},
// 4 Oscorp
t=>{const b=at(4,'กับอาจารย์'),c=at(4,'พออยาก'),d=at(4,'เขาก็แจ้ง');
 SHO(t,[[0,u=>{sky(['#5a9ad0','#b8dcf0','#fff0d0']);for(let i=0;i<4;i++)ell((i*330+t*14)%1500-200,420+(i%3)*110,170,42,'rgba(255,255,255,.8)');const k=eoo(u/.8);at0(540,mix(2300,1700,k),1,()=>{cel('M-300 100 V-880 L0 -1040 L300 -880 V100 Z','#4a7a5a',{l:13,sx:34});for(let r=0;r<9;r++)for(let q=0;q<5;q++){g.fillStyle=(r+q)%3?'#a8e0c0':'#ffe89a';g.fillRect(-236+q*98,-690+r*88,66,56)}cel('M-260 -850 H260 V-730 H-260 Z','#2a1a3a',{l:9});txt('OSCORP',0,-758,96,'#c8ff8a','center')})}],
 [b-.12,u=>{labT(t);light(CHL,()=>{NRM(310,1650,1.7,t,{p:'talk',m:'smile',hands:['relax','open']});STMQ(780,1650,1.65,t,{p:'stand',m:'smile',flip:1})})}],
 [c-.12,u=>{offR(t,{w1:'#4a2a3a',w2:'#d86a4a',sky:['#1a1418','#3a2428','#5a3430']});light(RDL,()=>CLQ(NRM,540,900,2.6,t,{m:'evil'}))}],
 [d-.12,u=>{sky(['#2a3040','#4a5468','#7a8498']);light(STL,()=>STMQ(560,1650,1.8,t,{p:'sad',m:'sad'}));const k=eoo((u-.5)/.35);if(u>.5)for(let i=0;i<8;i++)path(`M${40+i*145} -60 V${mix(-60,1800,k)}`,null,IK,34),path(`M${40+i*145} -60 V${mix(-60,1800,k)}`,null,'#8a94a8',20);light(NT,()=>NRM(930,1780,1.35,t,{p:'proud',m:'smirk',flip:1}))}]]);
 LB('ออสคอร์ป',t,at(4,'ออสคอร์ป')-.05,c-.12,GRN,180);LB('หักหลัง!',t,at(4,'แจ้งจับ')-.05,99,RDD,185)},
// 5 the formula
t=>{const b=at(5,'น้ำยา'),c=at(5,'แต่พอ'),d=at(5,'ระเบิด');
 SHO(t,[[0,u=>{labT(t);at0(540,900,since(u,.05),()=>{cel('M-300 -330 H300 V330 H-300 Z','#e8dcb8',{l:12,sx:14});path('M-300 -330 L-230 -260',null,IK,6);txt('สูตรลับ',0,-210,120,'#8a2a2a','center');for(let i=0;i<4;i++)path(`M-230 ${-110+i*70} H${200-(i%2)*90}`,null,'#7a6a4a',12);circ(120,220,60,'#4aa84a');circ(20,240,38,'#6ad06a');path('M60 236 H70',null,IK,8)},-.05);light(CHL,()=>NRM(860,1800,1.3,t,{p:'reach',m:'smirk',flip:1}))}],
 [b-.12,u=>{sky(['#0a2a1a','#1a6a3a','#8aff9a']);rays(540,960,t,'200,255,200',.2);flskG(540,900,2.1,t,'#ffc84a')}],
 [c-.12,u=>{const f=at(5,'สีเขียว');labT(t);flskG(720,1300,1.35,t,t>f-.1?'#5aff4a':'#ffc84a');light(t>f?{sh:'#0a3a1a',k:.4,rim:'#a8ff8a',x:1}:CHL,()=>NRM(300,1650,1.75,t,{p:'talk',m:t>f?'shock':'smile',hands:['relax','open']}));if(t>f)for(let i=0;i<9;i++){const v=(t*1.3+rnd(i))%1;circ(720+(rnd(i+2)-.5)*260*v,1080-v*480,(20+rnd(i)*34)*(1-v*.4),`rgba(130,255,110,${.7*(1-v)})`)}}],
 [d-.12,u=>{sky(['#0a3a14','#3aa83a','#e8ffb0']);rays(540,900,t*3,'240,255,200',.4);for(let i=0;i<18;i++){const A=i*.35,r=(140+(i%3)*150)*eoo(u/.5);circ(540+Math.cos(A)*r,900+Math.sin(A)*r,(130+(i%4)*40)*eoo(u/.35),['#2a8a2a','#6ae04a','#c8ff7a','#1a5a2a'][i%4])}light(DRK48,()=>NRM(540,1650+u*40,1.7,t,{p:'hurt',m:'shock',hands:['open','open']}));if(u<.35)flash(1-u/.35)}]]);
 LB('แข็งแรงเกินมนุษย์',t,at(5,'แข็งแรง')-.05,c-.12,GRN,122);LB('ตูม!!',t,at(5,'ระเบิด')-.05,99,RDD,230)},
// 6 the voice inside
t=>{const b=at(6,'เขาฉลาด'),c=at(6,'แต่ข้างใน');
 SHO(t,[[0,u=>{sky(['#8ab8c8','#c8e0e4','#f0f4f0']);light(STL,()=>CLQ(NRB,540,940,2.5,t,{m:'tired',shut:u<.5}))}],
 [b-.12,u=>{sky(['#8ab8c8','#c8e0e4','#f0f4f0']);const f=at(6,'แข็งแรงกว่า');if(t>f)rays(540,950,t,'160,240,140',.35);light(STL,()=>NRB(540,1650,1.9,t,{p:'proud',m:'smirk',hands:['fist','fist']}));if(t<f)['E=mc²','√','π','∑'].forEach((s,i)=>txt(s,[210,860,190,880][i],[640,600,980,940][i]+Math.sin(t*2+i)*16,[90,130,120,130][i],'#2a6a8a','center'))}],
 [c-.12,u=>{sky(['#05100a','#143a1a','#3a7a2a']);const f=at(6,'เริ่มหัว');light({sh:'#0a1408',k:.55,rim:'#a8ff6a',x:1},()=>{al(cl((u-.4)/.8)*(.72+.12*Math.sin(t*5)),()=>CLQ(GOB,540,800,2.5,t,{m:'evil',talk:t>f}));CLQ(NRB,540,1560,1.45,t,{m:'fear'})});if(t>f-.05)haha(480,560,t,t-f+.05,.8)}]]);
 LB('ฉลาดขึ้น',t,b,at(6,'แข็งแรงกว่า')-.1,SEA,175);LB('แข็งแรงขึ้น',t,at(6,'แข็งแรงกว่า')-.05,c-.12,GRN,165);LB('อีกเสียงในหัว',t,at(6,'อีกเสียง')-.05,at(6,'เริ่มหัว')-.1,PUR,150)},
