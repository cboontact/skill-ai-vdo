"""sfxh.py: for mk_sfx.py. T(scene,'word') = second it is spoken, X[n] = start of scene n (1-based), F(rows) rows 'kind scene:word[+-sec] [args]', done(cuts) writes script.json"""
import json
W=json.load(open('vo/words.json',encoding='utf-8')); S=json.load(open('script.json',encoding='utf-8')); PJ=json.load(open('project.json',encoding='utf-8')); X=[0]+[s['start'] for s in PJ['scenes']]; fx=[]
def T(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.find(x); assert i>=0,(n,x); return [b for a,b in m if a<=i][-1]
def at(p):
    n,w=p.split(':'); o=0
    for c in '+-':
        if c in w: w,o=w.split(c); o=float(c+o); break
    return max(0,(T(int(n),w) if w else X[int(n)])+o)
def F(txt,suf=''):
    for r in txt.strip().splitlines():
        a=r.split(); fx.append([a[0]+suf,round(at(a[1]),3)]+[float(q) for q in a[2:]])
def done(cuts,gain=.45):
    S['sfx']=fx; S['sfx_gain']=gain; c=[]
    for r in cuts.split():
        m,p=r.split('@'); c.append((0 if p=='0' else at(p),dict(H='hopeful',T='tense',M='mystery')[m]))
    c.sort(); S['music']=[dict(zip(('from','to','mood'),(a,b,m))) for (a,m),b in zip(c,[q[0] for q in c[1:]]+[999])]
    json.dump(S,open('script.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(fx),'effects',len(set(a[0] for a in fx)),'kinds')
