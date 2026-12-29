import sys,json
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
for x,y in json.load(open(sys.argv[2],encoding='utf-8')):
    n=s.count(x)
    if n!=1: print('COUNT',n,x[:70]); continue
    s=s.replace(x,y)
open(f,'w',encoding='utf-8').write(s)
