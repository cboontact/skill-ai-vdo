"""gap.py WORK_DIR WORD   silent gap (ms) before the last syllable of a word: วิ-ชาน-ติ has one, วิ-ชา-นิต has none"""
import sys,json,wave,numpy as np
d,k=sys.argv[1:3]; w=wave.open(d+'/vo/raw.wav'); SR=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
J=json.load(open(d+'/vo/words.json',encoding='utf-8'))
for i,x in enumerate(J):
    j=x[3]; e=i
    while k not in j and k.startswith(k[:3]) and len(j)<len(k)+8 and e+1<len(J) and J[e+1][0]==x[0]: e+=1; j+=J[e][3]
    if k in j and k not in ''.join(y[3] for y in J[i+1:e+1]):
        s=a[int(x[1]*SR):int(J[e][2]*SR)]; h=SR//200; v=np.array([np.sqrt((s[q:q+h*2]**2).mean()) for q in range(0,len(s)-2*h,h)]); v/=v.max(); m=len(v)
        lo=v<.06; best=run=0; at_=0
        for q in range(int(m*.3),int(m*.95)):
            run=run+1 if lo[q] else 0
            if run>best: best,at_=run,q
        print(x[0],j,f'{x[1]:.2f}s gap {best*5} ms at {at_/m:.0%} of the word; lowest {v[int(m*.4):int(m*.92)].min():.3f}')
