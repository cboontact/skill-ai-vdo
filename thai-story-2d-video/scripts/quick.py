"""quick.py OUT.png scene:sec ... : small stills of many moments at once, no subtitles, 6 pages in parallel"""
import sys,io,base64; out=sys.argv[1]; Q=[(int(a.split(':')[0]),float(a.split(':')[1])) for a in sys.argv[2:]]; sys.argv=['x','all']
src=open('render2d.py',encoding='utf-8').read().split('async def main')[0]; exec(src)
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge'); R={}
        async def w(k):
            pg=await b.new_page(); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')")
            for i in range(k,len(Q),6):
                n,s=Q[i]; f=int((P['scenes'][n-1]['start']+s)*FPS)
                d=await pg.evaluate(f"(()=>{{try{{draw({f})}}catch(e){{return 'ERR '+e.message}}return document.querySelector('canvas').toDataURL('image/jpeg',.85)}})()")
                if d[:3]=='ERR': print(n,s,d); continue
                R[i]=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((360,640))
        await asyncio.gather(*[w(k) for k in range(6)]); await b.close()
    c=6; o=Image.new('RGB',(360*c,640*((len(Q)+c-1)//c)))
    for i,m in R.items(): o.paste(m,(i%c*360,i//c*640))
    o.save(out)
asyncio.run(main())
