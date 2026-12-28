"""musiccmp.py WAV...   how much several pieces of music resemble each other: pulse, brightness, notes used, notes per second, loudness of sections"""
import sys,wave,numpy as np
from scipy.signal import stft
F=[]
for p in sys.argv[1:]:
    w=wave.open(p); SR=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).mean(1)/32768; a=a[::2] if 0 else a
    f,t,Z=stft(a,SR,nperseg=8192,noverlap=8192-1024); S=np.abs(Z); e=S.sum(0)+1e-9; cen=np.median((f[:,None]*S).sum(0)/e)
    k=(f>60)&(f<2500); pc=np.round(12*np.log2(f[k]/440)+69).astype(int)%12; ch=np.array([(S[k][pc==q]**2).sum() for q in range(12)])**.5; ch/=ch.sum()
    fl=np.maximum(0,np.diff(np.log1p(30*S),axis=1)).sum(0); fl-=np.convolve(fl,np.ones(43)/43,'same'); on=((fl[1:-1]>fl[:-2])&(fl[1:-1]>fl[2:])&(fl[1:-1]>1.2*fl.std())).sum()/t[-1]
    ac=np.correlate(fl,fl,'full')[len(fl):]; dt=t[1]-t[0]; lo,hi=int(.9/dt),int(3/dt); per=(lo+np.argmax(ac[lo:hi])+1)*dt
    bands=np.array([(S[(f>=x)&(f<y)]**2).sum() for x,y in((40,120),(120,300),(300,800),(800,2000),(2000,5000),(5000,12000))])**.5; bands/=bands.sum(); F.append((ch,bands))
    lv=[20*np.log10(np.sqrt((x**2).mean())+1e-9) for x in np.array_split(a,16)]; n='C C# D D# E F F# G G# A A# B'.split()
    print(p.split('/')[-3][-12:],f'| bar repeats every {per:.2f}s | onsets/s {on:.1f} | brightness {cen:.0f} Hz | main notes',[n[i] for i in np.argsort(-ch)[:6]],'| loudness',' '.join(f'{x:.0f}' for x in lv),'| peak/rms %.0f dB'%(20*np.log10(np.abs(a).max()/np.sqrt((a**2).mean()))))
print('notes+tone likeness (1 = same):'); 
for a in F: print(' '.join('%.2f'%(.5*np.dot(a[0],b[0])/np.linalg.norm(a[0])/np.linalg.norm(b[0])+.5*np.dot(a[1],b[1])/np.linalg.norm(a[1])/np.linalg.norm(b[1])) for b in F))
