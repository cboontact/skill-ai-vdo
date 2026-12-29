function cover(){const t=1.9,G0=LT;g.setTransform(1,0,0,1,0,0);
 full(gl(0,0,0,H,['#0a0410','#3a0e28','#a02a40','#2a0a18']));shine(540,820,900,'#ff7a80',.55);
 for(let i=0;i<13;i++){const A=i*.483+.2,R=430+rnd(i)*90;at0(540+Math.cos(A)*R*.98,900+Math.sin(A)*R*1.05,1.1+rnd(i)*.5,()=>lit(RAGE,()=>cp(['M-60 -9 H60 V9 H-60 Z','M-40 -26 L36 -36 L44 22 L-30 34 Z','M-8 -70 H8 L12 60 H-12 Z'][i%3],'#a8aeb8',{dx:9,b:.4})),A*1.7)}
 lit({...RAGE,amb:'#b87888'},()=>magB(540,1080,1.5,t,{eye:.95,brow:.9}));
 g.fillStyle=gl(0,1330,0,1720,['rgba(8,2,8,0)','rgba(8,2,8,.96)']);g.fillRect(0,1330,1080,600);look(1);g.setTransform(1,0,0,1,0,0);
 const T=(s,y,z,c,sh)=>{while(tw(s,z)>860)z-=2;g.save();g.font=`800 ${z}px K`;g.textAlign='center';g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=44;g.shadowOffsetY=6;g.fillStyle=c;for(let i=0;i<3;i++)g.fillText(s,540,y);g.restore();return z};
 T('แม็กนีโต',452,236,'#ffffff');g.fillStyle='#e8b23c';g.fillRect(240,500,600,9);
 T('ตัวร้ายที่หลายคนบอกว่า',1500,96,'#ffd9a0');T('“คิดถูก”',1640,170,'#ffffff')}
