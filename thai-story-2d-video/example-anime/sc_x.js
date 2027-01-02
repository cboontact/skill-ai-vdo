// clip 60 helpers
const DGQ=doomC('g'),DW=doomC('w'),T1=thorC(TH1),T2=thorC(TH2,['#4ad890','#1f8a54','#0a3a2a']),T3=thorC(TH3,['#ff5a4a','#c4222e','#6a0c20'],['#5a6a94','#2c3862'],1),T4=thorC(TH4,['#ffd24a','#c8841c','#5a300a'],['#4a2a4a','#2a1430']),T5=thorC(TH5,['#9ac8ff','#3a6ad8','#14205a'],['#5a6080','#2c3048']);
const spR=['#14021a','#4a0c34',[.5,'#a82440'],[.75,'#ff6a3a'],[1,'#ffd07a']],spB=['#02061c','#0a1a4a',[.55,'#1c4a9a'],[.8,'#5aa8e0'],[1,'#c8f4ff']],spG=['#020a12','#06302c',[.55,'#0f6a4a'],[.8,'#4ad890'],[1,'#e0ffc0']],spK=['#020108','#0a0618','#1a1030','#2c1a4a'],dawn=['#2a2a7a','#8a4a9a',[.5,'#ff7a7a'],[.72,'#ffc46a'],[1,'#fff0b0']];
const hero=(C,x,y,s,t,o={})=>aFig(C,x,y,s,t,{h:1,bust:1,...o});
const night=(t,c=spA)=>0;
const statA=(x,y,s,t)=>aLt({rim:'#ffe0a0',k:.5},()=>{const C={...DW,suit:'#c8b48a',cape:['#e8d8b0','#b09a70','#6a5a44']};g.save();aFig(C,x,y,s,0,{la:[-190,660],ra:[300,120],hands:['fist','open'],e:{dead:1}});g.restore()});
const crowd=(y,t,n=9,s=.34,c='#1a1030')=>{for(let i=0;i<n;i++){const x=-20+i*1120/(n-1),z=s*(.9+rnd(i)*.25);at0(x,y+rnd(i+4)*40+Math.sin(t*2+i)*4,z,()=>{aF('M-260 700 C-260 260 -200 200 -80 180 L-60 110 C-130 60 -130 -160 0 -170 C130 -160 130 60 60 110 L80 180 C200 200 260 260 260 700 V3000 H-260 Z',c);aS('M60 110 L80 180 C200 200 250 250 256 420 M0 -170 C130 -160 130 60 60 110',7,'rgba(255,200,140,.8)')})}};
