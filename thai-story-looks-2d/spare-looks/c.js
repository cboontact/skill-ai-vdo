const W=1080,H=1920,mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};let cv=mk(),g=cv.getContext('2d');
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)},P=d=>d instanceof Path2D?d:new Path2D(d),mix=(a,b,k)=>a+(b-a)*k;
const lg=(x0,y0,x1,y1,s)=>{const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>q.addColorStop(Array.isArray(c)?c[0]:i/(s.length-1),Array.isArray(c)?c[1]:c));return q},rg=(x,y,r,s)=>{const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach((c,i)=>q.addColorStop(Array.isArray(c)?c[0]:i/(s.length-1),Array.isArray(c)?c[1]:c));return q};
const F=(d,c)=>{g.fillStyle=c;g.fill(P(d))},S=(d,w,c)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke(P(d))},C=(x,y,r,c)=>{g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=c;g.fill()},T=(x,y,s,fn,r=0,fx=1)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s*fx,s);fn();g.restore()},cl=(d,fn)=>{g.save();g.clip(P(d));fn();g.restore()};
const G=(x,y,r,c,a=1)=>{g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a;g.fillStyle=rg(x,y,r,[`rgba(${c},1)`,[.35,`rgba(${c},.35)`],`rgba(${c},0)`]);g.fillRect(x-r,y-r,2*r,2*r);g.restore()};
const limb=(pts,ws,c)=>{for(let i=0;i<pts.length-1;i++){const[a,b]=[pts[i],pts[i+1]],q=Math.atan2(b[1]-a[1],b[0]-a[0])+1.571,X=Math.cos(q),Y=Math.sin(q),u=ws[i],v=ws[i+1];F(`M${a[0]+X*u} ${a[1]+Y*u} L${b[0]+X*v} ${b[1]+Y*v} L${b[0]-X*v} ${b[1]-Y*v} L${a[0]-X*u} ${a[1]-Y*u} Z`,c);C(...a,u,c);C(...b,v,c)}};
const HS='M-46 66 L-44 10 C-56 -40 -34 -68 4 -66 C34 -64 44 -46 43 -28 L47 -10 L60 9 L47 15 L50 24 L45 29 L48 36 L44 44 L47 70 L24 50 L14 70 Z',HD='M-58 66 C-84 -6 -72 -80 -6 -98 C40 -92 62 -52 62 -20 L60 4 L72 20 L58 27 L60 50 L46 62 L20 76 Z';
// bodies in profile, facing right; hip at 0,0; about 560 tall
const bodyD=c=>{F('M30 -236 C-120 -290 -220 -190 -300 -250 C-360 -290 -410 -250 -470 -280 C-430 -200 -440 -150 -500 -90 C-400 -110 -380 -40 -400 40 C-330 -20 -270 20 -250 90 C-200 20 -120 40 -60 30 Z',c);limb([[-14,0],[-96,112],[-216,214]],[44,34,20],c);F('M-226 190 L-262 222 L-176 250 L-170 226 Z',c);limb([[16,0],[138,62],[140,222]],[46,36,22],c);F('M118 206 H164 L210 236 V246 H118 Z',c);F('M-52 -40 L62 -40 L104 70 L40 50 L0 96 L-40 44 L-100 70 Z',c);F('M-14 -244 C40 -262 90 -240 100 -190 C100 -130 74 -80 62 -20 H-52 C-60 -100 -50 -180 -14 -244 Z',c);limb([[34,-204],[-66,-130],[-24,-52]],[34,25,18],c);C(-20,-46,24,c);limb([[64,-204],[178,-214],[292,-236]],[36,26,17],c);for(const[a,b]of[[-40,-44],[-14,-54],[10,-46],[28,-26]])limb([[300,-238],[330+Math.abs(b)*.1,-238+a*.9]],[12,5],c);T(64,-318,1,()=>F(HD,c))};
const bodyS=c=>{F('M-10 -240 C-120 -250 -170 -170 -260 -190 C-330 -200 -360 -260 -430 -250 C-380 -180 -420 -120 -380 -40 C-340 20 -360 90 -420 150 C-320 130 -290 190 -280 250 C-220 150 -130 120 -40 40 Z',c);limb([[-10,0],[-60,120],[-170,190]],[40,31,17],c);F('M-166 174 L-230 236 L-216 246 L-150 206 Z',c);limb([[16,0],[120,40],[60,170]],[42,33,18],c);F('M44 156 L78 168 L50 250 L34 246 Z',c);F('M-46 -50 H58 L84 60 L20 40 L-10 90 L-60 50 Z',c);F('M-20 -236 C34 -254 76 -236 86 -190 C88 -130 66 -80 58 -20 H-46 C-52 -100 -48 -180 -20 -236 Z',c);limb([[56,-200],[160,-170],[262,-214]],[30,23,15],c);limb([[40,-204],[120,-250],[226,-286]],[28,21,14],c);for(const[x,y]of[[270,-218],[234,-292]])for(const a of[-.9,-.45,.05,.6])limb([[x,y],[x+Math.cos(a)*40,y+Math.sin(a)*40]],[10,4],c);F('M-30 -226 C-80 -270 -90 -330 -76 -388 C-40 -350 -10 -320 50 -262 L70 -230 Z',c);T(50,-314,.92,()=>F(HS,c))};
// draw a figure on its own sheet, fill, lit edge, fog at the feet
const fig=(x,y,s,fx,fn,o={})=>{const a=mk(),b=mk(),G0=g,M=d=>{g=d.getContext('2d');T(x,y,s,()=>fn(o.dark||'#050812'),o.r||0,fx)};M(a);if(o.in){const q=a.getContext('2d');g=q;q.globalCompositeOperation='source-atop';o.in();q.globalCompositeOperation='source-over'}M(b);const q=b.getContext('2d');q.globalCompositeOperation='source-in';q.fillStyle=o.rim||'#9fe';q.fillRect(0,0,W,H);q.globalCompositeOperation='destination-out';q.drawImage(a,o.dx||-5,o.dy||4);g=G0;g.drawImage(a,0,0);g.globalAlpha=o.ra??1;g.drawImage(b,0,0);g.globalAlpha=1};
const ridge=(y,a,sd,c)=>{let d=`M-10 ${H}`;for(let x=-10;x<=1100;x+=18)d+=` L${x} ${y-a*(.5*Math.sin(x*.006+sd)+.3*Math.sin(x*.017+sd*2)+.16*Math.abs(Math.sin(x*.05+sd*3))+rnd(x+sd)*.05)}`;F(d+` L1100 ${H} Z`,c)};
const fog=(y,c,a,n=7)=>{g.save();g.filter='blur(40px)';for(let i=0;i<n;i++){g.globalAlpha=a*(.5+rnd(i)*.5);g.beginPath();g.ellipse(rnd(i+y)*W,y+rnd(i+4)*90,360,46+rnd(i)*40,0,0,7);g.fillStyle=c;g.fill()}g.restore()};
const mote=(c,n,sd=0,y0=300,y1=1900)=>{for(let i=0;i<n;i++){const x=rnd(i+sd)*W,y=mix(y0,y1,rnd(i+sd+50)),r=1.5+rnd(i+9)*4;G(x,y,r*7,c,.7);C(x,y,r*.7,'#fffbe8')}};
const ring=(x,y,r,c,sq=1)=>{g.save();g.translate(x,y);g.scale(sq,1);G(0,0,r*1.7,c,.5);for(const[R,w]of[[1,6],[.92,2],[.66,3],[.3,3]]){g.beginPath();g.arc(0,0,r*R,0,7);g.strokeStyle=`rgba(${c},.95)`;g.lineWidth=w;g.stroke()}for(const o of[0,.785]){g.beginPath();for(let i=0;i<5;i++)g.lineTo(Math.cos(o+i*1.571)*r*.92,Math.sin(o+i*1.571)*r*.92);g.strokeStyle='rgba(255,245,210,.95)';g.lineWidth=3;g.stroke()}for(let i=0;i<32;i++){const a=i*.196;S(`M${Math.cos(a)*r*.93} ${Math.sin(a)*r*.93} L${Math.cos(a)*r} ${Math.sin(a)*r}`,3,`rgba(${c},1)`)}g.restore()};
const beam=(x0,y0,x1,y1,w,c)=>{for(const[z,a,q]of[[4,.12,c],[2.4,.3,c],[1.2,.9,c],[.5,1,'255,255,255']]){g.beginPath();for(let i=0;i<=24;i++){const u=i/24;g.lineTo(mix(x0,x1,u),mix(y0,y1,u)+Math.sin(u*19)*w*.22*Math.sin(u*3.14))}g.strokeStyle=`rgba(${q},${a})`;g.lineWidth=w*z;g.lineCap='round';g.stroke()}};
// ================= 1 silhouettes against the light
const s1=[()=>{g.fillStyle=lg(0,0,0,H,['#03110f','#0a3a34','#1f8a6a','#052420']);g.fillRect(0,0,W,H);G(900,620,900,'70,230,170',.6);fog(700,'#8affd0',.16);fog(1100,'#4ad8a0',.16);
 const hood='M560 300 C380 310 250 480 236 720 C226 900 262 1060 330 1180 C240 1240 90 1300 -20 1420 V1930 H1100 V1420 C1000 1300 890 1240 800 1180 C880 1050 900 900 884 720 C860 480 740 310 560 300 Z';F(hood,'#030908');cl(hood,()=>{g.save();g.filter='blur(5px)';S('M600 306 C750 330 858 490 880 720 C894 900 876 1050 800 1176',26,'#9affd8');S('M810 1184 C900 1244 1010 1304 1100 1424',22,'#4ac89a');g.restore();S('M620 380 C740 430 800 560 812 720 C820 880 800 1000 740 1110',10,'rgba(60,160,120,.5)');S('M330 1180 C420 1290 720 1290 800 1180',8,'rgba(60,160,120,.35)')});
 // only the lit planes of the mask
 const L=(d,a)=>F(d,lg(790,500,430,900,['#eafff6',[.3,'#8ad8bc'],[.75,'#1f5a4a'],'#08201a']));
 L('M560 470 C680 476 752 560 766 680 L690 672 L600 712 L566 700 C556 620 552 540 560 470 Z');L('M576 724 L604 720 L622 866 L574 900 L566 880 Z');L('M640 800 L770 720 C776 800 764 880 736 950 L668 930 L632 872 Z');L('M574 940 L690 944 L728 964 C700 1040 640 1096 566 1112 L566 1050 L650 1040 L662 1000 L566 996 Z');
 F('M360 680 C372 560 440 480 540 470 C520 560 520 640 530 700 L470 690 L372 690 Z','rgba(30,100,80,.35)');for(let i=0;i<5;i++)F(`M${580+i*16} 1000 h8 v36 h-8 Z`,'#041210');for(const[x,y]of[[724,620],[744,800],[700,930]]){C(x,y,9,'#04100d');C(x+2,y-2,5,'#eafff6')}
 for(const q of[0,1]){const d=q?'M610 760 L730 706 L734 738 L690 770 L630 778 Z':'M500 770 L390 716 L392 744 L430 774 L484 782 Z';F(d,'#02100c');const e=q?'M632 764 L722 724 L716 744 L684 764 Z':'M486 772 L400 732 L408 752 L440 770 Z';F(e,'#eafff0');G(q?680:442,750,170,'70,255,150',1);F(e,'#d8ffe8')}mote('120,255,190',26)},
()=>{g.fillStyle=lg(0,0,0,H,['#0a0820','#3a1450',[.45,'#a82a50'],[.68,'#ff7a3a'],'#ffd08a']);g.fillRect(0,0,W,H);for(let i=0;i<120;i++)C(rnd(i)*W,rnd(i+7)**1.5*800,rnd(i+3)*2.4,`rgba(255,255,255,${rnd(i+5)})`);G(540,820,900,'255,170,90',.7);C(540,820,360,lg(0,460,0,1180,['#fff6d8','#ffd890','#ff9a5a']));g.globalAlpha=.16;for(const[x,y,r]of[[440,700,70],[650,780,90],[500,960,60],[620,600,36]])C(x,y,r,'#c8502a');g.globalAlpha=1;
 ridge(1120,120,1,'#8a2450');fog(1130,'#ffb080',.4);ridge(1270,140,3.3,'#4a1440');fog(1290,'#ff8a6a',.34);F('M-10 1450 C160 1420 220 1380 330 1372 L700 1366 C760 1372 800 1420 900 1520 C980 1600 1020 1700 1100 1760 V1930 H-10 Z','#0a0414');
 const D=c=>{F('M-62 -880 C-74 -960 -30 -1004 6 -1010 C44 -1000 72 -950 64 -880 C60 -850 52 -836 64 -822 C116 -812 152 -798 170 -760 C196 -690 210 -640 204 -560 C300 -500 330 -560 440 -520 C520 -490 560 -540 640 -510 C570 -440 600 -380 530 -320 C460 -270 480 -190 400 -130 C350 -100 320 -60 300 20 C260 -40 230 -60 176 -60 L170 0 L196 24 H92 L80 -250 L30 -300 L-26 -250 L-30 24 H-136 L-112 0 C-130 -120 -140 -300 -150 -420 L-216 -560 C-214 -660 -196 -720 -170 -762 C-150 -798 -110 -812 -62 -822 C-50 -836 -60 -850 -62 -880 Z',c);F('M-216 -570 L-176 -440 L-96 -470 L-110 -540 Z',c)};
 fig(500,1380,.66,1,D,{dark:'#07030f',rim:'#ffe0a0',dx:-5,dy:3});for(const q of[-1,1])F(`M${503+q*8} 776 l${q*20} -7 l${q*-2} 8 l${q*-14} 5 Z`,'#8affb0');G(503,776,70,'90,255,150',.9);fog(1420,'#ff9a6a',.3);ridge(1730,90,5,'#04020a');
 const A=c=>{bodyS(c)};fig(215,1610,.42,1,A,{dark:'#07030f',rim:'#ffcf8a',dx:-4,dy:3});ring(345,1512,70,'255,150,50',.55);mote('255,200,120',34,3)},
()=>{g.fillStyle=lg(0,0,0,H,['#030818','#0c2a5a',[.5,'#2a6aa0'],[.74,'#5ab0c0'],'#0a2440']);g.fillRect(0,0,W,H);G(540,820,800,'190,240,255',.55);ridge(1180,160,2,'#143c66');fog(1200,'#9ae0ff',.3);for(const[x,h,w]of[[120,760,90],[930,640,80],[760,420,50],[300,380,46]]){F(`M${x-w} 1500 V${1500-h} l${w*.4} -60 l${w*.3} 40 l${w*.5} -90 l${w*.4} 70 l${w*.4} -30 V1500 Z`,'#0a2240')}fog(1380,'#8ad8ff',.3);
 for(let i=0;i<40;i++){const A=rnd(i)*6.28,R=300+rnd(i+3)*560;T(540+Math.cos(A)*R,840+Math.sin(A)*R,.5+rnd(i+6)*1.6,()=>F('M-16 4 L-2 -18 L16 -4 L8 14 Z','#071628'),i)}
 F('M-10 1440 L200 1400 L420 1430 L500 1500 L640 1490 L1100 1560 V1930 H-10 Z','#030814');fig(250,1170,1.02,1,bodyD,{dark:'#030814',rim:'#9affc8',dx:-6,dy:4});fig(880,980,.9,-1,bodyS,{dark:'#030814',rim:'#ffc88a',dx:6,dy:4});
 beam(590,925,540,870,28,'90,255,150');beam(560,925,640,800,26,'90,255,150');beam(640,800,700,745,24,'255,150,60');ring(676,770,130,'255,150,50',.5);G(590,850,420,'255,255,230',1);for(let i=0;i<46;i++){const A=rnd(i)*6.28,r=60+rnd(i+2)*300;S(`M${590+Math.cos(A)*r} ${850+Math.sin(A)*r} L${590+Math.cos(A)*r*1.25} ${850+Math.sin(A)*r*1.25}`,2+rnd(i)*4,i%2?'#d8ffe8':'#ffe0b0')}
 F('M330 838 l22 -5 l-4 10 l-16 3 Z','#a8ffc8');G(340,842,60,'90,255,150',1);C(792,870,9,'#a8ffb0');G(792,870,60,'120,255,150',1);mote('180,240,255',30,8)}];
// ================= 2 shadow-puppet theatre: pierced, dyed leather behind a lit cloth
const cloth=(c=['#fff6d0','#ffdc8a','#e89a3a','#5a2410'])=>{g.fillStyle=rg(540,860,1180,c);g.fillRect(0,0,W,H);g.globalAlpha=.05;for(let y=0;y<H;y+=7)F(`M0 ${y} H1080 v2 H0 Z`,'#7a3a10');for(let x=0;x<W;x+=7)F(`M${x} 0 V1920 h2 V0 Z`,'#7a3a10');g.globalAlpha=1};
const pier=(d,c,o={})=>{const p=P(d);g.save();g.shadowColor='rgba(60,20,0,.45)';g.shadowBlur=14;g.fillStyle=c;g.fill(p);g.restore();g.save();g.clip(p);g.strokeStyle='rgba(255,240,200,.9)';g.lineWidth=(o.w||5);g.setLineDash([.1,(o.w||5)*2.1]);g.lineCap='round';g.save();for(const k of o.k||[22]){g.lineWidth=2*k+(o.w||5);g.save();g.globalCompositeOperation='source-over';g.restore()}g.restore();if(o.in)o.in();g.restore();g.strokeStyle='#2a0c04';g.lineWidth=o.l||7;g.lineJoin='round';g.stroke(p)};
const dots=(d,w=7,gap=2.2,c='#fff3cc')=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.setLineDash([.1,w*gap]);g.stroke(P(d));g.setLineDash([])};
const kan=(x,y,s,r,c='#fff3cc')=>T(x,y,s,()=>{F('M0 0 C26 -10 34 -40 14 -66 C10 -46 -6 -40 -16 -26 C-22 -12 -14 2 0 0 Z',c);F('M10 4 C34 6 50 -14 46 -34 C36 -22 22 -16 10 4 Z',c)},r);
const rod=(x0,y0,x1,y1)=>{S(`M${x0} ${y0} L${x1} ${y1}`,12,'rgba(50,18,4,.75)')};
const hdD=(o={})=>{pier('M-120 190 C-210 60 -196 -150 -20 -214 C10 -260 60 -250 84 -220 C60 -214 52 -200 58 -186 C130 -150 150 -60 146 0 L140 60 L150 150 L60 200 Z','#1f7a3a',{in:()=>{dots('M-96 170 C-170 50 -156 -120 -14 -178 C60 -190 110 -110 116 -30');for(let i=0;i<5;i++)kan(-110+i*16,110-i*62,.72,-.9+i*.34)}});
 pier('M6 -116 C60 -128 104 -90 112 -36 L150 30 L122 42 L130 64 L118 76 L124 92 L112 134 L40 160 C0 120 -22 40 -16 -40 C-12 -80 -6 -104 6 -116 Z','#8a9ab0',{in:()=>{dots('M14 -90 C50 -100 82 -70 92 -28',5);dots('M6 120 L40 138 L96 118',5);for(let i=0;i<4;i++)F(`M${78+i*12} 66 h6 v28 h-6 Z`,'#fff3cc')}});F('M34 -36 L112 -56 L118 -40 L70 -14 Z','#2a0c04');F('M52 -26 C66 -42 92 -42 104 -32 C92 -14 66 -12 52 -26 Z','#fff8e0');C(84,-28,9,'#c01a10');for(const[x,y]of[[30,-84],[10,20],[22,92]])C(x,y,7,'#fff3cc')};
const hdS=(o={})=>{pier('M-96 -20 C-130 -120 -70 -196 20 -190 C90 -186 126 -150 120 -100 C96 -130 60 -120 40 -96 L-20 -30 L-30 40 L-80 60 Z','#20120c',{in:()=>{dots('M-76 -30 C-96 -110 -50 -164 20 -162 C60 -160 90 -144 100 -124',5);S('M-60 40 C-70 -10 -50 -50 -10 -70',16,'#f4ead8')}});
 pier('M40 -98 C74 -124 104 -112 108 -84 L114 -36 L150 22 L120 36 L126 52 L112 62 L122 78 L110 96 L116 168 L70 120 L30 170 L-50 170 C-40 110 -44 60 -30 30 C-36 0 -20 -50 40 -98 Z','#d88a4a',{in:()=>{F('M104 46 C80 36 60 50 44 46 C62 66 90 62 122 56 Z','#2a0c04');F('M78 92 L124 90 L120 172 L82 122 Z','#2a0c04');dots('M-30 150 C-20 100 -24 60 -6 30',5)}});F('M40 -52 C60 -74 92 -76 112 -66 L110 -54 C90 -62 64 -58 44 -42 Z','#2a0c04');F('M48 -22 C62 -40 90 -42 108 -30 C96 -10 66 -8 48 -22 Z','#fff8e0');C(86,-26,9,'#123a8a');C(-26,20,13,'#fff3cc')};
const puD=(arm=-.1,o={})=>{rod(0,40,-30,760);pier('M-40 -330 C-170 -310 -260 -120 -280 90 C-290 220 -330 330 -380 430 C-290 400 -270 470 -250 480 C-210 430 -170 470 -150 490 C-110 440 -70 460 -40 480 L60 0 Z','#14602c',{in:()=>{dots('M-60 -296 C-150 -270 -220 -90 -240 100 C-250 220 -280 320 -320 390',8);for(let i=0;i<5;i++)kan(-190-i*16,-60+i*100,1.15,-.5)}});
 pier('M40 180 L140 300 L110 460 L210 470 V500 H60 L70 310 L-10 210 Z','#7a8aa0',{in:()=>dots('M50 220 L112 306 L88 450')});pier('M-60 180 L-90 320 L-150 460 L-60 480 V504 H-200 L-140 300 L-110 180 Z','#7a8aa0',{in:()=>dots('M-90 200 L-114 320 L-166 470')});
 pier('M-90 -290 C-20 -330 70 -310 90 -250 L80 -30 L170 250 C60 290 -80 290 -170 240 L-90 -30 Z','#2a9a4a',{in:()=>{dots('M-64 -250 L-60 -40 L-130 220');dots('M62 -250 L54 -40 L132 226');for(let i=0;i<4;i++)kan(-84+i*56,200,1,.05);for(let i=0;i<3;i++)kan(0,-90-i*64,.9,.1)}});pier('M-104 -40 H96 V16 H-104 Z','#f0b02a',{in:()=>dots('M-90 -12 H90',9)});
 T(0,-400,.74,()=>hdD());pier('M-120 -296 C-60 -350 70 -350 110 -290 C70 -240 -70 -240 -120 -296 Z','#1f7a3a',{in:()=>dots('M-90 -296 C-50 -320 60 -320 84 -290')});for(const x of[-74,74])C(x,-292,20,'#f0b02a');
 T(66,-260,1,()=>{pier('M-20 -26 C40 -40 110 -30 150 -14 V14 C110 30 40 36 -20 26 Z','#8a9ab0',{in:()=>dots('M0 0 H140')});T(148,0,1,()=>{pier('M-16 -22 L150 -14 C190 -40 210 -50 220 -40 L196 -18 L246 -16 L198 2 L240 18 L190 18 C200 36 190 40 176 28 L150 16 L-16 20 Z','#a8b4c8',{in:()=>dots('M0 0 H140')});rod(170,10,210,620)},o.fore??-.35);C(148,0,11,'#f0b02a')},arm)};
const puS=(arm=-.2,o={})=>{rod(0,40,-20,760);pier('M-30 -300 C-150 -280 -230 -120 -270 60 C-290 180 -350 250 -420 300 C-330 300 -320 370 -330 420 C-270 360 -220 400 -200 440 C-160 380 -100 400 -60 420 L50 0 Z','#b81a1a',{in:()=>{dots('M-50 -268 C-130 -240 -190 -100 -226 70 C-244 180 -290 240 -350 280',8,2.2,'#ffe08a');for(let i=0;i<4;i++)kan(-170-i*18,-50+i*96,1.1,-.6,'#ffe08a')}});
 pier('M30 160 L150 250 L90 400 L170 430 L160 460 L40 440 L80 270 L-20 200 Z','#24407a',{in:()=>dots('M40 190 L118 258 L66 410')});pier('M-50 160 L-100 290 L-200 380 L-150 430 L-170 450 L-260 390 L-150 260 L-100 160 Z','#24407a',{in:()=>dots('M-74 190 L-124 280 L-210 380')});
 pier('M-76 -270 C-10 -300 60 -290 78 -230 L66 -30 L140 200 C40 240 -70 230 -150 200 L-76 -30 Z','#2a62b8',{in:()=>{dots('M-52 -230 L-48 -40 L-112 180');dots('M50 -230 L42 -40 L106 180');for(let i=0;i<4;i++)kan(-70+i*46,166,.9,.05)}});pier('M-90 -40 H82 V12 H-90 Z','#f0b02a',{in:()=>dots('M-76 -14 H76',8)});
 pier('M-110 -250 C-170 -330 -170 -430 -130 -500 C-90 -420 -30 -380 20 -330 L80 -250 C20 -220 -60 -220 -110 -250 Z','#d8282a',{in:()=>dots('M-90 -264 C-136 -330 -140 -400 -122 -450 C-80 -390 -20 -350 50 -264',7,2.2,'#ffe08a')});T(6,-372,.72,()=>hdS());C(0,-190,26,'#f0b02a');C(0,-190,13,'#3ae07a');
 T(56,-230,1,()=>{pier('M-18 -24 C40 -36 90 -28 130 -12 V12 C90 28 40 32 -18 24 Z','#2a62b8',{in:()=>dots('M0 0 H120')});T(128,0,1,()=>{pier('M-14 -18 L110 -12 L150 -46 L160 -36 L136 -8 L196 -22 L198 -10 L144 6 L186 20 L180 30 L130 16 L-14 18 Z','#f0b02a',{in:()=>dots('M0 0 H104')});rod(140,10,170,620)},o.fore??-.5);C(128,0,10,'#fff3cc')},arm)};
const vig=(a,c='40,10,0')=>{g.fillStyle=rg(540,880,1250,[`rgba(${c},0)`,[.5,`rgba(${c},0)`],`rgba(${c},${a})`]);g.fillRect(0,0,W,H)};
const stage=()=>{F('M0 1560 C300 1520 700 1600 1080 1550 V1920 H0 Z','#3a1606');dots('M0 1590 C300 1550 700 1630 1080 1580',10,2.4,'#ffcf7a');for(let i=0;i<9;i++)kan(60+i*124,1700,1.5,.1,'#a8541a')};
const castP=(x,y,s)=>T(x,y,s,()=>pier('M-240 0 V-260 L-200 -340 L-160 -260 V-210 H-80 V-420 L0 -600 L80 -420 V-210 H160 V-260 L200 -340 L240 -260 V0 Z','#8a3a1a',{in:()=>{dots('M-216 -10 V-250 M-176 -250 V-190 H-60 V-410 L0 -540 L60 -410 V-190 H176 V-250 M216 -250 V-10',7);for(const[a,b]of[[0,-330],[0,-250],[-200,-180],[200,-180],[-60,-110],[60,-110]])F(`M${a-14} ${b} q14 -34 28 0 v52 h-28 Z`,'#fff3cc')}}));
const s2=[()=>{cloth();T(470,960,2.5,()=>hdD());vig(.9)},
()=>{cloth();castP(820,1560,1.3);stage();T(430,1130,1,()=>puD(-.05,{fore:-.9}));vig(.85)},
()=>{cloth(['#fffbe0','#ffcf6a','#e0642a','#4a0c0c']);for(let i=0;i<16;i++){const A=i*.3927;F(`M560 880 L${560+Math.cos(A)*1500} ${880+Math.sin(A)*1500} L${560+Math.cos(A+.16)*1500} ${880+Math.sin(A+.16)*1500} Z`,'rgba(190,50,20,.2)')}stage();T(215,1180,.86,()=>puD(-.42,{fore:-.1}));T(865,1120,.84,()=>puS(-.4,{fore:-.05}),0,-1);
 pier('M560 690 L600 800 L700 740 L660 850 L780 860 L670 910 L740 1010 L620 960 L600 1080 L540 970 L450 1040 L480 930 L370 920 L470 860 L400 760 L520 800 Z','#ffe04a',{in:()=>{dots('M560 760 L590 840 L650 800 L630 870 L700 880 L630 900 L670 960 L600 930 L590 1010 L545 930 L490 980 L510 910 L440 905 L515 865 L470 800 L535 830 Z',8,2.2,'#d83a1a')}});vig(.8)}];
// ================= 3 old video game
const PXW=180,PXH=320,PAL=['#0a0814','#1a1430','#2c2450','#4a3a7a','#7a5ab0','#b48ae0','#0c2a1c','#14502e','#1f8a44','#3ac85a','#a0f08a','#3a4260','#6a7898','#a4b4cc','#e8f0fa','#ffffff','#4a1018','#8a1a28','#d8323a','#ff7a5a','#7a3a14','#b86a2a','#f0a83a','#ffe06a','#5a2a24','#a85a3a','#e09a6a','#ffd0a0','#10286a','#1f58c0','#3aa0f0','#9ae4ff'].map(h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)));
const BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
const px=fn=>{const a=mk(PXW,PXH),q=a.getContext('2d'),G0=g;g=q;fn();g=G0;const im=q.getImageData(0,0,PXW,PXH),d=im.data;for(let y=0;y<PXH;y++)for(let x=0;x<PXW;x++){const i=(y*PXW+x)*4,b=(BAY[(y%4)*4+x%4]/16-.47)*26;let m=1e9,k=0;PAL.forEach((c,j)=>{const e=(d[i]+b-c[0])**2*.9+(d[i+1]+b-c[1])**2*1.3+(d[i+2]+b-c[2])**2*.8;if(e<m){m=e;k=j}});d[i]=PAL[k][0];d[i+1]=PAL[k][1];d[i+2]=PAL[k][2];d[i+3]=255}q.putImageData(im,0,0);g.imageSmoothingEnabled=false;g.drawImage(a,0,0,W,H);g.imageSmoothingEnabled=true};
const B=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)};
// sprite from rows of letters
const KEY={k:'#0a0814',g:'#1f8a44',G:'#3ac85a',d:'#14502e',D:'#0c2a1c',s:'#a4b4cc',S:'#e8f0fa',m:'#6a7898',M:'#3a4260',y:'#f0a83a',Y:'#ffe06a',o:'#b86a2a',e:'#a0f08a',r:'#d8323a',R:'#8a1a28',q:'#4a1018',b:'#1f58c0',B:'#10286a',c:'#3aa0f0',f:'#ffd0a0',F:'#e09a6a',h:'#1a1430',H:'#4a3a7a',w:'#ffffff',n:'#5a2a24'};
const spr=(rows,x,y,z=1,fx=1)=>{const w=Math.max(...rows.map(r=>r.length));rows.forEach((r,j)=>[...r].forEach((c,i)=>{if(KEY[c]){const X=fx>0?i:w-1-i;B(x+X*z,y+j*z,z,z,KEY[c])}}))};
const SPD=`...........kkkkk..........
.........kkGGGGgkk........
........kGGGGgggddk.......
.......kGGgkkkkkkddk......
.......kGgkSSSssmkdk......
......kGggkSSsssmkddk.....
......kGgkSkkssskkkdk.....
......kGgkSkeksekekdk.....
......kGgkSSssssmmkdk.....
......kGgkSSSsmsmmkdk.....
......kgggkSsksksmkddk....
.......kggkSsksksmkdk.....
.......kgdkkSsssmkkdk.....
.....kkkgddkkkkkkddkkk....
....kGGyYykggggggkyYykk...
...kGGgyyykgggggdkyyydgk..
..kSSskkGGggggggddkkgksmk.
..kSsskkgGgggggdddkkkssmk.
..kSsmkkgGggggggddkdksmmk.
..kkkkkdgGgggggdddkddkkkk.
..kSsskdgGgggggdddkddkSsmk
..kSsmkdkyyyYYYyyokddkSsmk
..kSsmkdkyoyYkYyoykddkssmk
...kkkkdkgGgggggddkddkkkk.
..kSSskdkgGggdggddkdkSSsk.
..kSsmkdgGgggdgggddkdkssmk
...kkkdkgGggdkggdddkddkkk.
....kddkgGggdkggdddkdddk..
....kddkgggddkgggddkdddk..
...kdddkkkkkk.kkkkkkkdddk.
...kdddkSSsmk.kSssmkddddk.
...kddkkSssmk.kSssmkkdddk.
..kdddkkSssmk.kSssmkkddddk
..kddddkssmmk.kssmmkdddddk
..kdddkkSSsmkkkSSsmmkddddk
..kkkkkkkkkkkkkkkkkkkkkkkk`.split('\n');
const SPS=`..........kkkkkk..........
........kkhhHHhhkk........
.......khHHHhhhhhhk.......
.......khHhhhhhhhhk.......
......kwhhffffffhhwk......
......kwhfffffffFhwk......
......kwfkkkfkkkFFwk......
......kffwcfffwcFFFk......
.......kfffffFfFFFk.......
..kk...kffkkkkkFFFk...kk..
..krk..kfffffFFFFFk..krk..
..krrk..kfffkkFFFk..krRk..
..krrrk.kkffkkFFkk.krrRk..
...krrrkkbkkkkkkbkkrrRk...
...krrrrkbbbbbbbBkrrRRk...
....krrrrkbbYYbBkrrRRk....
..kkbkrrrkbYeeYBkrrRkBkk..
.kbbbbkkrkbYeeYBkrkkbbBBk.
.kbbbBkrrkbbYYbBkrRkkbBBk.
.kbbBkkrrkbbbbBBkrRkkbBBk.
.kyyokkrrkbbbbBBkrRkkyyok.
.kyyokkrkyyyYYyyokRkkyyok.
.kyyokrrkyooyyooykRRkyyok.
.kkffkrrkbbbbbBBBkRRkffkk.
..kfkkrrkbbbkbBBBkRRkkfk..
...kkrrkbbbbkbbBBBkRRkk...
...krrrkbbbBkbbBBBkRRRk...
...krrrkbbbBkkbbBBkRRRk...
..krrrrkbbBk..kbBBkRRRRk..
..krrrrkbbBk..kbBBkRRRRk..
..krrrkkbbBk..kbBBkkRRRk..
..krrrkknnnk..knnnkkRRRk..
.krrrrkknnqk..knnqkkRRRRk.
.krrrrkkkkkk..kkkkkkRRRRk.
..kkkk..............kkkk..`.split('\n');
const pstar=(n,y)=>{for(let i=0;i<n;i++)B(rnd(i)*PXW,rnd(i+5)*y,1,1,i%3?'#b48ae0':'#ffffff')};
const ptx=(s,x,y,z,c,al='center')=>{g.font=`800 ${z}px K`;g.textAlign=al;g.fillStyle='#0a0814';for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1],[1,1]])g.fillText(s,x+a,y+b);g.fillStyle=c;g.fillText(s,x,y)};
const pcast=(x,y,c,l)=>{for(const[a,w,h]of[[-34,14,50],[-20,40,34],[-6,14,78],[20,14,56]]){B(x+a,y-h,w,h,c);if(w<20){for(let i=0;i<3;i++)B(x+a+i*5,y-h-4,3,4,c);B(x+a+5,y-h+10,3,5,l);B(x+a+5,y-h+24,3,5,l)}}};
const s3=[()=>px(()=>{g.fillStyle=lg(0,0,0,PXH,['#1a1430','#4a3a7a','#8a1a28','#ff7a5a']);g.fillRect(0,0,PXW,PXH);pstar(50,120);C(90,120,62,'#ffe06a');pcast(34,262,'#2c2450','#ffe06a');B(0,258,PXW,70,'#1a1430');spr(SPD.slice(0,29),12,72,6);B(8,226,164,70,'#0a0814');B(10,228,160,66,'#e8f0fa');B(12,230,156,62,'#10286a');ptx('ดูม',20,246,14,'#ffe06a','left');ptx('ข้าคือพระเจ้า',20,264,15,'#ffffff','left');ptx('ของโลกใบนี้!',20,282,15,'#ffffff','left');B(156,282,5,5,'#ffe06a')}),
()=>px(()=>{g.fillStyle=lg(0,0,0,240,['#10286a','#1f58c0','#3aa0f0','#9ae4ff']);g.fillRect(0,0,PXW,PXH);for(const[x,y,w]of[[20,50,40],[110,36,52],[70,82,34],[150,100,30]]){B(x,y,w,6,'#ffffff');B(x+6,y-5,w-16,5,'#ffffff');B(x+2,y+6,w-6,3,'#9ae4ff')}for(let i=0;i<5;i++)F(`M${-20+i*48} 236 L${10+i*48} ${150+rnd(i)*40} L${44+i*48} 236 Z`,i%2?'#4a3a7a':'#7a5ab0');pcast(140,236,'#3a4260','#ffe06a');for(let y=0;y<6;y++)for(let x=0;x<12;x++){const c=[['#1f8a44','#3ac85a'],['#b86a2a','#f0a83a'],['#6a7898','#a4b4cc'],['#8a1a28','#d8323a']][((x>>2)+(y>>1))%4];B(x*16-4,236+y*16,16,16,c[0]);B(x*16-4,236+y*16,16,y?1:4,c[1]);B(x*16-4,236+y*16,1,16,'#0a0814');B(x*16+2,245+y*16,4,2,c[1])}spr(SPD,14,128,3);spr(SPS,116,166,2);B(106,136,68,24,'#0a0814');B(107,137,66,22,'#ffffff');g.font='800 15px K';g.textAlign='center';g.fillStyle='#8a1a28';g.fillText('ไม่ยอม!',140,154);for(let i=0;i<4;i++){C(60+i*24,112-(i%2)*6,5,'#b86a2a');C(60+i*24,112-(i%2)*6,4,'#ffe06a');B(59+i*24,109-(i%2)*6,2,5,'#f0a83a')}}),
()=>px(()=>{g.fillStyle=lg(0,0,0,240,['#0a0814','#4a1018','#d8323a','#f0a83a']);g.fillRect(0,0,PXW,PXH);pstar(40,80);for(let i=0;i<6;i++)F(`M${-10+i*36} 240 V${178+rnd(i)*30} l10 -14 l8 10 l20 -18 V240 Z`,'#2c2450');B(0,234,PXW,90,'#2c2450');for(let i=0;i<30;i++)B(rnd(i)*PXW,238+rnd(i+3)*80,8+rnd(i)*16,2,i%2?'#4a3a7a':'#1a1430');
 for(const[x,n,v,q,c]of[[8,'ดูม',.72,1,'#3ac85a'],[96,'สเตรนจ์',.38,0,'#ff7a5a']]){B(x-1,57,78,11,'#0a0814');B(x,58,76,9,'#ffffff');B(x+1,59,74,7,'#4a1018');const w=Math.round(74*v);B(q?x+1:x+75-w,59,w,7,c);B(q?x+1:x+75-w,59,w,2,'#ffe06a');ptx(n,q?x:x+76,54,13,'#ffffff',q?'left':'right')}ptx('ศึก',90,54,12,'#ffe06a');
 g.globalAlpha=.6;B(124,240,44,4,'#0a0814');g.globalAlpha=1;spr(SPD,2,130,3);spr(SPS,112,128,3,-1);for(let i=0;i<60;i++){const u=i/60,y=172+Math.sin(i*.5)*3;B(72+u*34,y-5,2,12,'#3ac85a');B(72+u*34,y-3,2,8,'#a0f08a');B(72+u*34,y-1,2,4,'#ffffff')}for(const[r,c]of[[20,'#d8323a'],[15,'#f0a83a'],[10,'#ffe06a'],[5,'#ffffff']]){let d='';for(let i=0;i<=16;i++){const A=i*.3927,z=r*(i%2?.62:1.15);d+=(i?'L':'M')+(109+Math.cos(A)*z)+' '+(172+Math.sin(A)*z)}F(d+'Z',c)}for(let i=0;i<22;i++)B(109+(rnd(i)-.5)*70,172+(rnd(i+7)-.5)*76,2,2,i%2?'#ffe06a':'#a0f08a');ptx('-999',140,116,20,'#ffe06a');ptx('เปรี้ยง!',60,120,18,'#ffffff')})];
