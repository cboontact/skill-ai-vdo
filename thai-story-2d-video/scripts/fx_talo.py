# fx_talo.py: an eighth set of effects (clip 25): walking bamboo, beasts of legend, water dragon, scale gate, ten rings, spear, palm wind, ghost voice, soul eaters, signal
def _e2(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def _ht(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def bambk(t,k=5,g=.26,s=.16):  # hollow stems knocking
    for i in range(k): n,tt=_n(.28); f=rng.choice((294,349,392,466,523))*rng.uniform(.97,1.03); add(sfx,_r(f,tt,.045)+.5*_r(f*2.6,tt,.018)+_ht(n,600,3000)*np.exp(-tt/.004)*.8,t+i*s+rng.uniform(0,.05),g*rng.uniform(.6,1),rng.uniform(-.7,.7))
def bambcr(t,d=1.3,g=.24):  # long wooden creak
    n,tt=_n(d); r=np.cumsum(26+34*np.sin(np.pi*tt/d)**2)/SR; p=np.exp(-((r%1))/.16); add(sfx,_st(filt(p-p.mean(),[260,2400],'band')*np.sin(np.pi*tt/d)**.6*2,.02),t,g)
def leafr(t,d=1.4,g=.2): n,tt=_n(d); add(sfx,_st(_ht(n,2400,8000)*np.sin(np.pi*tt/d)**1.3*(.6+.4*np.sin(2*np.pi*9*tt+2*np.sin(2*np.pi*2.3*tt))),.02),t,g)
def carbr(t,d=.9,g=.22): n,tt=_n(d); add(sfx,_st((np.sin(_wh(d,1150-260*tt/d+30*np.sin(2*np.pi*31*tt)))*.6+_ht(n,900,3600)*.7)*np.minimum(1,tt/.03)*(1-tt/d)**.7,.01),t,g)
def engid(t,d=2.,g=.18): n,tt=_n(d); add(sfx,_st(filt(np.sign(np.sin(_wh(d,58+22*_e2(tt/d))))+.6*np.sign(np.sin(_wh(d,87+33*_e2(tt/d)))),[80,700],'band')*np.sin(np.pi*tt/d)**.4,.012),t,g)
def engulf(t,g=.5):  # everything closes at once
    n,tt=_n(1.1); add(sfx,_st(np.sin(_wh(1.1,150*np.exp(-tt/.25)+42))*np.exp(-tt/.3)*1.2+_ht(n,200,2600)*np.exp(-tt/.12),.02),t,g); bambk(t,10,g*.45,.03)
def mapun(t,g=.22): n,tt=_n(.6); add(sfx,_st(_ht(n,1500,7000)*np.sin(np.pi*tt/.6)*(.5+.5*np.abs(np.sin(2*np.pi*14*tt)))+_ht(n,300,900)*np.exp(-tt/.08)*.6,.015),t,g)
def portl(t,g=.3):
    n,tt=_n(1.9); u=tt/1.9; add(sfx,_st(sum(np.sin(_wh(1.9,f*(1+.12*_e2(u))))*np.sin(2*np.pi*(2+i)*tt+i)**2 for i,f in enumerate((311,466,622,932)))*np.sin(np.pi*u)**.7*.35+_ht(n,500,2600)*np.sin(np.pi*u)**2*.6,.02),t,g)
def qilin(t,g=.28):
    n,tt=_n(1.); u=tt/1.; add(sfx,_st((np.sin(_wh(1.,420+260*np.sin(np.pi*u)))+.5*np.sin(_wh(1.,840+520*np.sin(np.pi*u)))+.3*_ht(n,600,2400))*np.sin(np.pi*u)**.7*(.8+.2*np.sin(2*np.pi*13*tt)),.018),t,g)
    for q in(.1,.3,.55,.75): n,tt=_n(.12); add(sfx,_r(190,tt,.03)+_ht(n,500,2200)*np.exp(-tt/.007),t+q,g*.8)
def fengc(t,g=.24):
    for q,a,b,d in((0,1200,1900,.34),(.32,1900,1500,.26),(.6,1400,2300,.5)): n,tt=_n(d); u=tt/d; w=_wh(d,a+(b-a)*_e2(u)+26*np.sin(2*np.pi*22*tt)); add(sfx,_st((np.sin(w)+.25*np.sin(2*w))*np.sin(np.pi*u)**.8,.02),t+q,g)
    n,tt=_n(1.1); add(sfx,_st(_ht(n,200,1500)*np.sin(2*np.pi*1.7*tt)**2,.02),t,g*.8)
def foxy(t,g=.24):
    for q,f in((0,700),(.17,820),(.36,760)): n,tt=_n(.15); u=tt/.15; add(sfx,filt(np.tanh(2*np.sin(_wh(.15,f*(1+.4*np.sin(np.pi*u))))),[500,3400],'band')*np.sin(np.pi*u)**.7,t+q,g*.6,.2)
    for i in range(9): n,tt=_n(.5); f=1046.5*2**((0,3,5,7,10,12,15,17,19)[i]/12); add(sfx,_r(f,tt,.1),t+.1+i*.06,g*.35,-.6+.15*i)
def lionr(t,g=.36): n,tt=_n(1.2); u=tt/1.2; p=np.sin(_wh(1.2,92+46*np.sin(np.pi*u)))+.6*np.sin(_wh(1.2,140+66*np.sin(np.pi*u))); add(sfx,_st((filt(np.tanh(3*p*(1+.5*np.sin(2*np.pi*27*tt))),[90,1300],'band')+_ht(n,300,1700)*.6)*np.sin(np.pi*u)**.6,.015),t,g)
def morrc(t,g=.26):  # the faceless one: round, questioning purrs
    for q,a,b in((0,300,420),(.22,380,330),(.46,330,560)): n,tt=_n(.2); u=tt/.2; add(sfx,(np.sin(_wh(.2,a+(b-a)*u))+.35*np.sin(_wh(.2,2*(a+(b-a)*u))))*(.6+.4*np.sin(2*np.pi*34*tt))*np.sin(np.pi*u)**.7,t+q,g)
def fluft(t,d=1.2,g=.24):
    k=int(d*15)
    for i in range(k): n,tt=_n(.07); add(sfx,_ht(n,350,2400)*np.sin(np.pi*tt/.07)**1.5,t+i/15,g*(.6+.4*(i%2)),(-.4,.4)[i%2])
def patps(t,k=6,g=.2,s=.09):
    for i in range(k): n,tt=_n(.1); add(sfx,np.sin(_wh(.1,150+90*np.exp(-tt/.01)))*np.exp(-tt/.022)+_ht(n,300,1300)*np.exp(-tt/.008)*.5,t+i*s,g,-.5+i/max(1,k-1))
def spstk(t,g=.36): n,tt=_n(.5); add(sfx,_st(_r(128,tt,.07)+_r(310,tt,.03)*.6+_ht(n,300,2600)*np.exp(-tt/.008),.01),t,g)
def gongb(t,g=.4):  # great gong
    n,tt=_n(3.2); w=_wh(3.2,97*(1-.02*(1-np.exp(-tt/.4)))); add(sfx,_st(sum(a*np.sin(r*w+r)*np.exp(-tt/q)*np.minimum(1,tt/z) for r,a,q,z in((1,1,1.3,.01),(1.48,.6,1.,.02),(2.13,.5,.8,.05),(3.4,.35,.6,.09),(5.1,.2,.4,.12))),.02),t,g*.6)
def demgr(t,d=1.8,g=.32): n,tt=_n(d); u=tt/d; p=44+9*np.sin(2*np.pi*3.1*tt); x=np.tanh(3*(np.sin(_wh(d,p))+.7*np.sin(_wh(d,p*1.51))+.5*np.sin(_wh(d,p*2.02)))*(1+.6*np.sin(2*np.pi*19*tt))); add(sfx,_st((filt(x,[60,900],'band')+_ht(n,250,1400)*.5*np.sin(2*np.pi*19*tt)**2)*np.sin(np.pi*u)**.5,.02),t,g)
def soulf(t,k=3,g=.22):
    for i in range(k): d=.42; n,tt=_n(d); u=tt/d; add(sfx,filt(np.sign(np.sin(_wh(d,900-420*u+60*np.sin(2*np.pi*43*tt)))),[700,3400],'band')*np.sin(np.pi*u)**.8*.7+_ht(n,400,1800)*np.sin(2*np.pi*11*tt)**2*.7,t+i*.24,g*rng.uniform(.6,1),(-.6,.5,0)[i%3])
def dragr(t,g=.42):  # the dragon: long call that opens and falls, water inside it
    d=2.; n,tt=_n(d); u=tt/d; f=130+190*np.sin(np.pi*u**.7)**1.3; x=np.sin(_wh(d,f))+.7*np.sin(_wh(d,f*1.498))+.5*np.sin(_wh(d,f*2.01)); add(sfx,_st((filt(np.tanh(2*x*(1+.35*np.sin(2*np.pi*31*tt))),[120,2200],'band')+_ht(n,400,2600)*.45)*np.sin(np.pi*u)**.55,.022),t,g)
def watup(t,d=1.7,g=.36): n,tt=_n(d); u=tt/d; add(sfx,_st((_ht(n,200,1100)*1.5+_ht(n,1500,6500)*.8*u)*np.minimum(1,tt/.25)*(1-u)**.8,.02),t,g); dripz(t+.6,8,g*.5)
def dripz(t,k=5,g=.16):
    for i in range(k): n,tt=_n(.12); f=rng.uniform(700,1700); add(sfx,np.sin(2*np.pi*(f*tt+f*4*tt**2))*np.exp(-tt/.03),t+rng.uniform(0,1.),g*rng.uniform(.4,1),rng.uniform(-.7,.7))
def gatsh(t,g=.6): n,tt=_n(2.4); add(sfx,_st(np.tanh(2*np.sin(_wh(2.4,41+80*np.exp(-tt/.05)))*np.exp(-tt/.5)+_ht(n,90,1500)*np.exp(-tt/.13)*1.5)+.35*_r(73,tt,.7)+.2*_r(196,tt,.5),.02),t,g)
def scalt(t,k=10,g=.2,s=.07):
    for i in range(k): n,tt=_n(.22); f=(930,1110,1244,1397,1661)[i%5]*rng.uniform(.98,1.02); add(sfx,_r(f,tt,.04)+.5*_r(f*2.2,tt,.02)+_ht(n,1500,5000)*np.exp(-tt/.004)*.6,t+i*s,g*rng.uniform(.6,1),-.6+1.2*i/k)
def thrsp(t,g=.34): n,tt=_n(.4); u=tt/.4; add(sfx,_st(_ht(n,700,4200)*np.sin(np.pi*np.minimum(1,u*1.6))**2*1.3+np.roll(_r(170,tt,.05)+_ht(n,300,1600)*np.exp(-tt/.02),int(.2*SR))*(tt>.2),.01),t,g)
def ringo(t,d=2.,g=.22):  # rings orbiting: five close tones that sweep left and right
    n,tt=_n(d); e=np.sin(np.pi*tt/d)**.7
    for i,f in enumerate((233.1,349.2,466.2,587.3,932.3)): add(sfx,np.sin(2*np.pi*f*tt+3*np.sin(2*np.pi*(1.1+.13*i)*tt+i))*(.5+.5*np.sin(2*np.pi*(1.1+.13*i)*tt+i))*e,t,g*.5/(1+.3*i),(-.7,.6,-.3,.4,0)[i])
def ringc(t,k=5,g=.26,s=.075):  # clasping on to a forearm one by one
    for i in range(k): n,tt=_n(.5); f=466.2*2**((0,3,5,7,10,12,15,17,19,22)[i%10]/12); add(sfx,_r(f,tt,.12)+.6*_r(f*2.76,tt,.05)+_r(150,tt,.025)+_ht(n,900,4500)*np.exp(-tt/.005),t+i*s,g*.8,(-.4,.4)[i%2])
def ringsh(t,g=.46): n,tt=_n(1.2); add(sfx,_st(np.tanh(1.8*np.sin(_wh(1.2,70+420*np.exp(-tt/.06)))*np.exp(-tt/.22)+_ht(n,300,3200)*np.exp(-tt/.07))+.4*_r(466.2,tt,.3)+.25*_r(699,tt,.22),.014),t,g)
def powup(t,g=.36): n,tt=_n(1.6); u=tt/1.6; add(sfx,_st((np.sin(_wh(1.6,58+116*u**2))+.5*np.sin(_wh(1.6,116+350*u**2))+_ht(n,300,3000)*u*.6)*u**1.2*np.minimum(1,(1.6-tt)/.06),.018),t,g)
def marcf(t,k=5,g=.3,s=.42):
    for i in range(k): n,tt=_n(.3); add(sfx,_st(_ht(n,90,800)*np.exp(-tt/.035)*1.6+_ht(n,1000,4000)*np.exp(-tt/.02)*.4+np.sin(_wh(.3,62+40*np.exp(-tt/.02)))*np.exp(-tt/.06),.02),t+i*s,g*(1,.82)[i%2])
def arrws(t,k=6,g=.2):
    for i in range(k): n,tt=_n(.36); u=tt/.36; add(sfx,_ht(n,1400,6000)*np.sin(np.pi*u)**2+.3*np.sin(_wh(.36,1500-600*u))*np.sin(np.pi*u)**2,t+i*.15+rng.uniform(0,.05),g*rng.uniform(.6,1),(-.7,.6,0)[i%3])
def crwnf(t,g=.36):
    for q,a in((0,1),(.22,.5),(.36,.3),(.45,.18)): n,tt=_n(.7); add(sfx,_st(_r(740,tt,.12)+.7*_r(1187,tt,.08)+.5*_r(2093,tt,.05)+_r(120,tt,.04),.01),t+q,g*a)
def gowal(t,k=5,g=.16,s=.36):
    for i in range(k): n,tt=_n(.2); add(sfx,_ht(n,250,2200)*np.sin(np.pi*tt/.2)**2+_r(95,tt,.02),t+i*s,g,(-.2,.2)[i%2])
def palmw(t,g=.34): n,tt=_n(.6); u=tt/.6; add(sfx,_st(_ht(n,250,1900)*np.sin(np.pi*u**.6)**2*1.7+np.sin(_wh(.6,240+120*np.sin(np.pi*u)))*np.sin(np.pi*u)**3*.3,.016),t,g)
def swirl(t,d=1.6,g=.26): n,tt=_n(d); m=np.sin(2*np.pi*1.5*tt); r=_ht(n,350,2600)*np.sin(np.pi*tt/d)**.8; add(sfx,np.stack((r*(.55+.45*m),r*(.55-.45*m)),1)*1.4,t,g)
def fallt(t,g=.4): n,tt=_n(.6); add(sfx,_st(np.sin(_wh(.6,64+90*np.exp(-tt/.025)))*np.exp(-tt/.1)+_ht(n,150,1500)*np.exp(-tt/.03),.01),t,g)
def lovch(t,g=.24):
    for i,f in enumerate((311.1,392,466.2,587.3,784)): n,tt=_n(1.7); add(sfx,_st((np.sin(2*np.pi*f*tt)+.2*np.sin(6*np.pi*f*tt)*np.exp(-tt/.1))*np.minimum(1,tt/.02)*np.exp(-tt/.5),.014),t+i*.075,g*.5)
def boxsh(t,g=.4): n,tt=_n(.6); add(sfx,_st(_r(96,tt,.09)+_r(230,tt,.04)*.7+_ht(n,200,1700)*np.exp(-tt/.012)+.5*np.roll(_r(1400,tt,.02)+_ht(n,1500,5000)*np.exp(-tt/.004),int(.13*SR)),.01),t,g)
def kidla(t,g=.18):
    for i,f in enumerate((640,720,690,800,740,860)): n,tt=_n(.12); u=tt/.12; add(sfx,filt(np.sin(_wh(.12,f*(1.1-.2*u)))+.6*np.sin(_wh(.12,2*f*(1.1-.2*u)))+.3*_ht(n,900,3000),[400,4000],'band')*np.sin(np.pi*u)**.8,t+i*.13,g*(1-.08*i),(-.2,.3)[i%2])
def darks(t,g=.34): n,tt=_n(2.); add(sfx,_st(sum(np.sin(_wh(2.,f*(1-.03*tt))) for f in(65.4,69.3,98,103.8))*np.minimum(1,tt/.3)*np.exp(-tt/.8)*.45+_ht(n,100,500)*np.exp(-tt/.5)*.4,.022),t,g)
def lastb(t,g=.3):  # one bell for Ying Li
    n,tt=_n(3.4); add(sfx,_st(sum(a*_r(f,tt,q) for f,a,q in((523.25,1,1.1),(622.25,.35,.8),(1046.5,.4,.6),(1480,.2,.35))),.012),t,g*.8)
def dummy(t,k=6,g=.3,s=.449):
    for i in range(k): n,tt=_n(.25); add(sfx,_r(210,tt,.035)+.7*_r(480,tt,.016)+_ht(n,400,2600)*np.exp(-tt/.006),t+i*s,g*(.85+.15*(i%2)),.3)
def ghvoi(t,d=1.8,g=.3):  # wordless call from far away, two soft vowels with a long tail
    n,tt=_n(d); u=tt/d; f=392+75*np.sin(np.pi*u)**2+5*np.sin(2*np.pi*5.2*tt); w=_wh(d,f); x=sum(np.sin(h*w)/h*np.exp(-((h*430-760)/520)**2) for h in range(1,8))+.25*_ht(n,700,2800); e=np.sin(np.pi*u)**.9
    for q,a,p in((0,1,-.1),(.28,.5,.5),(.56,.3,-.6),(.84,.16,.2)): add(sfx,x*e,t+q,g*a,p)
def heart2(t,k=3,g=.4,s=.85):
    for i in range(k):
        for q,a in((0,1),(.22,.7)): n,tt=_n(.3); add(sfx,np.sin(_wh(.3,52+34*np.exp(-tt/.02)))*np.exp(-tt/.07),t+i*s+q,g*a)
def morph(t,g=.38): n,tt=_n(1.); u=tt; add(sfx,_st((np.sin(_wh(1.,392*(1-.86*_e2(u))))+.6*np.sin(_wh(1.,404*(1-.88*_e2(u))))+_ht(n,200,1900)*u)*np.sin(np.pi*np.minimum(1,u*.98+.02))**.5,.016),t,g)
def crkst(t,k=7,g=.32):
    for i in range(k): n,tt=_n(.16); add(sfx,_ht(n,500,4200)*np.exp(-tt/.008)*1.3+_r(260,tt,.02),t+(i/k)**.7*.9,g*rng.uniform(.6,1),rng.uniform(-.6,.6))
def gatbr(t,g=.66):
    n,tt=_n(2.6); add(sfx,_st(np.tanh(2.4*np.sin(_wh(2.6,36+110*np.exp(-tt/.07)))*np.exp(-tt/.6)+2*_ht(n,100,2400)*np.exp(-tt/.22)),.02),t,g)
    for i in range(22): n,tt=_n(.2); add(sfx,_ht(n,250,2600)*np.exp(-tt/.02)+_r(rng.uniform(180,420),tt,.03),t+.1+rng.random()**1.4*1.7,g*rng.uniform(.1,.35),rng.uniform(-.8,.8))
def slowm(t,g=.36): n,tt=_n(1.4); u=tt/1.4; add(sfx,_st(np.sin(_wh(1.4,210*(1-u)**1.6+38))*(1-u)**.5+.5*_ht(n,120,900)*(1-u)**2,.02),t,g)
def pushh(t,g=.42): n,tt=_n(.5); add(sfx,_st(_ht(n,200,2400)*np.exp(-tt/.05)*1.4+np.sin(_wh(.5,80+120*np.exp(-tt/.02)))*np.exp(-tt/.09),.012),t,g)
def ringp(t,k=10,g=.26,s=.13):  # ten rings pass from father to son: five low notes, then five warm ones
    for i in range(k): n,tt=_n(1.); f=233.1*2**((0,3,5,7,10,14,16,19,21,26)[i%10]/12); add(sfx,_st(_r(f,tt,.3)+.5*_r(2*f,tt,.16)+.25*_r(2.76*f,tt,.06),.01),t+i*s,g*.7)
def lastw(t,g=.3): n,tt=_n(2.4); u=tt/2.4; add(sfx,_st(_ht(n,500,2600)*np.sin(np.pi*u)**2*.7+sum(np.sin(2*np.pi*f*tt) for f in(311.1,466.2,587.3))*np.sin(np.pi*u)**2*.22,.02),t,g)
def finbl(t,g=.62):
    n,tt=_n(2.8); add(sfx,_st(np.tanh(2.2*np.sin(_wh(2.8,40+240*np.exp(-tt/.08)))*np.exp(-tt/.6)+1.6*_ht(n,160,3200)*np.exp(-tt/.2)),.02),t,g)
    for i,f in enumerate((311.1,466.2,622.3,784,932.3)): n,tt=_n(2.2); add(sfx,_st(_r(f,tt,.6),.012),t+.25+i*.06,g*.2)
def soulr(t,k=8,g=.18):
    for i in range(k): d=.7; n,tt=_n(d); u=tt/d; f=622*2**((0,3,5,7,10,12,15,17)[i%8]/12); add(sfx,np.sin(_wh(d,f*(1+.25*u)))*np.sin(np.pi*u)**1.4,t+i*.13,g,rng.uniform(-.7,.7))
def queri(t,g=.24):
    for q,f in((0,523.25),(.12,622.25),(.24,932.3)): n,tt=_n(.4); add(sfx,(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.005)*np.exp(-tt/.1),t+q,g)
def sigpl(t,k=4,g=.28,s=.5):
    for i in range(k):
        n,tt=_n(.9); add(sfx,_st(np.sin(_wh(.9,466.2+0*tt))*np.exp(-tt/.16)+.5*np.sin(_wh(.9,1398+0*tt))*np.exp(-tt/.07)+.6*np.sin(_wh(.9,58+0*tt))*np.exp(-tt/.2),.02),t+i*s,g); add(sfx,np.sin(_wh(.9,466.2+0*tt))*np.exp(-tt/.12),t+i*s+.2,g*.3,.7)
def eyeop(t,g=.32): n,tt=_n(1.5); u=tt/1.5; add(sfx,_st(filt(np.sign(np.sin(_wh(1.5,49+3*np.sin(2*np.pi*4*tt)))),[60,520],'band')*np.sin(np.pi*u)**.7+_ht(n,900,3000)*np.sin(np.pi*u)**4*.4,.02),t,g)
def ringf(t,k=5,g=.24,s=.1):  # small jewelled rings
    for i in range(k): n,tt=_n(.5); f=(1568,1864.7,2093,2489,2793.8)[i%5]; add(sfx,_r(f,tt,.11)+.4*_r(f*2.4,tt,.04),t+i*s,g*.8,-.4+.2*i)
def ufohm(t,d=2.,g=.26): n,tt=_n(d); add(sfx,_st((np.sin(_wh(d,180+22*np.sin(2*np.pi*3.4*tt)))+.5*np.sin(_wh(d,540+66*np.sin(2*np.pi*3.4*tt)))+.4*np.sin(_wh(d,91+0*tt)))*np.sin(np.pi*tt/d)**.6*.7,.022),t,g)
FX.update({f.__name__:f for f in (bambk,bambcr,leafr,carbr,engid,engulf,mapun,portl,qilin,fengc,foxy,lionr,morrc,fluft,patps,spstk,gongb,demgr,soulf,dragr,watup,dripz,gatsh,scalt,thrsp,ringo,ringc,ringsh,powup,marcf,arrws,crwnf,gowal,palmw,swirl,fallt,lovch,boxsh,kidla,darks,lastb,dummy,ghvoi,heart2,morph,crkst,gatbr,slowm,pushh,ringp,lastw,finbl,soulr,queri,sigpl,eyeop,ringf,ufohm)})
