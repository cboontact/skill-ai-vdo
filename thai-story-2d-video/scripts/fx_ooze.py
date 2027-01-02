# fx_ooze.py: effects of clip 42: a living black suit, webs, a church bell that hurts, dripping from a ceiling, a voice made of two. every name is new
_GB=((1,1),(2.71,.3),(5.2,.1)); _WD=((1,1),(2.2,.5),(3.6,.25))
def _wet(d,lo=180,hi=2200,r=11,seed=1): n,tt,u=_p8(d); return _n8(n,lo,hi)*_S(u,.6)*(.35+.65*np.abs(np.sin(2*np.pi*r*tt+3*np.sin(2*np.pi*r*.31*tt+seed))))+.7*_w8(d,150*(1+.5*np.sin(2*np.pi*r*.5*tt+seed)))*_S(u,.7)*np.abs(np.sin(2*np.pi*r*.7*tt))
def ngtair(t,g=.24): n,tt,u=_p8(2.6); _pu(t,_n8(n,150,900)*_S(u,.7)+.35*_w8(2.6,138.6)*_S(u),g,.036)
def nwsuit(t,g=.36): _ar8(t,(277.2,329.6,415.3,554.4),.09,.7,g,_GB,1.6)
def webthp(t,g=.4): n,tt,u=_p8(.42); _pu(t,_n8(n,900,6200)*np.exp(-tt/.05)+.8*_w8(.42,1500*2**(-3*u))*np.exp(-tt/.07)+.4*_n8(n,300,1400)*_S(u),g)
def swnglo(t,d=1.3,g=.4): n,tt,u=_p8(d); _pu(t,_n8(n,250,2400)*_S(u,1.6)+.4*_w8(d,180*2**(.8*np.sin(np.pi*u)))*_S(u,2),g,.036)
def hshdrp(t,g=.32): n,tt,u=_p8(1.2); _pu(t,_w8(1.2,246.9*2**(-.6*u))*_S(u,.5)+.6*_w8(1.2,261.6*2**(-.6*u))*_S(u,.5),g,.03)
def alvrls(t,g=.6): n,tt,u=_p8(1.5); _pu(t,_wet(1.5,150,2600,9)+.8*np.tanh(2.2*_w8(1.5,69.3*2**(.5*np.sin(np.pi*u))))*_S(u,.5)+.9*_l8(tt,44,1.6,.04,.3),g,.03)
def vnroar(t,g=.62): n,tt,u=_p8(1.7); e=np.minimum(1,u*9)*(1-u)**.8; _pu(t,np.tanh(2.6*(_w8(1.7,82*2**(-.5*u))+.8*_w8(1.7,123*2**(-.45*u))+.7*_n8(n,300,2400)))*e*(.6+.4*np.sin(2*np.pi*31*tt))+.8*_l8(tt,42,2.,.05,.4),g,.03)
def slmcom(t,g=.34): n,tt,u=_p8(1.9); _pu(t,_n8(n,200,2800)*u**1.5*(1-u)**.4+.5*_wet(1.9,200,1500,6,2),g,.036)
def hrtwrm(t,g=.26): _ar8(t,(329.6,415.3,493.9),.16,.7,g,_GB,1.8)
def hrtsnk(t,g=.34): _ar8(t,(415.3,392,329.6,277.2),.17,.7,g,_GB,1.7)
def cmcpnl(t,k=3,g=.3):
    for i in range(int(k)): n,tt=_n(.3); _pu(t+.22*i,_n8(n,700,4200)*np.exp(-tt/.03)+.7*_b8((196,246.9,293.7)[i%3],tt,.07,_WD),g)
def splrtk(t,g=.2):
    for q,f in((0,659.3),(.12,830.6)): n,tt=_n(.4); _pu(t+q,_b8(f,tt,.09,_GB),g)
def bttlrm(t,k=3,g=.42):
    for i in range(int(k)): n,tt=_n(1.2); add(sfx,_g8(_l8(tt,48+4*i,1.8,.05,.25)+.5*_n8(n,120,1500)*np.exp(-tt/.2)),t+.62*i,g*(1-.2*i),(-.6,.6,0)[i%3])
def clthrp(t,g=.44): n,tt,u=_p8(.55); _pu(t,_n8(n,900,5200)*(rng.random(n)>.35)*_S(u,.5)*(.4+.6*np.abs(np.sin(2*np.pi*17*tt))),g)
def almach(t,g=.28): n,tt,u=_p8(2.4); _pu(t,(_w8(2.4,110)+.6*_w8(2.4,164.8+3*np.sin(2*np.pi*3*tt)))*_S(u,.5)*(.6+.4*np.sin(2*np.pi*6*tt))+.2*_n8(n,900,2600)*_S(u),g,.034)
def okding(t,g=.24): n,tt=_n(.9); _pu(t,_b8(987.8,tt,.25,_GB),g)
def wrgbuz(t,g=.36): n,tt,u=_p8(.6); _pu(t,np.tanh(2*(_w8(.6,116.5)+_w8(.6,123.5)))*np.minimum(1,u*20)*np.minimum(1,(1-u)*8),g)
def orbflt(t,g=.34): n,tt,u=_p8(1.8); _pu(t,_w8(1.8,185*2**(.5*u)*(1+.03*np.sin(2*np.pi*6*tt)))*_S(u,.6)+.5*_w8(1.8,277.2*2**(.5*u))*_S(u),g,.036)
def ozecov(t,d=1.8,g=.56): n,tt,u=_p8(d); _pu(t,_wet(d,160,3000,10,3)+.6*_w8(d,92.5*2**(1.1*u))*_S(u,.6),g,.034)
def flexup(t,g=.44): n,tt=_n(1.1); _pu(t,_l8(tt,58,1.8,.03,.22)+.5*sum(np.tanh(1.6*np.sin(2*np.pi*f*tt))*np.exp(-tt/.3)*np.minimum(1,tt/.02) for f in(138.6,207.7,277.2)),g,.03)
def mrfpop(t,k=4,g=.36):
    for i in range(int(k)): n,tt,u=_p8(.36); _pu(t+.72*i,_w8(.36,(260+40*i)*2**(1.5*u))*np.exp(-tt/.1)+.6*_n8(n,400,2600)*np.exp(-tt/.05),g)
def webspr(t,k=6,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.28); add(sfx,_g8(_n8(n,1100,6000)*np.exp(-tt/.06)+.6*_w8(.28,1300*2**(-2.4*u))*np.exp(-tt/.05)),t+.13*i,g,-.2+.14*i)
def rtnfly(t,g=.4): n,tt,u=_p8(2.); _pu(t,_n8(n,200,3200)*_S(u,1.2)+.5*_w8(2.,123.5*2**(1.3*u))*_S(u),g,.036)
def mrnbrd(t,g=.2):
    for i,(q,f) in enumerate(((0,2093),(.16,2489),(.3,2217),(.75,2349),(.9,2637))): n,tt,u=_p8(.13); add(sfx,_g8(_w8(.13,f*(1+.14*np.sin(np.pi*u)))*_S(u)),t+q,g,-.4+.2*i)
def yawnlo(t,g=.32): n,tt,u=_p8(1.5); _pu(t,sum(np.sin(2*np.pi*np.cumsum(165*h*2**(.5*np.sin(np.pi*u**.6)-.5*u))/SR)*np.exp(-((165*h-650)/350)**2) for h in range(1,9))*_S(u,.7),g,.026)
def slpcrp(t,d=1.9,g=.46): n,tt,u=_p8(d); _pu(t,_wet(d,140,1500,5,4)+.3*_w8(d,103.8)*_S(u),g,.034)
def lbblip(t,k=5,g=.17):
    for i in range(int(k)): n,tt=_n(.12); add(sfx,_g8(_b8((830.6,987.8,740,1108.7)[i%4],tt,.035,_GB)),t+.21*i,g,(-.5,.4,.1)[i%3])
def chilup(t,g=.36): n,tt,u=_p8(1.4); _pu(t,sum(_w8(1.4,f*2**(.08*u)) for f in(554.4,587.3,622.3))*_S(u,.6)*(.6+.4*np.sin(2*np.pi*14*tt)),g,.036)
def jarknk(t,k=3,g=.34):
    for i in range(int(k)): n,tt=_n(.5); _pu(t+.3*i,_b8(1480*(1-.05*i),tt,.09,_GB)+.5*_l8(tt,140,.6,.01,.05),g)
def grpwrp(t,k=4,g=.4):
    for i in range(int(k)): n,tt,u=_p8(.45); add(sfx,_g8(_wet(.45,200,2000,13,i)+.6*_l8(tt,90,.8,.01,.07)),t+.24*i,g,(-.6,.6)[i%2])
def flmwsh(t,g=.44): n,tt,u=_p8(1.3); _pu(t,_n8(n,200,3800)*np.minimum(1,u*8)*(1-u)*(.7+.3*np.sin(2*np.pi*11*tt))+.4*_n8(n,1500,6000)*(rng.random(n)>.97)*2*(1-u),g,.034)
def ldring(t,g=.4): n,tt=_n(1.6); _pu(t,sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/q)*a for f,q,a in((740,.7,1),(1108,.5,.6),(1864,.3,.5),(2637,.16,.3))),g,.03)
def vacsep(t,g=.44): n,tt,u=_p8(1.3); _pu(t,_n8(n,400,4200)*u**1.4*np.minimum(1,(1-u)/.05)+.7*_wet(1.3,200,1700,12,6),g,.032)
def lidclk(t,g=.42): n,tt=_n(.4); _pu(t,_l8(tt,150,1.2,.01,.05)+.6*_n8(n,1200,5000)*np.exp(-tt/.012)+.5*_b8(620,tt,.06,_WD),g)
def glsbrk(t,g=.5): n,tt=_n(1.3); _pu(t,_n8(n,1800,8000)*np.exp(-tt/.06)+sum(_r8(_b8(f,tt,.12,_GB),tt,q)*.5 for f,q in((1760,.02),(2349,.07),(1975,.13),(2794,.2),(2217,.3))),g,.034)
def splthp(t,k=2,g=.42):
    for i in range(int(k)): n,tt=_n(.4); _pu(t+.36*i,_l8(tt,82,1.4,.02,.08)+.7*_n8(n,250,2400)*np.exp(-tt/.05),g*(1-.25*i))
def twrwnd(t,g=.3): n,tt,u=_p8(2.6); _pu(t,_n8(n,220,1100)*_S(u,.6)*(.6+.4*np.sin(2*np.pi*.9*tt))+.3*_n8(n,2500,7000)*(rng.random(n)>.985)*3*_S(u),g,.038)
def thndfr(t,g=.42): n,tt=_n(2.4); _pu(t,_n8(n,60,700)*np.exp(-tt/.7)*np.minimum(1,tt/.04)+.7*_l8(tt,40,1.4,.08,.6),g,.036)
def grtbel(t,k=2,g=.62):
    for i in range(int(k)): n,tt=_n(2.8); _pu(t+1.05*i,sum(np.sin(2*np.pi*138.6*q*tt)*np.exp(-tt/(1.1/q**.5))*a for q,a in((.5,.8),(1,1),(1.2,.7),(1.5,.5),(2,.8),(2.67,.4),(3.01,.3)))+.3*_n8(n,900,3000)*np.exp(-tt/.02),g*(1-.2*i),.034)
def shrkoz(t,g=.44): n,tt,u=_p8(1.4); _pu(t,np.tanh(2*(_w8(1.4,900*2**(.5*np.sin(9*u)-u))+.6*_w8(1.4,1270*2**(.4*np.sin(11*u)-u))))*_S(u,.5)*(.6+.4*np.sin(2*np.pi*27*tt))+.5*_wet(1.4,300,2600,14,7),g,.034)
def bdyfal(t,g=.5): n,tt=_n(.9); _pu(t,_l8(tt,62,1.6,.03,.14)+.4*_n8(n,150,1100)*np.exp(-tt/.05)+.5*_r8(_l8(tt,74,.9,.02,.08),tt,.17),g)
def crptnd(t,g=.32): n,tt,u=_p8(1.6); _pu(t,.7*_wet(1.6,160,1100,4,8)+.5*_w8(1.6,277.2)*_S(u,.6)+.4*_w8(1.6,415.3)*_S(u),g,.034)
def drgflr(t,k=3,g=.34):
    for i in range(int(k)): n,tt,u=_p8(.6); _pu(t+.7*i,_n8(n,200,1300)*_S(u,.8),g)
def bndglw(t,g=.36): _ar8(t,(277.2,415.3,493.9,659.3,830.6),.13,1.1,g,_GB,2.6)
def nwsrom(t,k=9,g=.2):
    for i in range(int(k)): n,tt=_n(.1); add(sfx,_g8(_n8(n,1400,5200)*np.exp(-tt/.007)+.5*_b8(520+60*(i%3),tt,.02,_WD)),t+.115*i+.03*(i%4==3),g,-.4+.1*i)
def prsroll(t,g=.4): n,tt,u=_p8(1.); _pu(t,_n8(n,300,2600)*_S(u,.4)*(.5+.5*np.sign(np.sin(2*np.pi*12*tt)))+.5*_l8(tt,70,.8,.02,.3),g)
def hdlnhit(t,g=.48): n,tt=_n(1.); _pu(t,sum(np.tanh(1.7*np.sin(2*np.pi*f*tt))*np.exp(-tt/.28)*np.minimum(1,tt/.01) for f in(164.8,246.9,329.6,415.3))+.8*_l8(tt,60,1.4,.02,.12),g,.03)
def cocnsw(t,g=.34): n,tt,u=_p8(1.1); _pu(t,_n8(n,600,2600)*np.abs(np.sin(2*np.pi*3*tt))**4+.4*_w8(1.1,200+30*np.sin(2*np.pi*2*tt))*_S(u),g)
def redxhit(t,g=.5):
    for q in(0,.17): n,tt=_n(.6); _pu(t+q,_l8(tt,88,1.6,.02,.09)+.7*_n8(n,350,2800)*np.exp(-tt/.035),g)
def boxdrp(t,g=.42): n,tt=_n(.7); _pu(t,_l8(tt,95,1.2,.02,.07)+.6*_n8(n,250,1800)*np.exp(-tt/.05)+.4*_r8(_b8(740,tt,.05,_GB),tt,.12),g)
def crkhrt(t,g=.4): n,tt=_n(.8); _pu(t,_n8(n,900,5000)*np.exp(-tt/.02)+.7*_b8(554.4,tt,.16,_GB)+.6*_r8(_b8(523.3,tt,.18,_GB),tt,.14),g)
def rnstrt(t,g=.24): n,tt,u=_p8(2.6); _pu(t,_n8(n,900,5200)*_S(u,.4),g,.038)
def rgeris(t,g=.46): n,tt,u=_p8(1.6); _pu(t,np.tanh(2.2*(_w8(1.6,103.8*2**(.7*u))+_w8(1.6,110*2**(.7*u))))*u**.8*np.minimum(1,(1-u)/.08)+.3*_n8(n,300,2000)*u,g,.03)
def chrdor(t,g=.42): n,tt,u=_p8(1.6); _pu(t,_w8(1.6,(210+60*np.sin(9*u)+90*u))*_S(u,.6)*(.4+.6*np.abs(np.sin(2*np.pi*19*tt)))*.6+1.*_r8(_l8(tt,56,1.3,.03,.2),tt,1.05)+.2*_n8(n,300,1500)*_S(u),g,.034)
def chroir(t,g=.32): n,tt,u=_p8(3.); _pu(t,sum(np.sin(2*np.pi*f*tt+1.2*np.sin(2*np.pi*5*tt+f)) for f in(277.2,329.6,415.3,554.4))*_S(u,.6),g,.04)
def ceildp(t,k=5,g=.34):
    for i in range(int(k)): n,tt,u=_p8(.3); add(sfx,_g8(_w8(.3,(520+70*(i%3))*2**(1.1*u))*np.exp(-tt/.05)+.3*_n8(n,1200,5000)*np.exp(-tt/.008)),t+.43*i*(1-.06*i),g,(-.4,.3,0)[i%3])
def lefbhd(t,g=.32): _ar8(t,(493.9,415.3,369.9,277.2),.21,.8,g,_GB,2.)
def grndth(t,g=.4): n,tt,u=_p8(1.1); _pu(t,_n8(n,180,1100)*(.4+.6*np.abs(np.sin(2*np.pi*23*tt)))*_S(u,.6)+.6*np.tanh(2*_w8(1.1,92.5))*_S(u,.7),g)
def twomrg(t,d=2.2,g=.56): n,tt,u=_p8(d); _pu(t,_wet(d,150,3200,8,9)*(.4+.6*u)+.7*sum(np.tanh(1.5*_w8(d,f*2**(s*(1-u)))) for f,s in((138.6,.5),(138.6,-.5),(207.7,.4)))*_S(u,.5),g,.036)
def venmhr(t,g=.8): n,tt=_n(2.8); _pu(t,1.3*_l8(tt,37,2.6,.07,.6)+.8*np.tanh(2.4*sum(np.sin(2*np.pi*f*tt) for f in(69.3,103.8,146.8)))*np.exp(-tt/.6)*np.minimum(1,tt/.02)+.6*_n8(n,250,3500)*np.exp(-tt/.18),g,.03)
def twovoc(t,g=.4): n,tt,u=_p8(.95); _pu(t,sum(sum(np.sin(2*np.pi*b*h*tt)*np.exp(-((b*h-520)/300)**2) for h in range(1,12)) for b in(87.3,123.5))*_S(u,.5)*(.7+.3*np.sin(2*np.pi*21*tt)),g,.034)
def facopn(t,g=.46): n,tt,u=_p8(.9); _pu(t,_wet(.9,250,3400,15,2)*(1-.4*u)+.5*_n8(n,900,4000)*np.exp(-tt/.05),g,.03)
def grbslm(t,g=.56): n,tt=_n(1.); _pu(t,_l8(tt,54,2.2,.03,.2)+.7*_n8(n,200,2600)*np.exp(-tt/.05),g)
def mskrvl(t,g=.42): n,tt,u=_p8(1.5); _pu(t,_n8(n,700,5000)*_S(u,2)+sum(_w8(1.5,f) for f in(369.9,440,523.3))*u**.7*np.minimum(1,(1-u)/.2)*.6,g,.034)
def kyslck(t,g=.34):
    for q in(0,.13,.3): n,tt=_n(.2); _pu(t+q,_b8(2093*(1-.2*q),tt,.03,_GB)+.7*_n8(n,1500,6000)*np.exp(-tt/.008),g*(1.2 if q==.3 else .8))
def dorcrk(t,g=.32): n,tt,u=_p8(1.3); _pu(t,_w8(1.3,330+120*np.sin(5*u)+60*u)*(.3+.7*np.abs(np.sin(2*np.pi*(14+10*u)*tt)))*_S(u,.5),g)
def drkgrn(t,g=.54): n,tt,u=_p8(1.6); _pu(t,np.tanh(2*(_w8(1.6,73.4)+.8*_w8(1.6,77.8)))*_S(u,.5)*(.6+.4*np.sin(2*np.pi*16*tt))+.6*_l8(tt,46,1.8,.03,.3)+.3*_n8(n,900,3600)*np.exp(-tt/.09),g,.034)
def snstng(t,k=3,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.3); _pu(t+.17*i,(_w8(.3,1244.5)+.7*_w8(.3,1318.5))*np.exp(-tt/.08)*(.6+.4*np.sin(2*np.pi*40*tt)),g)
def snsded(t,g=.4): n,tt,u=_p8(.9); _pu(t,_w8(.9,1244.5*2**(-3*u))*np.exp(-tt/.3)+.5*_l8(tt,70,1.,.02,.12),g)
def pnchtr(t,k=3,g=.52):
    for i in range(int(k)): n,tt=_n(.4); add(sfx,_g8(_l8(tt,78-6*i,1.8,.02,.08)+.7*_n8(n,350,3000)*np.exp(-tt/.03)),t+.39*i,g,(-.4,.3,0)[i%3])
def ldgtwp(t,k=4,g=.34):
    for i in range(int(k)): n,tt,u=_p8(.34); add(sfx,_g8(_n8(n,800,5600)*np.exp(-tt/.07)+.7*_w8(.34,1100*2**(-2*u))*np.exp(-tt/.08)),t+.36*i,g,.5-.35*i)
def drnbat(t,k=5,g=.24):
    for i in range(int(k)): n,tt=_n(.3); _pu(t+.38*i,np.sign(_b8(554.4*2**(-i*3/12),tt,.07,((1,1),)))*.4*np.exp(-tt/.08)+_b8(554.4*2**(-i*3/12),tt,.1,_GB),g)
def colaps(t,g=.6): n,tt=_n(1.8); _pu(t,_l8(tt,46,2.,.05,.35)+.6*_wet(1.8,150,1800,9,5)*np.exp(-tt/.4)+.4*_n8(n,150,1400)*np.exp(-tt/.12),g,.032)
def clbars(t,g=.44): n,tt=_n(1.4); _pu(t,sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/q) for f,q in((311,.4),(523,.3),(871,.2),(1310,.12)))+.7*_n8(n,700,4000)*np.exp(-tt/.02),g,.032)
def redcrl(t,d=1.7,g=.48): n,tt,u=_p8(d); _pu(t,_wet(d,250,3400,16,4)+.5*np.tanh(2*_w8(d,146.8*2**(.9*u)))*_S(u,.6),g,.034)
def crnscr(t,g=.68): n,tt,u=_p8(1.8); e=np.minimum(1,u*12)*(1-u)**.7; _pu(t,np.tanh(2.6*(_w8(1.8,440*2**(.4*np.sin(7*u)-.8*u))+.8*_w8(1.8,466*2**(.4*np.sin(7*u)-.8*u))+.6*_n8(n,500,3200)))*e*(.55+.45*np.sin(2*np.pi*37*tt))+.9*_l8(tt,41,2.2,.05,.45),g,.03)
def tmupch(t,g=.52): n,tt=_n(1.5); _pu(t,_l8(tt,60,1.6,.02,.16)+.6*sum(_r8(np.tanh(1.5*np.sin(2*np.pi*f*tt))*np.exp(-tt/.4)*np.minimum(1,tt/.02),tt,q) for f,q in((164.8,0),(246.9,.1),(329.6,.2),(493.9,.3))),g,.032)
def rlecod(t,g=.4): n,tt=_n(1.8); _pu(t,sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/.6)*np.minimum(1,tt/.02) for f in(138.6,207.7,277.2,415.3))+.5*_l8(tt,69.3,1.,.02,.2),g,.034)
def shltar(t,g=.38): n,tt,u=_p8(1.6); _pu(t,_n8(n,250,1700)*_S(u,1.5)+.7*sum(_w8(1.6,f) for f in(329.6,415.3,493.9))*_S(u,.8),g,.036)
def hndshk(t,g=.42): n,tt=_n(.9); _pu(t,_l8(tt,110,1.,.01,.06)+.6*_n8(n,300,2200)*np.exp(-tt/.02)+.6*_r8(_b8(329.6,tt,.3,_GB)+_b8(493.9,tt,.3,_GB),tt,.1),g,.03)
def brdgwv(t,g=.28): n,tt,u=_p8(2.8); _pu(t,_n8(n,180,1500)*_S(u,.8)*(.6+.4*np.sin(2*np.pi*.7*tt))+.3*_w8(2.8,164.8)*_S(u)+.25*_r8(_w8(2.8,123.5)*_S(u,2),tt,.3),g,.038)
def sadgrl(t,g=.36): n,tt,u=_p8(1.6); _pu(t,np.tanh(1.5*(_w8(1.6,103.8*2**(-.3*u))+.6*_w8(1.6,155.6*2**(-.3*u))))*_S(u,.6)*(.75+.25*np.sin(2*np.pi*8*tt)),g,.034)
def onefrd(t,g=.32): _ar8(t,(329.6,415.3,493.9,622.3),.15,1.,g,_GB,2.2)
def lstlov(t,g=.36): _ar8(t,(659.3,554.4,493.9,415.3,329.6,277.2),.3,1.3,g,_GB,3.4)
def fnldrp(t,g=.34): n,tt,u=_p8(1.4); _pu(t,_w8(1.4,415.3*2**(.9*np.minimum(1,u*5)))*np.exp(-tt/.09)+.4*_r8(_w8(1.4,554.4)*np.exp(-tt/.2),tt,.16),g,.036)
FX.update({k:v for k,v in globals().items() if k in """ngtair nwsuit webthp swnglo hshdrp alvrls vnroar slmcom hrtwrm hrtsnk cmcpnl splrtk bttlrm clthrp almach okding wrgbuz orbflt ozecov flexup mrfpop webspr rtnfly mrnbrd yawnlo slpcrp lbblip chilup jarknk grpwrp flmwsh ldring vacsep lidclk glsbrk splthp twrwnd thndfr grtbel shrkoz bdyfal crptnd drgflr bndglw nwsrom prsroll hdlnhit cocnsw redxhit boxdrp crkhrt rnstrt rgeris chrdor chroir ceildp lefbhd grndth twomrg venmhr twovoc facopn grbslm mskrvl kyslck dorcrk drkgrn snstng snsded pnchtr ldgtwp drnbat colaps clbars redcrl crnscr tmupch rlecod shltar hndshk brdgwv sadgrl onefrd lstlov fnldrp""".split()})
