import sys,base64
from playwright.sync_api import sync_playwright
import glob
js=open('base.js',encoding='utf8').read()+''.join(open(f,encoding='utf8').read()+'\n' for f in ['lib.js']+sorted(glob.glob('lib[2-9]*.js')))
W,H=int(sys.argv[2]),int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge'); pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content(f'<body><canvas id=c width={W} height={H}></canvas></body>')
    pg.add_script_tag(content='const D={words:[],scenes:[]};'+js+';try{'+open('pv.js',encoding='utf8').read()+'}catch(e){console.log(e);document.title=e.stack}'); print(pg.title()[:400])
    open(sys.argv[1],'wb').write(base64.b64decode(pg.evaluate("cv.toDataURL('image/png')").split(',')[1])); b.close()
