# fx_vib.py: a seventh set of effects (clip 24): blows that make no sound, ore, meteor, suit, shield, laboratory, claws, ice, brand, flying city, graphene
def _s2(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def _hs(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _sq(d,f0_,f1): n,tt=_n(d); return n,tt,np.sin(_wh(d,f0_*(f1/f0_)**(tt/d)))
def swingd(t,d=.34,g=.3): n,tt=_n(d); u=tt/d; add(sfx,_st(_hs(n,260,1700)*u**2.4*1.8,.01),t,g)
def hushb(t,g=.5):  # the hammer lands and the noise is swallowed at once
    n,tt=_n(.5); add(sfx,_st((np.sin(_wh(.5,46+60*np.exp(-tt/.03)))*np.exp(-tt/.07)*1.4+_hs(n,300,2400)*np.exp(-tt/.006)*1.2),.006),t,g); n,tt=_n(.7); u=tt/.7; add(sfx,_st(_hs(n,500,3600)*(1-u)**4*np.minimum(1,tt/.01)*.5+np.sin(_wh(.7,900*(1-u)**1.5+60))*(1-u)**3*.35,.02),t+.05,g*.6)
def suckin(t,d=1.2,g=.24): n,tt=_n(d); u=tt/d; add(sfx,_st((_hs(n,200,1500)*1.3+_hs(n,1500,5000)*u)*u**2.2*np.minimum(1,(d-tt)/.03)+.5*np.sin(_wh(d,140+420*u**2))*u**2*np.minimum(1,(d-tt)/.03),.02),t,g)
def oreh(t,d=1.9,g=.2): n,tt=_n(d); e=np.sin(np.pi*tt/d)**.8; add(sfx,_st(sum(a*np.sin(2*np.pi*f*tt+f)*(1+.3*np.sin(2*np.pi*q*tt)) for f,a,q in((220,.9,3.1),(329.6,.7,4.3),(493.9,.6,5.2),(988,.3,6.4),(1479,.18,7.7)))*e*.4,.02),t,g)
def metf(t,d=1.5,g=.36): n,tt=_n(d); u=tt/d; add(sfx,_st(_hs(n,90,700)*u**1.6*2+_hs(n,900,4200)*u**2.6*.9+.4*np.sin(_wh(d,1300-900*u))*u**1.5,.016),t,g)
def quakb(t,g=.6): n,tt=_n(2.2); add(sfx,_st(np.tanh(1.9*np.sin(_wh(2.2,34+70*np.exp(-tt/.09)))*np.exp(-tt/.55)+1.5*_hs(n,70,800)*np.exp(-tt/.3)+.5*_hs(n,900,3600)*np.exp(-tt/.09)),.02),t,g)
def fistd(t,g=.3): n,tt=_n(.3); add(sfx,np.sin(_wh(.3,70+80*np.exp(-tt/.02)))*np.exp(-tt/.05)+_hs(n,180,900)*np.exp(-tt/.02)*.9,t,g)
def chrgp(t,k=5,g=.2,s=.3):  # cells filling one by one, each a step higher
    for i in range(k): n,tt=_n(.6); f=330*2**((0,3,7,10,12,15,19)[i%7]/12); add(sfx,(np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*2*f*tt)+.2*np.sin(2*np.pi*4.02*f*tt)*np.exp(-tt/.05))*np.minimum(1,tt/.01)*np.exp(-tt/.16),t+i*s,g,(-.4,.4)[i%2])
def relb(t,g=.55): n,tt=_n(1.8); add(sfx,_st(np.tanh(2*np.sin(_wh(1.8,52+260*np.exp(-tt/.05)))*np.exp(-tt/.34)+_hs(n,200,2600)*np.exp(-tt/.16)*1.4)+.3*np.sin(2*np.pi*660*tt)*np.exp(-tt/.5)+.2*np.sin(2*np.pi*990*tt)*np.exp(-tt/.4),.016),t,g)
def weavt(t,k=9,g=.18):
    for i in range(k): n,tt=_n(.13); u=tt/.13; add(sfx,_hs(n,1800,6200)*np.sin(np.pi*u)**.7*(.4+.6*np.sin(2*np.pi*(60+8*i)*tt)**2),t+i*.125,g*(.6+.4*(i%2)),(-.5,.5)[i%2])
def bulm(t,k=6,g=.24,s=.13):  # bullets that stop dead on the suit
    for i in range(k): n,tt=_n(.22); f=rng.uniform(520,760); add(sfx,_hs(n,700,4200)*np.exp(-tt/.005)*1.2+_r(f,tt,.025)*.8+_r(118,tt,.03)*.8,t+i*s+rng.uniform(0,.04),g*rng.uniform(.6,1),rng.uniform(-.6,.2))
def shring(t,g=.3): n,tt=_n(2.4); add(sfx,_st(sum(a*_r(f,tt,q) for f,a,q in((587.3,1,.8),(1174,.6,.6),(1762,.5,.45),(2637,.35,.3),(3958,.2,.16)))+_hs(n,1500,6000)*np.exp(-tt/.005),.012),t,g*.55)
def shcat(t,g=.4): n,tt=_n(.6); add(sfx,_st(np.sin(_wh(.6,95+50*np.exp(-tt/.02)))*np.exp(-tt/.08)+.45*_r(587.3,tt,.07)+_hs(n,300,1900)*np.exp(-tt/.016),.008),t,g)
def pansc(t,g=.24):
    for q,f in((0,1320),(.14,1180),(.34,990)): n,tt=_n(.5); add(sfx,_r(f,tt,.1)+.5*_r(f*2.76,tt,.05)+.5*_hs(n,300,900)*np.exp(-tt/.02),t+q,g*(1-q))
def cpops(t,g=.36): n,tt=_n(.7); add(sfx,_st(np.sin(_wh(.7,240+680*np.exp(-tt/.03)))*np.exp(-tt/.05)+_hs(n,900,6000)*np.exp(-tt/.02)*.7+.3*_r(1568,tt,.16)+.25*_r(1976,tt,.14),.01),t,g)
def flaskb(t,d=1.8,g=.18):
    for i in range(int(d*13)): n,tt=_n(.09); f=rng.uniform(380,1100); add(sfx,np.sin(2*np.pi*(f*tt+f*3.2*tt**2))*np.sin(np.pi*tt/.09)**2,t+rng.uniform(0,d),g*rng.uniform(.4,1),rng.uniform(-.5,.5))
def furnw(t,g=.34): n,tt=_n(1.3); add(sfx,_st(_hs(n,140,1100)*np.exp(-tt/.3)*1.6*np.minimum(1,tt/.03)+_hs(n,2400,7000)*np.exp(-tt/.5)*.35+.35*np.sin(_wh(1.3,300+500*np.minimum(1,tt/.5)))*np.exp(-tt/.4),.02),t,g)
def dullc(t,k=5,g=.24,s=.22):  # failed castings dropped on the heap
    for i in range(k): n,tt=_n(.3); f=(262,233,277,220,247)[i%5]; add(sfx,_r(f,tt,.04)+.5*_r(f*2.4,tt,.02)+_hs(n,250,2000)*np.exp(-tt/.008),t+i*s,g*(1-.05*i),(-.4,.3,-.1,.4,0)[i%5])
def ingg(t,g=.24):  # new metal: high glassy chord with a gleam running over it
    for i,f in enumerate((1318.5,1760,1975.5,2637)): n,tt=_n(1.8); add(sfx,_st(_r(f,tt,.42)+.4*_r(f*2.01,tt,.2),.01),t+i*.07,g*.34)
    n,tt,x=_sq(.5,2200,5200); add(sfx,x*np.sin(np.pi*tt/.5)**2*.35,t+.05,g)
def claww(t,g=.4):  # three blades out
    for q in(0,.018,.036): n,tt=_n(.6); u=np.minimum(1,tt/.09); add(sfx,_st(_hs(n,2300,8200)*np.exp(-tt/.06)*1.3+np.sin(_wh(.6,2300+1900*u))*np.exp(-tt/.12)*.45+_r(3620,tt,.2)*.35,.006),t+q,g*.6,(-.4,0,.4)[int(q*56)%3])
def polarw(t,d=2.4,g=.22): n,tt=_n(d); r=rng.normal(size=(n,2)); m=.5+.5*np.sin(2*np.pi*.7*tt); add(sfx,(filt(r,[380,900],'band')*1.6*m[:,None]+filt(r,[1800,4200],'band')*.5)*(np.sin(np.pi*tt/d)**.8)[:,None],t,g)
def pengc(t,g=.2):
    for q in(0,.2): n,tt=_n(.17); f=620+190*np.sin(np.pi*tt/.17); w=_wh(.17,f); add(sfx,filt(np.sign(np.sin(w))*(.6+.4*np.sin(2*np.pi*70*tt)),[600,3000],'band')*np.sin(np.pi*tt/.17)**.6,t+q,g*.7,-.3)
def shakev(t,d=1.8,g=.3): n,tt=_n(d); e=np.sin(np.pi*tt/d)**.5; add(sfx,_st(np.tanh(2*(np.sin(2*np.pi*181*tt)+np.sin(2*np.pi*193*tt)+.6*np.sin(2*np.pi*367*tt)))*(.55+.45*np.sin(2*np.pi*17*tt))*e*.5+.3*np.sin(2*np.pi*1210*tt)*(.5+.5*np.sin(2*np.pi*17*tt))*e,.018),t,g)
def meltd(t,d=2.,g=.3):
    n,tt=_n(d); add(sfx,_st(_hs(n,220,900)*np.sin(np.pi*tt/d)*(.5+.5*np.sin(2*np.pi*3.3*tt))*1.1,.02),t,g*.6)
    for i in range(int(d*7)): n,tt=_n(.2); f=rng.uniform(150,420); add(sfx,np.sin(2*np.pi*(f*tt+f*1.6*tt**2))*np.sin(np.pi*tt/.2)**1.5,t+rng.uniform(0,d),g*rng.uniform(.4,.9),rng.uniform(-.6,.6))
def truckd(t,d=1.5,g=.2): n,tt=_n(d); add(sfx,_st(filt(np.sign(np.sin(_wh(d,46+10*np.minimum(1,tt/.8))))+.5*np.sign(np.sin(_wh(d,69+14*tt))),[70,900],'band')*np.sin(np.pi*tt/d)**.6,.014),t,g)
def sprou(t,g=.24):
    for i in range(6): n,tt=_n(.4); f=440*2**((0,4,7,11,14,18)[i]/12); add(sfx,(np.sin(2*np.pi*f*tt*(1+.02*np.exp(-tt/.05)))+.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.03)*np.exp(-tt/.13),t+i*.085,g*.7,-.5+.2*i)
def gulpx(t,g=.3):
    for q in(0,.32): n,tt=_n(.16); add(sfx,np.sin(_wh(.16,210+260*(tt/.16)**2))*np.sin(np.pi*tt/.16)+.3*_hs(n,300,1400)*np.sin(np.pi*tt/.16)**2,t+q,g)
def heroz(t,g=.4): n,tt=_n(1.5); add(sfx,_st(sum(np.sin(_wh(1.5,f*(1+.5*np.minimum(1,tt/.35))))*a for f,a in((110,1),(165,.8),(220,.7),(330,.4),(440,.3)))*np.minimum(1,tt/.05)*np.exp(-tt/.5)*.5+_hs(n,300,2600)*np.exp(-tt/.1),.018),t,g)
def crtk(t,g=.26): n,tt=_n(.4); add(sfx,_r(130,tt,.05)+_hs(n,200,1800)*np.exp(-tt/.02)+.6*np.roll(_hs(n,1000,4500)*np.exp(-tt/.01),int(.09*SR)),t,g)
def runn(t,k=8,g=.22):
    for i in range(k): n,tt=_n(.12); add(sfx,_hs(n,160,1500)*np.exp(-tt/.016)+_r(105,tt,.02),t+i*.17,g*(1,.8)[i%2],(-.2,.2)[i%2])
def alrm(t,d=1.7,g=.16): n,tt=_n(d); f=np.where((tt*2.6)%1<.5,622,466); add(sfx,_st(filt(np.sign(np.sin(_wh(d,f))),[350,1900],'band')*np.minimum(1,(d-tt)/.1),.02),t,g*.7)
def burnh(t,g=.36): n,tt=_n(1.5); add(sfx,_st(_hs(n,2600,8600)*np.minimum(1,tt/.01)*np.exp(-tt/.38)*(.7+.3*np.sin(2*np.pi*23*tt))+_hs(n,300,1300)*np.exp(-tt/.12),.01),t,g)
def ultv(t,g=.3): n,tt=_n(1.4); p=58+6*np.sin(2*np.pi*2*tt); x=np.tanh(3*np.sin(_wh(1.4,p))+np.sin(_wh(1.4,p*3.02))); add(sfx,_st((filt(x,[90,700],'band')+.4*filt(x*np.sin(2*np.pi*410*tt),[500,2400],'band'))*np.sin(np.pi*tt/1.4)**.6,.016),t,g)
def lifte(t,d=2.8,g=.34): n,tt=_n(d); u=tt/d; add(sfx,_st(_hs(n,50,420)*1.9*np.minimum(1,tt/.5)*np.minimum(1,(d-tt)/.5)+_hs(n,900,3600)*.35*u+.35*np.sin(_wh(d,70+90*u))*np.minimum(1,(d-tt)/.4),.02),t,g)
def rubbl(t,d=1.6,g=.22):
    for i in range(int(d*12)): n,tt=_n(.14); add(sfx,_hs(n,220,1900)*np.exp(-tt/rng.uniform(.01,.03)),t+rng.uniform(0,d),g*rng.uniform(.3,1),rng.uniform(-.7,.7))
def elecz(t,d=.9,g=.2): n,tt=_n(d); z=np.repeat(rng.random(int(d*38)+2),int(SR/38))[:n]; add(sfx,_st(filt(np.sign(np.sin(2*np.pi*98*tt)),[700,5200],'band')*(z>.45)*np.sin(np.pi*tt/d)**.5,.008),t,g*.7)
def wakev(t,g=.34):  # he opens his eyes: warm open chord
    for i,f in enumerate((130.8,196,293.7,392,493.9,740)): n,tt=_n(2.4); add(sfx,_st((np.sin(2*np.pi*f*tt)+.25*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/(.05+.03*i))*np.exp(-tt/.8),.016),t+i*.03,g*.3)
def capbr(t,g=.34):
    for i in range(16): n,tt=_n(.35); f=rng.uniform(1700,5200); add(sfx,_r(f,tt,.05)+.5*_r(f*1.52,tt,.03),t+rng.random()**2*.5,g*rng.uniform(.2,.6),rng.uniform(-.8,.8))
    n,tt=_n(.4); add(sfx,_st(_hs(n,1200,7000)*np.exp(-tt/.04),.01),t,g)
def bladw(t,g=.36): n,tt=_n(.55); u=tt/.55; add(sfx,_st(_hs(n,350,2600)*np.sin(np.pi*u)**3*1.7+np.sin(_wh(.55,760-420*u))*np.sin(np.pi*u)**3*.3,.012),t,g)
def shbrk(t,g=.55):  # the shield gives way
    n,tt=_n(1.); add(sfx,_st(np.tanh(1.7*(_r(82,tt,.13)+_hs(n,250,5200)*np.exp(-tt/.05)*1.4+.6*_r(587.3,tt,.05))),.01),t,g)
    for i in range(20): n,tt=_n(.6); f=rng.choice((587.3,880,1174,1762,2349,2637))*rng.uniform(.94,1.06); add(sfx,_r(f,tt,.12)+.4*_r(f*2.7,tt,.05),t+.03+rng.random()**1.6*.9,g*rng.uniform(.12,.4),rng.uniform(-.8,.8))
def maglv(t,d=2.2,g=.28): n,tt=_n(d); u=tt/d; f=300*(1.25-.5*_s2(u)); a=np.exp(-((u-.5)/.24)**2); add(sfx,_st((np.sin(_wh(d,f))+.6*np.sin(_wh(d,f*1.5))+_hs(n,250,1900)*1.5)*a,.016),t,g)
def sonpl(t,k=6,g=.26,s=.24):
    for i in range(k): n,tt=_n(.3); add(sfx,_st(np.sin(_wh(.3,1150-560*tt/.3))*np.sin(np.pi*tt/.3)**1.2+.5*np.sin(_wh(.3,395+0*tt))*np.sin(np.pi*tt/.3)**2,.012),t+i*s,g*(.8+.2*(i%2)))
def suitd(t,g=.32): n,tt=_n(1.1); u=tt/1.1; add(sfx,_st((np.sin(_wh(1.1,520*(1-u)**2+48))+.4*np.sin(_wh(1.1,1040*(1-u)**2+96)))*(1-u)**.8,.014),t,g)
def chlk(t,k=4,g=.2):
    for i in range(k): n,tt=_n(.12); add(sfx,_hs(n,1600,5200)*np.sin(np.pi*tt/.12)**.6*(.6+.4*np.sin(2*np.pi*150*tt))+.7*_r(900,tt,.006),t+i*.17,g,.2)
def latg(t,g=.22):  # atoms lighting up along the net
    for i in range(9): n,tt=_n(.7); f=523.25*2**((0,7,12,16,19,24,28,31,36)[i]/12); add(sfx,_r(f,tt,.13)+.25*_r(f*3.01,tt,.04),t+i*.075,g*.8,-.7+.17*i)
def netbo(t,g=.42): n,tt=_n(1.5); add(sfx,_st(np.sin(_wh(1.5,112+36*np.exp(-tt/.4)*np.sin(2*np.pi*4.4*tt)))*np.exp(-tt/.42)+.4*np.sin(_wh(1.5,336+90*np.exp(-tt/.4)*np.sin(2*np.pi*4.4*tt)))*np.exp(-tt/.25)+_hs(n,300,2200)*np.exp(-tt/.012),.012),t,g)
def ideab(t,k=4,g=.22,s=.22):
    for i in range(k): n,tt=_n(.3); f=(660,784,988,1318)[i%4]; add(sfx,np.sin(_wh(.3,f*(1+.35*np.exp(-tt/.02))))*np.exp(-tt/.06),t+i*s,g,(-.4,-.1,.1,.4)[i%4])
def msgd(t,g=.26):
    for q,f in((0,880),(.11,1318.5)): n,tt=_n(.6); add(sfx,_r(f,tt,.14)+.3*_r(2*f,tt,.07),t+q,g)
FX.update({f.__name__:f for f in (swingd,hushb,suckin,oreh,metf,quakb,fistd,chrgp,relb,weavt,bulm,shring,shcat,pansc,cpops,flaskb,furnw,dullc,ingg,claww,polarw,pengc,shakev,meltd,truckd,sprou,gulpx,heroz,crtk,runn,alrm,burnh,ultv,lifte,rubbl,elecz,wakev,capbr,bladw,shbrk,maglv,sonpl,suitd,chlk,latg,netbo,ideab,msgd)})
