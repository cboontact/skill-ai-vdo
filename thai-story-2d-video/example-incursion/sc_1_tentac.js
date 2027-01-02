const S=[
// 1 be him
t=>{const b=at(1,'จนวันที่'),c=at(1,'ในเมื่อ'),d=at(1,'ก็เป็น');
 SHO(t,[[0,u=>{cityN(t);roofT(1500);light(NT,()=>{OCTQ(330,1660,1.5,t,{p:'hurt',ar:'down',m:'shock'});SPK(790,1660,1.6,t,{p:'punch',flip:1})})}],
 [b-.12,u=>{hspQ(t);light(CHL,()=>bdK(540,1300,1.15,t,OCD,{m:u>1?'evil':'tired',shut:u<.7}))}],
 [c-.12,u=>{sky(['#0c1a14','#1f5a34','#b8d84a']);light(OCL,()=>CLQ(OCTQ,540,950,2.3,t,{m:'evil',ar:'up'}))}],
 [d-.12,u=>{const k=es(cl(u/.9));sky(['#1a0a1a','#8a1a2a','#ffb04a']);rays(540,950,t*2,'255,220,180',.3);light(RDL,()=>halfsQ(540,950,k,()=>CLQ(SUPQ,540,950,2.3,t,{}),()=>CLQ(OCTQ,540,950,2.3,t,{m:'evil',ar:'up'})))}]]);
 LB('แพ้มาทั้งชีวิต',t,at(1,'มาทั้งชีวิต')-.05,b-.12,NVY,155);LB('เป็นซะเลย!',t,at(1,'ซะเลย')-.3,99,RDD,175)},
// 2 title
t=>{const b=at(2,'ที่ไม่เคย'),c=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#0c2a1a','#2f8a4a','#f0c84a']);rays(540,950,t*1.5,'255,240,180',.28);light(OCL,()=>OCTQ(540,mix(2400,1760,eoo(u/.5)),1.9,t,{p:'hips',m:'evil',ar:'up'}))}],
 [b-.12,u=>{cityN(t,{sky:['#1a1030','#6a2a5a','#f08a4a']});light(RDL,()=>OCTQ(540,1700,1.7,t,{p:'shout',yell:1,m:'anger',ar:'grab'}));for(const q of[-1,1])carQ(540+q*400,690+Math.sin(t*3+q)*20,.8,t)}],
 [c-.12,u=>crdQ(t,u,[[60,540,460,540,-.03,['#8a1a2a','#e87a5a'],()=>CLQ(SUPQ,290,800,1.35,t,{})],[560,570,460,510,.03,['#3a5a9a','#a8c8f0'],()=>CLQ(PET,790,810,1.35,t,{m:'smile'})],[90,1110,920,310,0,['#6a3a5a','#e0a0b0'],()=>ANNQ(540,1640,1.3,t,{m:'smile'})]])]]);
 LB('ด็อกเตอร์อ็อกโตปุส',t,at(2,'ด็อกเตอร์')-.05,b-.12,GRN,128);LB('ไม่ยอมแพ้ใคร',t,at(2,'ไม่เคยยอม')-.05,c-.12,RDD,160);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 childhood
t=>{const b=at(3,'พ่อเป็น'),c=at(3,'มีแค่แม่');
 SHO(t,[[0,u=>{bedR(t);light(WRM,()=>{OC0(540,1690,1.9,t,{m:''})});for(let i=0;i<5;i++)cel(`M${700+(i%2)*12} ${1690-i*44} h220 v40 h-220 Z`,['#c8404a','#3a7ab0','#e8b03a','#5a9a5a','#8a5ab0'][i],{l:7,rim:0})}],
 [b-.12,u=>{const f=at(3,'ที่เมา');hseR(t);light(CHL,()=>{FTK(750,1680,1.8,t,{p:t>f?'shout':'hips',m:t>f?'anger':'',yell:t>f,flip:1,hands:['fist','fist']});OC0(260,1690,1.55,t,{p:'sad',m:t>f?'fear':'sad'})})}],
 [c-.12,u=>{bedR(t);light(WRM,()=>{MOMO(720,1680,1.7,t,{p:'talk',m:'smile',flip:1});OC0(330,1690,1.6,t,{m:u>2?'smile':'sad'})});if(u>1.6)glow(330,1240,260*cl((u-1.6)/.5),'255,230,150',.6)}]]);
 LB('อ็อตโต',t,at(3,'อ็อตโต')-.05,b-.12,GRN,200);LB('อ่อนแอ!',t,at(3,'อ่อนแอ')-.05,c-.12,RDD,200);LB('ใช้สมองชนะ',t,at(3,'ใช้สมอง')-.05,99,SEA,165)},
// 4 the arms
t=>{const b=at(4,'จนเป็น'),c=at(4,'แล้วสร้าง'),d=at(4,'เพื่อนร่วม');
 SHO(t,[[0,u=>{sky(['#2a2a4a','#5a4a6a','#f0c080']);light(WRM,()=>OC0(540,1660,1.7,t,{m:''}));cel('M180 1270 H900 V1330 H180 Z','#7a5234',{l:10});for(let j=0;j<2;j++)for(let i=0;i<Math.min(9,Math.floor(u*6));i++)cel(`M${200+j*520} ${1270-(i+1)*52} h180 v48 h-180 Z`,['#c8404a','#3a7ab0','#e8b03a','#5a9a5a','#8a5ab0'][(i+j)%5],{l:7,rim:0})}],
 [b-.12,u=>{labR(t);light(CHL,()=>OCS(540,1700,2,t,{p:'proud',m:'smile'}));for(let i=0;i<3;i++){g.save();g.translate(860,800);g.rotate(i*1.047+t*.4);g.strokeStyle='#fff';g.lineWidth=8;g.beginPath();g.ellipse(0,0,140,48,0,0,7);g.stroke();g.restore()}circ(860,800,24,'#ffb03a')}],
 [c-.12,u=>{labR(t);light(CHL,()=>OCTQ(330,1700,1.6,t,{p:'reach',m:'smile',ar:'grab',suit:{c:'#7a8ab0',sl:'#f2f5fa',pt:'#4a4a5a',sh:'#2a2430',sk:'#f0c8a8',fo:'#f2f5fa',head:ocH({wr:0,on:glsQ(0)}),deco:coatQ('#3a8a4a')}}));const Y=760+Math.sin(t*2)*20;glow(860,Y,150,'120,255,120',.8);cel(`M800 ${Y-80} H920 V${Y+80} H800 Z`,'#4a5a4a',{l:9});radS(860,Y,.42)}],
 [d-.12,u=>{labR(t);light(CHL,()=>{OCS(540,1740,1.7,t,{p:'sad',m:'sad'});STMQ(180,1660,1.4,t,{p:'talk',m:'joy'});CWD[1](910,1660,1.4,t,{p:'talk',m:'joy',flip:1})});haQ(480,600,t,u)}]]);
 LB('เรียนสุดชีวิต',t,at(4,'แล้วก็เรียน')-.05,b-.12,SEA,160);LB('แขนกลสี่ข้าง',t,at(4,'แขนกล')-.05,d-.12,GRN,165);LB('ฉายาล้อเลียน',t,at(4,'ล้อเขา')-.05,99,ORA,155)},
// 5 the accident
t=>{const b=at(5,'พอฟื้น'),c=at(5,'แค่คิด'),d=at(5,'แล้วคำล้อ');
 SHO(t,[[0,u=>{const f=at(5,'ก็ระเบิด');labR(t);if(t<f)light(CHL,()=>OCS(540,1700,1.8,t,{p:'reach',m:'shock'}));else{sky(['#1a3a0a','#8ad83a','#ffffd0']);rays(540,900,t*3,'240,255,180',.5);light({sh:'#143a0a',k:.5,rim:'#fff',x:1},()=>OCTQ(540,1740,1.7,t,{p:'hurt',ar:'out',yell:1}));boom(540,900,700,cl((t-f)/.9));if(t-f<.3)flash(1-(t-f)/.3)}}],
 [b-.12,u=>{hspQ(t);light(CHL,()=>OCTQ(540,1700,1.7,t,{p:'crouch',m:'shock',ar:'down',suit:{c:'#c8dce4',sl:'#c8dce4',pt:'#c8dce4',fo:'#f0c8a8',sk:'#f0c8a8',sh:'#e8e8f0',deco:()=>cel('M-92 -66 Q0 -40 92 -66 L92 -10 Q0 14 -92 -10 Z','#9aa4b8',{l:7})}}))}],
 [c-.12,u=>{sky(['#0a1a1a','#1a4a3a','#8ad08a']);const f=at(5,'มันก็ขยับ');light(OCL,()=>CLQ(OCTQ,540,990,1.75,t>f?t*2.4:0,{m:t>f?'evil':'',ar:t>f?'up':'down'}));if(t<f)for(let i=0;i<3;i++){g.strokeStyle=`rgba(138,255,176,${.7-i*.2})`;g.lineWidth=8;g.beginPath();g.arc(540,930,230+i*70+(t*90)%70,0,7);g.stroke()}}],
 [d-.12,u=>{cityN(t,{sky:['#1a0c24','#6a2a3a','#ff9a3a']});light(RDL,()=>OCTQ(540,1640,1.65,t,{p:'proud',m:'evil',ar:'up'}));light(RDL,()=>{for(const[i,X]of[[0,130],[3,420],[2,720],[1,980]])CWD[i](X+Math.sin(t+i)*20,1800,1.05,t+i*.3,{p:'run',m:i%2?'shock':'fear',flip:i==0||i==3})})}]]);
 LB('แล็บระเบิด!',t,at(5,'ก็ระเบิด')-.05,b-.12,RDD,175);LB('ติดกับตัว',t,at(5,'ติดอยู่')-.05,c-.12,ORA,180);LB('ทั้งเมืองกลัว',t,at(5,'ทั้งเมือง')-.05,99,GRN,165)},
