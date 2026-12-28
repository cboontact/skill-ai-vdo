// Cover image, 1080x1920. Text stays inside y 250-1670: the profile grid crops the top and bottom.
function cover(){const t=1.2,C=X.cover;sky(['#1f4fa8','#5fa4e6','#d9f0fb']);
 g.save();g.translate(W/2,1050);for(let i=0;i<18;i++){g.rotate(Math.PI/9);poly([[0,0],[-95,-1500],[95,-1500]],'rgba(255,255,255,.075)')}g.restore();
 cloud(130,830,.7,'#d6e8fa',1);cloud(1000,850,.5,'#d6e8fa',1);
 ridge(1010,170,1.2,'#7fa3d6');ridge(1110,110,3.4,'#5f8fbb',1.4);mist(1120,t,.6);ridge(1210,60,5.2,'#5aa08f',1.6);chedi(175,1330,1.02);tree(20,1340,1.1);tree(395,1335,.7);mist(1310,t,.5,5,4);ground(1330,'#bfe3e0','#3f8f86');
 for(let i=0;i<80;i++){const x=rnd(i*3)*W,y=1345+rnd(i*7)*90,h=30+rnd(i)*40;path(`M${x} ${y} Q${x} ${y-h*.6} ${x+8} ${y-h}`,null,i%2?'#f2fbff':'#8fcfc4',7)}
 person(735,1565,1.42,t,{mouth:.75,breath:1.2,glove:1,jacket:1});
 const flake=(x,y,s,a)=>at0(x,y,s,()=>{g.globalAlpha=a;for(let i=0;i<6;i++){g.rotate(Math.PI/3);path('M0 0 V-52 M-14 -44 L0 -30 L14 -44',null,'#fff',9)}});
 [[90,725,.6,.9],[1000,730,.55,.85],[420,760,.55,.8],[1000,1020,.45,.7],[440,1010,.45,.75]].forEach(q=>flake(...q));
 txt(C.line1,540,445,fit(C.line1,900,170),'#fff','center','#0f2f66',34);txt(C.line2,540,630,fit(C.line2,960,186),'#ffdd1f','center','#0f2f66',38);
 at0(268,1490,1,()=>{g.rotate(-.05);g.save();g.shadowColor='rgba(10,30,70,.45)';g.shadowBlur=40;g.shadowOffsetY=14;rr(-225,-150,450,275,54,'#e8493f');g.restore();const s=X.main_prefix+X.main+'°C';txt(s,0,38,fit(s,390,168),'#fff');txt(C.badge,0,98,fit(C.badge,400,42),'#ffe9a8')});
 pill(735,1642,C.foot,40,'rgba(12,38,84,.9)','#fff')}
