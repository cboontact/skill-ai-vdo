const VIO='#5f34a0',GRN='#1f7a5a',SEA='#0f6aa8',TEA='#0e7f86',MAG='#b0287e',ORA='#c25a12';
const up1=(t,t0,d=.4)=>ss((t-t0)/d);
const ring=(x,y,r,k,c='#ffdd57')=>{if(k>0)at0(x,y,k,()=>{g.beginPath();g.arc(0,0,r,0,7);g.strokeStyle='#0c1420';g.lineWidth=20;g.stroke();g.strokeStyle=c;g.lineWidth=11;g.stroke()})};
const veil1=(k,c='4,2,18')=>{if(k>0){g.fillStyle=`rgba(${c},${k})`;g.fillRect(-300,-300,1800,2800)}};
// falling through rings of light
const fall=(t,sp=1,x=540,y=800)=>{qbg(t,2,2);for(let i=0;i<11;i++){const u=((t*.42*sp+i/11)%1),r=40+u*u*1300;g.beginPath();for(let j=0;j<=40;j++){const A=j*.15708;g.lineTo(x+Math.cos(A)*r*(1+.06*Math.sin(A*5+i*2+t*2)),y+Math.sin(A)*r*(1+.06*Math.cos(A*4+i)))}g.strokeStyle=['rgba(55,224,255,','rgba(255,79,184,','rgba(255,178,74,'][i%3]+(u*.75)+')';g.lineWidth=8+u*46;g.stroke()}for(let i=0;i<26;i++){const u=(t*.9*sp+rnd(i))%1,A=i*2.4,r=60+u*u*1200;path(`M${x+Math.cos(A)*r} ${y+Math.sin(A)*r} L${x+Math.cos(A)*r*1.12} ${y+Math.sin(A)*r*1.12}`,null,`rgba(255,255,255,${u*.7})`,3+u*7)}glow(x,y,260,'255,255,255',.75)};
const shrinkRings=(x,y,t,k,c='255,90,90')=>{if(k>0&&k<1)for(let i=0;i<3;i++){const u=cl(k*1.3-i*.15);g.beginPath();g.arc(x,y,Math.max(1,300*(1-u)),0,7);g.strokeStyle=`rgba(${c},${.9*(1-u)})`;g.lineWidth=14;g.stroke()}};
const dust=(x,y,t,k,n=46,c='#8a6a58')=>{if(k>0&&k<1)for(let i=0;i<n;i++){const u=cl(k*1.6-rnd(i)*.6);if(u>0&&u<1){const X=x+(rnd(i+5)-.5)*170+u*(160+rnd(i+9)*190),Y=y-rnd(i+2)*480-u*(60+rnd(i+7)*150);al(1-u,()=>at0(X,Y,1,()=>rr(-8,-8,16,16,3,c),u*5+i))}}};
