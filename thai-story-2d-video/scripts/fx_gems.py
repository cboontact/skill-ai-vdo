# fx_gems.py: effects of clip 31: six stones, each with its own voice, a big bang, a cube that opens doors, red liquid, a time loop, a snap, a goddess made of light
def _g2(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _gn(x): return x/(np.abs(x).max()+1e-9)
def _bell(f,tt,q,par=((1,1),(2.76,.45),(5.4,.2))): return sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(q/r**.7)) for r,a in par)
def gvoic(t,k=0,g=.3):  # the voice of each stone: power, space, reality, soul, time, mind
    d=1.7; n,tt=_n(d); u=tt/d; e=np.minimum(1,tt/.04)*np.exp(-tt/.55)
    if k==0: x=np.tanh(2*np.sin(_wh(d,82+30*np.exp(-tt/.1))))*e+.5*_g2(n,1800,5200)*(np.sin(2*np.pi*17*tt)>.3)*e
    elif k==1: x=np.sin(_wh(d,330*2**(1.5*u)))*e+.5*np.sin(_wh(d,495*2**(1.5*u)))*e+.3*_g2(n,700,2600)*np.sin(np.pi*u)
    elif k==2: x=np.sin(_wh(d,220+60*np.sin(2*np.pi*3.1*tt)*np.exp(-tt/.8)))*e+.6*np.sin(_wh(d,277+90*np.sin(2*np.pi*4.3*tt+1)))*e
    elif k==3: x=sum(np.sin(_wh(d,f*(1+.006*np.sin(2*np.pi*5*tt+i))))*a for i,(f,a) in enumerate(((293.7,1),(440,.6),(587.3,.4),(880,.15))))*np.sin(np.pi*u)**.8
    elif k==4: x=_bell(392,tt,.7)+.6*np.sum([np.roll(np.sin(2*np.pi*1900*tt)*np.exp(-tt/.006),int(q*SR))*(tt>=q) for q in(.16,.40,.64,.88)],0)
    else: x=sum(np.sin(_wh(d,f+3*np.sin(2*np.pi*.8*tt+i)))*a for i,(f,a) in enumerate(((523,1),(527,.9),(784,.5),(1046,.3))))*np.sin(np.pi*u)**.6
    add(sfx,_st(_gn(x),.018),t,g)
def nogo(t,g=.4): n,tt=_n(.5); add(sfx,_st(_gn(np.tanh(2.2*np.sin(_wh(.5,155-60*tt/.5)))*np.exp(-tt/.13)+.3*_g2(n,300,1200)*np.exp(-tt/.02)),.01),t,g)
def tgrab(t,g=.36): n,tt=_n(.9); add(sfx,_st(_gn(_g2(n,900,6000)*np.exp(-tt/.02)+np.sin(_wh(.9,120+900*np.minimum(1,tt/.5)**2))*np.minimum(1,tt/.5)*np.where(tt<.6,1,np.exp(-(tt-.6)/.06))*.8),.016),t,g)
def shatr(t,g=.42):  # a body comes apart: hit, then shards that fall away
    n,tt=_n(1.6); x=np.sin(_wh(1.6,60+70*np.exp(-tt/.05)))*np.exp(-tt/.2)+.8*_g2(n,700,7000)*np.exp(-tt/.06)+.4*_g2(n,2500,9000)*np.exp(-tt/.5)*(np.sin(2*np.pi*(26-9*tt)*tt)>.2); add(sfx,_st(_gn(x),.03),t,g)
def popst(t,k=5,g=.24,s=.13):
    for i in range(k): n,tt=_n(.6); f=(659.3,740,830.6,987.8,1108.7,1318.5)[i%6]; add(sfx,_bell(f,tt,.25,((1,1),(3.9,.25))),t+i*s,g,(-.6,.5,-.2,.6,0,-.4)[i%6])
def galax(t,d=1.8,g=.24): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(np.sin(_wh(d,110+20*u))*.6+np.sin(_wh(d,165.5+30*u))*.4+_g2(n,300,1100)*.8*(.6+.4*np.sin(2*np.pi*3.4*tt)))*np.sin(np.pi*u)**.8,.03),t,g)
def slotg(t,k=6,g=.28,s=.2):  # a stone snaps into a metal glove
    for i in range(k): n,tt=_n(.4); add(sfx,_gn(_g2(n,1500,6500)*np.exp(-tt/.007)+.6*_bell(440*2**((0,2,4,6,7,11)[i%6]/12),tt,.12)+.4*np.roll(_bell(210,tt,.04),int(.05*SR))*(tt>.05)),t+i*s,g,(-.3,.3)[i%2])
def warnb(t,g=.24):
    for q in(0,.2): n,tt=_n(.18); add(sfx,_st(np.sin(2*np.pi*987.8*tt)*np.sin(np.pi*tt/.18)**.5*.7+.3*np.sin(2*np.pi*1975*tt)*np.sin(np.pi*tt/.18),.008),t+q,g)
def voidn(t,d=2.2,g=.26): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(np.sin(_wh(d,58+3*np.sin(2*np.pi*.6*tt)))+.5*np.sin(_wh(d,87.3))+.35*_g2(n,120,420))*np.sin(np.pi*u)**.7,.03),t,g)
def orbbl(t,k=6,g=.2,s=.14):
    for i in range(k): n,tt=_n(.5); f=164.8*2**((0,4,8,12,16,20)[i%6]/12); add(sfx,_st(np.sin(_wh(.5,f*(1-.25*np.exp(-tt/.05))))*np.sin(np.pi*tt/.5)**.7,.012),t+i*s,g)
def suckg(t,d=.6,g=.3): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn((_g2(n,500,5000)+.7*np.sin(_wh(d,140+900*u**3)))*u**3),.02),t,g)
def bigbg(t,g=.6):  # the first sound there was
    n,tt=_n(3.2); x=1.3*np.tanh(2.2*np.sin(_wh(3.2,34+95*np.exp(-tt/.09))))*np.exp(-tt/.7)+_g2(n,60,900)*np.exp(-tt/.55)+.55*_g2(n,900,7000)*np.exp(-tt/.25)+.25*np.sin(_wh(3.2,440+500*tt))*np.sin(np.pi*tt/3.2)**2; add(sfx,_st(_gn(x),.03),t,g)
def forgh(t,k=3,g=.3,s=.24):
    for i in range(k): n,tt=_n(.8); add(sfx,_st(_gn(_bell(311*(1+.12*i),tt,.35,((1,1),(2.32,.7),(4.25,.45),(6.63,.2)))+_g2(n,1800,7000)*np.exp(-tt/.009)),.01),t+i*s,g*(.8+.2*i))
def fourw(t,k=6,g=.22,s=.07):
    for i in range(k): d=.7; n,tt=_n(d); u=tt/d; add(sfx,_gn(np.sin(_wh(d,900*(1+.13*i)*(1-.55*u)))*.5+_g2(n,1000,4200)*.7)*np.sin(np.pi*u**.5)**1.4,t+i*s,g,(-.8,.8,-.5,.5,-.2,.2)[i%6])
def plcrk(t,g=.6): n,tt=_n(2.2); x=np.tanh(2*np.sin(_wh(2.2,40+70*np.exp(-tt/.06))))*np.exp(-tt/.5)+_g2(n,90,1600)*np.exp(-tt/.32)+.6*_g2(n,600,4200)*np.exp(-tt/.7)*(np.sin(2*np.pi*(15-4*tt)*tt+2)>.4); add(sfx,_st(_gn(x),.025),t,g)
def streak(t,g=.3): n,tt=_n(.6); u=tt/.6; add(sfx,_st(_gn(np.sin(_wh(.6,1700*(1-.7*u)))*.6+_g2(n,900,4800))*u**1.4*np.minimum(1,(1-u)/.05),.02),t,g)
def ruinr(t,d=1.9,g=.18): n,tt=_n(d); add(sfx,_st(_gn(_g2(n,1500,7500)*(.7+.3*np.sin(2*np.pi*.8*tt))+.5*_g2(n,180,420))*np.sin(np.pi*tt/d)**.5,.03),t,g)
def sneak(t,k=4,g=.2,s=.26):
    for i in range(k): n,tt=_n(.16); add(sfx,_gn(np.sin(_wh(.16,170-40*tt/.16))*np.exp(-tt/.03)+.4*_g2(n,600,1700)*np.exp(-tt/.02)),t+i*s,g,(-.3,.3)[i%2])
def orbwh(t,g=.34): n,tt=_n(.9); add(sfx,_st(_gn(_g2(n,700,3000)*np.sin(np.pi*np.minimum(1,tt/.35))**2+np.roll(_bell(523,tt,.3,((1,1),(2.4,.5),(3.8,.3))),int(.3*SR))*(tt>.3)),.014),t,g)
def bzzap(t,d=1.4,g=.3): n,tt=_n(d); add(sfx,_st(_gn(np.sign(np.sin(_wh(d,98+4*np.sin(2*np.pi*9*tt))))*.4*(.5+.5*np.sin(2*np.pi*13*tt))+_g2(n,2000,7000)*(rng.random(n)>.985).astype(float)*.9+.4*_g2(n,1400,4600)*(np.sin(2*np.pi*21*tt)>.5))*np.sin(np.pi*tt/d)**.4,.012),t,g)
def runup(t,k=6,g=.2,s=.12):
    for i in range(k): n,tt=_n(.14); add(sfx,_gn(_g2(n,160,900)*np.exp(-tt/.022)+.5*np.sin(2*np.pi*95*tt)*np.exp(-tt/.03)),t+i*s,g*(.6+.08*i),(-.5,.5)[i%2])
def clasp(t,k=3,g=.32,s=.13):  # hands find each other, one more voice each time
    for i in range(k): n,tt=_n(1.1); f=(277.2,349.2,415.3)[i%3]; add(sfx,_st(_gn(_g2(n,350,2200)*np.exp(-tt/.016)*.8+np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.05)*np.exp(-tt/.4)),.012),t+i*s,g)
def sharp4(t,k=4,g=.24,s=.13):
    for i in range(k): n,tt=_n(.7); f=622*2**(-(0,3,7,10)[i%4]/12); add(sfx,_gn(np.sin(_wh(.7,f*(1+.5*np.exp(-tt/.04))))*np.exp(-tt/.2)+.2*_g2(n,1500,5000)*np.exp(-tt/.02)),t+i*s,g,(-.6,.6,-.6,.6)[i%4])
def teamy(t,g=.32):
    for i,f in enumerate((329.6,415.3,493.9,659.3)): n,tt=_n(1.3); add(sfx,_st((np.sin(2*np.pi*f*tt)+.4*np.sin(4*np.pi*f*tt)+.2*np.sin(6*np.pi*f*tt))*np.minimum(1,tt/.02)*np.exp(-tt/.35),.012),t+(0,.09,.18,.3)[i],g*.6)
def doorp(t,g=.34): n,tt=_n(1.); u=tt/1.; add(sfx,_st(_gn((_g2(n,500,3600)+.6*np.sin(_wh(1.,260+420*np.sin(np.pi*u))))*np.sin(np.pi*u**.6)**1.5),.02),t,g)
def blink(t,g=.34): n,tt=_n(.35); add(sfx,np.stack((np.sin(_wh(.35,1500*np.exp(-tt/.08)+180))*np.exp(-tt/.07),np.roll(np.sin(_wh(.35,180+1500*np.minimum(1,tt/.12)))*np.exp(-tt/.09),int(.12*SR))*(tt>.12)),1),t,g)
def lidop(t,g=.3): n,tt=_n(1.); add(sfx,_st(_gn(np.sign(np.sin(_wh(1.,46+22*tt)))*_g2(n,300,1300)*np.minimum(1,tt/.05)*np.where(tt<.5,1,np.exp(-(tt-.5)/.05))+.5*np.roll(_bell(185,tt,.08),int(.52*SR))*(tt>.52)),.012),t,g)
def cubeh(t,d=1.9,g=.26): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(sum(np.sin(_wh(d,f*(1+.004*np.sin(2*np.pi*(4+i)*tt))))*a for i,(f,a) in enumerate(((246.9,1),(370,.7),(493.9,.6),(932.3,.25)))))*np.sin(np.pi*u)**.7,.02),t,g)
def bootg(t,k=4,g=.26,s=.3):
    for i in range(k): n,tt=_n(.2); add(sfx,_gn(np.sin(2*np.pi*88*tt)*np.exp(-tt/.035)+.7*_g2(n,700,3000)*np.exp(-tt/.01)),t+i*s,g,(-.2,.2)[i%2])
def skulb(t,g=.36): n,tt=_n(1.5); add(sfx,_st(_gn(sum(np.tanh(1.6*np.sin(2*np.pi*f*tt))*a for f,a in((69.3,1),(98,.7),(138.6,.45),(146.8,.4)))*np.minimum(1,tt/.03)*np.exp(-tt/.45)),.015),t,g)
def vortx(t,d=1.7,g=.42):  # the stone pulls him in, circling
    n,tt=_n(d); u=tt/d; x=_gn(_g2(n,300,3800)*(.55+.45*np.sin(2*np.pi*(2+7*u*u)*tt))+.7*np.sin(_wh(d,120+680*u**2.4)))*np.sin(np.pi*u**1.4)**.7; p=.5+.45*np.sin(2*np.pi*(1+4*u)*tt); add(sfx,np.stack((x*(1-p),x*p),1)*1.5,t,g)
def farfl(t,g=.28): n,tt=_n(1.4); u=tt/1.4; add(sfx,_st(np.sin(_wh(1.4,1250*2**(-2.6*u)))*(1-u)**1.6*np.minimum(1,tt/.02)*.8,.03),t,g)
def papst(t,g=.34): n,tt=_n(.5); add(sfx,_st(_gn(_g2(n,900,5200)*np.sin(np.pi*np.minimum(1,tt/.16))**2*.7+np.roll(np.sin(2*np.pi*130*tt)*np.exp(-tt/.03)+_g2(n,400,2000)*np.exp(-tt/.014),int(.15*SR))*(tt>.15)),.01),t,g)
def rturn(t,g=.28): n,tt=_n(.8); u=tt/.8; add(sfx,_st(_gn((np.sin(_wh(.8,246.9))+.7*np.sin(_wh(.8,261.6))+.4*_g2(n,700,2400))*u**2.2),.014),t,g)
def meltg(t,d=1.4,g=.34): n,tt=_n(d); u=tt/d; f=190+90*np.sin(2*np.pi*2.7*tt)+60*np.sin(2*np.pi*4.9*tt+1); add(sfx,_st(_gn(np.sin(_wh(d,f))+.5*np.sin(_wh(d,f*1.52))+.35*_g2(n,250,900))*np.sin(np.pi*u)**.6,.016),t,g)
def wavec(t,d=1.5,g=.32):  # the world is repainted from left to right
    n,tt=_n(d); u=tt/d; x=_gn(_g2(n,800,5500)*.7+np.sin(_wh(d,300*2**(1.6*u)))*.5+np.sin(_wh(d,378*2**(1.6*u)))*.4)*np.sin(np.pi*u)**.8; add(sfx,np.stack((x*(1-u),x*u),1)*1.5,t,g)
    for i in range(6): n,tt=_n(.6); add(sfx,_bell(740*2**((0,2,4,7,9,12)[i]/12),tt,.18,((1,1),(2,.3))),t+.35+i*.17,g*.4,-.8+i*.32)
def shotq(t,k=3,g=.26,s=.18):
    for i in range(k): n,tt=_n(.4); add(sfx,_st(_gn(_g2(n,250,3500)*np.exp(-tt/.03)+.8*np.sin(_wh(.4,60+160*np.exp(-tt/.02)))*np.exp(-tt/.05)),.012),t+i*s,g)
def soapp(t,k=7,g=.26,s=.13):
    for i in range(k): n,tt=_n(.14); add(sfx,np.sin(_wh(.14,(520,680,450,760,600,840,560)[i%7]*(1+1.3*(tt/.14)**2)))*np.sin(np.pi*tt/.14)*.9,t+i*s,g,(-.5,.4,0,.6,-.3,.5,-.1)[i%7])
def seepi(t,d=1.8,g=.36): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(_g2(n,200,1500)*(.5+.5*np.sin(2*np.pi*(6+5*u)*tt))+.6*np.sin(_wh(d,330-160*u+25*np.sin(2*np.pi*5*tt))))*np.sin(np.pi*u**.8)**.8,.022),t,g)
def lovbl(t,g=.26):
    for i,f in enumerate((554.4,698.5,830.6)): n,tt=_n(1.3); add(sfx,_st((np.sin(2*np.pi*f*tt)+.2*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.03)*np.exp(-tt/.35),.014),t+i*.15,g*.7)
def redbl(t,g=.56): n,tt=_n(1.3); add(sfx,_st(_gn(np.tanh(2*np.sin(_wh(1.3,48+160*np.exp(-tt/.045))))*np.exp(-tt/.22)+_g2(n,350,4200)*np.exp(-tt/.1)+.4*np.sin(_wh(1.3,520-260*tt))*np.exp(-tt/.3)),.02),t,g)
def pulsb(t,k=4,g=.34,s=.62):  # a heart that grows weaker
    for i in range(k):
        for q,a in((0,1),(.17,.65)): n,tt=_n(.3); add(sfx,_st(np.sin(_wh(.3,50+38*np.exp(-tt/.03)))*np.exp(-tt/.07),.006),t+i*s+q,g*a*(1-.17*i))
def eyeog(t,g=.34): n,tt=_n(1.1); u=tt/1.1; add(sfx,_st(_gn(np.sign(np.sin(_wh(1.1,30+20*u)))*_g2(n,1200,3600)*(tt<.42)*.6+np.roll(_bell(466.2,tt,.45),int(.42*SR))*(tt>.42)),.014),t,g)
def dreadh(t,g=.38): n,tt=_n(2.); add(sfx,_st(_gn(sum(np.sin(_wh(2.,f*(1+.012*np.sin(2*np.pi*3*tt+i))))*a for i,(f,a) in enumerate(((61.7,1),(87.3,.8),(92.5,.6),(130.8,.3))))+.5*_g2(n,150,700))*np.sin(np.pi*tt/2)**.6,.024),t,g)
def loopb(t,k=4,g=.36,s=.588):  # a hit, then time pulls it back
    for i in range(k):
        n,tt=_n(.36); add(sfx,_st(_gn(np.sin(_wh(.36,55+80*np.exp(-tt/.03)))*np.exp(-tt/.09)+.6*_g2(n,500,3000)*np.exp(-tt/.03)),.012),t+i*s,g)
        d=.24; n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(np.sin(_wh(d,300+900*u))*u**2+.5*_g2(n,1200,5000)*u**2),.012),t+i*s+.33,g*.55)
def clkbk(t,k=7,g=.26,s=.09):
    for i in range(k): n,tt=_n(.14); add(sfx,_bell(1480*(1-.05*i),tt,.02,((1,1),(1.7,.6)))+.4*_g2(n,2500,7000)*np.exp(-tt/.005),t+i*s,g,(-.6+.2*i))
def giveup(t,g=.32):
    for i,f in enumerate((233.1,207.7,174.6,130.8)): n,tt=_n(.42); add(sfx,_st(np.tanh(1.5*np.sin(_wh(.42,f*(1-.04*tt/.42))))*np.sin(np.pi*np.minimum(1,tt/.4))**.6*.7,.01),t+i*.21,g)
def sceph(t,d=1.2,g=.3): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(_bell(1174.7,tt,.5,((1,1),(1.5,.6),(2.02,.3)))+.5*np.sin(_wh(d,587+8*np.sin(2*np.pi*7*tt)))*np.sin(np.pi*u)),.018),t,g)
def tmind(t,g=.44): n,tt=_n(1.4); add(sfx,_st(_gn(np.sin(2*np.pi*210*tt)*np.exp(-tt/.03)*1.2+np.sin(_wh(1.4,784*(1-.35*np.minimum(1,tt/.7)))+2.5*np.sin(2*np.pi*31*tt))*np.exp(-tt/.4)*np.minimum(1,tt/.02)),.016),t,g)
def drone5(t,d=1.8,g=.28): n,tt=_n(d); add(sfx,_st(_gn(np.sign(np.sin(_wh(d,110)))*.3+np.sin(_wh(d,164.8))+np.sin(_wh(d,165.9)))*np.sin(np.pi*tt/d)**.5*(.7+.3*(np.sin(2*np.pi*4*tt)>0)),.02),t,g)
def lifei(t,g=.42):
    n,tt=_n(2.); u=tt/2; add(sfx,_st(_gn(sum(np.sin(_wh(2.,f*2**(-.5*np.exp(-tt/.3))))*a for f,a in((261.6,1),(392,.7),(523.3,.5),(659.3,.4),(987.8,.2)))+.4*_g2(n,2000,7000)*np.exp(-tt/.25))*np.minimum(1,tt/.1)*np.exp(-tt/.7),.022),t,g)
def thumph(t,k=3,g=.3,s=.5):
    for i in range(k): n,tt=_n(.5); add(sfx,_st(np.sin(_wh(.5,66+50*np.exp(-tt/.03)))*np.exp(-tt/.08)+.3*np.sin(2*np.pi*659.3*tt)*np.exp(-tt/.12),.01),t+i*s,g)
def scalet(t,g=.32): n,tt=_n(1.3); add(sfx,_st(_gn(np.sin(_wh(1.3,205+25*np.sin(2*np.pi*3*tt)*np.exp(-tt/.4)))*_g2(n,200,900)*2*np.exp(-tt/.5)+np.roll(_bell(277,tt,.25,((1,1),(2.6,.5))),int(.45*SR))*(tt>.45)*.8),.012),t,g)
def cliffw(t,d=2.,g=.24): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(_g2(n,350,1300)*(.6+.4*np.sin(2*np.pi*1.3*tt+3*u))+.5*np.sin(_wh(d,620+70*np.sin(2*np.pi*.8*tt)))*_g2(n,20,60))*np.sin(np.pi*u)**.6,.04),t,g)
def fallg(t,g=.42): n,tt=_n(1.8); add(sfx,_st(_gn(np.sin(_wh(1.8,700*2**(-1.9*np.minimum(1,tt/1.1))))*np.where(tt<1.1,(1-tt/1.4),0)*.6+np.roll(np.sin(2*np.pi*46*tt)*np.exp(-tt/.2)*1.3+_g2(n,100,700)*np.exp(-tt/.1),int(1.15*SR))*(tt>1.15)),.02),t,g)
def hoodr(t,g=.42): n,tt=_n(1.5); add(sfx,_st(_gn(_g2(n,500,2600)*np.sin(np.pi*np.minimum(1,tt/.25))**2*.6+np.roll(sum(np.tanh(1.5*np.sin(2*np.pi*f*tt))*a for f,a in((73.4,1),(103.8,.8),(155.6,.4)))*np.exp(-tt/.35),int(.22*SR))*(tt>.22)),.016),t,g)
def gsnap(t,g=.66):  # two metal fingers, and after it nothing for a moment
    n,tt=_n(1.6); x=_g2(n,1100,5200)*np.exp(-tt/.006)*1.6+_bell(1318.5,tt,.12,((1,1),(2.7,.7)))*.6+np.roll(np.sin(_wh(1.6,42+60*np.exp(-tt/.05)))*np.exp(-tt/.35)*1.1,int(.05*SR))*(tt>.05); add(sfx,_st(_gn(x),.03),t,g)
def dustb(t,d=1.7,g=.34): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(_g2(n,1700,6800)*(.4+.6*rng.random(n))+.35*_g2(n,300,800))*u**.6*(1-u)**1.2*2,.04),t,g)
def pricet(t,g=.32): n,tt=_n(.9); add(sfx,_st(_gn(_g2(n,1500,6000)*np.exp(-tt/.008)+np.roll(_bell(1567,tt,.2),int(.1*SR))*(tt>.1)*.8+np.roll(_bell(2093,tt,.25),int(.2*SR))*(tt>.2)*.7),.01),t,g)
def sizzl(t,d=1.3,g=.36): n,tt=_n(d); add(sfx,_st(_gn(_g2(n,2600,8000)*np.exp(-tt/.5)+.8*np.sin(_wh(d,70+40*np.exp(-tt/.05)))*np.exp(-tt/.12)+.5*_g2(n,900,2500)*(rng.random(n)>.6)*np.exp(-tt/.35)),.02),t,g)
def armcr(t,g=.4): n,tt=_n(.9); add(sfx,_st(_gn(sum(np.roll(_g2(n,400,2800)*np.exp(-tt/.012)*a,int(q*SR))*(tt>=q) for q,a in((0,1),(.05,.6),(.11,.9),(.19,.4)))+np.sin(2*np.pi*64*tt)*np.exp(-tt/.12)),.012),t,g)
def lastg(t,g=.3):
    for i,f in enumerate((493.9,415.3,329.6,246.9)): n,tt=_n(1.6); add(sfx,_st(_bell(f,tt,.6,((1,1),(2,.25),(3,.1))),.016),t+i*.27,g*(1-.13*i))
def bookc(t,g=.32): n,tt=_n(.6); add(sfx,_st(_gn(_g2(n,1100,6500)*np.abs(np.sin(2*np.pi*5.5*tt))**3*np.exp(-tt/.25)+np.roll(np.sin(2*np.pi*150*tt)*np.exp(-tt/.025),int(.36*SR))*(tt>.36)),.014),t,g)
def lonel(t,d=2.2,g=.26): n,tt=_n(d); u=tt/d; add(sfx,_st(np.sin(_wh(d,784*(1+.008*np.sin(2*np.pi*4.5*tt))*2**(-.17*np.clip((u-.4)*4,0,1))))*np.sin(np.pi*u)**1.2*.6+.2*_g2(n,250,700)*np.sin(np.pi*u),.04),t,g)
def dissv(t,d=2.,g=.34):
    n,tt=_n(d); add(sfx,_st(_g2(n,2200,7500)*np.sin(np.pi*tt/d)**1.2*.45,.03),t,g)
    for i in range(12): n,tt=_n(.7); add(sfx,_bell(1318.5*2**(-(0,2,5,7,9,12,14,17,19,21,24,26)[i]/12)*(2 if i%3==0 else 1),tt,.16,((1,1),(2.4,.2))),t+.1+i*.14,g*.42,(-.7,.7,0)[i%3])
def crysl(t,k=6,g=.3,s=.09):
    for i in range(k): n,tt=_n(1.); f=(329.6,466.2,554.4,622.3,830.6,987.8)[i%6]; add(sfx,_st(_bell(f,tt,.4,((1,1),(2.99,.35),(5.2,.12))),.01),t+i*s,g*.8)
def seven(t,g=.36): n,tt=_n(1.6); add(sfx,_st(_gn(_bell(740,tt,.6)+_bell(1046.5,tt,.6)*.7+np.sin(2*np.pi*92.5*tt)*np.exp(-tt/.25)),.016),t,g)
def innr(t,d=1.8,g=.28): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(sum(np.sin(_wh(d,f*(1+.005*np.sin(2*np.pi*5.3*tt+i))))*a for i,(f,a) in enumerate(((415.3,1),(622.3,.5),(830.6,.35))))+.12*_g2(n,1500,4500))*np.sin(np.pi*u)**1.1,.018),t,g)
def spiru(t,d=1.7,g=.34): n,tt=_n(d); u=tt/d; add(sfx,_st(_gn(np.sin(_wh(d,164.8*2**(2.5*u)))+.7*np.sin(_wh(d,207.7*2**(2.5*u)))+.6*_g2(n,700,4000)*(.5+.5*np.sin(2*np.pi*(3+9*u)*tt)))*u**1.2*np.minimum(1,(1-u)/.06),.022),t,g)
def awake(t,g=.5):
    n,tt=_n(2.6); add(sfx,_st(_gn(sum(np.sin(2*np.pi*f*tt+i)*a for i,(f,a) in enumerate(((82.4,1),(164.8,.9),(246.9,.6),(329.6,.6),(466.2,.35),(659.3,.3))))*np.minimum(1,tt/.03)*np.exp(-tt/.8)+.6*_g2(n,600,6000)*np.exp(-tt/.12)),.024),t,g)
def twowy(t,g=.26):
    for q,f in((0,659.3),(.24,155.6)): n,tt=_n(.9); add(sfx,_st(_gn(np.tanh((1 if q==0 else 2)*np.sin(2*np.pi*f*tt))*np.minimum(1,tt/.02)*np.exp(-tt/.25)),.012),t+q,g)
def ampup(t,g=.36): n,tt=_n(1.); u=tt/1.; add(sfx,_st(_gn((np.sin(_wh(1.,110*2**(1.6*u)))+.5*np.sin(_wh(1.,220*2**(1.6*u)))+.3*_g2(n,400,2400))*u**1.3*np.minimum(1,(1-u)/.08)),.016),t,g)
def picks(t,k=6,g=.24,s=.385):
    for i in range(k): n,tt=_n(.5); f=(329.6,370,415.3,466.2,493.9,554.4)[i%6]*2; add(sfx,_gn(_bell(f,tt,.14)+.5*_g2(n,1500,5000)*np.exp(-tt/.004)),t+i*s,g,-.5+.2*i)
def bubbl(t,k=4,g=.28,s=.11):
    for i in range(k): n,tt=_n(.2); f=(392,494,622,740)[i%4]; add(sfx,_gn(np.sin(_wh(.2,f*(1+.45*tt/.2)))*np.sin(np.pi*tt/.2)**.7),t+i*s,g,(-.3,.1,.3,0)[i%4])
def askup(t,g=.26):
    for q,f in((0,415.3),(.15,493.9),(.3,622.3)): n,tt=_n(.6); add(sfx,_st((np.sin(2*np.pi*f*tt)+.25*np.sin(6*np.pi*f*tt)*np.exp(-tt/.04))*np.minimum(1,tt/.006)*np.exp(-tt/.15),.01),t+q,g)
FX.update({f.__name__:f for f in (gvoic,nogo,tgrab,shatr,popst,galax,slotg,warnb,voidn,orbbl,suckg,bigbg,forgh,fourw,plcrk,streak,ruinr,sneak,orbwh,bzzap,runup,clasp,sharp4,teamy,doorp,blink,lidop,cubeh,bootg,skulb,vortx,farfl,papst,rturn,meltg,wavec,shotq,soapp,seepi,lovbl,redbl,pulsb,eyeog,dreadh,loopb,clkbk,giveup,sceph,tmind,drone5,lifei,thumph,scalet,cliffw,fallg,hoodr,gsnap,dustb,pricet,sizzl,armcr,lastg,bookc,lonel,dissv,crysl,seven,innr,spiru,awake,twowy,ampup,picks,bubbl,askup)})
