# fx_moon.py: a fifth set of effects (clip 22): ankle cuff, clock, mirror, sand, stone voice, bird skull, bandages, crescent blades, glass cane, crocodile, scales, boat, flood, rain, toy, taxi
def _q(f,tt,q): return np.sin(2*np.pi*f*tt)*np.exp(-tt/q)
def cuffl(t,g=.35):
    for q,f in((0,2350),(.09,1720),(.21,980)): n,tt=_n(.2); add(sfx,_q(f,tt,.02)+.7*_q(f*1.47,tt,.014)+.9*filt(rng.normal(size=n),[1500,7500],'band')*np.exp(-tt/.004),t+q,g)
def ticka(t,k=5,g=.14,s=.42):
    for i in range(k): n,tt=_n(.07); f=(2600,2050)[i%2]; add(sfx,_q(f,tt,.007)+.5*filt(rng.normal(size=n),[2500,8000],'band')*np.exp(-tt/.003),t+i*s,g,(.3,-.3)[i%2])
def inhale(t,g=.22,d=.6): n,tt=_n(d); u=tt/d; add(sfx,_st(filt(rng.normal(size=n),[900,3400],'band')*u**1.6*(1-u)**.3*2.4,.01),t,g)
def mirrorv(t,d=1.4,g=.15):  # a voice behind glass: glassy tone played backwards
    g*=1.8
    n,tt=_n(d); e=(tt/d)**2.4*np.minimum(1,(d-tt)/.05); add(sfx,_st(sum(a*np.sin(2*np.pi*f*tt+2*np.sin(2*np.pi*r*tt)) for f,a,r in((523,1,1.1),(784,.7,1.7),(1174,.5,2.3),(1760,.3,3.1)))*e*.5,.022),t,g)
def glasscr(t,g=.4,k=26):
    n,tt=_n(.3); add(sfx,_st(filt(rng.normal(size=n),[1800,10000],'band')*np.exp(-tt/.03)*1.6+_q(210,tt,.04),.008),t,g)
    for i in range(k): n,tt=_n(.35); f=rng.uniform(2400,8200); add(sfx,_q(f,tt,rng.uniform(.02,.08)),t+.03+rng.exponential(.22),g*rng.uniform(.1,.4),rng.uniform(-.9,.9))
def sandw(t,d=2.2,g=.16): n,tt=_n(d); o=[]; m=.55+.45*np.sin(2*np.pi*.7*tt+1); r=rng.normal(size=(n,2)); add(sfx,(filt(r,[2800,9000],'band')*m[:,None]*1.1+filt(r,[350,1100],'band')*(1-.5*m)[:,None])*(np.sin(np.pi*tt/d)**.7)[:,None],t,g)
def sandf(t,d=1.5,g=.2):  # sand running through fingers
    n,tt=_n(d); u=tt/d; r=rng.normal(size=(n,2)); add(sfx,filt(r,[3200,11000],'band')*(np.minimum(1,tt/.15)*(1-u)**.8*(1+.5*filt(rng.normal(size=n),40,'low')*12))[:,None],t,g)
def stab(t,g=.45): g*=2; n,tt=_n(.5); add(sfx,_st(filt(rng.normal(size=n),[250,2200],'band')*np.exp(-tt/.022)*1.5+_q(88,tt,.08)*1.1,.006),t,g)
def stonev(t,d=1.3,g=.3): n,tt=_n(d); u=tt/d; r=filt(rng.normal(size=n),[70,340],'band')*3; add(sfx,_st(r*(.4+.6*np.abs(filt(rng.normal(size=n),18,'low')*30))*np.sin(np.pi*u)**.5+.3*filt(rng.normal(size=n),[700,2600],'band')*np.sin(np.pi*u),.018),t,g)
def godv(t,g=.28,d=1.2):  # the skull speaks: a creak, a caw and a very low chest tone
    n,tt=_n(d); u=tt/d; p=52+12*np.sin(np.pi*u); w=2*np.pi*np.cumsum(p)/SR; s=np.maximum(0,np.sin(w))**6; add(sfx,_st((filt(s,[80,500],'band')*2+filt(s,[900,1700],'band')*1.6+.8*np.sin(w*.5))*np.sin(np.pi*u)**.6,.025),t,g)
def bonec(t,g=.3,k=4):
    for i in range(k): n,tt=_n(.12); f=rng.uniform(1100,1500); add(sfx,_q(f,tt,.012)+.7*_q(f*.52,tt,.02)+.4*filt(rng.normal(size=n),[2000,6000],'band')*np.exp(-tt/.003),t+i*.09,g*(1-.12*i),(-.2,.2)[i%2])
def moonr(t,d=2.,g=.1):  # moonlight: slow silver cluster
    n,tt=_n(d+1); add(sfx,_st(sum(np.sin(2*np.pi*f*(1+.002*np.sin(2*np.pi*.9*tt+i))*tt)*np.minimum(1,tt/(d*(.25+.1*i)))*np.exp(-np.maximum(0,tt-d*.6)/.6) for i,f in enumerate((830.6,1244.5,1661.2,2093)))*.4,.02),t,g)
def wrapb(t,k=6,g=.28):
    for i in range(k): n,tt=_n(.2); u=tt/.2; f=rng.uniform(700,1500); add(sfx,filt(rng.normal(size=n),[f,f*3],'band')*np.sin(np.pi*u)**2*(1+u),t+i*.13,g*(.7+.06*i),(-.7,.7)[i%2])
    n,tt=_n(.25); add(sfx,filt(rng.normal(size=n),[400,3500],'band')*np.exp(-tt/.015)*1.6,t+k*.13+.03,g)
def capef(t,g=.35):
    for q,a in((0,1),(.22,.7),(.4,.45)): n,tt=_n(.28); add(sfx,_st(filt(rng.normal(size=n),[160,1300],'band')*np.exp(-((tt-.05)/.03)**2)*2.4,.008),t+q,g*a)
def crescb(t,d=1.1,g=.2,p=1): n,tt=_n(d); u=tt/d; m=(.5+.5*np.sin(2*np.pi*17*tt))**2; x=(filt(rng.normal(size=n),[1600,5200],'band')*1.3+.5*np.sin(2*np.pi*(1900+240*np.sin(2*np.pi*17*tt))*tt))*m*np.sin(np.pi*u)**.6; a=.5+.5*p*(2*u-1); add(sfx,np.stack([x*np.sqrt(1-a),x*np.sqrt(a)],1),t,g)
def tailor(t,g=.28):
    n,tt=_n(.32); add(sfx,filt(rng.normal(size=n),[2500,9000],'band')*(np.sin(2*np.pi*70*tt)>0)*np.minimum(1,tt/.02)*(1-tt/.32),t,g*.8)
    for q,f in((.36,1500),(.5,1900)): n,tt=_n(.09); add(sfx,_q(f,tt,.01)+filt(rng.normal(size=n),[2000,8000],'band')*np.exp(-tt/.004),t+q,g)
def caneg(t,g=.3,k=2):
    for i in range(k): n,tt=_n(.5); add(sfx,_q(1310,tt,.06)+.6*_q(2890,tt,.03)+.7*_q(190,tt,.03)+.5*filt(rng.normal(size=n),[1000,5000],'band')*np.exp(-tt/.005),t+i*.4,g*(1-.2*i))
def crocs(t,g=.45): n,tt=_n(.9); u=tt/.9; s=np.maximum(0,np.sin(2*np.pi*(31+9*u)*tt))**4; add(sfx,_st((filt(s*(1+.3*rng.normal(size=n)),[70,600],'band')*2.2+.4*filt(rng.normal(size=n)*s,[800,3000],'band'))*np.sin(np.pi*u)**.5,.014),t,g*.7); n,tt=_n(.2); add(sfx,filt(rng.normal(size=n),[300,3600],'band')*np.exp(-tt/.012)*1.5+_q(140,tt,.03),t+.8,g)
def shotm(t,g=.5): n,tt=_n(1.3); add(sfx,_st(np.tanh(2*(filt(rng.normal(size=n),[90,3500],'band')*np.exp(-tt/.02)*1.6+_q(66,tt,.09)))+.35*filt(rng.normal(size=n),[200,1600],'band')*np.exp(-tt/.28),.013),t,g)
def boatc(t,g=.24):
    for q,p0,p1 in((0,120,165),(.65,150,105)): n,tt=_n(.6); u=tt/.6; w=2*np.pi*np.cumsum(p0+(p1-p0)*u+9*np.sin(2*np.pi*7*tt))/SR; s=np.maximum(0,np.sin(w))**12; add(sfx,_st(filt(s,[250,1700],'band')*3*np.sin(np.pi*u),.015),t+q,g)
def hipp(t,g=.3):
    for q in(0,.24): n,tt=_n(.3); u=tt/.3; w=2*np.pi*np.cumsum(92+30*np.sin(np.pi*u))/SR; add(sfx,_st(filt(np.tanh(3*np.sin(w)),[80,900],'band')*np.sin(np.pi*u)+.3*filt(rng.normal(size=n),[300,1500],'band')*np.sin(np.pi*u)**2,.01),t+q,g)
def scalec(t,k=5,g=.22):
    for i in range(k): n,tt=_n(.8); f=rng.uniform(1350,2300); add(sfx,_q(f,tt,.13)+.6*_q(f*2.31,tt,.07)+.3*_q(f*3.9,tt,.03),t+i*.17+rng.uniform(0,.04),g*rng.uniform(.4,1),(-.6,.6)[i%2])
def balanc(t,g=.16): n,tt=_n(2.6); add(sfx,_st((_q(622.3,tt,.9)+.7*_q(830.6,tt,.8)+.5*_q(1244.5,tt,.6)+.2*_q(1864,tt,.4))*np.minimum(1,tt/.01),.018),t,g)
def lockd(t,g=.34):
    for q,f in((0,410),(.12,300)): n,tt=_n(.22); add(sfx,_q(f,tt,.03)+.6*_q(f*2.7,tt,.018)+filt(rng.normal(size=n),[500,3500],'band')*np.exp(-tt/.007),t+q,g)
def floodr(t,d=2.4,g=.4): n,tt=_n(d); u=tt/d; r=rng.normal(size=(n,2)); add(sfx,(filt(r,[70,500],'band')*2*(u**.6)[:,None]+filt(r,[600,3200],'band')*(u**.9*(1+.4*np.sin(2*np.pi*3*tt)))[:,None])*np.minimum(1,(d-tt)/.5)[:,None],t,g)
def underw(t,d=1.8,g=.24): n,tt=_n(d); add(sfx,_st(filt(rng.normal(size=n),[50,260],'band')*2.4*np.sin(np.pi*tt/d),.02),t,g); [popw(t+rng.uniform(.1,d-.2),g*.5) for i in range(7)]
def popw(t,g=.1): n,tt=_n(.12); f=rng.uniform(280,620); add(sfx,np.sin(2*np.pi*(f*tt+f*3*tt**2))*np.sin(np.pi*tt/.12)**2,t,g,rng.uniform(-.5,.5))
def rainl(t,d=2.4,g=.14): n,tt=_n(d); r=rng.normal(size=(n,2)); add(sfx,(filt(r,[1200,7500],'band')*.8+filt(r,[200,600],'band')*.5)*(np.sin(np.pi*tt/d)**.5)[:,None],t,g)
def toybox(t,g=.12):  # four notes of a child's toy
    for i,f in enumerate((1661.2,1318.5,1480,1244.5)): n,tt=_n(1.); add(sfx,_st(_q(f,tt,.25)+.35*_q(f*3.93,tt,.05),.006),t+i*.24,g)
def warmh(t,g=.12,d=1.8): n,tt=_n(d); add(sfx,_st(sum(np.sin(2*np.pi*f*tt)*a for f,a in((207.7,1),(311.1,.8),(415.3,.7),(523.3,.55),(830.6,.25)))*np.sin(np.pi*tt/d)**1.2*.5,.016),t,g)
def sealz(t,d=1.2,g=.24): g*=.6; n,tt=_n(d); u=tt/d; f=190+900*u**2; w=2*np.pi*np.cumsum(f)/SR; add(sfx,_st((np.sin(w)+.6*np.sin(1.5*w)+.4*np.sign(np.sin(w*.5)))*u**1.2*np.minimum(1,(d-tt)/.03),.012),t,g*.6); n,tt=_n(1.2); add(sfx,_st(_q(98,tt,.25)*1.3+_q(392,tt,.3)+.5*filt(rng.normal(size=n),[600,5000],'band')*np.exp(-tt/.03),.012),t+d,g*1.5)
def linkb(t,g=.36):
    n,tt=_n(.4); add(sfx,_q(1480,tt,.05)+.8*_q(2210,tt,.035)+filt(rng.normal(size=n),[900,6000],'band')*np.exp(-tt/.008),t,g)
    for i in range(7): n,tt=_n(.2); f=rng.uniform(1800,4200); add(sfx,_q(f,tt,.03),t+.12+i*.06+rng.uniform(0,.03),g*rng.uniform(.15,.45),rng.uniform(-.8,.8))
def taxih(t,g=.18):
    for q,d in((0,.13),(.2,.3)): n,tt=_n(d); add(sfx,_st(filt(np.sign(np.sin(2*np.pi*415*tt))+np.sign(np.sin(2*np.pi*523*tt)),[350,2600],'band')*np.minimum(1,tt/.01)*np.minimum(1,(d-tt)/.03),.005),t+q,g*.6)
def carp(t,d=1.6,g=.24): n,tt=_n(d); u=tt/d; f=96*(1.08-.18*ss_(u)); w=2*np.pi*np.cumsum(f)/SR; x=(filt(np.tanh(2*np.sin(w)+np.sin(2*w)),[60,700],'band')+.5*filt(rng.normal(size=n),[300,2400],'band'))*np.sin(np.pi*u)**1.4; add(sfx,np.stack([x*np.sqrt(1-u),x*np.sqrt(u)],1),t,g)
def ss_(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def falc(t,g=.16): n,tt=_n(.9); u=tt/.9; f=2900-900*u+160*np.sin(2*np.pi*31*tt); w=2*np.pi*np.cumsum(f)/SR; add(sfx,_st((np.sin(w)+.4*np.sin(2*w)+.4*filt(rng.normal(size=n),[2200,5200],'band'))*np.minimum(1,tt/.03)*(1-u)**.8,.03),t,g*.7)
def reedw(t,d=2.4,g=.13): n,tt=_n(d); r=rng.normal(size=(n,2)); m=(.5-.5*np.cos(2*np.pi*tt/d*2))**1.3; add(sfx,filt(r,[1800,6200],'band')*m[:,None]*1.5,t,g)
FX.update({f.__name__:f for f in (cuffl,ticka,inhale,mirrorv,glasscr,sandw,sandf,stab,stonev,godv,bonec,moonr,wrapb,capef,crescb,tailor,caneg,crocs,shotm,boatc,hipp,scalec,balanc,lockd,floodr,underw,rainl,toybox,warmh,sealz,linkb,taxih,carp,falc,reedw)})
