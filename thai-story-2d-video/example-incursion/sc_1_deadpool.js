const S=[
// 1 he knows
t=>{const b=at(1,'แถมยัง'),c=at(1,'เขาเลย');
 SHO(t,[[0,u=>{pagQ(t);const f=at(1,'อยู่ในการ์');light(DY,()=>DPL(540,mix(1900,1700,eoo(u/.4)),1.9,t,{p:t<f?'hips':'talk',m:t<f?'':'shock',talk:t>f,hands:['relax','open'],look:t<f?0:Math.sin(t*3)}));}],
 [b-.12,u=>{comicP(t,'#ffb03a','#e8402a');const k=eoo(u/.5);light(DY,()=>CLQ(DPL,540,mix(1500,900,k),mix(1.9,2.9,k),t,{m:u>1.9?'shock':'',look:Math.sin(t*1.4)*.3,p:'guard'}))}],
 [c-.12,u=>{comicP(t,'#ff7ab0','#ffe07a');rays(540,1000,t,'255,255,255',.2);const w=Math.sin(t*11)*46;light(DY,()=>DPL(540,1650,1.9,t,{p:'talk',m:'joy',talk:1,hands:['relax','open'],q:{h:[[-104,-206],[190+w,-560]]}}))}]]);
 LB('อยู่ในการ์ตูน?!',t,at(1,'อยู่ในการ์')-.05,b-.12,RDD,140);LB('มองคุณอยู่',t,at(1,'มองเขา')-.05,c-.12,NVY,165);LB('หวัดดี!',t,at(1,'โบกมือ')-.05,99,MAG,195)},
// 2 title
t=>{const b=at(2,'นักฆ่า'),c=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#1a0a14','#6a0a1a','#e8303a']);rays(540,940,t,'255,180,160',.14);const k=eoo(u/.4);light(RDL,()=>DPL(540,mix(1200,1660,k),1.95,t,{p:'guard',m:'evil',hands:['fist','fist'],hold:(i,x,y,a,tt,fr)=>{if(fr)katN(x,y,i?.5:-.5,.82)}}))}],
 [b-.12,u=>{cityN(t);const f=at(2,'ฆ่ายังไง'),h=t>f;light(NT,()=>DPL(540,1650,1.9,t,{p:h?'hips':'talk',m:h?'joy':'',talk:1,hands:['relax','open']}));if(h)for(const[i,X,Y,A]of[[0,360,1140,-1.1],[1,720,1080,1.2],[2,660,1330,1.7]]){const k=since(t,f+i*.14);k>0&&at0(X,Y,k,()=>{path('M0 0 L0 -170',null,IK,15);path('M0 0 L0 -170',null,'#a87a4a',8);path('M-20 -170 L0 -130 L20 -170 L20 -214 L0 -178 L-20 -214 Z','#ff5a4a',IK,5)},A)}}],
 [c-.12,u=>{comicP(t,'#ffb03a','#c8308a');[[60,540,460,540,-.03,['#8a9ab0','#dfe8f0'],()=>CLQ(WDS,290,790,1.4,t,{m:'sad'})],[560,570,460,510,.03,['#2a1a4a','#8a5ac0'],()=>CLQ(DTHQ,790,790,1.3,t,{m:'smile'})],[90,1110,920,310,0,['#e8404a','#ffb04a'],()=>CLQ(DPL,540,1240,1.4,t,{m:'joy'})]].forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})}]]);
 LB('เดดพูล',t,at(2,'เดดพูล')-.05,b-.12,RDD,200);LB('ฆ่าไม่ตาย!',t,at(2,'ฆ่ายังไง')-.05,c-.12,NVY,170);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 Wade
t=>{const b=at(3,'จนวัน'),c=at(3,'เขาเลยทิ้ง'),d=at(3,'เพราะไม่');
 SHO(t,[[0,u=>{desD(t,{sky:['#c86a3a','#ffb86a','#ffe8b0']});light(WRM,()=>WDE(540,1650,1.95,t,{p:'proud',m:'smirk',hands:['fist','fist']}))}],
 [b-.12,u=>{hosQ(t);const f=at(3,'เป็นมะเร็ง');light(STL,()=>{DCT(230,1640,1.55,t,{p:'talk',m:'sad',hands:['relax','relax']});WDE(740,1650,1.75,t,{p:t<f?'stand':'sad',m:t<f?'':'sad',flip:1})});if(t>f)veil1(.25*cl((t-f)/.6),'10,10,40')}],
 [c-.12,u=>{clubR(t);const k=es((u-.8)/2);light(RDL,()=>{VNS(330,1650,1.75,t,{p:'reach',m:'sad',tear:u>1,hands:['relax','open']});WDE(mix(700,860,k),1650,1.75,t,{p:u>.8?'walk':'stand',m:'sad'})})}],
 [d-.12,u=>{sky(['#14142a','#2a2a4a','#5a4a6a']);for(let i=0;i<34;i++){const v=(t*1.6+rnd(i))%1;path(`M${rnd(i+3)*1200-40} ${v*1900-60} l-12 66`,null,'rgba(200,220,255,.35)',4)}g.fillStyle='#22223a';g.fillRect(-60,1420,1200,700);light(STL,()=>WDE(540,1650,1.85,t,{p:'knees',m:'sad',tear:1,shut:u>1.4}))}]]);
 LB('เวด วิลสัน',t,at(3,'เวด')-.05,b-.12,GRN,170);LB('มะเร็งระยะสุดท้าย',t,at(3,'เป็นมะเร็ง')-.05,c-.12,NVY,125);LB('วาเนสซ่า',t,at(3,'วาเนสซ่า')-.05,d-.12,PUR,170)},
// 4 the offer
t=>{const b=at(4,'เราจะ'),c=at(4,'เวดไม่');
 SHO(t,[[0,u=>{sky(['#0a0c14','#1a2430','#3a4a54']);glow(540,700,460,'150,220,200',.3);light(CHL,()=>{for(const[X,s]of[[250,1.7],[830,1.7]])light({sh:'#05070c',k:.85,rim:'#8adcc8',x:1},()=>DCT(X,1650,s,t+X,{p:'stand',flip:X>500}));const k=since(u,.6);if(k>0)at0(540,980,k,()=>{cel('M-140 -190 H140 V190 H-140 Z','#e8dcc0',{l:10,sx:16});cel('M-80 -120 L-40 -70 L80 -120 L40 -30 L90 80 L0 20 L-90 80 L-40 -30 Z','#c8242e',{l:7});for(let i=0;i<2;i++)path(`M-90 ${120+i*34} H${90-i*40}`,null,'#8a7a5a',9)},.05)})}],
 [b-.12,u=>{labT(t);light(LBT,()=>{WDE(250,1650,1.55,t,{p:'stand',m:'shock'});DCT(850,1650,1.55,t,{p:'talk',m:'evil',flip:1,hands:['relax','open']})});const p=1+.06*Math.sin(t*6);at0(540,960,p,()=>{glow(0,0,230,'120,255,160',.8);cel('M-34 -110 H34 V-34 H110 V34 H34 V110 H-34 V34 H-110 V-34 H-34 Z','#5ae88a',{l:11,sx:12})})}],
 [c-.12,u=>{labT(t);light(LBT,()=>WDE(540,1650,1.95,t,{p:'proud',m:u>1.6?'smirk':'',hands:['fist','fist']}));if(t>at(4,'ตกลง'))glow(540,900,700,'160,255,190',.35)}]]);
 LB('เวพอนเอ็กซ์',t,at(4,'เวพอน')-.05,b-.12,'#3a4a54',150);LB('พลังรักษาตัวเอง',t,at(4,'พลังรักษา')-.05,c-.12,GRN,130);LB('ตกลง!',t,at(4,'ตกลง')-.05,99,ORA,200)},
// 5 it worked too well
t=>{const b=at(5,'ได้ผลเกิน'),c=at(5,'เซลล์ดี'),d=at(5,'ผิวของ');
 SHO(t,[[0,u=>{labT(t);tankG(540,1500,1.35,t,()=>{});light(LBT,()=>WPT(540,1500,1.35,t,{p:'stand',m:'',shut:1,noshadow:1}));glow(540,1000,500,'120,255,160',.35)}],
 [b-.12,u=>{sky(['#2a0a2a','#6a1a3a','#c83a5a']);for(let i=0;i<22;i++){const A=i*2.4,r=80+i*32+Math.sin(t+i)*14;cel2(540+Math.cos(A+t*.1)*r,960+Math.sin(A+t*.1)*r*1.25,56+rnd(i)*22,t,i%2,i)}}],
 [c-.12,u=>{sky(['#ff8a6a','#c83a6a','#3a1a5a']);rays(540,980,t,'255,255,255',.14);const h=Math.sin(t*7)*46;cel2(330+h,980,200,t,0,1);cel2(760-h,980,200,t,1,2);if(Math.abs(h)>38)at0(545,960,1,()=>{const p=[];for(let i=0;i<16;i++){const A=i*.3927,r=i%2?70:150;p.push([Math.cos(A)*r,Math.sin(A)*r])}poly(p,'#fff3b0')})}],
 [d-.12,u=>{celD(t);const f=at(5,'ใจ');light(CHL,()=>WPT(540,1650,1.95,t,{p:t<f?'plead':'crouch',m:t<f?'shock':'sad',look:t<f?-1:0}))}]]);
 LB('ได้ผลเกินไป!',t,b,c-.12,GRN,150);LB('สู้กันทั้งวัน',t,at(5,'สู้กัน')-.05,d-.12,PUR,155);LB('แผลทั้งตัว',t,at(5,'แผลทั้ง')-.05,99,RDD,165)},
// 6 the betting pool
t=>{const b=at(6,'ที่นั่น'),c=at(6,'พวกผู้คุม'),d=at(6,'วงพนันนั้น');
 SHO(t,[[0,u=>{celD(t);light(CHL,()=>WPT(540,1640,1.8,t,{p:'sad',m:'tired'}));for(let i=0;i<8;i++){cel(`M${i*150-10} -60 H${i*150+26} V2000 H${i*150-10} Z`,'#5a6a70',{l:7,sx:8})}}],
 [b-.12,u=>{celD(t);light(CHL,()=>AJX(540,1650,1.95,t,{p:'hips',m:'evil'}))}],
 [c-.12,u=>{celD(t);cel('M150 480 H930 V1180 H150 Z','#2a4a3a',{l:14,sx:24});txt('ใครตายก่อน?',540,600,104,'#f4f0e0','center');for(let i=0;i<4;i++){const y=680+i*118;circ(260,y+30,40,IK);circ(260,y+30,33,['#e8c0a0','#d89a88','#a87a5a','#c8a890'][i]);for(const q of[-1,1])circ(260+q*12,y+26,5,IK);path(`M246 ${y+46} q14 -10 28 0`,null,IK,4);for(let k=0;k<5;k++)if(u>.3+i*.2+k*.13&&k<[3,5,2,4][i])path(`M${360+k*70} ${y+4} v54`,null,'#ffdd7a',10)}light(CHL,()=>{AJX(210,1720,1.15,t,{p:'proud',m:'smirk'});AJX(900,1720,1.15,t+1,{p:'talk',m:'evil',flip:1})})}],
 [d-.12,u=>{sky(['#0a0a0c','#2a1014','#6a141c']);light(RDL,()=>CLQ(WPT,540,940,2.4,t,{m:u>1?'smirk':''}))}]]);
 LB('เอแจ็กซ์',t,at(6,'เอแจ็กซ์')-.05,c-.12,'#3a4a54',180);LB('"เดดพูล"',t,at(6,'เดดพูล')-.05,99,RDD,200)},
