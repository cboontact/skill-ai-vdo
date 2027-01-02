const N=NAN,NCQ=N.cols,es1=x=>{x=cl(x);return x*x*(3-2*x)};
const sun0=(x,y,r)=>{N.G(x,y,r*3,'255,210,120',.6);circ(x,y,r,'#ffe09a')};
const dim=(k,c='20,6,10')=>{g.fillStyle=`rgba(${c},${k})`;g.fillRect(-200,-200,1500,2400)};
const spot=(x,y,r,k=.7)=>{const q=g.createRadialGradient(x,y,r*.5,x,y,r*1.5);q.addColorStop(0,'rgba(20,6,10,0)');q.addColorStop(1,`rgba(20,6,10,${k})`);g.fillStyle=q;g.fillRect(-200,-200,1500,2400)};
const crossQ=(x,y,s,k)=>N.T(x,y,Math.max(.01,s*k),()=>{N.S('M-90 -90 L90 90 M90 -90 L-90 90',56,NCQ.INK);N.S('M-90 -90 L90 90 M90 -90 L-90 90',38,NCQ.TR)});
const bubM=(x,y,s,k,fn)=>N.T(x,y,Math.max(.01,s*k),()=>{N.D('M-210 -20 C-230 -130 -110 -170 -40 -140 C20 -190 160 -170 190 -100 C260 -60 240 60 150 70 C90 120 -30 110 -70 80 L-150 150 L-130 64 C-200 50 -220 20 -210 -20 Z','#fff3d8',8);fn&&fn()});
const wiseM=(x,y,s,t,o={})=>N.per(x,y,s,t,{w:3,top:'#f2ead8',slv:1,btn:1,bot:'pt',bc:'#5a4a3a',hs:'short',hc:'#d8d4c8',old:1,gl:1,bd:1,fh:1.05,m:'flat',...o});
const V3=(x,y,s,t)=>{N.per(x-250*s,y,s,t,{w:1,top:'#3a7a6a',bot:'sin',hs:'bun',ear:1,fw:.92,m:'o',talk:1,fa:[[-60,-500],[100,-690]],q:1});N.per(x+20*s,y+10,s,t,{w:2,top:'#8a3a5a',bot:'sin',sc:['#8a5a3a',NCQ.GO,NCQ.TR],hs:'bun',old:1,hc:'#cfcabc',fw:1.06,fh:.95,ew:1.4,m:'o',b:.8,ba:[[120,-560],[110,-700]]});g.save();g.translate(x+290*s,0);g.scale(-1,1);N.per(0,y,s,t,{w:3,top:'#c98a3a',slv:1,bot:'pt',bc:'#3a4a5a',hs:'short',cl:'#f0e0c0',st:1,fw:1.05,m:'o',b:.5,ew:1.3,fa:[[-60,-500],[60,-700]]});g.restore()};
