# fx_celes.py: effects of clip 33: giants of armour, a living universe, seeds, a flood, a verdict, a planet that hatches. every name is new
def _n4(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _g4(x): return x/(np.abs(x).max()+1e-9)
def _b4(f,tt,q,par=((1,1),(2.32,.45),(3.85,.2))): return sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(q/r**.6)) for r,a in par)
def _r4(x,tt,q): return np.roll(x,int(q*SR))*(tt>=q)
def _p4(d): n,tt=_n(d); return n,tt,tt/d
def towncr(t,d=1.7,g=.28): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,350,1300)*(.5+.5*np.sin(2*np.pi*2.7*tt)*np.sin(2*np.pi*4.3*tt))+.4*np.sin(_wh(d,370+30*np.sin(2*np.pi*3*tt)))*(np.sin(2*np.pi*1.7*tt)>.7))*np.sin(np.pi*u)**.6,.03),t,g)
def zoomaw(t,d=1.4,g=.42): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,420*2**(-2.6*u)))+.6*_n4(n,200,1600)*(1-u)+.7*np.sin(_wh(d,61)))*np.sin(np.pi*u)**.6,.03),t,g)
def shipby(t,g=.26): n,tt,u=_p4(1.1); add(sfx,_st(_g4(np.tanh(2*np.sin(_wh(1.1,330-150*u+20*np.sin(2*np.pi*23*tt))))*.6+_n4(n,600,3000))*np.exp(-((u-.45)/.2)**2),.03),t,g)
def whosit(t,g=.3):
    for q,f in((0,246.9),(.19,293.7),(.38,370)): n,tt=_n(.7); add(sfx,_st(_g4(np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*2*tt)*np.exp(-tt/.1)+.2*np.sin(2*np.pi*f*5*tt)*np.exp(-tt/.02))*np.minimum(1,tt/.012)*np.exp(-tt/.2),.012),t+q,g)
def armorw(t,g=.52):  # a mountain of metal wakes up
    n,tt=_n(2.2); add(sfx,_st(_g4(sum(np.tanh(1.6*np.sin(2*np.pi*f*tt+i))*a for i,(f,a) in enumerate(((46.2,1),(61.7,.8),(92.5,.6),(123.5,.4))))*np.minimum(1,tt/.05)*np.exp(-tt/.6)+.5*_b4(185,tt,.7)+.5*_n4(n,400,3000)*np.exp(-tt/.05)),.024),t,g)
def sunign(t,g=.46): n,tt=_n(1.8); add(sfx,_st(_g4(_n4(n,300,2600)*np.minimum(1,tt/.25)*np.exp(-tt/.4)+sum(np.sin(_wh(1.8,f*2**(.6*np.minimum(1,tt/.35)))) for f in(123.5,185,311))*.4*np.minimum(1,tt/.1)*np.exp(-tt/.6)),.024),t,g)
def treepo(t,k=7,g=.24):
    for i in range(k): n,tt=_n(.3); add(sfx,_g4(np.sin(_wh(.3,(246.9,311,370,466,494,622,740)[i%7]*(1+.8*np.exp(-tt/.02))))*np.exp(-tt/.06)+.3*_n4(n,1200,4000)*np.exp(-tt/.015)),t+i*.1,g,-.6+.2*i)
def erasew(t,g=.6): n,tt=_n(1.9); add(sfx,_st(_g4(np.sin(_wh(1.9,36+150*np.exp(-tt/.06)))*np.exp(-tt/.38)*1.4+_n4(n,250,5000)*np.exp(-tt/.09)+.3*_n4(n,1200,4000)*np.exp(-((tt-.5)/.3)**2)),.028),t,g)
def lookup(t,g=.32): n,tt,u=_p4(1.3); add(sfx,_st(_g4(np.sin(_wh(1.3,123.5*2**(1.4*u)))+.5*np.sin(_wh(1.3,185*2**(1.4*u))))*np.sin(np.pi*u)**.8,.02),t,g)
def tapeup(t,d=.8,g=.34): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,1300,5200)*(.4+.6*(np.sin(2*np.pi*(18+22*u)*tt)>0))*np.minimum(1,(1-u)/.05)+.6*_r4(np.sin(2*np.pi*330*tt)*np.exp(-tt/.02),tt,d*.94)),.01),t,g)
def tinyme(t,g=.24): n,tt=_n(.4); add(sfx,_st(_g4(np.sin(_wh(.4,1480+300*np.sin(2*np.pi*14*tt)))*np.exp(-tt/.1)),.006),t,g)
def planep(t,d=1.7,g=.26): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,200,900)+.5*np.sin(_wh(d,210*(1.1-.2*u))))*np.sin(np.pi*u)**1.4,.04),t,g)
def plates(t,k=5,g=.36):
    for i in range(k): n,tt=_n(.7); add(sfx,_st(_g4(_b4((174,233,196,262,220)[i%5],tt,.16,((1,1),(2.7,.8),(4.6,.6),(7.1,.3)))+_n4(n,500,2800)*np.exp(-tt/.02)),.01),t+i*.17,g*(.75+.06*i))
def mutehm(t,g=.34): n,tt=_n(1.5); add(sfx,_st(_g4(np.sin(_wh(1.5,92.5))+.6*np.sin(_wh(1.5,93.6))+.2*np.sin(_wh(1.5,277)))*np.minimum(1,tt/.2)*np.exp(-tt/.5),.02),t,g)
def manyun(t,k=9,g=.2):
    for i in range(k): n,tt=_n(.8); add(sfx,_st(_g4(np.sin(_wh(.8,(311,370,466,554,622,740,831,932,1109)[i%9]*(1+.01*np.sin(2*np.pi*6*tt))))*np.minimum(1,tt/.03)*np.exp(-tt/.2)),.012),t+i*.09,g)
def oneeye(t,g=.42):  # the first universe opens its eyes
    n,tt=_n(2.6); add(sfx,_st(_g4(sum(np.sin(_wh(2.6,f*(1+.006*np.sin(2*np.pi*(.7+.3*i)*tt))))*a for i,(f,a) in enumerate(((61.7,1),(92.5,.8),(155.6,.6),(233.1,.45),(370,.3))))*np.minimum(1,tt/.7)*np.exp(-np.maximum(0,tt-.7)/.8)+.2*_n4(n,500,1800)*np.exp(-((tt-.7)/.25)**2)),.03),t,g)
def thinkb(t,g=.28):
    for q,f in((0,554),(.14,740),(.28,932)): n,tt=_n(.35); add(sfx,_st(_g4(np.sin(_wh(.35,f*(1+.3*np.exp(-tt/.03))))*np.sin(np.pi*tt/.35)),.01),t+q,g)
def twocmp(t,g=.44):
    for q,f,p in((0,69.3,-.5),(.32,138.6,.5)): n,tt=_n(1.); add(sfx,_g4(np.tanh(2*np.sin(2*np.pi*f*tt))*np.exp(-tt/.25)+_n4(n,200,1800)*np.exp(-tt/.04)+.4*_b4(f*4,tt,.2)),t+q,g,p)
def lockst(t,g=.42): n,tt=_n(1.); add(sfx,_st(_g4(sum(_r4(_n4(n,900,3600)*np.exp(-tt/.012)+np.sin(2*np.pi*f*tt)*np.exp(-tt/.04),tt,q) for q,f in((0,210),(.14,160),(.3,98)))),.012),t,g)
def marcha(t,k=4,g=.32,s=.42):
    for i in range(k): n,tt=_n(.6); add(sfx,_st(_g4(np.sin(_wh(.6,38+44*np.exp(-tt/.04)))*np.exp(-tt/.13)+.5*_n4(n,250,1400)*np.exp(-tt/.03)+.25*_b4(290,tt,.06)),.012),t+i*s,g)
def colbur(t,k=6,g=.28):
    for i in range(k): n,tt=_n(1.); f=(246.9,311.1,370,466.2,554.4,622.3)[i%6]; add(sfx,_st(_g4(np.sin(2*np.pi*f*tt+1.2*np.exp(-tt/.1)*np.sin(2*np.pi*f*3*tt))*np.exp(-tt/.28)+.3*_n4(n,1500,5000)*np.exp(-tt/.02)),.014),t+i*.085,g)
def proudh(t,g=.4):
    for q,f in((0,185),(.22,246.9),(.44,370)): n,tt=_n(1.3); add(sfx,_st(_g4(sum(np.sin(2*np.pi*f*h*tt)/h**1.2 for h in range(1,7)))*np.minimum(1,tt/.05)*np.exp(-tt/.4),.016),t+q,g*.85)
def titclh(t,k=4,g=.44):
    for i in range(k): n,tt=_n(1.); add(sfx,_st(_g4(_b4(130+37*(i%3),tt,.3,((1,1),(2.43,.9),(3.9,.7),(5.7,.5)))+np.sin(2*np.pi*48*tt)*np.exp(-tt/.12)+_n4(n,700,5000)*np.exp(-tt/.02)),.014),t+(0,.34,.55,.98)[i%4],g*(.8+.07*i))
def firstx(t,g=.7): n,tt=_n(2.7); add(sfx,_st(_g4(np.sin(_wh(2.7,32+130*np.exp(-tt/.07)))*np.exp(-tt/.55)*1.5+_n4(n,150,4500)*np.exp(-tt/.16)*1.2+_n4(n,900,3800)*np.exp(-((tt-.8)/.5)**2)*.3+.25*_b4(233,tt,.9)),.034),t,g)
def cracku(t,g=.42): n,tt=_n(.8); add(sfx,_st(_g4(sum(_r4(_n4(n,500+150*i,3000+500*i)*np.exp(-tt/.015),tt,.05+.09*i-.004*i*i) for i in range(6))),.014),t,g)
def rebir(t,k=8,g=.24):
    for i in range(k): n,tt=_n(1.1); f=246.9*2**((0,4,7,11,14,18,21,23)[i%8]/12); add(sfx,_st(_g4(np.sin(_wh(1.1,f*(.7+.3*np.minimum(1,tt/.09))))*np.minimum(1,tt/.03)*np.exp(-tt/.33)+.15*np.sin(2*np.pi*f*4*tt)*np.exp(-tt/.05)),.014),t+i*.11,g)
def sprout(t,d=1.5,g=.34): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,146.8*2**(1.9*u)+9*np.sin(2*np.pi*12*tt)))*np.sin(np.pi*u)**.5+.4*_n4(n,900,3400)*(rng.random(n)>.9)*2*np.sin(np.pi*u)),.018),t,g)
def petals(t,k=6,g=.26):
    for i in range(k): n,tt=_n(1.2); add(sfx,_st(_b4((493.9,622.3,740,932.3,1108.7,1244.5)[i%6],tt,.36,((1,1),(3.95,.2))),.014),t+i*.075,g*.8)
def drifgi(t,d=2.1,g=.34): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,120,620)*(.7+.3*np.sin(2*np.pi*1.4*tt))+.7*np.sin(_wh(d,77.8+4*np.sin(2*np.pi*.9*tt))))*np.sin(np.pi*u)**.8,.05),t,g)
def seedsc(t,d=1.1,g=.3): 
    for i in range(16): n,tt=_n(.09); add(sfx,_g4(np.sin(_wh(.09,1700+900*rnd4(i)))*np.exp(-tt/.015)+.6*_n4(n,2500,7000)*np.exp(-tt/.01)),t+d*(i/16)**.85,g*(.6+.4*rnd4(i+5)),-.6+1.2*rnd4(i+9))
def rnd4(i): return (np.sin(i*127.1)*43758.5453)%1
def planbl(t,g=.34): n,tt=_n(1.2); add(sfx,_st(_g4(np.sin(_wh(1.2,196*2**(.8*np.minimum(1,tt/.25))))*np.exp(-tt/.3)+.6*np.sin(_wh(1.2,294*2**(.8*np.minimum(1,tt/.25))))*np.exp(-tt/.25)+.3*_n4(n,1500,5000)*np.exp(-tt/.1)),.016),t,g)
def soilh(t,k=3,g=.32):
    for i in range(k): n,tt=_n(.35); add(sfx,_g4(_n4(n,250,1700)*np.sin(np.pi*np.minimum(1,tt/.2))**1.5+np.sin(_wh(.35,130))*np.exp(-tt/.03)),t+i*.36,g,(-.2,.2,0)[i%3])
def birdsm(t,g=.24):
    for i in range(5): n,tt=_n(.16); add(sfx,_g4(np.sin(_wh(.16,2100+700*np.sin(2*np.pi*(9+i)*tt)))*np.sin(np.pi*tt/.16)),t+(0,.15,.29,.62,.76)[i],g,(.5,.4,.5,-.5,-.4)[i])
def rulerk(t,k=5,g=.28):
    for i in range(k): n,tt=_n(.2); add(sfx,_g4(np.sin(2*np.pi*(494+82*i)*tt)*np.exp(-tt/.03)+.5*_n4(n,900,3000)*np.exp(-tt/.008)),t+i*.11,g)
def loomin(t,d=1.8,g=.42): n,tt,u=_p4(d); add(sfx,_st(_g4(np.tanh(1.8*np.sin(_wh(d,46.2+16*u)))+.7*np.tanh(1.8*np.sin(_wh(d,69.3+24*u)))+.3*_n4(n,200,900))*u**.8*np.minimum(1,(1-u)/.12),.026),t,g)
def targer(t,g=.36):
    for q in(0,.2): n,tt=_n(.3); add(sfx,_st(_g4(np.sin(2*np.pi*622*tt)+.5*np.sin(2*np.pi*933*tt))*np.minimum(1,tt/.004)*np.exp(-tt/.07),.008),t+q,g)
def genray(t,d=1.8,g=.38): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,233+90*np.sin(2*np.pi*6*tt)))*np.sin(_wh(d,37))+.6*np.sin(_wh(d,466*2**(.5*u)))+.4*_n4(n,1000,4000)*(np.sin(2*np.pi*12*tt)>.2))*np.sin(np.pi*u)**.6,.022),t,g)
def etglow(t,g=.42):
    for i,f in enumerate((246.9,370,466.2,554.4,740)): n,tt=_n(1.9); add(sfx,_st(_g4(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+i))*np.minimum(1,tt/.08)*np.exp(-tt/.6),.018),t+i*.06,g*.55)
def monstr(t,k=5,g=.36):
    for i in range(k): n,tt=_n(.5); f=(98,147,220,123,185)[i%5]; add(sfx,_g4(filt(np.tanh(3*np.sin(_wh(.5,f*(1+.35*np.sin(2*np.pi*(5+2*i)*tt))))),[150,1800],'band')*np.sin(np.pi*tt/.5)**.6+.3*_n4(n,400,1500)*np.sin(np.pi*tt/.5)),t+i*.15,g,(-.6,-.3,0,.3,.6)[i%5])
def hopdif(t,k=5,g=.26):
    for i in range(k): n,tt=_n(.3); add(sfx,_g4(np.sin(_wh(.3,(262,392,311,523,440)[i%5]*(1+1.2*tt/.3)))*np.sin(np.pi*tt/.3)),t+i*.12,g,(-.6,-.3,0,.3,.6)[i%5])
def tyrant(t,g=.4):
    for q,f in((0,116.5),(.2,116.5),(.4,164.8)): n,tt=_n(.8); add(sfx,_st(_g4(filt(np.sign(np.sin(2*np.pi*f*tt))+np.sign(np.sin(2*np.pi*f*1.5*tt)),1500,'low'))*np.minimum(1,tt/.03)*np.exp(-tt/.22),.014),t+q,g)
def charge(t,d=1.6,g=.4): n,tt,u=_p4(d); add(sfx,_st(_g4(filt(sum(np.sin(_wh(d,f*(1+.05*np.sin(2*np.pi*(4+i)*tt+i)))) *(np.sin(2*np.pi*(2.5+.6*i)*tt+i)>-.3) for i,f in enumerate((165,196,247,294,330))),[200,1900],'band')+.8*_n4(n,150,700)*np.abs(np.sin(2*np.pi*5.5*tt)))*np.sin(np.pi*u)**.5,.03),t,g)
def slamgi(t,g=.7): n,tt=_n(2.3); add(sfx,_st(_g4(np.sin(_wh(2.3,34+95*np.exp(-tt/.05)))*np.exp(-tt/.42)*1.5+_n4(n,150,2600)*np.exp(-tt/.1)+.35*_n4(n,300,1200)*np.exp(-((tt-.55)/.4)**2)+.3*_b4(155,tt,.4)),.03),t,g)
def swinga(t,g=.42): n,tt,u=_p4(.55); add(sfx,_st(_g4(_n4(n,250,2200)*np.sin(np.pi*u)**2+.5*np.sin(_wh(.55,240-160*u))*np.sin(np.pi*u)),.02),t,g)
def floodw(t,d=2.8,g=.58): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,110,1300)*np.minimum(1,u/.35)**1.6*(.75+.25*np.sin(2*np.pi*1.3*tt))+.6*_n4(n,1500,5500)*np.exp(-((u-.5)/.28)**2)+.6*np.sin(_wh(d,45))*np.sin(np.pi*u))*np.minimum(1,(1-u)/.3),.05),t,g)
def godhor(t,g=.44):
    for i,(q,f) in enumerate(((0,146.8),(.36,220))): n,tt=_n(1.6); add(sfx,_st(_g4(sum(np.sin(2*np.pi*f*h*tt+h)/h*(1-np.exp(-tt/(.03*h))) for h in range(1,9)))*np.exp(-tt/.5),.02),t+q,g)
def soulsg(t,d=1.7,g=.38): n,tt,u=_p4(d); add(sfx,_st(_g4(sum(np.sin(_wh(d,f*2**(.5*u)*(1+.006*np.sin(2*np.pi*5*tt+i))))*a for i,(f,a) in enumerate(((220,1),(277.2,.7),(329.6,.7),(440,.5))))+.4*_n4(n,1500,4500)*u)*u**.7*np.minimum(1,(1-u)/.08),.022),t,g)
def ironwk(t,k=3,g=.38,s=.36):
    for i in range(k): n,tt=_n(.6); add(sfx,_st(_g4(_b4(205,tt,.08,((1,1),(2.9,.7),(5.2,.4)))+np.sin(2*np.pi*66*tt)*np.exp(-tt/.08)+.5*_n4(n,800,3500)*np.exp(-tt/.015)),.01),t+i*s,g)
def swordu(t,g=.4): n,tt=_n(1.3); add(sfx,_st(_g4(_n4(n,1700,7000)*np.exp(-((tt-.12)/.08)**2)+_b4(622,tt,.45,((1,1),(2.76,.6),(5.4,.3)))*np.minimum(1,tt/.12)),.014),t,g)
def meltar(t,d=2.,g=.5): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,900,5000)*np.exp(-tt/.7)*(.6+.4*rng.random(n))+.9*np.sin(_wh(d,330*2**(-2.3*u)+12*np.sin(2*np.pi*7*tt)))*np.sin(np.pi*u)**.6+sum(_r4(np.sin(_wh(d,190+60*i))*np.exp(-tt/.05),tt,.7+.27*i) for i in range(4))*.6),.024),t,g)
def judgeg(t,g=.56): n,tt=_n(2.6); add(sfx,_st(_g4(_b4(61.7,tt,1.3,((1,1),(1.5,.6),(2.02,.8),(3.1,.5),(4.7,.3),(6.9,.15)))+.6*_n4(n,150,900)*np.exp(-tt/.08)),.026),t,g)
def yearfl(t,d=1.3,g=.26):
    for i in range(20): n,tt=_n(.08); add(sfx,_g4(_n4(n,1200,5200)*np.exp(-tt/.014)+.4*np.sin(2*np.pi*(300+22*i)*tt)*np.exp(-tt/.02)),t+d*(i/20),g*.8,(-.25,.25)[i%2])
def thumup(t,g=.46):
    for q,c in((0,(246.9,311.1,370)),(.2,(311.1,370,493.9)),(.4,(370,466.2,622.3))): n,tt=_n(1.3); add(sfx,_st(_g4(sum(np.sin(2*np.pi*f*tt+.7*np.exp(-tt/.1)*np.sin(2*np.pi*f*tt)) for f in c))*np.minimum(1,tt/.01)*np.exp(-tt/.35),.014),t+q,g*.7)
def thumdn(t,g=.52): n,tt=_n(1.6); add(sfx,_st(_g4(np.tanh(2.2*np.sin(_wh(1.6,196*2**(-1.8*np.minimum(1,tt/.45)))))*np.exp(-tt/.4)+_r4(np.sin(2*np.pi*41*tt)*np.exp(-tt/.25)*1.4+_n4(n,150,1200)*np.exp(-tt/.05),tt,.42)),.018),t,g)
def filmst(t,d=1.2,g=.26): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,700,3600)*np.exp(-((tt*21)%1)/.12)+.5*np.sin(_wh(d,146.8*(.6+.4*np.minimum(1,u*3)))))*np.minimum(1,(1-u)/.2),.012),t,g)
def eggrev(t,g=.44): n,tt=_n(1.6); add(sfx,_st(_g4(np.sin(_wh(1.6,311*(1-.35*np.minimum(1,tt/.5))))*np.exp(-tt/.4)+.7*np.sin(_wh(1.6,329.6*(1-.35*np.minimum(1,tt/.5))))*np.exp(-tt/.4)+sum(_r4(_b4(1100+150*i,tt,.02)+_n4(n,1500,5000)*np.exp(-tt/.006),tt,.02+.11*i) for i in range(3))*.7),.016),t,g)
def snoreg(t,k=2,g=.38,s=1.15):
    for i in range(k): n,tt,u=_p4(1.05); add(sfx,_st(_g4(filt(np.tanh(3*np.sin(_wh(1.05,52+6*np.sin(2*np.pi*21*tt)))),[80,700],'band')*np.sin(np.pi*np.minimum(1,u*1.8))**1.2+.5*_n4(n,400,1300)*np.sin(np.pi*np.clip((u-.55)/.45,0,1))),.02),t+i*s,g)
def emhear(t,k=3,g=.44,s=.62):
    for i in range(k):
        for q,a in((0,1),(.19,.7)): n,tt=_n(.5); add(sfx,_st(_g4(np.sin(_wh(.5,44+36*np.exp(-tt/.035)))*np.exp(-tt/.11)+.15*_n4(n,150,600)*np.exp(-tt/.04)),.012),t+i*s+q,g*a*(.8+.1*i))
def crowdg(t,d=1.5,g=.28): n,tt,u=_p4(d); add(sfx,_st(_g4(filt(sum(np.sin(_wh(d,f*(1+.04*np.sin(2*np.pi*(2+.7*i)*tt+i))))*(np.sin(2*np.pi*(1.9+.5*i)*tt+i)>-.1) for i,f in enumerate((175,208,247,294,349,415))),[250,2200],'band'))*u**.7*np.minimum(1,(1-u)/.1),.03),t,g)
def hatchx(t,g=.7): n,tt=_n(2.6); add(sfx,_st(_g4(sum(_r4(_n4(n,400,3400)*np.exp(-tt/.02),tt,q) for q in(0,.09,.16,.21))*.8+_r4(np.sin(_wh(2.6,33+120*np.exp(-tt/.06)))*np.exp(-tt/.5)*1.5+_n4(n,150,4000)*np.exp(-tt/.15),tt,.25)),.032),t,g)
def fadeal(t,d=2.2,g=.32): n,tt,u=_p4(d); add(sfx,_st(_g4(sum(np.sin(_wh(d,f*2**(-.3*u)))*a for f,a in((370,1),(466.2,.6),(554.4,.5)))+.5*_n4(n,1800,6000)*u)*(1-u)**1.3*np.minimum(1,tt/.05),.03),t,g)
def lonegi(t,g=.42): n,tt=_n(1.7); add(sfx,_st(_g4(_b4(77.8,tt,.6,((1,1),(2,.7),(3,.5),(4.02,.3)))+.6*np.sin(2*np.pi*38.9*tt)*np.exp(-tt/.4)),.02),t,g)
def plead(t,g=.32):
    for q,f in((0,277.2),(.26,246.9),(.52,293.7)): n,tt=_n(1.); add(sfx,_st(_g4(np.sin(_wh(1.,f*(1+.01*np.sin(2*np.pi*4.5*tt))))+.35*np.sin(_wh(1.,f*3)))*np.minimum(1,tt/.06)*np.exp(-tt/.3),.018),t+q,g)
def orbitp(t,k=5,g=.24):
    for i in range(k): n,tt=_n(.7); add(sfx,_g4(np.sin(_wh(.7,(494,622,740,932,1109)[i%5]*(1+.05*np.sin(2*np.pi*3*tt))))*np.minimum(1,tt/.015)*np.exp(-tt/.16)),t+i*.2,g,(-.5,0,.5,.2,-.3)[i%5])
def scaleb(t,g=.38): n,tt=_n(1.6); add(sfx,_st(_g4(_n4(n,350,1200)*np.abs(np.sin(2*np.pi*1.6*tt))**2*np.exp(-tt/.6)+sum(_r4(_b4(830+90*i,tt,.1),tt,.05+.42*i)*(1-.25*i) for i in range(3))),.014),t,g)
def quakes(t,d=2.,g=.5): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,70,420)*(.6+.4*np.sin(2*np.pi*9*tt))+.7*np.sin(_wh(d,39+5*np.sin(2*np.pi*4*tt)))+.5*_n4(n,700,2800)*(rng.random(n//700+1)>.8).repeat(700)[:n])*np.sin(np.pi*u)**.5,.035),t,g)
def ageswp(t,d=1.8,g=.3): n,tt,u=_p4(d); add(sfx,_st(_g4(sum(np.sin(_wh(d,f*(1+.5*u)))*np.exp(-((u-c)/.16)**2) for f,c in((147,.15),(196,.4),(247,.65),(330,.88)))+.35*_n4(n,600,2400)*np.sin(np.pi*u)),.024),t,g)
def standf(t,g=.46):
    for q,c in((0,(123.5,185,246.9)),(.28,(138.6,207.7,311.1))): n,tt=_n(1.4); add(sfx,_st(_g4(sum(np.tanh(1.7*np.sin(2*np.pi*f*tt)) for f in c)*np.minimum(1,tt/.02)*np.exp(-tt/.38)+.6*_n4(n,150,1200)*np.exp(-tt/.05)),.016),t+q,g)
def stoneg(t,d=2.,g=.54): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,200,2200)*(.35+.65*rng.random(n//1100+1).repeat(1100)[:n])*np.sin(np.pi*np.minimum(1,u*1.15))**.6+np.sin(_wh(d,170*2**(-1.6*u)))*np.sin(np.pi*u)*.7+_r4(np.sin(2*np.pi*43*tt)*np.exp(-tt/.2)*1.6+_n4(n,300,1500)*np.exp(-tt/.04),tt,1.4)),.022),t,g)
def wrathr(t,g=.62): n,tt=_n(1.9); add(sfx,_st(_g4(np.tanh(2.6*sum(np.sin(_wh(1.9,f*(1+.05*np.sin(2*np.pi*8.7*tt)))) for f in(55,77.8,116.5)))*np.minimum(1,tt/.06)*np.exp(-tt/.6)+.5*_n4(n,250,2200)*np.exp(-tt/.35)),.028),t,g)
def liftup(t,d=1.9,g=.4): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,110*2**(2*u)))+.6*np.sin(_wh(d,165*2**(2*u)))+.5*_n4(n,500,3200)*(.5+.5*np.sin(2*np.pi*(5+7*u)*tt)))*np.minimum(1,tt/.1)*(1-u)**.5,.024),t,g)
def memfl(t,k=3,g=.32,s=.28):
    for i in range(k): n,tt=_n(.8); add(sfx,_g4(_n4(n,1100,4500)*np.sin(np.pi*np.minimum(1,tt/.14))**2*.7+np.sin(2*np.pi*(415.3,493.9,329.6)[i%3]*tt)*np.minimum(1,tt/.05)*np.exp(-tt/.22)),t+i*s,g,(-.45,.45,0)[i%3])
def hoverv(t,d=2.1,g=.36): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,92.5+9*np.sin(2*np.pi*1.6*tt)))+.7*np.sin(_wh(d,130.8+12*np.sin(2*np.pi*1.6*tt+1)))+.2*np.sin(_wh(d,370+30*np.sin(2*np.pi*1.6*tt))))*np.minimum(1,u/.15)*np.minimum(1,(1-u)/.15),.022),t,g)
def farcld(t,d=2.,g=.28): n,tt,u=_p4(d); add(sfx,_st(_g4(np.sin(_wh(d,185))+.5*np.sin(_wh(d,277.2))+.4*np.sin(_wh(d,555))*np.sin(2*np.pi*2*tt)**4)*np.sin(np.pi*u)**1.2,.04),t,g)
def warmhm(t,g=.34):
    for i,f in enumerate((246.9,311.1,370,466.2)): n,tt=_n(1.7); add(sfx,_st(_g4(np.sin(_wh(1.7,f*(1+.005*np.sin(2*np.pi*5*tt+i))))+.25*np.sin(_wh(1.7,2*f)))*np.minimum(1,tt/.12)*np.exp(-tt/.5),.018),t+i*.1,g*.75)
def shieldo(t,g=.44): n,tt=_n(1.5); add(sfx,_st(_g4(np.sin(_wh(1.5,246.9*(1+.5*np.exp(-tt/.05))))+.7*np.sin(_wh(1.5,370*(1+.5*np.exp(-tt/.05))))+.4*_b4(740,tt,.4))*np.exp(-tt/.4)+0*tt,.018),t,g)
def comnea(t,d=1.8,g=.38): n,tt,u=_p4(d); add(sfx,_st(_g4(_n4(n,250,1700)*u**1.5*np.minimum(1,(1-u)/.15)+.8*np.sin(_wh(d,123.5*2**(1.0*u)))*np.sin(np.pi*u)**.7+.5*np.sin(_wh(d,185*2**(1.0*u)))*np.sin(np.pi*u)**.7),.028),t,g)
def seeyou(t,k=6,g=.26):
    for i in range(k): n,tt=_n(1.8); add(sfx,_st(_b4((493.9,622.3,740,932.3,987.8,1244.5)[i%6],tt,.6,((1,1),(2.0,.3),(3.01,.1))),.018),t+i*.12,g*.8)
FX.update({k:v for k,v in list(globals().items()) if callable(v) and k in 'towncr zoomaw shipby whosit armorw sunign treepo erasew lookup tapeup tinyme planep plates mutehm manyun oneeye thinkb twocmp lockst marcha colbur proudh titclh firstx cracku rebir sprout petals drifgi seedsc planbl soilh birdsm rulerk loomin targer genray etglow monstr hopdif tyrant charge slamgi swinga floodw godhor soulsg ironwk swordu meltar judgeg yearfl thumup thumdn filmst eggrev snoreg emhear crowdg hatchx fadeal lonegi plead orbitp scaleb quakes ageswp standf stoneg wrathr liftup memfl hoverv farcld warmhm shieldo comnea seeyou'.split()})
