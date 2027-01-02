// motion.js: camera, depth and transitions around the scenes in S. CAM[i](at) -> {k:[[time,zoom,x,y,seconds]..], hit:[[time,px]..]}; TR[i] = how scene i+1 comes in
const FPS=D.fps||24,es=x=>{x=cl(x);return x*x*x*(x*(x*6-15)+10)},eo=x=>1-(1-cl(x))**4;
const camAt=(i,t)=>{const c=CAMK[i],L=D.scenes[i].end-D.scenes[i].start;let [,z,x,y]=c.k[0];for(const q of c.k.slice(1)){const u=es((t-q[0]+.12)/(q[4]||.85));z=mix(z,q[1],u);x=mix(x,q[2],u);y=mix(y,q[3],u)}
 z*=1.05+.045*cl(t/L);x+=20*Math.sin(t*.55+i*1.7);y+=11*Math.sin(t*.8+i);let r=.0065*Math.sin(t*.45+i*2.1);
 for(const [q,a] of c.hit||[])if(t>q&&t<q+.6){const u=1-(t-q)/.6;x+=Math.sin(t*61)*a*u*u;y+=Math.cos(t*53)*a*u*u;z*=1+.0022*a*u*u}
 y+=90;x=cl(x,540/z-14,1094-540/z);y=cl(y,860/z-60,2030-1060/z);return{z,x,y,r}};
let CAMK=null,PX=0;
// far things slide less than near ones
const far=(f,k)=>function(...a){g.save();g.translate(PX*k,0);f(...a);g.restore()};
sun=far(sun,.55);moon=far(moon,.6);stars=far(stars,.7);city=far(city,.38);mount=far(mount,.45);cloud=far(cloud,.3);houses=far(houses,.35);tree=far(tree,.2);
const TINT=typeof TINTS!='undefined'?TINTS:['170,255,200','255,214,150','255,226,160','255,220,150','200,170,255','190,255,215','190,90,220','220,190,255','255,225,170','255,220,190','255,170,120','255,150,110','170,255,205','170,240,255','255,190,140','190,255,205'];
function near(i,t){for(let j=0;j<16;j++){const s=rnd(j*3+i),d=1.3+s*1.6,r=10+s*46,X=((rnd(j+i*7)*1500+t*(14+s*46)*(j%2?1:-1)-(PX||0)*d*-1.2)%1500+1500)%1500-210,Y=((rnd(j*5+i)*2100-t*(16+rnd(j)*38))%2100+2100)%2100-90;glow(X,Y,r,TINT[i%16],(.13+.15*rnd(j*9))*(.7+.3*Math.sin(t*1.4+j)))}}
function scene(i,t,ha=1){const c=camAt(i,t),keep=HUD.m;g.save();HUD.m=g.getTransform();HUD.a=ha;PX=c.x-540;HUD.fg=()=>{g.save();g.setTransform(HUD.m);near(i,t);g.restore()};
 g.translate(540,860);g.rotate(c.r);g.scale(c.z,c.z);g.translate(-c.x,-c.y);S[i](t);g.restore();if(HUD.fg){HUD.fg();HUD.fg=null}HUD.a=1;HUD.m=keep}
const clip=(p,fn)=>{g.save();g.clip(p);fn();g.restore()},eye=(R,h=.65)=>new Path2D(`M${540-R} 860 Q540 ${860-2*h*R} ${540+R} 860 Q540 ${860+2*h*R} ${540-R} 860 Z`);
const LAY=[0,1].map(()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c.getContext('2d')});
const keepLay=(q,a=1)=>{q.globalAlpha=a;q.drawImage(cv,0,0)},putLay=(q,a=1)=>{g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=a;g.drawImage(q.canvas,0,0);g.restore()};
const blurred=(k0,k1,n,fn)=>{for(let j=0;j<n;j++){g.save();fn(mix(k0,k1,(j+.5)/n));g.restore();keepLay(LAY[0],1/(j+1))}putLay(LAY[0])}; // whole pictures are averaged, so figures stay solid
const TRANS={// a: outgoing, b: incoming, k: 0..1
 eye(a,b,k){a(1-k*3);const R=2500*es(k)**1.6+4;clip(eye(R),()=>b(1));g.save();for(const [w,c] of[[60,'#2b1d3a'],[42,'#f2bd3f'],[14,'#fff3c0']]){g.strokeStyle=c;g.lineWidth=w*(.5+k);g.stroke(eye(R))}g.restore()},
 portal(a,b,k){a(1-k*3);const R=1240*es(k)+2,p=new Path2D();p.arc(540,860,R,0,7);clip(p,()=>b(1));for(let q=0;q<54;q++){const c=q*.1164+k*9,r=R+rnd(q)*46-8,l=.10+rnd(q+3)*.16;g.beginPath();g.arc(540,860,Math.max(1,r),c,c+l);g.strokeStyle=q%3?'rgba(255,170,60,.95)':'rgba(255,240,190,.95)';g.lineWidth=5+rnd(q+9)*13;g.lineCap='round';g.stroke()}},
 zoom(a,b,k){const u=es(k);blurred(cl(k-.02),cl(k+.02),3,q=>{const v=es(q);g.translate(540,860);g.scale(1+v*2.4,1+v*2.4);g.translate(-540,-860);a(1-k*3)});const A=ss((k-.3)/.4);if(A>0){keepLay(LAY[1]);b(1);keepLay(LAY[0]);putLay(LAY[1]);putLay(LAY[0],A)}},
 whip(a,b,k,d=1){const f=q=>{const u=es(q)*W*d;for(const [o,fn] of[[-u,()=>a(1-k*2)],[-u+W*d,()=>b(1)]]){g.save();g.translate(o,0);const p=new Path2D();p.rect(0,0,W,H);g.clip(p);fn();g.restore()}};blurred(cl(k-.018),cl(k+.018),4,f)},
 lift(a,b,k){const f=q=>{const u=es(q)*H;for(const [o,fn] of[[u,()=>a(1-k*2)],[u-H,()=>b(1)]]){g.save();g.translate(0,o);const p=new Path2D();p.rect(0,0,W,H);g.clip(p);fn();g.restore()}};blurred(cl(k-.018),cl(k+.018),4,f)},
 strips(a,b,k){a(1-k*3);const p=new Path2D(),n=7;for(let q=0;q<n;q++){const u=es(k*1.7-q*.1),w=W/n+1;q%2?p.rect(q*W/n,H-H*u,w,H*u):p.rect(q*W/n,0,w,H*u)}clip(p,()=>b(1))},
 slash(a,b,k){a(1-k*3);const u=es(k)*1300,p=new Path2D(`M${540+300-u} -20 L${540+300+u} -20 L${540-300+u} 1940 L${540-300-u} 1940 Z`);clip(p,()=>b(1));g.save();g.lineWidth=26*(1-k)+4;g.strokeStyle='#fff';g.stroke(p);g.restore()}};
function draw(f){const T=(f+.5)/FPS;CAMK=CAMK||CAM.map(c=>c(at));let i=D.scenes.findIndex(s=>T>=s.start&&T<s.end);if(i<0)i=D.scenes.length-1;const s=D.scenes[i],t=T-s.start,du=.62;HUD.m=null;
 if(i&&t<du){const p=D.scenes[i-1],[n,d]=[].concat(TR[i-1]);TRANS[n](h=>scene(i-1,T-p.start,Math.max(0,h)),h=>scene(i,t,h),t/du,d)}else scene(i,t)}
