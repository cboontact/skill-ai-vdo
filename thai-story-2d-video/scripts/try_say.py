"""try_say.py "ประโยคที่มี %s อยู่" SPELL ...: transcript of the sentence with each spelling, and what follows the last vowel (h = hiss, v = voiced, . = silence; 10 ms each)"""
import asyncio,sys,numpy as np
from phonctx import say,cutw,cl,Z
SR=16000; S=sys.argv[1]; C=sys.argv[2:]
async def main():
    from faster_whisper import WhisperModel
    sem=asyncio.Semaphore(5); R=await asyncio.gather(*[say((S%c).replace('·',Z),sem) for c in C]); M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4,local_files_only=True)
    for c,(x,m) in zip(C,R):
        y,d=cutw(x,m,len(cl(S.split('%s')[0])),len(cl(c.replace('·','')))); y=np.r_[y,np.zeros(400)]; n=320; o=''
        F=np.array([np.abs(np.fft.rfft(y[i:i+n]*np.hanning(n)))**2 for i in range(0,len(y)-n,160)]); f=np.fft.rfftfreq(n,1/SR); lo=F[:,(f>100)&(f<1500)].sum(1); hi=F[:,f>3800].sum(1); T=(lo+hi).max()
        o=''.join('.' if l+h<3e-4*T else 'h' if h>l else 'v' for l,h in zip(lo,hi)); print(f"{c:18} {d:.2f}s {o[-34:]} | {''.join(s.text for s in M.transcribe(x,language='th',beam_size=5)[0])}",flush=True)
asyncio.run(main())
