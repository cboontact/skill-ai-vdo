# fx_snow.py: a tenth set of effects (clip 28, Snow Falls on a Plum Branch): blossom, frost, brewing poison, bolts on oiled paper, carriage in snow, a soul leaving its body, a life passed on
def _xh(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _xr(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def _xw(d,p): n=int(d*SR); return 2*np.pi*np.cumsum(p*np.ones(n))/SR
def _xm(m): return 440*2**((m-69)/12)
def xfros(t,d=2.4,g=.2):  # cold air with ice crystals in it
    n,tt=_n(d); u=tt/d; add(sfx,_st(_xh(n,350,1500)*np.sin(np.pi*u)*(.7+.3*np.sin(2*np.pi*.9*tt)),.03),t,g)
    for i in range(int(d*7)): n,tt=_n(.3); add(sfx,_xr(rng.uniform(2300,4600),tt,.05),t+rng.uniform(0,d),g*rng.uniform(.1,.4),rng.uniform(-.7,.7))
def xblos(t,g=.26,k=5):  # flowers opening one after the other
    for i in range(k): n,tt=_n(.8); f=_xm((70,75,77,82,84,87)[i%6]); add(sfx,_st(np.sin(_xw(.8,f*(1-.12*np.exp(-tt/.03))))*np.exp(-tt/.17)+.3*_xr(f*3.01,tt,.06)+_xh(n,900,3600)*np.exp(-tt/.02)*.35,.01),t+i*.13,g*(.7+.08*i),-.5+i*.22)
def xseep(t,d=2.,g=.3):  # poison creeping through the body
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u**.8)**.8; add(sfx,_st((np.sin(_xw(d,196*(1-.18*u)+7*np.sin(2*np.pi*3.1*tt)))*.6+np.sin(_xw(d,208*(1-.18*u)+7*np.sin(2*np.pi*2.6*tt)))*.6+_xh(n,500,2600)*(.4+.6*np.abs(np.sin(2*np.pi*5.5*tt)))*.9)*e,.025),t,g)
    for i in range(int(d*6)): n,tt=_n(.12); f=rng.uniform(420,900); add(sfx,np.sin(_xw(.12,f*(1+1.1*tt/.12)))*np.sin(np.pi*tt/.12)**2,t+rng.uniform(.1,d),g*rng.uniform(.3,.7),rng.uniform(-.5,.5))
def xvial(t,g=.3):  # porcelain set down, stopper drawn
    n,tt=_n(.9); add(sfx,_xr(1480,tt,.16)+.6*_xr(2310,tt,.09)+.35*_xr(3890,tt,.04)+_xh(n,600,3000)*np.exp(-tt/.006),t,g*.8)
    n,tt=_n(.22); add(sfx,np.sin(_xw(.22,260+620*np.minimum(1,tt/.05)))*np.exp(-tt/.045)+_xh(n,300,2200)*np.exp(-tt/.02)*.7,t+.3,g*1.1)
def xbrew(t,d=2.4,g=.24):  # thick liquid boiling
    n,tt=_n(d); add(sfx,_st(_xh(n,120,700)*np.sin(np.pi*tt/d)**.5*.7,.03),t,g)
    for i in range(int(d*11)): n,tt=_n(.15); f=rng.uniform(210,560); add(sfx,np.sin(_xw(.15,f*(1+1.6*(tt/.15)**2)))*np.sin(np.pi*tt/.15),t+rng.uniform(0,d),g*rng.uniform(.4,1.),rng.uniform(-.5,.5))
def xflsh(t,k=3,g=.28):  # a blade dancing among petals
    for i in range(k): n,tt=_n(.34); u=tt/.34; add(sfx,_st(filt(rng.normal(size=n),[700,5200],'band')*np.sin(np.pi*u)**2.5*1.4+np.sin(_xw(.34,1900+900*u))*np.sin(np.pi*u)**3*.16,.012),t+i*.42,g*(.8+.1*i),(-.4,.4)[i%2])
def xduel(t,k=3,g=.32):  # sword against sword
    for i in range(k):
        n,tt=_n(.7); f=(1130,1270,1010)[i%3]; add(sfx,_st(_xr(f,tt,.13)+.7*_xr(f*1.52,tt,.1)+.5*_xr(f*2.61,tt,.06)+_xh(n,1200,6000)*np.exp(-tt/.012)*1.4+_xr(190,tt,.05)*.8,.008),t+(0,.27,.62,1.0)[i%4],g*(.75+.12*i),(-.25,.25)[i%2])
def xpact(t,g=.3):  # two fists closed in salute, a low bell
    n,tt=_n(.16); add(sfx,_xh(n,250,1900)*np.exp(-tt/.02)+_xr(150,tt,.04),t,g); n,tt=_n(2.); add(sfx,_st(sum(a*_xr(_xm(58)*r,tt,q) for r,a,q in((1,1,.8),(2.02,.5,.5),(3.1,.3,.3),(4.3,.15,.15))),.015),t+.1,g*.75)
def xyrs(t,d=1.,k=15,g=.2):  # thirty years flick by
    for i in range(k): u=i/k; n,tt=_n(.16); add(sfx,_xr(620*2**(u*1.1),tt,.03)+.5*_xr(1390*2**(u*1.1),tt,.012)+_xh(n,900,4200)*np.exp(-tt/.012)*.5,t+d*u**.8,g*(.6+.4*u),(-.4,.4)[i%2])
def xbolt(t,k=4,g=.34):  # crossbows let go in the dark
    for i in range(k):
        T=t+(0,.13,.29,.42,.6,.71)[i%6]; n,tt=_n(.3); add(sfx,_xr(118,tt,.05)+_xr(236,tt,.04)*.7+_xh(n,500,3200)*np.exp(-tt/.012)*1.2,T,g,(-.5,.5)[i%2])
        n,tt=_n(.42); u=tt/.42; add(sfx,_xh(n,1100,4800)*np.sin(np.pi*u)**2+np.sin(_xw(.42,1500-700*u))*np.sin(np.pi*u)**2*.18,T+.04,g*.7,(.5,-.5)[i%2])
def xlurk(t,d=1.8,g=.26):  # somebody waits in the dark
    n,tt=_n(d); u=tt/d; add(sfx,_st((np.sin(_xw(d,92.5))+np.sin(_xw(d,98))*.9+.5*np.sin(_xw(d,185+4*np.sin(2*np.pi*5*tt)))+_xh(n,250,900)*.7)*np.sin(np.pi*u)**1.2,.03),t,g)
def xumbo(t,g=.36):  # oiled-paper umbrella thrown open
    n,tt=_n(.45); add(sfx,_st(_xh(n,260,2600)*np.exp(-((tt-.07)/.05)**2)*1.7+_xh(n,1200,5200)*np.exp(-np.maximum(0,tt-.05)/.09)*.5+_xr(172,tt,.07)*.9,.01),t,g)
    for i in range(6): n,tt=_n(.05); add(sfx,_xr(1150+i*90,tt,.008),t+.01+i*.012,g*.4)
def xpat(t,k=5,g=.3):  # bolts drumming on paper
    for i in range(k): n,tt=_n(.22); f=rng.uniform(300,430); add(sfx,_xr(f,tt,.035)+.6*_xr(f*1.6,tt,.02)+_xh(n,700,3800)*np.exp(-tt/.014)*1.1,t+i*.17+rng.uniform(0,.05),g*rng.uniform(.7,1.),rng.uniform(-.2,.6))
def xcrun(t,g=.32):  # feet landing in deep snow
    for q,a in((0,1),(.07,.55)): n,tt=_n(.3); add(sfx,_st(_xh(n,500,3600)*np.exp(-tt/.05)*(.6+.4*np.sign(np.sin(2*np.pi*70*tt)))+_xr(105,tt,.05),.008),t+q,g*a)
def xfalls(t,g=.36):  # a body sinks into the snow
    n,tt=_n(.8); add(sfx,_st(_xr(74,tt,.12)*1.2+_xr(148,tt,.07)*.5+_xh(n,250,2600)*np.exp(-tt/.11)*1.1,.015),t,g); n,tt=_n(1.2); add(sfx,_st(_xh(n,900,4000)*np.sin(np.pi*tt/1.2)**2*.4,.03),t+.12,g*.5)
def xgone(t,g=.26):  # the last beat of a heart, a string breaks off
    for q,a in((0,1),(.22,.7),(1.0,.55)): n,tt=_n(.35); add(sfx,_xr(66,tt,.08)+.8*_xr(132,tt,.05)+_xr(250,tt,.025)*.5,t+q,g*a*1.3)
    n,tt=_n(1.6); add(sfx,_st(_xr(_xm(65),tt,.5)*.5+_xr(_xm(64.4),tt,.5)*.5,.02),t+1.02,g*.6)
def xstone(t,g=.3):  # a gravestone settles
    n,tt=_n(1.1); add(sfx,_st(_xr(96,tt,.16)+.6*_xr(231,tt,.08)+.4*_xr(377,tt,.05)+_xh(n,200,1700)*np.exp(-tt/.05)*1.2,.012),t,g)
def xwing(t,k=9,g=.24):  # messenger pigeons take off
    for i in range(k): n,tt=_n(.1); add(sfx,_st(_xh(n,450,2700)*np.sin(np.pi*tt/.1)**1.5,.01),t+i*.092*(1-.02*i),g*(1-.06*i),-.6+i*.14)
def xtorc(t,d=1.4,g=.24):  # torches flare up
    n,tt=_n(d); u=tt/d; add(sfx,_st(_xh(n,180,1300)*np.minimum(1,tt/.08)*np.exp(-tt/.6)*1.3+_xh(n,1500,4500)*(rng.random(n)>.9995).astype(float)*30*(1-u)*.2,.02),t,g)
    for i in range(12): n,tt=_n(.03); add(sfx,_xh(n,900,5000)*np.exp(-tt/.004),t+rng.uniform(.1,d),g*rng.uniform(.4,1.2),rng.uniform(-.6,.6))
def xcart(t,d=1.9,g=.26):  # horse and wheels in the snow
    n,tt=_n(d); e=np.minimum(1,tt/.2)*np.minimum(1,(d-tt)/.3); add(sfx,_st((_xh(n,130,800)*.8+_xh(n,900,2600)*.35*(.5+.5*np.sin(2*np.pi*6.4*tt)))*e,.02),t,g*.8)
    for i in range(int(d/.42)):
        for q,a in((0,1),(.1,.75),(.21,.9)): n,tt=_n(.16); add(sfx,_xr(210,tt,.03)+_xr(540,tt,.014)*.7+_xh(n,300,2200)*np.exp(-tt/.02)*.7,t+i*.42+q,g*a,.25)
def xreac(t,g=.3):  # six hands reach for one sword
    for i in range(6): n,tt=_n(.32); u=tt/.32; add(sfx,_st(_xh(n,300+i*60,2100+i*200)*np.sin(np.pi*u)**2,.01),t+i*.09,g*.8,(-.6,.6)[i%2])
    n,tt=_n(1.8); add(sfx,_st(sum(a*_xr(_xm(m),tt,.55) for m,a in((82,.6),(84,.4),(89,.35),(77,.5))),.015),t+.55,g*.6)
def xthrn(t,g=.3):  # an empty throne
    n,tt=_n(1.9); add(sfx,_st((np.tanh(1.8*sum(np.sin(_xw(1.9,_xm(m))) for m in(46,53,58)))*.5+.3*np.sin(_xw(1.9,_xm(65))))*np.minimum(1,tt/.06)*np.exp(-tt/.6),.02),t,g)
def xdash(t,d=1.5,g=.26):  # running between the bamboo stems
    for i in range(int(d/.18)): n,tt=_n(.13); add(sfx,_xr(135,tt,.03)+_xh(n,350,2600)*np.exp(-tt/.025),t+i*.18,g*(.8+.2*(i%2)),(-.15,.15)[i%2])
    for i in range(3): n,tt=_n(.4); add(sfx,_xh(n,500,3000)*np.sin(np.pi*tt/.4)**2.5,t+.2+i*.45,g*.8,(-.7,.7)[i%2])
def xneed(t,k=3,g=.22):  # silver needles between the fingers
    for i in range(k): n,tt=_n(1.); f=(2093,2349,2637)[i%3]; add(sfx,_xr(f,tt,.2)+.6*_xr(f*1.006,tt,.2)+_xh(n,2500,7000)*np.exp(-tt/.004)*.6,t+i*.14,g,(-.3,0,.3)[i%3])
def xsoul(t,d=2.2,g=.28):  # a soul steps out of its body
    n,tt=_n(d); u=tt/d; add(sfx,_st((sum(np.sin(_xw(d,_xm(m)*(1+.5*u**2*(m>70))+3*np.sin(2*np.pi*(4+i)*tt)))*a for i,(m,a) in enumerate(((58,.6),(65,.5),(70,.5),(77,.35))))*.6+_xh(n,900,3200)*.5*u)*np.sin(np.pi*u**.8),.035),t,g)
def xinto(t,d=1.2,g=.3):  # falling into another mind
    n,tt=_n(d); u=tt/d; add(sfx,_st((np.sin(_xw(d,880*2**(-2.4*u)))*.45+_xh(n,300,1900)*(1-u*.4))*np.minimum(1,tt/.1)*(1-u)**.5*(.7+.3*np.sin(2*np.pi*(5+14*u)*tt)),.025),t,g)
def xhell(t,d=2.,g=.34):  # the place inside a killer
    n,tt=_n(d); u=tt/d; e=np.minimum(1,tt/.08)*(1-u)**.7; add(sfx,_st((np.tanh(3*np.sin(_xw(d,58+5*np.sin(2*np.pi*1.7*tt)))+2*np.sin(_xw(d,87)))*.6+_xh(n,160,1500)*(.6+.4*np.sin(2*np.pi*8*tt)))*e,.02),t,g)
def xmoan(t,d=2.,g=.24):  # the people he killed
    for i in range(7): D_=rng.uniform(.8,1.3); n,tt=_n(D_); u=tt/D_; f=rng.uniform(150,330); w=_xw(D_,f*(1-.16*u)+4*np.sin(2*np.pi*5*tt)); add(sfx,_st((np.sin(w)+.6*np.sin(2*w)+.45*np.sin(3*w)+.2*np.sin(5*w))*np.sin(np.pi*u)**1.5*.5,.02),t+rng.uniform(0,d-.7),g*rng.uniform(.5,.9),rng.uniform(-.8,.8))
def xstab(t,g=.44):  # stabbed in a dream
    n,tt=_n(.28); u=tt/.28; add(sfx,_xh(n,800,5200)*u**3*1.2,t-.28,g*.8); n,tt=_n(1.); add(sfx,_st(_xh(n,300,2600)*np.exp(-tt/.03)*1.6+_xr(98,tt,.13)+_xr(1240,tt,.2)*.35+_xr(1318,tt,.2)*.3,.01),t,g)
def xwake(t,g=.28):  # wakes with a gasp
    n,tt=_n(.42); u=tt/.42; add(sfx,_st(_xh(n,700,3600)*u**1.4*np.minimum(1,(1-u)*14),.01),t,g); 
    for i in range(3): n,tt=_n(.2); add(sfx,_xr(84,tt,.05)+_xr(168,tt,.035)*.8,t+.45+i*.24,g*.9)
def xfind(t,g=.24):  # the answer is found
    for i,m in enumerate((75,79,82,87)): n,tt=_n(1.3); f=_xm(m); add(sfx,_st(_xr(f,tt,.35)+.3*_xr(2.01*f,tt,.18)+.12*_xr(5.4*f,tt,.04),.012),t+i*.09,g*(.7+.1*i))
def xligh(t,g=.24):  # an oil lamp catches
    n,tt=_n(.7); add(sfx,_st(_xh(n,260,1900)*np.minimum(1,tt/.03)*np.exp(-tt/.16)+np.sin(_xw(.7,210+90*np.exp(-tt/.1)))*np.exp(-tt/.2)*.4,.015),t,g)
def xsnuf(t,g=.32):  # the flame goes out
    n,tt=_n(.5); add(sfx,_xh(n,500,3400)*np.exp(-((tt-.06)/.05)**2)*1.3,t,g); n,tt=_n(1.5); add(sfx,_st(_xh(n,1800,5200)*np.exp(-tt/.4)*.45+np.sin(_xw(1.5,175*2**(-.8*tt/1.5)))*np.exp(-tt/.5)*.7,.02),t+.08,g)
def xpass(t,d=1.8,g=.3):  # poison passing from one body into another
    n,tt=_n(d); u=tt/d; x=sum(np.sin(_xw(d,f*2**(.55*np.sin(np.pi*u)+.03*np.sin(2*np.pi*(4+i)*tt)))+i)*a for i,(f,a) in enumerate(((233,.6),(247,.5),(349,.4),(466,.3)))); e=np.minimum(1,tt/.2)*np.minimum(1,(d-tt)/.35); x=(x*.5+_xh(n,450,2300)*.7*(.5+.5*np.sin(2*np.pi*(5+5*u)*tt)))*e; add(sfx,np.stack([x*(1-u),x*u],1)*1.3,t,g)
def xgate(t,g=.3):  # a wooden door opens on light
    n,tt=_n(1.3); u=tt/1.3; w=_xw(1.3,46+26*u+9*np.sin(2*np.pi*1.3*tt)); add(sfx,_st(np.maximum(0,np.sin(w))**10*(np.sin(2*np.pi*520*tt)+.6*np.sin(2*np.pi*910*tt)+_xh(n,300,2300))*np.sin(np.pi*u)**.6*1.5,.012),t,g)
def xcane(t,k=3,g=.28,s=.46):  # a stick and an old man's feet
    for i in range(k): n,tt=_n(.2); add(sfx,_xr(560,tt,.03)+.6*_xr(1180,tt,.012)+_xr(180,tt,.03),t+i*s,g,.1); n,tt=_n(.24); add(sfx,_xh(n,500,2800)*np.exp(-tt/.05),t+i*s+.18,g*.5,-.1)
def xmemo(t,g=.24):  # a warm memory
    for i,m in enumerate((51,58,63,67,70)): n,tt=_n(2.2); f=_xm(m); add(sfx,_st((np.sin(_xw(2.2,f*(1+.003*np.sin(2*np.pi*4.5*tt))))+.3*np.sin(_xw(2.2,2*f)))*np.minimum(1,tt/.12)*np.exp(-tt/.7),.02),t+i*.07,g*.5)
def xhide(t,g=.22):  # a pain swallowed: breath held, a string that trembles
    n,tt=_n(1.3); u=tt/1.3; add(sfx,_st(_xh(n,600,2400)*np.exp(-((tt-.12)/.08)**2)*1.1+np.sin(_xw(1.3,_xm(66)+3*np.sin(2*np.pi*11*tt)))*np.sin(np.pi*u)*.6,.015),t,g)
def xfare(t,g=.26):  # the last petal
    for i,m in enumerate((82,77,75,70,65)): n,tt=_n(1.7); f=_xm(m); add(sfx,_st(_xr(f,tt,.55)+.25*_xr(3.0*f,tt,.12)+_xh(n,900,3000)*np.exp(-tt/.01)*.2,.015),t+i*.24,g*(1-.1*i),.3-.15*i)
def xdawn(t,d=2.2,g=.26):  # the sun over the snow
    n,tt=_n(d); u=tt/d; add(sfx,_st(sum(np.sin(_xw(d,_xm(m)*(1+.0015*np.sin(2*np.pi*4*tt+i))))*a*np.minimum(1,np.maximum(0,(u-i*.08)/.25)) for i,(m,a) in enumerate(((51,.7),(58,.6),(63,.5),(67,.45),(70,.35),(75,.25))))*np.minimum(1,(1-u)/.4)*.5,.03),t,g)
def xhand(t,g=.32):  # the sword is laid in two pairs of hands
    n,tt=_n(1.6); add(sfx,_st(_xr(880,tt,.3)*.7+_xr(1397,tt,.2)*.5+_xr(2217,tt,.1)*.3+_xh(n,300,2200)*np.exp(-tt/.018),.012),t,g); n,tt=_n(.2); add(sfx,_xr(170,tt,.04)+_xh(n,300,1500)*np.exp(-tt/.02),t+.16,g*.8)
def xasks(t,g=.26):  # would you?
    for i,m in enumerate((65,70,77)): n,tt=_n(1.9); f=_xm(m); add(sfx,_st(_xr(f,tt,.6)+.35*_xr(2.0*f,tt,.3)+.2*_xr(4.02*f,tt,.1),.014),t+i*.17,g)
def xbubb(t,g=.22):  # a comment pops up
    for i in range(3): n,tt=_n(.13); add(sfx,np.sin(_xw(.13,(560,700,880)[i]*(1+.5*tt/.13)))*np.exp(-tt/.04),t+i*.11,g)
FX.update({k:v for k,v in list(globals().items()) if k in 'xfros xblos xseep xvial xbrew xflsh xduel xpact xyrs xbolt xlurk xumbo xpat xcrun xfalls xgone xstone xwing xtorc xcart xreac xthrn xdash xneed xsoul xinto xhell xmoan xstab xwake xfind xligh xsnuf xpass xgate xcane xmemo xhide xfare xdawn xhand xasks xbubb'.split()})
