# fx_pyre.py: effects of clip 40: a star drunk dry, psychic bells, a storm of light, fire birds, a mirror world, a wall in the mind, the moon, a cocoon under the sea. every name is new
_BL=((1,1),(2.76,.5),(5.4,.25)); _GT=((1,1),(2,.5),(3,.3),(4,.12)); _IC=((1,1),(3.1,.3))
def _cry(d,f,u,tt): return np.tanh(1.8*np.sin(_wh(d,f*(1+.55*np.sin(np.pi*np.minimum(1,u*1.4))**.7-.25*u)*(1+.018*np.sin(2*np.pi*13*tt)))))
def sunhum(t,g=.24): n,tt,u=_p8(2.6); _pu(t,(sum(_w8(2.6,f) for f in(82.4,123.5,164.8))*(.8+.2*np.sin(2*np.pi*3*tt))+.35*_n8(n,200,1400))*_S(u,.6),g,.034)
def strdrn(t,d=1.4,g=.44): n,tt,u=_p8(d); _pu(t,_n8(n,500,4200)*u**.7*np.minimum(1,(1-u)/.08)*(.6+.4*np.sin(2*np.pi*(6+14*u)*tt))+.8*_w8(d,330*2**(-2.2*u))*_S(u,.5),g,.03)
def strout(t,g=.46): n,tt=_n(1.8); _pu(t,1.1*_l8(tt,50,1.8,.04,.25)+.5*_n8(n,1500,6000)*np.exp(-tt/.05)+.3*_r8(_n8(n,300,1500)*np.exp(-tt/.3),tt,.08),g,.03)
def drkwng(t,k=3,g=.36):
    for i in range(int(k)): n,tt,u=_p8(.55); _pu(t+.42*i,_n8(n,140,1100)*_S(u,1.6)+.5*_w8(.55,70*2**(.5*np.sin(np.pi*u)))*_S(u),g*(1-.15*i),.028)
def hungrw(t,g=.34): n,tt,u=_p8(1.1); _pu(t,np.tanh(2.2*_w8(1.1,74*2**(.5*np.sin(5*u))))*_S(u,.6)*(.6+.4*np.sin(2*np.pi*17*tt))+.3*_n8(n,150,700)*_S(u),g,.02)
def hrocha(t,g=.34): _ar8(t,(329.6,415.3,493.9,659.3),.08,.5,g,_GT,1.6)
def kndhrt(t,k=4,g=.22):
    for i in range(int(k)): n,tt,u=_p8(.22); add(sfx,_g8(_w8(.22,(523,659,587,784)[i%4]*2**(.35*u))*np.exp(-tt/.06)),t+.13*i,g,-.5+.33*i)
def psybel(t,g=.3): n,tt=_n(2.4); _pu(t,sum(_b8(f,tt,.6,_BL) for f in(493.9,622.3))*(1+.3*np.sin(2*np.pi*4*tt)),g,.03)
def xteamp(t,k=6,g=.3):
    for i in range(int(k)): n,tt=_n(.5); _pu(t+.075*i,_l8(tt,92+8*(i%3),.9,.015,.06)+.35*_b8((329.6,415.3,493.9)[i%3],tt,.1,_GT),g*(.75+.07*i))
def phnscr(t,g=.42): n,tt,u=_p8(1.5); _pu(t,_cry(1.5,740,u,tt)*_S(u,.5)*.7+.25*_n8(n,1500,6000)*_S(u)+.35*_r8(_cry(1.5,740,u,tt)*_S(u,.7),tt,.21),g,.03)
def cmcflp(t,k=3,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.24); add(sfx,_g8(_n8(n,900,5200)*_S(u,.8)*(.5+.5*u)),t+.17*i,g,(.4,-.4)[i%2])
def spoalr(t,g=.24): 
    for q,f in((0,622.3),(.16,622.3),(.32,466.2)): n,tt=_n(.4); _pu(t+q,_b8(f,tt,.07,_GT),g)
def kidbal(t,k=4,g=.3):
    for i in range(int(k)): n,tt=_n(.25); add(sfx,_g8(np.sin(2*np.pi*(190*tt+2*(1-np.exp(-tt/.02))))*np.exp(-tt/.045)),t+.357*i,g,(-.35,.35)[i%2])
def carskd(t,g=.38): n,tt,u=_p8(.75); _pu(t,np.tanh(2*_w8(.75,1180+90*np.sin(2*np.pi*9*tt)))*_n8(n,900,3600)*.9*np.minimum(1,u*8)*(1-u)**.4+.3*_n8(n,200,1200)*(1-u),g)
def carthm(t,g=.5): n,tt=_n(1.5); _pu(t,_l8(tt,58,1.6,.03,.2)+.5*_n8(n,250,2200)*np.exp(-tt/.05),g)
def mndthr(t,g=.3): n,tt,u=_p8(1.9); _pu(t,sum(_w8(1.9,f*(1+.012*np.sin(2*np.pi*(3+i)*tt))) for i,f in enumerate((659.3,698.5,987.8)))*_S(u,.8),g,.034)
def lstlgt(t,g=.28): _ar8(t,(659.3,587.3,523.3,493.9,392),.3,.7,g,_IC,2)
def pulawy(t,g=.34): n,tt,u=_p8(2.); _pu(t,_n8(n,250,2600)*_S(u,.9)*(.6+.4*np.sin(2*np.pi*2.2*tt))+.5*_w8(2.,247*2**(1.2*u))*_S(u),g,.036)
def psyawk(t,g=.5): n,tt,u=_p8(2.); _pu(t,_l8(tt,62,1.4,.04,.25)+.6*sum(_w8(2.,f*2**(.5*np.minimum(1,u*3)))*np.exp(-tt/.6) for f in(329.6,493.9,659.3))+.4*_n8(n,1200,6500)*np.exp(-tt/.15),g,.03)
def whlrol(t,g=.24): n,tt,u=_p8(1.1); _pu(t,_n8(n,300,1500)*_S(u)*(.5+.5*np.sin(2*np.pi*11*tt))+.14*_w8(1.1,1250+130*np.sin(2*np.pi*2*tt))*_S(u,3),g)
def chnlck(t,k=3,g=.38):
    for i in range(int(k)): n,tt=_n(.6); _pu(t+.26*i,sum(_r8(_b8(f,tt,.05,_BL),tt,.035*q) for q,f in enumerate((1480,1245,1760)))*.6+_l8(tt,118,.5,.01,.04)+.4*_n8(n,1800,6500)*np.exp(-tt/.015),g)
def bkflot(t,k=4,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.6); add(sfx,_g8(_w8(.6,(330,392,440,494)[i%4]*2**(.4*u))*_S(u)+.4*_n8(n,800,2800)*_S(u,2)),t+.22*i,g,-.5+.33*i)
def grwsht(t,g=.36): n,tt,u=_p8(1.3); _pu(t,_n8(n,500,5000)*u**1.4*np.exp(-np.maximum(0,tt-.6)/.12)+.7*_r8(sum(_b8(f,tt,.35,_GT) for f in(329.6,415.3,493.9)),tt,.6),g)
def lovgtr(t,g=.34): _ar8(t,(329.6,493.9,622.3,830.6,739.9),.13,.7,g,_GT,1.8)
def vsrhum(t,g=.3): n,tt,u=_p8(1.); _pu(t,np.tanh(1.6*(_w8(1.,196)+_w8(1.,197.8)))*_S(u,.5)+.3*_w8(1.,1568*2**(-.3*u))*np.exp(-tt/.15),g)
def shtcrz(t,g=.3): n,tt,u=_p8(2.6); _pu(t,_n8(n,120,900)*_S(u,.5)+.6*(_w8(2.6,98)+_w8(2.6,99.1))*_S(u,.5),g,.034)
def radstm(t,g=.46): n,tt,u=_p8(2.5); _pu(t,_n8(n,350,5200)*_S(u,.5)*(.55+.45*np.sin(2*np.pi*7*tt+3*np.sin(2*np.pi*1.3*tt)))+.5*_w8(2.5,110*(1+.2*np.sin(2*np.pi*3*tt)))*_S(u),g,.034)
def gegrat(t,k=14,g=.2):
    for i in range(int(k)): n,tt=_n(.03); add(sfx,_g8(_n8(n,1500,6000)*np.exp(-tt/.003)),t+.11*i+.05*(i*7%5)/5,g,(-.3,.3,.1)[i%3])
def seatbz(t,k=2,g=.28):
    for i in range(int(k)): n,tt,u=_p8(.3); _pu(t+.42*i,np.tanh(2*(_w8(.3,174.6)+_w8(.3,185)))*np.minimum(1,u*12)*np.minimum(1,(1-u)*8),g)
def stpfwd(t,k=2,g=.34):
    for i in range(int(k)): n,tt=_n(.4); _pu(t+.4*i,_l8(tt,102,.8,.012,.05)+.5*_n8(n,900,3500)*np.exp(-tt/.012),g)
def brvhrt(t,k=3,g=.38):
    for i in range(int(k)): n,tt=_n(.7); _pu(t+.85*i,_l8(tt,56,.7,.02,.09)+.7*_r8(_l8(tt,49,.6,.02,.09),tt,.22),g)
def shpdiv(t,d=.95,g=.38): n,tt,u=_p8(d); _pu(t,_w8(d,1400*2**(-1.9*u))*u**.5*np.minimum(1,(1-u)/.05)+.7*_n8(n,400,4000)*u,g,.03)
def sesplh(t,g=.6): n,tt=_n(2.4); _pu(t,1.1*_l8(tt,48,1.8,.04,.28)+_n8(n,350,5500)*np.exp(-tt/.3)+.5*_r8(_n8(n,1200,6500)*np.exp(-tt/.5)*(rng.random(n)>.4),tt,.35),g,.034)
def sadran(t,d=2.,g=.2): n,tt,u=_p8(d); _pu(t,_n8(n,1200,6000)*_S(u,.5)*(.7+.3*(rng.random(n)>.9)),g,.036)
def wtrglw(t,d=1.4,g=.4): n,tt,u=_p8(d); _pu(t,sum(_w8(d,f*2**(.6*u)) for f in(164.8,246.9,329.6))*u**1.2*np.minimum(1,(1-u)/.08)+.4*_n8(n,300,3200)*u**2,g,.034)
def brstup(t,g=.62): n,tt,u=_p8(2.2); _pu(t,1.1*_l8(tt,46,2.,.04,.35)+.9*_n8(n,300,5500)*np.exp(-tt/.28)+.5*_cry(2.2,660,u,tt)*np.exp(-tt/.6)*np.minimum(1,tt/.05),g,.034)
def flmroa(t,d=1.8,g=.42): n,tt,u=_p8(d); _pu(t,_n8(n,140,2200)*_S(u,.45)*(.65+.35*np.sin(2*np.pi*8*tt+2*np.sin(2*np.pi*3.1*tt)))+.7*_n8(n,1500,5500)*(rng.random(n)>.99),g,.032)
def phndec(t,g=.62): n,tt=_n(2.8); _pu(t,1.1*_l8(tt,41,2.,.05,.5)+.55*sum(np.tanh(1.5*np.sin(2*np.pi*f*tt)) for f in(164.8,246.9,329.6,415.3))*np.exp(-tt/.8)*np.minimum(1,tt/.02)+.6*_n8(n,900,6000)*np.exp(-tt/.2),g,.034)
def csmorg(t,g=.3): n,tt,u=_p8(2.6); _pu(t,sum(_w8(2.6,f*(1+.003*np.sin(2*np.pi*(1+.4*i)*tt))) for i,f in enumerate((82.4,164.8,246.9,415.3,493.9)))*_S(u,.7),g,.036)
def gaxspn(t,g=.26): _ar8(t,(987.8,830.6,659.3,739.9,987.8,1244.5,830.6),.17,.35,g,_IC,1.2)
def brnold(t,g=.42): n,tt,u=_p8(1.5); _pu(t,_n8(n,200,3200)*_S(u,.5)+.9*_n8(n,1200,6000)*(rng.random(n)>.985)+.6*_r8(_l8(tt,105,.8,.01,.06),tt,.3),g,.03)
def sprgro(t,k=7,g=.28):
    for i in range(int(k)): n,tt,u=_p8(.3); add(sfx,_g8(_w8(.3,(330,370,415,494,554,659,831)[i%7]*2**(.5*u))*_S(u,.6)),t+.12*i,g,-.6+.2*i)
def crybrk(t,g=.32): n,tt=_n(1.5); _pu(t,sum(_r8(_b8(f,tt,.12,_IC),tt,.07*i) for i,f in enumerate((1976,1661,2217,1480,1865)))+.4*_n8(n,3000,9000)*np.exp(-tt/.05),g)
def weldbm(t,d=1.3,g=.34): n,tt,u=_p8(d); _pu(t,_n8(n,1100,6000)*_S(u,.4)*(.6+.4*np.sin(2*np.pi*41*tt))+.6*_w8(d,247*2**(1.*u))*_S(u,.5),g,.03)
def cryfix(t,g=.46): _ar8(t,(659.3,830.6,987.8,1318.5),.05,.9,g,_BL,2.4); n,tt=_n(1.); _pu(t,_l8(tt,82,.9,.02,.15),g*.6)
def grbhnd(t,k=4,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.5); add(sfx,_g8(_n8(n,250,1700)*u**1.5*np.minimum(1,(1-u)/.1)+.6*_w8(.5,131*2**(.4*u))*_S(u)),t+.12*i,g,(-.6,.6)[i%2])
def illwlt(t,g=.28): _ar8(t,(659.3,523.3,440,698.5,523.3,440),.22,.35,g,_IC,1.2)
def mndsnk(t,g=.36): n,tt,u=_p8(1.6); _pu(t,_w8(1.6,(220+60*np.sin(2*np.pi*2.4*tt))*(1+.1*u))*_S(u,.8)+.4*_n8(n,1500,5000)*_S(u,2)*np.abs(np.sin(2*np.pi*5*tt)),g,.036)
def mirsgh(t,g=.28): n,tt,u=_p8(1.7); _pu(t,sum(np.sin(2*np.pi*f*tt+3*np.sin(2*np.pi*1.5*tt)) for f in(880,932.3,1318.5))*_S(u,.8),g,.034)
def fkcrwn(t,g=.4): _ar8(t,(220,261.6,329.6,440,523.3),.08,.7,g,_GT,2.)
def smrkst(t,g=.32): n,tt,u=_p8(.9); _pu(t,np.tanh(1.8*_w8(.9,164.8*2**(1.0*np.sin(np.pi*u*.5))))*_S(u,.6)+.2*_n8(n,700,2600)*_S(u),g)
def swdcla(t,k=3,g=.36):
    for i in range(int(k)): n,tt=_n(.7); add(sfx,_g8(sum(_b8(f*(1+.07*i),tt,.12,_BL) for f in(1175,1567))+.8*_n8(n,1800,8000)*np.exp(-tt/.012)),t+.3*i,g,(-.3,.3,0)[i%3])
def cycstb(t,g=.48): n,tt=_n(1.4); _pu(t,_l8(tt,66,1.6,.02,.17)+.7*_n8(n,700,4500)*np.exp(-tt/.03)+.4*_r8(sum(np.sin(2*np.pi*f*tt) for f in(220,233.1))*np.exp(-tt/.3),tt,.05),g)
def jnpain(t,g=.4): n,tt,u=_p8(1.5); _pu(t,np.tanh(1.7*_w8(1.5,440*2**(.4*np.sin(np.pi*u)-.35*u)*(1+.012*np.sin(2*np.pi*6*tt))))*_S(u,.6)+.35*_r8(np.sin(_wh(1.5,440*2**(-.35*u)))*_S(u),tt,.2),g,.034)
def wllcrk(t,k=5,g=.38):
    for i in range(int(k)): n,tt=_n(.4); _pu(t+.17*i,_n8(n,500,4200)*np.exp(-tt/.022)+.8*_l8(tt,100-6*i,1.,.015,.07),g*(.7+.08*i))
def wllbst(t,g=.7): n,tt=_n(2.6); _pu(t,1.2*_l8(tt,40,2.2,.05,.45)+_n8(n,220,4200)*np.exp(-tt/.28)+.7*_r8(_n8(n,350,2400)*np.exp(-tt/.5)*(np.sin(2*np.pi*13*tt)>.1),tt,.16),g,.03)
def drkphn(t,g=.68): n,tt,u=_p8(2.7); _pu(t,1.1*_l8(tt,38,2.2,.05,.5)+.6*sum(np.tanh(2.2*_w8(2.7,f)) for f in(82.4,87.3,123.5))*np.exp(-tt/.8)*np.minimum(1,tt/.02)+.45*_cry(2.7,520,u,tt)*np.exp(-tt/.7)+.4*_n8(n,500,4500)*np.exp(-tt/.3),g,.034)
def mndspn(t,g=.36): n,tt,u=_p8(1.8); _pu(t,sum(_w8(1.8,f*2**(.7*np.sin(2*np.pi*(1.2+.9*u)*tt+i*2))) for i,f in enumerate((262,392,523)))*_S(u,.6),g,.038)
def tmfall(t,k=4,g=.44):
    for i in range(int(k)): n,tt=_n(.6); add(sfx,_g8(_l8(tt,70+9*(i%2),1.3,.02,.1)+.45*_n8(n,200,1600)*np.exp(-tt/.05)),t+.13*i,g,(-.5,.5,-.2,.2)[i%4])
def skytak(t,g=.52): n,tt,u=_p8(1.9); _pu(t,_n8(n,250,4600)*np.minimum(1,u*8)*(1-u)**1.2+.8*_w8(1.9,82*2**(2.3*u))*_S(u,.6)+.6*_l8(tt,60,1.4,.02,.15),g,.034)
def glxfar(t,g=.28): _ar8(t,(493.9,659.3,739.9,987.8),.2,1.,g,_IC,2.4)
def tirbrt(t,k=2,g=.24):
    for i in range(int(k)): n,tt,u=_p8(.75); _pu(t+.85*i,_n8(n,400,2200)*_S(u,1.3)+.25*_w8(.75,196*2**(-.3*u))*_S(u),g)
def divstr(t,d=1.7,g=.46): n,tt,u=_p8(d); _pu(t,_n8(n,250,4200)*u**1.3*np.minimum(1,(1-u)/.05)+.6*_w8(d,440*2**(-1.4*u))*u,g,.034)
def slrpst(t,d=1.5,g=.48): n,tt,u=_p8(d); _pu(t,(_n8(n,300,3000)+.9*np.tanh(2*_w8(d,110*2**(1.7*u))))*np.minimum(1,u*5)*np.minimum(1,(1-u)/.05)*(.55+.45*np.sin(2*np.pi*(9+9*u)*tt)),g,.034)
def supnov(t,g=.82): n,tt=_n(3.6); _pu(t,1.4*_l8(tt,34,3.,.07,.9)+_n8(n,180,5200)*np.exp(-tt/.5)+.5*_r8(_n8(n,150,1600)*np.exp(-tt/.9),tt,.3),g,.034)
def alntwn(t,g=.28): _ar8(t,(622.3,739.9,830.6,622.3,932.3),.15,.4,g,_BL,1.2)
def lgtcom(t,d=1.5,g=.38): n,tt,u=_p8(d); _pu(t,(sum(_w8(d,f) for f in(164.8,174.6,349.2))+.6*_n8(n,400,3500))*u**1.6*np.minimum(1,(1-u)/.06),g,.036)
def wrlgon(t,g=.42): n,tt,u=_p8(2.6); _pu(t,_n8(n,900,7000)*np.exp(-tt/.5)*(.6+.4*(rng.random(n)>.6))+.6*_w8(2.6,330*2**(-1.6*u))*(1-u)**2+.6*_l8(tt,44,1.4,.05,.3),g,.036)
def crkngt(t,k=5,g=.16):
    for i in range(int(k)): n,tt,u=_p8(.2); add(sfx,_g8(np.sin(2*np.pi*3300*tt)*np.abs(np.sin(2*np.pi*26*tt))*_S(u)),t+.33*i,g,(.6,-.5)[i%2])
def fearws(t,k=3,g=.34):
    for i in range(int(k)): n,tt,u=_p8(.7); add(sfx,_g8(_n8(n,900+300*i,4200)*_S(u)*np.abs(np.sin(2*np.pi*(5+i)*tt))**.7+.3*_w8(.7,233.1)*_S(u)),t+.25*i,g,(-.6,0,.6)[i%3])
def mndclh(t,g=.54): n,tt,u=_p8(2.); _pu(t,_l8(tt,60,1.5,.03,.25)+.5*np.tanh(2*_w8(2.,330*(1+.06*np.sin(2*np.pi*9*tt))))*np.exp(-tt/.7)+.5*np.tanh(2*_w8(2.,349.2*(1+.06*np.cos(2*np.pi*9*tt))))*np.exp(-tt/.7)+.4*_n8(n,700,5500)*np.exp(-tt/.25),g,.034)
def psyosc(t,g=.34): n,tt,u=_p8(1.6); _pu(t,_w8(1.6,494*2**(.2*np.sin(2*np.pi*5*tt)))*_S(u,.6)+.5*_w8(1.6,165*2**(-.2*np.sin(2*np.pi*5*tt)))*_S(u,.6),g,.038)
def jnhome(t,g=.36): _ar8(t,(246.9,329.6,415.3,493.9,659.3),.12,.9,g,_GT,2.4)
def eyewtc(t,k=7,g=.2):
    for i in range(int(k)): n,tt,u=_p8(.2); add(sfx,_g8(_w8(.2,(415,392,440,370)[i%4]*2**(.5*u))*_S(u)+.3*_n8(n,1500,5000)*_S(u,3)),t+.14*i,g,-.6+.2*i)
def shiarf(t,g=.42): n,tt=_n(2.2); _pu(t,sum(_r8(np.tanh(1.7*np.sin(2*np.pi*f*tt))*np.exp(-tt/.5)*np.minimum(1,tt/.025),tt,q) for f,q in((196,0),(293.7,.02),(392,.24),(587.3,.48))),g,.032)
def vrdstr(t,g=.62): n,tt=_n(2.2); _pu(t,1.1*_l8(tt,46,2.,.03,.3)+.6*_n8(n,300,2600)*np.exp(-tt/.05)+.45*sum(_b8(f,tt,.6,_BL) for f in(103.8,155.6)),g)
def xunite(t,k=5,g=.36):
    for i in range(int(k)): n,tt=_n(.7); _pu(t+.09*i,_l8(tt,80+6*i,1.,.02,.08)+.4*_b8((329.6,415.3,493.9,622.3,659.3)[i%5],tt,.2,_GT),g*(.75+.07*i))
def mooncr(t,g=.32): n,tt,u=_p8(2.2); _pu(t,_w8(2.2,164.8*(1+.006*np.sin(2*np.pi*4*tt)))*_S(u,.7)+.6*_w8(2.2,174.6)*_S(u,2)+.35*_n8(n,250,1200)*_S(u),g,.036)
def fllone(t,g=.4): n,tt,u=_p8(.9); _pu(t,.6*_n8(n,400,3000)*_S(np.minimum(1,u*3),1)*(tt<.3)+_r8(_l8(tt,74,1.3,.02,.12)+.4*_n8(n,200,1400)*np.exp(-tt/.05),tt,.26),g)
def twobak(t,g=.32): _ar8(t,(164.8,246.9,349.2,329.6),.18,.7,g,_GT,1.9)
def cyfall(t,g=.56): n,tt=_n(1.8); _pu(t,.7*_n8(n,900,6500)*np.exp(-tt/.05)+_r8(1.1*_l8(tt,56,1.6,.03,.22)+.4*_n8(n,180,1300)*np.exp(-tt/.08),tt,.34),g)
def drkstr(t,g=.56): n,tt,u=_p8(2.); _pu(t,np.tanh(2.2*(_w8(2.,82.4*2**(.5*u))+_w8(2.,87.3*2**(.5*u))))*np.minimum(1,u*4)*(1-u)**.7+.7*_n8(n,200,3000)*_S(u,.5)*(.6+.4*np.sin(2*np.pi*10*tt)),g,.034)
def rlzstr(t,g=.32): _ar8(t,(493.9,440,415.3,349.2,329.6),.2,.8,g,_GT,1.9)
def halfsp(t,g=.38): n,tt,u=_p8(1.5); _pu(t,_w8(1.5,330*2**(.5*u))*_S(u,.6)+np.tanh(2*_w8(1.5,165*2**(-.5*u)))*_S(u,.6)*.7+.3*_n8(n,900,4500)*_S(u,2),g,.038)
def gdbytr(t,g=.32): _ar8(t,(415.3,493.9,659.3,622.3,493.9),.26,.9,g,_GT,2.2)
def lgtpil(t,g=.5): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f) for f in(329.6,493.9,659.3,830.6))*_S(u,.5)+.5*_n8(n,900,5500)*_S(u,.5)+.8*_l8(tt,55,1.4,.05,.3),g,.036)
def whtwng(t,g=.36): n,tt,u=_p8(2.2); _pu(t,_n8(n,500,3500)*np.abs(np.sin(2*np.pi*1.15*tt))**2*_S(u)+.4*_cry(2.2,830,u,tt)*_S(u,2),g,.036)
def humhrt(t,g=.34): _ar8(t,(329.6,415.3,493.9,622.3),.16,.8,g,_GT,2.); n,tt=_n(.7); _pu(t+.7,_l8(tt,58,.6,.02,.08)+.7*_r8(_l8(tt,52,.6,.02,.08),tt,.2),g)
def godrum(t,k=3,g=.44):
    for i in range(int(k)): n,tt=_n(1.); _pu(t+.36*i,_l8(tt,50,1.6,.03,.2)+.35*_n8(n,140,900)*np.exp(-tt/.06)+.2*np.tanh(2*np.sin(2*np.pi*87.3*tt))*np.exp(-tt/.2),g)
def flwlay(t,g=.26): n,tt,u=_p8(2.); _pu(t,_n8(n,300,1500)*_S(u)*(.6+.4*np.sin(2*np.pi*.9*tt))+.5*_r8(_b8(329.6,tt,.7,_GT)+_b8(493.9,tt,.6,_GT),tt,.2),g,.034)
def bkopen(t,g=.32): n,tt,u=_p8(1.); _pu(t,_n8(n,500,3800)*_S(u,.7)+.8*_r8(_l8(tt,110,.8,.015,.06),tt,.42),g)
def seabub(t,k=9,g=.24):
    for i in range(int(k)): n,tt,u=_p8(.16); add(sfx,_g8(_w8(.16,(250+45*(i*4%7))*2**(1.3*u))*_S(u,.7)),t+.15*i+.04*(i%3),g,(-.6,.1,.5,-.2)[i%4])
def deepwt(t,g=.36): n,tt,u=_p8(2.2); _pu(t,_n8(n,90,520)*_S(u,.6)+.6*_w8(2.2,123.5*(1+.02*np.sin(2*np.pi*1.2*tt)))*_S(u),g,.036)
def fircrf(t,g=.44): n,tt,u=_p8(1.8); _pu(t,_n8(n,300,3800)*_S(u,.6)*(.6+.4*np.sin(2*np.pi*12*tt))+.7*sum(_r8(_b8(f,tt,.3,_GT),tt,.25*i) for i,f in enumerate((246.9,329.6,415.3,493.9))),g,.034)
def mirtwo(t,g=.32): n,tt=_n(1.9); _pu(t,_b8(659.3,tt,.5,_BL)+.8*_r8(_b8(662.5,tt,.5,_BL),tt,.28)+.6*_r8(_b8(987.8,tt,.4,_BL),tt,.56),g,.03)
def anctne(t,g=.3): n,tt,u=_p8(2.6); _pu(t,sum(_w8(2.6,f)*a for f,a in((82.4,1),(123.5,.7),(207.7,.4),(329.6,.3)))*_S(u,.6)+.2*_n8(n,200,1000)*_S(u),g,.036)
def lrnlov(t,g=.34): _ar8(t,(493.9,622.3,659.3,830.6,987.8,830.6),.15,.7,g,_GT,2.)
def pwrhnd(t,g=.42): 
    for q,p in((0,-.4),(.18,.4)): n,tt,u=_p8(1.1); add(sfx,_g8(_n8(n,250,3600)*np.minimum(1,u*8)*(1-u)**1.3*(.7+.3*np.sin(2*np.pi*11*tt))+.6*_l8(tt,85,1.,.015,.1)),t+q,g,p)
def letgof(t,g=.4): n,tt,u=_p8(2.6); _pu(t,_n8(n,400,3400)*_S(u,.8)*(1-.5*u)+.5*sum(_w8(2.6,f*2**(.25*u)) for f in(329.6,493.9,659.3))*_S(u,.7),g,.036)
def lstemb(t,g=.36): _ar8(t,(659.3,830.6,987.8,1318.5),.24,1.3,g,_IC,3.)
FX.update({k:v for k,v in globals().items() if k in """sunhum strdrn strout drkwng hungrw hrocha kndhrt psybel xteamp phnscr cmcflp spoalr kidbal carskd carthm mndthr lstlgt pulawy psyawk whlrol chnlck bkflot grwsht lovgtr vsrhum shtcrz radstm gegrat seatbz stpfwd brvhrt shpdiv sesplh sadran wtrglw brstup flmroa phndec csmorg gaxspn brnold sprgro crybrk weldbm cryfix grbhnd illwlt mndsnk mirsgh fkcrwn smrkst swdcla cycstb jnpain wllcrk wllbst drkphn mndspn tmfall skytak glxfar tirbrt divstr slrpst supnov alntwn lgtcom wrlgon crkngt fearws mndclh psyosc jnhome eyewtc shiarf vrdstr xunite mooncr fllone twobak cyfall drkstr rlzstr halfsp gdbytr lgtpil whtwng humhrt godrum flwlay bkopen seabub deepwt fircrf mirtwo anctne lrnlov pwrhnd letgof lstemb""".split()})
