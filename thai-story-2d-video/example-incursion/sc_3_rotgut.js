// 11 they ate the surfer, then Galactus
t=>{const b=at(11,'แล้วก็ได้พลัง'),c=at(11,'พอกาแลคตัส'),d=at(11,'ก็โดนกิน');
 SHO(t,[[0,u=>{ruinC(t);const k=cl(u/1.2);light(CHL,()=>BRDS(SVRQ,540,1120,1.4,t,{m:'shock',hands:['open','open']},Math.sin(t*9)*.08));light(ZMB,()=>{ZHK(mix(-250,210,k),1640,1.5,t,{m:'anger',p:'reach'});ZCP(mix(1330,860,k),1650,1.5,t,{p:'reach',m:'evil',flip:1});ZSP(540,mix(2400,1850,k),1.4,t,{p:'swing'})});if(u>1.15)boom(540,1000,500,cl((u-1.15)/.6))}],
 [b-.12,u=>{spcE(t);light({sh:'#1a1040',k:.4,rim:'#fff',x:1},()=>{[[ZSP,540,1560,1.5],[ZCP,210,1400,1.15],[ZGM,880,1380,1.2],[ZHK,760,1120,.85],[ZWV,300,1120,.95]].forEach(([F,X,Y,s],i)=>{glow(X,Y-300*s,330*s,'190,230,255',.75+.2*Math.sin(t*6+i));F(X,Y+Math.sin(t*2+i)*16,s,t+i,{p:i%2?'proud':'hips',m:'evil',noshadow:1})})})}],
 [c-.12,u=>{spcE(t,{p:[[170,520,70,'#e8a05a'],[930,1420,90,'#8a6ad8']]});light(RDL,()=>GLQ1(540,mix(2500,1900,eoo(u/.9)),2.45,t,{p:'proud',m:'anger'}));light(ZMB,()=>[ZSP,ZCP,ZGM,ZHK].forEach((F,i)=>F([150,330,760,940][i],[1500,1640,1650,1480][i],.5,t+i,{p:'guard',m:'evil',noshadow:1,flip:i>1})))}],
 [d-.12,u=>{sky(['#2a1a4a','#8a4ab0','#f0ff8a']);rays(540,900,t*4,'255,255,200',.45);light(ZMB,()=>{GLQ1(540,1900,2.2,t,{p:'hurt',m:'shock',hands:['open','open']});ZSP(200,1160,.95,t,{p:'swing',noshadow:1});ZHK(900,1240,.85,t,{p:'swing',m:'anger',flip:1,noshadow:1});ZCP(800,720,.7,t,{p:'swing',flip:1,noshadow:1,m:'evil'})});at0(330,700,since(u,.1),()=>txt('งั่ม!',0,0,180,'#e8ff6a','center',IK,36),-.15)}]]);
 LB('พลังจักรวาล!',t,at(11,'พลังจักร')-.05,c-.12,SEA,165);LB('ผู้กลืนดวงดาว',t,at(11,'ผู้กลืน')-.05,d-.12,PUR,155);LB('โดนกินเอง!',t,at(11,'โดนกิน')-.05,99,RDD,180)},
// 12 forty years
t=>{const b=at(12,'สี่สิบปี'),c=at(12,'จนทั้ง');
 SHO(t,[[0,u=>{spcE(t);spdL(t,'200,230,255',18);light({sh:'#1a1040',k:.4,rim:'#fff',x:1},()=>[[ZSP,230,1560,1.05],[ZCP,800,1600,1.05],[ZGM,520,1080,1.05]].forEach(([F,X,Y,s],i)=>{glow(X,Y-300*s,300*s,'190,230,255',.7);F(X+Math.sin(t*2+i)*24,Y,s,t+i,{p:'swing',m:'evil',noshadow:1,r:.15,flip:i==1})}))}],
 [b-.12,u=>{spcE(t);const P=[['#e8a05a',230,650,150],['#5ab0e8',800,800,180],['#8ad06a',300,1180,140],['#d86a9a',790,1330,160],['#ffe08a',540,960,90]];P.forEach(([c,X,Y,r],i)=>{const k=cl((u-.5-i*.42)/.35);if(k<1){circ(X,Y,r+7,IK);circ(X,Y,r,c);ell(X-r*.3,Y-r*.35,r*.34,r*.2,'rgba(255,255,255,.35)');if(k>0)circ(X+r*(1.5-k*1.5),Y,r*1.1*k+6,'#120c36')}else{g.strokeStyle='rgba(255,255,255,.2)';g.lineWidth=5;g.beginPath();g.arc(X,Y,r,0,7);g.stroke()}});light(ZMB,()=>[ZSP,ZCP,ZHK].forEach((F,i)=>F(540+Math.cos(t*1.3+i*2.1)*360,1150+Math.sin(t*1.3+i*2.1)*330,.5,t+i,{p:'reach',m:'evil',noshadow:1})))}],
 [c-.12,u=>{sky(['#0a0a24','#14143e','#22225a']);for(let i=0;i<26;i++){const v=(t*.05+rnd(i))%1;circ(rnd(i+5)*1080+Math.sin(t*.7+i)*40,1900-v*1900,4+rnd(i)*6,`rgba(150,160,220,${.3*Math.sin(v*3.14)})`)};const f=at(12,'เงียบ');for(let i=0;i<60;i++){const o=cl(1.2-u*.7-rnd(i)*.5);if(o>0)circ(rnd(i)*1080,rnd(i+60)*1900,3,`rgba(255,255,255,${o})`)}light({sh:'#05050f',k:.65,rim:'#8ac0ff',x:1},()=>ZSP(540,1400+Math.sin(t*1.2)*26,1.1,t,{p:'sad',noshadow:1,r:Math.sin(t*.8)*.08}))}]]);
 LB('40 ปี',t,at(12,'สี่สิบปี')-.05,c-.12,ORA,230);LB('เงียบสนิท',t,at(12,'เงียบ')-.05,99,NVY,180)},
// 13 back to Earth
t=>{const b=at(13,'แล้วก็พบ'),c=at(13,'ในเมือง');
 SHO(t,[[0,u=>{spcE(t);const r=mix(120,330,es(u/2));circ(540,1000,r+8,IK);circ(540,1000,r,'#7a7a5a');for(let i=0;i<6;i++)ell(540+Math.cos(i*1.9)*r*.55,1000+Math.sin(i*2.3)*r*.55,r*.3,r*.18,'#5a5a44');light(ZMB,()=>[ZSP,ZCP,ZGM].forEach((F,i)=>F([240,540,850][i],[1560,1660,1540][i],.8,t+i,{p:'hips',m:'',noshadow:1})))}],
 [b-.12,u=>{wakN(t);light(DY,()=>{WKM(260,1620,1.6,t,{p:'guard',m:'fear'});WKW(800,1630,1.6,t,{p:'plead',m:'fear',flip:1});WKK(530,1700,1.6,t,{m:'shock',hands:['open','open']})})}],
 [c-.12,u=>{wakN(t);light(DY,()=>{WKW(540,1670,1.9,t,{p:'proud',m:''});WKM(180,1640,1.5,t,{p:'proud',m:''});WKK(880,1700,1.6,t,{m:'smile',p:'hips'})})}]]);
 LB('กลับมาโลก',t,at(13,'กลับมาโลก')-.05,b-.12,NVY,170);LB('ยังมีคนรอด!',t,at(13,'ยังมีคน')-.05,c-.12,GRN,170);LB('ชาววาคานด้า',t,at(13,'วาคานด้า')-.05,99,PUR,160)},
// 14 the twist
t=>{const b=at(14,'ซอมบี้บางคน'),c=at(14,'สี่สิบปีที่'),d=at(14,'แค่ไม่');
 SHO(t,[[0,u=>{sky(['#1a1a3a','#5a4a8a','#f0c8a0']);rays(540,900,t,'255,240,200',.3);at0(540,900,since(u,.05),()=>txt('?',0,150,520,'#fff','center',IK,60),Math.sin(t*2)*.1)}],
 [b-.12,u=>{const f=at(14,'ความหิวจะ');cellR(t);light(CHL,()=>ZSP(540,1690,1.9,t,{p:t>f?'proud':'crouch',hands:['open','open']}));if(t<f){const n=Math.floor(u*2.3)+1;rr(700,600,270,230,20,IK);rr(710,610,250,210,16,'#fff');g.fillStyle='#c8402a';g.fillRect(710,610,250,60);txt('วันที่',835,656,48,'#fff','center');txt(String(Math.min(21,n*3)),835,790,130,'#2a2a3a','center')}else glow(540,900,560*cl((t-f)/.6),'255,250,210',.5)}],
 [c-.12,u=>{spcE(t);const f=at(14,'พวกเขาหยุด');light(ZMB,()=>[[ZCP,230,1560,1.35],[ZGM,850,1540,1.35],[ZSP,540,1680,1.5]].forEach(([F,X,Y,s],i)=>F(X,Y,s,t+i,{p:t>f?'sad':'stand',m:t>f?'shock':'',noshadow:1})))}],
 [d-.12,u=>{sky(['#0a0a14','#1a1a2a','#3a3a4a']);light(NT,()=>CLQ(ZGM,540,950,2.5,t,{m:'sad',tear:1}))}]]);
 LB('ที่พลิกเรื่อง',t,at(14,'ที่พลิก')-.05,b-.12,PUR,165);LB('ความหิวหายเอง!',t,at(14,'ความหิวจะ')-.05,c-.12,GRN,145);LB('หยุดได้ตลอด',t,at(14,'หยุดได้')-.05,d-.12,ORA,165);LB('แค่ไม่เคยลอง',t,at(14,'ไม่เคยลอง')-.05,99,RDD,160)},
// 15 last stand
t=>{const b=at(15,'ส่วนฮัลค์'),c=at(15,'แล้วซอมบี้');
 SHO(t,[[0,u=>{wakN(t);light(DY,()=>{WKW(190,1560,1.3,t,{m:'smile'});WKK(900,1620,1.5,t,{m:'joy',hands:['open','open']});ZGM(780,1640,1.5,t,{p:'proud',m:'',flip:1});ZSP(440,1700,1.75,t,{p:'hips',hands:['fist','fist']})})}],
 [b-.12,u=>{wakN(t);const f=at(15,'ก็อาละวาด');light(RDL,()=>ZHK(540+(t>f?Math.sin(t*26)*9:0),1740,2.1,t,{p:t>f?'shout':'loom',m:'anger',yell:t>f}));if(t>f)dust(540,1700,t,cl((t-f)/.9))}],
 [c-.12,u=>{wakN(t);dimD(540,860,mix(60,360,eoo(u/.6)),t);light(ZMB,()=>[ZCP,ZWV,ZHP].forEach((F,i)=>{const k=cl((u-.5-i*.3)/1);if(k<1)at0(mix([170,540,900][i],540,k),mix(1500,860,k),1-k*.85,()=>F(0,-YOF,1.2,t+i,{p:'hurt',m:'shock',hands:['open','open'],noshadow:1}),k*5)}))}]]);
 LB('ยืนข้างมนุษย์',t,at(15,'ยืนข้าง')-.05,b-.12,GRN,155);LB('ครั้งสุดท้าย',t,at(15,'เป็นครั้ง')-.05,c-.12,RDD,165);LB('ไปอีกโลกหนึ่ง',t,at(15,'ถูกส่ง')-.05,99,PUR,155)},
// 16 the thought
t=>{const b=at(16,'แต่น่ากลัว'),c=at(16,'แค่แพ้');
 SHO(t,[[0,u=>{ruinC(t);light(ZMB,()=>zGang(t,1680,1.5));mistZ(t)}],
 [b-.12,u=>{const k=.5+.5*Math.sin(u*1.6-1.2);sky(['#2a3a5a','#8a9a8a','#f0e0a0']);light(WRM,()=>halfsQ(540,950,k,()=>CLQ(ZSP,540,950,2.3,t,{}),()=>CLQ(SPL5,540,950,2.3,t,{})))}],
 [c-.12,u=>{cityN(t,{sky:['#1a2a5a','#e88a5a','#ffe0a0']});roofT(1480);light(WRM,()=>ZSP(540,1680,1.8,t,{p:'sad'}));glow(540,500,700,'255,230,170',.35*cl(u/2))}]]);
 LB('ยังเป็นคนเดิม',t,at(16,'คนเดิม')-.05,c-.12,SEA,155);LB('แพ้ความอยาก',t,at(16,'แพ้ความ')-.05,99,RDD,165)},
