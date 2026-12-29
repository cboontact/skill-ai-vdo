# fx_hel.py: a fourth set of effects (clip 21): black blades, antlers, wolf, wings, chains, iron gate, brush and plaster, sea wind, gold dust, graves, lava and fire giant, crockery, tears, cave
def _e(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def nsword(t,g=.25,p=0.):  # a blade grows out of the hand: dark glass ring that bends up
    n,tt=_n(1.1); f=(310+260*(1-np.exp(-tt/.08))); w=2*np.pi*np.cumsum(f)/SR; add(sfx,(np.sin(w+1.8*np.exp(-tt/.12)*np.sin(2.41*w))*np.exp(-tt/.3)+.45*np.sin(4.17*w)*np.exp(-tt/.12)+.5*filt(rng.normal(size=n),[3000,9500],'band')*np.exp(-((tt-.05)/.03)**2)),t,g*.7,p)
def volley(t,d=1.4,g=.16,k=11):
    for i in range(k): n,tt=_n(.32); u=tt/.32; f0_=rng.uniform(1100,2300); add(sfx,filt(rng.normal(size=n),[f0_*.7,f0_*1.7],'band')*np.sin(np.pi*u)**3*1.6+.25*np.sin(2*np.pi*(f0_*1.4*tt-900*tt**2))*np.sin(np.pi*u)**2,t+i*d/k+rng.uniform(0,.04),g*rng.uniform(.6,1),rng.uniform(-.9,.9))
def antler(t,g=.3):  # horn growing: creaks that crowd together
    q=0.
    for i in range(16): n,tt=_n(.13); f=rng.uniform(240,900); add(sfx,(np.sign(np.sin(2*np.pi*f*tt))*.4+filt(rng.normal(size=n),[f,f*4],'band'))*np.exp(-tt/.018),t+q,g*rng.uniform(.4,1),rng.uniform(-.6,.6)); q+=.075*(.88**i)+.012
def hcrush(t,g=.6):  # the hammer breaks: stone, metal, thunder inside
    n,tt=_n(2.2); add(sfx,_st(np.tanh(1.5*(_e(52,tt,.34)+.8*filt(rng.normal(size=n),[100,1500],'band')*np.exp(-tt/.07)+.4*_e(417,tt,.35)+.3*_e(689,tt,.28)+.22*_e(1123,tt,.2))),.014),t,g)
    for i in range(20): n,tt=_n(.25); f=rng.uniform(500,3200); add(sfx,_e(f,tt,.04)+.7*filt(rng.normal(size=n),[f,f*2.4],'band')*np.exp(-tt/.012),t+.05+rng.uniform(0,1)**1.4*.9,g*rng.uniform(.08,.32),rng.uniform(-.9,.9))
def wgrowl(t,d=1.1,g=.3): n,tt=_n(d); u=tt/d; p=68+18*np.sin(np.pi*u)+5*filt(rng.normal(size=n),30,'low')*8; w=2*np.pi*np.cumsum(p)/SR; s=np.tanh(3*np.sin(w)+1.5*np.sin(.5*w))*(1+.7*np.sin(2*np.pi*27*tt)); add(sfx,_st((filt(s,[90,900],'band')+.4*filt(rng.normal(size=n)*np.abs(s),[500,2200],'band'))*np.sin(np.pi*u)**.6,.013),t,g)
def howl(t,g=.2): n,tt=_n(2.2); u=tt/2.2; f=250+235*np.sin(np.pi*np.minimum(1,u*1.15)**.55)**1.3; w=2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.5*tt)))/SR; add(sfx,_st((np.sin(w)+.4*np.sin(2*w)+.18*np.sin(3*w)+.06*rng.normal(size=n))*np.sin(np.pi*u)**.8,.03),t,g)
def flapw(t,k=4,g=.25):
    for i in range(k): n,tt=_n(.3); u=tt/.3; add(sfx,_st(filt(rng.normal(size=n),[130,900],'band')*np.sin(np.pi*u**.7)**3*2+.3*filt(rng.normal(size=n),[1500,4000],'band')*np.sin(np.pi*u**.7)**5,.01),t+i*.27,g*(1-.08*i))
def chainh(t,d=1.1,g=.22):
    for i in range(int(d*20)): n,tt=_n(.2); f=rng.uniform(850,2600); add(sfx,_e(f,tt,.05)+.6*_e(f*1.83,tt,.03)+.4*filt(rng.normal(size=n),[1200,5000],'band')*np.exp(-tt/.005),t+rng.uniform(0,d),g*rng.uniform(.25,1)*.7,rng.uniform(-.7,.7))
def irong(t,g=.4): n,tt=_n(2.); x=sum(a*_e(f,tt,q) for f,a,q in((97,1,.5),(163,.8,.7),(271,.6,.6),(438,.45,.45),(702,.3,.3),(1131,.2,.2))); add(sfx,_st(x*.6+1.1*filt(rng.normal(size=n),[200,3000],'band')*np.exp(-tt/.018),.012),t,g)
def hinge(t,d=1.3,g=.18): n,tt=_n(d); u=tt/d; p=95+70*u+25*np.sin(2*np.pi*2.2*tt); w=2*np.pi*np.cumsum(p)/SR; s=np.maximum(0,np.sin(w))**10; add(sfx,_st(filt(s,[350,2600],'band')*2.6*np.sin(np.pi*u)**.5,.016),t,g)
def brush(t,k=4,g=.2,d=.32):
    for i in range(k): n,tt=_n(d); u=tt/d; add(sfx,filt(rng.normal(size=n),[1700,6500],'band')*np.sin(np.pi*u)**1.4*(.6+.4*np.sin(2*np.pi*38*tt)),t+i*d*.95,g,(-.4,.4)[i%2])
def plaster(t,g=.45):
    n,tt=_n(1.9); add(sfx,_st(filt(rng.normal(size=n),[45,260],'band')*np.exp(-tt/.4)*2.4+filt(rng.normal(size=n),[300,2400],'band')*np.exp(-tt/.12),.016),t,g)
    for i in range(24): n,tt=_n(.16); f=rng.uniform(260,1500); add(sfx,filt(rng.normal(size=n),[f,f*3],'band')*np.exp(-tt/.02)*1.4,t+.1+rng.uniform(0,1.3),g*rng.uniform(.12,.5),rng.uniform(-.8,.8))
def seawind(t,d=2.6,g=.16): n,tt=_n(d); m=.5-.5*np.cos(2*np.pi*tt/d*1.5); add(sfx,_st(filt(rng.normal(size=n),[250,1300],'band')*(.35+.65*m)+.4*filt(rng.normal(size=n),[2000,6000],'band')*m**2,.03)*(np.sin(np.pi*tt/d)**.6)[:,None],t,g)
def goldd(t,d=1.6,g=.07):
    for i in range(int(d*17)): n,tt=_n(.8); f=(1661,1975.5,2489,2960,3322.4,3951)[int(rng.integers(0,6))]; add(sfx,_e(f,tt,.18)+.3*_e(f*2.76,tt,.05),t+(i/(d*17))**.8*d,g*rng.uniform(.4,1)*(1-.5*i/(d*17)),rng.uniform(-.8,.8))
def riseg(t,g=.3):  # earth opening, hands coming up
    n,tt=_n(1.6); add(sfx,_st(filt(rng.normal(size=n),[60,420],'band')*np.sin(np.pi*tt/1.6)**.7*2.2,.02),t,g*.8)
    for i in range(12): n,tt=_n(.18); f=rng.uniform(180,700); add(sfx,filt(rng.normal(size=n),[f,f*3],'band')*np.exp(-tt/.03),t+rng.uniform(.1,1.3),g*rng.uniform(.3,.9),rng.uniform(-.7,.7))
def marchd(t,k=5,g=.3,s=.27):
    for i in range(k):
        for j in range(3): n,tt=_n(.16); add(sfx,_e(105,tt,.03)+filt(rng.normal(size=n),[200,1700],'band')*np.exp(-tt/.018)+.25*_e(1900+200*j,tt,.02),t+i*s+rng.uniform(0,.03),g*.6,(-.5,0,.5)[j])
def lava(t,d=1.6,g=.24):
    for i in range(int(d*10)): n,tt=_n(.22); f=rng.uniform(70,170); add(sfx,np.sin(2*np.pi*(f*tt+f*2.2*tt**2))*np.sin(np.pi*tt/.22)**1.2+.3*filt(rng.normal(size=n),[300,1200],'band')*np.exp(-tt/.03),t+rng.uniform(0,d),g*rng.uniform(.4,1),rng.uniform(-.6,.6))
def roarf(t,d=1.7,g=.35): n,tt=_n(d); u=tt/d; p=58+34*np.sin(np.pi*u**.6); w=2*np.pi*np.cumsum(p)/SR; s=np.tanh(4*np.sin(w)+2*np.sin(1.5*w)); r=rng.normal(size=n); add(sfx,_st((filt(s,[70,700],'band')+.6*filt(r*np.abs(s),[250,1800],'band')+.35*filt(r,[1800,6000],'band')*u)*np.minimum(1,tt/.12)*(1-u)**.5,.02),t,g)
def worldend(t,g=.65): n,tt=_n(3.2); f=30+44*np.exp(-tt/.16); add(sfx,_st(np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.8)+1.3*filt(rng.normal(size=n),[50,700],'band')*np.exp(-tt/.5)+.5*filt(rng.normal(size=n),[700,5000],'band')*np.exp(-tt/.16)),.02),t,g)
def thrust(t,d=2.2,g=.16): n,tt=_n(d); add(sfx,_st((filt(rng.normal(size=n),[90,600],'band')*1.6+.5*np.sin(2*np.pi*82.4*tt+2*np.sin(2*np.pi*41.2*tt)))*np.sin(np.pi*tt/d)**1.1,.02),t,g)
def pageo(t,g=.3): n,tt=_n(.7); add(sfx,_st(filt(rng.normal(size=n),[600,4800],'band')*(np.exp(-((tt-.16)/.08)**2)+.8*np.exp(-((tt-.42)/.05)**2)),.012),t,g); n,tt=_n(.3); add(sfx,_e(120,tt,.05)+.5*filt(rng.normal(size=n),[200,1500],'band')*np.exp(-tt/.02),t+.02,g*.8)
def coil(t,d=1.7,g=.2): n,tt=_n(d); u=tt/d; add(sfx,_st((filt(rng.normal(size=n),[2600,8500],'band')*(.5+.5*np.sin(2*np.pi*(9+5*u)*tt))**2*.8+.8*np.sin(2*np.pi*(52*tt+6*np.sin(2*np.pi*.9*tt)))) *np.sin(np.pi*u)**.8,.02),t,g)
def dish(t,g=.25): n,tt=_n(1.2); add(sfx,_st(sum(a*_e(f,tt,q) for f,a,q in((873,1,.22),(2190,.8,.16),(3740,.5,.1),(5600,.25,.05)))+.5*filt(rng.normal(size=n),[1500,6000],'band')*np.exp(-tt/.004),.006),t,g*.6)
def whet(t,g=.18): n,tt=_n(.6); u=tt/.6; add(sfx,_st((filt(rng.normal(size=n),[3200,9500],'band')+.4*np.sin(2*np.pi*(2700*tt+700*tt**2)))*np.sin(np.pi*u**1.4)**1.3,.008),t,g)
def woodb(t,g=.28):
    for q,f in((0,190),(.17,150)): n,tt=_n(.3); add(sfx,_e(f,tt,.05)+.6*_e(f*2.7,tt,.03)+.6*filt(rng.normal(size=n),[250,1600],'band')*np.exp(-tt/.014),t+q,g)
def tears(t,d=1.8,g=.13):
    for i in range(int(d*8)): n,tt=_n(.3); f=rng.uniform(700,1700); add(sfx,_st(np.sin(2*np.pi*(f*tt+f*2.*tt**2))*np.exp(-tt/.035),.018),t+rng.uniform(0,d),g*rng.uniform(.4,1))
def cavev(t,d=1.8,g=.16): g*=1.7; n,tt=_n(d); o=[]; r=rng.normal(size=(n,2)); add(sfx,(filt(r,[90,260],'band')*2+.5*filt(r,[420,520],'band')*2)*(np.sin(np.pi*tt/d)**1.1)[:,None],t,g)
def gustf(t,d=1.7,g=.26): g*=5; n,tt=_n(d); u=tt/d; r=rng.normal(size=(n,2)); add(sfx,(filt(r,[180,700],'band')*(1-u)[:,None]+filt(r,[600,1900],'band')*u[:,None])*((u**.8*(1-u)**.25)*(.7+.3*np.sin(2*np.pi*6*tt)))[:,None]*1.8,t,g)
def deadb(t,g=.24): n,tt=_n(3.); add(sfx,_st(sum(a*_e(f,tt,q) for f,a,q in((103.8,1,1.1),(207.6,.7,.9),(246.9,.6,.8),(311.1,.4,.6),(415.3,.35,.5),(563,.2,.3)))+.3*filt(rng.normal(size=n),[800,4000],'band')*np.exp(-tt/.006),.015),t,g*.6)
def shieldk(t,g=.35,p=0.): n,tt=_n(.6); add(sfx,sum(a*_e(f,tt,q) for f,a,q in((343,1,.12),(811,.8,.1),(1467,.6,.08),(2543,.35,.05)))+.9*filt(rng.normal(size=n),[400,4000],'band')*np.exp(-tt/.01),t,g*.6,p)
FX.update({f.__name__:f for f in (nsword,volley,antler,hcrush,wgrowl,howl,flapw,chainh,irong,hinge,brush,plaster,seawind,goldd,riseg,marchd,lava,roarf,worldend,thrust,pageo,coil,dish,whet,woodb,tears,cavev,gustf,deadb,shieldk)})
