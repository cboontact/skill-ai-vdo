const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ss=x=>{x=cl(x);return x*x*(3-2*x)};
const pop=x=>x<=0?0:x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*2.1)*-1;
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const at=(s,txt)=>{const w=D.words.filter(w=>w[0]==s);let j='',m=[];for(const x of w){m.push([j.length,x[1]]);j+=x[3]}const i=j.indexOf(txt);if(i<0)throw 'cue '+txt;return m.filter(x=>x[0]<=i).pop()[1]-D.scenes[s-1].start};
const since=(t,t0,d=.45)=>pop((t-t0)/d);
function lg(y0,y1,st){const q=g.createLinearGradient(0,y0,0,y1);st.forEach((c,i)=>q.addColorStop(i/(st.length-1),c));return q}
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}}
function circ(x,y,r,f){g.beginPath();g.arc(x,y,Math.max(0,r),0,7);g.fillStyle=f;g.fill()}
function ell(x,y,a,b,f,rot=0){g.beginPath();g.ellipse(x,y,a,b,rot,0,7);g.fillStyle=f;g.fill()}
function poly(p,f){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();g.fillStyle=f;g.fill()}
function path(d,f,s,lw=8){const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s){g.strokeStyle=s;g.lineWidth=lw;g.lineCap='round';g.lineJoin='round';g.stroke(p)}}
function txt(s,x,y,size,f='#fff',al='center',st,lw=14){g.font=`800 ${size}px K`;g.textAlign=al;g.textBaseline='alphabetic';if(st){g.strokeStyle=st;g.lineWidth=lw;g.lineJoin='round';g.strokeText(s,x,y)}g.fillStyle=f;g.fillText(s,x,y)}
function tw(s,size){g.font=`800 ${size}px K`;return g.measureText(s).width}
function at0(x,y,sc,fn,rot=0){if(sc<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(sc,sc);fn();g.restore()}
function sky(c){g.fillStyle=lg(0,1250,c);g.fillRect(0,0,W,H)}
function sun(x,y,r,t,a=1){g.save();const q=g.createRadialGradient(x,y,r*.6,x,y,r*4.2);q.addColorStop(0,`rgba(255,236,170,${.75*a})`);q.addColorStop(1,'rgba(255,220,150,0)');g.fillStyle=q;g.fillRect(x-r*4.3,y-r*4.3,r*8.6,r*8.6);g.translate(x,y);g.rotate(t*.12);for(let i=0;i<12;i++){g.rotate(Math.PI/6);rr(-9,-r*1.62-6*Math.sin(t*2+i),18,r*.34,9,`rgba(255,214,92,${.9*a})`)}g.restore();circ(x,y,r,'#ffd24a');circ(x-r*.18,y-r*.18,r*.74,'#ffdf73')}
function cloud(x,y,s,f='#fff',a=.95){g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);g.fillStyle=f;g.beginPath();[[-95,0,52],[-40,-38,66],[40,-48,76],[108,-6,56],[10,8,64]].forEach(c=>{g.moveTo(c[0]+c[2],c[1]);g.arc(...c,0,7)});g.fill();rr(-147,-4,311,58,29,f);g.restore()}
function ridge(base,amp,seed,f,fr=1){g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=12){const u=x/W*fr;const y=base-amp*(.55*Math.sin(u*3.1+seed)+.28*Math.sin(u*7.3+seed*2.3)+.12*Math.sin(u*15.7+seed*4.1)+.05*Math.sin(u*37+seed));g.lineTo(x,y)}g.lineTo(W,H);g.closePath();g.fillStyle=f;g.fill()}
function mist(y,t,a,n=5,seed=1){g.save();g.filter='blur(26px)';for(let i=0;i<n;i++){const x=((rnd(i+seed)*1500+t*(16+rnd(i*3+seed)*20))%1700)-300;ell(x,y+rnd(i*7+seed)*60-30,300+rnd(i*5+seed)*170,38+rnd(i+seed*9)*26,`rgba(255,255,255,${a})`)}g.restore()}
function tree(x,y,s,f='#3f8f5a',d='#2f7449'){at0(x,y,s,()=>{rr(-9,-70,18,74,6,'#7a5237');circ(-34,-96,44,d);circ(34,-98,46,d);circ(0,-138,54,f);circ(-22,-104,38,f);circ(26,-108,36,f)})}
function pine(x,y,s,f='#2f6b66'){at0(x,y,s,()=>{rr(-7,-30,14,34,4,'#5f4a3c');for(let i=0;i<3;i++)poly([[-52+i*12,-24-i*40],[52-i*12,-24-i*40],[0,-104-i*40]],f)})}
function ground(y,c1,c2){g.beginPath();g.moveTo(0,H);g.lineTo(0,y+26);g.bezierCurveTo(260,y-30,640,y+40,W,y-6);g.lineTo(W,H);g.closePath();g.fillStyle=lg(y,H,[c1,c2]);g.fill()}
function chedi(x,y,s,gold='#f2b632',dk='#d49320',hi='#ffd970'){at0(x,y,s,()=>{poly([[-150,0],[150,0],[150,-34],[-150,-34]],'#f6efe0');poly([[-128,-34],[128,-34],[128,-62],[-128,-62]],'#e9dcc3');poly([[-108,-62],[108,-62],[100,-120],[-100,-120]],gold);poly([[-92,-120],[92,-120],[84,-168],[-84,-168]],dk);poly([[-76,-168],[76,-168],[70,-196],[-70,-196]],gold);path('M-66 -196 C-70 -262 -36 -300 -26 -330 L26 -330 C36 -300 70 -262 66 -196 Z',gold);path('M-44 -200 C-46 -258 -22 -292 -14 -326 L0 -326 L-6 -200 Z',hi);rr(-32,-348,64,20,5,dk);poly([[-24,-348],[24,-348],[0,-500]],gold);for(let i=0;i<4;i++)rr(-20+i*4,-372-i*26,40-i*8,8,4,dk);circ(0,-504,9,hi);path('M-26 -430 Q0 -456 26 -430',null,hi,6)})}
function viharn(x,y,s){at0(x,y,s,()=>{rr(-150,-120,300,120,4,'#f7f1e4');for(const k of[-110,-40,40,110])rr(k-13,-120,26,120,4,'#b8453a');rr(-28,-92,56,92,8,'#6b2f22');path('M-214 -104 Q-120 -130 -100 -196 L100 -196 Q120 -130 214 -104 Z','#a63c30');path('M-150 -178 Q-70 -210 0 -318 Q70 -210 150 -178 Z','#c2503d');path('M-92 -186 Q-40 -214 0 -276 Q40 -214 92 -186 Z','#f2b632');path('M-214 -104 Q-226 -122 -220 -140 M214 -104 Q226 -122 220 -140 M0 -318 L0 -352 M-150 -178 Q-164 -194 -158 -212 M150 -178 Q164 -194 158 -212',null,'#f2b632',9)})}
function thermo(x,y,h,k,col){rr(x-34,y-h,68,h,34,'#fff');rr(x-20,y-h+16,40,h-10,20,'#e4ecf3');circ(x,y+22,56,'#fff');const f=(h-60)*k;rr(x-13,y-f-10,26,f+30,13,col);circ(x,y+22,40,col);circ(x-13,y+9,11,'rgba(255,255,255,.55)');for(let i=0;i<6;i++)rr(x+44,y-40-i*(h-90)/5,i%2?18:30,7,3,'rgba(255,255,255,.95)')}
function card(x,y,w,h,k,fn){at0(x+w/2,y+h/2,k,()=>{g.translate(-w/2,-h/2);g.save();g.shadowColor='rgba(15,40,70,.32)';g.shadowBlur=36;g.shadowOffsetY=14;rr(0,0,w,h,44,'rgba(255,255,255,.96)');g.restore();fn(w,h)})}
function pill(x,y,s,size,bg,fg,k=1){const w=tw(s,size)+size*1.3,h=size*1.75;at0(x,y,k,()=>{rr(-w/2,-h/2,w,h,h/2,bg);txt(s,0,size*.34,size,fg)})}
// presenter. o: mouth 0..1, wave, jacket 0..1, mask 0..1, shiver, breath
function person(x,y,s,t,o){const sh=(o.shiver||0)*Math.sin(t*46)*3.2,b=Math.sin(t*2.2)*4,m=o.mouth||0,sk='#f6c9a0',skd='#e6ad82',jk=o.jacket??1;
 at0(x+sh,y,s,()=>{ell(0,4,150,20,'rgba(20,50,50,.22)');
 rr(-62,-128,52,122,18,'#39507a');rr(10,-128,52,122,18,'#39507a');rr(-76,-22,70,30,15,'#7b4b32');rr(6,-22,70,30,15,'#7b4b32');
 g.translate(0,b*.5);
 const body=jk>.5?'#e8593f':'#4aa3c9',bd=jk>.5?'#c9452e':'#3789ad',wd=jk>.5?1.08*pop((jk-.5)*2):1;
 // left arm
 const arm=(sx,ang,el)=>{g.save();g.translate(sx*84*wd,-296);g.scale(sx,1);g.rotate(ang);rr(-26,-14,52,112,26,bd);g.translate(0,84);g.rotate(el);if(jk>.5)rr(-24,-14,48,92,24,bd);else rr(-18,-14,36,92,18,sk);circ(0,88,25,o.glove?'#ffd24a':sk);g.restore()};
 const wv=o.wave||0;
 arm(-1,o.hug?-.35:-.12+Math.sin(t*2)*.04,o.hug?1.75:(o.point?0:.25));
 arm(1,mix(o.hug?-.35:-.12,-2.35,wv),mix(o.hug?1.75:.25,-.35+Math.sin(t*9)*.38,wv));
 g.save();g.scale(wd,1);path('M-92 -120 C-104 -230 -100 -322 -50 -334 L50 -334 C100 -322 104 -230 92 -120 Q0 -98 -92 -120 Z',body);if(jk>.5){rr(-4,-326,8,218,4,'#fff');for(const yy of[-262,-200])path(`M-90 ${yy} Q0 ${yy+14} 90 ${yy}`,null,'rgba(150,35,20,.35)',6);rr(-74,-178,46,36,10,bd);rr(28,-178,46,36,10,bd)}g.restore();
 if(jk>.5){rr(-66,-364,132,48,24,'#ffd24a');rr(26,-338,38,98,14,'#f5bd27');for(let i=0;i<3;i++)rr(30+i*11,-246,7,16,3,'#ffd24a')}else rr(-22,-356,44,36,10,skd);
 // head
 g.save();g.translate(0,-452+b*.7);g.rotate(Math.sin(t*1.7)*.035);
 circ(-112,14,24,skd);circ(112,14,24,skd);path('M-112 -14 C-112 -120 112 -120 112 -14 C114 74 62 112 0 112 C-62 112 -114 74 -112 -14 Z',sk);
 path('M-104 -4 C-112 -96 -60 -112 0 -112 C60 -112 112 -96 104 -4 C92 -44 60 -58 0 -56 C-60 -58 -92 -44 -104 -4 Z','#3a2a25');
 path('M-116 -40 C-120 -168 120 -168 116 -40 Z','#2f7fb8');path('M-60 -122 L-46 -54 M0 -134 L0 -52 M60 -122 L46 -54',null,'#2a70a3',7);rr(-126,-66,252,44,22,'#fff');circ(0,-146,30,'#fff');
 const bl=(t%3.3)<.13?.12:1;for(const e of[-46,46]){ell(e,18,13,17*bl,'#2b2020');if(bl>.5)circ(e+5,11,5,'#fff');path(`M${e-20} ${-12} Q${e} ${-22} ${e+20} ${-12}`,null,'#3a2a25',7)}
 ell(-70,50,20,12,'rgba(240,110,90,.42)');ell(70,50,20,12,'rgba(240,110,90,.42)');
 const mk=o.mask||0;
 if(m>.12){ell(0,64,24-m*5,6+m*17,'#8c2f2b');ell(0,64+m*10,14,4+m*4,'#f0837a')}else path('M-24 58 Q0 82 24 58',null,'#8c2f2b',7);
 if(mk>0)at0(0,mix(150,0,mk)+m*3,mix(.7,1,mk),()=>{path('M-74 34 L-112 6 M74 34 L112 6',null,'#dfeaf2',6);path('M-78 32 Q0 10 78 32 L70 88 Q0 126 -70 88 Z','#f4fafd');path('M-68 52 Q0 38 68 52 M-66 72 Q0 64 66 72',null,'#c6dbe8',5)});
 g.restore();
 if(o.breath){for(let i=0;i<3;i++){const u=((t*.45+i/3)%1);g.save();g.filter='blur(7px)';circ(60+u*150,-386-u*46,12+u*36,`rgba(255,255,255,${.75*(1-u)*Math.min(1,u*5)*o.breath})`);g.restore()}}
 })}
function drop0(x,y,s,no){at0(x,y,s,()=>{path('M0 -44 C28 -8 34 6 34 20 A34 34 0 0 1 -34 20 C-34 6 -28 -8 0 -44 Z','#4fb3e8');circ(-11,22,8,'#c9ecff');if(no){g.beginPath();g.arc(0,4,56,0,7);g.strokeStyle='#e8493f';g.lineWidth=11;g.stroke();path('M-38 -36 L38 44',null,'#e8493f',11)}})}
function wind(x,y,s,t){at0(x,y,s,()=>{const d=Math.sin(t*3)*7;path(`M${-52+d} -18 H20 q26 0 26 -20 q0 -18 -18 -18 q-14 0 -15 13`,null,'#58a7c9',10);path(`M${-40-d} 8 H42`,null,'#8cc7de',10);path(`M${-52+d} 32 H4 q20 0 20 16 q0 14 -14 14`,null,'#58a7c9',10)})}
function chip(x,y,w,k,label,icon){card(x,y,w,216,k,()=>{icon(w/2,82);txt(label,w/2,188,44,'#23405a')})}
const ICON={clear:(x,y)=>{circ(x,y,36,'#ffd24a');g.save();g.translate(x,y);for(let i=0;i<8;i++){g.rotate(Math.PI/4);rr(-5,-58,10,14,5,'#ffd24a')}g.restore()},cloudy:(x,y)=>cloud(x-2,y+14,.42,'#9fc3dc',1),fog:(x,y)=>{for(let i=0;i<4;i++)rr(x-52+(i%2)*14,y-36+i*22,90,11,6,'#9fb9c9')},wind:(x,y,t)=>wind(x,y,.95,t),norain:(x,y)=>drop0(x,y,1,1),rain:(x,y)=>{cloud(x-2,y-8,.38,'#8fb3cc',1);for(const d of[-30,0,30])drop0(x+d,y+44,.36)},cold:(x,y)=>{g.save();g.translate(x,y);for(let i=0;i<6;i++){g.rotate(Math.PI/3);path('M0 0 V-52 M-14 -44 L0 -30 L14 -44',null,'#3f9fe0',9)}g.restore()},hot:(x,y,t)=>sun(x,y,30,t,.0001)};
// a row of up to three chips; each appears when its cue word is spoken
function chips(scene,x,y,list,t){for(const c of list){const w=Math.max(188,tw(c.label,44)+36);chip(x,y,w,since(t,at(scene,c.cue)),c.label,(a,b)=>ICON[c.icon](a,b,t));x+=w+18}}
const X=D.wx,fit=(s,max,size)=>{const w=tw(s,size);return w>max?size*max/w:size};
const tag=(s,y,bg='rgba(12,42,72,.82)')=>pill(W/2,y,s,40,bg,'#fff');
let mouth=0;
const S=[
t=>{const u=ss(t/4.5);sky(['#5b8fd0','#f7b58a','#ffe3b0']);sun(300,mix(1000,640,u),110,t);cloud(820+t*8,610,.8,'#fff',.75);cloud(130+t*12,500,.55,'#fff',.6);ridge(880,150,1.2,'#9a8fc0');ridge(970,110,3.4,'#7d86b3',1.4);mist(985,t,.55);ridge(1050,60,5.2,'#5f9a84',1.6);viharn(150,1130,.82);chedi(400,1130,.92);[[560,1125,.75],[30,1140,.9]].forEach(a=>tree(...a));mist(1115,t,.38,4,5);ground(1130,'#6fb36a','#2f7d56');
 for(let i=0;i<5;i++){const x=(200+i*70+t*60)%1250-60,y=560+rnd(i)*90,f=Math.sin(t*9+i)*12;path(`M${x-20} ${y-f} Q${x-8} ${y-8} ${x} ${y} Q${x+8} ${y-8} ${x+20} ${y-f}`,null,'#45557e',6)}
 person(800,1165,.98,t,{mouth,wave:ss((t-.35)/.3)*(1-ss((t-3)/.4)),breath:.8});
 const k=since(t,.15,.6);at0(540,300,k,()=>{txt('อากาศเช้านี้',0,-40,104,'#fff','center','#14406b',22);txt(X.place,0,88,fit(X.place,960,116),'#ffdd1f','center','#14406b',24)});pill(540,470,X.date,46,'#e8593f','#fff',since(t,.7))},
t=>{const v=at(2,'วัดได้');sky(['#6fb4e6','#bfe0f2','#fff0cf']);sun(870,420,84,t,.8);cloud(200+t*9,470,.7);ridge(860,190,.4,'#8fb6c9',.8);ridge(960,80,2.2,'#6ea692',1.2);at0(300,742,.26,()=>chedi(0,0,1));mist(960,t,.5);
 // Tha Phae style brick gate
 const by=1150;for(const x of[-60,770]){rr(x,by-190,380,200,0,'#c5714b');for(let i=0;i<6;i++)rr(x+6+i*64,by-226,42,40,4,'#c5714b');for(let j=0;j<4;j++)for(let i=0;i<7;i++)rr(x+8+i*56-(j%2)*24,by-176+j*44,44,8,3,'rgba(130,60,35,.32)')}
 for(const x of[300,650]){rr(x,by-262,130,272,0,'#b5623e');for(let i=0;i<3;i++)rr(x+2+i*46,by-300,34,42,4,'#b5623e');for(let j=0;j<6;j++)rr(x+14+(j%2)*44,by-238+j*40,52,8,3,'rgba(110,48,28,.35)')}
 rr(430,by-130,220,140,0,'#8fb9a0');tree(460,by-10,.5);tree(620,by-6,.45);
 [[90,1170,.9],[1010,1172,1]].forEach(a=>tree(...a));ground(1140,'#d9c39a','#8a7a63');
 person(850,1178,.86,t,{mouth,breath:.6});
 const k=since(t,.35);tag(X.city_tag,215);const val=X.city*ss((t-v+.1)/.9);
 thermo(170,1000,500,.1+cl(X.city/40)*.85*ss((t-v+.1)/.9),X.city<22?'#3f9fe0':X.city<32?'#f5a524':'#e8493f');
 card(290,300,600,320,since(t,v-.35),()=>{txt(val.toFixed(1)+'°C',300,196,fit(X.city.toFixed(1)+'°C',500,168),'#1f6fb5');txt(X.city_note,300,274,fit(X.city_note,540,40),'#55708a')});
 chips(2,290,655,X.city_chips,t)},
t=>{const v=at(3,'ประมาณ'),j=at(3,'เสื้อ');sky(['#5fa9e2','#a9d8f0','#fff2cc']);sun(900,610,80,t,.9);cloud(140+t*7,640,.6);ridge(850,170,2.6,'#8aa9cf',.9);ridge(945,100,.9,'#6f9fb0',1.3);mist(950,t,.65);ridge(1030,46,4.4,'#69ab7c',1.7);chedi(210,1130,.6);viharn(450,1130,.62);[[60,1135,.95],[1040,1140,1.1],[400,1138,.55]].forEach(q=>tree(...q));mist(1105,t,.42,5,3);
 ground(1130,'#8cc56a','#3a8a56');for(let i=0;i<9;i++)path(`M${i*140-90} 1200 Q${i*140-60} 1450 ${i*170-260} 1920`,null,'rgba(40,110,60,.22)',10);
 const jk=ss((t-j+.05)/.35);person(820,1180,.9,t,{mouth,jacket:jk,shiver:t>.2&&jk<.5?.9:0,hug:jk<.5,breath:1,wave:0});
 if(jk>0&&jk<=1&&t-j<.7)for(let i=0;i<10;i++){const q=(t-j)/.7,an=i*.628;circ(820+Math.cos(an)*(170+150*q),1000+Math.sin(an)*(85+90*q),12*(1-q),'#ffd24a')}
 tag(X.main_tag,215,'#e8593f');
 card(70,285,600,300,since(t,v-.45),()=>{txt(X.main_prefix+(X.main*ss((t-v+.2)/.7)).toFixed(X.main%1?1:0)+'°C',300,196,fit(X.main_prefix+X.main+'°C',500,168),'#1f6fb5');txt(X.main_note,300,272,fit(X.main_note,540,36),'#55708a')});
 chips(3,70,603,X.main_chips,t)},
t=>{const v=at(4,'วัดได้'),m=X.frost?at(4,'เหมย'):1e9,n=at(4,'ส่วนเช้า');sky(['#2f4f96','#7f9fdc','#f3c9d6']);for(let i=0;i<40;i++)circ(rnd(i)*W,rnd(i+50)*520,1.5+rnd(i+9)*2.5,`rgba(255,255,255,${.35+.35*Math.sin(t*2+i)})`);ridge(800,150,1.9,'#8f9ed0',.9);mist(860,t*1.4,.7,6,2);ridge(930,90,4.9,'#6a7fb5',1.2);mist(975,t*1.6,.75,6,8);
 path('M-20 1200 Q180 900 400 1050 Q540 960 720 1080 L760 1200 Z','#4d7f8a');
 // twin royal chedis (stylised)
 const tw2=(x,y,s,c,d,h)=>at0(x,y,s,()=>{poly([[-130,0],[130,0],[112,-40],[-112,-40]],'#e8e4ea');poly([[-96,-40],[96,-40],[80,-150],[-80,-150]],c);path('M-92 -150 L92 -150 C84 -250 30 -270 14 -330 L-14 -330 C-30 -270 -84 -250 -92 -150 Z',d);path('M-60 -156 C-54 -240 -22 -268 -10 -326 L0 -326 L-10 -156 Z',h);poly([[-13,-330],[13,-330],[0,-430]],'#f2c04a');rr(-22,-112,44,72,18,'#6b5a72')});
 tw2(170,1010,.6,'#a9786a','#b98a72','#d6aa8e');tw2(420,1075,.6,'#9a86bd','#a896cf','#cdbfe8');
 [[30,1140,1.1],[610,1140,.95],[1050,1150,1.2]].forEach(q=>pine(...q));mist(1090,t*1.3,.5,5,4);ground(1135,'#a9cfd0','#4b7f8c');
 for(let i=0;i<70;i++){const x=rnd(i*3)*W,y=1150+rnd(i*7)*60,h=26+rnd(i)*34,sw=Math.sin(t*1.5+i)*4;path(`M${x} ${y} Q${x+sw} ${y-h*.6} ${x+sw*2+6} ${y-h}`,null,i%2?'#e8f6fb':'#8fc0b8',6)}
 const fr=ss((t-m+.1)/.5);for(let i=0;i<34;i++){const x=rnd(i*5+2)*W,y=1095+rnd(i*11)*110,k=(.4+.6*Math.abs(Math.sin(t*3+i*1.7)))*fr*(7+rnd(i)*12);g.save();g.translate(x,y);g.fillStyle='#fff';g.beginPath();for(let q=0;q<8;q++){const r=q%2?k*.28:k*1.5;g.lineTo(Math.cos(q*.785)*r,Math.sin(q*.785)*r)}g.fill();g.restore()}
 person(860,1185,.88,t,{mouth,shiver:.45,hug:t<v-.3,breath:1.2,glove:1});
 tag(X.doi_tag,215,'#23408a');
 card(70,300,430,330,since(t,v-.4),()=>{txt(X.doi+'°C',215,196,fit(X.doi+'°C',360,176),'#3357c4');txt(X.doi_note,215,274,fit(X.doi_note,380,36),'#55708a')});
 if(X.frost)pill(285,690,X.frost,38,'#fff','#3357c4',since(t,m));
 card(520,300,390,330,since(t,n),()=>{txt(X.doi_range,195,160,fit(X.doi_range,340,100),'#3357c4');txt(X.doi_range_note[0],195,228,40,'#23405a');txt(X.doi_range_note[1],195,284,38,'#55708a')})},
t=>{const h=at(5,'สถานี'),v=at(5,'ค่าฝุ่น'),mk=at(5,'ใส่');sky(['#b9a58c','#dcc4a0','#efdcb8']);sun(840,470,78,t,.35);ridge(860,150,3.1,'#bfa98c',.9);ridge(950,90,1.1,'#a8977d',1.3);mist(950,t,.35);
 const hs=(x,w,h,c)=>{rr(x,1150-h,w,h,0,c);poly([[x-18,1150-h],[x+w+18,1150-h],[x+w/2,1150-h-70]],'#a5563f');rr(x+w*.2,1150-h*.65,w*.22,h*.28,4,'#7c8f98');rr(x+w*.58,1150-h*.65,w*.22,h*.28,4,'#7c8f98')};hs(40,170,150,'#e9d9bd');hs(250,140,190,'#dfc9a8');hs(430,190,140,'#efe0c4');[[230,1150,.8],[650,1150,1],[1030,1150,1.1]].forEach(q=>tree(q[0],q[1],q[2],'#8a9a62','#75854f'));ground(1140,'#b7ad7c','#6f6a4c');
 const safe=ss((t-mk+.05)/.4);person(840,1180,.92,t,{mouth:mouth,mask:safe,breath:0});
 for(let i=0;i<90;i++){const x=(rnd(i)*1300+t*(24+rnd(i*3)*46))%1200-60,y=360+rnd(i*7)*820+Math.sin(t*1.2+i)*22;circ(x,y,4+rnd(i*5)*10,`rgba(${120+rnd(i)*40|0},${88+rnd(i)*20|0},50,${.16+.24*rnd(i*9)})`)}
 tag(X.pm_tag,215,'#b5561b');
 card(70,300,620,480,since(t,h),()=>{const q=ss((t-v+.25)/.9),val=X.pm*q,cx=310,cy=296,R=212;[['#4fb8e0',0,15],['#6cc04a',15,25],['#f5cf2e',25,37.5],['#f08a24',37.5,75]].forEach(z=>{g.beginPath();g.arc(cx,cy,R,Math.PI*(1+z[1]/75),Math.PI*(1+z[2]/75));g.strokeStyle=z[0];g.lineWidth=46;g.lineCap='butt';g.stroke()});const an=Math.PI*(1+Math.min(val,75)/75);path(`M${cx+Math.cos(an)*118} ${cy+Math.sin(an)*118} L${cx+Math.cos(an)*200} ${cy+Math.sin(an)*200}`,null,'#23405a',14);txt(val.toFixed(1),cx,cy+4,104,X.pm>37.5?'#d9640f':X.pm>25?'#c99700':'#4a9b2c');txt('มคก./ลบ.ม. (เฉลี่ย 24 ชม.)',cx,cy+64,36,'#55708a');rr(56,390,508,64,32,'#fdeedd');txt('ค่ามาตรฐานไม่เกิน 37.5',cx,434,40,'#b5561b')})},
t=>{const n=at(6,'แต่พรุ่ง'),d=at(6,'ดูแล'),f=at(6,'กดติดตาม'),kn=ss((t-n+.2)/.7)*(1-ss((t-d+.2)/.7));sky(['#4aa8ea','#a8dcf5','#fff3cf']);if(kn>0){g.globalAlpha=kn;sky(['#1f2f6b','#4b5fa8','#c79ac0']);for(let i=0;i<40;i++)circ(rnd(i)*W,rnd(i+50)*800,2+rnd(i+9)*3,'rgba(255,255,255,.8)');g.globalAlpha=1}
 sun(mix(200,860,ss(t/2.2)),mix(620,430,Math.sin(ss(t/2.2)*1.57))+kn*900,92,t);if(kn>0){const y=mix(1000,440,kn);at0(860,y,1,()=>path('M0 -80 A80 80 0 1 1 -76 25 A62 62 0 0 0 0 -80 Z','#fff3c4'))}
 cloud(200+t*10,520,.6,'#fff',.8);ridge(880,160,2.6,kn>.5?'#5d6fae':'#86acd2',.9);ridge(970,90,.9,kn>.5?'#466091':'#6fa6ae',1.3);mist(975,t,.45);chedi(210,1130,.86);viharn(450,1130,.7);[[60,1138,.9],[1035,1142,1.05]].forEach(q=>tree(...q));ground(1130,'#86c46c','#2f7d56');if(kn>0){const q=g.createLinearGradient(0,600,0,1150);q.addColorStop(0,'rgba(20,30,90,0)');q.addColorStop(1,`rgba(20,30,90,${.30*kn})`);g.fillStyle=q;g.fillRect(0,600,W,H)}
 person(800,1178,.96,t,{mouth,wave:ss((t-f+.1)/.3),breath:kn});
 const out=1-ss((t-d+.1)/.3);if(out>0){card(70,300,560,330,since(t,at(6,'กลาง'))*out,()=>{txt(X.day_range,280,186,fit(X.day_range,500,136),'#e0661b');txt(X.day_note,280,262,42,'#55708a')});pill(350,700,X.next_pill,46,'#23408a','#fff',since(t,n)*out)}
 at0(540,330,since(t,d),()=>{txt(X.closing,0,0,98,'#fff','center','#14406b',22)});
 const k=since(t,f);at0(400,560,k*(1+.04*Math.sin((t-f)*8)),()=>{rr(-270,-70,540,140,70,'#fe2c55');txt('+ ติดตาม',0,30,82,'#fff')});
 txt(X.credit,540,1660,fit(X.credit,1000,32),'rgba(255,255,255,.92)','center','rgba(10,50,40,.6)',7)}
];
function draw(f){const T=(f+.5)/24;let i=D.scenes.findIndex(s=>T>=s.start&&T<s.end);const s=D.scenes[i];mouth=D.env[f]||0;g.save();const z=1.0+.02*(T-s.start)/(s.end-s.start);g.translate(W/2,900);g.scale(z,z);g.translate(-W/2,-900);
 S[i](T-s.start);g.restore();
 for(const c of D.scenes.slice(1).map(x=>x.start)){const u=(T-c)/.5;if(Math.abs(u)<1){const X=-u*1900;g.fillStyle='#fff';g.fillRect(W/2+X-760,0,1520,H);for(let k=0;k<12;k++)for(const q of[-760,760])circ(W/2+X+q+(k%2)*50,k*178,170,k%2?'#fff':'#f1f8fd')}}}
