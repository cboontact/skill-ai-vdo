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
PADS=[]
def pad(m,t0,t1,g,bright): PADS.append((m,t0,t1,g,bright,[rng.random()*6.28 for _ in range(6)]))
def _pad(a):  # slow part, run in threads by pads()
    m,t0,t1,g,bright,P=a; n=int((t1-t0+1.2)*SR); t=np.arange(n)/SR; x=np.zeros((n,2)); f=f0(m); P=iter(P)
    for c in range(2):
        for d in (-.12,.0,.11):
            ph=next(P); ff=f*2**((d+(c-.5)*.05)/12)
            for h in range(1,9): x[:,c]+=np.sin(2*np.pi*ff*h*t+ph*h)/h**(2.4-bright)*(1+.25*np.sin(.6*t+h+c*1.5))
    e=np.minimum(1,t/1.1)*np.clip((t1-t0+1.2-t)/1.2,0,1); return x*e[:,None]*.05*g,t0
def pads():
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max(2,min(6,(os.cpu_count() or 4)//2))) as ex:
        for x,t0 in ex.map(_pad,PADS): add(mus,x,t0)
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
def tense(T0,T1):  # low string pulse, slow drums, D minor
  bt=.6; pr=[(38,[62,65,69]),(38,[60,65,69]),(34,[58,62,65]),(33,[57,61,64])]; t0=T0; i=0
  while t0<T1-.6:
      b,ch=pr[i%4]; t1=min(t0+bt*8,T1-.3); g=min(1.,.75+.08*i)
      pad(b,t0,t1,1.4*g,.3); pad(b+12,t0,t1,.5*g,.5); [pad(k,t0,t1,.36*g,.45) for k in ch]
      for k in range(16):
          t=t0+k*bt/2
          if t<T1-.5: pluck(b+12+(12 if k%4==3 else 0),t,(.62 if k%2==0 else .40)*g,.16,.2*(-1)**k,.7); pluck(ch[k%3]+12,t+bt/4,.20*g,.22,.6*np.sin(k*1.9),.3)
      for k in range(8):
          if t0+k*bt<T1-.6 and k%4 in(0,3): kick(t0+k*bt,.34 if k%4==0 else .2,40)
          if t0+k*bt<T1-.6: add(drm,noiseb(.1,5000,12000,.002,.02),t0+k*bt+bt/2,.05,.3)
      t0+=bt*8; i+=1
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
# --- richer effects: magic, time, beasts, objects (all synthesised)
def _n(d): n=int(d*SR); return n,np.arange(n)/SR
def _st(x,w=.012): k=int(w*SR); return np.stack([x,np.concatenate([np.zeros(k),x[:-k]])],1)  # widen
def shimmer(t,d=1.2,g=.12,up=1):  # cloud of small bells, rising (1) or falling (-1)
    for k in range(int(d*22)): u=k/(d*22); f=1200*2**((u if up>0 else 1-u)*1.6+rng.uniform(-.2,.2)); n,tt=_n(.7); add(sfx,(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*f*2.76*tt))*np.exp(-tt/.16)*np.minimum(1,tt/.002),t+u*d,g*rng.uniform(.35,1),rng.uniform(-.8,.8))
def zap(t,g=.3,d=.5,pan=0.):  # electric crackle
    n,tt=_n(d); x=np.sign(np.sin(2*np.pi*(90*tt+3*np.sin(2*np.pi*37*tt))))*.5+rng.normal(size=n)*.6; gate=(np.repeat(rng.random(int(d*70)+1),int(SR/70)+1)[:n]>.45); add(sfx,filt(x*gate,[900,7500],'band')*np.exp(-tt/(d*.5)),t,g,pan)
def spell(t,d=1.1,g=.22):  # sparks circling: hiss with a turning filter, moving left-right
    n,tt=_n(d); w=rng.normal(size=n); a=filt(w,[1500,3200],'band'); b=filt(w,[4200,9000],'band'); m=.5+.5*np.sin(2*np.pi*7*tt); x=(a*m+b*(1-m))*np.sin(np.pi*np.minimum(1,tt/d))**.7; x+=.18*(rng.random(n)>.9985)*rng.normal(size=n)*5; p=np.sin(2*np.pi*1.7*tt); add(sfx,np.stack([x*(1-.7*p),x*(1+.7*p)],1),t,g)
def gong(t,g=.4,f=98): 
    n,tt=_n(4.); x=sum(a*np.sin(2*np.pi*f*r*tt+r)*np.exp(-tt/q) for r,a,q in((1,.7,1.8),(1.49,.6,1.4),(2.03,.6,1.1),(2.74,.6,.9),(3.76,.55,.7),(5.2,.4,.5),(7.1,.3,.35),(9.3,.2,.25))); add(sfx,x*np.minimum(1,tt/.006),t,g*.5)
def tick(t0,t1,r=4.,g=.22):  # clock
    for k,t in enumerate(np.arange(t0,t1,1/r)): n,tt=_n(.05); f=2300 if k%2 else 1750; add(sfx,(np.sin(2*np.pi*f*tt)+.5*rng.normal(size=n))*np.exp(-tt/.006),t,g,.35*(-1)**k)
def rew(t,d=1.,g=.25):  # time running backwards: swelling reversed bell and tape whirr
    n,tt=_n(d); u=tt/d; f=300*2**(2.6*u); ph=2*np.pi*np.cumsum(f)/SR; x=(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3.01*ph))*(.6+.4*np.sin(2*np.pi*(9+22*u)*tt))+.5*filt(rng.normal(size=n),[1500,6000],'band'); add(sfx,_st(x*u**2.2*np.minimum(1,(1-u)*30)),t,g)
def growl(t,d=1.,g=.5,f=62):  # beast
    n,tt=_n(d); u=tt/d; fr=f*(1+.5*np.sin(np.pi*u))*(1+.06*np.sin(2*np.pi*23*tt)); ph=np.cumsum(fr)/SR; s=2*(ph%1)-1+.7*filt(rng.normal(size=n),900,'low'); s*=1+.6*np.sin(2*np.pi*29*tt); x=filt(s,[90,420],'band')*.8+filt(s,[500,1100],'band')*2.2+filt(s,[1600,2600],'band')*1.1; add(sfx,_st(np.tanh(2*x)*np.sin(np.pi*u)**.6),t,g)
def moan(t,d=1.1,g=.25,f=230):  # shadows giving up: falling ghostly voice
    n,tt=_n(d); u=tt/d
    for q in(1,1.19,.84): fr=f*q*(1-.55*u)*(1+.03*np.sin(2*np.pi*6*tt)); ph=np.cumsum(fr)/SR; s=2*(ph%1)-1; add(sfx,(filt(s,[350,750],'band')+.6*filt(s,[900,1300],'band'))*np.sin(np.pi*u)**.8,t+(q-1)*.3,g,(q-1)*3)
def glass(t,g=.35):
    n,tt=_n(.4); add(sfx,filt(rng.normal(size=(n,2)),3500,'high')*np.exp(-tt/.05)[:,None],t,g)
    for k in range(26): f=rng.uniform(2200,8200); n,tt=_n(.5); add(sfx,np.sin(2*np.pi*f*tt)*np.exp(-tt/rng.uniform(.03,.12)),t+rng.exponential(.13),g*rng.uniform(.15,.6),rng.uniform(-.9,.9))
def bite(t,g=.5):
    for k in range(9): n,tt=_n(.05); add(sfx,filt(rng.normal(size=n),[700,5200],'band')*np.exp(-tt/.012),t+k*.013+rng.uniform(0,.01),g*(1-.08*k),rng.uniform(-.2,.2))
    n,tt=_n(.12); add(sfx,np.sin(2*np.pi*140*tt)*np.exp(-tt/.03),t,g*.6)
def popp(t,g=.4,f=420,pan=0.): n,tt=_n(.12); add(sfx,np.sin(2*np.pi*(f*tt+f*5*tt**2))*np.exp(-tt/.022)*np.minimum(1,tt/.001),t,g,pan)
def pen(t0,t1,g=.12):  # pencil strokes on paper
    t=t0
    while t<t1: d=rng.uniform(.12,.3); n,tt=_n(d); add(sfx,filt(rng.normal(size=n),[2200,6500],'band')*np.sin(np.pi*tt/d)**.5*(.7+.3*np.sin(2*np.pi*rng.uniform(18,34)*tt)),t,g,rng.uniform(-.3,.3)); t+=d+rng.uniform(.03,.1)
def page(t,g=.3): n,tt=_n(.35); add(sfx,_st(filt(rng.normal(size=n),[900,7000],'band')*(np.exp(-((tt-.09)/.05)**2)+.7*np.exp(-((tt-.24)/.04)**2))),t,g)
def choir(t,d=2.,g=.12,m=(62,69,74,78)):  # "ah" of light
    n,tt=_n(d); e=np.minimum(1,tt/.35)*np.minimum(1,(d-tt)/.6)
    for k,q in enumerate(m):
        for c in(-.07,.07): f=f0(q+c)*(1+.004*np.sin(2*np.pi*5.2*tt+k)); ph=np.cumsum(f)/SR; s=2*(ph%1)-1; add(sfx,(filt(s,[650,950],'band')+.7*filt(s,[1050,1400],'band')+.25*filt(s,[2500,3100],'band')+.25*filt(s,500,'low'))*e,t,g,c*9)
def boomx(t,g=1.):  # explosion: crack, body, rolling tail
    n,tt=_n(3.); w=rng.normal(size=(n,2)); x=filt(w,[300,4500],'band')*np.exp(-tt/.22)[:,None]*2.6+filt(w,420,'low')*np.exp(-tt/.55)[:,None]*4+filt(w,120,'low')*np.exp(-tt/1.1)[:,None]*6; add(sfx,np.tanh(x)*.8,t,g*.6); bass(t,g*.8,34,1.3)
def portal(t,d=1.2,g=.3):  # opening door between places: deep turning tone and air
    n,tt=_n(d); u=tt/d; ph=2*np.pi*np.cumsum(70+130*u)/SR; x=(np.sin(ph)+.5*np.sin(2.01*ph)+.3*np.sin(3.02*ph))*(.6+.4*np.sin(2*np.pi*(4+8*u)*tt))+.45*filt(rng.normal(size=n),[400,2600],'band'); add(sfx,_st(x*np.sin(np.pi*np.minimum(1,u))**.6,.017),t,g)
def warp(t,g=.35): n,tt=_n(.45); add(sfx,_st(np.sin(2*np.pi*(1500*tt-1450*tt**2))*np.exp(-tt/.16)+.3*filt(rng.normal(size=n),[2000,8000],'band')*np.exp(-tt/.1)),t,g)
def beamx(t,d=1.2,g=.2):  # ray of light: bright chord with shake
    n,tt=_n(d); e=np.minimum(1,tt/.04)*np.minimum(1,(d-tt)/.3); x=sum(np.sin(2*np.pi*f*tt+3*np.sin(2*np.pi*11*tt))/k for k,f in enumerate((587,881,1175,1762),1)); add(sfx,_st((x*.5+.35*filt(rng.normal(size=n),[3000,9000],'band'))*e*(.8+.2*np.sin(2*np.pi*17*tt))),t,g)
def stamp(t,g=.8): n,tt=_n(.3); add(sfx,(np.sin(2*np.pi*(70*tt+2*(1-np.exp(-40*tt))))+2.2*filt(rng.normal(size=n),[400,2800],'band')*np.exp(-tt/.03))*np.exp(-tt/.08),t,g*.8)
def buzz(t,g=.25,d=.45): n,tt=_n(d); add(sfx,filt(np.sign(np.sin(2*np.pi*147*tt))+np.sign(np.sin(2*np.pi*155*tt)),2200,'low')*np.minimum(1,tt/.01)*np.minimum(1,(d-tt)/.05),t,g*.5)
def chainx(t,g=.25):
    for k in range(9): f=rng.uniform(1700,4200); n,tt=_n(.16); add(sfx,(np.sin(2*np.pi*f*tt)+.7*np.sin(2*np.pi*f*1.47*tt))*np.exp(-tt/.025),t+k*.055+rng.uniform(0,.02),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def steps(t0,k=4,dt=.28,g=.4):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,(np.sin(2*np.pi*70*tt)+.4*filt(rng.normal(size=n),700,'low'))*np.exp(-tt/.04),t0+i*dt,g,.3*(-1)**i)
def splash(t,g=.4,big=0):  # something falls into water: slap, spray, bubbles coming up
    n,tt=_n(1.1+.8*big); x=filt(rng.normal(size=(n,2)),[350,4200-1400*big],'band'); x/=np.abs(x).max(); add(sfx,x*((np.minimum(1,tt/.006)*np.exp(-tt/(.16+.22*big))))[:,None]+(.7*np.sin(2*np.pi*(62*tt+1.5*(1-np.exp(-30*tt))))*np.exp(-tt/.14))[:,None],t,g); bubbles(t+.2,t+.9+.6*big,9,g*.18)
def surge(t,d=1.8,g=.35):  # a wall of water: swells, breaks, runs out
    n,tt=_n(d+.9); u=np.minimum(1,tt/d); e=u**2*np.minimum(1,(d+.9-tt)/.9)**1.5; x=filt(rng.normal(size=(n,2)),[70,900],'band'); y=filt(rng.normal(size=(n,2)),[900,5200],'band'); x/=np.abs(x).max(); y/=np.abs(y).max(); add(sfx,(x+.35*y*u[:,None])*e[:,None],t,g)
def callw(t,d=1.9,g=.14,f=170):  # whale
    n,tt=_n(d); w=2*np.pi*np.cumsum(f*(1+.9*np.sin(np.pi*tt/d)**2+.01*np.sin(2*np.pi*6*tt)))/SR; add(sfx,_st((np.sin(w)+.35*np.sin(2*w)+.12*np.sin(3*w))*np.sin(np.pi*tt/d)**.7,.02),t,g)
FX=dict(splash=splash,surge=surge,callw=callw,shimmer=shimmer,zap=zap,spell=spell,gong=gong,tick=tick,rew=rew,growl=growl,moan=moan,glass=glass,bite=bite,popp=popp,pen=pen,page=page,choir=choir,boomx=boomx,portal=portal,warp=warp,beamx=beamx,stamp=stamp,buzz=buzz,chainx=chainx,steps=steps,bass=bass,whoosh=whoosh,drop=drop,heart=heart,bubbles=bubbles,ping=ping,bed=bed,riser=riser,birds=birds)
import os
import glob
for _f in sorted(glob.glob('fx_*.py')): exec(compile(open(_f,encoding='utf-8').read(),_f,'exec'))
_st_=json.load(open('script.json',encoding='utf-8')).get('score')
if _st_: exec(compile(open('score.py',encoding='utf-8').read(),'score.py','exec')); play(_st_)
else:
  for m in PJ['music']: dict(mystery=mystery,hopeful=hopeful,tense=tense)[m['mood']](m['from'],m['to'])
pads()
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
_l=np.sqrt(np.maximum(1e-9,sosfiltfilt(butter(1,.25/(SR/2),output='sos'),(filt(M.mean(1),150,'high')**2)))); _l/=np.sqrt((_l[:int(D*SR)-SR]**2).mean()); M=M*np.clip(_l**-.85,db(-6),db(6))[:,None]; M*=db(-24.5)/rms(M)
mix_m=M*db(-8.5); mix_s=S*PJ.get('sfx_gain',.62)*db(-5)  # script.json sfx_gain: .62 as before, .8 for a clip that lives on its effects
# keep words clear however many effects there are: while a word is spoken, effects in the speech band (300-5000 Hz) stay 8 dB or more under the voice
_b=lambda x: filt(x.mean(1),[300,5000],'band')
_e=lambda x: np.sqrt(np.maximum(1e-12,sosfiltfilt(butter(1,8/(SR/2),output='sos'),x**2)))
if PJ.get('sfx_gain'):
    lim=np.minimum(1,db(-8)*rms(_b(V),sp)/_e(_b(mix_s))); lim=sosfiltfilt(butter(1,10/(SR/2),output='sos'),lim).clip(0,1); mix_s=mix_s*lim[:,None]
v1,s1,m1=_b(V),_b(mix_s),_b(mix_m); print('speech band, while speaking: voice over effects %.1f dB, over music %.1f dB; effects level in gaps %.1f dB, voice %.1f dB'%(20*np.log10(rms(v1,sp)/rms(s1,sp)),20*np.log10(rms(v1,sp)/rms(m1,sp)),20*np.log10(rms(s1,act<.1)),20*np.log10(rms(v1,sp))))
_g=(act<.1)&(T<D-1.5); _lv=lambda x,m: 20*np.log10(rms(_b(x),m)); _u=_lv(mix_m,_g)-_lv(mix_m,sp); _q=_lv(mix_m+mix_s,_g)-_lv(mix_m+mix_s,sp); print('STEADY BED? in the pauses music is %+.1f dB and music with effects %+.1f dB against while speaking (want within 2) %s'%(_u,_q,'ok' if abs(_u)<2 and abs(_q)<2.5 else 'NOT STEADY'))
mix=V+mix_m+mix_s; fade=np.clip((D-T)/.7,0,1); mix*=fade[:,None]
print('voice vs bed during speech dB',20*np.log10(rms(V,sp)/rms(mix_m+mix_s,sp)),'gaps bed',20*np.log10(rms(mix_m+mix_s,act<.1)))
def save(n,x): 
    with wave.open(n,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
save('audio/music.wav',M/np.abs(M).max()*.9); pk=np.abs(mix).max(); print('peak',pk); np.save('audio/mix.npy',mix.astype(np.float32)); save('audio/mix.wav',mix/pk*.89)

