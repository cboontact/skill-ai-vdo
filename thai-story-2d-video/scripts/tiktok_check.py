"""tiktok_check.py OUT.png scene:sec ...   stills + captions under a mock of TikTok's own interface (red = covered by the app).
Zones measured on the user's iPhone, 28 Dec 2026; tall phones also crop 52 px off each side"""
import sys,json,os,subprocess
from PIL import Image,ImageDraw,ImageFont
PJ=json.load(open('project.json',encoding='utf-8')); FPS=PJ.get('fps',24); S=PJ['scenes']; F=[round((S[int(a.split(':')[0])-1]['start']+float(a.split(':')[1]))*FPS) for a in sys.argv[2:]]
[subprocess.run([sys.executable,x,*map(str,F)],check=True) for x in('render2d.py','subs.py')]
ui=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(ui); f=lambda s:ImageFont.truetype('Kanit-ExtraBold.ttf',s); red=(255,0,40,70)
for b in((0,0,1080,253),(900,990,1080,1920),(0,1595,900,1920),(0,253,52,1595),(1028,253,1080,990)): d.rectangle(b,fill=red)
d.text((540,205),'LIVE  ชุมชน  เพื่อน  กำลังติดตาม',font=f(44),fill='white',anchor='mm')
for y in(1045,1220,1380,1540,1700): d.ellipse((900,y-52,1004,y+52),fill=(255,255,255,215))
d.text((82,1605),'ชื่อช่อง · 1 ชม.',font=f(42),fill='white'); d.text((82,1685),'แคปชันโพสต์สองบรรทัด ... เพิ่มเติม',font=f(38),fill='white')
o=Image.new('RGB',(len(F)*364,640))
for i,x in enumerate(F):
    im=Image.open(f'test/f_{x:05d}.png').convert('RGBA'); p=f'subs/{x:05d}.png'
    if os.path.exists(p): s=Image.open(p).convert('RGBA'); im.paste(s,(0,1110),s)
    o.paste(Image.alpha_composite(im,ui).convert('RGB').resize((360,640)),(i*364,0))
o.save(sys.argv[1])
