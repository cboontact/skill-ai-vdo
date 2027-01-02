"""shotq.py [frac] : one still of every shot at frac (default .72) of its length -> test/q1.png, q2.png ... (18 each); prints which still is which"""
import re,json,subprocess,sys
W=json.load(open('vo/words.json',encoding='utf-8')); PJ=json.load(open('project.json',encoding='utf-8'))['scenes']; f=float(sys.argv[1]) if len(sys.argv)>1 else .72
def A(n,x):
    j='';m=[]
    for w in W:
        if w[0]==n: m.append((len(j),w[1])); j+=w[3]
    i=j.index(x); return [b for a,b in m if a<=i][-1]-PJ[n-1]['start']
Q=[]
for m in re.finditer(r'^MV\((\d+),(.*)$',open('cam.js',encoding='utf-8').read(),re.M):
    n=int(m[1]); T=[0]+[A(n,x)-.12 for x in re.findall(r'\["([^"]+)", -0\.12',m[2])]+[PJ[n-1]['end']-PJ[n-1]['start']]
    Q+=[f'{n}:{a+(b-a)*f:.1f}' for a,b in zip(T,T[1:])]
P=[]
for i in range(0,len(Q),18): print('q%d'%(i//18+1),' '.join(Q[i:i+18])); P.append(subprocess.Popen([sys.executable,'quick.py',f'test/q{i//18+1}.png',*Q[i:i+18]]))
    
for i,p in enumerate(P): p.wait()
from PIL import Image
for a in range(1,len(P)+1,2):
    I=[Image.open(f'test/q{i}.png') for i in(a,a+1) if i<=len(P)]; o=Image.new('RGB',(2160,sum(x.height for x in I))); y=0
    for x in I: o.paste(x,(0,y)); y+=x.height
    o.resize((o.width*3//4,o.height*3//4)).save(f'test/p{a}.png')
