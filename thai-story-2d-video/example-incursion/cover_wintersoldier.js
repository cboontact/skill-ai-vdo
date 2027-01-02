function cover(){const t=1.3;const Y0=YOF;YOF=0;sky(['#0a1420','#1a3a54','#6ab0d0']);rays(540,960,t,'200,240,255',.16);glow(540,960,560,'140,220,255',.5);
 for(const q of[-1,1])for(let i=0;i<8;i++)path(`M${540+q*600} ${180+i*220} l${-q*(190+(i%3)*70)} -60 l${q*60} 130 Z`,'rgba(225,245,255,.82)',IK,7);
 light(STL,()=>WSO(540,2010,2.7,t,{p:'proud',m:'anger',hands:['fist','fist']}));
 for(let i=0;i<46;i++)circ(rnd(i+4)*1080,rnd(i+9)*1900,4+rnd(i)*8,'rgba(255,255,255,.75)');
 g.fillStyle=lg(1300,1620,['rgba(4,10,24,0)','rgba(4,10,24,.96)']);g.fillRect(-10,1300,1100,700);
 txt('วินเทอร์',540,370,230,'#ffffff','center',INK,46);txt('โซลเจอร์',540,560,fit('โซลเจอร์',720,190),'#bfeaff','center',INK,42);
 pill(540,1530,'อาวุธที่เคยเป็นเพื่อน',88,'#c4222e','#fff');txt('เล่าจากฉบับคอมิก',540,1726,fit('เล่าจากฉบับคอมิก',760,104),'#ffffff','center',INK,32);YOF=Y0}
