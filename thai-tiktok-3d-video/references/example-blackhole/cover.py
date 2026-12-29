# -*- coding: utf-8 -*-
"""cover.py  renders two cover pictures with the same ray tracer and adds the titles"""
import json,base64,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('render.py',encoding='utf-8').read().replace("sys.argv[1],float(sys.argv[2]),int(sys.argv[3])","'x',1.0,8"); exec(src[:src.index('with sync_playwright')])
js='''const st0=state,ov0=overlay;state=function(t){if(t<200)return st0(t);const o=base();
 if(t<300){o.cp=sph(20,.17,.42);o.cb=cam(o.cp,[0,0,0],-.30);o.sh=[0,-.12];o.fl=2.75;const z=11.4;o.aP=at(.02,-.27,z);o.aM=mm(RZ(.30),mm(RX(-.30),RY(PI+.32)));Object.assign(o,pose(1.1));o.lH=[.68,.10,.18];o.rH=[-.66,.14,.16];o.L1=nrm([.25,.75,-.55]);o.C1=[5,2.5,1];o.C2=[.42,.55,.75];o.L2=nrm([-.3,.4,.9]);o.amb=[.06,.075,.11]}
 else{const p=st0(34.9);Object.assign(o,p);o.sh=[0,-.72];o.fl=2.0;const z=10.4;o.aP=at(0,.205,z);o.aP[1]-=.95;o.aK=.36;o.aCut=3.35;o.aGlow=.8;o.aM=mm(RZ(.02),RY(.38));o.C2=[.7,.85,1.1]}
 return o};overlay=function(g,t){if(t<200)ov0(g,t)};'''
html=html.replace('</script>',js+'</script>')
T=[(200.5,'ถ้าตกลงไปใน','หลุมดำ?',150,268,'ปก 1 ถ้าตกลงไปในหลุมดำ.png'),(300.5,'ร่างจะยืดเป็น','สปาเกตตี!',148,216,'ปก 2 ร่างจะยืดเป็นสปาเกตตี.png')]
font=base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome',args=['--use-angle='+('metal' if sys.platform=='darwin' else 'vulkan'),'--enable-gpu','--ignore-gpu-blocklist','--disable-gpu-watchdog']); pg=b.new_page(viewport=dict(width=1080,height=1920)); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(html); pg.evaluate('init(1)')
    ims=[pg.evaluate(f'frame({t[0]},8,.98)') for t in T]
    for im,(t,a,c,s1,s2,out) in zip(ims,T):
        tx=lambda x,y:f'<text x=540 y=455 font-size={s1} {x}>{a}</text><text x=540 y=705 font-size={s2} {y}>{c}</text>'; o='fill=#0a0508 stroke=#0a0508 stroke-width=44 stroke-linejoin=round'
        pg.set_content(f'''<style>@font-face{{font-family:K;src:url(data:font/ttf;base64,{font})}}*{{margin:0}}body{{width:1080px;height:1920px;position:relative;font:800 100px K;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0) 46%),url({im})}}.p{{position:absolute;left:50%;transform:translateX(-50%);top:1545px;background:#de2742;color:#fff;font-size:66px;line-height:1.3;padding:14px 54px 20px;border-radius:80px;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.5)}}</style><svg width=1080 height=1920 text-anchor=middle style="position:absolute;left:0;top:0"><g style="filter:drop-shadow(0 12px 14px rgba(0,0,0,.6))">{tx(o,o)}</g>{tx("fill=#fff","fill=#ffdd1f")}</svg><div class=p>จะเกิดอะไรขึ้น?</div>''' if t<300 else f'''<style>@font-face{{font-family:K;src:url(data:font/ttf;base64,{font})}}*{{margin:0}}body{{width:1080px;height:1920px;position:relative;font:800 100px K;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0) 46%),url({im})}}.p{{position:absolute;left:50%;transform:translateX(-50%);top:1545px;background:#de2742;color:#fff;font-size:66px;line-height:1.3;padding:14px 54px 20px;border-radius:80px;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.5)}}</style><svg width=1080 height=1920 text-anchor=middle style="position:absolute;left:0;top:0"><g style="filter:drop-shadow(0 12px 14px rgba(0,0,0,.6))">{tx(o,o)}</g>{tx("fill=#fff","fill=#ffdd1f")}</svg><div class=p>ถ้าตกหลุมดำ จะเกิดอะไรขึ้น?</div>''')
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path='cover/'+out)
    b.close()
s=Image.new('RGB',(1500,1000),'#888')
for i,t in enumerate(T): m=Image.open('cover/'+t[5]).convert('RGB'); s.paste(m.resize((562,1000)),(i*572,0)); s.paste(m.crop((0,240,1080,1680)).resize((240,320)),(1200,i*340+10))
s.save('cover/p.png')
