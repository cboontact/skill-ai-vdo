# fx_dorm.py: effects of clip 32: a place without clocks, people of flame, a face as large as the sky, a time loop. every name is new
def _n3(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _g3(x): return x/(np.abs(x).max()+1e-9)
def _tn(f,tt,q,par=((1,1),(2.41,.4),(4.1,.15))): return sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(q/r**.6)) for r,a in par)
def _fr(d,f): n,tt=_n(d); return n,tt,tt/d
def _rl(x,tt,q): return np.roll(x,int(q*SR))*(tt>=q)
def paradi(t,g=.3):  # a bright sky that is a little too sweet
    for i,f in enumerate((523.3,659.3,784,987.8,1174.7)): n,tt=_n(1.5); add(sfx,_st(_g3(_tn(f,tt,.5,((1,1),(3.01,.25)))+.4*np.sin(_wh(1.5,f*.5))*np.sin(np.pi*tt/1.5)),.02),t+i*.11,g*.7)
def agestop(t,g=.34): n,tt=_n(.9); add(sfx,_st(_g3(sum(_rl(_n3(n,1500,4200)*np.exp(-tt/.006),tt,q) for q in(0,.17,.38,.66))+_rl(_tn(880,tt,.15),tt,.68)*.5),.01),t,g)
def crossx(t,g=.36):
    for q,p in((0,-.4),(.14,.4)): n,tt=_n(.3); add(sfx,_g3(_n3(n,500,2600)*np.sin(np.pi*np.minimum(1,tt/.12))**2+np.sin(_wh(.3,240-300*tt))*np.exp(-tt/.05)),t+q,g,p)
def gface(t,k=0,g=.44):  # the great face speaks: 0 rises, 1 roars, 2 falls hurt
    d=(2.2,1.7,1.9)[k]; n,tt,u=_fr(d,0); b=(52*2**(.5*u),62*(1+.12*np.sin(2*np.pi*9*tt)),70*2**(-.7*u))[k]; w=_wh(d,b)
    x=sum(np.sin(h*w+h)*np.exp(-((h*58-(420,620,520)[k]*(1+.3*np.sin(2*np.pi*(1.4+k)*tt)))/260)**2) for h in range(1,24))+np.tanh(2*np.sin(w))*.8+.22*_n3(n,200,1500)
    add(sfx,_st(_g3(np.tanh(1.2*x/np.abs(x).max()*2))*np.minimum(1,tt/(.6 if k==0 else .05))*np.minimum(1,(1-u)/.35),.03),t,g)
def namedr(t,g=.5):
    n,tt=_n(1.8); add(sfx,_st(_g3(sum(np.tanh(1.8*np.sin(2*np.pi*f*tt))*a for f,a in((55,1),(77.8,.6),(110,.5),(155.6,.3)))*np.exp(-tt/.5)+_n3(n,300,2500)*np.exp(-tt/.06)*.7),.02),t,g)
def tinyp(t,k=5,g=.2):
    for i in range(k): n,tt=_n(.14); add(sfx,_g3(np.sin(_wh(.14,1500-500*tt/.14))*np.exp(-tt/.03)+.4*_n3(n,900,3000)*np.exp(-tt/.02)),t+i*.12+.02*(i%2),g,-.5+.2*i)
def whoami(t,g=.28):
    for q,f in((0,311.1),(.2,440),(.4,415.3)): n,tt=_n(.7); add(sfx,_st(_g3(np.sin(2*np.pi*f*tt+2*np.exp(-tt/.1)*np.sin(2*np.pi*f*1.5*tt))*np.exp(-tt/.22)),.012),t+q,g)
def comicd(t,g=.34): n,tt=_n(.7); add(sfx,_st(_g3(_n3(n,900,7000)*np.sin(np.pi*np.minimum(1,tt/.3))**3+_rl(np.sin(_wh(.7,190))*np.exp(-tt/.03)+_n3(n,2000,6000)*np.exp(-tt/.01),tt,.3)),.014),t,g)
def nobody(t,d=1.7,g=.28): n,tt,u=_fr(d,0); add(sfx,_st(_g3(_n3(n,500,1500)*np.sin(np.pi*u)**2+.5*np.sin(_wh(d,330+20*np.sin(2*np.pi*2.2*tt)))*np.sin(np.pi*u)**3),.05),t,g)
def fbirth(t,g=.48): n,tt=_n(1.6); add(sfx,_st(_g3(_n3(n,250,2200)*(1-np.exp(-tt/.02))*np.exp(-tt/.35)*1.4+np.sin(_wh(1.6,90+70*np.exp(-tt/.1)))*np.exp(-tt/.25)+.4*_n3(n,2500,7000)*(rng.random(n)>.985)*np.exp(-tt/.7)*6),.022),t,g)
def tribe(t,k=7,g=.26):
    for i in range(k): n,tt=_n(.5); f=(196,233,277,311,370,415,466)[i%7]; add(sfx,_g3(_n3(n,400,2600)*np.exp(-tt/.07)+np.sin(_wh(.5,f*(1+.4*tt)))*np.sin(np.pi*tt/.5)),t+i*.09,g,-.6+.2*i)
def twinfl(t,k=0,g=.32): n,tt=_n(1.); f=(220,370)[k]; add(sfx,_st(_g3(_n3(n,350,2600)*np.exp(-tt/.12)+np.sin(_wh(1.,f*(1+.5*np.minimum(1,tt/.2))))*np.exp(-tt/.25)+.4*np.sin(_wh(1.,f*2.02))*np.exp(-tt/.2)),.012),t,g)
def forbid(t,g=.36):
    n,tt=_n(1.5); add(sfx,_st(_g3(sum(_rl(_tn(f,tt,.1,((1,1),(2.7,.8),(4.9,.6),(7.3,.3))),tt,q) for q,f in((0,410),(.09,520),(.18,610),(.27,470)))+.8*np.sin(2*np.pi*69.3*tt)*np.exp(-tt/.4)),.014),t,g)
def patric(t,g=.56):
    n,tt=_n(2.); add(sfx,_st(_g3(np.sin(_wh(2.,130*2**(-1.5*np.minimum(1,tt/.6))))*np.exp(-tt/.45)*1.2+_n3(n,250,3500)*np.exp(-tt/.1)+.5*_n3(n,1800,6000)*np.exp(-((tt-.7)/.35)**2)),.026),t,g)
def mobyel(t,g=.36):
    n,tt=_n(1.5); x=sum(np.tanh(1.5*np.sin(_wh(1.5,f*(1+.1*np.sin(2*np.pi*(3+i*.7)*tt+i)))))*(np.sin(2*np.pi*(2.3+i*.4)*tt+i)>-.2) for i,f in enumerate((147,175,196,220,262,294))); add(sfx,_st(_g3(filt(x,[350,1700],'band'))*np.sin(np.pi*tt/1.5)**.5,.03),t,g)
def outcst(t,g=.44): n,tt=_n(1.5); add(sfx,_st(_g3(_n3(n,300,2400)*np.sin(np.pi*np.minimum(1,tt/.45))**2+np.sin(_wh(1.5,520*2**(-1.6*np.minimum(1,tt/.9))))*np.where(tt<.95,.5,0)+_rl(np.sin(2*np.pi*58*tt)*np.exp(-tt/.2),tt,.5)),.02),t,g)
def driftv(t,d=2.4,g=.24): n,tt,u=_fr(d,0); add(sfx,_st(_g3(sum(np.sin(_wh(d,f*(1+.01*np.sin(2*np.pi*(.6+.2*i)*tt))))*a for i,(f,a) in enumerate(((277.2,1),(415.3,.7),(740,.3))))+.6*_n3(n,300,900))*np.sin(np.pi*u)**1.2,.05),t,g)
def dimopn(t,g=.52):
    n,tt=_n(2.2); u=np.minimum(1,tt/.6); add(sfx,_st(_g3((np.sin(_wh(2.2,55*2**(1.2*u)+30*np.sin(2*np.pi*13*tt)*u))+.6*np.tanh(2*np.sin(_wh(2.2,82.5*2**(1.2*u)))))*np.where(tt<.6,u**1.5,np.exp(-(tt-.6)/.5))+.6*_n3(n,500,5000)*np.where(tt<.6,u**3,np.exp(-(tt-.6)/.12))),.026),t,g)
def neonhm(t,d=1.8,g=.26): n,tt,u=_fr(d,0); add(sfx,_st(_g3(filt(np.sign(np.sin(_wh(d,120))),[220,2600],'band')*(.6+.4*(rng.random(n//2400+1)>.3).repeat(2400)[:n])+.5*np.sin(_wh(d,1240+6*np.sin(2*np.pi*7*tt))))*np.sin(np.pi*u)**.5,.02),t,g)
def nosunx(t,g=.34): n,tt=_n(.9); add(sfx,_st(_g3(_tn(784,tt,.12)*np.exp(-tt/.2)+_rl(np.sin(_wh(.9,392*2**(-1.4*np.minimum(1,tt/.4))))*np.exp(-tt/.2),tt,.18)),.012),t,g)
def nomoon(t,g=.32): n,tt=_n(1.); add(sfx,_st(_g3(_tn(1108.7,tt,.22,((1,1),(1.5,.6)))+_rl(np.sin(_wh(1.,277*2**(-1.*np.minimum(1,tt/.5))))*np.exp(-tt/.25),tt,.2)*1.1),.016),t,g)
def upside(t,g=.38):
    n,tt=_n(1.5); u=tt/1.5; add(sfx,_st(_g3(np.sin(_wh(1.5,300+240*np.sin(2*np.pi*1.33*tt)))*.8+.5*np.sin(_wh(1.5,455-300*np.sin(2*np.pi*1.33*tt)))+.4*_n3(n,500,2200))*np.sin(np.pi*u)**.8,.03),t,g)
def floaty(t,k=5,g=.24):
    for i in range(k): n,tt=_n(.6); f=(311,440,370,554,466)[i%5]; add(sfx,_g3(np.sin(_wh(.6,f*(1+.3*tt/.6+.03*np.sin(2*np.pi*9*tt))))*np.sin(np.pi*tt/.6)**1.5),t+i*.2,g,(-.5,.4,-.1,.6,-.4)[i%5])
def meltck(t,g=.42):  # a clock that melts: the ticks sink and stretch
    n,tt=_n(2.2); x=sum(_rl(_tn(1500*2**(-.32*i),tt,.02+.018*i,((1,1),(1.6,.7)))*1.,tt,.02+.17*i+.018*i*i) for i in range(8)); add(sfx,_st(_g3(x+.5*np.sin(_wh(2.2,420*2**(-2*np.minimum(1,tt/1.9))+15*np.sin(2*np.pi*5*tt)))*np.sin(np.pi*tt/2.2)),.02),t,g)
def mlstep(t,k=4,g=.4,s=.36):
    for i in range(k): n,tt=_n(.6); add(sfx,_st(_g3(np.sin(_wh(.6,44+50*np.exp(-tt/.03)))*np.exp(-tt/.12)+.4*_n3(n,180,900)*np.exp(-tt/.05)+.2*_rl(_n3(n,900,2600)*np.exp(-tt/.02),tt,.08)),.012),t+i*s,g*(1-.08*(i%2)))
def mlhum(t,d=1.8,g=.28): n,tt,u=_fr(d,0); add(sfx,_st(_g3(np.tanh(3*np.sin(_wh(d,49+2*np.sin(2*np.pi*3*tt))))*(.7+.3*np.sin(2*np.pi*6*tt))+.5*np.sin(_wh(d,1480))*(np.sin(2*np.pi*2.2*tt)>.6)*.4)*np.sin(np.pi*u)**.5,.02),t,g)
def rubsm(t,g=.58):
    n,tt=_n(1.7); x=np.sin(_wh(1.7,40+90*np.exp(-tt/.04)))*np.exp(-tt/.25)*1.3+_n3(n,200,2600)*np.exp(-tt/.09)
    for i in range(9): x=x+_rl(_n3(n,350+100*i,1500+260*i)*np.exp(-tt/.025),tt,.14+.09*i+.03*(i%3))*(.6-.05*i)
    add(sfx,_st(_g3(x),.024),t,g)
def hexwal(t,k=8,g=.3):
    for i in range(k): n,tt=_n(.6); add(sfx,_st(_g3(np.sin(2*np.pi*(233+62*i)*tt+3*np.exp(-tt/.05)*np.sin(2*np.pi*311*tt))*np.exp(-tt/.12)+.4*_n3(n,1500,5000)*np.exp(-tt/.01)),.01),t+i*.075,g*(.7+.04*i))
def crownd(t,g=.44):
    for i,(q,c) in enumerate(((0,(110,164.8,220)),(.26,(116.5,174.6,233.1)),(.52,(155.6,220,311.1)))): n,tt=_n(1.5 if i==2 else .4); add(sfx,_st(_g3(sum(filt(np.tanh(2.5*np.sin(2*np.pi*f*tt)),2400,'low') for f in c)*np.minimum(1,tt/.03)*np.exp(-tt/(.6 if i==2 else .16))),.018),t+q,g)
def growlb(t,g=.36): n,tt=_n(1.4); add(sfx,_st(_g3(filt(np.tanh(3*np.sin(_wh(1.4,58+18*np.sin(2*np.pi*2.1*tt)+9*np.sin(2*np.pi*17*tt)))),[90,900],'band'))*np.sin(np.pi*tt/1.4)**.7,.02),t,g)
def plated(t,k=3,g=.22):
    for i in range(k): n,tt=_n(.5); add(sfx,_g3(_tn(930+170*i,tt,.09,((1,1),(2.2,.6),(3.7,.4)))*(1+.5*np.sin(2*np.pi*(14+8*i)*tt))),t+i*.16,g,(-.4,.4,0)[i%3])
def ignite(t,g=.6):
    n,tt=_n(2.4); add(sfx,_st(_g3(_n3(n,200,1800)*(1-np.exp(-tt/.05))*np.exp(-tt/.7)*1.5+np.sin(_wh(2.4,48+45*np.exp(-tt/.15)))*np.exp(-tt/.5)*1.2+.6*_n3(n,1500,6500)*np.exp(-tt/.16)+.35*sum(np.sin(2*np.pi*f*tt) for f in(220,311,440))*np.minimum(1,tt/.3)*np.exp(-tt/.8)),.028),t,g)
def gulpw(t,g=.44):  # a world goes down
    n,tt=_n(.95); add(sfx,_st(_g3(np.sin(_wh(.95,170*2**(1.3*np.minimum(1,tt/.42))))*np.minimum(1,tt/.42)**2*(tt<.45)+_rl(np.sin(_wh(.95,260*2**(-2.4*np.minimum(1,tt/.22))))*np.exp(-tt/.14)*1.3+_n3(n,250,900)*np.exp(-tt/.05),tt,.47)),.016),t,g)
def listmk(t,k=3,g=.28):
    for i in range(k): n,tt=_n(.28); add(sfx,_g3(_n3(n,1300,4800)*np.sin(np.pi*tt/.28)*(1+.4*np.sin(2*np.pi*70*tt))),t+i*.25,g,-.3+.3*i)
def gatesp(t,g=.4):  # an orange spell gate starts to turn
    n,tt=_n(1.7); add(sfx,_st(_g3(_n3(n,1200,5200)*(.5+.5*np.sin(2*np.pi*(6+9*tt)*tt))*np.sin(np.pi*tt/1.7)+.7*np.sin(_wh(1.7,196*(1+.4*np.minimum(1,tt/.8))))*np.sin(np.pi*tt/1.7)+.4*np.sin(_wh(1.7,294*(1+.4*np.minimum(1,tt/.8))))*np.sin(np.pi*tt/1.7)),.02),t,g)
def whispr(t,d=2.3,g=.34): 
    n,tt,u=_fr(d,0); e=np.abs(np.sin(2*np.pi*1.9*tt))**1.5*(.6+.4*np.sin(2*np.pi*.7*tt+1)); add(sfx,_st(_g3(_n3(n,1400,2600)*e+.6*_n3(n,3600,6200)*np.abs(np.sin(2*np.pi*1.9*tt+.9))**3+.3*_n3(n,500,900)*e)*np.sin(np.pi*u)**.5,.045),t,g)
def hrtcrk(t,g=.4): n,tt=_n(1.3); add(sfx,_st(_g3(_n3(n,900,4200)*np.exp(-tt/.012)+_rl(_n3(n,700,3000)*np.exp(-tt/.018),tt,.09)+_rl(np.sin(_wh(1.3,440*2**(-.5*tt)))*np.exp(-tt/.4),tt,.12)*.8),.014),t,g)
def filmr(t,d=1.3,g=.26): n,tt,u=_fr(d,0); add(sfx,_st(_g3(_n3(n,900,4500)*np.exp(-((tt*17)%1)/.18)+.4*np.sin(_wh(d,98)))*np.minimum(1,tt/.1)*np.minimum(1,(1-u)/.2),.012),t,g)
def lossv(t,g=.34):
    for i,f in enumerate((440,415.3,329.6,311.1)): n,tt=_n(1.4); add(sfx,_st(_g3(np.sin(_wh(1.4,f*(1+.006*np.sin(2*np.pi*5*tt))))+.4*np.sin(_wh(1.4,f*2)))*np.minimum(1,tt/.05)*np.exp(-tt/.5),.02),t+i*.3,g*(1-.12*i))
def hateck(t,k=5,g=.36):
    for i in range(k): n,tt=_n(.3); add(sfx,_st(_g3(_n3(n,1000,3800)*np.exp(-tt/.006)+np.tanh(3*np.sin(2*np.pi*(98 if i%2 else 130.8)*tt))*np.exp(-tt/.06)),.008),t+i*.24,g*(.6+.1*i))
def inhald(t,g=.36): n,tt=_n(1.2); u=tt/1.2; add(sfx,_st(_g3(_n3(n,400,3500)*u**2.2*np.minimum(1,(1-u)/.04)+.5*np.sin(_wh(1.2,200*2**(1.4*u)))*u**2*np.minimum(1,(1-u)/.04)),.02),t,g)
def promis(t,g=.4): n,tt=_n(2.2); add(sfx,_st(_g3(sum(np.sin(2*np.pi*f*tt+i)*a for i,(f,a) in enumerate(((220,1),(329.6,.8),(440,.6),(622.3,.7),(880,.3))))*np.minimum(1,tt/.25)*np.exp(-tt/.8)),.022),t,g)
def temple(t,g=.36): n,tt=_n(2.4); add(sfx,_st(_g3(_tn(174.6,tt,1.1,((1,1),(2.005,.6),(3.02,.3),(5.1,.12)))*(1+.25*np.sin(2*np.pi*3.3*tt))),.018),t,g)
def siphon(t,d=1.8,g=.4): n,tt,u=_fr(d,0); add(sfx,_st(_g3(np.sin(_wh(d,130*2**(1.6*u)+40*np.sin(2*np.pi*11*tt)))+.6*np.tanh(2*np.sin(_wh(d,98)))+.6*_n3(n,900,4200)*(.5+.5*np.sin(2*np.pi*11*tt)))*u**.7*np.minimum(1,(1-u)/.1),.024),t,g)
def runebr(t,g=.36): n,tt=_n(1.); add(sfx,_st(_g3(_n3(n,2200,7000)*np.exp(-tt/.2)+np.sin(2*np.pi*466*tt+4*np.exp(-tt/.2)*np.sin(2*np.pi*659*tt))*np.exp(-tt/.3)),.014),t,g)
def yearsr(t,d=1.5,g=.28):
    k=22
    for i in range(k): n,tt=_n(.07); add(sfx,_g3(np.sin(2*np.pi*(700+40*i)*tt)*np.exp(-tt/.012)+.5*_n3(n,2000,6000)*np.exp(-tt/.004)),t+d*(i/k)**.8,g*.8,(-.3,.3)[i%2])
def doorbr(t,g=.68):
    n,tt=_n(2.2); add(sfx,_st(_g3(np.sin(_wh(2.2,38+110*np.exp(-tt/.05)))*np.exp(-tt/.4)*1.4+_n3(n,250,4000)*np.exp(-tt/.13)*1.1+sum(_rl(_tn(310+90*i,tt,.06,((1,1),(2.3,.8),(3.9,.5))),tt,.12+.13*i) for i in range(6))*.3),.03),t,g)
def skyrip(t,g=.56): n,tt=_n(1.5); u=tt/1.5; add(sfx,_st(_g3(_n3(n,500,5500)*(.4+.6*(np.sin(2*np.pi*(34+50*u)*tt)>0))*np.sin(np.pi*np.minimum(1,u*1.2))**.6+.6*np.sin(_wh(1.5,70+160*u))*np.sin(np.pi*u)),.03),t,g)
def spillc(t,d=2.,g=.32): n,tt,u=_fr(d,0); add(sfx,_st(_g3(np.sin(_wh(d,92.5+30*np.sin(2*np.pi*1.7*tt)))*np.sin(_wh(d,138.6+22*np.sin(2*np.pi*2.3*tt)))+.5*_n3(n,150,700))*np.sin(np.pi*u)**.7,.03),t,g)
def herost(t,g=.42):
    for q,f in((0,220),(.14,329.6),(.28,440)): n,tt=_n(1.1); add(sfx,_st(_g3(filt(np.tanh(2*np.sin(2*np.pi*f*tt))+np.tanh(2*np.sin(2*np.pi*f*1.5*tt))*.5,3000,'low')*np.minimum(1,tt/.02)*np.exp(-tt/.3)),.014),t+q,g*.8)
def capefl(t,g=.4): n,tt=_n(1.2); add(sfx,_st(_g3(_n3(n,280,2000)*(np.exp(-((tt-.12)/.07)**2)+.8*np.exp(-((tt-.36)/.09)**2)+.6*np.exp(-((tt-.7)/.2)**2))),.05),t,g)
def beamhi(t,g=.54): n,tt=_n(1.3); add(sfx,_st(_g3(np.tanh(2.5*np.sin(_wh(1.3,520*2**(-1.7*np.minimum(1,tt/.4))+60*np.sin(2*np.pi*41*tt))))*np.exp(-tt/.2)+_rl(np.sin(_wh(1.3,55))*np.exp(-tt/.2)+_n3(n,300,3000)*np.exp(-tt/.08),tt,.16)*1.1),.02),t,g)
def secrto(t,g=.32):
    for i,f in enumerate((415.3,554.4,466.2)): n,tt=_n(.9); add(sfx,_st(_g3(_tn(f,tt,.25,((1,1),(1.007,.8),(3.1,.2)))),.014),t+i*.17,g)
def timein(t,g=.6):  # time enters the place that never had any
    n,tt=_n(2.6); add(sfx,_st(_g3(_tn(130.8,tt,1.2,((1,1),(2,.8),(3.01,.6),(4.2,.35),(6.1,.15)))+sum(_rl(_tn(1760,tt,.012)*1.,tt,.3+.25*i) for i in range(6))*.5+.6*_n3(n,900,4500)*np.exp(-tt/.05)),.024),t,g)
def zapdie(t,g=.52): n,tt=_n(1.); add(sfx,_st(_g3(np.tanh(3*np.sin(_wh(1.,900*2**(-3.2*np.minimum(1,tt/.25)))))*np.exp(-tt/.09)+_rl(np.sin(2*np.pi*50*tt)*np.exp(-tt/.16)*1.2+_n3(n,400,3200)*np.exp(-tt/.07),tt,.2)),.018),t,g)
def rewnd(t,d=1.1,g=.46): n,tt,u=_fr(d,0); add(sfx,_st(_g3(np.sin(_wh(d,240*2**(2.2*u*u)))*(.5+.5*np.sin(2*np.pi*(26-14*u)*tt))+.7*_n3(n,900,5000)*(.5+.5*np.sin(2*np.pi*(26-14*u)*tt)))*np.minimum(1,u/.15)*np.minimum(1,(1-u)/.05),.02),t,g)
def loopsp(t,d=1.9,g=.34):
    x0=0
    for i in range(9): n,tt=_n(.22); q=d*(1-(1-i/9)**.55); add(sfx,_st(_g3(np.sin(_wh(.22,330*2**(i/9)*(1-.5*tt/.22)))*np.exp(-tt/.05)+.5*_n3(n,1200,4000)*np.exp(-tt/.012)),.008),t+q,g*(.75+.03*i))
def rageb(t,g=.62): n,tt=_n(2.); add(sfx,_st(_g3(np.tanh(3*sum(np.sin(_wh(2.,f*(1+.1*np.sin(2*np.pi*7.3*tt)+.35*np.exp(-tt/.2)))) for f in(61,92,130)))*np.exp(-tt/.6)+_n3(n,300,3400)*np.exp(-tt/.25)*.8),.03),t,g)
def penscr(t,g=.32): n,tt=_n(.9); add(sfx,_st(_g3(_n3(n,1700,5200)*np.abs(np.sin(2*np.pi*4.4*tt))**.7*(tt<.7)+_rl(np.sin(2*np.pi*165*tt)*np.exp(-tt/.05),tt,.72)*1.2),.01),t,g)
def retrea(t,d=1.6,g=.38): n,tt,u=_fr(d,0); add(sfx,_st(_g3(np.sin(_wh(d,310*2**(-2.2*u)))+.6*np.sin(_wh(d,466*2**(-2.2*u)))+.5*_n3(n,300,2400))*(1-u)**1.4*np.minimum(1,tt/.03),.026),t,g)
def shldea(t,g=.44):
    for i,f in enumerate((261.6,392,523.3)): n,tt=_n(1.6); add(sfx,_st(_g3(np.sin(2*np.pi*f*tt+1.5*np.exp(-tt/.2)*np.sin(2*np.pi*f*2*tt))*np.minimum(1,tt/.02)*np.exp(-tt/.5)),.016),t+i*.12,g*.8)
def notice(t,g=.34): n,tt=_n(.5); add(sfx,_st(_g3(np.tanh(2*np.sin(2*np.pi*185*tt))*((tt<.14)|((tt>.2)&(tt<.42)))),.006),t,g)
def statue(t,d=1.7,g=.46): n,tt,u=_fr(d,0); add(sfx,_st(_g3(_n3(n,250,1500)*(rng.random(n//900+1).repeat(900)[:n])*np.sin(np.pi*u)**.5+np.sin(_wh(d,110*2**(-u)))*np.sin(np.pi*u)*.8+_rl(np.sin(2*np.pi*46*tt)*np.exp(-tt/.15)*1.5,tt,1.25)),.02),t,g)
def souray(t,g=.32):
    for q,f in((0,233.1),(.17,220),(.34,155.6)): n,tt=_n(.6); add(sfx,_st(_g3(filt(np.sign(np.sin(2*np.pi*f*tt))+.5*np.sign(np.sin(2*np.pi*f*1.06*tt)),1800,'low')*np.exp(-tt/.14)),.01),t+q,g)
def walcrk(t,g=.54): n,tt=_n(1.6); x=sum(_rl(_n3(n,900+200*i,3600+420*i)*np.exp(-tt/.02)+.6*_tn(620+110*i,tt,.08),tt,.11*i+.03*(i%2))*(1-.08*i) for i in range(8)); add(sfx,_st(_g3(x+np.sin(2*np.pi*52*tt)*np.exp(-tt/.2)),.022),t,g)
def rescue(t,g=.42):
    n,tt=_n(1.6); add(sfx,_st(_g3(_n3(n,1100,5000)*(.5+.5*np.sin(2*np.pi*15*tt))*np.exp(-tt/.3)+sum(np.sin(2*np.pi*f*tt)*a for f,a in((196,1),(293.7,.8),(392,.6),(587.3,.4)))*np.minimum(1,tt/.02)*np.exp(-tt/.5)),.02),t,g)
def debtst(t,g=.42): n,tt=_n(.7); add(sfx,_st(_g3(np.sin(_wh(.7,74+60*np.exp(-tt/.02)))*np.exp(-tt/.09)*1.3+_n3(n,600,2600)*np.exp(-tt/.02)+_rl(_tn(1244.5,tt,.12),tt,.1)*.4),.01),t,g)
def lonkin(t,d=2.2,g=.26): n,tt,u=_fr(d,0); add(sfx,_st(_g3(sum(np.sin(_wh(d,f*(1+.012*np.sin(2*np.pi*3.7*tt))*2**(-.12*u)))*a for f,a in((311.1,1),(466.2,.5))) *np.sin(np.pi*u)+.3*_n3(n,250,700)*np.sin(np.pi*u)),.03),t,g)
def grnsnd(t,d=1.9,g=.3): n,tt,u=_fr(d,0); add(sfx,_st(_g3(_n3(n,2600,7500)*(.6+.4*rng.random(n)))*np.sin(np.pi*u)**.4,.02),t,g*.8); add(sfx,_st(_g3(_tn(659.3,_n(1.)[1],.35)),.014),t,g*.6)
def handln(t,k=5,g=.26):
    for i in range(k): n,tt=_n(1.3); f=(261.6,329.6,392,493.9,740)[i%5]; add(sfx,_st(_g3(np.sin(2*np.pi*f*tt+.8*np.exp(-tt/.15)*np.sin(2*np.pi*f*tt))*np.minimum(1,tt/.03)*np.exp(-tt/.4)),.016),t+i*.13,g)
def lasthr(t,g=.36):
    for q in(0,.3,1.05,1.35): n,tt=_n(.5); add(sfx,_st(_g3(np.sin(_wh(.5,58+34*np.exp(-tt/.03)))*np.exp(-tt/.09)),.01),t+q,g*(1 if q in(0,1.05) else .7))
FX.update({k:v for k,v in list(globals().items()) if callable(v) and k in 'paradi agestop crossx gface namedr tinyp whoami comicd nobody fbirth tribe twinfl forbid patric mobyel outcst driftv dimopn neonhm nosunx nomoon upside floaty meltck mlstep mlhum rubsm hexwal crownd growlb plated ignite gulpw listmk gatesp whispr hrtcrk filmr lossv hateck inhald promis temple siphon runebr yearsr doorbr skyrip spillc herost capefl beamhi secrto timein zapdie rewnd loopsp rageb penscr retrea shldea notice statue souray walcrk rescue debtst lonkin grnsnd handln lasthr'.split()})
