"""Is the sound of this clip new? Compares script.json with every other work folder next to it. Exit 1 if the music style was used before or over a third of the effect kinds were."""
import json,glob,os,sys
me=os.path.abspath('.'); S=json.load(open('script.json',encoding='utf-8')); mine={a[0] for a in S.get('sfx',[])}; bad=0; used={}; old=[]
for f in sorted({os.path.abspath(p) for q in('../*','../work/*','../../_work*') for p in glob.glob(q+'/script.json')}):  # clips in work/ and older _work_* folders
    d=os.path.dirname(os.path.abspath(f))
    if os.path.normcase(d)==os.path.normcase(me): continue
    try: o=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    n=os.path.basename(d)
    if S.get('score') and o.get('score')==S['score']: old.append(n)
    for k in {a[0] for a in o.get('sfx',[])}: used.setdefault(k,[]).append(n)
if not S.get('score'): print('MUSIC: no "score" in script.json, so the old default music would play: write a new style in score.py'); bad=1
elif old: print('MUSIC: style',S['score'],'was already used in',', '.join(old),'- write a new one in score.py'); bad=1
else: print('music style',S['score'],'is new')
rep=sorted(k for k in mine if k in used)
if not mine: print('EFFECTS: none'); bad=1
elif len(rep)*3>len(mine): print(f'EFFECTS: {len(rep)} of {len(mine)} kinds were used before:',', '.join(rep),'- write new sounds that fit this story in fx_<topic>.py'); bad=1
else: print(f'effects: {len(mine)-len(rep)} of {len(mine)} kinds are new'+(' (used before: '+', '.join(rep)+')' if rep else ''))
print('SOUND NEW? '+('NO' if bad else 'ok')); sys.exit(bad)
