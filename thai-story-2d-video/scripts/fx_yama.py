# fx_yama.py: a ninth set of effects (clip 27, the Yama Palm): black palm force, stolen breath, coffin, poison worms, nine steps, sea, blades, the trap
def _yh(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _yr(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def _yw(d,p): n=int(d*SR); return 2*np.pi*np.cumsum(p*np.ones(n))/SR
def ypalm(t,g=.5):  # the palm: air is pulled in, a dull blow, a low growl that rolls away
    n,tt=_n(.34); u=tt/.34; add(sfx,_st(_yh(n,250,1700)*u**3*1.5+np.sin(_yw(.34,260-170*u))*u**2*.5,.012),t-.34,g*.7)
    n,tt=_n(1.9); add(sfx,_st(np.sin(_yw(1.9,64+90*np.exp(-tt/.045)))*np.exp(-tt/.32)+_yh(n,140,1500)*np.exp(-tt/.07)*1.6+np.tanh(3*np.sin(_yw(1.9,98-26*tt)))*(.5+.5*np.sin(2*np.pi*23*tt))*np.exp(-tt/.5)*.42+_yh(n,1700,5200)*np.exp(-tt/.03)*.5,.014),t,g)
def ysuck(t,d=2.,g=.3):  # breath and strength drawn out of somebody: five threads sliding down into one point
    n,tt=_n(d); u=tt/d; e=np.minimum(1,tt/.25)*np.minimum(1,(d-tt)/.12); x=sum(np.sin(_yw(d,f*2**(-1.5*u**1.5)*(1+.03*np.sin(2*np.pi*(5+i)*tt)))+i)*a for i,(f,a) in enumerate(((1310,.35),(980,.4),(735,.5),(550,.5),(415,.5)))); add(sfx,_st((x*.42+_yh(n,350,2100)*(.35+.65*u)*(.6+.4*np.sin(2*np.pi*(6+9*u)*tt))*1.2)*e,.02),t,g)
def ybrth(t,d=1.6,g=.24):  # something very large breathes out
    n,tt=_n(d); u=tt/d; add(sfx,_st((_yh(n,200,900)*1.3+_yh(n,900,2600)*.6)*np.sin(np.pi*u)**1.3+np.tanh(2*np.sin(_yw(d,72-14*u)))*np.sin(np.pi*u)*.3,.03),t,g)
def ylidc(t,d=1.7,g=.32):  # a heavy black lid dragged aside
    n,tt=_n(d); u=tt/d; w=_yw(d,38+16*np.sin(2*np.pi*.8*tt)+20*u); add(sfx,_st((np.maximum(0,np.sin(w))**8*(np.sin(2*np.pi*430*tt)+.6*np.sin(2*np.pi*713*tt)+_yh(n,300,2000)*1.4)*1.5+_yh(n,120,700)*.7)*np.sin(np.pi*u)**.5,.012),t,g)
def ylids(t,g=.46):  # the lid falls shut
    n,tt=_n(1.3); add(sfx,_st(np.sin(_yw(1.3,54+48*np.exp(-tt/.03)))*np.exp(-tt/.22)+_yr(188,tt,.09)*.6+_yr(301,tt,.05)*.5+_yh(n,160,2200)*np.exp(-tt/.035)*1.3,.012),t,g)
def ynail(t,k=4,g=.3):  # coffin nails
    for i in range(k): n,tt=_n(.3); add(sfx,_yr(1240*(1-.03*i),tt,.03)+.7*_yr(2890,tt,.015)+_yr(210,tt,.04)+_yh(n,500,3000)*np.exp(-tt/.008),t+i*.21,g*(.75+.25*(i==k-1)),(-.4,.4)[i%2])
def ywrig(t,d=1.6,g=.2):  # poison worms under the skin
    for i in range(int(d*20)): n,tt=_n(.07); f=rng.uniform(480,1300); add(sfx,np.sin(_yw(.07,f*(1+.6*np.sin(np.pi*tt/.07))))*np.sin(np.pi*tt/.07)**2+_yh(n,1200,4200)*np.exp(-tt/.01)*.6,t+rng.uniform(0,d),g*rng.uniform(.3,1.1),rng.uniform(-.6,.6))
def ystep(t,k=9,g=.26,s=.16):  # nine steps, each a stone higher
    for i in range(k): n,tt=_n(.9); f=293.7*2**((0,1,5,7,10,12,13,17,19,22)[i%10]/12); add(sfx,_yr(f,tt,.22)+.45*_yr(f*2.76,tt,.09)+.2*_yr(f*5.1,tt,.03)+_yh(n,400,2400)*np.exp(-tt/.008)*.7,t+i*s,g*(.6+.4*i/k),-.5+i/k)
def yheav(t,d=2.4,g=.26):  # heaven and earth open
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u**.7)**1.2; add(sfx,_st(sum(np.sin(2*np.pi*f*tt*(1+.0015*np.sin(2*np.pi*4*tt+i))+i)*a for i,(f,a) in enumerate(((146.8,.8),(220,.6),(293.7,.6),(440,.45),(587.3,.4),(880,.25),(1174.7,.15))))*e*.4+_yh(n,2500,7000)*u*e*.25,.03),t,g)
def ybakl(t,g=.44):  # the force turns round and strikes its owner
    n,tt=_n(.5); u=tt/.5; add(sfx,_st((np.sin(_yw(.5,120+700*u**2))*.7+_yh(n,400,2600)*.8)*u**2.2,.01),t-.5,g*.6)
    n,tt=_n(1.); add(sfx,_st(_yh(n,250,3200)*np.exp(-tt/.05)*1.5+np.sin(_yw(1.,82+120*np.exp(-tt/.025)))*np.exp(-tt/.16)+_yr(233,tt,.18)*.35+_yr(247,tt,.18)*.35,.01),t,g)
def ypres(t,d=1.8,g=.24):  # pressing something down that wants out
    n,tt=_n(d); u=tt/d; add(sfx,_st((np.tanh(2.5*np.sin(_yw(d,88+10*np.sin(2*np.pi*7*tt))))*.5+_yh(n,200,1200)*.8)*(.5+.5*np.abs(np.sin(2*np.pi*3.5*tt)))*np.sin(np.pi*u)**.7,.016),t,g)
def ydrib(t,k=9,g=.22):  # ten parts spill away, one is left
    for i in range(k): n,tt=_n(.22); f=1500*2**(-i*2.2/12); add(sfx,np.sin(_yw(.22,f*(1-.45*tt/.22)))*np.exp(-tt/.05)+_yh(n,900,3000)*np.exp(-tt/.01)*.4,t+i*.1,g*(1-.06*i),(-.5,.5)[i%2])
def ysea(t,d=3.,g=.2):  # a wave comes in and draws back over pebbles
    n,tt=_n(d); u=tt/d; add(sfx,_st(_yh(n,250,1500)*np.sin(np.pi*np.minimum(1,u*1.5))**1.4*1.5+_yh(n,1500,5000)*np.sin(np.pi*np.clip(u*1.4-.35,0,1))**1.2*.8,.03),t,g)
def ygulp(t,k=3,g=.3,s=.3):
    for i in range(k): n,tt=_n(.2); u=tt/.2; add(sfx,np.sin(_yw(.2,190+210*np.sin(np.pi*u)**2))*np.sin(np.pi*u)+.4*np.sin(_yw(.2,560+500*u))*np.sin(np.pi*u)**3+_yh(n,400,1600)*np.sin(np.pi*u)**2*.4,t+i*s,g)
def ysabr(t,g=.4,p=0.):  # a very long sabre cuts the air
    n,tt=_n(.75); u=tt/.75; add(sfx,_st(_yh(n,300,1900)*np.sin(np.pi*np.minimum(1,u*1.5))**3*2+(_yr(690,tt,.3)+.6*_yr(1130,tt,.22)+.4*_yr(1985,tt,.15))*np.minimum(1,tt/.18)*.45,.012),t,g)
def yclas(t,g=.42,k=0):  # heavy sabre meets light swords
    n,tt=_n(1.1); b=(1,.9,1.12)[k%3]; add(sfx,_st(_yh(n,700,5000)*np.exp(-tt/.01)*1.4+sum(a*_yr(f*b,tt,q) for f,a,q in((612,.8,.22),(1187,.7,.17),(1893,.6,.13),(3120,.4,.08),(4460,.2,.05)))+_yr(120,tt,.05),.009),t,g*.8)
def yswrm(t,d=1.2,g=.24):  # eighteen swords in flight
    for i in range(18): q=.5; n,tt=_n(q); u=tt/q; f=900+55*((i*7)%18); add(sfx,(_yh(n,1400,4800)*.9+np.sin(_yw(q,f*(1.2-.4*u)))*.45)*np.sin(np.pi*u)**2,t+i*d/18,g*(.6+.4*rng.random()),-.8+1.6*((i*5)%18)/17)
def yfell(t,g=.36):  # a man thrown on a wooden floor
    for q,a in((0,1),(.13,.5),(.24,.28)): n,tt=_n(.4); add(sfx,_st(np.sin(_yw(.4,74+50*np.exp(-tt/.02)))*np.exp(-tt/.07)+_yr(255,tt,.04)*.5+_yh(n,200,1500)*np.exp(-tt/.03),.008),t+q,g*a)
def ygrab(t,g=.3):  # a hand closes on the sword of office
    n,tt=_n(1.2); add(sfx,_st(_yh(n,500,2400)*np.exp(-tt/.02)*1.2+np.minimum(1,tt/.02)*(_yr(784,tt,.3)+.7*_yr(1175,tt,.24)+.4*_yr(2210,tt,.12))*.5,.012),t,g)
def yrefs(t,g=.34):  # a promise broken: two notes that rub, a dry snap
    n,tt=_n(1.2); add(sfx,_st((_yr(311,tt,.28)+_yr(329.6,tt,.28)+_yr(155.5,tt,.35)*1.1)*.7+_yh(n,900,3600)*np.exp(-tt/.012)*1.4,.012),t,g)
def ycrea(t,g=.24):  # old iron staff with rings, the road to the underworld
    for i in range(3):
        for f in(2093,2637,3322,3951): n,tt=_n(.7); add(sfx,_yr(f*(1+rng.uniform(-.01,.01)),tt,.16),t+i*.24+rng.uniform(0,.03),g*.4,(-.4,.4,0)[i])
    n,tt=_n(.3); add(sfx,_yr(110,tt,.06)+_yh(n,200,1200)*np.exp(-tt/.015),t,g)
def ywarn(t,g=.26):  # quick intake of breath
    n,tt=_n(.42); u=tt/.42; add(sfx,_st(_yh(n,700,3600)*u**1.6*(1-u)**.3*1.8+_yh(n,350,700)*u*.5*(1-u),.01),t,g)
def ylamp(t,g=.18):  # warm light far off
    for i,m in enumerate((65,69,72,77)): n,tt=_n(1.8); f=440*2**((m-69)/12); add(sfx,_st((np.sin(2*np.pi*f*tt)+.25*np.sin(6*np.pi*f*tt))*np.minimum(1,tt/.09)*np.exp(-tt/.55),.018),t+i*.17,g)
def yantd(t,g=.24):  # poison leaves the body: bubbles rise and become a clear tone
    for i in range(12): n,tt=_n(.16); f=300*2**(i*2/12); add(sfx,np.sin(_yw(.16,f*(1+.5*tt/.16)))*np.sin(np.pi*tt/.16),t+i*.07,g*(.5+.04*i),(-.4,.4)[i%2])
    n,tt=_n(1.4); add(sfx,_st((_yr(1174.7,tt,.4)+.4*_yr(1762,tt,.3))*np.minimum(1,tt/.03),.015),t+.86,g)
def ypapb(t,d=1.4,g=.18):  # paper wings
    for i in range(int(d*24)): n,tt=_n(.05); add(sfx,_yh(n,1300,4600)*np.sin(np.pi*tt/.05)**2,t+i/24+rng.uniform(0,.02),g*rng.uniform(.4,1.2),rng.uniform(-.8,.8))
def yink(t,g=.24):  # a brush strikes out a line
    n,tt=_n(.5); u=tt/.5; add(sfx,_st(_yh(n,600,2600)*np.sin(np.pi*u)**.6*(.6+.4*np.sin(2*np.pi*31*tt)),.008),t,g)
def yscrl(t,g=.26):  # scroll unrolled, the rod knocks
    n,tt=_n(.6); u=tt/.6; add(sfx,_st(_yh(n,700,3200)*(.5+.5*np.sin(2*np.pi*(9+20*u)*tt))*np.sin(np.pi*u)**.6,.01),t,g*.8); n,tt=_n(.2); add(sfx,_yr(640,tt,.025)+_yr(1010,tt,.015)*.6+_yh(n,500,2600)*np.exp(-tt/.006),t+.6,g*1.1)
def ybrkt(t,g=.46):  # the last level is reached
    n,tt=_n(2.4); add(sfx,_st(np.sin(_yw(2.4,58+70*np.exp(-tt/.05)))*np.exp(-tt/.45)+_yh(n,200,2400)*np.exp(-tt/.12)*1.2+sum(_yr(f,tt,q)*a for f,a,q in((293.7,.5,.9),(440,.35,.7),(622.3,.25,.6),(1174.7,.15,.4))),.016),t,g)
def ysnap(t,g=.44):  # the jaws of the trap
    for q,a in((0,.55),(.09,1)): n,tt=_n(.8); add(sfx,_st(_yh(n,700,4600)*np.exp(-tt/.012)*1.5+_yr(523,tt,.12)*.6+_yr(1318,tt,.1)*.5+_yr(2480,tt,.06)*.4+np.sin(_yw(.8,70+60*np.exp(-tt/.02)))*np.exp(-tt/.12),.008),t+q,g*a)
def yflod(t,d=2.4,g=.34):  # too much power: a flood that climbs until it hurts
    n,tt=_n(d); u=tt/d; add(sfx,_st((_yh(n,150,900)*1.2+_yh(n,900,3400)*u**2)*u**1.3*(1-np.clip((u-.96)/.04,0,1))+np.tanh(2*np.sin(_yw(d,70*2**(1.6*u))))*u**1.5*.35*(1-np.clip((u-.96)/.04,0,1)),.02),t,g)
def ycrak(t,k=7,g=.32):  # the body cannot hold it: cracks
    for i in range(k): n,tt=_n(.25); add(sfx,_yh(n,900,5200)*np.exp(-tt/.007)*1.4+_yr(330+60*(i%4),tt,.02),t+i*.09+rng.uniform(0,.05),g*(.5+.5*i/k),rng.uniform(-.6,.6))
def ydmon(t,d=2.,g=.34):  # white hair, red eyes
    n,tt=_n(d); u=tt/d; w=_yw(d,110*2**(.5*u)); add(sfx,_st((np.tanh(2.6*np.sin(w+1.2*np.sin(1.5*w)))*.5+.35*np.sin(3.01*w)*u+_yh(n,400,2000)*u*.8)*np.sin(np.pi*u**1.4)**.8,.02),t,g)
def yaskc(t,g=.26):  # an open question
    for i,m in enumerate((62,69,75)): n,tt=_n(1.9); f=440*2**((m-69)/12); add(sfx,_st(_yr(f,tt,.6)+.4*_yr(f*2.76,tt,.2)+.15*_yr(f*5.2,tt,.06),.014),t+i*.16,g)
FX.update({k:v for k,v in list(globals().items()) if k in 'ypalm ysuck ybrth ylidc ylids ynail ywrig ystep yheav ybakl ypres ydrib ysea ygulp ysabr yclas yswrm yfell ygrab yrefs ycrea ywarn ylamp yantd ypapb yink yscrl ybrkt ysnap yflod ycrak ydmon yaskc'.split()})
