"""names.py: top-level names declared twice in base.js / lib*.js"""
import re,glob,collections
D=collections.defaultdict(list)
for f in ['base.js','lib.js']+sorted(glob.glob('lib[2-9]*.js')):
    for l in open(f,encoding='utf-8'):
        m=re.match(r'(const|let|function)\s+(.*)',l)
        if not m: continue
        s=m[2]
        if m[1]=='function': D[re.match(r'\w+',s)[0]].append(f); continue
        d=0;q='';n=1;i=0;w=re.match(r'\w+',s); w and D[w[0]].append(f)
        while i<len(s):
            c=s[i]
            if q: i+=(c=='\\'); q='' if c==q else q
            elif c in '"\'`': q=c
            elif c in '([{': d+=1
            elif c in ')]}': d-=1
            elif c==',' and d==0:
                w=re.match(r',\s*(\w+)\s*=',s[i:]); w and D[w[1]].append(f)
            i+=1
for k,v in D.items():
    if len(v)>1: print('TWICE',k,v)
