"""bst.py OUT SRC.js[,SRC2] i:t ...  stills of S[i](t) without camera, side by side (big-head look)"""
import sys,base64,asyncio,io,json,glob; from PIL import Image; from playwright.async_api import async_playwright
out,src,*A=sys.argv[1:]; rd=lambda f:open(f,encoding='utf-8').read(); D=dict(words=json.load(open('vo/words.json',encoding='utf-8')),scenes=[dict(start=s['start'],end=s['end']) for s in json.load(open('project.json',encoding='utf-8'))['scenes']],fps=30,env=[],wx={})
html='<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}</style><i style="font:800 20px K">ก</i><canvas id=c width=1080 height=1920></canvas><script>const D=%s;%s</script>'%(base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode(),json.dumps(D),'\n'.join(rd(f) for f in ['base.js','lib.js']+sorted(glob.glob('lib[2-9]*.js'))+src.split(',')))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome')
        async def one(a):
            i,t=a.split(':'); pg=await b.new_page(); pg.on('pageerror',lambda e:print('JS',a,e)); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')")
            u=await pg.evaluate(f"(()=>{{g.setTransform(1,0,0,1,0,0);try{{S[{int(i)-1}]({t})}}catch(e){{txt(String(e),540,900,40,'#f00')}}return cv.toDataURL('image/jpeg',.93)}})()"); await pg.close(); return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])))
        R=await asyncio.gather(*[one(a) for a in A]); await b.close()
    n=len(R); c=min(n,7); w=360; o=Image.new('RGB',(w*c,640*((n+c-1)//c)))
    for i,x in enumerate(R): o.paste(x.resize((w,640)),(i%c*w,i//c*640))
    o.save(f'test/{out}.png')
asyncio.run(main())
