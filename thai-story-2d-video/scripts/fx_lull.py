# fx_lull.py: effects of clip 37: bedrooms, dreams, a hoofbeat, chains, the thing that never sleeps, a sunrise. every name is new
def _n8(n,a,b): return filt(rng.normal(size=n),[a,b],'band')
def _g8(x): return x/(np.abs(x).max()+1e-9)
def _b8(f,tt,q,par=((1,1),(2.4,.35),(5.1,.12))): return sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/(q/r**.6)) for r,a in par)
def _r8(x,tt,q): return np.roll(x,int(q*SR))*(tt>=q)
def _p8(d): n,tt=_n(d); return n,tt,tt/d
def _l8(tt,f,k,q,r): return np.sin(2*np.pi*(f*tt+k*(1-np.exp(-tt/q))))*np.exp(-tt/r)
def _w8(d,f): return np.sin(_wh(d,f*np.ones(int(d*SR))))
def _pu(t,x,g,w=.02): add(sfx,_st(_g8(x),w),t,g)
def _ar8(t,F,gap,q,g,par=((1,1),(2.8,.2)),w=1.1):
    for i,f in enumerate(F): n,tt=_n(w); _pu(t+i*gap,_b8(f,tt,q,par),g,.016)
def _S(u,p=1.): return np.sin(np.pi*np.clip(u,0,1))**p
def lidcls(t,g=.34): n,tt,u=_p8(1.5); _pu(t,_w8(1.5,415*2**(-1.3*u))*(1-u)**1.2+.5*_n8(n,300,1500)*_S(u)**2+.4*_r8(_l8(tt,58,.8,.03,.2),tt,.9),g)
def slpsig(t,k=2,g=.24):
    for i in range(int(k)): n,tt,u=_p8(1.1); _pu(t+1.25*i,_n8(n,350,1900)*_S(u,1.6)*(1-.4*u),g,.024)
def smnthr(t,g=.5): n,tt,u=_p8(2.2); _pu(t,(_w8(2.2,65.4)+.8*_w8(2.2,69.3)+.4*_w8(2.2,98))*u**.7*np.minimum(1,(1-u)/.2)+.3*_n8(n,200,900)*u,g,.03)
def eyopnd(t,g=.36): n,tt,u=_p8(1.2); _pu(t,_w8(1.2,277*2**(1.1*np.minimum(1,u*3)))*np.exp(-tt/.4)+.4*_n8(n,900,3000)*np.exp(-((u-.12)/.07)**2),g)
def whsprq(t,k=5,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.42); add(sfx,_g8(_n8(n,900+250*i,3600)*_S(u,.8)*(.5+.5*np.sin(2*np.pi*(9+i)*tt))),t+.17*i,g,-.7+.35*i)
def ttlnmr(t,g=.6): n,tt=_n(2.6); _pu(t,1.2*_l8(tt,38,2.2,.05,.6)+.6*sum(np.tanh(1.5*np.sin(2*np.pi*f*tt))*np.exp(-tt/.6) for f in(92.5,138.6,196))+.4*_n8(n,300,3000)*np.exp(-tt/.12),g,.03)
def lngchm(t,g=.3): _ar8(t,(1174.7,932.3,1396.9,740),.15,.5,g,w=1.5)
def fshswm(t,g=.28): n,tt,u=_p8(1.5); _pu(t,_n8(n,250,1300)*_S(u)*(.55+.45*np.sin(2*np.pi*3.6*tt))+.4*_w8(1.5,240+70*np.sin(2*np.pi*3.6*tt))*_S(u),g,.034)
def splitw(t,g=.52): n,tt=_n(1.7); _pu(t,_n8(n,700,6000)*np.exp(-tt/.07)+1.*_l8(tt,55,1.8,.03,.26)+.5*_r8(_b8(330,tt,.3,((1,1),(1.41,.8))),tt,.05),g,.028)
def spolbl(t,g=.26): _ar8(t,(698.5,698.5,1046.5),.12,.13,g)
def chalks(t,g=.32): n,tt,u=_p8(.95); _pu(t,_n8(n,1200,5200)*(rng.random(n)**2)*_S(u*2%1,.5)+.3*_n8(n,300,900)*_S(u),g)
def grnglm(t,g=.3): _ar8(t,(987.8,1244.5,1568,1864.7),.06,.35,g)
def ragflp(t,k=4,g=.36):
    for i in range(int(k)): n,tt=_n(.42); add(sfx,_g8(_n8(n,180,1500)*np.exp(-((tt-.1)/.05)**2)+.4*_l8(tt,80,.5,.02,.06)),t+.21*i,g*(1-.12*i),(-.5,.5)[i%2])
def hrsney(t,g=.44): n,tt,u=_p8(1.5); f=760*2**(.5*np.minimum(1,u*5)-1.2*u); _pu(t,np.tanh(2.2*np.sin(_wh(1.5,f*(1+.09*np.sin(2*np.pi*13*tt)))))*_S(u,.6)*(1-u*.5)+.35*_n8(n,900,3600)*_S(u),g,.022)
def hofbts(t,k=9,g=.4):
    for i in range(int(k)): n,tt=_n(.22); add(sfx,_g8(_l8(tt,84,1.,.012,.045)+.45*_b8(410,tt,.03)+.3*_n8(n,500,2400)*np.exp(-tt/.012)),t+(i//3)*.42+(i%3)*.11,g*(.7+.15*(i%3)),(-.3,.1,.35)[i%3])
def bublss(t,k=5,g=.26):
    for i in range(int(k)): n,tt=_n(.3); add(sfx,_g8(np.sin(_wh(.3,(330+90*i)*(1+1.4*np.minimum(1,tt/.08))))*np.exp(-tt/.05)),t+i*.19,g,-.6+.3*i)
def bedflt(t,g=.3): n,tt,u=_p8(1.9); _pu(t,(_w8(1.9,330+24*np.sin(2*np.pi*1.1*tt))+.6*_w8(1.9,415+30*np.sin(2*np.pi*.9*tt)))*_S(u)+.3*_n8(n,500,1700)*_S(u),g,.036)
def dropin(t,g=.48): n,tt,u=_p8(2.); _pu(t,_w8(2.,880*2**(-3.1*u**.8))*(1-u)**.7+.5*_w8(2.,660*2**(-3*u**.8))*(1-u)**.7+.45*_n8(n,300,2400)*_S(u),g,.034)
def strend(t,k=9,g=.3):
    for i in range(int(k)): n,tt=_n(.5); f=261.6*2**(((0,2,4,6,8,10)[i%6])/12); add(sfx,_st(_g8(_b8(f,tt,.13)+.5*_b8(2*f,tt,.1)*(i%6)/6+.6*_l8(tt,110,.4,.01,.02)),.012),t+i*.17,g,-.5+.12*i)
def drcrkl(t,g=.36): n,tt,u=_p8(1.3); f=190+120*u+60*np.sin(2*np.pi*3*tt); _pu(t,np.sin(_wh(1.3,f))*(np.sin(2*np.pi*(26+20*u)*tt)>.1)*_S(u,.7)+.5*_r8(_n8(n,300,1800)*np.exp(-tt/.03),tt,1.),g)
def skyopn(t,g=.42): n,tt,u=_p8(2.); _pu(t,sum(_w8(2.,f)*np.minimum(1,u*(5-i)) for i,f in enumerate((277.2,415.3,554.4,622.3)))*(1-u)**.8+.35*_n8(n,800,3800)*_S(u)**2,g,.034)
def stmgrl(t,g=.42): n,tt,u=_p8(1.4); _pu(t,np.tanh(3*np.sin(_wh(1.4,62+26*np.sin(2*np.pi*2.6*tt)+14*np.sin(2*np.pi*9*tt))))*_S(u,.6)+.3*_n8(n,120,600)*_S(u),g)
def drmsip(t,d=2.,g=.4): n,tt,u=_p8(d); _pu(t,sum(np.sin(_wh(d,f*(1+.5*u)*(1+.03*np.sin(2*np.pi*(5+i)*tt)))) for i,f in enumerate((370,466,622)))*_S(u,.7)+.6*_n8(n,700,3600)*u**2*np.minimum(1,(1-u)/.05),g,.034)
def gntris(t,g=.54): n,tt,u=_p8(1.9); _pu(t,np.tanh(2*_w8(1.9,46*2**(.8*u)))*u**.5*np.minimum(1,(1-u)/.1)+.5*_w8(1.9,92.5*2**(.8*u))*u+.3*_n8(n,200,1600)*u,g,.03)
def nghtrn(t,d=2.2,g=.2): n,tt,u=_p8(d); _pu(t,_n8(n,900,3600)*(.7+.3*np.sin(2*np.pi*.8*tt))*_S(u,.4),g,.036)
def dorknk(t,k=3,g=.46):
    for i in range(int(k)): n,tt=_n(.3); add(sfx,_g8(_l8(tt,150,.7,.01,.05)+.6*_b8(290,tt,.05)+.4*_n8(n,400,2200)*np.exp(-tt/.012)),t+.24*i,g,.15)
def clktos(t,k=5,g=.24):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,_g8(_b8((1150,870)[i%2],tt,.022)+.5*_n8(n,1200,4200)*np.exp(-tt/.004)),t+i*.36,g,(-.3,.3)[i%2])
def drmrep(t,k=4,g=.36):
    for i in range(int(k)): n,tt,u=_p8(.8); add(sfx,_st(_g8((_w8(.8,185*2**(-.3*u))+_w8(.8,196*2**(-.3*u))+.6*_w8(.8,277*2**(-.3*u)))*np.exp(-tt/.28)),.02),t+i*.38,g*(1-.17*i),(-.5,.5)[i%2])
def sprtup(t,g=.42): n,tt,u=_p8(1.9); _pu(t,(_w8(1.9,262*2**(1.2*u))+.6*_w8(1.9,393*2**(1.2*u)))*_S(u)*(.7+.3*np.sin(2*np.pi*6.5*tt))+.45*_n8(n,1000,4500)*_S(u)**2,g,.036)
def prtstp(t,g=.44): n,tt,u=_p8(1.4); _pu(t,_n8(n,350,3600)*np.exp(-((u-.45)/.17)**2)+.6*_w8(1.4,300*2**(np.sin(np.pi*u)))*_S(u)**1.5*(.6+.4*np.sin(2*np.pi*15*tt)),g,.036)
def chnrat(t,k=9,g=.36):
    for i in range(int(k)): n,tt=_n(.3); add(sfx,_g8(_b8(1500+420*rng.random(),tt,.05,((1,1),(1.47,.7),(2.3,.4)))+.4*_n8(n,1500,5500)*np.exp(-tt/.008)),t+i*.085+.04*rng.random(),g*(1-.06*i),-.6+.15*i)
def gltstb(t,g=.44): n,tt=_n(1.9); _pu(t,sum(np.tanh(1.3*np.sin(2*np.pi*f*tt))*np.minimum(1,tt/.05)*np.exp(-tt/.5) for f in(146.8,155.6,220))+.6*_l8(tt,50,1.2,.04,.3),g,.024)
def crtnsw(t,g=.38): n,tt,u=_p8(1.); _pu(t,_n8(n,500,3600)*_S(u,.8)*(.6+.4*np.sin(2*np.pi*27*tt))+.5*_r8(_l8(tt,90,.6,.02,.07),tt,.75),g)
def xstmpd(t,g=.5):
    for q in(0,.16): n,tt=_n(.4); _pu(t+q,_l8(tt,88,1.2,.015,.08)+.6*_n8(n,400,2600)*np.exp(-tt/.02),g)
def hrtspl(t,g=.42): n,tt=_n(1.6); _pu(t,_l8(tt,60,1.,.03,.12)+_r8(_l8(tt,55,.9,.03,.12),tt,.24)+.7*_r8(_n8(n,900,4500)*np.exp(-tt/.02)+_b8(620,tt,.12,((1,1),(1.6,.7))),tt,.5),g,.022)
def smokcl(t,d=1.9,g=.3): n,tt,u=_p8(d); _pu(t,_n8(n,200,1200)*_S(u)*(.6+.4*np.sin(2*np.pi*1.7*tt))+.5*_w8(d,155.6+8*np.sin(2*np.pi*2*tt))*_S(u),g,.036)
def galpnm(t,k=12,g=.44):
    for i in range(int(k)): n,tt=_n(.26); add(sfx,_g8(_l8(tt,76,1.3,.012,.06)+.5*_n8(n,300,1900)*np.exp(-tt/.016)),t+(i//3)*.36+(i%3)*.095,g*(.45+.05*i),-.6+.1*i)
def blkway(t,g=.6): n,tt=_n(2.1); _pu(t,1.2*_l8(tt,44,2.6,.04,.4)+_n8(n,250,3200)*np.exp(-tt/.1)+.5*sum(np.tanh(2*np.sin(2*np.pi*f*tt))*np.exp(-tt/.35) for f in(110,155.6)),g,.028)
def scrlrd(t,g=.34): n,tt,u=_p8(.9); _pu(t,_n8(n,900,4200)*_S(u,.6)*(.5+.5*np.sin(2*np.pi*(14+22*u)*tt))+.6*_r8(_b8(520,tt,.05)+_l8(tt,110,.5,.01,.04),tt,.72),g)
def slmdor(t,g=.62): n,tt=_n(1.9); _pu(t,1.2*_l8(tt,58,1.9,.03,.2)+.8*_n8(n,200,2000)*np.exp(-tt/.05)+.5*_r8(_b8(690,tt,.1,((1,1),(1.52,.8))),tt,.18)+.4*_r8(_b8(560,tt,.1,((1,1),(1.52,.8))),tt,.3),g,.024)
def gspwak(t,g=.42): n,tt,u=_p8(1.); _pu(t,_n8(n,600,3400)*np.minimum(1,u*5)*np.exp(-((u-.25)/.15)**2)+.6*_r8(_l8(tt,95,.9,.02,.08),tt,.42),g)
def hmrclk(t,g=.42):
    for q in(0,.15): n,tt=_n(.25); _pu(t+q,_n8(n,1100,5200)*np.exp(-tt/.007)+.8*_b8(1240+300*(q>0),tt,.035)+.4*_l8(tt,180,.4,.01,.02),g,.01)
def aimtns(t,g=.32): n,tt,u=_p8(1.6); _pu(t,(_w8(1.6,466)+_w8(1.6,494))*u*np.minimum(1,(1-u)/.04)*(np.sin(2*np.pi*(4+6*u)*tt)>-.3),g)
def ancbel(t,g=.44): n,tt=_n(2.6); _pu(t,_b8(261.6,tt,.9,((1,1),(2.01,.6),(3.02,.3),(4.2,.2)))+.5*_b8(392,tt,.8)+.4*_l8(tt,62,1,.04,.3),g,.026)
def pwrsnd(t,g=.46): n,tt,u=_p8(1.4); _pu(t,_n8(n,500,5000)*np.exp(-((u-.4)/.18)**2)+.8*(_w8(1.4,392*2**(.9*u))+_w8(1.4,587*2**(.9*u)))*_S(u),g,.034)
def frzhyp(t,g=.48): n,tt=_n(1.9); _pu(t,(np.sin(_wh(1.9,520+260*np.exp(-tt/.3)*np.sin(2*np.pi*8*tt))))*np.exp(-tt/.5)+.8*_l8(tt,66,1.8,.03,.2)+.5*_r8(_b8(1975,tt,.3),tt,.2),g,.026)
def pagslp(t,g=.3): n,tt,u=_p8(.9); _pu(t,_n8(n,700,4200)*(_S(u*2.2)**2+.7*_S((u-.5)*2.4)**2),g)
def hdnodz(t,g=.4): n,tt=_n(1.6); _pu(t,_r8(_l8(tt,82,1.1,.02,.09)+.4*_n8(n,250,1500)*np.exp(-tt/.03),tt,.3)+.5*np.sin(_wh(1.6,392*2**(-.8*tt)))*np.exp(-tt/.4)*np.minimum(1,tt/.05),g)
def bndsnp(t,k=4,g=.46):
    for i in range(int(k)): n,tt=_n(.5); add(sfx,_g8(_b8(860+130*i,tt,.09,((1,1),(1.5,.8),(2.6,.4)))+.7*_l8(tt,100,.9,.012,.05)+.4*_n8(n,1000,4000)*np.exp(-tt/.01)),t+i*.13,g,(-.5,.5)[i%2])
def spfizl(t,k=2,g=.34):
    for i in range(int(k)): n,tt,u=_p8(.7); _pu(t+i*.45,_w8(.7,620*2**(-2.2*u))*(1-u)**1.5+.7*_n8(n,1200,4800)*(1-u)**3*(rng.random(n)>.4),g*(1-.2*i))
def scrtid(t,g=.36): _ar8(t,(659.3,830.6,1108.7),.09,.3,g,((1,1),(2,.3)))
def shvrng(t,d=1.4,g=.34): n,tt,u=_p8(d); _pu(t,(_w8(d,349)+_w8(d,370))*(.5+.5*np.sign(np.sin(2*np.pi*17*tt)))*_S(u,.6)+.25*_n8(n,1200,4200)*_S(u)*(.5+.5*np.sin(2*np.pi*17*tt)),g)
def glgror(t,g=.64): n,tt,u=_p8(2.); w=_wh(2.,(98-36*u)*(1+.07*np.sin(2*np.pi*23*tt))); _pu(t,np.tanh(3*np.sin(w)+1.4*np.sin(1.5*w))*_S(u,.45)+.6*_n8(n,200,1800)*_S(u,.6)+.7*_l8(tt,42,1.8,.05,.4),g,.03)
def eyblnk(t,k=5,g=.26):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,_g8(np.sin(_wh(.2,(420+110*i)*(1+.8*np.minimum(1,tt/.05))))*np.exp(-tt/.04)+.3*_n8(n,900,3000)*np.exp(-tt/.01)),t+i*.12,g,-.5+.25*i)
def nodrmp(t,g=.4): n,tt=_n(.8); _pu(t,_n8(n,700,4200)*np.exp(-tt/.015)+np.sin(_wh(.8,700*np.exp(-tt/.12)+110))*np.exp(-tt/.13),g)
def uslesm(t,k=3,g=.32):
    for i in range(int(k)): n,tt,u=_p8(.5); _pu(t+i*.3,_w8(.5,560*2**(-1.1*u))*(1-u)+.8*_r8(_l8(tt,130,.5,.01,.03),tt,.2),g*(1-.12*i))
def chnfre(t,k=8,g=.46):
    n,tt=_n(1.); _pu(t,1.1*_l8(tt,72,1.4,.02,.13)+_n8(n,700,4500)*np.exp(-tt/.03),g)
    for i in range(int(k)): n,tt=_n(.28); add(sfx,_g8(_b8(1300+500*rng.random(),tt,.05,((1,1),(1.61,.6)))),t+.16+.08*i,g*(.55-.05*i),-.7+.2*i)
def illupf(t,g=.46): n,tt=_n(1.9); _pu(t,_n8(n,600,5000)*np.exp(-((tt-.08)/.06)**2)+.7*sum(_r8(_b8(f,tt,.3),tt,.12+i*.06) for i,f in enumerate((1318.5,1108.7,880,740,554.4))),g,.034)
def lghsft(t,k=3,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.2); _pu(t+.2*i,np.tanh(2*_w8(.2,(247-14*i)*(1-.2*u)))*_S(u),g*(1-.12*i))
def trcehd(t,g=.42): n,tt=_n(2.2); _pu(t,.6*_n8(n,250,1800)*np.exp(-tt/.03)+sum(np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.1)*np.exp(-tt/.7) for f in(207.7,311.1,415.3,466.2))*.5,g,.026)
def grywsh(t,d=2.1,g=.36): n,tt,u=_p8(d); _pu(t,(_w8(d,494*2**(-.9*u))+_w8(d,622*2**(-1.*u)))*(1-u)+.5*_n8(n,400,2200)*(1-u)**2*np.minimum(1,u*8),g,.034)
def ebblif(t,k=3,g=.4):
    for i in range(int(k)): n,tt=_n(.7); _pu(t+i*(.55+.16*i),_l8(tt,54,.9,.03,.1)+.7*_r8(_l8(tt,49,.8,.03,.1),tt,.17),g*(1-.22*i))
def hpytwn(t,g=.28): _ar8(t,(1046.5,1318.5,1568,1318.5,2093),.1,.14,g,((1,1),(2,.25)))
def uneasy(t,g=.36): n,tt,u=_p8(1.6); _pu(t,sum(_w8(1.6,f*(1+.012*np.sin(2*np.pi*(3+i)*tt))) for i,f in enumerate((233,247,330)))*_S(u,.8),g,.026)
def mndcrk(t,k=7,g=.38):
    for i in range(int(k)): n,tt=_n(.35); add(sfx,_g8(_n8(n,900,4600)*np.exp(-tt/.012)+.6*np.sin(_wh(.35,(500+140*i)*(1+.4*np.sin(2*np.pi*21*tt))))*np.exp(-tt/.09)),t+i*.15,g,(-.6,.6,0)[i%3])
def smldor(t,g=.38): n,tt=_n(1.8); _pu(t,.7*_n8(n,300,2000)*np.exp(-tt/.02)+sum(_r8(_b8(f,tt,.35),tt,.12*i) for i,f in enumerate((622.3,740,932.3))),g,.022)
def sonhum(t,g=.32): n,tt,u=_p8(1.6); _pu(t,(_w8(1.6,220*(1+.006*np.sin(2*np.pi*5*tt)))+.6*_w8(1.6,261.6)+.4*_w8(1.6,330))*_S(u,.8),g,.024)
def mrphin(t,g=.5): n,tt,u=_p8(1.5); _pu(t,np.tanh(2*np.sin(_wh(1.5,140*2**(1.4*np.sin(5*np.pi*u)*u))))*_S(u,.7)+.6*_n8(n,400,3200)*u**2*np.minimum(1,(1-u)/.05),g,.03)
def spdleg(t,k=10,g=.28):
    for i in range(int(k)): n,tt=_n(.1); add(sfx,_g8(_n8(n,1200,4600)*np.exp(-tt/.005)+.6*_l8(tt,210,.4,.006,.015)),t+i*.07+.02*rng.random(),g,-.7+.15*i)
def warmhd(t,g=.36): _ar8(t,(415.3,554.4,622.3),.14,.5,g,((1,1),(2,.3)),1.4)
def fearsh(t,g=.44): n,tt,u=_p8(1.3); _pu(t,_w8(1.3,180*2**(2.6*u))*(1-u)**.6*(.7+.3*np.sin(2*np.pi*20*tt))+.6*_r8(_b8(1661,tt,.2),tt,.9)+.3*_n8(n,600,3000)*(1-u)**2,g,.028)
def drkgrw(t,d=2.4,g=.44): n,tt,u=_p8(d); _pu(t,(_w8(d,58)+.8*_w8(d,61.7)+.4*_w8(d,116))*u*np.minimum(1,(1-u)/.08)+.35*_n8(n,150,800)*u,g,.034)
def turnto(t,g=.34): n,tt,u=_p8(.9); _pu(t,_n8(n,350,2400)*np.exp(-((u-.4)/.17)**2)+.4*_w8(.9,294*2**(.5*u))*_S(u),g,.032)
def facefr(t,g=.42): n,tt=_n(2.1); _pu(t,sum(_r8(np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.04)*np.exp(-tt/.6),tt,.1*i) for i,f in enumerate((277.2,415.3,554.4,698.5)))+.4*_l8(tt,69,1.,.03,.2),g,.026)
def sunris(t,g=.48): n,tt=_n(2.8); _pu(t,sum(_r8(np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.12)*np.exp(-tt/.9),tt,.07*i) for i,f in enumerate((220,277.2,329.6,415.3,554.4,659.3)))+.25*_n8(n,1500,5000)*np.exp(-((tt-.2)/.15)**2),g,.034)
def brdmrn(t,k=4,g=.2):
    for i in range(int(k)): n,tt=_n(.22); add(sfx,_g8(np.sin(_wh(.22,(2300+260*(i%3))*(1+.18*np.sin(2*np.pi*(17+i)*tt))))*_S(tt/.22)),t+.2*i+.1*(i>1),g,(.6,.3,-.4,.5)[i%4])
FX.update({k:globals()[k] for k in """lidcls slpsig smnthr eyopnd whsprq ttlnmr lngchm fshswm splitw spolbl chalks grnglm ragflp hrsney hofbts bublss bedflt dropin strend drcrkl skyopn stmgrl drmsip gntris nghtrn dorknk clktos drmrep sprtup prtstp chnrat gltstb crtnsw xstmpd hrtspl smokcl galpnm blkway scrlrd slmdor gspwak hmrclk aimtns ancbel pwrsnd frzhyp pagslp hdnodz bndsnp spfizl scrtid shvrng glgror eyblnk nodrmp uslesm chnfre illupf lghsft trcehd grywsh ebblif hpytwn uneasy mndcrk smldor sonhum mrphin spdleg warmhd fearsh drkgrw turnto facefr sunris brdmrn""".split()})
