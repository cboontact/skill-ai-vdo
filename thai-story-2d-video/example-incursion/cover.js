function cover(){const t=3;sky(['#0a0726','#4a1160','#e0415e']);stars(120,t,1900);
 g.save();g.translate(540,860);for(let i=0;i<28;i++){const a=i*Math.PI/14;poly([[0,0],[Math.cos(a)*1500,Math.sin(a)*1500],[Math.cos(a+.11)*1500,Math.sin(a+.11)*1500]],'rgba(255,190,120,.10)')}g.restore();
 glow(540,900,820,'255,210,130',.75);earth(245,960,335,t,0);earth(835,960,335,2,1);crack(420,960,190,.9,3);crack(660,960,190,.9,8);
 glow(540,960,330,'255,245,200',1);spark(540,960,270,'#fff3c4');spark(540,960,165,'#fff');for(let i=0;i<18;i++){const a=i*2.4,d=470+rnd(i)*230,z=16+rnd(i+4)*30;at0(540+Math.cos(a)*d,930+Math.sin(a)*d,1,()=>poly([[-z,-z*.4],[0,-z],[z,-z*.2],[z*.5,z*.8],[-z*.6,z*.7]],EV[i%2][i%4]),a)}
 city(1720,7,'#2a0f3e','rgba(255,214,120,.75)',90,170);ground(1700,'#1a0a2c','#0c0518');guy(540,1800,.98,t,{up:1,wide:1,la:[-.6,2],ra:[-.6,2]});
 txt('INCURSION',540,520,118,CY,'center',INK,30);const s=fit('อินเคอชั่น',900,240);txt('อินเคอชั่น',540,760,s,'#fff','center',INK,46);txt('อินเคอชั่น',540,760,s,'#ffdd57','center');
 pill(540,1215,'เมื่อ 2 จักรวาลชนกัน',70,RED,'#fff');}
