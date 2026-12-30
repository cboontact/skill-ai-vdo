# fx_gorr.py: effects of clip 30: sand and empty sky, a living black sword, a laughing god, shadow beasts, a gate to eternity, light on water
def _e2(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def _ht(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _vow(d,f,F,q=(120,180,300)):  # a throat: rich tone shaped at the frequencies F
    n,tt=_n(d); w=_wh(d,f); f=np.broadcast_to(f,n); h9=np.arange(1,22); return norm9(sum(np.sin(h*w+h)*h**-.5*sum(np.exp(-((h*f-a)/b)**2) for a,b in zip(F,q)) for h in h9))
def norm9(x): return x/(np.abs(x).max()+1e-9)
def sandg(t,d=2.,g=.2): n,tt=_n(d); u=tt/d; add(sfx,_st(_ht(n,900,5200)*np.sin(np.pi*u)**1.2*(.6+.4*np.sin(2*np.pi*1.7*tt+2*np.sin(3*tt)))+.5*_ht(n,220,700)*np.sin(np.pi*u)**2,.02),t,g)
def prayb(t,k=5,g=.2):  # murmured syllables, no words
    for i in range(k): d=.2; n,tt=_n(d); add(sfx,_vow(d,118+(6,0,9,-4,-10)[i%5]-8*tt/d,((480,1100,2400),(340,1900,2500),(620,1250,2500))[i%3])*np.sin(np.pi*tt/d)**.8+.25*_ht(n,1800,5000)*np.exp(-tt/.03),t+i*.21,g,(-.1,.1)[i%2])
def hollw(t,d=2.,g=.24): n,tt=_n(d); u=tt/d; add(sfx,_st((np.sin(_wh(d,233-50*u+9*np.sin(2*np.pi*.9*tt)))*.5+np.sin(_wh(d,349-75*u+14*np.sin(2*np.pi*.7*tt)))*.3+_ht(n,240,620)*.9)*np.sin(np.pi*u)**.9,.03),t,g)
def namem(t,g=.42): n,tt=_n(1.6); add(sfx,_st(np.tanh(1.7*np.sin(_wh(1.6,49+60*np.exp(-tt/.04)))*np.exp(-tt/.34))+.35*_r(196,tt,.5)+.22*_r(207.6,tt,.6)+_ht(n,200,1400)*np.exp(-tt/.02),.02),t,g)
def crwnk(t,k=1,g=.28,s=.42):  # gold that splits
    for i in range(k): n,tt=_n(.7); add(sfx,_st(.8*_r(1244*(1-.05*i),tt,.1)+.6*_r(1867*(1-.05*i),tt,.07)+np.roll(_ht(n,1200,6000)*np.exp(-tt/.012)*1.2+_r(380,tt,.03),int(.09*SR))*(tt>.09),.01),t+i*s,g,)
def warmhg(t,g=.24):
    for i,m in enumerate((58,62,65,70)): n,tt=_n(1.6); f=440*2**((m-69)/12); add(sfx,_st((np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.07)*np.exp(-tt/.5),.016),t+i*.09,g*.5)
def stepsd(t,k=4,g=.2,s=.4):  # one heavy, one light, in sand
    for i in range(k): n,tt=_n(.24); q=i%2; add(sfx,_ht(n,(280,700)[q],(1900,3600)[q])*np.sin(np.pi*np.minimum(1,tt/.2))**1.6+(1-q)*_r(74,tt,.03),t+i*s,g*(1,.6)[q],(-.2,.25)[q])
def wellr(t,d=1.2,g=.22): n,tt=_n(d); r=np.cumsum(19+16*np.sin(np.pi*tt/d))/SR; add(sfx,_st(filt(np.exp(-(r%1)/.1)-.1,[420,3000],'band')*np.sin(np.pi*tt/d)**.5*6.5,.015),t,g)
def dropw(t,g=.36):  # the last drop falls into an empty well
    for q,a in((0,1),(.23,.45),(.46,.22),(.69,.1)): n,tt=_n(.4); add(sfx,np.sin(2*np.pi*(640*tt+1500*tt**2))*np.exp(-tt/.045)+.4*_r(320,tt,.06),t+q,g*a,(-.4,.4)[int(q*10)%2])
def idolh(t,d=2.,g=.2): n,tt=_n(d); add(sfx,_st(sum(np.sin(2*np.pi*f*tt+i)*(.6+.4*np.sin(2*np.pi*(.8+.3*i)*tt)) for i,f in enumerate((174.6,233.1,349.2,466.2)))*np.sin(np.pi*tt/d)**.8*.7,.02),t,g)
def lastbr(t,g=.3): n,tt=_n(1.5); u=tt/1.5; add(sfx,_st(_ht(n,700,2600)*np.sin(np.pi*u**.6)**1.5+.35*np.sin(_wh(1.5,392-110*u))*np.sin(np.pi*u**.6)**2,.02),t,g)
def digsd(t,k=3,g=.28,s=.36):
    for i in range(k): n,tt=_n(.34); u=tt/.34; add(sfx,_st(_ht(n,350,3000)*np.sin(np.pi*u**.5)**2*(.5+.5*np.abs(np.sin(2*np.pi*23*tt))),.012),t+i*s,g)
def stonp(t,g=.34): n,tt=_n(.5); add(sfx,_st(_r(142,tt,.06)+.6*_r(355,tt,.025)+_ht(n,300,2200)*np.exp(-tt/.014),.01),t,g)
def wispx(t,d=1.4,g=.3,s=1):  # breath that almost speaks, wanders left to right
    n,tt=_n(d); u=tt/d; x=(_ht(n,1500,2300)*np.sin(2*np.pi*3.1*tt+.4)**2+_ht(n,2800,4700)*np.sin(2*np.pi*4.3*tt+1.7)**4+.7*_ht(n,480,900)*np.sin(2*np.pi*2.3*tt)**2)*np.sin(np.pi*u)**.6; p=.5+.42*np.sin(2*np.pi*.6*tt*s); add(sfx,np.stack((x*(1-p),x*p),1)*1.7,t,g)
def oasr(t,g=.2):
    for i in range(7): d=.1; n,tt=_n(d); f=(2093,2637,2349,3136)[i%4]; add(sfx,np.sin(_wh(d,f*(1+.16*np.sin(np.pi*tt/d))))*np.sin(np.pi*tt/d)**1.4,t+(0,.12,.2,.52,.62,1.0,1.12)[i],g*.55,(-.7,.6,0,.7,-.5,.3,-.2)[i])
    n,tt=_n(1.8); add(sfx,_st(_ht(n,1800,6500)*np.sin(np.pi*tt/1.8)**1.6*.6,.02),t,g)
def watrs(t,g=.32):
    n,tt=_n(.9); add(sfx,_st(_ht(n,500,4200)*np.minimum(1,tt/.03)*np.exp(-tt/.18),.018),t,g)
    for i in range(7): n,tt=_n(.13); f=rng.uniform(600,1500); add(sfx,np.sin(2*np.pi*(f*tt+f*3*tt**2))*np.exp(-tt/.03),t+.12+i*.09+rng.uniform(0,.04),g*.55,rng.uniform(-.7,.7))
def frtpp(t,k=5,g=.24,s=.08):
    for i in range(k): n,tt=_n(.2); f=392*2**((0,3,5,7,10)[i%5]/12); add(sfx,np.sin(_wh(.2,f*(1+.5*np.exp(-tt/.012))))*np.exp(-tt/.045)+_ht(n,800,2600)*np.exp(-tt/.005)*.5,t+i*s,g,-.5+i*.25)
def gobcl(t,g=.24):
    for q,f in((0,1568),(.34,1396.9),(.8,1661)): n,tt=_n(.7); add(sfx,_st(_r(f,tt,.17)+.6*_r(f*2.74,tt,.08)+_r(260,tt,.02),.008),t+q,g)
def laugr(t,k=6,g=.4,f0=112,b=2.6):  # a big god laughing: open throat, falling
    for i in range(k): d=.19; n,tt=_n(d); f=f0*(1.25-.05*i)*(1+.2*np.sin(np.pi*tt/d)); add(sfx,_st(b*_vow(d,f,(730,1150,2500),(170,220,380))*np.sin(np.pi*tt/d)**.7+.3*_ht(n,700,2600)*np.exp(-tt/.03),.012),t+i*.2,g*(1-.07*i))
def gatcl(t,g=.44): n,tt=_n(1.7); add(sfx,_st(np.tanh(1.8*np.sin(_wh(1.7,62+70*np.exp(-tt/.03)))*np.exp(-tt/.3)+_ht(n,150,1800)*np.exp(-tt/.05))+.3*_r(311,tt,.4)+.2*_r(466,tt,.3),.02),t,g)
def bowdn(t,k=5,g=.24,s=.1):
    for i in range(k): n,tt=_n(.3); add(sfx,_r(96-4*i,tt,.05)+_ht(n,250,1200)*np.exp(-tt/.02)*.6,t+i*s,g,-.6+.3*i)
def hrtbr(t,g=.42):  # wood and glass give way
    n,tt=_n(1.2); add(sfx,_st(_ht(n,900,6000)*np.exp(-tt/.02)*1.3+_r(131,tt,.12)+.5*_r(185,tt,.1),.012),t,g)
    for i in range(9): n,tt=_n(.4); f=rng.uniform(1300,3600); add(sfx,_r(f,tt,.05),t+.05+rng.uniform(0,.5),g*.3,rng.uniform(-.8,.8))
def throwi(t,g=.36): n,tt=_n(.45); u=tt/.45; add(sfx,_ht(n,400,2600)*np.sin(np.pi*u)**2*1.2,t,g*.8); n,tt=_n(.7); add(sfx,_st(_r(220,tt,.05)+_ht(n,300,3400)*np.exp(-tt/.03)*1.3+_r(520,tt,.03),.012),t+.5,g)
def godro(t,d=1.2,g=.42): n,tt=_n(d); u=tt/d; add(sfx,_st(np.tanh(2.4*_vow(d,86+34*np.sin(np.pi*u)+4*np.sin(2*np.pi*27*tt),(600,1000,2300),(200,260,420)))*np.sin(np.pi*u)**.5+_ht(n,120,900)*np.sin(np.pi*u)*(.6+.4*np.sin(2*np.pi*13*tt)),.018),t,g)
def chokg(t,d=1.3,g=.32): n,tt=_n(d); r=np.cumsum(38+20*np.sin(2*np.pi*2.6*tt))/SR; add(sfx,_st(filt(np.exp(-(r%1)/.12)-.12,[300,1800],'band')*np.sin(np.pi*tt/d)**.5*2.2+.6*np.roll(_r(80,tt,.08),0),.01),t,g)
def liftu(t,g=.28): n,tt=_n(.9); u=tt/.9; add(sfx,_st(np.sin(_wh(.9,110+190*u**1.5))*np.sin(np.pi*u)**1.2*.6+_ht(n,300,2200)*np.sin(np.pi*u)**2,.02),t,g)
def swdhm(t,d=2.2,g=.3):  # the sword breathes
    n,tt=_n(d); e=np.sin(np.pi*tt/d)**.6; add(sfx,_st((np.sin(_wh(d,69.3+.8*np.sin(2*np.pi*1.3*tt)))+.7*np.sin(_wh(d,73.4+0*tt))+.45*np.sin(_wh(d,146.8+5*np.sin(2*np.pi*2.1*tt)))+.25*np.sin(_wh(d,1108+12*np.sin(2*np.pi*5*tt)))*np.sin(2*np.pi*.8*tt)**2)*e*.7,.024),t,g)
def swdrv(t,g=.42): n,tt=_n(2.2); add(sfx,_st(_ht(n,2200,7500)*np.minimum(1,tt/.09)*np.exp(-tt/.1)+.5*sum(a*_r(f,tt,q) for f,a,q in((587.3,1,.7),(622.3,.8,.6),(1480,.6,.4),(2489,.4,.25)))+np.sin(_wh(2.2,55+0*tt))*np.exp(-tt/.5)*.7,.016),t,g)
def crwfl(t,k=5,g=.26,s=.1):
    for i in range(k): n,tt=_n(.5); f=(988,1318,1109,1480,880)[i%5]; add(sfx,_r(f,tt,.08)+.6*_r(f*1.62,tt,.05)+_r(170,tt,.03),t+i*s,g*(1-.08*i),-.6+.3*i)
def fliph(t,g=.5): n,tt=_n(.4); u=tt/.4; add(sfx,_ht(n,600,4800)*u**2*np.minimum(1,(1-u)/.05)*1.2,t-.36,g*.8); n,tt=_n(1.4); add(sfx,_st(np.tanh(2*np.sin(_wh(1.4,58+130*np.exp(-tt/.04)))*np.exp(-tt/.26))+.4*_r(587.3,tt,.4)+.3*_r(622.3,tt,.35)+_ht(n,400,3600)*np.exp(-tt/.03),.016),t,g)
def stabg(t,g=.56): n,tt=_n(.22); add(sfx,_ht(n,1800,8000)*np.sin(np.pi*tt/.22)**2*1.2,t-.15,g*.6); n,tt=_n(1.3); add(sfx,_st(np.tanh(2.2*np.sin(_wh(1.3,70+160*np.exp(-tt/.03)))*np.exp(-tt/.2)+_ht(n,300,2800)*np.exp(-tt/.035)*1.2)+.35*_r(932,tt,.3)+.3*_r(1397,tt,.25),.014),t,g)
def goldrp(t,k=6,g=.22,s=.16):  # thick, bright drops
    for i in range(k): n,tt=_n(.32); f=(784,932,1174.7,1046.5)[i%4]; add(sfx,np.sin(2*np.pi*(f*tt+f*.8*tt**2))*np.exp(-tt/.07)+.4*_r(f*2.7,tt,.03),t+i*s,g*(1-.06*i),(-.4,.3,0)[i%3])
def falgd(t,g=.56): n,tt=_n(1.8); add(sfx,_st(np.tanh(2*np.sin(_wh(1.8,44+80*np.exp(-tt/.045)))*np.exp(-tt/.38)+_ht(n,100,1300)*np.exp(-tt/.1)*1.3)+.3*_ht(n,1500,5000)*np.exp(-((tt-.35)/.2)**2),.02),t,g)
def oathb(t,g=.5): n,tt=_n(2.2); c=_ht(n,1200,7000)*np.exp(-tt/.03)+_ht(n,60,420)*np.exp(-tt/.55)*(1+.5*np.sin(2*np.pi*7*tt))*1.6; add(sfx,_st(c+np.sin(_wh(2.2,46+30*np.exp(-tt/.06)))*np.exp(-tt/.5),.022),t,g)
def shris(t,d=1.5,g=.38): n,tt=_n(d); u=tt/d; add(sfx,_st((np.sin(_wh(d,41+70*u**2))+.7*np.sin(_wh(d,61+108*u**2))+_ht(n,160,1400)*(.4+u))*np.sin(np.pi*u**1.4)**.8,.022),t,g)
def shbst(t,k=3,g=.3,s=.28):  # beasts: a wet growl with clicking teeth
    for i in range(k):
        d=.5; n,tt=_n(d); u=tt/d; b=(74,58,92,66)[i%4]; add(sfx,_st(np.tanh(2.6*_vow(d,b*(1+.35*np.sin(np.pi*u)),(420,1450,2700),(150,260,400))*(1+.6*np.sin(2*np.pi*31*tt)))*np.sin(np.pi*u)**.6,.012),t+i*s,g,)
        for j in range(4): n,tt=_n(.03); add(sfx,_ht(n,1900,5200)*np.exp(-tt/.004),t+i*s+.3+j*.045,g*.6,(-.6,.6,0)[i%3])
def cursv(t,d=1.3,g=.26):  # something creeping under the skin
    n,tt=_n(d); p=(rng.random(n)<.0011*np.sin(np.pi*tt/d)).astype(float); x=np.convolve(p,np.exp(-np.arange(400)/70)*np.sin(np.arange(400)*.31),'same'); add(sfx,_st(x*1.4+.35*np.sin(_wh(d,104-30*tt/d))*np.sin(np.pi*tt/d),.02),t,g)
def hrgls(t,d=2.,g=.24): n,tt=_n(d); add(sfx,_st(_ht(n,3200,8000)*(.8+.2*rng.random(n))*np.minimum(1,tt/.1)*np.minimum(1,(d-tt)/.3)*.8,.01),t,g); [add(sfx,_r(1760-90*i,_n(.2)[1],.03),t+.3+i*.42,g*.7,(-.2,.2)[i%2]) for i in range(int((d-.4)/.42))]
def plhop(t,k=3,g=.3,s=.42):
    for i in range(k): n,tt=_n(.4); u=tt/.4; add(sfx,_st(np.sin(_wh(.4,170+420*np.sin(np.pi*u)))*np.sin(np.pi*u)**1.5*.7+_ht(n,500,3000)*np.sin(np.pi*u)**2*.8,.02),t+i*s,g*.8)
def mapro(t,g=.24): n,tt=_n(.7); u=tt/.7; add(sfx,_st(_ht(n,1100,5200)*np.sin(np.pi*u**.7)*(.45+.55*np.abs(np.sin(2*np.pi*11*tt+3*u))),.014),t,g)
def etern(t,d=3.2,g=.32):  # a body made of stars
    n,tt=_n(d); u=tt/d; add(sfx,_st(sum(np.sin(2*np.pi*f*tt+2.*np.sin(2*np.pi*(.21+.07*i)*tt+i))*(.55+.45*np.sin(2*np.pi*(.4+.11*i)*tt+i)) for i,f in enumerate((58.3,116.5,174.6,233.1,349.2,523.3,784)))*np.sin(np.pi*u)**.7*.3,.03),t,g)
    for i in range(12): n,tt=_n(.7); f=1046.5*2**((0,3,7,10,12,15,19)[i%7]/12); add(sfx,_r(f,tt,.12),t+.3+i*.16,g*.22,rng.uniform(-.8,.8))
def wishs(t,g=.28):
    for i,f in enumerate((698.5,932.3,1174.7,1396.9,1864.7)): n,tt=_n(1.6); add(sfx,_st(_r(f,tt,.42)+.25*_r(f*3,tt,.1),.012),t+i*.06,g*.5)
def vansh(t,k=5,g=.3,s=.14):  # each god blown away
    for i in range(k): n,tt=_n(.9); u=tt/.9; add(sfx,_st(_ht(n,700,5600)*np.sin(np.pi*u**.6)**1.4*.8+np.sin(_wh(.9,620*2**(-1.5*u)))*np.exp(-tt/.2)*.4,.02),t+i*s,g*.7)
def lockk(t,g=.34):
    for q,f in((0,233),(.13,311)): n,tt=_n(.6); add(sfx,_st(_r(f,tt,.1)+.7*_r(f*2.57,tt,.07)+.5*_r(f*4.1,tt,.04)+_ht(n,900,5000)*np.exp(-tt/.007),.008),t+q,g)
def axeli(t,g=.44): n,tt=_n(1.6); add(sfx,_st(_ht(n,1400,8500)*np.exp(-tt/.05)*(1+np.sign(np.sin(2*np.pi*61*tt)))*.6+_ht(n,70,520)*np.exp(-tt/.42)*1.5+.35*_r(349.2,tt,.5)+.25*_r(523.3,tt,.4),.02),t,g)
def kidcr(t,k=3,g=.22):
    for i in range(k): d=.36; n,tt=_n(d); u=tt/d; add(sfx,_vow(d,(430,520,470)[i%3]*(1+.18*np.sin(np.pi*u)-.12*u),(950,1500,3100),(220,300,500))*np.sin(np.pi*u)**.7,t+i*.17,g,(-.6,.5,0)[i%3])
def cagec(t,k=6,g=.3,s=.07):
    for i in range(k): n,tt=_n(.4); add(sfx,_st(np.sin(_wh(.4,84+70*np.exp(-tt/.03)))*np.exp(-tt/.08)+_ht(n,250,2000)*np.exp(-tt/.02)+.3*_r(415,tt,.07),.01),t+i*s,g*(.7+.05*i))
def thlnd(t,g=.6): n,tt=_n(.5); add(sfx,_ht(n,300,2600)*(tt/.5)**2*.9,t-.5,g*.6); n,tt=_n(2.); add(sfx,_st(np.tanh(2.1*np.sin(_wh(2.,40+95*np.exp(-tt/.05)))*np.exp(-tt/.4)+_ht(n,90,1600)*np.exp(-tt/.12)*1.3)+_ht(n,1800,7500)*np.exp(-tt/.05)*(1+np.sign(np.sin(2*np.pi*47*tt)))*.4,.022),t,g)
def arenc(t,d=2.,g=.22):  # an arena full of gods
    n,tt=_n(d); add(sfx,_st(sum(filt(rng.normal(size=n),[f*.9,f*1.12],'band')*(.6+.4*np.sin(2*np.pi*r*tt+f)) for f,r in((420,1.3),(700,1.9),(1150,2.6),(1700,3.1)))*np.sin(np.pi*tt/d)**.6*2.2,.03),t,g)
def zbolz(t,g=.4): n,tt=_n(1.2); add(sfx,_st(filt(np.sign(np.sin(_wh(1.2,118+20*np.sin(2*np.pi*17*tt)))),[300,4200],'band')*np.exp(-tt/.14)+_ht(n,2000,9000)*np.exp(-tt/.03)+.5*_r(587,tt,.4),.014),t,g)
def hushh(t,k=3,g=.24,s=.3):
    for i in range(k): n,tt=_n(.34); add(sfx,_ht(n,2300,6200)*np.sin(np.pi*tt/.34)**.9,t+i*s,g*(1-.12*i),(-.5,.1,.6)[i%3])
def clnkk(t,g=.46): n,tt=_n(1.2); add(sfx,_st(sum(a*_r(f,tt,q) for f,a,q in((415,1,.16),(1032,.8,.22),(1687,.6,.18),(2710,.5,.12),(3920,.3,.07)))*.7+_ht(n,1500,8000)*np.exp(-tt/.012)+_r(88,tt,.08),.012),t,g)
def herod(t,g=.42): n,tt=_n(1.); u=tt; add(sfx,_st(_ht(n,300,3200)*np.sin(np.pi*u**1.6)**1.3,.02),t-.45,g*.7); [add(sfx,_st((np.sin(2*np.pi*f*_n(1.4)[1])+.4*np.sin(4*np.pi*f*_n(1.4)[1]))*np.minimum(1,_n(1.4)[1]/.03)*np.exp(-_n(1.4)[1]/.45),.014),t+.1+i*.07,g*.4) for i,f in enumerate((233.1,349.2,466.2,587.3))]
def swbrk(t,g=.62):  # the black sword shatters
    n,tt=_n(2.2); add(sfx,_st(np.tanh(2.2*np.sin(_wh(2.2,45+150*np.exp(-tt/.04)))*np.exp(-tt/.4)+_ht(n,200,3500)*np.exp(-tt/.08)*1.4)+.4*np.sin(_wh(2.2,587*2**(-tt*1.2)))*np.exp(-tt/.5),.02),t,g)
    for i in range(16): n,tt=_n(.4); f=rng.uniform(1100,4200); add(sfx,_r(f,tt,.05)+.5*_r(f*1.48,tt,.03),t+.06+rng.uniform(0,.8),g*.24,rng.uniform(-.85,.85))
def gaten(t,d=2.4,g=.44): n,tt=_n(d); u=tt/d; add(sfx,_st(_ht(n,60,420)*np.sin(np.pi*u)**.5*1.3+.5*sum(np.sin(2*np.pi*f*tt)*_e2(u*1.4-.12*i) for i,f in enumerate((174.6,261.6,349.2,523.3,698.5)))*np.minimum(1,(d-tt)/.8)*.5,.026),t,g)
def stpwt(t,k=4,g=.22,s=.4):
    for i in range(k): n,tt=_n(.3); add(sfx,_ht(n,700,3800)*np.exp(-tt/.035)+np.sin(2*np.pi*(420*tt+900*tt**2))*np.exp(-tt/.05)*.6,t+i*s,g,(-.2,.2)[i%2])
def axedr(t,g=.44): n,tt=_n(1.); add(sfx,_st(_r(233,tt,.1)+.6*_r(599,tt,.1)+_ht(n,900,4000)*np.exp(-tt/.01),.01),t,g*.7); n,tt=_n(1.1); add(sfx,_st(_ht(n,350,3800)*np.minimum(1,tt/.02)*np.exp(-tt/.2)*1.3+np.sin(_wh(1.1,80+50*np.exp(-tt/.05)))*np.exp(-tt/.14),.02),t+.08,g)
def nopex(t,g=.3):
    for q in(0,.14): n,tt=_n(.3); add(sfx,_st(filt(np.sign(np.sin(_wh(.3,139-20*tt/.3))),[120,1100],'band')*np.exp(-tt/.09),.008),t+q,g)
def kidlf(t,g=.2):
    for i,f in enumerate((587,698,659,784,698)): d=.13; n,tt=_n(d); add(sfx,_vow(d,f*(1.12-.22*tt/d),(1000,1700,3300),(260,340,500))*np.sin(np.pi*tt/d)**.8,t+i*.14,g,(-.2,.2)[i%2])
def hugcl(t,g=.26): n,tt=_n(.7); add(sfx,_st(_ht(n,250,1500)*np.sin(np.pi*tt/.7)**1.6+.8*np.sin(_wh(.7,72+20*np.exp(-tt/.05)))*np.exp(-tt/.15),.014),t,g); warmhg(t+.12,g*.8)
def rebrn(t,g=.34):  # light opens and a child breathes in
    n,tt=_n(2.6); u=tt/2.6; add(sfx,_st(sum((np.sin(2*np.pi*f*tt)+.2*np.sin(4*np.pi*f*tt))*_e2(u*2.4-.18*i) for i,f in enumerate((233.1,293.7,349.2,466.2,587.3,698.5,932.3)))*np.minimum(1,(1-u)/.45)*.3+_ht(n,1500,6000)*np.sin(np.pi*np.minimum(1,u*2.2))**2*.35,.022),t,g)
def tearf(t,g=.24): n,tt=_n(.9); add(sfx,_st(_r(1174.7,tt,.2)+.35*_r(1760,tt,.12),.016),t,g)
def handf(t,g=.24):
    for i,f in enumerate((349.2,440,523.3)): n,tt=_n(1.3); add(sfx,_st((np.sin(2*np.pi*f*tt)+.25*np.sin(6*np.pi*f*tt)*np.exp(-tt/.08))*np.minimum(1,tt/.015)*np.exp(-tt/.4),.012),t+i*.16,g*.7)
def motes(t,d=2.2,g=.26): n,tt=_n(d); u=tt/d; add(sfx,_st(_ht(n,2600,8000)*np.sin(np.pi*u)**1.4*.5,.02),t,g); [add(sfx,_r(698.5*2**((0,2,4,7,9,12,14,16,19,21)[i]/12),_n(.8)[1],.16),t+.1+i*.17,g*.4*(1-.05*i),(-.6,.6)[i%2]) for i in range(10)]
def pgflp(t,g=.3): n,tt=_n(.4); u=tt/.4; add(sfx,_st(_ht(n,1300,7000)*np.sin(np.pi*u**.6)**1.5+np.roll(_ht(n,400,2400)*np.exp(-tt/.012),int(.27*SR))*(tt>.27),.012),t,g)
def framc(t,g=.32): n,tt=_n(.4); add(sfx,_st(_r(262,tt,.04)+_ht(n,500,2600)*np.exp(-tt/.01),.008),t,g*.8); n,tt=_n(.7); add(sfx,_st(_ht(n,1800,8000)*np.exp(-tt/.02)+.4*_r(2217,tt,.06)+.3*_r(3111,tt,.05),.012),t+.6,g)
def bombp(t,k=4,g=.36,s=.45):  # the bomb: a huge heart with a clock in it
    for i in range(k): n,tt=_n(.6); add(sfx,_st(np.tanh(1.8*np.sin(_wh(.6,47+45*np.exp(-tt/.03)))*np.exp(-tt/.14))+.5*np.roll(_r(1396.9,tt,.02),int(.2*SR))*(tt>.2),.014),t+i*s,g*(.8+.07*i))
def erahit(t,m=0,g=.36): n,tt=_n(1.3); f=(174.6,233.1,311.1)[m]; add(sfx,_st(_r(f,tt,.35)+.6*_r(f*2.01,tt,.25)+.4*_r(f*3.02,tt,.16)+_ht(n,400,2600)*np.exp(-tt/.012)+_r(70,tt,.08),.014),t,g,)
def qstn2(t,g=.26):
    for q,f in((0,349.2),(.17,415.3)): n,tt=_n(.7); add(sfx,_st((np.sin(2*np.pi*f*tt)+.35*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.008)*np.exp(-tt/.18),.01),t+q,g)
def cmpopg(t,k=3,g=.26,s=.12):
    for i in range(k): n,tt=_n(.16); f=(466,587,698)[i%3]; add(sfx,np.sin(_wh(.16,f*(1+.8*tt/.16)))*np.exp(-tt/.04),t+i*s,g,(-.3,0,.3)[i%3])
FX.update({f.__name__:f for f in (sandg,prayb,hollw,namem,crwnk,warmhg,stepsd,wellr,dropw,idolh,lastbr,digsd,stonp,wispx,oasr,watrs,frtpp,gobcl,laugr,gatcl,bowdn,hrtbr,throwi,godro,chokg,liftu,swdhm,swdrv,crwfl,fliph,stabg,goldrp,falgd,oathb,shris,shbst,cursv,hrgls,plhop,mapro,etern,wishs,vansh,lockk,axeli,kidcr,cagec,thlnd,arenc,zbolz,hushh,clnkk,herod,swbrk,gaten,stpwt,axedr,nopex,kidlf,hugcl,rebrn,tearf,handf,motes,pgflp,framc,bombp,erahit,qstn2,cmpopg)})
