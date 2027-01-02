"""try_nix.py WORD...: seconds of a real final s (energy 4-8 kHz against the vowel) and the pitch of the second formant in the last voiced 60 ms (n about 1500+, l lower)"""
import sys,asyncio,numpy as np
from phon import say,SR
from scipy.signal import lfilter
def lpcF(x):
    x=np.append(x[0],x[1:]-.97*x[:-1])*np.hamming(len(x)); r=np.correlate(x,x,'full')[len(x)-1:][:17]; a=np.linalg.solve(np.array([[r[abs(i-j)] for j in range(16)] for i in range(16)])+1e-6*r[0]*np.eye(16),r[1:17]); z=np.roots(np.r_[1,-a]); z=z[z.imag>0]; f=np.sort(np.angle(z)*SR/2/np.pi); bw=-np.log(abs(z))*SR/np.pi; return [round(q) for q in sorted(np.angle(w)*SR/2/np.pi for w in z if -np.log(abs(w))*SR/np.pi<500) if 200<q<4000][:4]
async def main():
    sem=asyncio.Semaphore(5); W=sys.argv[1:]; R=await asyncio.gather(*[say(w.replace('·','\u200b'),sem) for w in W])
    for w,(x,d) in zip(W,R):
        n,h=320,80; F=np.array([np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2 for i in range(0,len(x)-n,h)]); f=np.fft.rfftfreq(n,1/SR); hi=F[:,f>3800].sum(1); lo=F[:,(f>100)&(f<1500)].sum(1); s=(hi>1.0*lo)&(hi>2e-3*lo.max())
        runs=[];st=None
        for i,b in enumerate(np.r_[s,False]):
            if b and st is None: st=i
            if not b and st is not None:
                if i-st>=4: runs.append((round(st*h/SR,2),round((i-st)*h/SR*1000)))
                st=None
        v=np.where(lo>.08*lo.max())[0]; e=v[-1]*h; print(f"{w:22} {d:.2f}s len {len(x)/SR:.2f} hiss(start,ms) {runs}  end F {[lpcF(x[max(0,e-k):e-k+400]) for k in(960,560,160)]}")
if __name__=="__main__": asyncio.run(main())
