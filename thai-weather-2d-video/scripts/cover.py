"""cover.py OUT.png   cover image from cover.js and weather.json["cover"]; also test/cover_check.png with the 3:4 grid crop at thumbnail size"""
import sys, json, base64, asyncio, io
from PIL import Image
from playwright.async_api import async_playwright
rd = lambda f: open(f, encoding='utf-8').read()
html = '<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}</style><i style="font:800 20px K">ก</i><canvas id=c width=1080 height=1920></canvas><script>const D={words:[],scenes:[],env:[],wx:%s};%s;%s</script>' % (base64.b64encode(open('Kanit-ExtraBold.ttf', 'rb').read()).decode(), rd('weather.json'), rd('scene.js'), rd('cover.js'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome'); pg = await b.new_page(); pg.on('pageerror', lambda e: print('JS', e)); await pg.set_content(html); await pg.evaluate("document.fonts.load('800 40px K')")
        d = await pg.evaluate("(()=>{cover();return cv.toDataURL('image/png')})()"); await b.close()
    im = Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'); im.save(sys.argv[1])
    s = Image.new('RGB', (1000, 960), '#222'); s.paste(im.resize((540, 960)), (0, 0)); c = im.crop((0, 240, 1080, 1680)); s.paste(c.resize((360, 480)), (590, 40)); s.paste(c.resize((180, 240)), (590, 600)); s.save('test/cover_check.png')
asyncio.run(main())
