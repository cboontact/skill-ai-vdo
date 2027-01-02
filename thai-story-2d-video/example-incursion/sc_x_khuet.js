const N=NAN,K=KH,NQ=N.cols,es1=x=>{x=cl(x);return x*x*(3-2*x)};
const dimQ=(k,c='20,6,10')=>{g.fillStyle=`rgba(${c},${k})`;g.fillRect(-200,-200,1500,2400)};
const crossQ=(x,y,s,k)=>{if(k>0)N.T(x,y,s*k,()=>{N.S('M-90 -90 L90 90 M90 -90 L-90 90',56,NQ.INK);N.S('M-90 -90 L90 90 M90 -90 L-90 90',36,'#e8362a')})};
const flashQ=(t,t0)=>{const k=1-(t-t0)/.35;if(k>0&&k<=1){g.fillStyle=`rgba(255,250,225,${.8*k})`;g.fillRect(-200,-200,1500,2400)}};
const WAI={fa:[[-20,-500],[92,-598]],ba:[[130,-520],[100,-600]]};
const word=(s,x,y,z,k,c)=>{if(k>0)N.T(x,y,Math.max(.01,k),()=>N.big(s,0,0,z,c))};
// walled city below the mountain
const cityV=(m='day')=>N.keep('city'+m,()=>{K.sky(m);if(m!='night'){N.cloud(200,560,.9,'#f6e6c4');N.cloud(880,500,.7,'#f6e6c4')}K.doi(820,230,2.5,m=='night'?'#203650':'#5f8c98');K.doi(940,120,.6,m=='night'?'#1a3040':'#4a7a68',60);K.ground(1000,'#b8a060');for(const[x,s]of[[120,.5],[280,.38],[800,.4],[960,.52]])N.house(x,1090,s);N.chedi(540,1150,.75);for(const x of[60,210,380,700,860,1010])N.tree(x,1150,.45);
 const w='M-130 1180 H1210 V1360 H-130 Z';N.D(w,'#b8603c',5);N.clp(w,()=>{for(let j=0;j<6;j++)for(let i=0;i<22;i++)N.l(K.box(-150+i*64+(j%2)*32,1180+j*32,64,32),3,'#6a2c18')});for(let i=0;i<20;i++)N.D(K.box(-120+i*70,1132,42,50),'#b8603c',4);K.gate(540,1360,.62);
 N.D('M-130 1360 H1210 V1500 H-130 Z','#3f7a8a',5);for(let i=0;i<6;i++)N.S(`M${-60+i*190} ${1400+(i%3)*30} q30 -12 60 0 q30 12 60 0`,5,'#a8d8d8');for(let i=0;i<9;i++)K.lotus(40+i*130,1440+(i%2)*30,.4,i);K.ground(1500);K.grass(1540,1900,40,3);N.wear(300,.25)});
const frameQ=(x,y,w,h,fn)=>{g.save();g.beginPath();g.rect(x,y,w,h);g.clip();fn();g.restore();N.band(K.box(x,y,w,h),20)};
const medQ=(i,x,y,k,t)=>{if(k>0)N.T(x,y,Math.max(.01,k),()=>{N.G(0,0,150,'255,200,100',.6);N.med(0,0,108);N.C(0,0,58,'#8e1c14');N.big('๑๒๓๔๕๖๗'[i],0,30,90,'#fff3cf')})};
const signQ=(x,y,s,txt1,txt2)=>N.T(x,y,s,()=>{N.D(K.box(-22,-40,44,360),'#8a5630',5);N.D('M-340 -250 H340 V-40 H-340 Z','#a86c38',8);for(let i=1;i<4;i++)N.l(`M-340 ${-250+i*52} H340`,3,'#6a3a18');N.big(txt1,0,-166,80,'#fff3cf');N.big(txt2,0,-72,80,'#fff3cf')});
