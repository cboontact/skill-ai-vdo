# fx_river.py: a ninth set of effects (clip 26, Chinese sword story): umbrella, blades, rain, poison, strings, kitchen, palm force, white hair, horses
def _s2(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def _hs(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _r(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def _wh(d,p): return 2*np.pi*np.cumsum(p*np.ones(int(d*SR)))/SR
def _ring(n,tt,fs,q,s=.35): return sum(a*_r(f,tt,q*(1-s*i/len(fs))) for i,(f,a) in enumerate(fs))
def papr(t,d=2.4,g=.2):  # rain drumming on oiled paper
    for i in range(int(d*26)): n,tt=_n(.05); f=rng.uniform(340,900); add(sfx,np.sin(2*np.pi*f*tt)*np.exp(-tt/.008)+_hs(n,900,3600)*np.exp(-tt/.004)*.8,t+rng.uniform(0,d),g*rng.uniform(.3,1),rng.uniform(-.7,.7))
def umbop(t,g=.5):  # ribs click, paper snaps tight
    for i in range(6): n,tt=_n(.03); add(sfx,_hs(n,1200,4200)*np.exp(-tt/.005),t+i*.022,g*.45,(-.3,.3)[i%2])
    n,tt=_n(.7); add(sfx,_st(_hs(n,160,1700)*np.exp(-tt/.06)*1.7+np.sin(_wh(.7,90+150*np.exp(-tt/.04)))*np.exp(-tt/.09)+_hs(n,2000,6000)*np.exp(-tt/.02)*.5,.01),t+.13,g)
def twirl(t,d=1.,g=.2): n,tt=_n(d); e=np.sin(np.pi*tt/d); add(sfx,_st(_hs(n,400,2400)*e*(.35+.65*np.maximum(0,np.sin(2*np.pi*(5+5*tt/d)*tt))**2)*1.5,.014),t,g)
def swout(t,g=.34):  # a straight sword leaves its scabbard
    n,tt=_n(1.6); u=np.minimum(1,tt/.36); sc=_hs(n,2200,7000)*u**1.4*(tt<.36); add(sfx,_st(sc*1.1+np.where(tt>.33,_ring(n,np.maximum(0,tt-.33),((1480,.6),(2210,.5),(3340,.35),(4870,.2)),.45),0),.01),t,g*.7)
def bfan(t,k=18,g=.22,s=.028):  # many small blades spreading like a fan
    for i in range(k): n,tt=_n(.5); f=1250*2**(((0,2,4,7,9)[i%5]+12*(i//9))/12); add(sfx,_r(f,tt,.12)+.5*_r(f*2.42,tt,.07)+_hs(n,3000,8000)*np.exp(-tt/.006)*.6,t+i*s,g*(.6+.4*rng.random()),-.7+1.4*i/k)
def swhit(t,g=.42,p=0.,k=0):  # sword on dagger
    n,tt=_n(1.3); b=(1,1.13,.89)[k%3]; add(sfx,_st(_hs(n,900,6000)*np.exp(-tt/.007)*1.3+_ring(n,tt,((930*b,.8),(1710*b,.7),(2630*b,.6),(4090*b,.35),(5400*b,.2)),.22),.008),t,g*.75)
def wswp(t,g=.34,d=.4): n,tt=_n(d); u=tt/d; add(sfx,_st(_hs(n,500,2600)*np.sin(np.pi*u)**3*1.6+_hs(n,2600,7000)*np.sin(np.pi*u)**6*.7,.014),t,g)
def tumbl(t,g=.3):
    for q,a in((0,1),(.11,.55),(.2,.3)): n,tt=_n(.3); add(sfx,_st(np.sin(_wh(.3,62+60*np.exp(-tt/.02)))*np.exp(-tt/.06)+_hs(n,150,1300)*np.exp(-tt/.025)*1.1,.008),t+q,g*a)
def klap(t,k=5,g=.3,s=.16):  # wooden clappers of the opera, faster and faster
    x=0
    for i in range(k): n,tt=_n(.14); add(sfx,_r(1080,tt,.02)+.7*_r(1730,tt,.013)+_hs(n,900,4000)*np.exp(-tt/.004),t+x,g*(.6+.4*i/k),(-.15,.15)[i%2]); x+=s*.84**i
def opgng(t,g=.34):  # small opera gong whose note bends upward
    n,tt=_n(1.6); w=_wh(1.6,430*(1+.13*(1-np.exp(-tt/.12)))); add(sfx,_st((np.sin(w)+.6*np.sin(2.31*w+1)+.45*np.sin(3.67*w)+.25*np.sin(5.2*w))*np.exp(-tt/.34)+_hs(n,1500,6000)*np.exp(-tt/.012)*.6,.012),t,g*.6)
def rivr(t,d=3.,g=.16): n,tt=_n(d); add(sfx,_st(_hs(n,180,1100)*np.sin(np.pi*tt/d)**.7*(.6+.4*np.sin(2*np.pi*.8*tt+np.sin(5*tt)))*1.4+_hs(n,1100,3400)*np.sin(np.pi*tt/d)*(.3+.3*np.sin(2*np.pi*1.7*tt)),.03),t,g)
def shstp(t,k=6,g=.2,s=.15):  # soft shoes landing on tiles
    for i in range(k): n,tt=_n(.1); add(sfx,_hs(n,300,1700)*np.exp(-tt/.014)*1.2+_r(170,tt,.02),t+i*s,g*(.7+.3*(i%2)),(-.5,.5)[i%2])
def bldr(t,g=.4,f=66):  # big skin drum
    n,tt=_n(1.3); add(sfx,_st(np.sin(_wh(1.3,f+55*np.exp(-tt/.03)))*np.exp(-tt/.26)+.6*_r(f*1.59,tt,.12)+.4*_r(f*2.7,tt,.07)+_hs(n,300,1800)*np.exp(-tt/.012)*.8,.012),t,g)
def drumr(t,d=1.2,g=.3):  # roll that swells to a blow
    k=int(d*17)
    for i in range(k): n,tt=_n(.3); add(sfx,_r(118,tt,.05)+.5*_r(212,tt,.03)+_hs(n,350,1700)*np.exp(-tt/.012)*.7,t+i*d/k,g*(.2+.8*(i/k)**1.6),(-.25,.25)[i%2])
    bldr(t+d,g*1.4,72)
def brnh(t,d=2.4,g=.2):  # houses on fire
    n,tt=_n(d); e=np.minimum(1,tt/.4)*np.minimum(1,(d-tt)/.5); add(sfx,_st(_hs(n,120,900)*e*(.7+.3*np.sin(2*np.pi*6.3*tt+3*np.sin(4*tt)))*1.4,.02),t,g)
    for i in range(int(d*11)): n,tt=_n(.04); add(sfx,_hs(n,1200,5500)*np.exp(-tt/.004),t+rng.uniform(.1,d),g*rng.uniform(.4,1.6),rng.uniform(-.7,.7))
def dropb(t,g=.3):  # two blades thrown to the ground
    for i,(q,f) in enumerate(((0,1390),(.09,1860),(.21,1520),(.29,2050),(.36,1700))): n,tt=_n(.5); add(sfx,_r(f,tt,.08)+.6*_r(f*2.7,tt,.05)+_hs(n,600,3000)*np.exp(-tt/.008),t+q,g*(1-.17*i),(-.3,.3)[i%2])
def dawnb(t,g=.2):  # light over the river: five notes opening upwards
    for i,m in enumerate((67,71,74,79,83)): n,tt=_n(2.2); f=440*2**((m-69)/12); add(sfx,_st((np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.4))*np.minimum(1,tt/.05)*np.exp(-tt/.7),.014),t+i*.13,g*.75)
def psnb(t,d=1.8,g=.24):  # poison boiling
    for i in range(int(d*12)): n,tt=_n(.12); f=rng.uniform(210,620); add(sfx,np.sin(2*np.pi*(f*tt+f*2.6*tt**2))*np.sin(np.pi*tt/.12)**1.5,t+rng.uniform(0,d),g*rng.uniform(.4,1.2),rng.uniform(-.5,.5))
    n,tt=_n(d); add(sfx,_st(_hs(n,1800,5200)*np.sin(np.pi*tt/d)*.3,.02),t,g)
def drgn(t,d=2.2,g=.26):  # the dragon sword wakes: a hum that opens, with a far roar under it
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u**.8)**1.1; w=_wh(d,98*(1+.12*np.sin(np.pi*u))); add(sfx,_st((np.tanh(2.2*np.sin(w+1.4*np.sin(.5*w)))*.5+_hs(n,250,900)*.7*(.6+.4*np.sin(2*np.pi*21*tt))+.35*np.sin(6.02*w)*u+.25*np.sin(9.01*w)*u)*e,.02),t,g)
def hush1(t,g=.24):  # two friends face each other: one low string, plucked and bent
    n,tt=_n(2.6); w=_wh(2.6,82.4*2**(np.sin(np.pi*np.minimum(1,tt/1.2))*1.5/12)); add(sfx,_st(sum(a*np.sin(k*w)*np.exp(-tt/q) for k,a,q in((1,.7,1.),(2,.7,.8),(3,.5,.5),(4,.35,.4),(6,.2,.25),(9,.1,.12))),.012),t,g)
def gourd1(t,g=.24):
    for i in range(3): n,tt=_n(.16); u=tt/.16; add(sfx,np.sin(_wh(.16,420+260*np.sin(np.pi*u)*(1+.2*i)))*np.sin(np.pi*u)*.8+_hs(n,500,1800)*np.sin(np.pi*u)**2*.6,t+i*.15,g*(1-.2*i),(-.2,.2)[i%2])
def mdive(t,d=1.8,g=.24):  # sinking into somebody's mind
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u); add(sfx,_st(sum(np.sin(_wh(d,f*2**(-1.1*u))+2*np.sin(2*np.pi*3*tt))*a for f,a in((880,.5),(1108,.4),(1319,.35),(440,.5)))*e*.6+_hs(n,300,1500)*e*(.5+.5*np.sin(2*np.pi*4*tt))*.7,.03),t,g)
def memt(t,k=4,g=.16,s=.2):
    for i in range(k): n,tt=_n(1.); f=(988,1175,1319,1568,1760)[i%5]; add(sfx,_r(f,tt,.3)+.35*_r(f*2.01,tt,.18)+.1*_r(f*5.4,tt,.03),t+i*s,g,(-.6,.6,-.3,.3)[i%4])
def stabn(t,g=.36):  # shock: low pluck cluster and a breathless scrape
    n,tt=_n(1.6); add(sfx,_st(sum(np.sin(2*np.pi*f*tt+p)*np.exp(-tt/.5) for f,p in((147,0),(155.6,1),(220,2),(311,.5),(466,1.5)))*.4+_hs(n,900,4200)*np.exp(-tt/.05)+np.sin(_wh(1.6,60+60*np.exp(-tt/.03)))*np.exp(-tt/.2),.014),t,g)
def gateo(t,d=1.4,g=.3):  # tall wooden gates
    n,tt=_n(d); u=tt/d; w=_wh(d,70+30*np.sin(2*np.pi*1.3*tt)+18*u); add(sfx,_st((np.maximum(0,np.sin(w))**6*_hs(n,300,2400)*2.4+.4*np.sin(w)*np.sin(np.pi*u))*np.sin(np.pi*u)**.6,.012),t,g); n,tt=_n(.6); add(sfx,_st(_r(74,tt,.13)+_hs(n,120,900)*np.exp(-tt/.04)*.9,.01),t+d-.08,g*1.1)
def tbell(t,g=.32,f=196):  # great bronze bell of the temple
    n,tt=_n(4.2); add(sfx,_st(sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/q) for r,a,q in((.5,.5,1.8),(1,.8,1.5),(1.19,.5,1.1),(1.56,.35,.8),(2,.45,.7),(2.66,.3,.5),(3.76,.2,.3)))*(1+.12*np.sin(2*np.pi*3.1*tt))*.7+_hs(n,300,2200)*np.exp(-tt/.01),.016),t,g*.75)
def brdf(t,g=.16):  # small birds over an open field
    for q,f in((0,2300),(.16,2700),(.3,2450),(.62,3000),(.74,2650)): n,tt=_n(.11); u=tt/.11; add(sfx,np.sin(_wh(.11,f*(1+.18*np.sin(np.pi*u*2))))*np.sin(np.pi*u),t+q,g,.4)
def strcr(t,d=1.6,g=.2):  # tight threads creaking
    n,tt=_n(d); w=_wh(d,46+14*np.sin(2*np.pi*.9*tt)); add(sfx,_st(np.maximum(0,np.sin(w))**10*(np.sin(2*np.pi*640*tt)+.7*np.sin(2*np.pi*977*tt)+_hs(n,900,3000))*np.sin(np.pi*tt/d),.01),t,g*1.6)
def strsn(t,k=6,g=.34):  # threads snap one after another
    for i in range(k): n,tt=_n(.6); f=(740,988,659,880,1109,784)[i%6]; add(sfx,np.sin(_wh(.6,f*(.55+.45*np.exp(-tt/.09))))*np.exp(-tt/.12)+.5*np.sin(_wh(.6,2.01*f*(.55+.45*np.exp(-tt/.09))))*np.exp(-tt/.07)+_hs(n,1500,7000)*np.exp(-tt/.006)*1.2,t+i*.07,g*(1-.07*i),(-.6,.6,-.3,.3,-.1,.1)[i%6])
def sizz(t,d=2.,g=.2):  # wok
    n,tt=_n(d); add(sfx,_st(_hs(n,2200,7500)*np.minimum(1,tt/.05)*np.minimum(1,(d-tt)/.4)*(.6+.4*rng.random(n))*(.7+.3*np.sin(2*np.pi*2.3*tt)),.02),t,g)
    for i in range(int(d*7)): n,tt=_n(.08); f=rng.uniform(300,700); add(sfx,np.sin(2*np.pi*(f*tt+f*3*tt**2))*np.sin(np.pi*tt/.08),t+rng.uniform(0,d),g*rng.uniform(.6,1.4),rng.uniform(-.4,.4))
def ladl(t,g=.26):
    for q,f in((0,610),(.17,560),(.31,680)): n,tt=_n(.4); add(sfx,_r(f,tt,.09)+.6*_r(f*2.83,tt,.05)+.4*_r(f*5.1,tt,.03)+_hs(n,1200,5000)*np.exp(-tt/.006),t+q,g)
def fleet(t,k=11,g=.26):  # comic flight: quick feet over a falling slide
    n,tt=_n(.55); add(sfx,_st((np.sin(_wh(.55,1150*2**(-1.6*tt/.55)))+.3*np.sin(_wh(.55,2300*2**(-1.6*tt/.55))))*np.sin(np.pi*tt/.55)**.6,.01),t,g*.6)
    for i in range(k): n,tt=_n(.07); add(sfx,_r(260+90*(i%2),tt,.016)+_hs(n,500,2200)*np.exp(-tt/.009),t+.3+i*.085,g*(1-.05*i),(-1)**i*min(.8,.1*i))
def rift(t,g=.44):  # the two sides of the throne split
    n,tt=_n(1.6); add(sfx,_st(_hs(n,400,5200)*(np.exp(-tt/.03)+.5*np.exp(-np.abs(tt-.13)/.03)+.35*np.exp(-np.abs(tt-.24)/.05))*1.2+np.sin(_wh(1.6,48+50*np.exp(-tt/.08)))*np.exp(-tt/.4)+_hs(n,90,500)*np.exp(-tt/.35),.018),t,g)
def slyp(t,g=.24):  # sly look: two bent plucks
    for q,f,b in((0,330,1.5),(.22,294,-2.)): n,tt=_n(.7); w=_wh(.7,f*2**(b/12*_s2(tt/.22))); add(sfx,(np.sin(w)+.6*np.sin(2*w)*np.exp(-tt/.12)+.35*np.sin(3*w)*np.exp(-tt/.08))*np.exp(-tt/.2),t+q,g)
def qich(t,d=1.2,g=.26):  # inner force gathers in the palms
    n,tt=_n(d); u=tt/d; add(sfx,_st((np.sin(_wh(d,92+130*u**2))+.5*np.sin(_wh(d,188+262*u**2))+_hs(n,300,1900)*u*1.2)*u**1.5*np.minimum(1,(d-tt)/.04)*(.75+.25*np.sin(2*np.pi*(8+14*u)*tt)),.02),t,g)
def qibl(t,g=.56):  # and is let go
    n,tt=_n(1.7); add(sfx,_st(np.tanh(1.8*np.sin(_wh(1.7,44+190*np.exp(-tt/.06)))*np.exp(-tt/.3)+_hs(n,200,2400)*np.exp(-tt/.14)*1.7)+_hs(n,2400,7000)*np.exp(-tt/.05)*.6+.25*np.sin(_wh(1.7,520*np.exp(-tt/.5)+80))*np.exp(-tt/.35),.02),t,g)
def demw(t,d=1.7,g=.3):  # the demonic path opens: voices without words sliding down, a pulse under them
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u)**.8; add(sfx,_st(sum(np.tanh(1.6*np.sin(_wh(d,f*2**(-.5*u+.02*np.sin(2*np.pi*5*tt+i)))))*a for i,(f,a) in enumerate(((233,.35),(247,.35),(349,.25),(117,.5))))*e+np.sin(_wh(d,52))*np.maximum(0,np.sin(2*np.pi*2.4*tt))**4*1.0+_hs(n,500,1600)*e*.5,.02),t,g)
def hairw(t,g=.5):  # the hair turns white: air sucked in, burst, frost ringing
    n,tt=_n(.45); add(sfx,_st(_hs(n,500,4200)*(tt/.45)**3*1.5,.014),t-.45,g*.8); n,tt=_n(2.4); add(sfx,_st(np.sin(_wh(2.4,50+160*np.exp(-tt/.05)))*np.exp(-tt/.28)+_hs(n,250,3000)*np.exp(-tt/.12)*1.3+.25*sum(_r(f,tt,.7) for f in(1318,1568,1976,2637))*np.minimum(1,tt/.05),.018),t,g)
def grsl(t,g=.56):  # one great cut
    n,tt=_n(.3); add(sfx,_st(_hs(n,500,6000)*(tt/.3)**2.5*1.6,.012),t-.3,g*.8); n,tt=_n(1.8); add(sfx,_st(_hs(n,700,7000)*np.exp(-tt/.035)*1.3+np.sin(_wh(1.8,56+130*np.exp(-tt/.04)))*np.exp(-tt/.25)*1.2+_ring(n,tt,((1180,.4),(1990,.35),(3120,.25),(4650,.15)),.6),.012),t,g)
def soul1(t,g=.2):  # calling him back
    for i,m in enumerate((79,76,74,71,67)): n,tt=_n(1.9); f=440*2**((m-69)/12); add(sfx,_st((np.sin(2*np.pi*f*tt)+.25*np.sin(2*np.pi*3*f*tt)*np.exp(-tt/.1))*np.exp(-tt/.55)*np.minimum(1,tt/.008),.012),t+i*.17,g*.8)
def emptr(t,g=.3):  # bad news: a single low bell with nothing after it
    n,tt=_n(3.4); add(sfx,_st((_r(110,tt,1.1)+.7*_r(131,tt,.9)+.45*_r(262.5,tt,.6)+.3*_r(392,tt,.4))*np.minimum(1,tt/.006)+_hs(n,250,1300)*np.exp(-tt/.02)*.5,.018),t,g)
def wardr(t,g=.3):  # golden ring of protection closes
    n,tt=_n(1.8); add(sfx,_st(sum(a*np.sin(2*np.pi*f*tt)*np.minimum(1,tt/(.05+.05*i))*np.exp(-tt/.5) for i,(f,a) in enumerate(((294,.7),(440,.6),(587,.5),(880,.4),(1175,.25))))*.8+_hs(n,700,3200)*np.exp(-np.abs(tt-.12)/.06)*.9,.014),t,g)
def gallp(t,d=2.8,g=.24):  # two horses on a dirt road
    q=0
    while q<d:
        for h,a in((0,.8),(.1,.7),(.2,1)): n,tt=_n(.14); add(sfx,_r(150+rng.uniform(-20,20),tt,.025)+_r(410,tt,.012)*.7+_hs(n,300,1700)*np.exp(-tt/.013)*1.1,t+q+h,g*a*min(1,.5+q),(-.3,.25)[int(q/.42)%2])
        q+=.42
def snrt(t,g=.18): n,tt=_n(.5); add(sfx,_st(_hs(n,300,2300)*(np.exp(-np.abs(tt-.08)/.05)+.8*np.exp(-np.abs(tt-.27)/.07))*(.6+.4*np.sin(2*np.pi*31*tt)),.012),t,g*1.6)
def yrpl(t,k=12,s=.283,g=.15):  # twelve years, one bead each
    for i in range(k): n,tt=_n(.5); f=440*2**(((64,67,69,71,74,76,79,76,74,71,69,67)[i%12]+0-69)/12)*2; add(sfx,_r(f,tt,.09)+.4*_r(f*2.7,tt,.04)+_hs(n,1200,4200)*np.exp(-tt/.004)*.7,t+i*s,g,-.6*np.cos(i*.52))
def shdw(t,d=1.8,g=.28): n,tt=_n(d); u=tt/d; add(sfx,_st((_hs(n,120,800)*1.3+np.sin(_wh(d,190*2**(-1.4*u)))*.7+.4*np.sin(_wh(d,285*2**(-1.4*u))))*np.sin(np.pi*u)**1.2,.025),t,g)
def askp(t,g=.26):  # the question: two plucks that go up and stay open
    for q,m in((0,71),(.18,76),(.36,78)): n,tt=_n(1.6); f=440*2**((m-69)/12); add(sfx,_st((np.sin(2*np.pi*f*tt)+.5*np.sin(4*np.pi*f*tt)*np.exp(-tt/.15)+.25*np.sin(6*np.pi*f*tt)*np.exp(-tt/.08))*np.exp(-tt/.4),.01),t+q,g*.8)
FX.update({k:v for k,v in list(globals().items()) if k in 'papr umbop twirl swout bfan swhit wswp tumbl klap opgng rivr shstp bldr drumr brnh dropb dawnb psnb drgn hush1 gourd1 mdive memt stabn gateo tbell brdf strcr strsn sizz ladl fleet rift slyp qich qibl demw hairw grsl soul1 emptr wardr gallp snrt yrpl shdw askp'.split()})
