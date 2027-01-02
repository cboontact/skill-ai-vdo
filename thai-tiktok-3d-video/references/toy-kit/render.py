"""render.py test SCALE N t1 t2 ... | render.py all SCALE N [from to] | render.py cover NAME.png SECOND   WebGL ray tracer (sh.glsl, res.glsl, gl.js and kit.js + scene.js, or one story.js) -> frames/"""
import json,sys,base64,time,os
from playwright.sync_api import sync_playwright
P=json.load(open('project.json',encoding='utf-8')); W=json.load(open('vo/words.json',encoding='utf-8')); rd=lambda f:open(f,encoding='utf-8').read()
import wave as _w,numpy as _n
_v=_w.open('vo/raw.wav'); _x=_n.frombuffer(_v.readframes(_v.getnframes()),'<i2')/32768.; _e=_n.array([_n.sqrt((_x[max(0,i-900):i+900]**2).mean()) for i in range(0,len(_x),800)]); _e=_n.clip((_e/_n.percentile(_e[_e>.01],92)-.12)/.8,0,1); _e=_n.convolve(_e,[.25,.5,.25],'same')
D=dict(bpm=P.get('bpm',140),env=[round(float(q),3) for q in _e],words=W,scenes=[dict(start=s['start'],end=s['end']) for s in P['scenes']])
mode=sys.argv[1]; sc,N=(1.,12) if mode=='cover' else (float(sys.argv[2]),int(sys.argv[3])); NF=round(P['duration']*30)
JS=rd('kit.js')+rd('scene.js')+';const WORDS=[...new Set(SHOW.words.map(a=>a.t))];' if os.path.exists('scene.js') else rd('story.js')
html='<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}</style><i style="font:800 20px K">ก</i><script>const D=%s,FA=%s,FB=%s;%s;%s</script>'%(base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode(),json.dumps(D,ensure_ascii=False),json.dumps(rd('sh.glsl')),json.dumps(rd('res.glsl')),JS,rd('gl.js'))
os.makedirs('test',exist_ok=True); os.makedirs('frames',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle='+os.environ.get('ANGLE','vulkan'),'--enable-gpu','--ignore-gpu-blocklist','--disable-gpu-watchdog'])
    pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(html); pg.evaluate("document.fonts.load('800 40px K')"); k=time.time(); print(pg.evaluate(f'init({sc})'),'compile',round(time.time()-k,1),flush=True)
    go=lambda t,q:base64.b64decode(pg.evaluate(f'frame({t},{N},{q})').split(',')[1])
    if mode=='cover': from PIL import Image; import io; pg.evaluate('globalThis.NOCAP=1'); os.makedirs('cover',exist_ok=True); Image.open(io.BytesIO(go(float(sys.argv[3]),.98))).save('cover/'+sys.argv[2])
    elif mode=='test':
        for x in sys.argv[4:]: k=time.time(); open(f'test/b_{float(x):05.2f}.jpg','wb').write(go(float(x),.92)); print(x,round(time.time()-k,2),'s',flush=True)
    else:
        a,z=(int(v) for v in sys.argv[4:6]) if len(sys.argv)>4 else (0,NF); t0=time.time(); n=0
        for f in range(a,z):
            fp=f'frames/{f:05d}.jpg'
            if os.path.exists(fp): continue
            d=go(f/30,.96); open(fp+'.tmp','wb').write(d); os.replace(fp+'.tmp',fp); n+=1
            if n%60==0: print(f,round((time.time()-t0)/n,2),'s/frame',flush=True)
        print('DONE',n,round(time.time()-t0),'s')
    b.close()
