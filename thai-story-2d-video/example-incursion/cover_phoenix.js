function cover(){const t=2.2;gradB(['#12021c','#a8142a','#ffa03a']);rays(540,900,t,'255,230,170',.18);
 g.save();g.beginPath();g.rect(-20,-20,560,2000);g.clip();g.fillStyle=lg(0,1920,['#1a6ab0','#4ad0c0','#fff0a0']);g.fillRect(-20,-20,560,2000);rays(540,900,t,'255,250,210',.2);PHB(540,900,1.35,t,1,{p:'o'});g.restore();
 g.save();g.beginPath();g.rect(540,-20,560,2000);g.clip();PHB(540,900,1.35,t,1,{p:'d'});g.restore();
 emb(t,1,40);glow(540,1000,520,'255,220,140',.45);
 halfs(540,2010,2.35,(x,y,s)=>PHN(x,y,s,t,{noshadow:1,w:1,look:0}),(x,y,s)=>DPH(x,y,s,t,{noshadow:1,w:1,ang:0,pow:1,pc:'255,130,40',pw:'#ffd060'}));
 g.fillStyle=lg(1260,1560,['rgba(24,2,12,0)','rgba(24,2,12,.95)']);g.fillRect(-10,1260,1100,760);
 txt('ฟีนิกซ์',540,455,fit('ฟีนิกซ์',860,270),'#ffdd57','center',INK,46);
 pill(540,1480,'พลังที่กลืนคนใช้',92,'#c4222e','#fff');
 txt('จีน เกรย์',540,1690,fit('จีน เกรย์',760,160),'#fff','center',INK,38)}
