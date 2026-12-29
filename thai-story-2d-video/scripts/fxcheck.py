import re,numpy as np
s=open('audio.py',encoding='utf-8').read(); s=s[:s.index("_st_=json.load")]; exec(compile(s,'a','exec'))
import json
seen={}
for a in PJ['sfx']:
    if a[0] in seen: continue
    seen[a[0]]=1; sfx[:]=0; b=list(a); b[1]=20.; 
    if a[0]=='chalk': b[2]=22.
    FX[a[0]](*b[1:]); x=sfx[int(18.5*SR):int(24*SR)].mean(1); r=np.sqrt(np.convolve(x**2,np.ones(4800)/4800,'same').max()); F=np.abs(np.fft.rfft(x))**2; c=(F*np.fft.rfftfreq(len(x),1/SR)).sum()/F.sum(); print('%-10s loudest %.1f dB peak %.2f centre %d Hz %s'%(a[0],20*np.log10(r+1e-9),np.abs(x).max(),c,'NAN' if np.isnan(x).any() else ''))
