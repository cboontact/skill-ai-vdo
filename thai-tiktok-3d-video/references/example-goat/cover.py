"""cover.py  two covers from the same renderer"""
import base64,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('render.py',encoding='utf-8').read().replace("sys.argv[1],float(sys.argv[2]),int(sys.argv[3])","'x',1.0,12"); exec(src[:src.index('with sync_playwright')])
js='''const s0=state,o0=overlay,b0=back2d;const M={500:{t:33.5,s:7},600:{t:7.3,s:1}};const key=t=>t>=600?600:500;const sc0=sc;
sc=t=>t>=400?M[key(t)].s:sc0(t);
state=function(t){if(t<400)return s0(t);const k=key(t),m=M[k],o=s0(m.t+(t-k)*.0);const c={x:k==500?-.5:.55,y:k==500?.95:.7,d:8.2,ty:k==500?1.36:1.40,tx:0,r:k==500?0:.03,f:k==500?3.25:3.25};const B=basis(c);o.cp=B.p;o.cb=[...B.r,...B.u,...B.f];o.fl=c.f;
 const G=mm(RY(k==500?-.16:.2),RZ(k==500?.0:-.05));o.gM=inv(G);o.gP=[0,0,0];o.sq=1;o.mo=.8;o.brow=.8;const P=k==500?PS.up:PS.flex;[o.eL,o.hL]=ik(SHL,P.L,[-1,-.5,-.25]);[o.eR,o.hR]=ik(SHR,P.R,[1,-.5,-.25]);o.fL=[-.18,0,0];o.fR=[.18,0,.05];o.hM=inv(mm(RZ(.08),mm(RY(-.08),RX(-.04))));o.hP=[0,1.46,.07];
 const r=word(B,c,540,k==500?640:640,960,.9,mm(RY(.10),mm(RX(.05),RZ(-.03))));o.P1=r[0];o.M1=inv(r[1]);o.m1=[k==500?1:0,r[2],0,0];o.C1=hex(k==500?'#FFC44A':'#D6FF3F');o.tx1=k==500?'2570':'GOAT';return o};
back2d=function(g,t){if(t<400)return b0(g,t);b0(g,M[key(t)].t);if(key(t)==600){wall(g,2,11.2)}};
overlay=function(g,t){if(t<400)return o0(g,t);const k=key(t);g.textAlign='center';g.textBaseline='middle';if(k==500){conf(g,33.95,32.95,540,1250,60,['#FFD24A','#fff','#FF5FB8','#7FF0FF']);F(g,150);g.strokeStyle='#1B1040';g.lineWidth=46;g.strokeText('สวัสดีปีใหม่',540,385);g.fillStyle='#fff';g.fillText('สวัสดีปีใหม่',540,385);g.textAlign='left';pill(g,540,1490,'HAPPY NEW YEAR 2027',74,'#D6FF3F','#140B2E',1,-.02);pill(g,540,1620,'สวัสดีปีแพะทอง',74,'#FF5FB8','#fff',1,.02)}
 else{F(g,120);g.fillStyle='#fff';g.fillText('ปี 2570 ถึงตาคุณ',540,385);g.textAlign='left';stick(g,130,930,70,'#FFF3D6',1,.3);stick(g,960,1010,54,'#D6FF3F',1,-.2);pill(g,540,1490,'เก่งที่สุดตลอดกาล',80,'#0E0E10','#D6FF3F',1,-.02);pill(g,540,1620,'คำอวยพรปีแพะทอง',66,'#fff','#0E0E10',1,.02)}};'''
html=html.replace('</script>',js+'</script>'); N=[(500,'ปก 1 สวัสดีปีใหม่ 2570.png'),(600,'ปก 2 ปีนี้ถึงตาคุณเป็น GOAT.png')]
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=vulkan','--enable-gpu','--ignore-gpu-blocklist','--disable-gpu-watchdog']); pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(html); pg.evaluate("document.fonts.load('800 40px K')"); pg.evaluate('init(1)')
    for t,n in N: open('cover/x.jpg','wb').write(base64.b64decode(pg.evaluate(f'frame({t},12,.98)').split(',')[1])); Image.open('cover/x.jpg').save('cover/'+n)
    b.close()
s=Image.new('RGB',(1300,960),'#888')
for i,(t,n) in enumerate(N): m=Image.open('cover/'+n); s.paste(m.resize((540,960)),(i*545,0)); s.paste(m.crop((0,240,1080,1680)).resize((200,267)),(1095,i*280+5))
s.save('cover/p.png')
