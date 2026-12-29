# fx_saga.py: a second set of effects (clip 19), all different from the first set: war drum, horn, steel, ice, wind, horse, magic, crowd, cell, film, wood
def sagadrum(t,g=.6): n,tt=_n(1.4); f=62+30*np.exp(-tt/.04); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.32)+.5*np.sin(2*np.pi*np.cumsum(f*1.59)/SR)*np.exp(-tt/.13)+.7*filt(rng.normal(size=n),[90,900],'band')*np.exp(-tt/.035); add(sfx,_st(np.tanh(1.3*x),.009),t,g)
def warhorn(t,d=1.4,g=.2,f=110):
    n,tt=_n(d); p=f*(1-.11*np.exp(-tt/.12)+.004*np.sin(2*np.pi*4.5*tt)); w=2*np.pi*np.cumsum(p)/SR; b=np.minimum(1,tt/.3); x=sum(np.sin(h*w+h)*np.exp(-h*(.75-.45*b)) for h in range(1,13)); add(sfx,_st(x/1.5*np.minimum(1,tt/.09)*np.minimum(1,(d-tt)/.35),.021),t,g)
def clang(t,g=.25,f=640,pan=0.): n,tt=_n(1.3); add(sfx,sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/q) for r,a,q in((1,.7,.4),(1.47,1,.3),(2.09,.8,.24),(2.56,.6,.2),(3.87,.5,.1),(5.2,.3,.06)))+.5*filt(rng.normal(size=n),[2500,9000],'band')*np.exp(-tt/.006),t,g*.5,pan)
def blade(t,g=.2): n,tt=_n(.75); u=tt/.75; f=2600+2300*u**.6; w=2*np.pi*np.cumsum(f)/SR; add(sfx,_st((np.sin(w)+.7*np.sin(1.34*w)+.4*filt(rng.normal(size=n),[4000,11000],'band'))*np.minimum(1,tt/.05)*np.exp(-tt/.22),.006),t,g*.5)
def icecrack(t,g=.4,k=9):
    for i in range(k): n,tt=_n(.22); f=rng.uniform(900,3800); add(sfx,(filt(rng.normal(size=n),[f*.7,min(11000,f*2)],'band')*np.exp(-tt/.012)*1.6+np.sin(2*np.pi*(f*tt-f*1.2*tt**2))*np.exp(-tt/.02)),t+(i/k)**1.7*.6+rng.uniform(0,.02),g*rng.uniform(.35,1)*(1-.5*i/k),rng.uniform(-.7,.7))
    n,tt=_n(.6); add(sfx,filt(rng.normal(size=n),260,'low')*np.exp(-tt/.12)*3,t,g*.5)
def wind(t,d=2.,g=.2):
    n,tt=_n(d); o=[]
    for c in(0,1): r=filt(rng.normal(size=n),[250,2400],'band'); m=.5+.5*np.sin(2*np.pi*(.55*tt+.3*c)+1.3*np.sin(2*np.pi*.31*tt)); o.append((filt(r,[300,700],'band')*(1-m)+filt(r,[900,1500],'band')*m*1.3)*(.45+.55*m))
    add(sfx,np.stack(o,1)*(np.minimum(1,tt/.5)*np.minimum(1,(d-tt)/.6))[:,None],t,g*2.2)
def gallop(t,d=1.4,g=.3):
    k=0
    while k*.36<d:
        for j,q in enumerate((0,.09,.18)): n,tt=_n(.12); add(sfx,(np.sin(2*np.pi*(210-40*j)*tt)*np.exp(-tt/.018)+.8*filt(rng.normal(size=n),[250,1500],'band')*np.exp(-tt/.014)),t+k*.36+q,g*(.7,.8,1)[j],-.5+1.*k*.36/d)
        k+=1
def neigh(t,g=.2):
    d=1.15; n,tt=_n(d); u=tt/d; f=(620+620*np.exp(-((u-.18)/.14)**2)-330*u)*(1+.07*np.sin(2*np.pi*(13-3*u)*tt)); w=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*w)/h**.9 for h in range(1,8)); add(sfx,_st(filt(np.tanh(x)+.25*filt(rng.normal(size=n),[1200,5000],'band'),[500,4200],'band')*np.minimum(1,tt/.05)*(1-u)**.7),t,g)
def seidr(t,d=1.2,g=.16,up=1):  # Loki's magic: two warbling glass tones circling each other
    n,tt=_n(d); u=tt/d; u2=u if up else 1-u; o=[]
    for c in(0,1): f=(330 if c else 440)*2**(1.1*u2+.09*np.sin(2*np.pi*(5+5*u)*tt+c*2)); w=2*np.pi*np.cumsum(f)/SR; o.append(np.sin(w+2.2*np.sin(1.5*w)*(1-u))*(.65+.35*np.sin(2*np.pi*1.7*tt+c*3.1)))
    add(sfx,np.stack(o,1)*(np.sin(np.pi*np.minimum(1,u))**.7)[:,None],t,g)
def revcym(te,d=1.,g=.16): n,tt=_n(d); x=sum(np.sin(2*np.pi*f*tt+p) for f,p in zip(rng.uniform(2100,8800,24),rng.uniform(0,6,24)))/6+.7*filt(rng.normal(size=n),[3500,11000],'band'); add(sfx,_st(x*(tt/d)**3.2*np.minimum(1,(d-tt)/.012)),te-d,g*.6)
def gaspx(t,g=.2):
    for i in range(9): d=rng.uniform(.35,.55); n,tt=_n(d); u=tt/d; f=rng.uniform(700,1250); r=rng.normal(size=n); add(sfx,(filt(r,[f*.8,f*1.3],'band')+.6*filt(r,[2300,3600],'band'))*np.sin(np.pi*u**.6)**1.4,t+rng.uniform(0,.12),g*.8,rng.uniform(-.8,.8))
def applause(t,d=1.8,g=.18):
    g*=1.6
    for i in range(int(d*75)): q=rng.uniform(0,d); n,tt=_n(.05); c=rng.uniform(900,1900); add(sfx,filt(rng.normal(size=n),[c*.7,c*1.8],'band')*np.exp(-tt/.008),t+q,g*rng.uniform(.3,1)*min(1,q/.3+.2,(d-q)/.5+.05),rng.uniform(-.9,.9))
def slam(t,g=.5): n,tt=_n(1.6); x=np.sin(2*np.pi*88*tt)*np.exp(-tt/.14)+.8*filt(rng.normal(size=n),[150,2200],'band')*np.exp(-tt/.03)+sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt/q) for f,a,q in((213,.5,.4),(347,.4,.5),(561,.3,.35),(918,.2,.2))); add(sfx,_st(np.tanh(x),.02),t,g*.8); n,tt=_n(.08); add(sfx,filt(rng.normal(size=n),[1800,6000],'band')*np.exp(-tt/.01),t+.17,g*.7)
def chitter(t,d=1.,g=.16):
    q=0.
    while q<d: k=rng.uniform(.018,.05); n,tt=_n(.04); f=rng.uniform(900,2300); add(sfx,np.sign(np.sin(2*np.pi*f*tt))*np.sin(2*np.pi*f*.37*tt)*np.exp(-tt/.009),t+q,g*rng.uniform(.4,1),.7*np.sin(q*9)); q+=k
def filmx(t,d=1.6,g=.1):
    g*=2.6
    for i in range(int(d*20)): n,tt=_n(.035); add(sfx,filt(rng.normal(size=n),[1300,5200] if i%2 else [500,2500],'band')*np.exp(-tt/.005),t+i*.05,g*min(1,i*.2+.2,(d*20-i)*.2),.25)
def snapj(t,g=.45):
    for q,a in((0,1),(.16,.55)): n,tt=_n(.16); add(sfx,(filt(rng.normal(size=n),[500,3800],'band')*np.exp(-tt/.007)*1.5+np.sin(2*np.pi*(260*tt-500*tt**2))*np.exp(-tt/.03)),t+q,g*a)
def gchime(t,g=.08,k=11,up=1):
    N=[1318.5,1479.98,1661.2,1975.5,2217.5,2637,2960,3322.4]
    for i in range(k): n,tt=_n(1.3); f=N[min(7,int(i/k*8))] if up else N[7-min(7,int(i/k*8))]; add(sfx,(np.sin(2*np.pi*f*tt)*np.exp(-tt/.4)+.4*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt/.1)),t+i*.075+rng.uniform(0,.03),g*rng.uniform(.5,1),rng.uniform(-.7,.7))
def cloth(t,g=.3): 
    n,tt=_n(.5); x=filt(rng.normal(size=n),[350,2600],'band')*(np.exp(-((tt-.1)/.05)**2)+.7*np.exp(-((tt-.26)/.045)**2)+.4*np.exp(-((tt-.39)/.03)**2)); add(sfx,_st(x,.01),t,g)
def thudx(t,g=.6,p=0.): n,tt=_n(.5); add(sfx,np.sin(2*np.pi*(95*tt-60*tt**2))*np.exp(-tt/.09)*1.2+.9*filt(rng.normal(size=n),[80,1100],'band')*np.exp(-tt/.045),t,g,p)
def creak(t,d=1.2,g=.2):  # living wood bending
    q=0.; i=0
    while q<d: n,tt=_n(.09); f=300+260*np.sin(q*2.4+1); add(sfx,(np.sin(2*np.pi*f*tt)+.7*np.sin(2*np.pi*f*2.3*tt)+.5*np.sin(2*np.pi*f*3.7*tt))*np.exp(-tt/.012),t+q,g*rng.uniform(.5,1)*min(1,q*4+.2,(d-q)*4+.1),.3*np.sin(q*3)); q+=.02+.03*abs(np.sin(q*3.1))*rng.uniform(.7,1.3); i+=1
def sbell(t,g=.16,f=554.4): n,tt=_n(2.6); add(sfx,_st(sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/q) for r,a,q in((1,1,.9),(2.0,.4,.6),(2.99,.25,.35),(4.17,.15,.18)))*np.minimum(1,tt/.004),.014),t,g)
def fieldh(t,d=1.2,g=.1): n,tt=_n(d); x=sum(np.sin(2*np.pi*f*tt+2*np.sin(2*np.pi*3*tt)) for f in(138.6,207.7,277.2,415.3))*(.7+.3*np.sin(2*np.pi*23*tt)); add(sfx,_st(x*np.minimum(1,tt/.12)*np.minimum(1,(d-tt)/.4),.018),t,g*.5)
def chalk(t0,t1,g=.14):
    q=t0
    while q<t1: k=rng.uniform(.05,.13); n,tt=_n(k); add(sfx,filt(rng.normal(size=n),[2200,6500],'band')*np.sin(np.pi*np.minimum(1,tt/k))**.4*.5+np.sin(2*np.pi*1100*tt)*np.exp(-tt/.004),q,g*rng.uniform(.5,1),.2); q+=k+rng.uniform(.03,.1)
def padbeep(t,g=.12):
    for i,f in enumerate((932,1245,1865)): n,tt=_n(.1); add(sfx,(np.sin(2*np.pi*f*tt)+.25*np.sin(2*np.pi*f*3*tt))*np.minimum(1,tt/.004)*np.minimum(1,(.1-tt)/.03),t+i*.1,g)
def thunder(t,g=.5):
    n,tt=_n(2.4); w=rng.normal(size=(n,2)); m=np.clip(filt(rng.normal(size=n),14,'low')*60,-.3,1.4)+.6; add(sfx,(filt(w,[60,420],'band')*5*(m*np.exp(-tt/.7))[:,None]+filt(w,[900,6000],'band')*(np.exp(-tt/.05)*(1+m))[:,None]),t,g*.45)
def drip(t,g=.2,f=900): n,tt=_n(.4); add(sfx,_st(np.sin(2*np.pi*(f*tt+f*2.4*tt**2))*np.exp(-tt/.045),.03),t,g)
def twang(t,g=.2,f=138.6,up=1): n,tt=_n(1.4); p=f*(1+.02*np.exp(-tt/.1)*np.sin(2*np.pi*22*tt)); w=2*np.pi*np.cumsum(p)/SR; add(sfx,_st(sum(np.sin(h*w)*np.exp(-tt*(1.5+.8*h))/h**.6 for h in range(1,14))*.4,.012),t,g)
def breathx(t,d=1.,g=.16): n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[400,1800],'band')*np.sin(np.pi*tt/d)**2),t,g)
def ropes(t,d=.9,g=.2):  # many threads pulled tight, climbing
    for i in range(10): twang(t+i*d/10,g*(.4+.06*i),110*2**(i*2/12.),1)
FX.update({f.__name__:f for f in (sagadrum,warhorn,clang,blade,icecrack,wind,gallop,neigh,seidr,revcym,gaspx,applause,slam,chitter,filmx,snapj,gchime,cloth,thudx,creak,sbell,fieldh,chalk,padbeep,thunder,drip,twang,breathx,ropes)})
