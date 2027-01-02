function cover(){const t=2.2;
 g.save();g.beginPath();g.rect(-10,-10,550,1940);g.clip();gradB(['#1f7a7a','#7ad0a8','#fff4c0']);rays(540,900,t,'255,255,230',.22);wingF(540,1960,2.5,t);aplT(60,1330,1.0,t);g.restore();
 g.save();g.beginPath();g.rect(540,-10,560,1940);g.clip();gradB(['#0c0614','#3a1050','#c02a6a']);castB(930,1330,.95,t,{c:'#5a4a78',d:'#3a2c58',r:'#1c7a4a',f:GLDA,w:'#ffb84a'});glow(540,950,560,'255,90,200',.4);g.restore();
 halfs(540,2030,2.35,(x,y,s)=>MGL(x,y,s,t,{noshadow:1,smile:1}),(x,y,s)=>MGC(x,y,s,t,{noshadow:1,ang:1,smirk:1}));
 path('M540 -10 V1930',null,'#fff',12);
 g.fillStyle=lg(1180,1500,['rgba(12,6,24,0)','rgba(12,6,24,.96)']);g.fillRect(-10,1180,1100,800);
 txt('มอร์แกน เลอ เฟย์',540,430,fit('มอร์แกน เลอ เฟย์',900,190),'#ffdd57','center',INK,44);
 pill(540,1455,'นางฟ้า หรือ แม่มดร้าย?',78,'#c4222e','#fff');
 txt('พี่สาวกษัตริย์อาเธอร์',540,1680,fit('พี่สาวกษัตริย์อาเธอร์',880,120),'#fff','center',INK,38)}
