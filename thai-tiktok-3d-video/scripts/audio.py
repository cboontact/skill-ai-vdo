"""Synthesised music and effects from project.json (no samples, so no licence issues), mixed under vo/raw.wav -> audio/mix.wav"""
import numpy as np, wave, json, os
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt
SR=48000; PJ=json.load(open("project.json",encoding="utf-8")); D=PJ["duration"]; N=int(D*SR); rng=np.random.default_rng(7); T=np.arange(N)/SR
def filt(x,f,kind,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),kind,output='sos'),x,axis=0)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def add(b,x,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    m=min(len(x),N-i)
    if m<=0: return
    l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414
    if x.ndim==1: x=np.stack([x*l,x*r],1)
    b[i:i+m]+=x[:m]*g
def ir(sec,lp=6000): n=int(sec*SR); x=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR*6.9/sec)[:,None]; x=filt(x,lp,'low'); x=filt(x,180,'high'); return x/np.sqrt((x**2).sum(0))
def rev(x,sec=2.4,wet=.35,lp=6000): I=ir(sec,lp); return x+wet*np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in(0,1)],1)
f0=lambda m:440*2**((m-69)/12)
mus=np.zeros((N,2)); sfx=np.zeros((N,2)); plk=np.zeros((N,2)); drm=np.zeros((N,2))
def pad(m,t0,t1,g,bright):
    n=int((t1-t0+1.2)*SR); t=np.arange(n)/SR; x=np.zeros((n,2)); f=f0(m)
    for c in range(2):
        for d in (-.12,.0,.11):
            ph=rng.random()*6.28; ff=f*2**((d+(c-.5)*.05)/12)
            for h in range(1,9): x[:,c]+=np.sin(2*np.pi*ff*h*t+ph*h)/h**(2.4-bright)*(1+.25*np.sin(.6*t+h+c*1.5))
    e=np.minimum(1,t/1.1)*np.clip((t1-t0+1.2-t)/1.2,0,1); add(mus,x*e[:,None]*.05*g,t0)
def pluck(m,t,g,dec=.5,pan=0.,br=.5):
    n=int(min(2.5,dec*5)*SR); tt=np.arange(n)/SR; f=f0(m); x=sum(np.sin(2*np.pi*f*h*tt*(1+.0002*h*h))*np.exp(-tt/dec*(1+.8*(h-1)))/h**(2.2-br) for h in range(1,7)); add(plk,x*np.minimum(1,tt/.003)*.12*g,t,1,pan)
def kick(t,g=1.,f=46): n=int(.5*SR); tt=np.arange(n)/SR; add(drm,np.sin(2*np.pi*(f*tt+(90/28)*(1-np.exp(-28*tt))))*np.exp(-tt/.16)*g,t)
def noiseb(d,lo,hi,a,dec): n=int(d*SR); return filt(rng.normal(size=n),[lo,hi],'band')*env(n,a,dec)
# --- mysterious section 0-41, D minor
prog=[(38,[62,65,69]),(34,[58,62,65]),(31,[58,62,67]),(33,[57,61,64])]; 
def mystery(T0,T1):
  nb=max(1,round((T1-T0)/5.1)); bar=(T1-T0)/nb
  for i in range(nb):
      b,ch=prog[i%4]; t0=T0+i*bar; g=.8 if i else .6
      pad(b,t0,t0+bar,1.5*g,.2); pad(b+12,t0,t0+bar,.6*g,.4)
      for k in ch: pad(k,t0,t0+bar,.42*g,.25+.25*(i%2))
      seq=[ch[0]+12,ch[2],ch[1]+12,ch[2]+12,ch[0]+12,ch[1]+12,ch[2],ch[1]+12]
      for k in range(16):
          t=t0+k*bar/16
          if t>T0+1.2: pluck(seq[k%8],t+rng.normal()*.004,(.30+.16*(k%4==0))*(1 if i<nb*.6 else 1.2),.28,.55*np.sin(k*1.3),.3)
      if i%2==0 and i: pluck(ch[0]+24,t0+bar*.5,.35,1.2,-.3,.1); pluck(ch[1]+24,t0+bar*.75,.28,1.2,.3,.1)

  for t in np.arange(T0+(T1-T0)*.44,T1-1,bar/4): kick(t,.20,42)
# --- hopeful section 41-60, D major 104 bpm feel
beat=.594; prog2=[(38,[62,66,69]),(33,[61,64,69]),(35,[62,66,71]),(31,[59,62,67])];
def hopeful(T0,T1):
  t0=T0; i=0
  while t0<T1-.8:
      b,ch=prog2[i%4]; t1=t0+beat*4; full=t0>=T0+(T1-T0)*.6; g=1 if full else .75
      pad(b,t0,min(t1,T1-.6),1.2*g,.4); [pad(k,t0,min(t1,T1-.6),.42*g,.7) for k in ch]; [pad(k+12,t0,min(t1,T1-.6),.16*g,.6) for k in ch] if full else 0
      ar=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+24,ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12]
      for k in range(8):
          t=t0+k*beat/2
          if t<T1-1: pluck(ar[k],t,(.62 if k%4==0 else .46)*g,.5,.5*np.sin(k*1.7),.55); 
          if full and t<T1-1: pluck(ar[(k+2)%8]+12,t+beat/4,.20,.4,-.5*np.sin(k*1.7),.2)
          if t<T1-1 and t>T0+2.1: add(drm,noiseb(.12,6000,14000,.002,.022),t,.05+.03*(k%2),.25)
      for k in range(4):
          if T0+2.1<t0+k*beat<T1-1: kick(t0+k*beat,.30 if k%2==0 else .16,50)
          if k%2 and T0+7<t0+k*beat<T1-1: add(drm,noiseb(.25,900,5200,.001,.06),t0+k*beat,.10)
      t0=t1; i+=1
  for k in (50,57,62,66,69,74,78): pluck(k,T1-1,.7,1.0,0,.4)
# --- SFX
def bass(t,g=1.,f1=36,dec=1.1):
    n=int(3.2*SR); tt=np.arange(n)/SR; x=np.tanh(1.7*np.sin(2*np.pi*(f1*tt+(110/16)*(1-np.exp(-16*tt)))))*np.exp(-tt/dec)+.55*filt(rng.normal(size=n),180,'low')*np.exp(-tt/.22)*3+.20*filt(rng.normal(size=n),2500,'low')*np.exp(-tt/.03); add(sfx,x*np.minimum(1,tt/.002),t,g)
def whoosh(tc,g=.5,d=1.1,hi=5200):
    n=int(d*SR); u=np.linspace(0,1,n); pk=.58; e=np.where(u<pk,(u/pk)**2.6,np.clip((1-u)/(1-pk),0,1)**1.8); w=rng.normal(size=(n,2)); out=np.zeros((n,2)); fr=[300,700,1500,3000,hi]
    for i,f in enumerate(fr): c=np.exp(-((e*4.2-i)/1.1)**2); out+=filt(w,[f*.6,f*1.5],'band')*c[:,None]
    pn=np.stack([1-.7*u,.3+.7*u],1); add(sfx,out*e[:,None]*pn,tc-d*pk,g)
def drop(t,g=.5,f=950,pan=0.):
    for dt,k,ff in((0,1.,f),(.085,.45,f*1.45)): n=int(.16*SR); tt=np.arange(n)/SR; add(sfx,np.sin(2*np.pi*(ff*tt+ff*2.6*tt**2))*np.exp(-tt/.035)*np.minimum(1,tt/.002),t+dt,g*k,pan)
def heart(t,g=.8):
    for dt,k,f in((.06,1.,52),(.30,.7,60)): n=int(.3*SR); tt=np.arange(n)/SR; add(sfx,np.tanh(2*np.sin(2*np.pi*(f*tt+.9*(1-np.exp(-30*tt)))))*np.exp(-tt/.07)*np.minimum(1,tt/.004),t+dt-.03,g*k)
def bubbles(t0,t1,rate,g): 
    for t in np.sort(rng.uniform(t0,t1,int((t1-t0)*rate))): f=rng.uniform(350,1500); n=int(.07*SR); tt=np.arange(n)/SR; add(sfx,np.sin(2*np.pi*(f*tt+f*4*tt**2))*np.exp(-tt/.018)*np.minimum(1,tt/.003),t,g*rng.uniform(.3,1),rng.uniform(-.7,.7))
def ping(t,f,g=.2,dec=.35): n=int(1.5*SR); tt=np.arange(n)/SR; add(sfx,(np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*2.01*tt))*np.exp(-tt/dec)*np.minimum(1,tt/.004),t,g)
def bed(t0,t1,lo,hi,g,fi=.4,fo=.5): n=int((t1-t0)*SR); tt=np.arange(n)/SR; x=filt(rng.normal(size=(n,2)),[lo,hi],'band'); x/=x.std(); add(sfx,x*(np.minimum(1,tt/fi)*np.minimum(1,(t1-t0-tt)/fo))[:,None],t0,g)
def chirp(t,p,g): 
    for k in range(rng.integers(2,5)): n=int(.09*SR); tt=np.arange(n)/SR; f=rng.uniform(2800,4300); add(sfx,np.sin(2*np.pi*(f*tt+rng.uniform(-6000,9000)*tt**2))*np.sin(np.pi*tt/.09)**2,t+k*.13,g,p)

def riser(t,g=.1,d=1.6): n=int(d*SR); r=filt(rng.normal(size=(n,2)),[800,9000],'band')*(np.linspace(0,1,n)**3)[:,None]; add(sfx,r,t-d,g)
def birds(t0,t1,g=.05):
    for t in np.arange(t0,t1,.85): chirp(t,rng.uniform(-.8,.8),g)
FX=dict(bass=bass,whoosh=whoosh,drop=drop,heart=heart,bubbles=bubbles,ping=ping,bed=bed,riser=riser,birds=birds)
import sys  # audio.py [STYLE OUT.wav] tries another score without touching audio/mix.wav
OUT=sys.argv[2] if len(sys.argv)>2 else 'audio/mix.wav'
if 'score' in PJ or len(sys.argv)>1:
    PJ.setdefault('score',{})
    if len(sys.argv)>1: PJ['score']['style']=sys.argv[1]
    exec(open('score.py',encoding='utf-8').read())
else:
  for m in PJ['music']: dict(mystery=mystery,hopeful=hopeful)[m['mood']](m['from'],m['to'])
for name,*args in PJ['sfx']: FX[name](*args)
mus=filt(mus,40,'high'); M=mus+rev(plk,2.6,.55); lift=1-.0*T; S=rev(sfx,1.9,.22,7000)
# --- voice
w=wave.open('vo/raw.wav'); vo=np.frombuffer(w.readframes(N),'<i2').astype(float)/32768; vo=np.pad(vo,(0,N-len(vo)))
vo=sosfiltfilt(butter(2,75/(SR/2),'high',output='sos'),vo); vo=vo+.35*filt(vo,[2500,6500],'band')+.18*filt(vo,[120,260],'band')
e=np.sqrt(np.maximum(1e-9,filt(vo**2,12,'low',1))); g=np.minimum(1,(.10/np.maximum(e,1e-4))**.45); vo=vo*g; vo/=np.abs(vo).max()
W=json.load(open('vo/words.json',encoding='utf-8')); act=np.zeros(N)
for _,a,b,_t in W: act[int((a-.12)*SR):int((b+.22)*SR)]=1
k=int(.18*SR); act=fftconvolve(act,np.hanning(k)/np.hanning(k).sum(),'same').clip(0,1)
V=np.stack([vo,vo],1); V=V+.05*rev(np.stack([np.roll(vo,430),np.roll(vo,710)],1),.5,1.)
db=lambda x:10**(x/20)
def rms(x,m=None): return np.sqrt((x**2).mean() if m is None else (x[m]**2).mean())
sp=act>.9; V*=db(-17)/rms(V,sp); M*=db(-24.5)/rms(M); drm*=.55; M=M+drm*.5; 
# one steady level from start to end: the music no longer swells in the pauses (it used to rise 12 dB) and quiet and loud sections are evened out
_b=lambda x: filt(x.mean(1),[300,5000],'band')
_l=np.sqrt(np.maximum(1e-9,sosfiltfilt(butter(1,.25/(SR/2),output='sos'),(filt(M.mean(1),150,'high')**2)))); _l/=np.sqrt((_l[:int(D*SR)-SR]**2).mean()); M=M*np.clip(_l**-.85,db(-6),db(6))[:,None]; M*=db(-24.5)/rms(M)
mix_m=M*db(float(PJ.get('score',{}).get('gain',-8.5))); mix_s=S*.62*db(-5)
_g=(act<.1)&(T<D-1.5); _lv=lambda x,m: 20*np.log10(rms(_b(x),m)); _u=_lv(mix_m,_g)-_lv(mix_m,sp); _q=_lv(mix_m+mix_s,_g)-_lv(mix_m+mix_s,sp); print('STEADY BED? in the pauses music is %+.1f dB and music with effects %+.1f dB against while speaking (want within 2) %s'%(_u,_q,'ok' if abs(_u)<2 and abs(_q)<2.5 else 'NOT STEADY'))
mix=V+mix_m+mix_s; fade=np.clip((D-T)/.7,0,1); mix*=fade[:,None]
print('voice vs bed during speech dB',20*np.log10(rms(V,sp)/rms(mix_m+mix_s,sp)),'gaps bed',20*np.log10(rms(mix_m+mix_s,act<.1)))
def save(n,x): 
    with wave.open(n,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
pk=np.abs(mix).max(); print('peak',pk); save(OUT,mix/pk*.89); save(OUT.replace('.wav','_music.wav'),M/np.abs(M).max()*.8)

_mu=_lv(V,sp)-_lv(mix_m,sp); print('speech band: voice over music %.1f dB (aim 18; change score.gain in project.json)'%_mu)
