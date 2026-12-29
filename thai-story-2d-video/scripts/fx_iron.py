# fx_iron.py: a sixth set of effects (clip 23): coin, magnet hum, bending iron, paper lists, sea, missiles, bullets, wheelchair, chess, school
def _r(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def _wh(d,p): return 2*np.pi*np.cumsum(p)/SR
def coinsp(t,d=1.8,g=.16):  # a coin spinning on wood, faster and lower until it lies flat
    q=0.;s=.085
    while q<d: n,tt=_n(.16); u=q/d; add(sfx,(_r(4150,tt,.03)+.7*_r(6240,tt,.02)+.35*_r(2730,tt,.03)+.5*filt(rng.normal(size=n),[400,1800],'band')*np.exp(-tt/.006))*(1-.55*u),t+q,g*(.7+.3*rng.random()),.2*np.sin(q*9)); q+=s; s=max(.016,s*.93)
def coindr(t,g=.3):
    for q,a in((0,1),(.19,.5),(.31,.28),(.38,.16)): n,tt=_n(.5); add(sfx,(_r(3920,tt,.10)+.6*_r(5870,tt,.07)+.4*_r(8310,tt,.03)+.8*filt(rng.normal(size=n),[300,1500],'band')*np.exp(-tt/.008)),t+q,g*a*.6,.1)
def maghum(t,d=1.8,g=.2):  # the power itself: deep transformer hum that beats
    n,tt=_n(d); u=tt/d; e=np.sin(np.pi*u**.8)**.8; x=sum(a*np.sin(2*np.pi*f*tt+f) for f,a in((61.7,1),(63.1,.9),(123.5,.7),(185,.4),(247,.3),(371,.15)))*(1+.35*np.sin(2*np.pi*(6+9*u)*tt)); add(sfx,_st(x*e*.32,.02),t,g*1.7)
def irbend(t,d=1.5,g=.32):  # bars giving way: long groan with slipping harmonics
    n,tt=_n(d); u=tt/d; p=88+46*u+16*np.sin(2*np.pi*1.7*tt)+5*filt(rng.normal(size=n),14,'low')*14; w=_wh(d,p); x=np.tanh(2.6*np.sin(w)+1.6*np.sin(2.76*w)+.9*np.sin(5.4*w)); add(sfx,_st((filt(x,[140,1500],'band')+.35*filt(x*rng.normal(size=n),[1200,4200],'band'))*np.sin(np.pi*u)**.6,.016),t,g)
    for i in range(7): n,tt=_n(.4); f=rng.uniform(420,1500); add(sfx,_r(f,tt,.07)+.5*_r(f*2.71,tt,.04),t+rng.uniform(.1,d),g*rng.uniform(.2,.55),rng.uniform(-.7,.7))
def crushm(t,g=.5):  # lockers folding up
    for q,a in((0,1),(.16,.7),(.38,.8),(.7,.5),(1.0,.35)): n,tt=_n(.7); add(sfx,_st(np.tanh(1.8*(_r(118,tt,.06)+filt(rng.normal(size=n),[260,2600],'band')*np.exp(-tt/.05)*1.3+.5*_r(523+300*q,tt,.12)+.35*_r(1370-200*q,tt,.08))),.012),t+q,g*a*.7)
def ordern(t,g=.3):  # finger taps the table twice
    for q in(0,.2): n,tt=_n(.2); add(sfx,_r(205,tt,.03)+.5*_r(610,tt,.012)+.6*filt(rng.normal(size=n),[600,3000],'band')*np.exp(-tt/.005),t+q,g)
def silen(t,d=1.7,g=.17):  # the shot is not heard: the air goes out and the ears ring
    n,tt=_n(.5); add(sfx,_st(filt(rng.normal(size=n),[40,170],'band')*np.exp(-tt/.12)*3,.02),t,g*2.2); n,tt=_n(d); add(sfx,_st((np.sin(2*np.pi*3150*tt)+.5*np.sin(2*np.pi*3162*tt))*np.minimum(1,tt/.05)*np.exp(-tt/.55)*.25,.01),t+.03,g)
def windc(t,d=2.6,g=.17): n,tt=_n(d); r=rng.normal(size=(n,2)); m=.5+.5*np.sin(2*np.pi*.45*tt+.6); add(sfx,(filt(r,[160,520],'band')*1.6+filt(r,[700,1500],'band')*m[:,None])*(np.sin(np.pi*tt/d)**.7)[:,None],t,g)
def boots(t,k=5,g=.26,s=.42):
    for i in range(k):
        for j in range(4): n,tt=_n(.2); add(sfx,_r(92,tt,.035)+filt(rng.normal(size=n),[150,1100],'band')*np.exp(-tt/.022)*1.1+.3*filt(rng.normal(size=n),[1800,5000],'band')*np.exp(-tt/.012),t+i*s+rng.uniform(0,.045),g*.45,(-.7,-.2,.25,.7)[j])
def gasps(t,g=.24): n,tt=_n(.45); u=tt/.45; add(sfx,_st(filt(rng.normal(size=n),[1100,2700],'band')*u**.5*(1-u)**.8*2.6+.5*filt(rng.normal(size=n),[3000,6000],'band')*u*(1-u)*2,.008),t,g)
def ragep(t,g=.5):  # the burst of rage
    n,tt=_n(1.9); f=36+60*np.exp(-tt/.11); add(sfx,_st(np.tanh(2.2*np.sin(_wh(1.9,f))*np.exp(-tt/.5)+1.2*filt(rng.normal(size=n),[80,900],'band')*np.exp(-tt/.22)),.018),t,g); n,tt=_n(1.2); add(sfx,_st(np.sin(_wh(1.2,900-620*np.minimum(1,tt/1.0)))*np.exp(-tt/.4)*.3,.02),t+.02,g*.6)
def ferryh(t,d=1.7,g=.17): n,tt=_n(d); x=sum(np.sign(np.sin(2*np.pi*f*tt))*a for f,a in((116.5,1),(146.8,.7),(174.6,.5))); add(sfx,_st(filt(x,[90,620],'band')*np.minimum(1,tt/.12)*np.minimum(1,(d-tt)/.35),.03),t,g*.7)
def waves(t,d=2.6,g=.2): n,tt=_n(d); r=rng.normal(size=(n,2)); a=np.sin(np.pi*tt/d)**1.6; add(sfx,(filt(r,[120,700],'band')*1.4+filt(r,[900,4200],'band')*(a[:,None]*.9))*a[:,None],t,g)
def sinkd(t,d=2.2,g=.3):  # under the water: heart, pressure, bubbles
    n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[45,220],'band')*2.6*np.sin(np.pi*tt/d)**.6,.024),t,g*.8)
    for q in(.15,.42,1.15,1.42): n,tt=_n(.3); add(sfx,np.sin(2*np.pi*(56*tt+2*(1-np.exp(-tt/.03))))*np.exp(-tt/.07),t+q,g*1.1)
    for i in range(14): n,tt=_n(.13); f=rng.uniform(260,760); add(sfx,np.sin(2*np.pi*(f*tt+f*2.6*tt**2))*np.sin(np.pi*tt/.13)**2,t+rng.uniform(.2,d),g*rng.uniform(.12,.35),rng.uniform(-.7,.7))
def dive(t,g=.45): n,tt=_n(1.5); r=rng.normal(size=(n,2)); add(sfx,filt(r,[200,3800],'band')*(np.exp(-tt/.16)+.35*np.exp(-tt/.6))[:,None]*1.2,t,g); n,tt=_n(.5); add(sfx,_r(74,tt,.1)*1.2,t,g)
def mindr(t,d=1.5,g=.14):  # reading a mind: soft bells that lean on each other, whisper
    n,tt=_n(d+.8)
    for i,f in enumerate((987.8,1174.7,1480,1760)): add(sfx,_st(np.sin(2*np.pi*f*tt+1.6*np.sin(2*np.pi*f*.503*tt)*np.exp(-tt/.5))*np.minimum(1,tt/.06)*np.exp(-tt/.6),.018),t+i*.13,g*.45,(-.5,.4,-.2,.5)[i])
    n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[2400,6400],'band')*np.sin(np.pi*tt/d)*(.4+.6*np.abs(np.sin(2*np.pi*3.2*tt))),.02),t,g*.4)
def chessm(t,g=.34): n,tt=_n(.25); add(sfx,_r(410,tt,.022)+.7*_r(980,tt,.012)+_r(150,tt,.03)*.7+.7*filt(rng.normal(size=n),[700,3600],'band')*np.exp(-tt/.004),t,g)
def firepl(t,d=2.2,g=.13):
    n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[120,600],'band')*np.sin(np.pi*tt/d)**.6*1.2,.02),t,g*.7)
    for i in range(int(d*11)): n,tt=_n(.05); add(sfx,filt(rng.normal(size=n),[1200,7000],'band')*np.exp(-tt/.004)*1.8,t+rng.uniform(0,d),g*rng.uniform(.3,1),rng.uniform(-.6,.6))
def nibs(t,k=5,g=.2):  # names written one after another
    for i in range(k):
        for q in range(4): n,tt=_n(.075); u=tt/.075; add(sfx,filt(rng.normal(size=n),[2300,7600],'band')*np.sin(np.pi*u)**.8*(.6+.4*np.sin(2*np.pi*95*tt)),t+i*.36+q*.072,g*rng.uniform(.5,1),.15)
def barsl(t,g=.45): n,tt=_n(1.8); add(sfx,_st(np.tanh(1.5*(_r(71,tt,.16)+.6*_r(247,tt,.3)+.5*_r(389,tt,.26)+.35*_r(818,tt,.18)+filt(rng.normal(size=n),[250,3400],'band')*np.exp(-tt/.018)*1.2)),.014),t,g)
def bellf(t,g=.2): n,tt=_n(3.); add(sfx,_st(sum(a*_r(f,tt,q) for f,a,q in((123.5,.7,1.2),(247,1,1.0),(293.7,.7,.8),(370,.45,.6),(494,.5,.6),(740,.2,.3))),.022),t,g*.55)
def msalvo(t,k=6,g=.32):  # missiles leaving the ships
    for i in range(k): n,tt=_n(1.3); u=tt/1.3; r=rng.normal(size=(n,2)); add(sfx,(filt(r,[110,900],'band')*(np.exp(-u*2.2)*1.7)[:,None]+filt(r,[1500,6000],'band')*(np.exp(-u*3.5))[:,None])*np.minimum(1,tt/.02)[:,None],t+i*.2+rng.uniform(0,.05),g*rng.uniform(.45,.75),rng.uniform(-.7,.7))
def mstop(t,g=.4):  # everything in the air stands still
    n,tt=_n(.5); u=tt/.5; add(sfx,_st(filt(rng.normal(size=n),[300,2600],'band')*(1-u)**3*1.4+np.sin(_wh(.5,520*np.exp(-tt/.16)+40))*(1-u)**1.2,.012),t,g); maghum(t+.12,1.6,g*.45)
def mturn(t,g=.34): n,tt=_n(1.6); u=tt/1.6; r=rng.normal(size=n); x=filt(r,[90,800],'band')*u**1.4*1.7+filt(r,[1200,5200],'band')*u**2.4; a=.5+.45*np.sin(np.pi*(u-.5)); add(sfx,np.stack([x*np.sqrt(a),x*np.sqrt(1-a)],1)*np.minimum(1,(1.6-tt)/.12)[:,None],t,g)
def shotr(t,g=.42): n,tt=_n(.9); add(sfx,_st(np.tanh(2.2*(filt(rng.normal(size=n),[160,4600],'band')*np.exp(-tt/.013)*1.7+_r(84,tt,.05)))+.28*filt(rng.normal(size=n),[250,1500],'band')*np.exp(-tt/.2),.01),t,g)
def ricoc(t,g=.26,p=0.): n,tt=_n(.75); w=_wh(.75,3400*np.exp(-tt/.5)+500); add(sfx,(np.sin(w)+.35*np.sin(2.02*w))*np.exp(-tt/.2)+.5*filt(rng.normal(size=n),[2500,8000],'band')*np.exp(-tt/.01),t,g,p)
def wheelr(t,d=1.7,g=.18):
    n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[180,900],'band')*np.sin(np.pi*tt/d)**.7,.012),t,g*.9)
    for i in range(int(d*8)): n,tt=_n(.06); add(sfx,_r(2850,tt,.008)+.5*_r(4400,tt,.006),t+i*.125,g*.45,.2*(-1)**i)
    n,tt=_n(.5); p=640+90*np.sin(2*np.pi*3*tt); add(sfx,np.sin(_wh(.5,p))*np.sin(np.pi*tt/.5)**2*.35,t+d*.5,g*.5)
def comicp(t,g=.3): n,tt=_n(.3); add(sfx,_st(filt(rng.normal(size=n),[700,6800],'band')*(np.exp(-((tt-.05)/.03)**2)+.7*np.exp(-((tt-.17)/.03)**2)),.009),t,g); n,tt=_n(.35); add(sfx,_r(196,tt,.05)+_r(294,tt,.04)*.6,t+.2,g)
def yearsf(t,k=16,g=.15): g*=1.6; [add(sfx,filt(rng.normal(size=_n(.05)[0]),[900,6000],'band')*np.exp(-_n(.05)[1]/.009)+_r(520+i*28,_n(.05)[1],.008),t+i*.125,g,(-.3,.3)[i%2]) for i in range(k)]
def famly(t,g=.12):  # small music box phrase of the house, one time only
    for q,m in((0,74),(.3,78),(.6,81),(1.05,79)): n,tt=_n(1.3); f=440*2**((m-69)/12); add(sfx,_st(_r(f,tt,.35)+.3*_r(f*3.01,tt,.07)+.12*_r(f*5.4,tt,.03),.008),t+q,g*.8)
def mobr(t,d=2.,g=.22):  # many voices, no words
    g*=4.5
    n,tt=_n(d); r=0
    for i in range(9): p=rng.uniform(105,215)*(1+.12*np.sin(2*np.pi*rng.uniform(.6,1.8)*tt+i)); s=np.maximum(0,np.sin(_wh(d,p)))**5; f=rng.uniform(420,900); r=r+filt(s,[f,f*2.2],'band')*(.5+.5*np.sin(2*np.pi*rng.uniform(1.5,3)*tt+i*2))
    add(sfx,_st(r/2.2*np.sin(np.pi*tt/d)**.6,.028),t,g)
def blaze(t,d=2.6,g=.34):
    n,tt=_n(d); r=rng.normal(size=(n,2)); e=np.minimum(1,tt/.35)*np.minimum(1,(d-tt)/.5); add(sfx,(filt(r,[70,480],'band')*1.8*(1+.4*np.sin(2*np.pi*5*tt))[:,None]+filt(r,[900,3600],'band')*.45)*e[:,None],t,g*.8)
    for i in range(int(d*16)): n,tt=_n(.07); add(sfx,filt(rng.normal(size=n),[700,6500],'band')*np.exp(-tt/.006)*1.8,t+rng.uniform(.1,d),g*rng.uniform(.15,.6),rng.uniform(-.8,.8))
def schoolb(t,g=.13): [add(sfx,_r(2210,_n(.12)[1],.05)+.7*_r(3390,_n(.12)[1],.03),t+i*.055,g*(.6 if i<2 else 1),.25) for i in range(13)]
def capew(t,g=.34): n,tt=_n(.9); u=tt/.9; r=rng.normal(size=(n,2)); add(sfx,filt(r,[140,1000],'band')*((np.sin(np.pi*u)**2)*(1+.6*np.sin(2*np.pi*11*tt)))[:,None]*2,t,g)
def candl(t,g=.09): [add(sfx,_r(f,_n(2.2)[1],.7)*np.minimum(1,_n(2.2)[1]/.02),t+i*.22,g*.6,(-.4,.4)[i%2]) for i,f in enumerate((1174.7,1480,1975.5))]
FX.update({f.__name__:f for f in (coinsp,coindr,maghum,irbend,crushm,ordern,silen,windc,boots,gasps,ragep,ferryh,waves,sinkd,dive,mindr,chessm,firepl,nibs,barsl,bellf,msalvo,mstop,mturn,shotr,ricoc,wheelr,comicp,yearsf,famly,mobr,blaze,schoolb,capew,candl)})
