# fx_meph.py: effects of clip 34: pens, wax, a rider of fire, a wedding undone, two children pulled out of a cradle, one small "no". every name is new
def _n5(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _g5(x): return x/(np.abs(x).max()+1e-9)
def _b5(f,tt,q,par=((1,1),(2.41,.5),(3.9,.22))): return sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(q/r**.6)) for r,a in par)
def _r5(x,tt,q): return np.roll(x,int(q*SR))*(tt>=q)
def _p5(d): n,tt=_n(d); return n,tt,tt/d
def nibscr(t,d=1.1,g=.34): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,1500,5200)*np.abs(np.sin(2*np.pi*(3.4*tt+.8*np.sin(5*tt))))**.6*(.6+.4*np.sin(2*np.pi*61*tt)))*np.sin(np.pi*u)**.3,.012),t,g)
def quilfl(t,g=.24): n,tt,u=_p5(.5); add(sfx,_st(_g5(_n5(n,900,3600)*np.sin(np.pi*u)**2*(.4+.6*np.sin(2*np.pi*15*tt)**2)),.012),t,g)
def coinsh(t,k=7,g=.24):
    for i in range(k): n,tt=_n(.45); f=(1175,1397,1568,1760,1319)[i%5]; add(sfx,_g5(_b5(f,tt,.1,((1,1),(1.51,.6),(2.7,.4)))),t+i*.085+.02*(i%3),g*(.7+.05*i),-.5+.16*i)
def suavst(t,g=.32):
    for q in(0,.24): n,tt=_n(.25); add(sfx,_st(_g5(np.sin(2*np.pi*140*tt)*np.exp(-tt/.02)+.7*_n5(n,700,2600)*np.exp(-tt/.012)),.01),t+q,g)
def unmask(t,g=.56): n,tt=_n(2.0); add(sfx,_st(_g5(np.sin(_wh(2.,38+130*np.exp(-tt/.07)))*np.exp(-tt/.5)*1.3+_n5(n,200,3200)*np.exp(-tt/.16)+.5*sum(np.tanh(2*np.sin(2*np.pi*f*tt)) for f in(146.8,155.6,220))*np.minimum(1,tt/.03)*np.exp(-tt/.4)*.4),.026),t,g)
def devnam(t,g=.52): n,tt=_n(2.4); add(sfx,_st(_g5(sum(np.sin(2*np.pi*f*tt+.5*np.sin(2*np.pi*3*tt))*a for f,a in((73.4,1),(110,.7),(155.6,.6),(185,.45),(293.7,.3)))*np.minimum(1,tt/.04)*np.exp(-tt/.7)+.4*_n5(n,300,1800)*np.exp(-tt/.1)),.026),t,g)
def soulsl(t,d=1.5,g=.36): n,tt,u=_p5(d); add(sfx,_st(_g5(np.sin(_wh(d,740*2**(-1.2*u)+38*np.sin(2*np.pi*7*tt)))*.8+np.sin(_wh(d,587*2**(-1.2*u)+30*np.sin(2*np.pi*6*tt)))*.6+.5*_n5(n,700,2600)*u)*np.sin(np.pi*u)**.7,.022),t,g)
def hourgl(t,d=1.8,g=.22): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,2200,6000)*(.5+.5*rng.random(n)))*np.sin(np.pi*u)**.4,.01),t,g)
def warnpl(t,g=.3):
    for q,f in((0,587.3),(.16,466.2)): n,tt=_n(.6); add(sfx,_st(_g5(_b5(f,tt,.16,((1,1),(2,.4),(5.4,.2)))),.01),t+q,g)
def cloaks(t,g=.42): n,tt,u=_p5(.8); add(sfx,_st(_g5(_n5(n,140,1700)*np.exp(-((u-.35)/.18)**2)+.6*_n5(n,500,2600)*np.exp(-((u-.55)/.06)**2)),.02),t,g)
def shdgrw(t,d=1.6,g=.38): n,tt,u=_p5(d); add(sfx,_st(_g5(np.sin(_wh(d,58+12*u))+.6*np.sin(_wh(d,61.5+14*u))+.5*_n5(n,120,600)*u)*np.sin(np.pi*u)**.8,.026),t,g)
def shapes(t,p=0,g=.36): n,tt,u=_p5(.7); f=(293.7,370,440)[int(p)%3]; add(sfx,_st(_g5(np.sin(_wh(.7,f*(1+.5*np.sin(np.pi*u))))*np.sin(np.pi*u)+.6*_n5(n,800,3600)*np.exp(-((u-.4)/.15)**2)+.5*_r5(_b5(f*3,tt,.1),tt,.4)),.018),t,g)
def powrup(t,d=1.4,g=.42): n,tt,u=_p5(d); add(sfx,_st(_g5(sum(np.tanh(1.8*np.sin(_wh(d,f*2**(.8*u)))) for f in(73.4,110,146.8))*u**.8*np.minimum(1,(1-u)/.1)+.3*_n5(n,400,2500)*u**2),.024),t,g)
def paprun(t,g=.34): n,tt,u=_p5(.9); add(sfx,_st(_g5(_n5(n,900,4200)*(.3+.7*np.abs(np.sin(2*np.pi*(9*tt+2*tt*tt))))*np.sin(np.pi*u)**.5+.6*_r5(_n5(n,400,1800)*np.exp(-tt/.02),tt,.74)),.014),t,g)
def waxsea(t,g=.44): n,tt=_n(.7); add(sfx,_st(_g5(np.sin(2*np.pi*(74*tt+2*(1-np.exp(-tt/.02))))*np.exp(-tt/.08)+.5*_n5(n,300,1500)*np.exp(-tt/.03)+.3*_n5(n,2500,6000)*np.exp(-tt/.2)*np.minimum(1,tt/.06)),.014),t,g)
def brnppr(t,d=1.5,g=.34): n,tt,u=_p5(d); c=(rng.random(n)>.9992).astype(float); add(sfx,_st(_g5(_g5(_n5(n,300,1900))*.6+2.5*filt(c,[900,5000],'band'))*np.sin(np.pi*u)**.6,.018),t,g)
def crowdy(t,d=1.7,g=.28): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,400,1700)*(1+.4*np.sin(2*np.pi*5.1*tt)*np.sin(2*np.pi*3.3*tt))+.4*_n5(n,1800,3800))*np.sin(np.pi*u)**.7,.03),t,g)
def revver(t,d=1.7,g=.42): n,tt,u=_p5(d); f=46+58*np.sin(np.pi*np.minimum(1,u*1.2))**.7; w=_wh(d,f); add(sfx,_st(_g5(np.tanh(3*np.sin(w)+1.6*np.sin(2*w+.5)+.9*np.sin(3*w))+.35*_n5(n,200,1400)*(np.sin(w)>0))*np.minimum(1,tt/.05)*np.minimum(1,(1-u)/.25),.02),t,g)
def landbk(t,g=.4): n,tt=_n(.6); add(sfx,_st(_g5(np.sin(2*np.pi*(62*tt+1.8*(1-np.exp(-tt/.03))))*np.exp(-tt/.1)+.5*_b5(430,tt,.06)+.3*_n5(n,500,2500)*np.exp(-tt/.04)),.014),t,g)
def montor(t,k=3,g=.2):
    for i in range(int(k)): n,tt=_n(.18); add(sfx,_st(_g5(np.sin(2*np.pi*988*tt)*np.sin(np.pi*tt/.18)**.5),.004),t+i*.62,g)
def curegl(t,k=7,g=.24):
    for i in range(k): n,tt=_n(1.); add(sfx,_st(_g5(_b5((698.5,880,1046.5,1174.7,1396.9,1760,2093)[i%7],tt,.24,((1,1),(2,.25)))),.014),t+i*.075,g*.8)
def fallbk(t,d=1.0,g=.34): n,tt,u=_p5(d); add(sfx,_st(_g5(np.tanh(2*np.sin(_wh(d,190*2**(-1.4*u))))+.4*_n5(n,400,2000)*u)*np.minimum(1,tt/.05)*np.minimum(1,(1-u)/.05),.02),t,g)
def crashb(t,g=.56): n,tt=_n(2.); add(sfx,_st(_g5(_n5(n,90,3600)*np.exp(-tt/.22)+1.1*np.sin(_wh(2.,40+100*np.exp(-tt/.05)))*np.exp(-tt/.4)+.5*sum(_r5(_b5(f,tt,.14),tt,q) for f,q in((523,.08),(391,.22),(660,.37),(310,.52)))),.026),t,g)
def lensgl(t,g=.28): n,tt=_n(.9); add(sfx,_st(_g5(_b5(1318.5,tt,.22,((1,1),(2.76,.4)))+.6*_n5(n,1500,4000)*np.exp(-((tt-.05)/.04)**2)),.01),t,g)
def smprnt(t,g=.4):
    for q,f in((0,220),(.2,207.7),(.4,146.8)): n,tt=_n(.9); add(sfx,_st(_g5(np.tanh(1.5*np.sin(2*np.pi*f*tt))*np.exp(-tt/.16)+.3*np.sin(2*np.pi*f/2*tt)*np.exp(-tt/.25)),.014),t+q,g)
def shackl(t,k=5,g=.32):
    for i in range(int(k)): n,tt=_n(.3); add(sfx,_g5(_b5((622,830,740,932,554)[i%5],tt,.05,((1,1),(1.7,.7),(3.1,.4)))+.4*_n5(n,1200,4200)*np.exp(-tt/.01)),t+i*.11,g,-.4+.2*i)
def flament(t,g=.44): n,tt,u=_p5(1.3); add(sfx,_st(_g5(_n5(n,150,1300)*u**1.2*np.minimum(1,(1-u)/.1)+.7*np.sin(_wh(1.3,98*2**(1.2*u)))*u+.6*_r5(np.sin(2*np.pi*55*tt)*np.exp(-tt/.12),tt,1.05)),.024),t,g)
def skigni(t,g=.6): n,tt=_n(2.1); add(sfx,_st(_g5(_n5(n,110,2400)*np.minimum(1,tt/.04)*(np.exp(-tt/.35)+.2*np.exp(-tt/.9))+1.0*np.sin(_wh(2.1,44+110*np.exp(-tt/.07)))*np.exp(-tt/.35)+.3*np.tanh(3*np.sin(_wh(2.1,146.8*(1+.02*np.sin(2*np.pi*27*tt)))))*np.exp(-tt/.5)),.026),t,g)
def bonejw(t,k=4,g=.3):
    for i in range(int(k)): n,tt=_n(.14); add(sfx,_st(_g5(np.sin(2*np.pi*(880+140*(i%2))*tt)*np.exp(-tt/.012)+.5*_n5(n,900,3200)*np.exp(-tt/.008)),.006),t+i*.12,g)
def firrid(t,d=2.2,g=.46): n,tt,u=_p5(d); w=_wh(d,52+46*np.sin(np.pi*u)); add(sfx,_st(_g5(np.tanh(3*np.sin(w)+1.4*np.sin(2*w))*.8+_n5(n,250,2200)*(.7+.3*np.sin(2*np.pi*11*tt)))*np.sin(np.pi*u)**.6,.028),t,g)
def websht(t,g=.38): n,tt=_n(.7); add(sfx,_st(_g5(_n5(n,1300,5000)*np.exp(-tt/.05)+.8*np.sin(_wh(.7,900*np.exp(-tt/.12)+180))*np.exp(-tt/.12)+.4*_r5(_n5(n,600,2600)*np.exp(-tt/.02),tt,.22)),.014),t,g)
def swngby(t,d=1.3,g=.28): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,250,1500)*np.sin(np.pi*u)**3),.034),t,g)
def shotfa(t,g=.54): n,tt=_n(1.5); add(sfx,_st(_g5(_n5(n,180,4200)*np.exp(-tt/.05)+np.sin(_wh(1.5,50+160*np.exp(-tt/.025)))*np.exp(-tt/.14)+.3*_n5(n,200,1100)*np.exp(-tt/.4)),.024),t,g)
def gaspsm(t,g=.24): n,tt,u=_p5(.45); add(sfx,_st(_g5(_n5(n,900,3000)*np.sin(np.pi*u)**.7*(.4+u)),.01),t,g)
def nopecr(t,g=.34):
    for q in(0,.15): n,tt=_n(.28); add(sfx,_st(_g5(np.tanh(2*np.sin(2*np.pi*(174.6 if q else 196)*tt))*np.minimum(1,tt/.01)*np.minimum(1,(.28-tt)/.04)),.01),t+q,g)
def ringpi(t,g=.38): n,tt=_n(2.); add(sfx,_st(_g5(_b5(1046.5,tt,.6,((1,1),(1.503,.6),(2.99,.3)))+.3*_b5(523.3,tt,.8)),.02),t,g)
def morntw(t,k=5,g=.2):
    for i in range(int(k)): n,tt=_n(.22); add(sfx,_g5(np.sin(_wh(.22,2093*(1+.12*np.sin(2*np.pi*(13+i)*tt))))*np.sin(np.pi*tt/.22)),t+i*.17+.05*(i%2),g,-.5+.25*i)
def strngr(t,g=.3):
    for q,f in((0,349.2),(.3,329.6)): n,tt=_n(1.1); add(sfx,_st(_g5((np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*2.01*tt))*np.minimum(1,tt/.05)*np.exp(-tt/.3)),.016),t+q,g)
def flmfad(t,d=1.5,g=.28): n,tt,u=_p5(d); add(sfx,_st(_g5((np.sin(2*np.pi*18*tt)>.75)*_n5(n,900,3400)+.5*np.sin(_wh(d,440*(1-.3*u)+6*np.sin(2*np.pi*4*tt))))*(1-u)**.8*np.minimum(1,tt/.03),.012),t,g)
def ringbk(t,g=.48): n,tt=_n(2.2); add(sfx,_st(_g5(_b5(932.3,tt,.12,((1,1),(1.41,.8),(2.3,.5)))+.6*_n5(n,1500,5000)*np.exp(-tt/.03)+.6*np.sin(_wh(2.2,466*2**(-.9*np.minimum(1,tt/1.4))))*np.exp(-tt/.6)+.25*_n5(n,2500,6500)*np.exp(-tt/.5)),.022),t,g)
def lonewn(t,g=.38): n,tt=_n(2.6); add(sfx,_st(_g5(sum(np.sin(_wh(2.6,f*(1+.004*np.sin(2*np.pi*4.6*tt))))*a for f,a in((220,1),(261.6,.7),(329.6,.55)))*np.minimum(1,tt/.25)*np.exp(-np.maximum(0,tt-.3)/.7)),.022),t,g)
def beatme(t,k=2,g=.4):
    for i in range(int(k)):
        for q,a in((0,1),(.19,.7)): n,tt=_n(.4); add(sfx,_st(_g5(np.sin(2*np.pi*(56*tt+1.2*(1-np.exp(-tt/.03))))*np.exp(-tt/.08)),.008),t+i*.72+q,g*a)
def crdlcr(t,k=3,g=.24):
    for i in range(int(k)): n,tt=_n(.42); add(sfx,_st(_g5(np.tanh(2*np.sin(_wh(.42,(310 if i%2 else 260)+90*np.sin(np.pi*tt/.42))))*(np.sin(2*np.pi*37*tt)>-.2)*np.sin(np.pi*tt/.42)),.012),t+i*.6,g)
def hexopn(t,g=.46): n,tt=_n(1.9); add(sfx,_st(_g5(sum(np.sin(_wh(1.9,f*2**(1.0*np.minimum(1,tt/.6)))+2*np.sin(2*np.pi*9*tt)) for f in(146.8,220,293.7))*np.minimum(1,tt/.2)*np.exp(-np.maximum(0,tt-.6)/.4)+.5*_n5(n,700,3200)*np.exp(-((tt-.55)/.2)**2)),.024),t,g)
def twinpp(t,g=.36):
    for q,f in((0,880),(.2,1174.7)): n,tt=_n(.7); add(sfx,_st(_g5(np.sin(_wh(.7,f*(1+.5*np.exp(-tt/.03))))*np.exp(-tt/.12)+.5*_b5(f*2,tt,.16)),.012),t+q,g)
def huhhum(t,g=.28):
    for q,f in((0,293.7),(.22,415.3)): n,tt=_n(.6); add(sfx,_st(_g5((np.sin(2*np.pi*f*tt)+.35*np.sin(6*np.pi*f*tt))*np.minimum(1,tt/.015)*np.exp(-tt/.13)),.012),t+q,g)
def crkbdy(t,g=.4):
    for i in range(4): n,tt=_n(.3); add(sfx,_st(_g5(_n5(n,500,3200)*np.exp(-tt/.02)+.5*np.sin(2*np.pi*120*tt)*np.exp(-tt/.05)),.014),t+i*.16+.03*(i%2),g*(.6+.13*i))
def soulbk(t,g=.58): n,tt=_n(2.2); add(sfx,_st(_g5(np.sin(_wh(2.2,42+140*np.exp(-tt/.05)))*np.exp(-tt/.35)+_n5(n,300,4200)*np.exp(-tt/.12)+.6*sum(_r5(_b5(f,tt,.18),tt,.05+i*.09) for i,f in enumerate((1245,988,1480,830,1109,740)))),.028),t,g)
def shardin(t,d=1.2,g=.38): n,tt,u=_p5(d); add(sfx,_st(_g5(sum(np.sin(_wh(d,f*2**(.8*u*u))) for f in(415.3,622.3,740))*u**.7*np.minimum(1,(1-u)/.06)+.5*_r5(_b5(155.6,tt,.2),tt,d*.86)),.02),t,g)
def dreads(t,d=1.7,g=.44): n,tt,u=_p5(d); add(sfx,_st(_g5(np.tanh(2*np.sin(_wh(d,49)))+np.tanh(2*np.sin(_wh(d,51.9)))+.6*_n5(n,100,700)*u)*u**.8*np.minimum(1,(1-u)/.08),.026),t,g)
def claimh(t,g=.58): n,tt=_n(2.2); add(sfx,_st(_g5(1.2*np.sin(_wh(2.2,36+120*np.exp(-tt/.08)))*np.exp(-tt/.45)+_n5(n,130,2000)*np.exp(-tt/.25)+.5*sum(np.tanh(1.6*np.sin(2*np.pi*f*tt)) for f in(77.8,116.5,164.8))*np.exp(-tt/.5)),.026),t,g)
def lullab(t,g=.26):
    for i,(q,f) in enumerate(((0,880),(.3,1046.5),(.6,1174.7),(.9,1046.5),(1.2,880),(1.5,784))): n,tt=_n(1.1); add(sfx,_st(_g5(_b5(f,tt,.26,((1,1),(3.01,.2),(5.6,.08)))),.012),t+q,g)
def pulldn(t,d=2.2,g=.5): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,250,2600)*u**1.4*(.7+.3*np.sin(2*np.pi*(6+14*u)*tt))*np.minimum(1,(1-u)/.04)+.8*np.sin(_wh(d,330*2**(-1.8*u)+26*np.sin(2*np.pi*8*tt)))*np.sin(np.pi*u)**.6),.028),t,g)
def emptys(t,g=.36): n,tt=_n(2.4); add(sfx,_st(_g5(np.sin(_wh(2.4,69.3))*np.minimum(1,tt/.1)*np.exp(-tt/.6)+.35*np.sin(_wh(2.4,554.4*(1-.01*tt)))*np.minimum(1,tt/.3)*np.exp(-tt/.7)+.15*_n5(n,300,1100)*np.exp(-tt/.8)),.024),t,g)
def kndspl(t,g=.34): n,tt=_n(1.9); add(sfx,_st(_g5(sum(np.sin(2*np.pi*f*tt+1.2*np.sin(2*np.pi*3*tt))*np.minimum(1,tt/(.1+i*.12)) for i,f in enumerate((233.1,293.7,349.2,440)))*np.exp(-tt/.6)),.022),t,g)
def erasem(t,d=1.8,g=.34): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,1000,4000)*np.abs(np.sin(2*np.pi*2.6*tt))+.6*np.sin(_wh(d,880*2**(-1.*u))))*(1-u)**.6*np.minimum(1,tt/.05),.016),t,g)
def heartk(t,g=.36): n,tt=_n(.9); add(sfx,_st(_g5(_n5(n,600,3400)*np.exp(-tt/.025)+.7*_r5(_n5(n,900,3800)*np.exp(-tt/.03),tt,.17)+.6*np.sin(2*np.pi*98*tt)*np.exp(-tt/.12)),.014),t,g)
def oopsdv(t,g=.36): n,tt=_n(.9); add(sfx,_st(_g5(np.tanh(1.6*np.sin(_wh(.9,220*2**(-.9*np.minimum(1,tt/.6)))))*np.minimum(1,tt/.02)*np.exp(-tt/.4)),.014),t,g)
def motmag(t,d=1.8,g=.42): n,tt,u=_p5(d); add(sfx,_st(_g5(sum(np.sin(_wh(d,f*(1+.25*u)+8*np.sin(2*np.pi*5*tt)))*a for f,a in((174.6,1),(261.6,.8),(349.2,.7),(523.3,.4)))+.4*_n5(n,900,3000)*u)*np.sin(np.pi*u*.9+.05)**.7,.026),t,g)
def riptch(t,d=1.1,g=.46): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,350,3000)*(.3+.7*(np.sin(2*np.pi*(14+30*u)*tt)>0))*u+.7*np.tanh(3*np.sin(_wh(d,82+90*u)))*u**.6)*np.minimum(1,(1-u)/.04),.022),t,g)
def devbom(t,g=.62): n,tt=_n(2.6); add(sfx,_st(_g5(1.3*np.sin(_wh(2.6,34+150*np.exp(-tt/.06)))*np.exp(-tt/.5)+_n5(n,150,4000)*np.exp(-tt/.17)+.5*sum(np.sin(2*np.pi*f*tt) for f in(523.3,698.5,880))*np.minimum(1,tt/.2)*np.exp(-tt/.7)*.4),.028),t,g)
def newlif(t,k=6,g=.28):
    for i in range(int(k)): n,tt=_n(1.4); add(sfx,_st(_g5((np.sin(2*np.pi*(349.2,440,523.3,698.5,880,1046.5)[i%6]*tt)+.3*np.sin(4*np.pi*(349.2,440,523.3,698.5,880,1046.5)[i%6]*tt))*np.minimum(1,tt/.03)*np.exp(-tt/.4)),.018),t+i*.13,g*.8)
def spdrun(t,g=.34): n,tt,u=_p5(.6); add(sfx,_st(_g5(_n5(n,600,3600)*np.exp(-((u-.4)/.13)**2)+.5*np.sin(_wh(.6,500+900*u))*np.sin(np.pi*u)**3),.03),t,g)
def tvknob(t,g=.32): n,tt=_n(.9); add(sfx,_st(_g5(_b5(700,tt,.02)+.8*_n5(n,1200,4800)*np.exp(-((tt-.25)/.13)**2)),.012),t,g)
def stmpno(t,g=.4): n,tt=_n(.5); add(sfx,_st(_g5(np.sin(2*np.pi*(96*tt+1.5*(1-np.exp(-tt/.015))))*np.exp(-tt/.07)+.6*_n5(n,500,2200)*np.exp(-tt/.02)),.012),t,g)
def barbel(t,g=.28): n,tt=_n(1.3); add(sfx,_st(_g5(_b5(1567.98,tt,.3,((1,1),(2.7,.5),(4.1,.2)))),.012),t,g)
def hoodma(t,g=.44): n,tt=_n(1.6); add(sfx,_st(_g5(_n5(n,160,1500)*np.exp(-((tt-.2)/.12)**2)+.7*sum(np.sin(2*np.pi*f*tt+2*np.sin(2*np.pi*6*tt)) for f in(110,155.6,233.1))*np.minimum(1,tt/.25)*np.exp(-tt/.45)*.5),.024),t,g)
def castbl(t,g=.44): n,tt=_n(2.6); add(sfx,_st(_g5(_b5(146.8,tt,.9,((1,1),(2,.6),(2.4,.5),(3,.3),(4.5,.2)))),.02),t,g)
def cagesh(t,g=.46): n,tt=_n(1.2); add(sfx,_st(_g5(sum(_r5(_b5(f,tt,.12),tt,q) for f,q in((277,0),(415,.05),(370,.11)))+.7*np.sin(2*np.pi*70*tt)*np.exp(-tt/.1)+.4*_n5(n,500,2600)*np.exp(-tt/.03)),.018),t,g)
def saidno(t,g=.62): n,tt=_n(2.4); add(sfx,_st(_g5(1.1*np.sin(_wh(2.4,55+130*np.exp(-tt/.05)))*np.exp(-tt/.35)+.9*sum(np.sin(2*np.pi*f*tt)*a for f,a in((174.6,1),(261.6,.8),(349.2,.8),(440,.6),(698.5,.3)))*np.minimum(1,tt/.02)*np.exp(-tt/.7)*.5+.5*_n5(n,500,3500)*np.exp(-tt/.06)),.026),t,g)
def chnbrk(t,k=6,g=.34):
    for i in range(int(k)): n,tt=_n(.6); add(sfx,_g5(_b5((830.6,1108.7,987.8,1318.5,740,1480)[i%6],tt,.09,((1,1),(1.6,.6),(2.9,.35)))+.3*_n5(n,1500,4500)*np.exp(-tt/.012)),t+i*.09,g*(1-.08*i),-.6+.24*i)
def rainsf(t,d=2.4,g=.24): n,tt,u=_p5(d); add(sfx,_st(_g5(_n5(n,1000,5200)*(.8+.2*np.sin(2*np.pi*.9*tt)))*np.sin(np.pi*u)**.5,.03),t,g)
def dawnwm(t,g=.42): n,tt=_n(3.0); add(sfx,_st(_g5(sum(np.sin(_wh(3.,f*(1+.003*np.sin(2*np.pi*(4+i)*tt))))*np.minimum(1,tt/(.15+.12*i)) for i,f in enumerate((174.6,220,261.6,349.2,440)))*np.exp(-np.maximum(0,tt-.8)/.7)),.024),t,g)
def ashupw(t,k=6,g=.2):
    for i in range(int(k)): n,tt=_n(.9); add(sfx,_st(_g5(np.sin(_wh(.9,(698.5,784,880,1046.5,1174.7,1396.9)[i%6]*(1+.02*tt)))*np.minimum(1,tt/.04)*np.exp(-tt/.22)),.016),t+i*.15,g)
FX.update({k:v for k,v in list(globals().items()) if callable(v) and k in 'nibscr quilfl coinsh suavst unmask devnam soulsl hourgl warnpl cloaks shdgrw shapes powrup paprun waxsea brnppr crowdy revver landbk montor curegl fallbk crashb lensgl smprnt shackl flament skigni bonejw firrid websht swngby shotfa gaspsm nopecr ringpi morntw strngr flmfad ringbk lonewn beatme crdlcr hexopn twinpp huhhum crkbdy soulbk shardin dreads claimh lullab pulldn emptys kndspl erasem heartk oopsdv motmag riptch devbom newlif spdrun tvknob stmpno barbel hoodma castbl cagesh saidno chnbrk rainsf dawnwm ashupw'.split()})
