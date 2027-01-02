// 11 Doom puts all in one head
t=>{const b=at(11,'ผลคือ'),c=at(11,'จนเขา');
 SHO(t,[[0,u=>{facU(t,{sky:['#0a1a14','#1a4a34','#5a9a5a']});light(CHL,()=>{DMQ(270,1680,1.8,t,{p:'talk'});ULT(800,1690,1.6,t,{p:'stand',shut:1,flip:1})});for(let i=0;i<4;i++){const v=(t*.6+i/4)%1;coreU(mix(330,800,v),mix(700+i*60,900,v),.28*(1-v*.4),t+i,['255,110,50','90,200,255','160,255,120','255,120,220'][i])}}],
 [b-.12,u=>{sky(['#1a0a1a','#5a1a2a','#e8703a']);light(ULR,()=>CLQ(ULT,540,990,1.9,t,{yell:1}));const n=Math.min(12,Math.floor(u*4)+1);for(let i=0;i<n;i++){const A=i*.524+t*.25,X=540+Math.cos(A)*390,Y=920+Math.sin(A)*390;at0(X,Y,.78,()=>ulH(['#a8a08a','#8aa0a8','#a88a9a','#d0d8e8'][i%4],['255,80,40','90,200,255','160,255,120'][i%3])(t+i,0,{talk:1}),Math.sin(t*6+i)*.14)}}],
 [c-.12,u=>{sky(['#1a0a1a','#5a1a2a','#e8703a']);light(ULR,()=>ULT(540+Math.sin(t*34)*8,1720,2.1,t,{p:'hurt',yell:1}));for(let i=0;i<4;i++)bltH(540,760,120+i*280,520+(i%2)*120,t+i,1,10,'#ffb03a')}]]);
 LB('ด็อกเตอร์ดูม',t,at(11,'ด็อกเตอร์')-.05,b-.12,GRN,165);LB('ทะเลาะกันเอง',t,at(11,'ทะเลาะ')-.05,c-.12,ORA,155);LB('แทบเสียสติ',t,at(11,'แทบเสีย')-.05,99,RDD,175)},
// 12 the twelfth
t=>{const b=at(12,'เขาช่วย'),c=at(12,'ก่อนดับ');
 SHO(t,[[0,u=>{const f=at(12,'อยากคืนดี');if(t<f){facU(t);light(ULR,()=>{for(const i of[0,1,3,4])ULT([110,310,540,770,970][i],1620,1.15,t+i,{c:'#8a93a8'});ULT(540,1690,1.6,t,{p:'stand',calm:1,g:'110,210,255',c:'#d8e4f4'})})}else{hseR(t);light(CHL,()=>{ULT(760,1690,1.7,t,{p:'plead',calm:1,g:'110,210,255',c:'#d8e4f4',flip:1});HPM(290,1690,1.65,t,{p:'stand',m:'shock'})})}}],
 [b-.12,u=>{facU(t);light(ULR,()=>{HPM(190,1710,1.4,t,{p:'crouch',m:'fear'});ULT(500,1700,1.75,t,{p:'guard',calm:1,g:'110,210,255',c:'#d8e4f4'});ULT(930,1690,1.7,t,{p:'punch',yell:1,flip:1,c:'#8a93a8'})});const v=(t*1.5)%1;at0(700,1120,.6+v,()=>al(1-v,()=>{for(let a=0;a<8;a++)path(`M${Math.cos(a*.785)*30} ${Math.sin(a*.785)*30} L${Math.cos(a*.785)*110} ${Math.sin(a*.785)*110}`,null,'#8ae0ff',12)}))}],
 [c-.12,u=>{const f=at(12,'ดีใจที่');sky(['#1a2040','#4a5a8a','#f0c0a0']);const e=1-cl((t-f-1.4)/1);light(WRM,()=>{HPM(290,1700,1.65,t,{p:'plead',m:'sad',tear:t>f});ULT(740,1710,1.65,t,{p:'knees',calm:1,g:`${Math.round(110*e)},${Math.round(210*e)},${Math.round(255*e)}`,c:'#d8e4f4',shut:e<.1,flip:1,talk:t<f+1.3})});glow(740,1000,300*e,'140,220,255',.4)}]]);
 LB('ร่างที่ 12',t,at(12,'ร่างที่สิบ')-.05,at(12,'อยากคืนดี')-.1,SEA,185);LB('ช่วยพ่อ',t,b,c-.12,GRN,200);LB('ดีใจที่ได้ช่วยพ่อ',t,at(12,'ดีใจ')-.05,99,PUR,130)},
// 13 merged
t=>{const b=at(13,'ในศึก'),c=at(13,'พ่อกับลูก');
 SHO(t,[[0,u=>{facU(t);light(ULR,()=>CLQ(ULT,540,940,2.4,t,{m:'evil'}))}],
 [b-.12,u=>{sky(['#2a0a1a','#8a2a2a','#ffc06a']);rays(540,950,t*4,'255,240,200',.4);const k=es(cl((u-.6)/1.6));light(ULR,()=>{if(k<1){ULT(mix(860,560,k),1700,1.9,t,{p:'reach',flip:1,yell:1});HPM(mix(200,520,k),1700,1.8,t,{p:'hurt',m:'shock'})}else FUSU(540,1710,2,t,{p:'hips'})});if(k>=.96)flash(1-cl((u-2.15)/.5),'255,220,150')}],
 [c-.12,u=>{sky(['#14080c','#4a1a1a','#c85a2a']);light(ULR,()=>CLQ(FUSU,540,940,2.6,t,{m:'sad'}))}]]);
 LB('หลอมรวมกัน!',t,at(13,'หลอมรวม')-.05,c-.12,RDD,160);LB('ในหัวเดียวกัน',t,at(13,'หัวเดียวกัน')-.05,99,PUR,155)},
// 14 self-love
t=>{const b=at(14,'ทำให้เขารัก'),c=at(14,'อาวุธ'),d=at(14,'แต่คือสิ่ง');
 SHO(t,[[0,u=>{spcE(t);light(WRM,()=>SFXQ(540,1740,1.9,t,{p:'proud',m:'smile'}));glow(540,900,500,'255,200,120',.4)}],
 [b-.12,u=>{sky(['#3a1a4a','#c86a8a','#ffe0b0']);rays(540,950,t,'255,240,220',.35);light(WRM,()=>{FUSU(660,1700,1.85,t,{p:'plead',m:'shock',flip:1});SFXQ(190,1700,1.5,t,{p:'reach',m:'smile'})});for(let i=0;i<7;i++){const v=(t*.5+i/7)%1;heartQ(mix(280,660,v),1040-Math.sin(v*3.14)*260+i*12,.4+.5*v)}}],
 [c-.12,u=>{sky(['#2a1a2a','#6a3a4a','#d8a08a']);at0(540,930,1,()=>{cel('M-250 -60 H190 V-10 H250 V40 H30 L0 90 H-40 L-60 200 H-190 L-150 60 H-250 Z','#4a5268',{l:14,sx:12});path('M-250 -20 H190',null,'#7a8aa8',9)},-.08);const k=eoo(cl((t-at(14,'ไม่ใช่ปืน'))/.35));if(k>0){path(`M240 620 L${mix(240,840,k)} ${mix(620,1230,k)}`,null,IK,66);path(`M240 620 L${mix(240,840,k)} ${mix(620,1230,k)}`,null,'#e8303a',44)}}],
 [d-.12,u=>{sky(['#3a2a4a','#a86a7a','#ffe0c0']);light(WRM,()=>CLQ(FUSU,540,960,2.3,t,{m:'sad',tear:1,shut:u>1.4}));heartQ(540,1290-100*cl(u/1.5),.9+.1*Math.sin(t*5))}]]);
 LB('สตาร์ฟ็อกซ์',t,at(14,'สตาร์')-.05,b-.12,ORA,170);LB('รักตัวเอง',t,at(14,'รักตัวเอง')-.05,c-.12,PUR,185);LB('ไม่ใช่ปืน',t,at(14,'ไม่ใช่ปืน')-.05,d-.12,RDD,180)},
// 15 the thought
t=>{const b=at(15,'แต่ก็ได้'),c=at(15,'บางที'),d=at(15,'คือสิ่ง');
 SHO(t,[[0,u=>{labT(t);light(CHL,()=>{HPM(290,1690,1.7,t,{p:'proud',m:'smile'});ULT(790,1690,1.65,t,{p:'proud',flip:1})});wavU(360,800,740,800,t)}],
 [b-.12,u=>{const k=.5+.45*Math.sin(u*1.5-1);sky(['#1a0a14','#4a1a24','#c85a3a']);light(ULR,()=>halfsQ(540,950,k,()=>CLQ(HPM,540,950,2.3,t,{m:'anger'}),()=>CLQ(ULT,540,950,2.3,t,{m:'anger'})))}],
 [c-.12,u=>{sky(['#10182a','#26344a','#6a7a8a']);light(NT,()=>HPM(540,1690,1.9,t,{p:'sad',m:'sad'}));path('M480 1350 L525 1280 L500 1220 L555 1150',null,'#ff8a3a',10);glow(515,1250,120,'255,140,60',.6)}],
 [d-.12,u=>{sky(['#3a2a4a','#c8705a','#ffd89a']);glow(540,760,700,'255,230,180',.5);light({sh:'#2a1020',k:.55,rim:'#ffe8b0',x:1},()=>{HPM(350,1690,1.6,t,{p:'stand',m:'sad'});VISN(820,1700,1.4,t,{p:'stand',m:'',flip:1});ULT(590,1690,1.35,t,{p:'sad',m:'sad',c:'#9aa4b8'})})}]]);
 LB('เกลียดตัวเอง',t,at(15,'ความเกลียด')-.05,c-.12,RDD,160);LB('แผลที่ส่งต่อ',t,at(15,'เราส่งต่อ')-.05,99,NVY,165)},
