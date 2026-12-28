"""cues.py: stops if a cue used in scenes.js is not spoken in that scene, or a caption line is too wide"""
import re,json,sys
W=json.load(open('vo/words.json',encoding='utf-8')); T={}; bad=0
for n,a,b,w in W: T[n]=T.get(n,'')+w
for n,c in re.findall(r"at\((\d+),'([^']+)'\)",open('scenes.js',encoding='utf-8').read()):
    if c not in T.get(int(n),''): print('MISSING cue, scene',n,c,'|',T.get(int(n))); bad=1
from PIL import ImageFont
f=ImageFont.truetype('Kanit-ExtraBold.ttf',80)
for i,s in enumerate(json.load(open('script.json',encoding='utf-8'))['scenes'],1):
    for l in re.split('[;/]',s['subs']):
        w=f.getlength(re.sub(r'[*|_]','',l))*1.05+26*l.count('_')
        if w>800: print('TOO WIDE, scene',i,round(w),l); bad=1
sys.exit(bad)
