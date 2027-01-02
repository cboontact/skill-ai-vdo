const S=[
// 1 no one left
t=>{const b=at(1,'ไม่เหลือใคร'),c=at(1,'เพราะฮีโร่');
 SHO(t,[[0,u=>{ruinC(t);light(ZMB,()=>ZCP(540,1700+u*-20,2,t,{p:'hips',m:'',hands:['fist','relax']}));g.fillStyle='rgba(8,10,20,.45)';g.fillRect(-60,-60,1200,2040)}],
 [b-.12,u=>{ruinC(t,{n:4});for(let i=0;i<7;i++){const v=(t*.3+rnd(i))%1;at0(mix(-60,1140,v),1480+rnd(i)*260+Math.sin(t*3+i)*30,1,()=>{g.fillStyle='#d8d4b8';g.fillRect(-30,-20,60,40);path('M-20 -6 h40 M-20 6 h30',null,'#7a7a6a',4)},v*9)}light(ZMB,()=>ZSP(540,1620,1.2,t,{p:'sad'}));mistZ(t)}],
 [c-.12,u=>{sky(['#101a10','#3a5a2a','#c8d84a']);rays(540,900,t*2,'230,255,140',.25);light(ZMB,()=>zGang(t,1700,1.55+u*.05));mistZ(t,6)}]]);
 LB('ไม่เหลือใครแล้ว',t,b,c-.1,NVY,145);LB('กินหมดแล้ว!',t,at(1,'กินทุกคน')-.05,99,RDD,170)},
// 2 title
t=>{const b=at(2,'โลกที่'),c=at(2,'กลายเป็น'),d=at(2,'เล่าจาก');
 SHO(t,[[0,u=>{sky(['#1a1030','#4a6a2a','#d8e85a']);rays(540,950,t,'240,255,170',.3);light(ZMB,()=>CLQ(ZSP,540,930,2.5,t,{}))}],
 [b-.12,u=>{cityN(t,{sky:['#3a8ad8','#9ad0f4','#fff0c8']});roofT(1500);light(DY,()=>{GMNQ(840,1600,1.6,t,{p:'hips',m:'smile',flip:1});CAMQ(250,1600,1.6,t,{p:'hips',m:'smile'});SPL5(545,1680,1.65,t,{p:'proud'})})}],
 [c-.12,u=>{ruinC(t);light(ZMB,()=>{ZGM(840,1600,1.6,t,{p:'loom',m:'evil',flip:1});ZCP(250,1600,1.6,t,{p:'loom',m:'evil'});ZSP(545,1680,1.65,t,{p:'loom'})});if(u<.3)flash(1-u/.3,'200,255,120')}],
 [d-.12,u=>crdQ(t,u,[[60,540,460,540,-.03,['#2a5ab0','#8ac0f0'],()=>CLQ(QKS,290,800,1.35,t,{m:'smirk'})],[560,570,460,510,.03,['#4a1a3a','#c86a5a'],()=>CLQ(MGN,790,810,1.35,t,{m:''})],[90,1110,920,310,0,['#2a1a5a','#8a6ad8'],()=>CLQ(GLQ1,540,1235,1.05,t,{m:''})]])]]);
 LB('มาร์เวลซอมบี้',t,at(2,'มาร์เวล')-.05,b-.12,GRN,155);LB('เก่งที่สุด',t,at(2,'คนเก่ง')-.05,c-.12,SEA,170);LB('น่ากลัวที่สุด',t,at(2,'น่ากลัว')-.05,d-.12,RDD,155);LB('มีสปอยล์!',t,at(2,'มีสปอยล์')-.05,99,RDD,160)},
// 3 the visitor
t=>{const b=at(3,'มีผู้มา'),c=at(3,'ทีมอเวน'),d=at(3,'กัดพวกเขา');
 SHO(t,[[0,u=>{cityN(t);const k=cl((u-.3)/.5);glow(540,620,900*k,'200,160,255',.9*k);if(u>.3)for(let i=0;i<9;i++)bltH(540,620,540+Math.cos(i*.7+t)*520*k,620+Math.sin(i*.7+t)*520*k,t+i,1,12,'#d8c0ff')}],
 [b-.12,u=>{cityN(t);dimD(540,620,230,t);const k=es(u/1);g.fillStyle='#241a44';g.fillRect(-60,1430,1200,700);light(NT,()=>al(.9,()=>ZGM(540,mix(1050,1760,k),mix(.4,1.5,k),t,{p:k<1?'hurt':'crouch',m:''})));if(u>1)dust(540,1700,t,cl((u-1)/.8))}],
 [c-.12,u=>{cityN(t,{sky:['#1a1a4a','#4a5ab0','#e8a07a']});g.fillStyle='#2a2450';g.fillRect(-60,1430,1200,700);const k=eoo(u/1);light(NT,()=>{ZGM(890,1680,1.45,t,{p:'crouch',m:'',flip:1});CAMQ(mix(-300,250,k),1650,1.6,t,{p:k<1?'run':'talk',m:'sad',shield:0});SPL5(mix(-500,560,k),1720,1.45,t,{p:k<1?'run':'reach'})})}],
 [d-.12,u=>{sky(['#2a1a0a','#8a3a1a','#e8e84a']);rays(540,900,t*4,'240,255,150',.4);light(ZMB,()=>{ZGM(720,1730,2,t,{p:'swing',m:'anger',yell:1,flip:1});SPL5(190,1740,1.5,t,{p:'hurt'})});if(u<.3)flash(1-u/.3);at0(470,760,since(u,.05),()=>txt('งั่ม!!',0,0,230,'#e8ff6a','center',IK,40),-.1)}]]);
 LB('จากอีกจักรวาล',t,at(3,'จากอีก')-.05,c-.12,PUR,150);LB('รีบไปช่วย',t,at(3,'รีบไป')-.05,at(3,'แต่แขก')-.1,SEA,165)},
// 4 still clever
t=>{const b=at(4,'ร่างตาย'),c=at(4,'แต่ยังพูดได้'),d=at(4,'มีแค่');
 SHO(t,[[0,u=>{ruinC(t);light(ZMB,()=>zGang(t,1680,1.5));mistZ(t)}],
 [b-.12,u=>{const k=es(cl((u-.35)/.8));sky(['#1a2a2a','#4a6a4a','#c8d08a']);light(WRM,()=>halfsQ(540,950,k,()=>CLQ(ZHP,540,950,2.3,t,{m:''}),()=>CLQ(HPM,540,950,2.3,t,{m:''})))}],
 [c-.12,u=>{sky(['#3a5a2a','#8aa84a','#f0f0a0']);const C=['พูดได้','คิดได้','มีพลัง'],A=[c,at(4,'คิดได้'),at(4,'พลัง')];light(ZMB,()=>{ZSP(240,1660,1.5,t,{p:'talk'});al(t>A[1]-.1?1:.25,()=>ZHP(560,1620,1.45,t,{p:'proud',m:'smirk'}));al(t>A[2]-.1?1:.25,()=>ZHK(870,1610,1.35,t,{m:'anger',flip:1}))});C.forEach((s,i)=>{const k=since(t,A[i]);if(k>0)at0([215,545,845][i],[690,610,540][i],k,()=>{rr(-145,-66,290,112,40,IK);rr(-137,-58,274,96,34,'#fff');txt(s,0,18,78,'#2a4a1a','center')})})}],
 [d-.12,u=>{sky(['#0a100a','#2a3a1a','#7a8a2a']);light(ZMB,()=>CLQ(ZCP,540,930,2.6+u*.05,t,{m:'evil'}));const f=at(4,'คือความ');if(t>f)for(let i=0;i<7;i++){const v=(t*1.2+i/7)%1;g.strokeStyle=`rgba(232,255,106,${1-v})`;g.lineWidth=12;g.beginPath();g.arc(540,1180,80+v*520,0,7);g.stroke()}}]]);
 LB('ไม่เหมือนที่เคยเห็น',t,at(4,'ไม่เหมือน')-.05,b-.12,GRN,120);LB('ความหิว',t,at(4,'ความหิว')-.05,99,RDD,220)},
// 5 Quicksilver
t=>{const b=at(5,'แต่แล้ว'),c=at(5,'ก็โดนกัด'),d=at(5,'เขาวิ่งรอบ');
 SHO(t,[[0,u=>{sky(['#1a3a6a','#3a7ab0','#9ad8e8']);at0(540,900,1,()=>{cel('M-380 -160 Q-300 -280 -120 -260 Q60 -300 200 -240 Q340 -220 330 -60 Q380 60 260 160 Q140 300 -20 250 Q-180 330 -260 180 Q-420 60 -380 -160 Z','#6ab06a',{l:12,sx:20});const k=.2+.35*es(u/2.4);for(let i=0;i<16;i++)circ(120+Math.cos(i*2.4)*i*14*k*2,-20+Math.sin(i*2.4)*i*13*k*2,34*k*1.6,'rgba(210,240,60,.85)')});path('M150 540 H930 V1250 H150 Z',null,'#fff',12)}],
 [b-.12,u=>{cityN(t,{sky:['#3a8ad8','#9ad0f4','#fff0c8']});g.fillStyle='#5a6a8a';g.fillRect(-60,1430,1200,700);spdL(t,'255,255,255',26);const X=540+Math.sin(t*9)*12;for(let i=3;i>0;i--)al(.2,()=>light(DY,()=>QKS(X-i*130,1660,1.75,t-i*.05,{p:'run',m:'smirk'})));light(DY,()=>QKS(X+60,1660,1.75,t,{p:'run',m:'smirk'}))}],
 [c-.12,u=>{sky(['#2a3a1a','#7a9a2a','#f0ff8a']);rays(540,900,t*3,'240,255,150',.35);light(ZMB,()=>CLQ(u<.45?QKS:ZQK,540,930,2.5,t,{m:u<.45?'shock':'evil'}));if(u>.3&&u<.6)flash(1-(u-.3)/.3,'220,255,110')}],
 [d-.12,u=>{spcE(t);at0(540,950,1,()=>{circ(0,0,372,IK);circ(0,0,360,'#2a6ad8');for(let i=0;i<8;i++)ell(Math.cos(i*1.7)*210,Math.sin(i*2.3)*220,90+rnd(i)*60,56+rnd(i+3)*40,'#4aa85a');const k=cl(u/2.6);g.save();g.beginPath();g.arc(0,0,360,0,7);g.clip();for(let i=0;i<40;i++)if(i/40<k)circ(Math.cos(i*2.4)*Math.sqrt(i)*56,Math.sin(i*2.4)*Math.sqrt(i)*56,62,'rgba(200,230,50,.72)');g.restore();g.strokeStyle='#e8ff6a';g.lineWidth=14;g.beginPath();g.ellipse(0,0,440,130,.3,t*9,t*9+2.6);g.stroke()});const A=t*9+2.6,px=Math.cos(A)*440,py=Math.sin(A)*130;ZQK(540+px*Math.cos(.3)-py*Math.sin(.3),980+px*Math.sin(.3)+py*Math.cos(.3),.42,t,{p:'run',noshadow:1,flip:Math.sin(A)>0})}]]);
 LB('ควิกซิลเวอร์',t,at(5,'ควิก')-.05,c-.12,SEA,160);LB('รอบโลก',t,at(5,'วิ่งรอบ')-.05,at(5,'แล้วโลก')-.1,ORA,190);LB('จบใน ไม่กี่วัน',t,at(5,'จบใน')-.05,99,RDD,160)},
