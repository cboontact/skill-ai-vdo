const VIO='#5f34a0',GRN='#1f7a5a',SEA='#0f6aa8',TEA='#0e7f86',MAG='#b0287e',ORA='#c25a12';
const up1=(t,t0,d=.4)=>ss((t-t0)/d);
const ring=(x,y,r,k,c='#ffdd57')=>{if(k>0)at0(x,y,k,()=>{g.beginPath();g.arc(0,0,r,0,7);g.strokeStyle='#0c1420';g.lineWidth=20;g.stroke();g.strokeStyle=c;g.lineWidth=11;g.stroke()})};
const veil1=(k,c='4,2,18')=>{if(k>0){g.fillStyle=`rgba(${c},${k})`;g.fillRect(-300,-300,1800,2800)}};
// falling through rings of light
const fall=(t,sp=1,x=540,y=800)=>{qbg(t,2,2);for(let i=0;i<11;i++){const u=((t*.42*sp+i/11)%1),r=40+u*u*1300;g.beginPath();for(let j=0;j<=40;j++){const A=j*.15708;g.lineTo(x+Math.cos(A)*r*(1+.06*Math.sin(A*5+i*2+t*2)),y+Math.sin(A)*r*(1+.06*Math.cos(A*4+i)))}g.strokeStyle=['rgba(55,224,255,','rgba(255,79,184,','rgba(255,178,74,'][i%3]+(u*.75)+')';g.lineWidth=8+u*46;g.stroke()}for(let i=0;i<26;i++){const u=(t*.9*sp+rnd(i))%1,A=i*2.4,r=60+u*u*1200;path(`M${x+Math.cos(A)*r} ${y+Math.sin(A)*r} L${x+Math.cos(A)*r*1.12} ${y+Math.sin(A)*r*1.12}`,null,`rgba(255,255,255,${u*.7})`,3+u*7)}glow(x,y,260,'255,255,255',.75)};
const shrinkRings=(x,y,t,k,c='255,90,90')=>{if(k>0&&k<1)for(let i=0;i<3;i++){const u=cl(k*1.3-i*.15);g.beginPath();g.arc(x,y,Math.max(1,300*(1-u)),0,7);g.strokeStyle=`rgba(${c},${.9*(1-u)})`;g.lineWidth=14;g.stroke()}};
const dust=(x,y,t,k,n=46,c='#8a6a58')=>{if(k>0&&k<1)for(let i=0;i<n;i++){const u=cl(k*1.6-rnd(i)*.6);if(u>0&&u<1){const X=x+(rnd(i+5)-.5)*170+u*(160+rnd(i+9)*190),Y=y-rnd(i+2)*480-u*(60+rnd(i+7)*150);al(1-u,()=>at0(X,Y,1,()=>rr(-8,-8,16,16,3,c),u*5+i))}}};
const eoo=x=>1-(1-cl(x))**4;
const L=(s,k,bg,z=96,fg='#fff')=>lab(s,300,k,bg,fg,490,z);
const pan=(x0,w,fn)=>{g.save();g.beginPath();g.rect(x0,-300,w,2800);g.clip();fn();g.restore()};
const rays=(x,y,t,c='255,230,170',a=.12)=>{for(let i=0;i<14;i++){const A=i*.4488+t*.1;poly([[x,y],[x+Math.cos(A)*1700,y+Math.sin(A)*1700],[x+Math.cos(A+.2)*1700,y+Math.sin(A+.2)*1700]],`rgba(${c},${a})`)}};
const sword=()=>{rr(-9,-300,18,290,6,'#dfe6f2');rr(-2,-290,5,270,2,'#8a94a8');rr(-40,-22,80,16,6,GDK);rr(-9,-8,18,46,6,'#6a3f1a')};
const cvar=[[ '#1f7a4e','#4a2a86'],['#8a2a3a','#3a1a5a'],['#2a4a9a','#c9872a'],['#c9872a','#4a2a1c'],['#7a2a8a','#1c5a6a'],['#2a7a8a','#6a2a3a'],['#5a5a6a','#a02a3a']];
const KV=(i,x,y,s,t,o={})=>KG(x,y,s,t,{c:cvar[i%7][0],d:cvar[i%7][1],...o});
const dagger=()=>{path('M-7 -10 L0 -130 L7 -10 Z','#dfe8f4','#0e0b18',4);rr(-22,-14,44,10,4,GDK);rr(-6,-6,12,34,4,'#2a4a34')};
const sway=(t,a=.3,w=8)=>Math.sin(t*w)*a;
const clipR=(x,y,w,h,fn)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();fn();g.restore()};
const chnk=(x0,y0,x1,y1,n=9)=>{for(let i=0;i<=n;i++){const u=i/n;at0(mix(x0,x1,u),mix(y0,y1,u)+Math.sin(u*3.14)*34,1,()=>{ell(0,0,17,10,HGK);ell(0,0,11,5,'#a8b0c0')},i%2?.9:-.3)}};
const halfs=(x,y,s,A,B)=>{g.save();g.beginPath();g.rect(x-400,-300,400,2800);g.clip();A(x,y,s);g.restore();g.save();g.beginPath();g.rect(x,-300,400,2800);g.clip();B(x,y,s);g.restore()};
const hrt=(x,y,s,t,c)=>{heart(x,y,s*(1+.07*Math.sin(t*6)),c)};
// shots with a short dissolve: [[from, u=>draw, seconds of dissolve]]
const SHO=(t,Q)=>{for(let i=0;i<Q.length;i++){const z=i?up1(t,Q[i][0],Q[i][2]||.28):1,n=Q[i+1]?up1(t,Q[i+1][0],Q[i+1][2]||.28):0;if(z>0&&n<1)al(z,()=>Q[i][1](t-Q[i][0]))}};
const LB=(s,t,a,b,bg,z=96,fg='#fff')=>{const k=since(t,a)*(b<90?off(t,b):1);if(k>0)L(s,k,bg,z,fg)};
const NVY='#1c2a6a',RDD='#c4222e',PUR='#6a2a9a',INKB='#241c3a';
const blueN=(t,n=60)=>{gradB(['#0a1440','#1c4488','#4a90b8'],{st:n,t});for(let i=0;i<4;i++)ell((i*330+t*16)%1500-200,520+(i%2)*260,230,40,'rgba(150,200,240,.13)')};
const closeH=(x,y,s,F,t,o)=>F(x,y+446*s,s,t,{noshadow:1,...o});
const S=[
// 1 one coin
t=>{const b=at(1,'เด็กชาย'),c=at(1,'ให้กลาย'),w=at(1,'ทั้งโลก'),d=at(1,'แต่หลาย'),r=at(1,'คิดถูก');
 SHO(t,[[0,u=>{blueN(t);rays(540,820,t,'150,200,255',.12);coinI(540,820+Math.sin(t*1.6)*12,250,t*2.1,{g:.8});for(let i=0;i<6;i++)star5(540+Math.cos(i*1.05+t)*400,820+Math.sin(i*1.05+t)*360,16+6*Math.sin(t*5+i),'#fff')}],
 [b-.1,u=>{campB(t,{f:0});EKD(540,1250,1.9,t,{wide:t<b+1.2,sad:1,cap:1});snowB(t,50)}],
 [c-.1,u=>{blueN(t);city(1500,7,'#0a1238','#ffd870',240,330);rr(-300,1505,1800,900,0,'#0a1238');const y=1180+Math.sin(t*2)*14;glow(540,780,520,MAGC,.5);junkB(t,16,ss(u/.8),{cx:540,w:200,h:560});MGX(540,y,1.12,t,{noshadow:1,la:[-1.3,-.4],ra:[-1.3,-.4]});for(let i=0;i<5;i++)PEO(i,120+i*210,1420,.5,t+i,{wide:1,la:[-2.2,-.3],ra:[-2.2,-.3]})}],
 [d-.1,u=>{gradB(['#0e2a5a','#2a7a9a','#8ad0c8']);rays(540,820,t,'255,255,255',.14);closeH(540,900,2.2,MGX,t,{ang:t<r,smile:t>r+.3})}]]);
 LB('เหรียญเหรียญเดียว',t,.5,b-.2,INKB,100,'#dfe8ff');LB('ทั้งโลกหวาดกลัว',t,w,d-.15,RDD,108);LB('หรือเขาคิดถูก?',t,r,99,PUR,118)},
// 2 who he is
t=>{const n=at(2,'แม็กนีโต'),m=at(2,'มนุษย์'),k=at(2,'ควบคุม'),e=at(2,'และเป็น'),q0=at(2,'ศัตรู'),x=at(2,'คลิปนี้'),z=at(2,'สปอยล์');
 SHO(t,[[0,u=>{blueN(t);rays(540,800,t,'190,150,255',.14);glow(540,820,480,MAGC,.6);junkB(t,12,1,{cx:540,w:260,h:640});MGX(540,mix(1500,1240,eoo(t/.7)),1.2,t,{la:[-.8,-.6],ra:[-.8,-.6]})}],
 [k-.2,u=>{gradB(['#141a4a','#3a3a8a','#8a6ac0'],{st:40,t});fieldB(540,800,460,t,1);for(let i=0;i<9;i++){const A=i*.698+t*.9;at0(540+Math.cos(A)*370,780+Math.sin(A)*300,1.05,metal[i%5],A*2)}MGX(540,1240,.98,t,{la:[-2.5,-.2],ra:[-2.5,-.2]});coinI(540,560+Math.sin(t*3)*10,52,t*3,{g:.7})}],
 [e-.1,u=>{gradB(['#3aa0e0','#a8dcf0','#fff0c8']);sun(860,440,60,t);cloud(200+t*8,480,.9);ground2(1160,'#8ad06a','#2f7a4a');for(let i=0;i<5;i++)XMN(i,mix(1300,530,ss((u-i*.1)/.7))+i*108,1240+(i%2)*24,.8,t+i,{ang:1,la:[-.6,-1.2],ra:[-.6,-1.2]});MGX(180,1250,1.08,t,{ra:[-1.5,-.2]});if(u>.6)for(let i=0;i<4;i++)star5(400,700+i*110,26+8*Math.sin(t*9+i),'#ffdd57',LK9,6)}],
 [x-.1,u=>{gradB(['#1a1040','#4a2a8a','#a86ac8']);warn(540,800,1.6,since(t,z-.4));MGX(170,1240,.74,t);CHX(910,1240,.8,t,{smile:1})}]]);
 if(t<k-.3)V('แม็กนีโต',190*Math.min(1,since(t,n-.05)),'#ffdd57',385,490);LB('ควบคุมโลหะทุกชนิด',t,k,e-.15,PUR,94);LB('ศัตรูของเอ็กซ์เมน',t,q0,x-.15,RDD,100);LB('มีสปอยล์นะครับ',t,z,99,RDD,104)},
// 3 the gate
t=>{const w=at(3,'สงคราม'),b=at(3,'เด็กชาย'),n=at(3,'เอริก'),q0=at(3,'ถูกทหาร'),s0=at(3,'จับแยก'),p=at(3,'หน้าประตู'),h=at(3,'เขายื่น'),k=at(3,'แล้ว'),d=at(3,'บิดงอ');
 SHO(t,[[0,u=>{campB(t);for(let i=0;i<8;i++)PEO(i,40+i*145-u*10,1300+(i%2)*40,.86,t+i,{sad:1,noshadow:0});snowB(t,70)}],
 [b-.1,u=>{campB(t,{f:0});MUX(330,1250,1.12,t,{ra:[-.7,-.3],sad:1});EKD(660,1254,1.5,t,{la:[-.9,-.5],wide:t<n?1:0,smile:0});snowB(t,60)}],
 [q0-.1,u=>{const s=ss(u/1.8);campB(t);MUX(mix(420,250,s),1250,1.02,t,{wide:1,ra:[-1.5,-.1]});EKD(mix(610,770,s),1254,1.32,t,{wide:1,la:[-1.5,-.1]});GRD9(mix(200,60,s),1262,1.08,t,{ra:[-.9,-.6]});GRD9(mix(880,985,s),1262,1.08,t+2,{la:[-1.1,-.5]});snowB(t,60);if(s>.3)for(let i=0;i<3;i++)al(1-Math.abs(((u*1.2+i/3)%1)*2-1),()=>heart(510+(i-1)*36,1010+(i%2)*40,.26,'#e0405a'))}],
 [p-.1,u=>{campB(t,{f:0});MUX(540,1180,.6,t,{sad:1,la:[-1.2,-.3],ra:[-1.2,-.3]});GRD9(400,1184,.66,t);GRD9(680,1184,.66,t+1);gateB(540,1250,880,800,0,t);EKD(540,1440,1.5,t,{hat:()=>{path('M-88 30 C-112 -100 -60 -140 0 -140 C60 -140 112 -100 88 30 C76 84 36 98 0 98 C-36 98 -76 84 -88 30 Z','#5a3a26',LK9,6);capf()}});snowB(t,60)}],
 [h-.1,u=>{gradB(['#1a2a5a','#4a5a9a','#a8a8d8']);rays(300,900,t,'190,150,255',.16);snowB(t,40);EKD(640,1260,1.95,t,{ang:1,cap:1,la:[-1.55,-.1]});fieldB(210,900,250,t,ss(u/.6))}],
 [k-.05,u=>{const q=ss((t-k)/1.2);campB(t,{f:0});gateB(540,1250,900,820,q,t);fieldB(540,880,460,t,q);for(let i=0;i<8;i++)if(q>.2)star5(540+Math.cos(i*.785)*(180+q*260),880+Math.sin(i*.785)*(150+q*210),18*(1-(q-.2)),'#fff');EKD(540,1450,1.05,t,{ang:1,la:[-2.5,-.2],ra:[-2.5,-.2]});snowB(t,50)}]]);
 LB('สงครามโลกครั้งที่สอง',t,w,b-.15,INKB,88);LB('เอริก',t,n,q0-.15,SEA,160);LB('จับแยกจากแม่',t,s0,p-.15,RDD,116);LB('ประตูเหล็กบิดงอ!',t,d-.2,99,PUR,108)},
// 4 the doctor and the coin
t=>{const v=at(4,'เห็นพลัง'),c=at(4,'เขาวาง'),o=at(4,'แล้วสั่ง'),m=at(4,'ขยับ'),n=at(4,'แต่เอริก'),x=at(4,'ทำไม่'),h=at(4,'หมอจึง'),f=at(4,'ฆ่าแม่'),w=at(4,'ต่อหน้า');
 SHO(t,[[0,u=>{offB(t);DOX(430,1275,1.3,t,{smile:t>v,wide:t<v&&t>v-.6,ra:[-.5,-1.9]});if(t>v)fieldB(850,900,170,t,1)}],
 [c-.1,u=>{offB(t);DOX(760,1240,1.1,t,{la:[-1.2,-.3],smile:1});deskB(1180);const k=since(t,c+.15);coinI(420,mix(700,1150,k),92,.35,{g:.5});if(u>.5&&u<.9)for(let i=0;i<5;i++)path(`M${420+Math.cos(3.6+i*.5)*120} ${1150+Math.sin(3.6+i*.5)*110} l${Math.cos(3.6+i*.5)*40} ${Math.sin(3.6+i*.5)*40}`,null,'#fff',9)}],
 [o-.1,u=>{offB(t);EKD(540,1270,2.0,t,{cap:0,ang:1});deskB(1270);coinI(540+Math.sin(t*46)*(t>m?4:0),1230,84,.35,{g:.5})}],
 [n-.1,u=>{offB(t);EKD(290,1250,1.5,t,{cap:0,sad:1});DOX(760,1250,1.18,t,{ang:1,la:[-1.4,-.1]});deskB(1290);coinI(540,1262,64,.3,{g:.4});for(let i=0;i<2;i++)al(1-((t*.9+i*.5)%1),()=>dropt(218-i*8,830+((t*.9+i*.5)%1)*90,13))}],
 [h-.1,u=>{gradB(['#120e2a','#2e2450','#5a4270']);poly([[430,-60],[650,-60],[860,1240],[220,1240]],'rgba(255,240,200,.16)');ell(540,1240,330,46,'rgba(255,240,200,.2)');const q=cl((t-f)/2.4);if(t>f-.05)clothB(540+Math.sin(q*9)*100,600+q*560,1.0,Math.sin(q*8)*.45,t);for(let i=0;i<20;i++){const v2=(t*.12+rnd(i))%1;circ(320+rnd(i+3)*440,v2*1200,4,'rgba(255,240,200,.5)')}}]]);
 flash((t-f)/.4,'255,250,235');
 LB('หมอเห็นพลังของเขา',t,v,c-.15,TEA,92);LB('“ขยับมันสิ”',t,m,n-.15,ORA,130);LB('ทำไม่ได้…',t,x,h-.15,INKB,130,'#cfe0ff');LB('ต่อหน้าต่อตา',t,w,99,INKB,116,'#ffd0c0')},
// 5 rage
t=>{const b=at(5,'ระเบิด'),l=at(5,'โลหะ'),y=at(5,'บิดเบี้ยว'),d=at(5,'แต่หมอ'),g0=at(5,'กลับยิ้ม'),c=at(5,'ส่วน'),k=at(5,'เก็บไว้');
 SHO(t,[[0,u=>{gradB(['#4a0a2a','#c4303a','#ff8a4a']);rays(540,880,t*3,'255,230,150',.2);EKD(540+Math.sin(t*50)*4,1300,2.1,t,{cap:0,ang:1,wide:t>b});fieldB(540,880,520,t,ss(t/.5),'255,240,150')}],
 [l-.15,u=>{const k2=ss(u/.9);offB(t,k2);junkB(t*2.2,22,k2,{cx:540,w:150});EKD(540,1250,1.5,t,{cap:0,ang:1,wide:1,la:[-1.6,-.2],ra:[-1.6,-.2]});fieldB(540,960,480,t,1,'255,150,120');for(let i=0;i<4;i++)bolt(540,900,540+Math.cos(i*1.6+t*3)*470,820+Math.sin(i*1.6+t*3)*400,t+i,'#ffe27a')}],
 [d-.1,u=>{offB(t,1);junkB(t,8,1,{cx:480,w:240});DOX(480,1360,1.45,t,{smile:t>g0-.1,wide:t<g0-.1,ra:t>g0?[-.6,-2.0]:[-.2,-.2]})}],
 [c-.1,u=>{gradB(['#101c4e','#2a4a8a','#7aa0c8'],{st:50,t});glow(540,860,460,IRO,.6);EKD(540,1250,1.55,t,{cap:0,sad:1,la:[-.9,-1.3],ra:[-.9,-1.3]});coinI(540,1040,72,Math.sin(t*1.3)*.4,{g:.8})}]]);
 LB('ความโกรธระเบิด!',t,b-.1,l-.2,INKB,118,'#ffe27a');LB('พังทั้งห้อง',t,y,d-.15,RDD,130);LB('แต่หมอกลับยิ้ม',t,g0,c-.15,TEA,112);LB('เก็บไว้ตลอดมา',t,k,99,NVY,118)},
// 6 the hunter and the sea
t=>{const o=at(6,'ออกล่า'),n=at(6,'คืนหนึ่ง'),d=at(6,'เกือบจม'),r=at(6,'เพราะ'),y=at(6,'ไม่ยอม'),m=at(6,'แต่มี'),j=at(6,'กระโดด');
 SHO(t,[[0,u=>{const q=ss((t-o+.6)/.5);gradB(['#3a1a4a','#b8505a','#ffc07a']);sun(840,520,70,t);city(1240,5,'#4a2a5a','#ffd870',160,240);ground2(1170,'#6a4a6a','#241a34');al(1-q,()=>EKD(400,1240,1.4,t,{cap:0}));al(q,()=>EMN(460,1250,1.22,t,{ang:1,ra:[-1.3,-.5],rh:()=>{rr(-46,-124,92,118,8,LK9);rr(-39,-117,78,104,4,'#f0e4c8');at0(0,-22,.24,()=>DOX(0,20,1,1,{noshadow:1}));path('M-34 -112 L34 -18 M34 -112 L-34 -18',null,'#e0303a',8)}}))}],
 [n-.1,u=>{nightsea(t);shipW(700,1010,.9);const y0=1290+Math.sin(t*3)*14;EMN(400,y0+190,1.05,t,{wide:1,noshadow:1,la:[-2.4,-.3],ra:[-2.4,-.3]});seaT(1160,t+2,'#1f5a8a','#081838');for(let i=0;i<3;i++)ellR(400,1190,120+i*60+((t*60)%60),20+i*9,`rgba(220,240,255,${.5-i*.14})`,6)}],
 [r-.1,u=>{deep(t);at0(560,380,1,()=>{path('M-700 -900 H700 V-60 Q420 90 0 96 Q-420 90 -700 -60 Z','#3e4c60',LK9,10);path('M-600 -40 Q-380 70 0 76 Q380 70 600 -40',null,'#8a9ab0',10);for(let i=0;i<7;i++)circ(-300+i*100,-70,13,'#ffe08a')});EMN(540,1130+Math.sin(t*2)*14,1.0,t,{ang:1,noshadow:1,la:[-2.7,-.1],ra:[-2.7,-.1]});fieldB(540,500,240,t,1);bub(620,800,9,t)}],
 [m-.1,u=>{const k=ss((t-j+.35)/.9);deep(t);EMN(400,1120+Math.sin(t*2)*12,1.0,t,{shut:1,noshadow:1,rot:.12,la:[-.9,-.4],ra:[-1.3,-.3]});CHX(mix(980,720,k),mix(420,1090,k),1.0,t,{noshadow:1,rot:mix(-.9,-.14,k),la:[-1.6,-.1],ra:[-2.2,-.3],smile:k>.8});bub(mix(980,740,k),mix(420,800,k),14,t);if(k>.9)hrtB(230,660,.6*since(t,j+.7),t)}]]);
 LB('ตามล่าคนที่ฆ่าแม่',t,o,n-.15,RDD,100);LB('เกือบจมน้ำตาย',t,d,r-.15,SEA,112);LB('ไม่ยอมปล่อยมือ',t,y,m-.15,PUR,112);LB('มีคนมาช่วย!',t,j,99,GRN,128)},
// 7 Charles
t=>{const c=at(7,'ชาร์ลส์'),m=at(7,'อ่านใจ'),f=at(7,'ทั้งคู่'),b=at(7,'เพื่อนรัก'),h=at(7,'เชื่อว่า'),l=at(7,'อยู่ร่วม');
 SHO(t,[[0,u=>{libB(t);CHX(540,1300,1.35,t,{smile:1,ra:[-.5,-2.1+Math.sin(t*6)*.2]})}],
 [m-.5,u=>{gradB(['#0a2a5a','#1f6ab0','#8ad8f0']);rays(540,800,t,'255,255,255',.12);CHX(540,1420,1.55,t,{ra:[-1.0,-2.1],la:[-.2,-.2]});for(let i=0;i<4;i++){const v=(t*.55+i/4)%1;g.beginPath();g.arc(540,730,120+v*520,0,7);g.strokeStyle=`rgba(255,255,255,${.7*(1-v)})`;g.lineWidth=12*(1-v)+2;g.stroke()}const q=since(t,m+.1);if(q>0){at0(190,900,q*.62,()=>mind(0,0,1,'#fff',()=>heart(0,0,.5,'#e0405a')));at0(880,900,q*.62,()=>mind(0,0,1,'#fff',()=>txt('?',0,40,120,PUR)))}}],
 [f-.1,u=>{libB(t);EMN(230,1240,1.08,t,{smile:t>b,ra:[-1.0,-.5]});CHX(850,1240,1.08,t,{smile:1,la:[-1.0,-.5]});boardC(1150,58,3);kingC(400,1190,.55,'#4a2a3a','#c4222e');kingC(510,1220,.5,'#4a2a3a','#c4222e',0);kingC(600,1220,.5,'#f0dfc0','#fff',0);kingC(700,1190,.55,'#f0dfc0','#fff');hrtB(540,740,.9*since(t,b),t)}],
 [h-.3,u=>{gradB(['#4ab0ec','#bfe8f4','#fff0c0']);sun(540,560,96,t);rays(540,560,t,'255,240,180',.2);ground2(1160,'#8ad06a','#2f7a4a');for(let i=0;i<8;i++){const X=90+i*128,F=i%2?XMN:PEO;F(i,X,1240+(i%3)*12,.74,t+i*.7,{smile:1,sad:0,la:[-.85,-.25],ra:[-.85,-.25]})}for(let i=0;i<5;i++)heart(150+i*195,700+Math.sin(t*2+i)*24,.3,['#e0405a','#ffb02e','#5ab8ff','#6ae08a','#b07aff'][i])}]]);
 LB('ชาร์ลส์ เซเวียร์',t,c,m-.55,SEA,118);LB('อ่านใจคนได้',t,m,f-.15,NVY,128);LB('เพื่อนรัก',t,b,h-.35,GRN,150);LB('อยู่ร่วมกันได้',t,l,99,SEA,124)},
// 8 what he has seen
t=>{const n=at(8,'ไม่เชื่อ'),s=at(8,'เห็นมา'),w=at(8,'ว่ามนุษย์'),d=at(8,'แตกต่าง'),j=at(8,'เริ่มจาก'),r=at(8,'จดราย'),c=at(8,'แล้วก็'),v=at(8,'จับขัง'),e=at(8,'สุดท้าย');
 SHO(t,[[0,u=>{libB(t);veil1(.18);EMN(540,1300,1.35,t,{sad:0,ang:0,ra:[-.7,-1.6],la:[-.7,-1.6]});if(t>n)cross(880,800,70,since(t,n))}],
 [s-.1,u=>{campB(t,{f:0});veil1(.35,'20,30,70');for(let i=0;i<6;i++)al(.55,()=>PEO(i,60+i*192,1190,.7,t+i,{sad:1}));snowB(t,50);closeH(540,960,2.3,EMN,t,{sad:1})}],
 [j-.1,u=>{offB(t);at0(520,885,1,()=>{rr(-290,-340,580,720,14,LK9);rr(-280,-330,560,700,8,'#f6ecd0');rr(-280,-330,560,90,8,'#c46a4a');txt('รายชื่อ',0,-262,64,'#fff');for(let i=0;i<8;i++){const q=cl((u-i*.14)/.3);if(q>0){circ(-226,-186+i*66,15,PC[i%6][0]);path(`M-190 ${-186+i*66} h${q*250}`,null,'#4a4458',13);if(q>=1)path(`M160 ${-190+i*66} l20 22 l44 -48`,null,'#c4222e',11)}}},-.03);const Y=699+Math.min(7,u/.14)*66;at0(720,Y,1,()=>{path('M0 0 L26 -46 L210 -300 L254 -268 L70 -14 Z','#3a6ab0',LK9,8);path('M0 0 L26 -46 L70 -14 Z','#f0d0a0',LK9,6)})}],
 [c-.1,u=>{campB(t,{f:0});for(let i=0;i<6;i++)PEO(i,110+i*172,1250+(i%2)*20,.98,t+i,{sad:1});for(let i=0;i<7;i++){const X=-20+i*186;path(`M${X} 1330 V640`,null,LK9,30);path(`M${X} 1330 V640`,null,'#6a7488',17)}for(let i=0;i<7;i++)wireB(690+i*88);snowB(t,60)}],
 [e-.1,u=>{gradB(['#5a6a90','#a0aec4','#e0e6ec']);snowB(t,80);ground2(1130,'#eef4f8','#9aacc4');for(const [X,Y,s2,c1,d1,a] of[[190,1160,.85,'#a8683c','#6a3a22',-.03],[420,1172,.95,'#4a7a8a','#2a4a5a',.02],[660,1160,.88,'#8a5a7a','#54304a',-.02],[880,1172,.92,'#7a8a4a','#4a5a2a',.04],[300,1040,.8,'#c08a4a','#7a5226',.03],[540,1044,.86,'#5a5a8a','#34345a',-.04],[770,1040,.8,'#b0503a','#6a2a1e',.03],[430,930,.7,'#6a8a7a','#3e5a4a',-.03],[650,932,.7,'#d0a860','#8a6a30',.04]])caseB(X,Y,s2,c1,d1,a);at0(540,1290,1.1,()=>{for(const q of[-1,1])at0(q*52,0,1,()=>{g.scale(q,1);path('M-30 0 V-62 Q-8 -80 20 -64 L28 -38 Q66 -30 74 -6 V0 Z','#8a4a2a',LK9,7);path('M-2 -52 L22 -46 M2 -38 L28 -32',null,'#f0d8b0',5)})})}]]);
 LB('แต่เอริกไม่เชื่อ',t,n,s-.15,RDD,116);LB('แค่เพราะแตกต่าง',t,d,j-.15,INKB,106,'#cfe0ff');LB('จดรายชื่อ',t,r,c-.15,ORA,140);LB('จับขัง',t,v,e-.15,INKB,150,'#ffd0c0')},
