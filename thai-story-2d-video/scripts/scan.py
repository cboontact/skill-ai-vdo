"""scan.py [step]: draws every step-th frame without saving and lists each JS error with its scene and second"""
import sys; st=int(sys.argv[1]) if len(sys.argv)>1 else 4; sys.argv=['x','all']
src=open('render2d.py',encoding='utf-8').read().split('async def main')[0]; exec(src)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge')
        async def w(k):
            pg=await b.new_page(); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')")
            return await pg.evaluate(f"(()=>{{const o=[];for(let f={k*st};f<{NF};f+={6*st}){{try{{draw(f)}}catch(e){{o.push([f,e.message])}}}}return o}})()")
        r=sorted(sum(await asyncio.gather(*[w(k) for k in range(6)]),[])); await b.close()
    seen={}
    for f,m in r:
        s=f/FPS; n=[i for i,x in enumerate(P['scenes']) if x['start']<=s][-1]; seen.setdefault((n+1,m),[]).append(round(s-P['scenes'][n]['start'],1))
    print('DRAW ERRORS?','none' if not seen else ''); [print(k,v[0],'-',v[-1]) for k,v in seen.items()]
asyncio.run(main())
