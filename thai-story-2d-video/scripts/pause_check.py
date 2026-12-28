"""pause_check.py VOICE [...]   After narrate.py sample/build: does the voice pause where `say` has punctuation, and how late is the sound compared with the reported word times (use that as word_shift)?"""
import sys,json,numpy as np; VOICES=sys.argv[1:]
src=open('narrate.py', encoding='utf-8').read(); exec(src[:src.index("if sys.argv[1] == 'sample'")])
import re
for v in VOICES:
    ok=miss=extra=0; off=[]; ex=[]
    for s in SC:
        p=take_path(v,s['say']); a=pcm(p+'.mp3'); b=json.load(open(p+'.json',encoding='utf-8')); h=240
        e=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); q=e<e.max()*.025
        ends=[];r=0
        for k,x in enumerate(q):
            if x: r+=1
            else:
                if r*h/SR>=.1 and (k-r)>10: ends.append(k*h/SR)
                r=0
        txt=re.sub(r'\s','',s['say']); i=0; want=[]
        for t0,d,t in b:
            t=t.strip('.,!?… '); j=txt.find(t,i)
            if j>0 and txt[j-1] in ',.?!': want.append((t0,t))
            i=j+len(t)
        used=set()
        for t0,t in want:
            c=[x for x in ends if abs(x-t0)<.3 and x not in used]
            if c: x=min(c,key=lambda x:abs(x-t0)); used.add(x); ok+=1; off.append(x-t0)
            else: miss+=1
        for x in ends:
            if x not in used: extra+=1; ex.append(min(b,key=lambda w:abs(w[0]-x))[2])
    print(f"{v.split('-')[2][:8]:8} pauses right {ok}/{ok+miss}, in wrong place {extra} {ex}, sound minus word time {np.median(off):+.2f}s")
