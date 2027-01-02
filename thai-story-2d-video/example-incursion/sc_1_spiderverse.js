const S=[
// 1 the family hunt
t=>{const b=at(1,'แต่เหยื่อ'),c=at(1,'มันคือ'),d=at(1,'จากทุก');
 SHO(t,[[0,u=>{hallL(t);light(RDL,()=>{al(1,()=>{SLS(540,1560,1.55,t,{});DMS(860,1640,1.35,t,{flip:1});VRN(200,1640,1.4,t,{p:'hips',m:'smirk'});MLN(400,1690,1.6,t,{p:'stand',m:'evil'})})})}],
 [b-.12,u=>{sky(['#14040c','#4a0a20','#a8203a']);rays(540,860,t,'255,90,110',.12);light(RDL,()=>CLQ(MLN,540,870,2.5,t,{m:'evil',look:0}))}],
 [c-.12,u=>{cityN(t,{px:u*120});light(NT,()=>SWG(SPD,540,-140,760,Math.sin(t*1.8)*.3,1.35,t,{}));at0(540,930,1.5+.1*Math.sin(t*6),()=>{g.beginPath();g.arc(0,0,250,0,7);g.strokeStyle='#ff3048';g.lineWidth=12;g.stroke();path('M-310 0 H-180 M310 0 H180 M0 -310 V-180 M0 310 V180',null,'#ff3048',12)})}],
 [d-.12,u=>{webW(t);const Q=[[MLS,270,690,'255,60,90'],[GWN,810,690,'255,120,200'],[NOR,190,1050,'200,200,220'],[SPD,540,1080,'255,220,120'],[HAM,890,1050,'255,160,180'],[IND,300,1430,'255,190,80'],[SLK,790,1430,'120,220,255']];Q.forEach(([F,X,Y,c],i)=>{const k=since(u,.05+i*.09);k>0&&at0(X,Y,k,()=>hexP(0,0,i==3?190:160,t+i,()=>{g.fillStyle=['#3a1a4a','#1a4a6a','#2a2a34','#2a3a8a','#8a3a5a','#8a4a1a','#1a5a5a'][i];g.fillRect(-220,-220,440,440);light(NT,()=>F==HAM?HAM(0,390,1.25,t,{noshadow:1}):CLQ(F,0,-50,1.15,t+i,{p:'guard'}))},c))})}]]);
 LB('ไม่ใช่สัตว์',t,at(1,'ไม่ใช่')-.05,c-.12,RDD,150);LB('ทุกจักรวาล!',t,at(1,'ทุกจักร')-.05,99,PUR,140)},
// 2 title
t=>{const b=at(2,'ศึกใหญ่'),c=at(2,'มีสปอยล์');
 SHO(t,[[0,u=>{webW(t);rays(540,940,t,'255,200,255',.08);light(NT,()=>CLQ(SPD,540,mix(1120,950,eoo(u/.5)),mix(1.7,2.5,eoo(u/.5)),t,{p:'guard'}))}],
 [b-.12,u=>{webW(t,['#0a1040','#2a2a90','#e0508a']);ARMY(t,1600,1)}],
 [c-.12,u=>{sky(['#ffb03a','#ff6a5a','#c8308a']);for(let i=0;i<13;i++)for(let j=0;j<22;j++)circ(i*90+(j%2)*45,j*88,13,'rgba(255,255,255,.12)');const PN=[[60,540,460,540,-.03,['#1a4a6a','#ff9ad0'],()=>CLQ(GWN,290,770,1.3,t,{p:'guard'})],[560,570,460,510,.03,['#2a1a3a','#e0283a'],()=>CLQ(MLS,790,780,1.3,t,{p:'guard'})],[90,1110,920,310,0,['#3a0a1a','#a8203a'],()=>CLQ(MLN,540,1210,1.2,t,{m:'evil'})]];PN.forEach(([x,y,w,h,r,q,fn],i)=>{const k=since(u,.05+i*.18);if(k>0)at0(x+w/2,y+h/2,k,()=>{g.fillStyle='#fff';g.fillRect(-w/2-16,-h/2-16,w+32,h+32);g.save();g.beginPath();g.rect(-w/2,-h/2,w,h);g.clip();g.translate(-x-w/2,-y-h/2);sky(q);light(NT,fn);g.restore();g.strokeStyle=IK;g.lineWidth=9;g.strokeRect(-w/2,-h/2,w,h)},r)})}]]);
 LB('สไปเดอร์เวิร์ส',t,at(2,'สไปเดอร์เวิร์ส')-.05,b-.12,RDD,145);LB('เยอะที่สุด!',t,at(2,'เยอะ')-.05,c-.12,NVY,150);LB('มีสปอยล์!',t,c,99,RDD,160)},
// 3 one spider, different people
t=>{const b=at(3,'บางโลก'),c=at(3,'แต่ในอีก'),d=at(3,'ชื่อเกวน');
 const spd=(x,y,s,t)=>at0(x,y,s,()=>{path('M0 -700 V-40',null,'rgba(255,255,255,.8)',4);glow(0,0,130,'120,255,160',.6);spdE(0,0,2.2,'#1a2a1a');circ(0,26,12,'#6aff9a')});
 SHO(t,[[0,u=>{webW(t);for(const[i,X,Y]of[[0,250,760],[1,820,700],[2,540,1220]])at0(X,Y,since(u,.1+i*.25),()=>hexP(0,0,220,t+i,()=>{sky([['#1a2a5a','#8a5ac8'],['#5a1a4a','#ff8ab0'],['#1a4a4a','#7ae0c0']][i]);spd(Math.sin(t*2+i)*20,20,1,t)},['140,160,255','255,120,200','120,240,210'][i]))}],
 [b-.12,u=>{labR(t);const k=es(u/1.2);light(DY,()=>PET(540,1650,1.95,t,{p:k>=1?'reach':'talk',m:k>=1?'shock':'',hands:['relax','open']}));spd(mix(800,850,k),mix(620,900,k),.9,t);if(k>=1&&u<1.7)flash(1.7-u)}],
 [c-.12,u=>{sky(['#5ac0d8','#ff9ac8','#ffe0b0']);rays(540,900,t,'255,255,255',.16);const k=es(u/1.4);light(DY,()=>GWC(540,1650,1.95,t,{p:k>=1?'reach':'hips',m:k>=1?'shock':'smile',hands:['relax','open']}));spd(mix(800,860,k),mix(620,900,k),.9,t)}],
 [d-.12,u=>{cityN(t,{sky:['#0a2a4a','#2a8a9a','#ff9ac8'],mx:800});roofT(1500);light(NT,()=>GWN(540,1640,2.0,t,{p:'crouch',hands:['open','open']}))}]]);
 LB('ปีเตอร์',t,at(3,'ปีเตอร์')-.05,c-.12,NVY,170);LB('เกวน',t,at(3,'เกวน')-.05,99,MAG,205)},
// 4 what happened to Gwen
t=>{const b=at(4,'จนเอา'),c=at(4,'เขาสิ้น'),d=at(4,'และคน');
 SHO(t,[[0,u=>{streetD(t);light(DY,()=>{al(.95,()=>SWG(GWN,700,-120,560,Math.sin(t*1.7)*.2,1.0,t,{}));PET(300,1640,1.6,t,{p:'talk',m:'sad',ly:-1,look:.8,hands:['relax','open']})})}],
 [b-.12,u=>{const f=at(4,'แล้วกลาย'),k=eoo((t-f)/.6);labT(t);if(t<f)light(LBT,()=>{PET(540,1640,1.9,t,{p:'talk',m:'evil',hands:['relax','fist'],hold:(i,x,y,a,t,fr)=>{if(i==1&&fr)at0(x,y,1,()=>{cel('M-16 -90 H16 V-10 H-16 Z','#dfe8f4',{l:6});rr(-11,-60,22,46,3,'#5aff7a');path('M0 -90 V-130',null,IK,5)},.5)}})});else{rays(540,980,t,'140,255,150',.15);light(LBT,()=>LZD(540,mix(1780,1650,k),mix(1.4,1.95,k),t,{}))}if(t>f&&k<1)flash(1-k)}],
 [c-.12,u=>{sky(['#0c1030','#2a2a5a','#6a4a7a']);for(let i=0;i<34;i++){const v=(t*1.6+rnd(i))%1;path(`M${rnd(i+3)*1200-40} ${v*1900-60} l-12 66`,null,'rgba(200,220,255,.35)',4)}g.fillStyle='#1a1a3a';g.fillRect(-60,1440,1200,700);light(STL,()=>{at0(180,1590,1.35,()=>light({x:-LIT.x},()=>PET(0,0,1,t,{shut:1,m:'',noshadow:1,p:'stand',hands:['open','open']})),1.5);GWO(780,1640,1.75,t,{p:'knees',m:'sad',tear:1,shut:u>1})})}],
 [d-.12,u=>{cityN(t,{sky:['#1a0a24','#5a1440','#d0404a']});for(let i=0;i<2;i++){const X=[180,900][i];g.save();g.globalAlpha=.5;const s=Math.sin(t*5+i*3)>0;glow(X,1300,360,s?'255,60,60':'70,120,255',.9);g.restore()}light(RDL,()=>{GWN(540,1500,1.5,t,{p:'sad'});for(const[i,X]of[[0,130],[2,330],[3,760],[1,960]])CWD[i](X,1790,1.45,t+i,{p:'shout',m:'anger',yell:1,hands:['fist','point']})})}]]);
 LB('อยากเก่งบ้าง',t,at(4,'อยากเก่ง')-.05,b-.12,NVY,150);LB('สัตว์ประหลาด!',t,at(4,'สัตว์')-.05,c-.12,GRN,140);LB('เธอโดนโทษ',t,at(4,'โทษว่า')-.05,99,RDD,155)},
// 5 Miles
t=>{const b=at(5,'เด็กหนุ่ม'),c=at(5,'เขาทั้ง'),d=at(5,'แต่ก็ยัง');
 SHO(t,[[0,u=>{sky(['#1a1a3a','#3a3a6a','#8a7aa0']);for(let i=0;i<40;i++){const v=(t*1.6+rnd(i))%1;path(`M${rnd(i+3)*1200-40} ${v*1900-60} l-12 66`,null,'rgba(200,220,255,.35)',4)}g.fillStyle='#2a3a3a';g.fillRect(-60,1430,1200,700);light(STL,()=>{cel('M360 1500 V1010 Q360 860 540 860 Q720 860 720 1010 V1500 Z','#8a90a8',{l:11,sx:24});at0(540,1040,1.9,()=>spdE(0,0,1,'#4a5068'));path('M430 1220 H650 M430 1270 H650 M470 1320 H610',null,'#5a6078',12);for(let i=0;i<7;i++){circ(330+i*70,1520+(i%2)*20,24,['#e8506a','#fff','#ffc05a'][i%3]);circ(330+i*70,1520+(i%2)*20,9,'#ffdd57')}})}],
 [b-.12,u=>{cityN(t,{sky:['#0a0a2a','#4a1a5a','#ff5a5a'],px:60});roofT(1500);const k=t>at(5,'สวมหน้า');light(NT,()=>k?MLS(540,1640,1.95,t,{p:'proud',hands:['fist','fist']}):MLO(540,1640,1.95,t,{p:'talk',m:'smile',hands:['relax','open']}));const f=at(5,'สวมหน้า');if(t>f&&t<f+.4)flash(1-(t-f)/.4)}],
 [c-.12,u=>{cityN(t,{sky:['#0a0a2a','#3a1a5a','#c84a7a'],mx:-300});light(NT,()=>CLQ(MLO,540,920,2.5,t,{m:'fear',sweat:1,p:'plead'}));}],
 [d-.12,u=>{cityN(t,{sky:['#0a0a2a','#5a1a6a','#ff6a5a'],px:u*300,mr:220,mx:540,my:700});spdL(t,'255,200,220',16);light(NT,()=>MLS(540,1500-Math.sin(cl(u/2.2)*3.14)*120,1.9,t,{p:'swing',noshadow:1,hands:['open','open'],q:{h:[[-170,-430],[170,-300]]},r:.15+u*.12}))}]]);
 LB('ไมล์ส โมราเลส',t,at(5,'ไมล์ส')-.05,c-.12,RDD,140);LB('ไม่พร้อมเลย',t,at(5,'ทั้งไม่')-.05,d-.12,PUR,150);LB('แต่ก็ไป!',t,at(5,'กระโดด')-.05,99,ORA,175)},
// 6 the odd ones
t=>{const b=at(6,'มีหนุ่ม'),c=at(6,'แล้วก็มี'),d=at(6,'เขาชื่อ');
 SHO(t,[[0,u=>{noirC(t);light({sh:'#08080c',k:.6,rim:'#e8e8f0',x:1},()=>NOR(540,1640,2.0,t,{p:'stand',hands:['relax','fist']}))}],
 [b-.12,u=>{sky(['#e8602a','#ffb04a','#ffe8a0']);glow(540,760,420,'255,250,200',.8);for(let i=0;i<5;i++){const X=i*230-20,h=300+(i%2)*160;cel(`M${X} 1420 V${1420-h} Q${X+90} ${1250-h} ${X+180} ${1420-h} V1420 Z`,['#c85a5a','#d8884a'][i%2],{l:8,sx:16});path(`M${X+90} ${1335-h} v-70`,null,IK,8);circ(X+90,1262-h,13,'#ffdd57');cel(`M${X+56} 1420 v-120 q34 -50 68 0 v120 Z`,'#5a2a4a',{l:6})}g.fillStyle='#b86a4a';g.fillRect(-60,1420,1200,700);light(WRM,()=>IND(540,1640,1.95,t,{p:'guard',hands:['open','fist']}))}],
 [c-.12,u=>{sky(['#ff8ac0','#ffc0d8','#fff0c0']);rays(540,1000,t,'255,255,255',.25);const k=eoo((t-at(6,'หมู'))/.3);light(DY,()=>HAM(540,mix(1900,1600,k),2.7,t,{p:'proud',hands:['fist','fist'],m:u<1.6?'shock':''}))}],
 [d-.12,u=>{sky(['#ff8ac0','#ffc0d8','#fff0c0']);rays(540,1000,t,'255,255,255',.25);light(DY,()=>HAM(540,1560-Math.abs(Math.sin(t*6))*90,2.7,t,{p:'shout',hands:['open','open']}))}]]);
 LB('โลกขาวดำ',t,at(6,'โลกขาว')-.05,b-.12,'#1c1c24',160);LB('อินเดีย',t,at(6,'อินเดีย')-.05,c-.12,ORA,180);LB('หมู?!',t,at(6,'หมู')-.02,d-.12,MAG,210);LB('สไปเดอร์แฮม',t,at(6,'สไปเดอร์แฮม')-.05,99,RDD,145)},
