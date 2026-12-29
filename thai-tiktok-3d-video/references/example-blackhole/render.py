"""render.py test SCALE N t1 t2 ... | render.py all SCALE N [from to]   WebGL ray tracer (sh.glsl, res.glsl, story.js, gl.js) -> frames/"""
import json,sys,base64,time,os
from playwright.sync_api import sync_playwright
P=json.load(open('project.json',encoding='utf-8')); W=json.load(open('vo/words.json',encoding='utf-8')); rd=lambda f:open(f,encoding='utf-8').read()
D=dict(words=W,scenes=[dict(start=s['start'],end=s['end']) for s in P['scenes']])
mode,sc,N=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); NF=round(P['duration']*24)
html='<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}</style><i style="font:800 20px K">ก</i><script>const D=%s,FA=%s,FB=%s;%s;%s</script>'%(base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode(),json.dumps(D,ensure_ascii=False),json.dumps(rd('sh.glsl')),json.dumps(rd('res.glsl')),rd('story.js'),rd('gl.js'))
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome',args=['--use-angle='+os.environ.get('ANGLE','metal' if sys.platform=='darwin' else 'vulkan'),'--enable-gpu','--ignore-gpu-blocklist','--disable-gpu-watchdog'])
    pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(html); pg.evaluate("document.fonts.load('800 40px K')"); k=time.time(); print(pg.evaluate(f'init({sc})'),'compile',round(time.time()-k,1),flush=True)
    go=lambda t,q:base64.b64decode(pg.evaluate(f'frame({t},{N},{q})').split(',')[1])
    if mode=='test':
        for x in sys.argv[4:]: k=time.time(); open(f'test/b_{float(x):05.2f}.jpg','wb').write(go(float(x),.92)); print(x,round(time.time()-k,2),'s',flush=True)
    else:
        a,z=(int(v) for v in sys.argv[4:6]) if len(sys.argv)>4 else (0,NF); t0=time.time(); n=0
        for f in range(a,z):
            fp=f'frames/{f:05d}.png'
            if os.path.exists(fp): continue
            d=go(f/24,.96); open(fp+'.tmp','wb').write(d); os.replace(fp+'.tmp',fp); n+=1
            if n%48==0: print(f,round((time.time()-t0)/n,2),'s/frame',flush=True)
        print('DONE',n,round(time.time()-t0),'s')
    b.close()
