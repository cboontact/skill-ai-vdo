// 7 the goblin's gear
t=>{const b=at(7,'สร้าง'),c=at(7,'กับระเบิด'),d=at(7,'แล้วตั้ง'),e=at(7,'ด้วยการ');
 SHO(t,[[0,u=>{offR(t,{w1:'#141838',w2:'#4a3a6a',sky:['#0a0a14','#1a1a28','#2a2438']});light(NT,()=>NRM(300,1650,1.65,t,{p:'reach',m:'evil',hands:['relax','open']}));al(cl((u-.3)*2),()=>{glow(780,1100,330,'140,230,90',.4);light(NT,()=>GOB(780,1650,1.6,t,{p:'stand',m:'evil',flip:1}))})}],
 [b-.12,u=>{sky(['#2a1a4a','#6a4a9a','#d8b0e0']);rays(540,950,t,'255,255,255',.2);gliQ(540,950,mix(.3,1.7,eoo(u/.5)),t,Math.sin(t*2)*.1)}],
 [c-.12,u=>{sky(['#3a1408','#a8481a','#ffc05a']);rays(540,950,t,'255,240,180',.25);pmkB(540,960,mix(.6,3.4,eoo(u/.4)),t,Math.sin(t*3)*.12)}],
 [d-.12,u=>{sky(['#0a0a14','#2a1a34','#5a2a4a']);glow(540,1150,560,'160,240,90',.25);cel('M250 1500 V760 Q250 620 540 600 Q830 620 830 760 V1500 Z','#5a2a34',{l:13,sx:30});light(NT,()=>GOB(540,1650,1.85,t,{p:'crouch',m:'evil',hands:['fist','fist']}))}],
 [e-.12,u=>{cityN(t);light(NT,()=>{GFL(GOB,780,1150,1.25,t,{m:'evil',talk:1,flip:1},.1);SWG(SPD,330,-120,760,Math.sin(t*2)*.2,1.05,t)});for(let i=0;i<3;i++){const v=(t*1.1+i/3)%1;pmkB(mix(700,250,v),mix(950,1250,v),.55,t,v*7)}}]]);
 LB('เครื่องร่อน',t,b,c-.12,NVY,165);LB('ระเบิดฟักทอง',t,c,d-.12,ORA,150);LB('เจ้าพ่อ',t,at(7,'เจ้าพ่อ')-.05,e-.12,PUR,195)},
// 8 the secret face
t=>{const b=at(8,'แล้วก็ได้'),c=at(8,'ปีเตอร์');
 SHO(t,[[0,u=>{cityN(t);light(NT,()=>{at0(mix(300,560,cl(u/3)),0,1,()=>SWG(SPD,0,-120,860,Math.sin(t*2)*.3,.95,t))});g.fillStyle='#1a1238';g.fillRect(-60,1330,1200,700);light({sh:'#05060f',k:.6,rim:'#c8ff7a',x:1},()=>GOB(860,1740,1.35,t,{p:'crouch',m:'evil',flip:1}))}],
 [b-.12,u=>{sky(['#141838','#3a3a6a','#8a7ab0']);const k=es(cl((u-1.1)/.8));light(NT,()=>halfsQ(540,950,k,()=>CLQ(SPD,540,950,2.4,t,{}),()=>CLQ(SPUQ,540,950,2.4,t,{m:'smile'})))}],
 [c-.12,u=>{const f=at(8,'เพื่อนของ');if(t<f-.1){sky(['#5a9ad0','#b8dcf0','#fff0d0']);light(DY,()=>PET(540,1650,1.9,t,{p:'stand',m:'smile'}))}else{sky(['#0a1a0a','#2a5a1a','#a8d83a']);light(NT,()=>CLQ(GOB,540,1080,1.8,t,{m:'evil',talk:1}));al(since(t,f),()=>{pstR(270,620,1.15,t,PET,{m:'joy'},-.08,'#8ab8d8');pstR(700,620,1.15,t,HRY,{m:'joy'},.07,'#8ab8d8')})}}]]);
 LB('สะกดรอย',t,at(8,'สะกด')-.05,b-.12,NVY,185);LB('ปีเตอร์ พาร์คเกอร์',t,at(8,'ปีเตอร์')-.05,at(8,'เพื่อนของ')-.12,RDD,128)},
// 9 amnesia
t=>{const b=at(9,'เขาลืม'),c=at(9,'ปีเตอร์');
 SHO(t,[[0,u=>{const f=at(9,'โดนไฟฟ้า');labT(t);const z=t>f&&t<f+1.5;light(z?{sh:'#1a2a5a',k:.3,rim:'#e8f4ff',x:1}:CHL,()=>{SPUQ(250,1650,1.6,t,{p:t>f?'reach':'guard',m:t>f?'shock':'anger',hands:['fist','open']});GOB(780,1650,1.65,t,{p:t>f?'hurt':'guard',m:t>f?'shock':'evil',flip:1})});if(z){for(let j=0;j<5;j++){let d='M'+(620+j*80)+' 400',X=620+j*80,Y=400;for(let k=0;k<9;k++){X+=(Math.sin(t*40+j*7+k*3))*70;Y+=130;d+=` L${X} ${Y}`}path(d,null,'#8ad8ff',17);path(d,null,'#fff',7)}}}],
 [b-.12,u=>{sky(['#8ab8c8','#c8e0e4','#f0f4f0']);light(STL,()=>CLQ(NRB,540,1120,1.6,t,{m:'smile'}));const f=at(9,'ลืมแม้');al(1-cl((t-f)/1.1),()=>pstR(540,650-cl((t-f)/1.1)*160,1.2,t,GOB,{m:'evil'},.05,'#8a6ab0'));if(t>f)for(let i=0;i<16;i++){const v=cl((t-f)/1.4);circ(540+(rnd(i)-.5)*320,560-v*260-rnd(i+4)*120,11*(1-v),'#8a6ab0')}}],
 [c-.12,u=>{sky(['#2a3a5a','#6a7aa0','#e0c8b8']);const f=at(9,'ไม่บอก');light(STL,()=>{if(t<f-.2)CLQ(PET,540,900,2.5,t,{m:'sad'});else{PET(290,1650,1.7,t,{p:'sad',m:'sad'});HRY(780,1650,1.7,t,{p:'talk',m:'joy',flip:1,hands:['relax','open']})}})}]]);
 LB('ลืมทุกอย่าง',t,at(9,'ลืมทุก')-.05,at(9,'ปีเตอร์')-.12,SEA,160);LB('ความลับ',t,at(9,'ไม่บอก')-.05,99,PUR,190)},
// 10 Harry
t=>{const b=at(10,'แต่ที่บ้าน'),c=at(10,'พอแฮร์รี่'),d=at(10,'นอร์แมน');
 SHO(t,[[0,u=>{sky(['#7ac0e8','#c8ecf0','#fff4d0']);for(let i=0;i<8;i++){const X=i*150-20;ell(X,1290,120,150,i%2?'#6ab05a':'#5a9a4e')}g.fillStyle='#8ac070';g.fillRect(-60,1370,1200,700);light(DY,()=>{HRY(320,1650,1.75,t,{p:'talk',m:'joy',hands:['relax','open']});PET(770,1650,1.75,t,{p:'stand',m:'joy',flip:1})})}],
 [b-.12,u=>{offR(t,{w1:'#4a5a8a',w2:'#c89a8a'});light(STL,()=>{NRM(760,1600,1.5,t,{p:'hips',m:'anger'});HRY(300,1660,1.7,t,{p:'sad',m:'sad'})});cel('M560 1390 H1140 V1700 H560 Z','#6a4a34',{l:12,sx:20});for(let i=0;i<4;i++)cel(`M${620+i*110} ${1330-i%2*40} h90 v${60+i%2*40} h-90 Z`,'#f4ecd8',{l:6,rim:0})}],
 [c-.12,u=>{sky(['#1a2438','#3a4a64','#7a8aa0']);g.fillStyle='#1c2838';g.fillRect(-60,1390,1200,700);light(CHL,()=>{bedQ(470,1590,1.15,t,HRS,{m:'tired',shut:1});});const f=at(10,'เครียด');light(f<t?{sh:'#0a1408',k:.5,rim:'#a8ff6a',x:1}:CHL,()=>NRM(860,1680,1.5,t,{p:t>f?'hurt':'sad',m:t>f?'fear':'sad',flip:1}))}]]);
 LB('แฮร์รี่',t,.1,b-.12,ORA,195);LB('ไม่เคยมีเวลาให้',t,at(10,'ไม่เคย')-.05,c-.12,NVY,140);LB('ป่วยหนัก',t,at(10,'ป่วย')-.05,99,RDD,180)},
// 11 the laugh returns
t=>{const b=at(11,'กอบลิน'),c=at(11,'เขารู้');
 SHO(t,[[0,u=>{sky(['#0a0a14','#1a2a1a','#3a5a2a']);light({sh:'#05080a',k:.65,rim:'#a8ff6a',x:1},()=>CLQ(NRM,540,940,2.5,t,{m:u>.9?'evil':'fear'}));if(u>.4)haha(500,560,t,u-.4,.75)}],
 [b-.12,u=>{offR(t,{w1:'#141838',w2:'#6a3a5a',sky:['#0a0a14','#1a1a28','#2a2438']});const k=since(u,.1);light(NT,()=>GOB(540,1650,1.95,t,{p:'proud',m:'evil',hands:['fist','fist']}));if((t*1.1)%1<.1)flash(.45)}],
 [c-.12,u=>{sky(['#14081a','#3a1a4a','#7a3a6a']);light(NT,()=>CLQ(GOB,540,1130,1.7,t,{m:'evil'}));pstR(540,600,1.75,t,GWS,{m:'joy'},Math.sin(t*2)*.05,'#e8b0c0');const f=at(11,'เจ็บที่สุด');if(t>f){glow(540,600,320,'255,60,60',.35);path('M400 440 L680 760 M680 440 L400 760',null,`rgba(224,32,48,${cl((t-f)*3)})`,26)}}]]);
 LB('กลับมาแล้ว',t,at(11,'จำได้')-.05,c-.12,GRN,165)},
// 12 the bridge
t=>{const b=at(12,'สไปเดอร์'),c=at(12,'แต่กอบลิน');
 SHO(t,[[0,u=>{const f=at(12,'ไปไว้');if(t<f-.15){sky(['#e88aa0','#ffc8b0','#fff0d8']);for(let i=0;i<7;i++){const v=(t*.25+i/7)%1;at0(100+i*150,1500-v*1100,.5+rnd(i)*.4,()=>path('M0 30 C-60 -14 -34 -60 0 -30 C34 -60 60 -14 0 30 Z','rgba(255,90,120,.7)'))}light(WRM,()=>{PET(300,1650,1.7,t,{p:'stand',m:'smile'});GWS(760,1650,1.7,t,{p:'stand',m:'joy',flip:1})})}else{brdQ(t);light(NT,()=>{GWS(272,690,.72,t,{p:'sad',shut:1,m:'',noshadow:1});GFL(GOB,740,1010,1,t,{m:'evil',talk:1,flip:1})})}}],
 [b-.12,u=>{brdQ(t);light(NT,()=>{GWS(272,690,.72,t,{p:'sad',shut:1,m:'',noshadow:1});at0(mix(1000,640,es(u/1.8)),0,1,()=>SWG(SPD,0,-300,1150,mix(.5,-.15,es(u/1.8)),1,t))});spdL(t,'255,255,255',8)}],
 [c-.12,u=>{const f=at(12,'ผลักเธอ');brdQ(t,{sky:['#200a18','#5a1a3a','#d85a4a']});light(RDL,()=>{const k=cl((t-f)/1.3);at0(290+k*250,mix(500,1180,k*k),1,()=>GWS(0,190-YOF*0,.8,t,{p:'shout',shut:1,m:'',noshadow:1}),k*1.6);GFL(GOB,mix(880,690,eoo(u/.8)),900,1,t,{p:'punch',m:'evil',talk:1,flip:1})})}]]);
 LB('เกวน สเตซี่',t,at(12,'เกวน')-.05,at(12,'ไปไว้')-.2,PUR,165)},
