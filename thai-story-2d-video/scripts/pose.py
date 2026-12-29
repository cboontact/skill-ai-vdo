"""pose.py WORK_DIR OUT.png JS   draws JS (canvas calls) once with the libraries of WORK_DIR"""
import sys,base64,asyncio,io; from PIL import Image; from playwright.async_api import async_playwright; import glob,os
d,out,js=sys.argv[1:4]; rd=lambda f:open(f,encoding='utf-8').read(); src='\n'.join(rd(f) for f in [d+'/base.js',d+'/lib.js']+sorted(glob.glob(d+'/lib[2-9]*.js')))
html='<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}</style><i style="font:800 20px K">ก</i><canvas id=c width=1080 height=1920></canvas><script>const D={words:[],scenes:[],env:[],wx:{}};%s;%s;function go(){%s}</script>'%(base64.b64encode(open(d+'/Kanit-ExtraBold.ttf','rb').read()).decode(),src,rd(d+'/motion.js').split('const TINT')[0] if 0 else '',js)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome'); pg=await b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')"); u=await pg.evaluate("(()=>{go();return cv.toDataURL('image/png')})()"); await b.close()
    Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').save(out)
asyncio.run(main())
