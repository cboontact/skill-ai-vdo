// 6 Peter goes home
t=>{const b=at(6,'เขารีบ'),c=at(6,'แต่ความหิว');
 SHO(t,[[0,u=>{ruinC(t,{sky:['#0e1228','#2a2a4a','#6a6a8a']});light(NT,()=>CLQ(ZSP,540,940,2.5,t,{}));for(let i=0;i<26;i++){const v=(t*1.3+rnd(i))%1;path(`M${rnd(i+4)*1100} ${v*1950} l-14 60`,null,'rgba(190,210,255,.35)',5)}}],
 [b-.12,u=>{cityN(t);light(NT,()=>SWG(ZSP,540,-60,900,Math.sin(t*2.1)*.5,1.5,t,{}))}],
 [at(6,'ไปหาคน')-.12,u=>{bedR(t);const k=cl(u/1);light(WRM,()=>{MJN(760,1650,1.7,t,{p:'stand',m:'shock',flip:1,hands:['open','open']})});light(NT,()=>ZSP(mix(-120,230,eoo(k)),1680,1.7,t,{p:'reach'}))}],
 [c-.12,u=>{sky(['#000','#0a100a','#1a2a10']);light(ZMB,()=>al(cl(1.4-u*.5),()=>CLQ(ZSP,540,930,2.5+u*.6,t,{})));const k=cl((u-.8)/.5);g.fillStyle=`rgba(0,0,0,${k*.75})`;g.fillRect(-60,-60,1200,2040)}]]);
 LB('สไปเดอร์แมน',t,at(6,'สไปเดอร์')-.05,b-.12,RDD,160);LB('คนที่รัก',t,at(6,'คนที่รัก')-.05,c-.12,PUR,180);LB('ความหิว มาถึงก่อน',t,at(6,'มาถึงก่อน')-.05,99,NVY,132)},
// 7 guilt
t=>{const b=at(7,'เขาร้องไห้'),c=at(7,'แต่พอหิว'),d=at(7,'วนอยู่');
 SHO(t,[[0,u=>{ruinC(t,{sky:['#1a2040','#4a5a7a','#c8b8a0']});light(DY,()=>ZSP(540,1700,2,t,{p:'guard',hands:['open','open']}));glow(540,780,420*cl(u),'255,250,210',.45)}],
 [b-.12,u=>{roofT(1480);cityN(t,{sky:['#0a0c24','#22284a','#4a4a7a']});roofT(1480);light(NT,()=>ZSP(540,1680,2.1,t,{p:'knees',hands:['open','open']}));for(let i=0;i<30;i++){const v=(t*1.3+rnd(i))%1;path(`M${rnd(i+4)*1100} ${v*1950} l-14 60`,null,'rgba(190,210,255,.5)',5)}}],
 [c-.12,u=>{sky(['#1a2a0a','#5a7a1a','#e8f04a']);rays(540,950,t*3,'240,255,140',.3);light(ZMB,()=>CLQ(ZSP,540+Math.sin(t*30)*6,940,2.5,t,{}));const f=at(7,'ห้ามตัว');if(t>f)at0(540,1230,1,()=>{for(const q of[-1,1])cel(tube([[q*520,420],[q*330,180],[q*150,30]],[60,46,40]),'#c42630',{l:10})})}],
 [d-.12,u=>{sky(['#10182a','#2a3a4a','#5a7a5a']);at0(540,900,.82,()=>{for(let i=0;i<3;i++){const A=t*1.1+i*2.094;g.strokeStyle='#e8ff6a';g.lineWidth=22;g.beginPath();g.arc(0,0,330,A+.38,A+1.55);g.stroke();const X=Math.cos(A+1.6)*330,Y=Math.sin(A+1.6)*330;at0(X,Y,1,()=>path('M-34 -10 L0 38 L34 -10 Z','#e8ff6a'),A+1.6)}['หิว','กิน','เสียใจ'].forEach((s,i)=>{const A=t*1.1+i*2.094;at0(Math.cos(A)*330,Math.sin(A)*330,1,()=>{circ(0,0,106,IK);circ(0,0,96,['#c8402a','#5a8a2a','#3a5ab0'][i]);txt(s,0,24,i==2?66:90,'#fff','center')})})});light(ZMB,()=>CLQ(ZSP,540,850,.62,t,{}))}]]);
 LB('สติกลับมา',t,at(7,'สติ')-.05,b-.12,SEA,165);LB('รู้สึกผิด',t,at(7,'รู้สึกผิด')-.05,c-.12,PUR,180);LB('ห้ามตัวเองไม่ได้',t,at(7,'ห้ามตัว')-.05,d-.12,RDD,135);LB('ไม่รู้จบ',t,at(7,'ไม่รู้จบ')-.05,99,NVY,185)},
// 8 Hank Pym
t=>{const b=at(8,'แฮงค์'),c=at(8,'ความฉลาด'),d=at(8,'แต่ความเป็น');
 SHO(t,[[0,u=>{ruinC(t);light(ZMB,()=>{ZWV(260,1680,1.6,t,{p:'proud'});ZHP(740,1660,1.75,t,{p:'hips',m:'joy'})})}],
 [b-.12,u=>{labT(t);light(CHL,()=>{tankG(780,1420,1.15,t,()=>WKM(0,0,.9,t,{m:'fear',hands:['open','open'],noshadow:1}));ZHP(310,1680,1.8,t,{p:'talk',m:'evil'})})}],
 [c-.12,u=>{labT(t);light(CHL,()=>CLQ(ZHP,540,950,2.4,t,{m:'smirk'}));['E=mc²','√x','π','∑'].forEach((s,i)=>txt(s,[200,870,180,890][i],[740,730,1060,1060][i]+Math.sin(t*2+i)*16,[90,130,130,130][i],'#9affd0','center'))}],
 [d-.12,u=>{sky(['#0a1414','#1a2a2a','#3a4a3a']);light(ZMB,()=>al(1-.55*cl(u/1.2),()=>CLQ(HPM,540,940,2.4,t,{m:'sad'})));const k=cl((u-.6)/1);al(k*.8,()=>light(ZMB,()=>CLQ(ZHP,540,940,2.4,t,{m:'evil'})))}]]);
 LB('แต่บางคน ชอบ!',t,at(8,'กลับชอบ')-.05,b-.12,RDD,150);LB('ขังเพื่อนไว้',t,at(8,'ขังเพื่อน')-.05,c-.12,ORA,165);LB('ยังฉลาด',t,at(8,'ความฉลาด')-.05,d-.12,SEA,185);LB('ไม่ใช่คนแล้ว',t,at(8,'หายไป')-.05,99,RDD,165)},
// 9 Magneto
t=>{const b=at(9,'เขาช่วย'),c=at(9,'แล้วทำลาย');
 SHO(t,[[0,u=>{ruinC(t,{sky:['#1a0a2a','#5a2a5a','#e88a5a']});light(RDL,()=>MGN(540,1690,2,t,{p:'proud',m:'anger',hands:['fist','fist']}));for(let i=0;i<9;i++){const A=t*.9+i*.7;at0(540+Math.cos(A)*430,1000+Math.sin(A)*230,1,()=>cel('M-40 -16 L30 -24 L44 10 L-26 22 Z','#8a94a8',{l:7,sx:4}),A*2)}}],
 [b-.12,u=>{ruinC(t,{sky:['#1a0a2a','#4a2a6a','#b06ab0']});dimD(770,900,300,t);const k=cl(u/2.4);light(NT,()=>{for(let i=0;i<3;i++){const X=mix(120-i*150,780,cl(k*1.3-i*.12));if(X<760)CWD[i](X+60,1610,1.2,t+i*.3,{p:'run',m:'fear'})}MGN(210,1750,1.65,t,{p:'guard',m:'anger',hands:['open','open']})})}],
 [c-.12,u=>{ruinC(t,{sky:['#1a0a2a','#4a2a6a','#b06ab0']});const k=cl((u-.5)/.5);if(k<1)dimD(540,820,280*(1-k*.2),t,1-k);if(u>.4)boom(540,820,420,cl((u-.4)/.8));light(NT,()=>MGN(540,1790,1.5,t,{p:'punch',m:'anger',hands:['open','fist']}))}],
 [at(9,'ขังตัวเอง')-.12,u=>{sky(['#101a10','#3a4a2a','#b0c04a']);light(ZMB,()=>{zGang(t,1420,1.15)});light(RDL,()=>MGN(540,1880,1.9,t,{p:'guard',m:'anger',hands:['open','open']}));mistZ(t)}]]);
 LB('แม็กนีโต',t,at(9,'แม็กนีโต')-.05,b-.12,RDD,195);LB('หนีออกไปได้!',t,at(9,'หนีออก')-.05,c-.12,GRN,160);LB('ทำลายประตู',t,at(9,'ทำลายประตู')-.05,at(9,'ขังตัวเอง')-.12,PUR,160)},
// 10 the silver herald
t=>{const b=at(10,'ก็มีแสง'),c=at(10,'มาเตือน'),d=at(10,'พวกเขามอง');
 SHO(t,[[0,u=>{ruinC(t);light(ZMB,()=>{ZSP(300,1680,1.6,t,{p:'crouch'});ZCP(760,1660,1.6,t,{p:'sad',m:'tired',flip:1})});}],
 [b-.12,u=>{ruinC(t);const k=eoo(u/1.3),X=mix(1300,560,k),Y=mix(300,1400,k);path(`M1400 100 L${X} ${Y-200}`,null,'rgba(230,240,255,.5)',60*(1-k*.7));light(CHL,()=>BRDS(SVRQ,X,Y,1.5,t,{m:''},-.12));}],
 [c-.12,u=>{spcE(t);const k=cl(u/2.2);light(RDL,()=>GLQ1(740,1900,2.1,t,{p:'reach',m:'anger',flip:1}));circ(260,1270,128,IK);circ(260,1270,120,'#2a6ad8');for(let i=0;i<5;i++)ell(260+Math.cos(i*1.9)*74,1270+Math.sin(i*2.3)*68,42,26,'#4aa85a');light(CHL,()=>BRDS(SVRQ,250,1090,.58,t,{p:'talk',m:'fear',flip:1}))}],
 [d-.12,u=>{const f=at(10,'แล้วก็ยิ้ม');sky(['#1a2a0a','#4a6a1a','#d8e84a']);if(t>f)rays(540,950,t*2,'240,255,150',.35);light(ZMB,()=>{CLQ(ZCP,270,820,1.35,t,{m:t>f?'joy':''});CLQ(ZGM,800,800,1.35,t,{m:t>f?'joy':'',flip:1});CLQ(ZHP,540,1240,1.35,t,{m:t>f?'joy':''})})}]]);
 LB('ซิลเวอร์เซิร์ฟเฟอร์',t,at(10,'ซิลเวอร์')-.05,c-.12,SEA,125);LB('กาแลคตัส',t,at(10,'กาแลคตัส')-.05,d-.12,PUR,185);LB('ยิ้ม...',t,at(10,'ยิ้ม')-.05,99,GRN,200)},
