"""vot.py "sentence with %s" SPELL ...: breath after the last stop of the word: ms from the burst until the voice starts (Thai ต about 10-25, ท 50+)"""
import asyncio,sys,numpy as np
from phonctx import say,cutw,cl,Z
SR=16000; S=sys.argv[1]; C=sys.argv[2:]
async def main():
    sem=asyncio.Semaphore(5)
    for c,(x,m) in zip(C,await asyncio.gather(*[say((S%c).replace('·',Z),sem) for c in C])):
        y,d=cutw(x,m,len(cl(S.split('%s')[0])),len(cl(c.replace('·','')))); n=240; h=32
        E=np.array([np.abs(np.fft.rfft(y[i:i+n]*np.hanning(n)))**2 for i in range(0,len(y)-n,h)]); f=np.fft.rfftfreq(n,1/SR); lo=E[:,(f>80)&(f<700)].sum(1); hi=E[:,f>2000].sum(1)
        q=lo<.01*lo.max(); k=[i for i in range(len(q)//4,int(len(q)*.8)) if q[i]]; i=k and max((j for j in k if q[max(0,j-8):j+1].all()),default=k[-1])
        if not k: print(c,'no closure'); continue
        g=[j for j in range(int(len(q)*.25),i+40) if j<len(hi) and hi[j]>.004*hi.max() and j>=min(k)]; on=next((j for j in range(i,len(lo)) if lo[j]>.12*lo.max()),i); bu=[j for j in g if j<=on and on-j<60]
        print(f"{c:18} {d:.2f}s breath {(on-min(bu) if bu else 0)*h/16:.0f} ms")
asyncio.run(main())
