# fx_titan.py: a third set of effects (clip 20): finger snap, stones locking, glove motor, ash, giant steps, ship, rubble, balance, crickets, forge, clock backwards, reactor dying
def _s(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def fsnap(t,g=.6):  # a finger snap in a huge hall
    n,tt=_n(1.8); c=filt(rng.normal(size=n),[1100,4200],'band')*np.exp(-tt/.007)*2.2+_s(1650,tt,.012)+.5*_s(820,tt,.018); add(sfx,_st(c,.004),t,g)
    n,tt=_n(1.8); w=rng.normal(size=(n,2)); add(sfx,filt(w,[500,3600],'band')*(np.exp(-tt/.38)*np.minimum(1,tt/.02))[:,None],t+.015,g*.32)
def subhit(t,g=.6): n,tt=_n(1.7); f=38+46*np.exp(-tt/.09); add(sfx,_st(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.42)+.3*filt(rng.normal(size=n),[60,320],'band')*np.exp(-tt/.12)),.012),t,g)
def gemset(t,i=0,g=.2):  # a stone locks: click of metal, then its own note
    f=(311.1,370,415.3,466.2,554.4,622.3)[i]; n,tt=_n(.12); add(sfx,filt(rng.normal(size=n),[1800,7000],'band')*np.exp(-tt/.005)*1.6+_s(2300,tt,.01),t,g)
    n,tt=_n(1.5); add(sfx,_st((_s(f,tt,.6)+.55*_s(f*2.003,tt,.4)+.3*_s(f*3.01,tt,.22)+.16*_s(f*5.02,tt,.1))*np.minimum(1,tt/.012),.013),t+.05,g*.8)
def servo(t,d=.5,g=.14): n,tt=_n(d); u=tt/d; f=150+240*np.sin(np.pi*u)**.6; w=2*np.pi*np.cumsum(f)/SR; add(sfx,_st(filt(np.sign(np.sin(w))*.5+np.sin(3*w)*.3+.2*rng.normal(size=n),[300,2600],'band')*np.sin(np.pi*u)**.4,.006),t,g); n,tt=_n(.08); add(sfx,filt(rng.normal(size=n),[900,5000],'band')*np.exp(-tt/.008),t+d-.02,g*2)
def ashx(t,d=1.6,g=.2):  # thousands of dry grains drifting away
    n,tt=_n(d); u=tt/d; o=[]
    for c in(0,1): r=np.abs(rng.normal(size=n)); r=np.where(rng.uniform(size=n)<.02,rng.normal(size=n)*4,0); o.append(filt(r,[2200,9000],'band')*1.4+.5*filt(rng.normal(size=n),[900,3200],'band'))
    add(sfx,np.stack(o,1)*(np.sin(np.pi*u**.55)**1.5)[:,None],t,g)
def giant(t,g=.5,p=0.): n,tt=_n(.9); add(sfx,_s(46,tt,.16)*1.2+_s(71,tt,.09)*.7+filt(rng.normal(size=n),[70,600],'band')*np.exp(-tt/.05)+.35*filt(rng.normal(size=n),[1500,5000],'band')*np.exp(-tt/.012),t,g,p)
def shipd(t,d=1.8,g=.2):
    n,tt=_n(d); u=tt/d; w=2*np.pi*tt; x=sum(np.sin(w*f+3*np.sin(w*.7+f))/(1+i*.4) for i,f in enumerate((58.3,87.4,116.9,233.5))); add(sfx,_st((np.tanh(x)+.6*filt(rng.normal(size=n),[120,700],'band'))*np.sin(np.pi*u)**1.2,.018),t,g)
def crumble(t,d=1.4,g=.35):
    g*=1.7
    for i in range(int(d*17)): q=d*(i/(d*17))**1.25; n,tt=_n(.3); f=rng.uniform(110,520); add(sfx,filt(rng.normal(size=n),[f,f*4.5],'band')*np.exp(-tt/rng.uniform(.015,.06)),t+q,g*rng.uniform(.3,1)*(1-.6*q/d),rng.uniform(-.8,.8))
    n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[40,170],'band')*np.sin(np.pi*tt/d)**.8*1.6,.01),t,g)
def balance(t,g=.12): n,tt=_n(1.6); add(sfx,_st(sum(a*np.sin(2*np.pi*f*tt+.8*np.sin(2*np.pi*6.5*tt)*np.exp(-tt/.5))*np.exp(-tt/q) for f,a,q in((1245,1,.7),(3370,.4,.3),(6590,.15,.12))),.008),t,g)
def cricket(t,d=2.,g=.05):
    for q0,f,p in((0,4350,-.6),(.23,4780,.6)):
        q=q0
        while q<d-.2:
            for k in range(3): n,tt=_n(.03); add(sfx,np.sin(2*np.pi*f*tt)*np.sin(np.pi*tt/.03),t+q+k*.042,g*min(1,(d-q)/.5),p)
            q+=.46
def grass(t,d=2.,g=.12): n,tt=_n(d); m=.5+.5*np.sin(2*np.pi*.6*tt-1.4); add(sfx,_st(filt(rng.normal(size=n),[1400,5200],'band')*m**2*np.sin(np.pi*tt/d),.02),t,g)
def murmur(t,d=1.2,g=.2):
    for i in range(16): e=rng.uniform(.12,.28); n,tt=_n(e); p=rng.choice([105,125,150,190,220]); w=2*np.pi*p*tt*(1+.06*np.sin(9*tt)); s=sum(np.sin(h*w)/h for h in range(1,16)); f=rng.uniform(420,900); add(sfx,(filt(s,[f*.75,f*1.35],'band')+.4*filt(s,[1500,2500],'band'))*np.sin(np.pi*tt/e)**.8,t+rng.uniform(0,max(.05,d-e)),g*rng.uniform(.5,1),rng.uniform(-.8,.8))
def forgeh(t,g=.35,p=0.): n,tt=_n(1.); add(sfx,(sum(a*_s(f,tt,q) for f,a,q in((523,.6,.2),(1187,1,.28),(1933,.7,.2),(3071,.5,.12)))+1.2*filt(rng.normal(size=n),[600,5000],'band')*np.exp(-tt/.012)+_s(120,tt,.06)),t,g*.6,p)
def steam(t,d=1.2,g=.2): g*=1.6; n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[2600,10000],'band')*np.minimum(1,tt/.03)*np.exp(-tt/(d*.33)),.01),t,g)
def shardx(t,g=.3,k=22):
    n,tt=_n(.2); add(sfx,filt(rng.normal(size=n),[1500,9000],'band')*np.exp(-tt/.02)*1.8,t,g)
    for i in range(k): n,tt=_n(.4); f=rng.uniform(1900,7200); add(sfx,_s(f,tt,rng.uniform(.03,.12)),t+rng.uniform(0,.55)**1.3,g*rng.uniform(.15,.5),rng.uniform(-.8,.8))
def heartb(t,k=2,g=.5,gap=.85):
    for i in range(k):
        for q,a in((0,1),(.2,.7)): n,tt=_n(.3); add(sfx,_s(58-6*q,tt,.07)+.4*_s(112,tt,.04),t+i*gap+q,g*a)
def clockb(t,d=1.4,g=.2):  # ticks sucked backwards, faster and faster
    q=0.; s=.24
    while q<d: n,tt=_n(.13); r=(filt(rng.normal(size=n),[1200,6000],'band')*.8+np.sin(2*np.pi*1450*tt))*np.exp(-(.13-tt)/.028); add(sfx,r,t+q,g*(.6+.4*q/d),.5*(-1)**int(q*9)); q+=s; s=max(.055,s*.87)
    n,tt=_n(d); f=880*2**(-1.2*tt/d); add(sfx,_st(np.sin(2*np.pi*np.cumsum(f)/SR+1.5*np.sin(2*np.pi*7*tt))*(tt/d)**1.6*np.minimum(1,(d-tt)/.04),.01),t,g*.5)
def axecut(t,g=.5): n,tt=_n(.35); u=tt/.35; add(sfx,_st(filt(rng.normal(size=n),[500,3200],'band')*np.sin(np.pi*u)**2*(1+u),.006),t-.24,g*.8); n,tt=_n(.8); add(sfx,_s(74,tt,.13)*1.3+filt(rng.normal(size=n),[200,2600],'band')*np.exp(-tt/.03)*1.3+.35*_s(930,tt,.3)+.25*_s(1510,tt,.22),t,g)
def zapx(t,g=.3,k=5):
    for i in range(k): n,tt=_n(.16); add(sfx,filt(np.sign(np.sin(2*np.pi*(110+rng.uniform(0,60))*tt))*rng.normal(size=n),[900,8000],'band')*np.exp(-tt/.035),t+i*.075+rng.uniform(0,.03),g*rng.uniform(.5,1),rng.uniform(-.7,.7))
def ringsp(t,d=1.2,g=.18): g*=2.4; n,tt=_n(d); m=.5+.5*np.sign(np.sin(2*np.pi*(14+16*tt/d)*tt)); add(sfx,_st((filt(rng.normal(size=n),[3000,9500],'band')*(.4+.6*m)+.5*filt(rng.normal(size=n),[300,900],'band'))*np.sin(np.pi*tt/d)**.8,.012),t,g)
def powerdn(t,d=2.,g=.25): n,tt=_n(d); u=tt/d; f=620*2**(-3.2*u**1.3); w=2*np.pi*np.cumsum(f)/SR; add(sfx,_st((np.sin(w)+.5*np.sin(2.01*w)+.25*np.sin(3*w))*(1-u)**1.1*np.minimum(1,tt/.03)*(1-.3*u*(np.sin(2*np.pi*11*tt)>.2)),.009),t,g)
def paper(t,d=.55,g=.3): n,tt=_n(d); e=np.clip(filt(rng.normal(size=n),60,'low')*18,0,2); add(sfx,_st(filt(rng.normal(size=n),[900,7000],'band')*(.3+e)*np.sin(np.pi*(tt/d)**.7),.01),t,g)
def popb(t,g=.25,f=420,p=0.): n,tt=_n(.14); add(sfx,np.sin(2*np.pi*(f*tt+f*3.5*tt**2))*np.sin(np.pi*np.minimum(1,tt/.1))*(tt<.1),t,g,p)
def countx(t,d=.8,g=.12):
    g*=2.4
    for i in range(int(d*22)): n,tt=_n(.03); add(sfx,_s(1900+i*22,tt,.006)+.4*filt(rng.normal(size=n),[2500,7000],'band')*np.exp(-tt/.003),t+i/22,g,.4*(-1)**i)
def heartp(t,g=.14,k=3):
    for i in range(k): n,tt=_n(.9); f=(740,932.3,1108.7,1480)[i%4]; add(sfx,_st(_s(f,tt,.3)+.3*_s(f*4,tt,.05),.01),t+i*.1,g)
def wahw(t,g=.16):  # muted horn, disappointed
    for q,f,d in((0,233.1,.26),(.3,220,.26),(.6,207.7,.7)): n,tt=_n(d); p=f*(1+.012*np.sin(2*np.pi*6*tt)*np.minimum(1,tt/.3)); w=2*np.pi*np.cumsum(p)/SR; m=.5-.5*np.cos(2*np.pi*np.minimum(1,tt/.3)); s=sum(np.sin(h*w)*h**-.6 for h in range(1,14)); add(sfx,(filt(s,[350,900],'band')*(1-m)+filt(s,[900,2100],'band')*m)*np.minimum(1,tt/.03)*np.minimum(1,(d-tt)/.08),t+q,g)
def bones(t,g=.25,k=9):
    for i in range(k): n,tt=_n(.1); f=rng.uniform(700,1900); add(sfx,_s(f,tt,.014)+.6*_s(f*2.3,tt,.007),t+i*.055+rng.uniform(0,.02),g*rng.uniform(.4,1),rng.uniform(-.5,.5))
def ghostv(t,d=1.8,g=.12): 
    n,tt=_n(d); o=[]
    for c in(0,1): w=2*np.pi*(311.1*(1+c*.004))*tt+2.5*np.sin(2*np.pi*.6*tt); s=sum(np.sin(h*w+h*c) for h in range(1,12)); o.append(filt(s,[500,900],'band')+.5*filt(s,[1000,1500],'band')+.5*filt(rng.normal(size=n),[1200,3000],'band'))
    add(sfx,np.stack(o,1)*(np.sin(np.pi*tt/d)**1.4)[:,None],t,g)
def fallw(t,d=1.2,g=.25): g*=7; n,tt=_n(d); u=tt/d; o=[filt(rng.normal(size=n),[250,900],'band')*(1-u)+filt(rng.normal(size=n),[900,2600],'band')*u for c in(0,1)]; add(sfx,np.stack(o,1)*(u**.6*np.minimum(1,(d-tt)/.1)*(.6+.4*np.sin(2*np.pi*(9+8*u)*tt)))[:,None],t,g)
def coinx(t,g=.18,k=4):
    for i in range(k): n,tt=_n(.6); f=rng.uniform(2900,3900); add(sfx,_s(f,tt,.14)+.7*_s(f*1.58,tt,.1),t+i*.11+rng.uniform(0,.03),g*rng.uniform(.5,1),rng.uniform(-.4,.4))
FX.update({f.__name__:f for f in (fsnap,subhit,gemset,servo,ashx,giant,shipd,crumble,balance,cricket,grass,murmur,forgeh,steam,shardx,heartb,clockb,axecut,zapx,ringsp,powerdn,paper,popb,countx,heartp,wahw,bones,ghostv,fallw,coinx)})
