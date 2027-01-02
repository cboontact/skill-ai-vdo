"""render2d.py all | scene N... | FRAME...   2D scenes (scene.js) -> frames/*.png ; needs project.json, vo/"""
import json,sys,base64,asyncio,wave,time,numpy as np
from playwright.async_api import async_playwright
P=json.load(open('project.json',encoding='utf-8')); FPS=P.get('fps',24); NF=round(P['duration']*FPS); W=json.load(open('vo/words.json',encoding='utf-8'))
w=wave.open('vo/raw.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; e=np.array([np.sqrt((a[k*48000//FPS:(k+1)*48000//FPS]**2).mean()+1e-12) for k in range(NF)]); e=np.clip(e/np.percentile(e,92),0,1)**.8
D=dict(fps=FPS,wx=json.load(open('weather.json',encoding='utf-8')),words=W,scenes=[dict(start=s['start'],end=s['end']) for s in P['scenes']],env=[round(x,3) for x in e])
html='<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}body{margin:0;font-family:K}</style><i style="font:800 20px K">ก</i><canvas id=c width=1080 height=1920></canvas><script>const D=%s;%s</script>'%(base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode(),json.dumps(D,ensure_ascii=False),open('scene.js',encoding='utf-8').read())
async def main():
    t=time.time(); test=sys.argv[1] not in('all','scene'); F=[int(x) for x in sys.argv[1:]] if test else list(range(NF)) if sys.argv[1]=='all' else [f for n in sys.argv[2:] for f in range(round(P['scenes'][int(n)-1]['start']*FPS),round(P['scenes'][int(n)-1]['end']*FPS))]; K=min(9,len(F))
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome')
        async def work(k):
            async def op(new=0):
                pg=await (await p.chromium.launch(channel='msedge') if new else b).new_page(); pg.on('pageerror',lambda e:print('JS',e)); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')"); return pg
            pg=await op()
            for f in F[k::K]:
                d=await pg.evaluate(f"(()=>{{g.clearRect(0,0,W,H);draw({f});return cv.toDataURL('{'image/png' if test else 'image/jpeg'}',.96)}})()")
                for r in range(5):  # RETRY: a tiny picture is a black one, the browser lost the canvas; draw it again in a new page
                    if len(d)>(70000 if test else 30000): break
                    await pg.close(); await asyncio.sleep(.5+r); pg=await op(r>0); d=await pg.evaluate(f"(()=>{{g.clearRect(0,0,W,H);draw({f});return cv.toDataURL('{'image/png' if test else 'image/jpeg'}',.96)}})()")
                open(f"{'test/f_' if test else 'frames/'}{f:05d}.png",'wb').write(base64.b64decode(d.split(',')[1]))
        await asyncio.gather(*[work(k) for k in range(K)]); await b.close()
    print(len(F),'frames',round(time.time()-t),'s')
asyncio.run(main())
