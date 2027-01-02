const S=[
// 1 do not make him angry
t=>{const b=at(1,'แต่มี'),c=at(1,'พวกเขาหลอก'),d=at(1,'ไปทิ้ง');
 SHO(t,[[0,u=>{sky(['#0a1a0a','#1a5a1a','#7ae04a']);rays(540,860,t,'200,255,150',.16);const k=1+.05*Math.sin(t*22)*cl(1.2-u);light(RDL,()=>CLQ(HLK,540,820,2.6*k,t,{m:'anger',yell:u<1.3,look:0}));if(u<.5)flash(.5-u)}],
 [b-.12,u=>{secR(t);light(LBT,()=>{IRQ(180,1560,1.35,t,{p:'proud'});DSR(420,1500,1.35,t,{p:'proud'});RDR(680,1500,1.35,t,{p:'hips',flip:1});BBL(910,1560,1.35,t,{p:'proud',flip:1})})}],
 [c-.12,u=>{secR(t);light(LBT,()=>{HLK(600,1650,1.5,t,{p:'stand',m:'',hands:['relax','relax']});RDR(210,1650,1.4,t,{p:'reach',m:'smile',hands:['relax','point']})});at0(880,800,.8,()=>shipQ(0,0,1,t,.1,0))}],
 [d-.12,u=>{spaceQ(t);at0(190,1500,1,()=>{glow(0,0,430,'90,170,255',.5);circ(0,0,330,IK);circ(0,0,318,'#2a7ad8');for(const[a,b,r]of[[-90,-120,110],[90,40,130],[-150,110,70]])ell(a,b,r,r*.7,'#5ac86a')});const k=es(u/2);light(NT,()=>shipQ(mix(420,800,k),mix(1100,480,k),mix(1.15,.6,k),t,.55,1,()=>CLQ(HLK,0,-95,.34,t,{m:'anger'})))}]]);
 LB('อย่าทำให้เขาโกรธ!',t,.05,at(1,'คำเตือน')-.1,GRN,128);LB('หลอกฮัลค์?!',t,at(1,'หลอก')-.05,d-.12,PUR,155);LB('ทิ้งนอกโลก!',t,at(1,'ไปทิ้ง')-.05,99,RDD,155)},
// 2 title
t=>{const b=at(2,'ยักษ์เขียว'),c=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#2a0a4a','#7a2a9a','#e86ac8']);rays(540,940,t,'255,220,255',.12);const k=eoo(u/.4);light(NT,()=>HLK(540,mix(1100,1660,k),1.75,t,{p:k<1?'shout':'loom',m:'anger'}));if(k>=1)crakG(540,1690,cl((u-.4)*4),'#2a0a3a',7)}],
 [b-.12,u=>{cityN(t,{sky:['#0a1a2a','#1a5a4a','#8ae06a']});light(NT,()=>{HLK(540,1620,1.7,t,{m:'anger'});for(const[i,X]of[[0,120],[1,960]])CWD[i](X,1700,1.1,t+i,{p:'run',m:'fear',yell:1,flip:i==0})})}],
 [c-.12,u=>{sky(['#7ae04a','#2aa86a','#1a5a8a']);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');[[60,540,460,540,-.03,['#6a7084','#c8ccd8'],()=>CLQ(HKY,290,790,1.05,t,{m:'anger'})],[560,570,460,510,.03,['#8a3a1a','#ffb04a'],()=>CLQ(HKA,790,810,1.0,t,{crown:1,m:'smirk'})],[90,1110,920,310,0,['#e8f0f8','#8ab0d8'],()=>CLQ(BNR,540,1230,1.25,t,{m:'sad'})]].forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(DY,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})}]]);
 LB('ฮัลค์',t,at(2,'ฮัลค์')-.05,b-.12,GRN,230);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 gamma bomb
t=>{const b=at(3,'เขาสร้าง'),c=at(3,'วันทดสอบ'),d=at(3,'วิ่งไป'),e=at(3,'แต่ตัว');
 SHO(t,[[0,u=>{labR(t);light(DY,()=>BNR(540,1650,1.95,t,{p:'talk',m:'smile',hands:['relax','open']}))}],
 [b-.12,u=>{desD(t);light(WRM,()=>{bombT(760,1190,1.35,t);BNR(290,1640,1.55,t,{p:'proud',m:''});})}],
 [c-.12,u=>{desD(t,{sky:['#e8a05a','#ffd08a','#fff0c0']});const f=at(3,'หลงเข้า');light(WRM,()=>{al(1,()=>bombT(880,1120,.75,t));RIK(mix(-60,470,es((u)/1.8)),1640,1.75,t,{p:u<1.8?'walk':'stand',m:u>1.9?'':'smile',look:u>1.9?1:0})})}],
 [d-.12,u=>{const f=at(3,'ผลัก'),k=es((t-f)/.6);desD(t,{sky:['#e8a05a','#ffd08a','#fff0c0']});g.fillStyle='#5a3424';ell(850,1700,260,70,'#5a3424');light(WRM,()=>{RIK(mix(620,840,k),mix(1640,1790,k),1.4,t,{p:'hurt',m:'shock',flip:1,a:1-cl((k-.6)*2)});BNR(mix(130,440,es(u/(f-d+.2))),1640,1.7,t,{p:t<f?'run':'reach',m:'shock',yell:1,hands:['open','open']})})}],
 [e-.12,u=>{sky(['#0a2a0a','#3aa82a','#e8ffb0']);rays(540,900,t,'240,255,200',.35);gamG(540,980,420,t);light({sh:'#0a2a0a',k:.8,rim:'#d8ff9a',x:1},()=>BNR(540,1650,1.9,t,{p:'hurt',m:'shock',yell:1,hands:['open','open']}));if(u<.6)flash(1-u/.6)}]]);
 LB('ระเบิดแกมมา',t,at(3,'ระเบิด')-.05,c-.12,GRN,150);LB('หลบไม่ทัน!',t,at(3,'หลบ')-.05,99,RDD,160)},
// 4 grey
t=>{const b=at(4,'รู้ไหม'),c=at(4,'แล้วถึง');
 SHO(t,[[0,u=>{sky(['#0a0a24','#2a2a5a','#5a6a9a']);moonC(800,460,100);g.fillStyle='#1a1a34';g.fillRect(-60,1400,1200,700);const f=at(4,'กลายเป็น'),k=eoo((t-f+.2)/.7);light(NT,()=>{t<f-.2?BNR(540+Math.sin(t*40)*5,1650,1.8,t,{p:'hurt',m:'shock',yell:1,hands:['claw','claw']}):HKY(540,1660,mix(1.1,1.75,k),t,{p:'shout',m:'anger',yell:1})});if(t>f-.2&&k<1)flash(1-k)}],
 [b-.12,u=>{sky(['#3a4054','#7a8094','#c8ccd8']);rays(540,900,t,'255,255,255',.14);light(STL,()=>CLQ(HKY,540,900,2.3,t,{m:'anger'}));}],
 [c-.12,u=>{const k=es((u-.1)/1.1);sky(['#1a4a1a','#4aa83a','#d8ff9a']);rays(540,900,t,'255,255,255',.16);light(DY,()=>{HKY(540,1650,1.75,t,{p:'proud',m:'smirk'});g.save();g.beginPath();g.rect(-60,1900-k*1900,1200,2000);g.clip();sky(['#1a4a1a','#4aa83a','#d8ff9a']);HLK(540,1650,1.75,t,{p:'proud',m:'smirk'});g.restore()})}]]);
 LB('กลายเป็นยักษ์!',t,at(4,'กลายเป็น')-.05,b-.12,PUR,140);LB('ตอนแรกสีเทา!',t,at(4,'ไม่ได้')-.05,c-.12,'#4a5068',145);LB('แล้วค่อยเขียว',t,c+.15,99,GRN,145)},
// 5 the child
t=>{const b=at(5,'ตอนเด็ก'),c=at(5,'แล้ววันหนึ่ง'),d=at(5,'เด็กคน');
 SHO(t,[[0,u=>{sky(['#0a1a10','#1a4a2a','#5a9a4a']);light(NT,()=>{al(.45,()=>CLQ(HLK,540,640,2.2,t,{m:'anger'}));BNR(540,1660,1.6,t,{p:'sad',m:'sad'})})}],
 [b-.12,u=>{manorR(t);veil1(.25,'20,0,20');light(RDL,()=>{BFA(700,1650,1.75,t,{p:'shout',m:'anger',yell:1,flip:1,hands:['fist','fist']});BYG(260,1660,1.5,t,{p:'plead',m:'fear'})})}],
 [c-.12,u=>{sky(['#14142a','#2a2a4a','#5a4a6a']);for(let i=0;i<30;i++){const v=(t*1.5+rnd(i))%1;path(`M${rnd(i+3)*1200-40} ${v*1900-60} l-10 60`,null,'rgba(200,220,255,.3)',4)}const f=at(5,'ด้วย');light(STL,()=>{al(1-es((u-.8)/1.4)*.95,()=>BMM(700,1600,1.6,t,{p:'reach',m:'sad',flip:1,noshadow:1}));BYG(290,1650,1.6,t,{p:'reach',m:'sad',tear:1,hands:['relax','open']});if(t>f)al(cl((t-f)/.6)*.55,()=>light({sh:'#05050f',k:1,rim:'#e04a4a',x:1},()=>BFA(860,1660,2.1,t,{p:'loom',m:'evil',flip:1,noshadow:1})))})}],
 [d-.12,u=>{sky(['#0a0a14','#1a2a24','#2a4a34']);const p=.5+.5*Math.sin(t*4.5);glow(540,1250,300+p*120,'120,255,80',.35+p*.3);light(STL,()=>{BYG(540,1700,2.3,t,{p:'knees',m:'sad',shut:u>1.2,front:()=>al(.5+p*.5,()=>at0(0,-190,1,()=>heartQ(0,0,.9+p*.2,'#6ae03a')))})})}]]);
 LB('พ่อ',t,at(5,'พ่อของ')-.05,c-.12,'#5a1a2a',220);LB('แม่จากไป',t,at(5,'แม่ก็')-.05,at(5,'ด้วย')-.1,NVY,165);LB('เก็บไว้ข้างใน',t,at(5,'เก็บทุก')-.05,99,GRN,145)},
// 6 anger grows, wants quiet
t=>{const b=at(6,'ยิ่งโกรธ'),c=at(6,'ทั้งที่'),d=at(6,'อยากอยู่');
 SHO(t,[[0,u=>{sky(['#0a1a10','#1a4a2a','#8ae05a']);const k=es(cl((u-.6)/1.2));light(NT,()=>halfsQ(540,950,k,()=>CLQ(BNR,540,950,2.2,t,{m:'sad'}),()=>CLQ(HLK,540,950,1.9,t,{m:'anger'})))}],
 [b-.12,u=>{const n=t<at(6,'ยิ่งแข็ง')?0:t<at(6,'ไม่มีเพดาน')?1:2;sky([['#1a5a2a','#7ad04a'],['#5a5a0a','#ffc83a'],['#5a0a0a','#ff6a2a']][n]);rays(540,1000,t,'255,255,200',.14+n*.07);light(WRM,()=>HLK(540,1660,1.3+n*.28,t,{p:n==2?'shout':'loom',m:'anger',yell:n==2}));at0(890,1300,1,()=>{for(let i=0;i<8;i++){rr(-34,-i*74,68,60,10,i<(n+1)*2.7?['#7ad04a','#ffc83a','#ff5a2a'][Math.min(2,Math.floor(i/2.7))]:'rgba(0,0,0,.35)');}})}],
 [c-.12,u=>{sky(['#7ac8e8','#c8ecf0','#fff0d0']);for(let i=0;i<4;i++)ell((i*330+t*14)%1500-200,340+(i%3)*110,180,44,'rgba(255,255,255,.8)');path('M-60 1200 Q300 1060 620 1180 T1140 1130 V2000 H-60 Z','#7ac05a');light(DY,()=>HLK(540,1660,1.7,t,{p:'stand',m:'sad',hands:['relax','relax'],tilt:.1}))}],
 [d-.12,u=>{sky(['#3a2a7a','#e87a8a','#ffd89a']);circ(760,860,110,'#fff0c0');glow(760,860,300,'255,230,160',.7);path('M-60 1200 Q300 1060 620 1180 T1140 1130 V2000 H-60 Z','#3a5a5a');path('M-60 1330 Q540 1250 1140 1330 V2000 H-60 Z','#4a8ac0');for(let i=0;i<7;i++)path(`M${(i*190+t*30)%1300-100} ${1400+i%4*70} h110`,null,'rgba(255,255,255,.4)',6);path('M120 1500 Q540 1430 960 1500 V2000 H120 Z','#3a4a3a');light(WRM,()=>HLK(540,1560,1.35,t,{p:'knees',m:'smile',shut:1,hands:['relax','relax']}))}]]);
 LB('ยิ่งโกรธ ยิ่งแกร่ง',t,b,c-.12,RDD,130);LB('ขอแค่...เงียบ ๆ',t,at(6,'เงียบ')-.05,99,NVY,140)},
