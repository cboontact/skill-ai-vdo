import base64,io,sys
from PIL import Image
from playwright.sync_api import sync_playwright
f=base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge'); pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(f'<style>@font-face{{font-family:K;src:url(data:font/ttf;base64,{f})}}</style><i style="font:800 20px K">ก</i>')
    pg.evaluate("document.fonts.load('800 40px K')"); pg.add_script_tag(content=open('c.js',encoding='utf8').read())
    for s in sys.argv[1:] or ['1','2','3']:
        for i in range(3):
            try: d=pg.evaluate(f"(()=>{{g=cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;s{s}[{i}]();return cv.toDataURL('image/png')}})()"); Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').save(f's{s}_{i}.png')
            except Exception as e: print(s,i,str(e)[:300])
    b.close()
import os
S=sys.argv[1:] or ['1','2','3']
o=Image.new('RGB',(1640,970*len(S)),'#fff')
for j,s in enumerate(S):
    for i in range(3):
        if os.path.exists(f's{s}_{i}.png'): o.paste(Image.open(f's{s}_{i}.png').resize((540,960),Image.LANCZOS),(i*550,j*970))
o.save('t.png')
