// 6 hypnosis
t=>{const b=at(6,'สั่งให้ลืม'),c=at(6,'พิมตื่น'),d=at(6,'ฝันร้าย');
 SHO(t,[[0,u=>{sky(['#1a0a2a','#4a1a5a','#c04a7a']);for(let i=0;i<8;i++){g.strokeStyle=i%2?'rgba(255,180,90,.5)':'rgba(255,90,140,.45)';g.lineWidth=34;g.beginPath();g.arc(540,900,((i*110+t*130)%880)+20,0,7);g.stroke()}light(ULR,()=>{CLQ(ULT,770,860,1.9,t,{talk:1,flip:1});CLQ(HPM,250,1100,1.5,t,{m:'shock'})})}],
 [b-.12,u=>{sky(['#1a0a2a','#4a1a5a','#c04a7a']);light(NT,()=>CLQ(HPM,540,980,2.2,t,{m:'',shut:1}));for(let i=0;i<7;i++){const v=(t*.45+i/7)%1;at0(540+Math.cos(i*2.1)*(120+v*380),700+Math.sin(i*1.7)*120-v*260,1-v*.5,()=>al(1-v,()=>{g.fillStyle='#fff';g.fillRect(-64,-52,128,104);g.fillStyle=['#ffb07a','#8ac0e8','#a0d08a'][i%3];g.fillRect(-54,-42,108,84);circ(0,-8,22,'#c2ccdc');path('M-26 34 Q0 2 26 34',null,'#c2ccdc',14)}),v*2-1)}}],
 [c-.12,u=>{hseR(t);light(CHL,()=>HPM(540,1690,1.7,t,{p:'crouch',m:'tired'}))}],
 [d-.12,u=>{cityN(t,{sky:['#0a0618','#3a1030','#a83a3a']});roofT(1500);light(ULR,()=>ULT(540,1650,1.9,t,{p:'proud',c:'#8a93a8',m:'evil'}))}]]);
 LB('สะกดจิต',t,at(6,'สะกดจิต')-.05,b-.12,PUR,190);LB('ลืมให้หมด',t,at(6,'ลืมว่า')-.05,c-.12,NVY,175);LB('เพิ่งเริ่ม...',t,at(6,'เพิ่งเริ่ม')-.05,99,RDD,175)},
// 7 upgrades
t=>{const b=at(7,'ร่างสอง'),c=at(7,'พังร่าง'),d=at(7,'คุณจะ');
 SHO(t,[[0,u=>{facU(t);light(ULR,()=>ULT(540,1660,2,t,{p:'proud',m:'evil'}));spdL(t,'255,180,90',10)}],
 [b-.12,u=>{facU(t);const A=[b,at(7,'ร่างสาม'),at(7,'ร่างสี่'),at(7,'ร่างห้า')],C=['#a8a08a','#8aa0a8','#a88a9a','#d0d8e8'];for(let i=0;i<4;i++){const k=since(t,A[i]);if(k>0)light(ULR,()=>at0([190,430,670,900][i],[1480,1560,1640,1720][i],k,()=>ULT(0,-YOF,[1.1,1.25,1.4,1.6][i],t+i,{p:['stand','hips','proud','loom'][i],c:C[i],flip:i%2}))),at0([190,430,670,860][i],[790,760,720,660][i],k,()=>{circ(0,0,62,IK);circ(0,0,54,'#c8303a');txt(String(i+2),0,30,88,'#fff','center')})}}],
 [c-.12,u=>{facU(t);const k=cl(u/.5),m=cl((u-.9)/1);light(ULR,()=>{if(k<1)ULT(290,1660,1.6,t,{p:'hurt'});else{for(let i=0;i<7;i++)cel(`M${120+i*56} ${1640-(i%3)*34} l44 -22 l20 36 l-50 18 Z`,'#8a93a8',{l:7})}ULT(790,1660,1.7,t,{p:'proud',shut:m<1,flip:1})});if(u>.45)boom(290,1250,330,cl((u-.45)/.6));if(k>=1&&m<1)coreU(mix(290,790,m),1200-Math.sin(m*3.14)*380,.45,t)}],
 [d-.12,u=>{sky(['#02100a','#062a1a','#0c4a2a']);for(let i=0;i<14;i++)for(let j=0;j<16;j++){const v=(j*120+t*(180+rnd(i)*200))%1950;txt(rnd(i*17+j+Math.floor(t*3))>.5?'1':'0',40+i*78,v,54,`rgba(90,255,150,${.15+rnd(i+j)*.45})`,'center')}light({sh:'#04140c',k:.5,rim:'#8affb0',x:1},()=>al(.94,()=>CLQ(ULT,540,940,2.3,t,{g:'90,255,140'})))}]]);
 LB('ย้ายร่างใหม่',t,at(7,'ย้ายไป')-.05,d-.12,ORA,165);LB('เป็นแค่โปรแกรม',t,at(7,'เป็นแค่โปร')-.05,99,GRN,145)},
// 8 Vision
t=>{const b=at(8,'ส่งไป'),c=at(8,'กลับเลือก'),d=at(8,'ลูกของ');
 SHO(t,[[0,u=>{facU(t,{sky:['#0a1a20','#1a4a4a','#5aa88a']});light(CHL,()=>{tankG(760,1420,1.1,t,()=>VISN(0,0,.9,t,{shut:u<2.4,noshadow:1}));ULT(290,1690,1.75,t,{p:'reach'})})}],
 [b-.12,u=>{cityN(t);light(NT,()=>VISN(540,mix(1500,1700,es(u/1.6)),1.9,t,{p:'proud',m:'anger',noshadow:1}));spdL(t,'255,240,160',10)}],
 [c-.12,u=>{sky(['#2a5ab0','#8ac0f0','#fff0d0']);rays(540,950,t,'255,255,255',.3);light(DY,()=>{CAMQ(210,1620,1.5,t,{p:'proud',m:'smile'});JANT(880,1620,1.45,t,{p:'hips',m:'smile',flip:1});VISN(545,1700,1.8,t,{p:'hips',m:'smile'})})}],
 [d-.12,u=>{facU(t,{sky:['#100810','#2a141c','#6a2a24']});light(ULR,()=>ULT(540,1700,1.9,t,{p:'sad',m:'sad'}))}]]);
 LB('วิชั่น',t,at(8,'วิชั่น')-.05,b-.12,GRN,210);LB('เลือกฮีโร่!',t,at(8,'ยืนข้าง')-.05,d-.12,SEA,170);LB('ทรยศเขา',t,at(8,'ทรยศ')-.05,99,RDD,190)},
// 9 adamantium
t=>{const b=at(9,'แข็งจน'),c=at(9,'แต่เก่ง');
 SHO(t,[[0,u=>{facU(t);boom(540,1100,520,cl(u/.8));light({sh:'#1a1a3a',k:.4,rim:'#fff',x:1},()=>ULT(540,1700,2.1,t,{p:'proud',c:'#e8eefa',m:'evil'}))}],
 [b-.12,u=>{cityN(t,{sky:['#1a1a3a','#5a3a6a','#e88a5a']});g.fillStyle='#2a2040';g.fillRect(-60,1430,1200,700);light(RDL,()=>{ULT(560,1700,1.9,t,{p:'hips',c:'#e8eefa'});HLK(150,1700,1.3,t,{p:'punch',m:'anger'});CAMQ(950,1690,1.3,t,{p:'punch',m:'anger',flip:1})});for(let i=0;i<3;i++){const v=(t*1.6+i/3)%1;at0([330,760,560][i],[1180,1150,900][i],.5+v,()=>al(1-v,()=>{for(let a=0;a<8;a++)path(`M${Math.cos(a*.785)*30} ${Math.sin(a*.785)*30} L${Math.cos(a*.785)*96} ${Math.sin(a*.785)*96}`,null,'#ffe86a',12)}))}}],
 [c-.12,u=>{sky(['#0c1020','#1f2a44','#4a5a78']);ell(540,1660,500,70,'rgba(0,0,0,.3)');light(NT,()=>ULT(540,1660,1.25,t,{p:'crouch',c:'#c2ccdc',m:'sad'}));glow(540,1200,420,'255,140,80',.18)}]]);
 LB('อดาแมนเทียม',t,at(9,'อดาแมน')-.05,b-.12,SEA,160);LB('ทำลายไม่ได้',t,at(9,'ไม่มีอะไรทำ')-.05,c-.12,ORA,165);LB('อยู่คนเดียว',t,at(9,'อยู่คนเดียว')-.05,99,NVY,175)},
// 10 the bride
t=>{const b=at(10,'โดยลอก'),c=at(10,'ผลก็คือ'),d=at(10,'แล้วก็หนี');
 SHO(t,[[0,u=>{facU(t,{sky:['#2a1030','#7a3a6a','#f0a0a0']});light(WRM,()=>{ULT(290,1690,1.75,t,{p:'plead'});JOCA(770,1690,1.7,t,{p:'stand',shut:u<1.6,flip:1})});for(let i=0;i<5;i++)heartQ(540+Math.sin(t*1.3+i*2)*120,1000-((t*120+i*130)%560),.6+rnd(i)*.3)}],
 [b-.12,u=>{labT(t);wavU(330,800,790,800,t,'#ff8ac0');light(CHL,()=>{JANT(280,1690,1.6,t,{p:'stand',m:'',shut:1});JOCA(820,1690,1.6,t,{p:'stand',flip:1,m:Math.sin(t*5)>0?'':'smile'})})}],
 [c-.12,u=>{sky(['#3a2a5a','#a86a9a','#ffd0c0']);rays(540,900,t,'255,230,220',.25);light(WRM,()=>JOCA(540,1720,2.1,t,{p:'plead',m:'sad'}));heartQ(540,1080,1+.16*Math.sin(t*6))}],
 [d-.12,u=>{cityN(t);roofT(1500);light(NT,()=>{JOCA(mix(330,620,cl(u/1.6)),1650,1.6,t,{p:'run',m:''});CAMQ(920,1640,1.45,t,{p:'reach',m:'smile',flip:1,shield:0});ULT(90,1660,1.3,t,{p:'reach',m:'sad',c:'#8a93a8'})})}]]);
 LB('โจคาสต้า',t,at(10,'โจคาสต้า')-.05,b-.12,PUR,185);LB('มีหัวใจเกินไป',t,at(10,'มีหัวใจ')-.05,d-.12,RDD,150);LB('หนีอีกคน!',t,at(10,'อีกคน')-.05,99,ORA,175)},
