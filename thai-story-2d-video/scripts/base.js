const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ss=x=>{x=cl(x);return x*x*(3-2*x)};
const pop=x=>x<=0?0:x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2;
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const at=(s,txt)=>{const w=D.words.filter(w=>w[0]==s);let j='',m=[];for(const x of w){m.push([j.length,x[1]]);j+=x[3]}const i=j.indexOf(txt);if(i<0)throw 'cue '+txt;return m.filter(x=>x[0]<=i).pop()[1]-D.scenes[s-1].start};
const since=(t,t0,d=.45)=>pop((t-t0)/d);
function lg(y0,y1,st){const q=g.createLinearGradient(0,y0,0,y1);st.forEach((c,i)=>q.addColorStop(i/(st.length-1),c));return q}
// outlines: LWK is their thickness (1 = the old heavy line, .6 since the user found it too thick). Dark strokes get thinner, dark under-shapes shrink, and a close-up does not make them grow with the figure
let LWK=.6;const DKC={},isDk=c=>{if(typeof c!='string'||c[0]!='#')return 0;if(c in DKC)return DKC[c];const h=c.length<5?[1,2,3].map(i=>parseInt(c[i]+c[i],16)):[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));return DKC[c]=Math.max(...h)<46?1:0};
const zoomK=()=>{const m=g.getTransform(),z=Math.hypot(m.a,m.b);return z>1.1?Math.sqrt(1.1/z):1};
const lwOf=(lw,f)=>{const k=1-(1-LWK*zoomK())*(f?1:.85);return lw>14&&!f?lw-(1-LWK)*9:lw>8&&!f?lw*(k+1)/2:lw*k};
function rr(x,y,w,h,r,f){if(LWK<1&&w>16&&h>16&&w<900&&isDk(f)){const d=(1-LWK)*6.5;x+=d;y+=d;w-=2*d;h-=2*d}g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}}
function circ(x,y,r,f){if(LWK<1&&r>12&&isDk(f))r-=(1-LWK)*6;g.beginPath();g.arc(x,y,Math.max(0,r),0,7);g.fillStyle=f;g.fill()}
function ell(x,y,a,b,f,rot=0){g.beginPath();g.ellipse(x,y,a,b,rot,0,7);g.fillStyle=f;g.fill()}
function poly(p,f){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();g.fillStyle=f;g.fill()}
function path(d,f,s,lw=8){const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s){g.strokeStyle=s;g.lineWidth=LWK<1&&isDk(s)?lwOf(lw,f):lw;g.lineCap='round';g.lineJoin='round';g.stroke(p)}}
function txt(s,x,y,size,f='#fff',al='center',st,lw=14){g.font=`800 ${size}px K`;g.textAlign=al;g.textBaseline='alphabetic';if(st){g.strokeStyle=st;g.lineWidth=lw;g.lineJoin='round';g.strokeText(s,x,y)}g.fillStyle=f;g.fillText(s,x,y)}
function tw(s,size){g.font=`800 ${size}px K`;return g.measureText(s).width}
function at0(x,y,sc,fn,rot=0){if(sc<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(sc,sc);fn();g.restore()}
function sky(c){g.fillStyle=lg(0,1250,c);g.fillRect(-60,-160,W+320,H+480)}
function sun(x,y,r,t,a=1){g.save();const q=g.createRadialGradient(x,y,r*.6,x,y,r*4.2);q.addColorStop(0,`rgba(255,236,170,${.75*a})`);q.addColorStop(1,'rgba(255,220,150,0)');g.fillStyle=q;g.fillRect(x-r*4.3,y-r*4.3,r*8.6,r*8.6);g.translate(x,y);g.rotate(t*.12);for(let i=0;i<12;i++){g.rotate(Math.PI/6);rr(-9,-r*1.62-6*Math.sin(t*2+i),18,r*.34,9,`rgba(255,214,92,${.9*a})`)}g.restore();circ(x,y,r,'#ffd24a');circ(x-r*.18,y-r*.18,r*.74,'#ffdf73')}
function cloud(x,y,s,f='#fff',a=.95){g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);g.fillStyle=f;g.beginPath();[[-95,0,52],[-40,-38,66],[40,-48,76],[108,-6,56],[10,8,64]].forEach(c=>{g.moveTo(c[0]+c[2],c[1]);g.arc(...c,0,7)});g.fill();rr(-147,-4,311,58,29,f);g.restore()}
function ridge(base,amp,seed,f,fr=1){g.beginPath();g.moveTo(-60,H+320);for(let x=-60;x<=W+240;x+=12){const u=x/W*fr;const y=base-amp*(.55*Math.sin(u*3.1+seed)+.28*Math.sin(u*7.3+seed*2.3)+.12*Math.sin(u*15.7+seed*4.1)+.05*Math.sin(u*37+seed));g.lineTo(x,y)}g.lineTo(W+240,H+320);g.closePath();g.fillStyle=f;g.fill()}
function mist(y,t,a,n=5,seed=1){g.save();g.filter='blur(26px)';for(let i=0;i<n;i++){const x=((rnd(i+seed)*1500+t*(16+rnd(i*3+seed)*20))%1700)-300;ell(x,y+rnd(i*7+seed)*60-30,300+rnd(i*5+seed)*170,38+rnd(i+seed*9)*26,`rgba(255,255,255,${a})`)}g.restore()}
function tree(x,y,s,f='#3f8f5a',d='#2f7449'){at0(x,y,s,()=>{rr(-9,-70,18,74,6,'#7a5237');circ(-34,-96,44,d);circ(34,-98,46,d);circ(0,-138,54,f);circ(-22,-104,38,f);circ(26,-108,36,f)})}
function pine(x,y,s,f='#2f6b66'){at0(x,y,s,()=>{rr(-7,-30,14,34,4,'#5f4a3c');for(let i=0;i<3;i++)poly([[-52+i*12,-24-i*40],[52-i*12,-24-i*40],[0,-104-i*40]],f)})}
function ground(y,c1,c2){g.beginPath();g.moveTo(-60,H+320);g.lineTo(-60,y+30);g.lineTo(0,y+26);g.bezierCurveTo(260,y-30,640,y+40,W,y-6);g.lineTo(W+240,y-22);g.lineTo(W+240,H+320);g.closePath();g.fillStyle=lg(y,H,[c1,c2]);g.fill()}
function card(x,y,w,h,k,fn){at0(x+w/2,y+h/2,k,()=>{g.translate(-w/2,-h/2);g.save();g.shadowColor='rgba(15,40,70,.32)';g.shadowBlur=36;g.shadowOffsetY=14;rr(0,0,w,h,44,'rgba(255,255,255,.96)');g.restore();fn(w,h)})}
function pill(x,y,s,size,bg,fg,k=1){const w=tw(s,size)+size*1.3,h=size*1.75;at0(x,y,k,()=>{rr(-w/2,-h/2,w,h,h/2,bg);txt(s,0,size*.34,size,fg)})}
// --- life in the figures, and text that stays still while the camera moves (motion.js sets HUD)
const HUD={m:null,a:1,fg:null};
const hud=fn=>{if(HUD.fg){const f=HUD.fg;HUD.fg=null;f()}g.save();if(HUD.m)g.setTransform(HUD.m);g.globalAlpha*=HUD.a;if(g.globalAlpha>.003)fn();g.restore()};
const blink=u=>{u=u%3.7;return u<.24?1-.9*Math.sin(Math.PI*u/.24):1};
const loose=(a,t,x,q)=>[a[0]+Math.sin(t*2.1+x+q*1.3)*.05,a[1]+Math.sin(t*2.7+x+q)*.08];
const idle=(t,x)=>{g.rotate(Math.sin(t*1.3+x)*.014);g.translate(Math.sin(t*1.3+x)*5,0);const b=Math.sin(t*2.6+x)*.011;g.scale(1-b*.6,1+b)};
// colour (or list of colours) a turning into b: u 0..1, so a background never switches in one frame
const CM=(a,b,u)=>{if(Array.isArray(a))return a.map((x,i)=>CM(x,b[i],u));const h=q=>q.length<5?[1,2,3].map(i=>parseInt(q[i]+q[i],16)):[1,3,5].map(i=>parseInt(q.slice(i,i+2),16)),A=h(a),B=h(b),v=Math.max(0,Math.min(1,u));return'rgb('+A.map((x,i)=>Math.round(x+(B[i]-x)*v)).join()+')'};
