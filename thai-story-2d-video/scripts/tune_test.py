"""checks that every instrument of score.py plays in tune: cents away from the wanted note"""
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt,sosfiltfilt
SR=48000; D=10; N=SR*10; PJ={'music':[]}; f0=lambda m:440*2**((m-69)/12)
def filt(x,f,kind,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),kind,output='sos'),x,axis=0)
def add(*a): pass
exec(open('score.py',encoding='utf-8').read())
def cents(x,m):
    x=x if x.ndim==1 else x.mean(1); x=x[int(.08*SR):]; n=2**20; S=np.abs(np.fft.rfft(x*np.hanning(len(x)),n)); f=np.arange(len(S))*SR/n; best=[]
    for h in(1,2): k=(f>f0(m)*h*2**(-1.2/12))&(f<f0(m)*h*2**(1.2/12)); q=f[k][np.argmax(S[k])]; best.append(1200*np.log2(q/f0(m)/h))
    return ' '.join('%+.0f'%b for b in best)
for n,fn,ms in(('toyp',toyp,(70,83)),('onde',lambda m:onde(m,1.5),(68,83)),('orgp',lambda m:orgp(m,1.5),(55,68)),('tine',tine,(55,76)),('subb',subb,(36,44)),('duk',lambda m:duk(m,1.5),(66,75)),('gurd',lambda m:gurd(m,2.),(43,50)),('psal',lambda m:psal(m,1.5),(70,82)),('kidv',lambda m:kidv(m,1.5),(70,77)),('dbel',dbel,(38,43)),('zhen',zhen,(51,63,75)),('erhu',lambda m:erhu(m,1.6,0),(70,77)),('dizi',lambda m:dizi(m,1.4),(75,84)),('pipa',pipa,(58,67,77)),('bzho',bzho,(48,55)),('vibr',vibr,(62,74,88)),('hpan',hpan,(52,66)),('marl',marl,(45,57)),('fretl',lambda m:fretl(m,1.5),(33,43)),('bvib',lambda m:bvib(m,1.8),(74,84)),('ocar',lambda m:ocar(m,1.5),(69,80)),('harp',harp,(54,66,78)),('logd',logd,(42,54)),('conch',lambda m:conch(m,1.7),(54,62)),('kora',kora,(54,57,69)),('bala',bala,(66,76)),('vox',lambda m:vox(m,1.5),(54,64)),('acc',lambda m:acc(m,1.),(58,70)),('pno',pno,(58,74)),('vio',lambda m:vio(m,1.6,0),(69,79)),('box',box,(65,81)),('ep',ep,(57,65)),('ub',ub,(36,46)),('lute',lute,(40,59,71)),('harpsi',harpsi,(40,53)),('sitar',lambda m:sitar(m,1.5,0),(50,62,74)),('tanpura',tanp,(38,45,50)),('stac',stac,(36,60)),('timp',timp,(36,43)),('flute',lambda m:flute(m,1.2),(64,72)),('brass',lambda m:brass(m,1.4),(43,70)),('bow',lambda m:bow(m,2.,1500,0),(50,62)),('monks',lambda m:_monks(m,2.),(40,47))): print(n,{m:cents(fn(m),m) for m in ms})
x=tanp(45); S=np.abs(np.fft.rfft(x)); f=np.arange(len(S))*SR/len(x); i=np.argsort(-S)[:12]; print('tanpura A2 strongest Hz',sorted(set(np.round(f[i]))))
import json,wave
from scipy.signal import stft
w=wave.open('audio/music.wav'); a=np.frombuffer(w.readframes(SR*30),'<i2').reshape(-1,2).mean(1)/32768; S=np.abs(np.fft.rfft(a)); f=np.arange(len(S))*SR/len(a); k=(f>60)&(f<1500); q=np.round(12*np.log2(f[k]/440)+69).astype(int); e={m:np.sqrt((S[k][q==m]**2).sum()) for m in set(q)}; print('loudest notes 0-30 s',sorted(((round(v),m) for m,v in e.items()),reverse=True)[:14])
