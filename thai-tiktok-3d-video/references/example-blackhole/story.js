const TI=1.12;
const W=1080,H=1920,sin=Math.sin,cos=Math.cos,PI=Math.PI,exp=Math.exp,pow=Math.pow,min=Math.min,max=Math.max;
const cl=(x,a=0,b=1)=>min(b,max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)},mx=(a,b,k)=>Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*k):a+(b-a)*k;
const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,k)=>a.map(v=>v*k),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),nrm=a=>mul(a,1/Math.hypot(...a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function cam(p,t,roll){const f=nrm(sub(t,p));let r=nrm(cross(f,[0,1,0])),u=cross(r,f);const c=cos(roll),s=sin(roll);return [...add(mul(r,c),mul(u,s)),...add(mul(u,c),mul(r,-s)),...f]}
const mm=(A,B)=>{const o=[];for(let c=0;c<3;c++)for(let r=0;r<3;r++)o.push(A[r]*B[c*3]+A[3+r]*B[c*3+1]+A[6+r]*B[c*3+2]);return o}; // column major
const RX=a=>[1,0,0,0,cos(a),sin(a),0,-sin(a),cos(a)],RY=a=>[cos(a),0,-sin(a),0,1,0,sin(a),0,cos(a)],RZ=a=>[cos(a),sin(a),0,-sin(a),cos(a),0,0,0,1];
const sph=(r,inc,az)=>[r*cos(inc)*sin(az),r*sin(inc),r*cos(inc)*cos(az)];
const S=D.scenes, cue=(s,t)=>{const l=D.words.filter(w=>w[0]==s);let str='',p=[];for(const w of l){for(let k=0;k<w[3].length;k++)p.push(w[1]+(w[2]-w[1])*k/w[3].length);str+=w[3]}const i=str.indexOf(t);if(i<0)throw 'cue '+s+t;return p[i]};
const pose=(t,k=1)=>({lE:[.50+.02*sin(t*.9),.18+.03*sin(t*.7),.06],lH:[.60+.03*sin(t*.8+1),-.02+.05*sin(t*.63),.24],rE:[-.50,.20+.03*sin(t*.66+2),.05],rH:[-.62,.02+.05*sin(t*.71+.6),.20],lK:[.20,-.60,.12+.03*sin(t*.6)],lF:[.20,-.98,-.03],rK:[-.18,-.58,.20+.03*sin(t*.55+2)],rF:[-.20,-.93,.0]});
const base=()=>({mode:3,sh:[0,.25],fl:1.85,infall:0,diskG:1,skyG:1,RI:2.7,RO:11.5,cp:[0,3,24],cb:null,aP:[0,0,-14],aM:RY(PI),aS:1,aK:0,aGlow:0,aBlink:0,aDial:0,aClock:0,aTint:[1,1,1],aCut:99,...pose(0),L1:nrm([0,.35,-1]),C1:[3.4,1.7,.7],L2:nrm([-.5,.6,.8]),C2:[.16,.24,.36],amb:[.035,.045,.065],eS:[0,-9,-20,7],eL:nrm([.6,.5,.3]),eR:0,exp0:1,blm:.55,win:0,fade:1});
const at=(ux,uy,z)=>[ux*z/3,uy*z/3,-z];
const beacon=(t,p=1.1)=>pow(max(0,1-((t%p)/.32)),2);
const FADE=(t,a,b)=>ss(a,b,t);
function state(t){
 let i=S.findIndex(s=>t<s.end);if(i<0)i=S.length-1;const s=S[i],u=(t-s.start)/(s.end-s.start),l=t-s.start,o=base();
 if(i==0){const r=25-6*u-.0*l;o.cp=sph(r,.17+.03*u,.25+.18*u);o.cb=cam(o.cp,[0,0,0],-.34+.10*u);o.sh=[0,.25];o.fl=1.95;
  const k=pow(u,1.35),z=1/mx(1/9.5,1/62,k);o.aP=at(mx(.03,.02,k)+.02*sin(l*.5)*(1-k),mx(-.06,.13,k),z);o.aM=mm(RZ(.25+.55*u),mm(RX(-.25-.5*u),RY(PI+.35-.5*u)));Object.assign(o,pose(l*1.3));o.aBlink=beacon(l);o.L1=nrm([.25,.55,-.75]);}
 if(i==1){const a=cue(2,'ถ้าข้าม'),h=ss(a-.4,a+.8,t);const r=mx(15.5,18,ss(0,1,u));o.mode=1;o.cp=sph(r,mx(.10,.20,u),1.6+.30*u);o.cb=cam(o.cp,[0,0,0],mx(.42,.16,ss(0,.6,u)));o.sh=[0,.27];o.fl=mx(2.5,1.9,ss(0,.5,u));o.diskG=mx(1,.42,h);o.skyG=mx(1,.6,h);}
 if(i==2){const b=cue(3,'แต่ตัว')-.12;
  if(t<b){const v=l/(b-s.start);o.cp=sph(17,.13,3.1+.10*v);o.cb=cam(o.cp,[0,0,0],.22);o.sh=[0,.27];o.fl=2.35;const k=1-pow(1-cl(v*1.02),2.6),z=1/mx(1/7,1/25,k);o.aP=at(mx(-.20,.0,k),mx(-.02,.37,k),z);
   const ph=5.2*(1-exp(-l*.42));o.aM=mm(RZ(-.35+.13*ph),mm(RX(-.2-.06*ph),RY(PI-.5+.12*ph)));Object.assign(o,pose(ph*2.2));
   const red=ss(.25,.72,v),dk=1-ss(.52,.97,v);o.aTint=[mx(1,1.25,red)*dk,mx(1,.28,red)*dk,mx(1,.10,red)*dk];o.C1=[6,3.2,1.4];o.C2=[.9,1.05,1.25];o.amb=[.12,.135,.16];o.L2=nrm([.4,.5,.9]);o.L1=nrm([-.2,.8,-.5]);o.aBlink=pow(max(0,1-((ph*1.0)%1)/.30),2);}
  else{const l=t-b,v=l/(s.end-b);o.cp=sph(9,.22,.2+.12*v);o.cb=cam(o.cp,[-5,1.5,0],.25);o.sh=[0,0];o.fl=1.7;const z=mx(4.0,3.6,ss(0,1,v));o.aP=add(at(-.02,.10,z),[0,-.31+.012*sin(l*1.2),0]);o.aM=mm(RZ(.05+.02*sin(l*.8)),mm(RX(.05),RY(-.20+.05*sin(l*.6))));
   Object.assign(o,pose(l));o.lE=[.46,.10,.20];o.lH=[-.10,.30+.008*sin(l*1.1),.44];o.aDial=2;o.aClock=l+9;o.L1=nrm([.85,.45,.55]);o.C1=[1.9,1.0,.48];o.L2=nrm([-.8,.4,.5]);o.C2=[.30,.48,.80];o.amb=[.04,.05,.075];o.blm=.45;}}
 if(i==3){const b=cue(4,'ร่างจึง'),c=cue(4,'ถ้าเป็น'),e=s.end;const st=ss(b-.3,c+.3,t),d=ss(c+.2,e-.2,t);
  o.cp=sph(mx(13,10.5,u),.16,5.0+.25*u);o.cb=cam(o.cp,[0,0,0],-.16);o.sh=[0,mx(-.52,-.44,u)];o.fl=1.75;const z=mx(9.6,13.6,ss(0,1,st));
  o.aS=1;o.aK=.012+.02*ss(s.start+.5,b,t)+.40*st*st+.16*d;o.aCut=d>0?mx(4.6,-.9,pow(ss(c+.1,e-.35,t),.85)):99;o.aP=add(at(.02*sin(l),.62+.03*st,z),[0,-.62,0]);o.aM=mm(RZ(.04*sin(l*.9)),RY(.55+.18*sin(l*.5)));Object.assign(o,pose(l*1.2));const q=st;o.lF=mx(o.lF,[.07,-1.04,0],q);o.rF=mx(o.rF,[-.07,-1.04,0],q);o.lK=mx(o.lK,[.10,-.62,.02],q);o.rK=mx(o.rK,[-.10,-.62,.02],q);
  o.lE=mx(o.lE,[.42,.62,.05],q*.8);o.lH=mx(o.lH,[.48,.92,.08],q*.8);o.rE=mx(o.rE,[-.42,.62,.05],q*.8);o.rH=mx(o.rH,[-.50,.90,.08],q*.8);
  o.aGlow=st*.55+d*.6;o.L1=nrm([.35,-.75,.35]);o.C1=[2.6,1.25,.5];o.L2=nrm([-.6,.7,.6]);o.C2=[.62,.78,1.05];o.amb=[.045,.055,.08];o.diskG=.85;}
 if(i==4){const a=cue(5,'คุณอาจ'),b=cue(5,'ก่อน'),c=cue(5,'ส่วน');
  const k=[[s.start-1,20],[a,8.5],[a+1.3,3.6],[b,1.9],[b+1.6,.8],[c+.4,.16]];const lr=x=>{let v=Math.log(20);for(let j=0;j<k.length-1;j++)if(x>=k[j][0])v=mx(Math.log(k[j][1]),Math.log(k[j+1][1]),cl((x-k[j][0])/(k[j+1][0]-k[j][0])));return v};let r=0;for(let j=-6;j<7;j++)r+=lr(t+j*.08)/13;r=exp(r);
  o.mode=t<a+.9?3:1;o.RO=13;o.infall=ss(12,5,r);o.cp=sph(r,.30,.6+.05*l);const tilt=ss(a+.6,b+1.0,t);o.cb=cam(o.cp,[0,0,0],.30+.25*u);
  // turn to look back out once inside
  {const f=o.cb.slice(6),R0=o.cb.slice(0,3),U0=o.cb.slice(3,6),an=tilt*TI;const f2=add(mul(f,cos(an)),mul(U0,sin(an))),u2=add(mul(U0,cos(an)),mul(f,-sin(an)));o.cb=[...R0,...u2,...f2]}
  o.sh=[0,.27];o.fl=mx(1.9,.95,tilt);const v=(t-s.start)/(a+.9-s.start),z=1/mx(1/12,1/70,pow(cl(v),1.2));o.aP=at(mx(.12,.0,v),mx(.02,.26,v),z);o.aM=mm(RZ(-.3-.4*v),mm(RX(-.3),RY(PI-.3)));Object.assign(o,pose(l*1.2));o.L1=nrm([-.3,.6,-.7]);o.aBlink=beacon(l);o.aTint=mul([1,1,1],1-ss(.8,1,v));
  o.fade=1-ss(c-1.1,c-.05,t);}
 if(i==5){o.mode=7;o.cp=sph(150-1.5*l,.20,2.2+.004*l);o.cb=cam(o.cp,[0,0,0],-.4);o.sh=[.27-.004*l,.60];o.fl=1.75;o.skyG=1.3;o.diskG=1.5;o.eS=[1.0,-7.9+.10*l,-15.5-.12*l,6.6];o.eR=.9+.018*l;o.eL=nrm([-.75,.55,.55]);
  const z=mx(8.6,9.4,u),wv=sin(l*5.2);o.aP=add(at(-.13+.03*sin(l*.6),.33+.018*sin(l*.9),z),[0,0,0]);o.aM=mm(RZ(-.16+.05*sin(l*.7)),mm(RX(.10),RY(.30+.10*sin(l*.5))));Object.assign(o,pose(l));o.rE=[-.52,.40,.10];o.rH=[-.62+.10*wv,.76,.16];
  o.L1=nrm([-.75,.55,.55]);o.C1=[1.9,1.78,1.6];o.L2=nrm([.2,-.9,.3]);o.C2=[.12,.27,.52];o.amb=[.025,.035,.06];o.blm=.40;o.exp0=1.0;}
 return o}
// ---------- 2D overlay
const paths=[];for(const b of [-6.4,-5.2,-4.2,-3.5,-2.2,-1.5,-.8,-.1,.6,1.3,2.0,3.4,4.1,5.0,6.2]){let x=[-15,b],v=[1,0];const h=x[0]*v[1]-x[1]*v[0],p=[];for(let i=0;i<1400;i++){const r=Math.hypot(...x);if(r<1.02||(r>17&&i>50))break;const dt=.012*max(1,r*.6),a=mul(x,-1.5*h*h/pow(r,5));v=add(v,mul(a,dt));x=add(x,mul(v,dt));const ra=r>1.5?r/Math.sqrt(1-1/r):2.598*(r-.4)/1.1;p.push([x[0]/r*ra,x[1]/r*ra,r])}paths.push({b,p})}
const q0=document.createElement('canvas');q0.width=q0.height=300;const qg=q0.getContext('2d',{willReadFrequently:true});let Q=null;
let sd=5;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
function overlay(g,t){
 g.save();g.globalCompositeOperation='lighter';g.lineCap='round';g.lineJoin='round';
 let i=S.findIndex(s=>t<s.end);if(i<0)i=S.length-1;const s=S[i],l=t-s.start;
 if(i==1){const o=state(t),r=Math.hypot(...o.cp),k=o.fl/r*H/2,X=W/2+o.sh[0]*H/2,Y=H/2-o.sh[1]*H/2,a=cue(2,'ขอบฟ้า'),b=cue(2,'แม้แต่'),h=ss(a-.9,a+.1,t);
  if(h>0){const R=2.62*k*1.012;g.save();g.globalAlpha=1;for(const [w,al]of[[26,.10],[12,.22],[4.5,.95]]){g.strokeStyle=`rgba(90,225,255,${al})`;g.lineWidth=w;g.beginPath();g.arc(X,Y,R,-PI/2,-PI/2+2*PI*h);g.stroke()}g.restore();
   }
  const e=ss(b-1.4,b-.4,t);if(e>0){paths.forEach((P,j)=>{const T0=b-1.5+(j*0.37%1)*.55;for(let n=0;n<8;n++){const hd=(t-T0-n*.8)*430;if(hd<0)continue;const L=250,p=P.p,N=p.length;const A=max(0,Math.floor(hd-L)),B=min(N-1,Math.floor(hd));if(A>=N-1)continue;
     for(const [w,al]of[[20,.07],[9,.22],[3.6,.95]]){g.lineCap='butt';for(let q=A;q<B;q+=6){const c=p[q],d=p[min(B,q+6)],f=(q-(hd-L))/L,ins=cl((c[2]-1.15)/.9);g.strokeStyle=`rgba(${mx(255,255,f)|0},${mx(170,236,f)|0},${mx(60,170,f)|0},${al*f*f*ins*e})`;g.lineWidth=w;g.beginPath();g.moveTo(X+c[0]*k,Y-c[1]*k);g.lineTo(X+d[0]*k,Y-d[1]*k);g.stroke()}}}})}
  if(h>0){const z=ss(a-.1,a+.45,t);g.globalCompositeOperation='source-over';g.globalAlpha=z;g.font='800 58px K';g.textAlign='center';g.textBaseline='middle';const ty=Y-2.62*k-92;g.lineJoin='round';g.lineWidth=14;g.strokeStyle='rgba(3,14,20,.92)';g.strokeText('ขอบฟ้าเหตุการณ์',W/2-50,ty);g.fillStyle='#7fe9ff';g.fillText('ขอบฟ้าเหตุการณ์',W/2-50,ty);g.lineWidth=4;g.strokeStyle='#7fe9ff';g.beginPath();g.moveTo(X,ty+44);g.lineTo(X,Y-2.62*k-8);g.stroke();g.globalAlpha=1}}
 if(i==3){const b=cue(4,'เท้า'),c=cue(4,'ร่างจึง'),z=ss(b-.1,b+.5,t)*(1-ss(c-.1,c+.4,t));if(z>0){const ar=(x,y,L,w)=>{const pl=1+.08*sin(l*7);L*=pl;for(const [gw,al]of[[18,.12],[8,.25],[0,.95]]){g.strokeStyle=g.fillStyle=`rgba(255,190,60,${al*z})`;g.lineWidth=w+gw;g.beginPath();g.moveTo(x,y);g.lineTo(x,y+L);g.stroke();g.beginPath();const q=w*1.9+gw*.4;g.moveTo(x-q,y+L);g.lineTo(x+q,y+L);g.lineTo(x,y+L+q*1.25);g.closePath();g.fill()}};
   ar(250,330,46,9);ar(790,330,46,9);ar(300,770,150,22);ar(740,770,150,22)}
  const c2=cue(4,'ถ้าเป็น'),d=ss(c2,c2+1,t),d2=pow(ss(c2+.1,s.end-.35,t),.85);if(d>0){sd=77;for(let j=0;j<520;j++){const a=rnd(),ph=(rnd()+l*(.22+.3*rnd()))%1,sz=.8+2.6*rnd(),x=W/2+(a-.5)*mx(mx(60,190,d2),14,ph*ph),y=mx(mx(980,330,d2),1090,ph),al=d*sin(PI*ph)*.85*(1-.7*ss(s.end-.5,s.end,t));g.strokeStyle=`rgba(255,${150+80*rnd()|0},90,${al})`;g.lineWidth=sz;g.beginPath();g.moveTo(x,y);g.lineTo(W/2+(x-W/2)*.94,y+22+50*ph);g.stroke()}}}
 if(i==4){const b=cue(5,'ก่อน'),m=cue(5,'ราว'),c=cue(5,'ส่วน'),z0=ss(b-.6,b+.4,t)*(1-ss(c-.9,c-.1,t));
  if(z0>0){sd=31;const X=W/2,Y=860;for(let j=0;j<420;j++){const an=rnd()*2*PI,ph=(rnd()+(t-b)*(.35+.5*rnd()))%1,R0=1500*pow(1-ph,1.5)+60,L=(40+190*rnd())*(1-ph*.6),ca=cos(an)*.62,sa=sin(an),al=z0*sin(PI*ph)*(.10+.35*rnd()),cy=rnd()<.6;g.strokeStyle=cy?`rgba(150,215,255,${al})`:`rgba(255,185,95,${al})`;g.lineWidth=1+2.4*rnd();g.beginPath();g.moveTo(X+ca*R0,Y+sa*R0);g.lineTo(X+ca*(R0+L),Y+sa*(R0+L));g.stroke()}
   const z=ss(m-.25,m+.2,t)*(1-ss(c-.7,c-.25,t));if(z>0){const q=cl((t-m)/(c-.5-m)),X=480,Y=560,R=165;g.save();g.globalCompositeOperation='source-over';g.globalAlpha=z;g.fillStyle='rgba(2,8,14,.55)';g.beginPath();g.arc(X,Y,R+26,0,7);g.fill();g.lineCap='butt';g.strokeStyle='rgba(110,225,255,.22)';g.lineWidth=12;g.beginPath();g.arc(X,Y,R,0,7);g.stroke();g.shadowColor='#4fd8ff';g.shadowBlur=26;g.strokeStyle='#8cecff';g.lineWidth=14;g.beginPath();g.arc(X,Y,R,-PI/2,-PI/2+2*PI*(1-q)+.0001);g.stroke();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='800 150px K';g.fillText('13',X,Y-14);g.shadowBlur=0;g.font='800 46px K';g.fillStyle='#8cecff';g.fillText('วินาที',X,Y+82);g.restore()}}}
 if(i==4){const c=cue(5,'ส่วน'),d=cue(5,'มีอะไร');if(t>c-.4){if(!Q){qg.fillStyle='#fff';qg.font='800 300px K';qg.textAlign='center';qg.textBaseline='middle';qg.fillText('?',150,165);const im=qg.getImageData(0,0,300,300).data;Q=[];sd=9;while(Q.length<2600){const x=rnd()*300|0,y=rnd()*300|0;if(im[(y*300+x)*4+3]>128)Q.push([x-150,y-150,rnd(),rnd(),rnd(),rnd()])}}
   const e0=ss(c-.4,c+.5,t),out=1;for(const q of Q){const k=ss(c+.1+q[2]*.7,d+.35+q[2]*.6,t),an=q[3]*2*PI+l*.25,rr=170+q[4]*620,sx=W/2+cos(an)*rr*.72,sy=680+sin(an)*rr;const fl=.55+.45*sin(l*(2+4*q[5])+q[3]*40),x=mx(sx,W/2+q[0]*2.7+4*sin(l*1.7+q[4]*30),k),y=mx(sy,670+q[1]*2.7+4*cos(l*1.4+q[5]*30),k),al=e0*fl*(.50+.42*k),R=1.2+2.3*q[4]*q[4];const cc=q[5]<.65?'120,225,255':'255,205,120';g.fillStyle=`rgba(${cc},${al*.16})`;g.beginPath();g.arc(x,y,R*3.6,0,7);g.fill();g.fillStyle=`rgba(${cc},${al})`;g.beginPath();g.arc(x,y,R,0,7);g.fill()}}}
 g.restore()}
