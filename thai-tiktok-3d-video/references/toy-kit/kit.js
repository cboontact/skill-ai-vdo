// kit.js  the toy goat, inflated 3D words, props, walls, captions and stickers. Nothing here belongs to one clip: a clip is described by SHOW in scene.js.
// screen positions are in pixels of 1080x1920, times in seconds, heights in metres (the goat is about 2 m with horns)
const W=1080,H=1920,PI=Math.PI,TAU=2*PI,BT=60/(D.bpm||140),S0=D.scenes.map(s=>s.start),END=D.scenes.at(-1).end;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,mx3=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},el=x=>x<=0?0:x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*TAU/3.2);
const h1=(i,s=0)=>{const x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
const RX=a=>{const c=Math.cos(a),s=Math.sin(a);return[[1,0,0],[0,c,-s],[0,s,c]]},RY=a=>{const c=Math.cos(a),s=Math.sin(a);return[[c,0,s],[0,1,0],[-s,0,c]]},RZ=a=>{const c=Math.cos(a),s=Math.sin(a);return[[c,-s,0],[s,c,0],[0,0,1]]};
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r[0]*B[0][j]+r[1]*B[1][j]+r[2]*B[2][j])),inv=M=>M.flat(); // rows as columns = transpose: world -> local
const col=M=>[M[0][0],M[1][0],M[2][0],M[0][1],M[1][1],M[2][1],M[0][2],M[1][2],M[2][2]],mv=(M,v)=>M.map(r=>r[0]*v[0]+r[1]*v[1]+r[2]*v[2]);
const hex=c=>[1,3,5].map(i=>Math.pow(parseInt(c.slice(i,i+2),16)/255,2.2));
const WD={};D.words.forEach(w=>(WD[w[0]]=WD[w[0]]||[]).push(w));const w=(s,i)=>WD[s][i][1];
// second at which a phrase is spoken: cue(1,'สวัสดี') = scene 1 (counted from 1), first word that begins it
const cue=(s,x)=>{let p='';const y=x.replace(/[\s.,!?]/g,''),a=WD[s].map(v=>{const b=p.length;p+=v[3].replace(/[\s.,!?]/g,'');return[b,v[1]]}),k=p.indexOf(y);if(k<0)throw'cue not found in scene '+s+': '+x+' | '+p;return a.filter(v=>v[0]<=k).at(-1)[1]};
let sc=t=>{let i=S0.length-1;while(i>0&&t<S0[i])i--;return i};
// arms: two bones, shoulder to hand
function ik(sh,ha,out){const l1=.27,l2=.26;let d=ha.map((v,i)=>v-sh[i]),L=Math.hypot(...d);const m=(l1+l2)*.985;if(L>m){ha=sh.map((v,i)=>v+d[i]*m/L);d=d.map(v=>v*m/L);L=m}const a=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-a*a)),n=d.map(v=>v/L);let o=out.slice(),k=o[0]*n[0]+o[1]*n[1]+o[2]*n[2];o=o.map((v,i)=>v-k*n[i]);const q=Math.hypot(...o)||1;return[sh.map((v,i)=>v+n[i]*a+o[i]/q*h),ha]}
const SHL=[-.3,.98,0],SHR=[.3,.98,0];
// poses: L/R hand, body turn y, lean z, head x y z
const PS={idle:{L:[-.46,.58,.2],R:[.46,.58,.2],y:0,z:0,h:[0,0,0]},wave:{L:[-.47,.60,.18],R:[.58,1.42,.12],y:-.18,z:-.05,h:[.02,-.12,.10]},up:{L:[-.60,1.40,.10],R:[.60,1.40,.10],y:0,z:0,h:[-.14,0,0]},hip:{L:[-.40,.62,.22],R:[.52,1.28,.28],y:.3,z:.06,h:[.02,-.28,-.12]},point:{L:[-.38,.66,.24],R:[.20,1.02,.52],y:-.22,z:.04,h:[.05,.1,-.08]},cash:{L:[-.44,.95,.40],R:[.44,.95,.40],y:0,z:0,h:[-.05,0,0]},heart:{L:[-.13,.98,.46],R:[.13,.98,.46],y:.0,z:.0,h:[.02,0,.14]},flex:{L:[-.50,1.28,.08],R:[.50,1.28,.08],y:0,z:0,h:[-.04,0,0]},dab:{L:[-.66,1.30,.14],R:[-.20,1.16,.44],y:.2,z:.10,h:[.12,-.35,.18]},shock:{L:[-.34,1.20,.42],R:[.34,1.20,.42],y:0,z:0,h:[-.16,0,0]},you:{L:[-.40,.62,.22],R:[.10,1.06,.60],y:-.12,z:.03,h:[.08,.04,-.06]},cool:{L:[-.14,.86,.42],R:[.14,.84,.43],y:-.1,z:0,h:[-.06,.05,.0]}};
const KEYS=()=>SHOW.poses;
// SHOW.poses = [[second,'name'],...]: the toy moves from one entry to the next during the gap between them, so write a pose twice to hold it
function pose(t){const KEY=KEYS();let i=0;while(i<KEY.length-2&&KEY[i+1][0]<=t)i++;const a=KEY[i],b=KEY[Math.min(i+1,KEY.length-1)],A=PS[a[1]],B=PS[b[1]],q=a[1]==b[1]?0:back(cl((t-a[0])/Math.max(.05,b[0]-a[0])));return{L:mx3(A.L,B.L,q),R:mx3(A.R,B.R,q),y:mix(A.y,B.y,q),z:mix(A.z,B.z,q),h:mx3(A.h,B.h,q)}}
const jump=(t,a,d,h)=>{const k=(t-a)/d;return k>0&&k<1?4*h*k*(1-k):0},land=(t,a)=>{const k=t-a;return k>0?Math.exp(-k*9)*Math.sin(k*24)*1.35:0};
const two=v=>Array.isArray(v)?v:[v,v],during=(L,t,a=.1,z=.2)=>Math.max(0,...(L||[]).map(([p,q])=>ss(p,p+a,t)*(1-ss(q-z,q,t))));
// camera: every value is a number or [from, to] over the scene; close = [[from, to, focal, target height]] pushes in on the face
const CAM={x:[-.5,.5],y:[1.3,1.6],ty:1.10,r:0,f:3.35,d:8.2};
function cam(t){const i=sc(t),q=SHOW.scenes[i].cam||{},u=(t-S0[i])/(D.scenes[i].end-S0[i]),b=t-S0[i],g=k=>{const v=two(q[k]??CAM[k]);return mix(v[0],v[1],u)};const c={x:g('x'),y:g('y'),d:g('d'),ty:g('ty'),tx:0,r:g('r'),f:g('f')};
 for(const[a,z,f,ty]of q.close||[]){const k=ss(a,a+.35,t)*(1-ss(z-.3,z,t));c.f=mix(c.f,f,k);c.ty=mix(c.ty,ty??1.42,k)}
 c.f*=1+Math.exp(-b*7)*.22+Math.pow(1-(t/BT%1),4)*.022;return c}
function basis(c){const p=[c.x,c.y,c.d],q=[c.tx,c.ty,0];let f=p.map((v,i)=>v-q[i]);const L=Math.hypot(...f);f=f.map(v=>v/L);let r=[f[2],0,-f[0]];const l=Math.hypot(...r);r=r.map(v=>v/l);let u=[f[1]*r[2]-f[2]*r[1],f[2]*r[0]-f[0]*r[2],f[0]*r[1]-f[1]*r[0]];const a=Math.cos(c.r),s=Math.sin(c.r);return{p,r:r.map((v,i)=>v*a+u[i]*s),u:u.map((v,i)=>v*a-r[i]*s),f}}
const OX=-50/960; // the goat stands at x 490, clear of the buttons
// a 3D word at a place on the screen: px x, y, width, metres behind the goat plane, turns
function word(B,c,x,y,wd,back,M){const z=Math.hypot(c.d,c.y-c.ty)+back,k=z/c.f,X=((x-540)/960-OX*0)*k,Y=((960-y)/960)*k;const P=B.p.map((v,i)=>v-B.f[i]*z+B.r[i]*X+B.u[i]*Y);const Q=[0,1,2].map(i=>[B.r[i],B.u[i],B.f[i]]);return[P,mm(Q,M),wd/2/960*k]}
function state(t){const i=sc(t),c=cam(t),B=basis(c),C=SHOW.scenes[i],P=C.pal,b=t/BT,o={};
 o.cp=B.p;o.cb=[...B.r,...B.u,...B.f];o.fl=c.f;const sh=OX*1; // shift by moving the eye ray
 const p=pose(t);let hop=0,spin=0,sq=1;for(const[a,d,h]of SHOW.jumps||[]){hop+=jump(t,a,d,h);sq+=-.13*land(t,a+d)-.10*ss(a-.12,a-.03,t)*(1-ss(a-.01,a+.05,t))+.07*ss(a,a+.08,t)*(1-ss(a+.1,a+d,t))}for(const[a,d]of SHOW.spins||[])spin+=TAU*(k=>k*k*(3-2*k))(cl((t-a)/d));
 const bp=Math.abs(Math.sin(PI*b)),g=1-cl(hop/.07),sw=Math.sin(PI*b);sq+=g*(.035*bp-.03);if(t<.45)hop+=0;
 const ent=t<.2?1-back((t+.3)/.5):0;
 const G=mm(RY(p.y+spin+.10*sw*g),RZ(p.z+.045*sw*g));o.gM=inv(G);o.gP=[OX*c.d/c.f*1.0+.05*sw*g,hop-ent*3.2,0];o.sq=sq;o.gon=C.toy===false?0:1;
 const hd=mm(RZ(p.h[2]+.07*Math.sin(PI*b+.5)),mm(RY(p.h[1]-.06*sw),RX(p.h[0]+.07*Math.cos(TAU*b)-.03)));o.hM=inv(hd);o.hP=[.02*sw,1.46+.012*Math.cos(TAU*b),.07];
 const arm=.03*Math.sin(TAU*b);const wv=during(SHOW.wave,t,.2,.2)*Math.sin(TAU*b)*.13;
 const R=[p.R[0]+wv,p.R[1]+arm,p.R[2]],L=[p.L[0],p.L[1]-arm,p.L[2]];[o.eL,o.hL]=ik(SHL,L,[-1,-.5,-.25]);[o.eR,o.hR]=ik(SHR,R,[1,-.5,-.25]);
 const fl=Math.max(0,sw)*.10*g,fr=Math.max(0,-sw)*.10*g,tk=.10*(1-g);o.fL=[-.17,fl+tk,-.06*(1-g)];o.fR=[.17,fr+tk*.6,.08*(1-g)];
 o.ear=-.34+.20*Math.sin(PI*b+1)*.6+cl(hop,0,.5)*1.1;o.lens=C.glasses=='heart'?1:0;
 const sh2=during(SHOW.shake,t,.2,.2);o.gP[0]+=.022*sh2*Math.sin(t*75);o.hL[1]+=.05*sh2*Math.sin(t*88);o.hR[1]+=.05*sh2*Math.sin(t*83+1);const ev=D.env,ep=cl(t*60,0,ev.length-2),e0=Math.floor(ep),talk=C.talk===false?0:mix(ev[e0],ev[e0+1],ep-e0);o.mo=Math.max(talk,.75*during(SHOW.laugh,t));o.brow=.35*talk+during(SHOW.brow,t,.08,.2);
 const sk=SHOW.skin;if(sk){o.skin=hex(sk[0]);o.skm=sk[1]}o.acc=hex(P[2]);o.acc2=hex(P[3]);o.eW=hex(P[0]);o.eF=hex(P[1]);o.eA=hex(P[4]);
 if(C.wall=='night'){o.eW=[.16,.10,.42];o.eF=[.10,.05,.22];o.eA=[1,.55,.95]}
 o.m1=[0,0,0,0];o.m2=[0,0,0,0];o.P1=[0,0,0];o.M1=[1,0,0,0,1,0,0,0,1];o.P2=o.P1;o.M2=o.M1;o.C1=[1,1,1];o.C2=[1,1,1];o.tx1='';
 // SHOW.words = [{s: scene from 1, t: text, in, out, x, y, w: width in px, color, metal: 1 = shiny, back: metres behind the toy, away: second it is thrown off}]
 for(const a of SHOW.words){const t0=a.in??S0[a.s-1],t1=a.out??99;if(a.s!=i+1||t<t0-.001||t>=t1)continue;const k=t-t0+(a.still?9:0),z=el(cl(k/.55));let X=a.x??490,Y=(a.y??430)+mix(-240,0,eo(k/.22)),q=(a.w??820)*mix(.25,1,z),rx=.9*(1-z)+.05*Math.sin(TAU*b/2),ry=.20*Math.sin(t*2.1)+(1-eo(k/.4))*1.4,rz=-.03+.02*sw;
   const v=a.away?t-a.away:0;if(v>0){rz+=v*1.3;X+=v*v*520+v*120;Y+=-v*260+v*v*900;ry+=v*3;q*=1-.25*cl(v)}
   const r=word(B,c,X,Y,q,a.back??.9,mm(RY(ry),mm(RX(rx),RZ(rz))));o.P1=r[0];o.M1=inv(r[1]);o.m1=[a.metal||0,r[2],0,0];o.C1=hex(a.color||'#FFC44A');o.tx1=a.t}
 // props: coins, stars, hearts, battery cells, pearls
 const pr=[],pq=[];const add=(x,y,z,s,a=0,e=0,f=0)=>{pr.push(x,y,z,s);pq.push(a,e,f,0)};const gx=o.gP[0];o.pt=0;o.pc=[1,1,1];o.pmet=0;
 // prop: {kind, from: second, color}. kinds: orbit-stars, orbit-pearls, orbit-gold, rain-coins, pop-stars, rise-hearts, cells
 const pp=C.prop,v=pp?t-(pp.from??S0[i]):-1,kd=pp&&pp.kind;if(pp&&v>=0){const gold=[1,.60,.10],P_=(ty,cc,m=0)=>{o.pt=ty;o.pc=pp.color?hex(pp.color):cc;o.pmet=pp.metal??m};
  if(kd=='orbit-stars'){P_(2,hex('#FF5FB8'));for(let n=0;n<8;n++){const a=n/8*TAU+v*.9,r=1.18*back(v/.5);add(gx+Math.cos(a)*r,1.25+Math.sin(a*2+n)*.55,Math.sin(a)*r,.27*back(v/.4-n*.05),.3*Math.sin(t+n),t*2+n,n)}}
  else if(kd=='orbit-pearls'){P_(3,[1,1,1]);for(let n=0;n<9;n++){const a=n/9*TAU-v*1.3,r=1.12*back(v/.5);add(gx+Math.cos(a)*r,.75+.10*Math.sin(t*4+n*2),Math.sin(a)*r,.16*back(v/.4))}}
  else if(kd=='orbit-gold'){P_(2,gold,1);for(let n=0;n<8;n++){const a=n/8*TAU+v*.8,r=1.12*back(v/.6);add(gx+Math.cos(a)*r,.8+.30*Math.sin(a*2+t),Math.sin(a)*r,.24*back(v/.5),0,t*2+n,n)}}
  else if(kd=='rain-coins'){P_(0,gold,1);for(let n=0;n<12;n++){const q=v*.62+h1(n,3)*1.15-.15;if(q<0)continue;const k=q%1.15;add(gx+(h1(n,1)-.5)*2.2,3.9-k*4.2,(n%3==0?.75:-.55)+h1(n,2)*.3,.34,1.2+t*(3+n%4)+n,n+t*2,0)}}
  else if(kd=='pop-stars'){P_(2,[1,1,1]);[[-.86,1.72,.1],[.84,1.9,-.2],[-.98,1.15,.2],[.98,1.35,.1],[-.8,.24,.5],[.84,.30,.5]].forEach((a,n)=>add(gx+a[0],a[1]+.06*Math.sin(TAU*b/2+n),a[2],.34*el(cl((v-n*BT/4)/.5)),.1,.5*Math.sin(t*3+n),.25*Math.sin(t*2+n)))}
  else if(kd=='rise-hearts'){P_(1,hex('#E3123B'));for(let n=0;n<11;n++){const q=v-n*.16;if(q<0)continue;const k=(q*.55)%1.3,x=gx+(n%3==0?(n%2?1:-1)*(.95+.15*h1(n,7)):(h1(n,7)-.5)*2.3)+.06*Math.sin(t*3+n);add(x,-.3+k*3.4,(n%3==0?.7:-.6),(.20+.16*h1(n,9))*cl(k*6),0,.5*Math.sin(t*2+n),.25*Math.sin(t*3+n))}}
  else if(kd=='cells'){P_(4,hex('#D6FF3F'));for(let n=0;n<5;n++){const q=el(cl((v-n*BT*.75)/.45));if(q>0)for(const s of[-1,1])add(gx+s*.86,.28+n*.30,.05,.40*q,0,s*(.35+.15*Math.sin(t*2)),0)}}
  else throw'unknown prop '+kd}
 while(pr.length<48){pr.push(0,0,0,0);pq.push(0,0,0,0)}o.pr=pr.slice(0,48);o.pq=pq.slice(0,48);o.blm=C.wall=='night'?.30:.12;return o}
/* ---------- 2D: the wall behind (drawn first) and the type in front ---------- */
const F=(g,s,wt=800)=>g.font=`${wt} ${s}px K,"Leelawadee UI",sans-serif`;
function rr(g,x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function rowType(g,s,t,c,size,dy,sp,ang=0,out=true){g.save();g.translate(540,960);g.rotate(ang);F(g,size);g.textBaseline='middle';g.lineWidth=4;g.strokeStyle=g.fillStyle=c;const wd=g.measureText(s).width+size*.25;for(let r=-9;r<10;r++){const y=r*dy;if(Math.abs(y)>1500)continue;const o=((t*sp*(r%2?1:-1)+r*137)%wd+wd)%wd;for(let x=-1100-wd+o;x<1200;x+=wd)(out&&r%2)?g.strokeText(s,x,y):g.fillText(s,x,y)}g.restore()}
function heartP(g,x,y,s){g.beginPath();g.moveTo(x,y+s*.9);g.bezierCurveTo(x-s*1.5,y-s*.1,x-s*.85,y-s*1.05,x,y-s*.35);g.bezierCurveTo(x+s*.85,y-s*1.05,x+s*1.5,y-s*.1,x,y+s*.9)}
function wall(g,i,t){// walls: dots rays rows rings grid hearts water night; ink = pattern colour, text = the words of 'rows' and 'rings'
 const C=SHOW.scenes[i],P=C.pal,ink=C.ink,b=t/BT,pu=Math.pow(1-(b%1+1)%1,3);g.fillStyle=P[0];g.fillRect(0,0,W,H);
 if(C.wall=='dots'){g.fillStyle=ink||'#D9CBFF';for(let y=0;y<14;y++)for(let x=0;x<8;x++){const X=x*150+(y%2)*75-20,Y=y*145+((t*30)%145);g.beginPath();if((x+y)%3==0)g.arc(X,Y,20,0,TAU);else if((x+y)%3==1)g.roundRect(X-26,Y-16,52,32,16);else{g.save();g.translate(X,Y);g.rotate(t+x);spark(g,0,0,26);g.restore()}g.fill()}}
 if(C.wall=='rays'){g.save();g.translate(490,1000);g.rotate(t*.18);g.fillStyle=ink||'#4252FF';for(let k=0;k<16;k++){g.beginPath();g.moveTo(0,0);g.arc(0,0,1700,k*TAU/16,(k+.5)*TAU/16);g.fill()}g.restore()}
 if(C.wall=='rows')rowType(g,(C.text||'GOAT')+' ',t,ink||'#F03A0E',300,270,150,-.12);
 if(C.wall=='rings'){for(let k=12;k>0;k--){g.fillStyle=k%2?P[0]:(ink||'#08C673');g.beginPath();g.arc(490,1000,Math.max(0,(k+(b/2)%2-1)*135),0,TAU);g.fill()}if(C.text)rowType(g,C.text+' ',t,'rgba(0,0,0,.10)',190,330,60,0,false)}
 if(C.wall=='grid'){g.strokeStyle=ink||'#F2C800';g.lineWidth=5;const o=(t*60)%90;for(let x=-90+o;x<W+90;x+=90){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=-90+o;y<H+90;y+=90){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}g.fillStyle=C.ink2||'#FFE766';g.beginPath();for(let k=0;k<36;k++){const a=k/36*TAU+t*.3,r=(k%2?470:560)+pu*26;g.lineTo(490+r*Math.cos(a),980+r*Math.sin(a))}g.fill()}
 if(C.wall=='hearts'){for(let k=9;k>0;k--){g.fillStyle=k%2?P[0]:(ink||'#FF97D2');const s=((k+b/2%2-1))*150;if(s>0){heartP(g,490,960,s);g.fill()}}}
 if(C.wall=='water'){const k=ss(S0[i]+.4,S0[i]+2.1,t);g.fillStyle=ink||'#8CF0F5';const y=mix(1750,-120,k);g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=30)g.lineTo(x,y+30*Math.sin(x*.011+t*5)+14*Math.sin(x*.023-t*7));g.lineTo(W,H);g.fill();g.fillStyle='rgba(255,255,255,.5)';for(let n=0;n<16;n++){const yy=H-((t*260*(.5+h1(n))+h1(n,2)*H)%(H-y+1));g.beginPath();g.arc(h1(n,3)*W,yy,8+16*h1(n,4),0,TAU);g.fill()}}
 if(C.wall=='night'){const q=g.createRadialGradient(490,1100,80,490,1000,1300);q.addColorStop(0,'#4A249A');q.addColorStop(.5,'#22104F');q.addColorStop(1,'#0E0722');g.fillStyle=q;g.fillRect(0,0,W,H);fw(g,t)}}
function spark(g,x,y,r){g.beginPath();for(let k=0;k<4;k++){const a=k*PI/2;g.lineTo(x+r*Math.cos(a),y+r*Math.sin(a));g.lineTo(x+r*.22*Math.cos(a+PI/4),y+r*.22*Math.sin(a+PI/4))}g.closePath()}
// SHOW.fireworks = [[second, x, y, colour],...], drawn on the night wall
function fw(g,t){g.save();g.globalCompositeOperation='lighter';g.lineCap='round';for(const[t0,x,y,c]of SHOW.fireworks||[]){const a=t-t0;if(a<-.45||a>1.5)continue;if(a<0){g.globalAlpha=.8;g.strokeStyle=c;g.lineWidth=6;const k=1+a/.45,Y=mix(1500,y,eo(k));g.beginPath();g.moveTo(x,Y+70*(1-k)+10);g.lineTo(x,Y);g.stroke();continue}
  for(let r=0;r<3;r++)for(let n=0;n<26;n++){const q=n/26*TAU+r*.12+x,s=(210+r*95)*(.85+.3*h1(n,r+x)),f=1-Math.exp(-a*3.2),f0=1-Math.exp(-Math.max(0,a-.13)*3.2),G=a*a*90,G0=Math.max(0,a-.13)**2*90;g.globalAlpha=Math.pow(1-a/1.5,1.4)*(a>.7?(.55+.45*Math.sin(t*60+n)):1);g.strokeStyle=r==2?'#fff':c;g.lineWidth=mix(7,2,a/1.5);g.beginPath();g.moveTo(x+Math.cos(q)*s*f0,y+Math.sin(q)*s*f0+G0);g.lineTo(x+Math.cos(q)*s*f,y+Math.sin(q)*s*f+G);g.stroke()}
  const q=g.createRadialGradient(x,y,0,x,y,420);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.globalAlpha=.55*Math.exp(-a*5);g.fillStyle=q;g.fillRect(x-420,y-420,840,840)}g.restore()}
function back2d(g,t){const i=sc(t);g.globalAlpha=1;wall(g,i,t);if(i<S0.length-1){const k=(S0[i+1]-t)/.20;if(k<1&&k>0){g.save();g.beginPath();g.arc(490,1150,(1-k)*(1-k)*1500,0,TAU);g.clip();wall(g,i+1,t);g.restore()}}}
// SHOW.captions = [[scene from 1, [['text', index of its first word in the voice], ...]], ...]; a text starting with / opens a new line. words.py prints the indexes
let CT_;const CTs=()=>{if(CT_)return CT_;const C=SHOW.captions;CT_=C.map(([s,c])=>[w(s,c[0][1])-.06,0]);CT_.forEach((c,k)=>c[1]=C[k+1]&&C[k+1][0]==C[k][0]?CT_[k+1][0]:D.scenes[C[k][0]-1].end);if(SHOW.captionsEnd)CT_.at(-1)[1]=SHOW.captionsEnd;return CT_};
function caption(g,t){const CT=CTs();for(let k=0;k<CT.length;k++){const[a,z]=CT[k];if(t<a||t>=z)continue;const[s,CPk]=SHOW.captions[k],dark=SHOW.scenes[s-1].wall!='night';const L=[[]];for(const[x,n]of CPk){if(x[0]=='/')L.push([]);L.at(-1).push([x.replace('/',''),w(s,n)])}
  F(g,62);g.textBaseline='middle';const lh=92,y0=1462-(L.length-1)*lh/2;L.forEach((ln,r)=>{const ws=ln.map(q=>g.measureText(q[0]).width),T=ws.reduce((p,q)=>p+q,0)+(ln.length-1)*22,y=y0+r*lh;if(t<ln[0][1]-.06)return;const e=back((t-ln[0][1]+.06)/.16);g.save();g.translate(490,y);g.scale(mix(.7,1,e),mix(.7,1,e));g.rotate(r%2?.012:-.012);g.fillStyle=dark?'#0E0E10':'#FFFFFF';rr(g,-T/2-34,-45,T+68,88,26);g.fill();let x=-T/2;ln.forEach((q,n)=>{const nx=ln[n+1]?ln[n+1][1]:(L[r+1]?L[r+1][0][1]:q[1]+.5),on=t>=q[1]-.04,now=on&&t<nx;g.globalAlpha=on?1:.28;g.fillStyle=now?(dark?'#D6FF3F':'#E3127A'):(dark?'#FFFFFF':'#140B2E');g.fillText(q[0],x,3);x+=ws[n]+22});g.restore()})}}
function pill(g,x,y,s,size,bg,fg,k,rot=0,al='c'){if(k<=0)return;F(g,size);const T=g.measureText(s).width,e=el(cl(k));g.save();g.translate(x,y);g.rotate(rot);g.scale(e,e);g.fillStyle=bg;rr(g,al=='c'?-T/2-size*.55:-size*.55,-size*.78,T+size*1.1,size*1.56,size*.78);g.fill();g.fillStyle=fg;g.textBaseline='middle';g.fillText(s,al=='c'?-T/2:0,size*.05);g.restore()}
function stick(g,x,y,r,c,k,rot){const e=el(cl(k));if(e<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(e,e);g.lineJoin='round';spark(g,0,0,r);g.lineWidth=18;g.strokeStyle='#0E0E10';g.stroke();g.fillStyle=c;g.fill();g.restore()}
function tape(g,t,y,rot,bg,fg,s,sp){g.save();g.translate(540,y);g.rotate(rot);g.fillStyle=bg;g.fillRect(-800,-42,1600,84);F(g,50);g.fillStyle=fg;g.textBaseline='middle';const T=g.measureText(s).width,o=((t*sp)%T+T)%T;for(let x=-800-T+o;x<800;x+=T)g.fillText(s,x,4);g.restore()}
function conf(g,t,t0,x0,y0,n,cs){const a=t-t0;if(a<0||a>2.6)return;for(let k=0;k<n;k++){const q=-PI/2+(h1(k,1)-.5)*2.5,v=900+1100*h1(k,2),d=1.9,f=(1-Math.exp(-a*d))/d,x=x0+Math.cos(q)*v*f+30*Math.sin(t*5+k),y=y0+Math.sin(q)*v*f+a*a*330;g.save();g.translate(x,y);g.rotate(k+t*(4*h1(k,3)-2));g.scale(1,Math.cos(t*(6+4*h1(k,5))+k));g.globalAlpha=1-ss(2.1,2.6,a);g.fillStyle=cs[k%cs.length];const s=12+14*h1(k,4);k%3?g.fillRect(-s,-s*.5,s*2,s):(g.beginPath(),g.arc(0,0,s*.7,0,TAU),g.fill());g.restore()}}
function toast(g,t,t0,y,a,b2,c){const k=t-t0;if(k<0)return;const e=back(k/.28);g.save();g.translate(490,y);g.translate(0,-120*(1-e));g.globalAlpha=cl(k*8);g.shadowColor='rgba(0,0,0,.22)';g.shadowBlur=26;g.shadowOffsetY=10;g.fillStyle='#fff';rr(g,-330,-52,660,104,34);g.fill();g.shadowColor='transparent';g.fillStyle=c;g.beginPath();g.arc(-272,0,32,0,TAU);g.fill();F(g,42);g.fillStyle='#fff';g.textBaseline='middle';g.textAlign='center';g.fillText('฿',-272,3);g.textAlign='left';F(g,38);g.fillStyle='#16161A';g.fillText(a,-222,3);F(g,44);g.fillStyle='#00A65C';g.textAlign='right';g.fillText(b2,300,3);g.textAlign='left';g.restore()}
function bubble(g,t,t0,x,y,s,me){const k=t-t0;if(k<0)return;const e=el(cl(k/.45));F(g,48);const T=g.measureText(s).width;g.save();g.translate(x,y);g.scale(e,e);const X=me?-T-64:0;g.fillStyle=me?'#0E0E10':'#fff';g.beginPath();g.roundRect(X,-44,T+64,88,me?[40,40,8,40]:[40,40,40,8]);g.fill();g.fillStyle=me?'#FFB3DC':'#16161A';g.textBaseline='middle';g.fillText(s,X+32,3);g.restore()}
function title(g,t,t0,s,y=340,size=104,c='#fff',ol=''){if(t<t0)return;const k=back((t-t0)/.25);g.save();g.translate(490,y);g.scale(k,k);g.textAlign='center';g.textBaseline='middle';F(g,size);if(ol){g.strokeStyle=ol;g.lineWidth=34;g.strokeText(s,0,0)}g.fillStyle=c;g.fillText(s,0,0);g.restore()}
function battery(g,k,y=1290){const n=Math.round(cl(k)*100);g.save();g.translate(490,y);g.fillStyle='#0E0E10';rr(g,-250,-56,500,112,36);g.fill();rr(g,258,-24,20,48,9);g.fill();g.fillStyle='#F2FFFF';rr(g,-236,-42,472,84,26);g.fill();g.save();rr(g,-236,-42,472,84,26);g.clip();g.fillStyle=n<30?'#FF4B1F':'#9BE000';g.fillRect(-236,-42,472*cl(k),84);g.restore();F(g,52);g.fillStyle='#0E0E10';g.textAlign='center';g.textBaseline='middle';g.fillText(n+'%',0,4);g.restore()}
// scene.js may give every scene a draw(g,t,u) for its own stickers; u = seconds since the scene began
function overlay(g,t){const i=sc(t),u=t-S0[i];g.textAlign='left';g.lineJoin='round';const f=SHOW.scenes[i].draw;if(f)f(g,t,u);g.textAlign='left';if(!globalThis.NOCAP)caption(g,t);if(i>0&&u<.07){g.globalAlpha=.55*(1-u/.07);g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}
