import json,numpy as np,collections,time
src=open('audio.py',encoding='utf-8').read(); PJ0=json.load(open('project.json',encoding='utf-8')); G={}
pre=src[:src.index("for m in PJ['music']")].replace('N=int(D*SR)','N=int(12*48000)'); exec(pre,G)
by=collections.defaultdict(list); [by[a[0]].append(a[1:]) for a in PJ0['sfx']]
for k,L in sorted(by.items()):
    r=[];tm=time.time()
    pick=max(L,key=lambda a:max([x for x in a[1:3]] or [0]) if k not in('bed','tick','pen','birds','bubbles') else 0)
    G['sfx'][:]=0; a=list(pick); t=a[0]; a[0]=2.
    if k in('bed','tick','pen','birds','bubbles'): a[1]=2+min(3,a[1]-t)
    G['FX'][k](*a); x=G['sfx'].mean(1); h=4800; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h//2)])
    P=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/48000); hi=P[(f>300)].sum()/P.sum()
    print(f'{k:8s} n={len(L):3d} loudest 100ms {20*np.log10(e.max()+1e-9):6.1f} dB  peak {20*np.log10(np.abs(x).max()+1e-9):6.1f}  above300Hz {hi:4.2f}  {time.time()-tm:.2f}s {pick}')
