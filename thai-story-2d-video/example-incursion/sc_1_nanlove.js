const S=[
// 1 hook
t=>{const b=at(1,'กำลังกระซิบ'),c=at(1,'กระซิบค้าง'),d=at(1,'ร้อยกว่าปี');
 SHO(t,[[0,u=>{N.bWall(1);N.cou(560,930,1.75+u*.04,t);N.arcs(560,905,t,{r:30,R:120,a:-.1});N.motes(t,16)}],
 [b-.12,u=>{N.bWall(0);N.cou(560,840,.98+u*.02,t);N.arcs(600,800,t,{r:20,R:80});N.motes(t,20)}],
 [c-.12,u=>{N.bWall(3);N.cou(560,880,1.28+u*.03,t,{});N.motes(t,20)}],
 [d-.12,u=>{N.bWall(5);N.cou(560,740,.56,t);const a=u*3.4;dim(.34+.34*Math.sin(a),'14,20,60');N.G(540+Math.cos(a)*620,560+Math.sin(a)*420,520,'255,214,130',.5);N.petals(t*3.2,26);N.motes(t,20)}]]);
 LB('มาร้อยกว่าปีแล้ว!',t,d,99)},
// 2 title
t=>{const b=at(2,'ชื่อว่า'),c=at(2,'อยู่บนผนัง'),d=at(2,'แล้วเขากระซิบ'),e=at(2,'ไปดูกัน');
 SHO(t,[[0,u=>{N.bRoom();g.save();g.beginPath();g.rect(110,500,860,800);g.clip();N.bWall(1);N.cou(550,760,.6+u*.02,t);g.restore();N.band('M110 500 H970 V1300 H110 Z',22);V3(540,1740,.62,t);N.motes(t)}],
 [b-.12,u=>{N.bLac(.5);N.rayG(540,980,t,'rgba(255,210,110,.16)',16);N.cou(560,1030,.72,t);N.motes(t,26);const k=since(t,b,.5),m=since(t,at(2,'บันลือโลก'),.5);hud(()=>{N.T(490,420,Math.max(.01,k),()=>N.big('กระซิบรัก',0,0,168,'#ffffff'));N.T(490,600,Math.max(.01,m),()=>N.big('บันลือโลก',0,0,168))})}],
 [c-.12,u=>{N.bTem('dusk');N.lanS(t+9,12,1100)}],
 [d-.12,u=>{N.bWall(2);N.cou(540,930,1.5+u*.03,t);N.arcs(530,905,t,{r:26,R:100});const k=since(u,.3,.5);N.T(540,620+Math.sin(t*3)*10,Math.max(.01,k),()=>N.big('?',0,0,250))}],
 [e-.12,u=>{N.bTem('night');N.lanS(t+20,16,1200);N.cou(540,1290,.3,t)}]]);
 LB('วัดภูมินทร์ จ.น่าน',t,at(2,'วัดภูมินทร์'),d-.1)},
// 3 history
t=>{const b=at(3,'เจ้าผู้ครอง'),c=at(3,'เดิมชื่อ'),d=at(3,'เรียกไป');
 SHO(t,[[0,u=>{N.bTem('old');N.petals(t,18,'#e8c070');sun0(210,520,70)}],
 [b-.12,u=>{N.bTem('dusk','x');const k=es1(u/2.2);g.save();g.beginPath();g.rect(-100,1230-900*k,1300,900*k);g.clip();N.wat(540,1180,.62);g.restore();al(1-k*.6,()=>N.scaf(540,1230,.9));N.per(250,1560,.86,t,{top:'#a8201a',trm:NCQ.GO,slv:1,btn:1,belt:1,bot:'pt',bc:'#3a2a5a',crown:1,st:1,fw:1.06,m:'flat',b:-.3,fa:[[-60,-500],[60,-430]],ba:[[150,-610],[290,-720]]});g.save();g.translate(880,0);g.scale(-1,1);N.per(0,1560,.72,t,{w:2,top:'#5a7a4a',bot:'pt',hs:'topk',fw:.92,hy:30,fa:[[-20,-540],[90,-600]],ba:[[120,-540],[110,-610]]});g.restore()}],
 [c-.12,u=>{N.bRoom();N.khom(200,660,.8);N.khom(880,660,.8);const k=since(u,.1,.6);N.plaq('วัดพรหมมินทร์',540,930,800,112,k);N.T(540,1120,1,()=>N.med(0,0,70));N.motes(t)}],
 [d-.12,u=>{N.bRoom();N.khom(200,660,.8);N.khom(880,660,.8);const e=at(3,'กลายเป็น')-d+.1,k=cl((u-.2)/Math.max(.3,e-.1)),z=u>e;if(!z){const s='พรหมมินทร์',w=Math.sin(u*26)*.05*k;N.T(540,930,1,()=>N.plaq('วัดพรหมมินทร์',0,0,800,112,1),w)}else{const q=since(u,e,.5);N.rayG(540,930,t,'rgba(255,220,130,.2)');N.plaq('วัดภูมินทร์',540,930,780,140,.6+.4*q)}N.motes(t)}]]);
 LB('กว่า 400 ปี',t,at(3,'กว่าสี่ร้อย'),b-.1)},
// 4 building
t=>{const b=at(4,'พญานาค'),c=at(4,'เหมือนแบก'),d=at(4,'ข้างใน'),e=at(4,'มองออก');
 SHO(t,[[0,u=>{N.bTem('day');N.petals(t,10)}],
 [b-.12,u=>{N.bTem('dusk','x');const a=Math.sin(t*1.8)*.03,y=es1(u/.7);N.T(260,1500+(1-y)*500,1.5,()=>N.naga(0,0,1,1),a);N.T(820,1500+(1-y)*500,1.5,()=>N.naga(0,0,1,-1),-a);N.motes(t,24)}],
 [c-.12,u=>{N.bTem('dusk','x');const q=Math.sin(t*2.2)*12;N.wat(540,1040+q,.6);N.naga(150,1400+q*.6,.72,1);N.naga(930,1400+q*.6,.72,-1);N.motes(t,24)}],
 [d-.12,u=>{N.bRoom();N.G(540,800,620,'255,210,120',.45);g.save();N.bud(300,1060,.84,.62);N.bud(780,1060,.84,.62);g.restore();N.D('M470 590 H610 V1040 H470 Z','#7a1612',6);N.bud(540,1110,1.1);N.motes(t,26)}],
 [e-.12,u=>{N.bRoom();const k=es1(u/1);N.rayG(540,820,t*.3,`rgba(255,220,130,${.22*k})`,8);N.bud(300,1060,.84,.62);N.bud(780,1060,.84,.62);N.D('M470 590 H610 V1040 H470 Z','#7a1612',6);N.bud(540,1110,1.1);for(const[x,y,r]of[])N.T(x+Math.sin(r)*Math.sin(t*4)*14,y,k+.01,()=>N.D('M0 -60 L52 20 L18 12 V70 H-18 V12 L-52 20 Z',NC.GO,6),r);N.motes(t,30)}]]);
 LB('หันหลังชนกัน 4 องค์',t,at(4,'หันหลัง'),e-.1);LB('มองไปทั้ง 4 ทิศ',t,e+.1,99)},
// 5 restoration
t=>{const b=at(5,'ใช้เวลา'),c=at(5,'เชื่อกัน'),d=at(5,'วาดเต็ม');
 SHO(t,[[0,u=>{N.bTem('old');N.scaf(540,1230,1);N.per(300,1000,.34,t,{nosh:1,w:1,top:'#8a5a3a',bot:'pt',cl:'#f0e0c0',fa:[[-60,-500],[80+Math.sin(t*9)*40,-560]]});g.save();g.translate(800,0);g.scale(-1,1);N.per(0,1000,.34,t,{nosh:1,w:2,top:'#3a6a7a',bot:'pt',hs:'topk',fw:.9,fa:[[-60,-500],[80+Math.sin(t*9+2)*40,-560]]});g.restore();N.per(160,1560,.66,t,{w:3,top:'#a86a2a',bot:'pt',bc:'#4a3a2a',st:1,fa:[[-30,-520],[110,-500]],ba:[[130,-540],[150,-490]]});N.D('M200 1230 h120 v-50 h-120 Z','#d8763a',5)}],
 [b-.12,u=>{N.bTem('dusk');N.scaf(540,1230,1);dim(.3+.3*Math.sin(u*5),'14,20,60');N.petals(t*3,20,'#e8c070')}],
 [c-.12,u=>{g.fillStyle='#ecdcb8';g.fillRect(-200,-200,1500,2400);const k=es1(u/2.6);g.save();g.beginPath();for(let i=0;i<9;i++){const q=cl(k*9-i);if(q>0)g.rect(-120,-100+i*240,1320*q,244)}g.clip();N.bWall(5);N.cou(560,740,.56,t);g.restore();const i=Math.min(8,Math.floor(k*9)),q=k*9-i;N.brush(cl(-60+1200*q,60,1020),40+i*240+20,.5,NCQ.TR,1.4)}],
 [d-.12,u=>{N.bRoom();const W3=[[-20,0,330,1,N.chedi],[750,0,330,-1,N.chedi]];for(const q of[-1,1]){g.save();g.translate(540+q*370,0);g.transform(1,q*-.34,0,1,0,0);g.beginPath();g.rect(-190,500,380,700);g.clip();g.translate(-540,120);N.bWall(q<0?4:6);N.house(540,1060,.7);g.restore()}g.save();g.beginPath();g.rect(356,560,368,620);g.clip();g.translate(540,860);g.scale(.5,.5);g.translate(-540,-860);N.bWall(5);N.cou(560,740,.56,t);g.restore();N.band('M356 560 H724 V1180 H356 Z',16);N.motes(t,26);N.PTR(560,1640,.62,t,{fa:[[-60,-500],[40,-420]]})}]]);
 LB('ซ่อมครั้งใหญ่',t,at(5,'ซ่อมวัด'),b-.1);LB('เต็มทั้ง 4 ด้าน!',t,at(5,'ทั้งสี่ด้าน'),99)},
// 6 painter
t=>{const b=at(6,'ไม่มีบันทึก'),c=at(6,'เป็นช่าง'),d=at(6,'เพราะลายเส้น'),e=at(6,'คล้ายกับ');
 SHO(t,[[0,u=>{N.bWall(1);N.cou(800,700,.5,t);const y=1560;g.save();N.PTR(330,y,1.05,t,{ba:[[150,-600],[260+Math.sin(t*3)*20,-760]]});g.restore();N.brush(330+1.05*(262+Math.sin(t*3)*20),y-1.05*770,.5,NCQ.TR,1);g.globalAlpha=.96;N.T(338,y-1.05*776,1.05,()=>{N.F('M-130 -190 H120 V120 H-130 Z','rgba(30,10,10,.0)')});g.globalAlpha=1;N.T(340,520+Math.sin(t*3)*8,Math.max(.01,since(u,.2,.5)),()=>N.big('?',0,0,230))}],
 [b-.12,u=>{N.bLac(.28);N.G(540,850,600,'255,200,110',.5);N.palmleaf(540,850,1.15,t);N.per(900,1760,.7,t,{top:'#f2ead8',bot:'pt',hs:'topk',b:.8,m:'sad',q:-1});crossQ(540,850,1,since(t,b+.9,.4))}],
 [c-.12,u=>{N.bWall(2);N.PTR(470,1880,1.35,t,{m:'smile',q:.5,fa:[[-130,-500],[-20,-440]],ba:[[170,-560],[200,-760]]});N.brush(470+1.35*204,1880-1.35*772,.35,NCQ.TR,1.3);N.motes(t,20)}],
 [d-.12,u=>{N.bLac(.28);N.S('M120 1180 H960',8,NCQ.GO);const k=cl(u/1.1);let p='';for(let i=0;i<=60*k;i++){const a=i/60,x=130+a*820,y=860+Math.sin(a*12)*130*(1-a*.3);p+=(p?' L':'M')+x+' '+y}if(p.length>12){N.S(p,30,NCQ.CR);N.S(p,15,NCQ.LN)}const x=130+k*820;N.brush(x,860+Math.sin(k*12)*130*(1-k*.3)-76,.4,NCQ.LN,1.3)}],
 [e-.12,u=>{N.bRoom();for(const q of[0,1]){const x=q?800:280;g.save();g.beginPath();g.rect(x-220,560,440,560);g.clip();N.bWall(q?6:0);if(!q)N.cou(290,830,.78,t);g.restore();if(q){g.save();g.beginPath();g.rect(x-220,560,440,560);g.clip();N.bWall(1);N.T(x-10,880,1.7,()=>N.hdM(t,{hs:'bun',ear:1,fw:.95,m:'smile'}));g.restore()}N.band(`M${x-220} 560 H${x+220} V1120 H${x-220} Z`,20)}const k=since(u,.25,.4);N.T(540,850,Math.max(.01,k),()=>N.big('≈',0,40,170));txt('วัดภูมินทร์',280,1200,64,'#ffe9b0','center',NCQ.INK,12);txt('วัดหนองบัว',800,1200,64,'#ffe9b0','center',NCQ.INK,12)}]]);
 LB('ช่างชาวไทลื้อ',t,at(6,'ช่างชาว'),at(6,'หนานบัวผัน')-.1);LB('หนานบัวผัน',t,at(6,'หนานบัวผัน'),d-.1)},
// 7 daily life
t=>{const b=at(7,'แต่ใส่ชีวิต'),c=at(7,'สาวทอผ้า'),d=at(7,'หนุ่มมาจีบ'),e=at(7,'มีแม้แต่'),f=at(7,'โอ้โห');
 SHO(t,[[0,u=>{N.bWall(4);N.yakM(790,1500,.86,t);N.per(290,1480,.78,t,{top:'#2a8a5a',trm:NCQ.GO,belt:1,sash:NCQ.TR,crown:1,bot:'pt',bc:'#8a2a3a',fw:.9,m:'flat',b:-.5,fa:[[-130,-560],[-120,-700]],ba:[[160,-600],[280,-640]]});N.S('M140 920 C240 820 260 760 250 700',14,NCQ.LN);N.arcs(560,960,t,{r:20,R:110})}],
 [b-.12,u=>{N.bWall(6);N.house(300,1200,1.05);N.house(830,1160,.74);N.tree(600,1210,.9);N.per(440,1600,.56,t,{top:'#3a7a6a',bot:'sin',hs:'bun',ear:1,fa:[[-60,-500],[70,-450]],ba:[[120,-540],[60,-470]]});N.per(700,1620,.6,t,{w:2,bot:'tat',cl:NCQ.CR,tat:1,hs:'topk',fw:1.05,st:1});N.per(930,1560,.36,t,{w:3,bot:'pt',bc:NCQ.TR,hs:'topk',fw:1.1,ew:1.3,m:'smile'});N.petals(t,12)}],
 [c-.12,u=>{N.bWall(5);N.loom(620,1360,1.1,t);N.per(230,1480,1.02,t,{top:'#8a2a4a',trm:NCQ.GO,bot:'sin',sit:0,hs:'bun',ear:1,fw:.94,m:'smile',fa:[[-10,-520],[130+Math.sin(t*3)*24,-560]],ba:[[150,-560],[230+Math.sin(t*3)*24,-580]]})}],
 [d-.12,u=>{N.bWall(6);dim(.28,'14,20,60');N.khom(540,640,.8);N.wheel(560,1380,.95,t);N.per(250,1400,1.02,t,{sit:1,top:'#c98a3a',slv:1,cl:NCQ.TR,hs:'short',fw:1.03,st:1,m:'smile',talk:1,q:1,ba:[[150,-560],[250,-620]]});g.save();g.translate(860,0);g.scale(-1,1);N.per(0,1400,.98,t,{w:2,sit:1,top:'#3a8a78',trm:NCQ.GO,bot:'sin',hs:'bun',ear:1,fw:.92,m:'smile',q:-1,r:.1,fa:[[-20,-540],[120,-480]]});g.restore();N.heartM(540,900+Math.sin(t*3)*12,.9*since(u,.5,.4)+.01)}],
 [e-.12,u=>{g.fillStyle=N.lg(0,0,0,1200,['#7aa8b8','#d8d8b8','#f2dca0']);g.fillRect(-200,-200,1500,2400);N.cloud(260,520,1);N.cloud(860,620,.8);N.sea(1130,t);N.ship(600-u*16,1130,1.02,t);N.S('M-100 1500 H1200',60,'#8a5630');N.per(190,1680,.7,t,{top:'#2a3a5a',slv:1,btn:1,boot:1,hat:'top',hc:'#a85a2a',st:1,bd:1,sk:'#fbe2d0',ns:1,fw:1.04,ba:[[140,-560],[200,-700]]});N.per(440,1700,.66,t,{w:2,top:'#f0e8d8',slv:1,btn:1,boot:1,hat:'helm',hc:'#d8a040',sk:'#fbe2d0',ns:1,fw:.9,fh:1.08,ba:[[120,-540],[60,-480]]})}]]);
 LB('นิทานชาดก',t,at(7,'นิทานชาดก'),b-.1);LB('ชีวิตคนน่าน',t,at(7,'ชีวิตคนน่าน'),c-.1);LB('ฝรั่งก็มี!',t,f-.3,99)},
// 8 the couple
t=>{const b=at(8,'ตัวใหญ่'),c=at(8,'เขียนชื่อ'),d=at(8,'แต่เดี๋ยว');
 SHO(t,[[0,u=>{N.bWall(5);N.cou(560,800,.5+.14*es1(u/.9),t);spot(560,950,560*(.5+.5*es1(u/.8)),.75);N.motes(t,26)}],
 [b-.12,u=>{N.bRoom();g.save();g.beginPath();g.rect(330,470,760,900);g.clip();N.bWall(1);N.cou(690,770,.56,t);g.restore();N.band('M330 470 V1372 H1200',22);N.per(190,1500,1.02,t,{w:1,top:'#3a6a9a',slv:1,bot:'pt',bc:'#3a3a4a',boot:1,hs:'short',fw:.96,m:'o',b:1,ew:1.4,ba:[[120,-540],[110,-720]]})}],
 [c-.12,u=>{N.bWall(3);N.cou(560,1000,.94,t);N.names(490,570,.94,es1((u-.5)/1.6));const k=es1((u-.5)/1.6);if(k<1&&u>.5)N.brush(110+780*k,430,.3,NCQ.BK,1.1)}],
 [d-.12,u=>{N.bLac(.28);N.rayG(540,900,t,'rgba(255,214,110,.14)');N.per(330,1500,1,t,{w:1,top:'#8a7a5a',slv:1,bot:'pt',bc:'#4a5a4a',old:1,hc:'#e8e4d8',hs:'short',st:1,bd:1,fw:1.03,m:'smile',fa:[[-90,-510],[-40,-400]]});g.save();g.translate(760,0);g.scale(-1,1);N.per(0,1500,.94,t,{w:2,top:'#7a5a7a',bot:'sin',old:1,hc:'#e8e4d8',hs:'bun',fw:1.1,fh:.94,m:'smile',gl:1});g.restore();crossQ(540,920,1.9,since(t,at(8,'ไม่ใช่ปู่'),.35))}]]);
 LB('เกือบเท่าคนจริง!',t,at(8,'เกือบเท่า'),c-.1);LB('ไม่ใช่ปู่กับย่า!',t,at(8,'ไม่ใช่ปู่'),99)},
