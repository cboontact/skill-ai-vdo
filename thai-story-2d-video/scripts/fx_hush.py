# fx_hush.py: effects of clip 39: a whisper that cracks walls, mist, padded silence, a falling ship, hands, a warping dog, a city that flies, the shout. every name is new
_CH=((1,1),(2.0,.4),(3.0,.18)); _MT=((1,1),(2.63,.6),(4.9,.35)); _SO=((1,1),(4,.2))
def _z(d,a,b,f): n,tt,u=_p8(d); return _n8(n,a,b)*f(tt,u)
def shhfng(t,g=.3): _pu(t,_z(.95,2600,8500,lambda tt,u:_S(u,.7)*np.minimum(1,u*8)),g,.012)
def dotmut(t,g=.3): _ar8(t,(392,349.2,261.6),.12,.07,g,_CH,.4)
def whscrk(t,g=.44): n,tt,u=_p8(1.6); _pu(t,_n8(n,900,5200)*np.exp(-((u-.12)/.09)**2)+.9*_w8(1.6,88*2**(-.5*u))*_S(u,.6)*(1+.4*np.sin(2*np.pi*31*tt)),g,.03)
def twrfll(t,k=5,g=.5):
    for i in range(int(k)): n,tt=_n(1.2); _pu(t+.24*i,_l8(tt,58-4*i,1.6,.03,.22)+.7*_n8(n,180,1700)*np.exp(-tt/.2),g*(1-.1*i),.03)
def thrnhm(t,g=.36): _ar8(t,(116.5,174.6,233.1,349.2),.09,1.1,g,_CH,2.4)
def crwdaw(t,g=.26): n,tt,u=_p8(1.6); _pu(t,sum(_w8(1.6,f*(1+.01*np.sin(2*np.pi*5*tt+f)))*np.exp(-((u-.4)/.25)**2) for f in(220,277,330,370))+.5*_n8(n,400,1600)*_S(u),g,.036)
def cldcls(t,g=.32): _pu(t,_z(1.5,250,2400,lambda tt,u:_S(u,1.3)*(.6+.4*u)),g,.034)
def kzpopr(t,g=.26): n,tt,u=_p8(.7); _pu(t,_w8(.7,520+260*(u>.33)+0*tt)*np.exp(-(tt%.23)/.07)+.0*u,g)
def firnit(t,g=.2): n,tt,u=_p8(2.2); _pu(t,_n8(n,250,1800)*_S(u,.5)*(.5+.5*(rng.random(n)>.9))+.9*_n8(n,1500,5000)*(rng.random(n)>.9985),g,.03)
def krepad(t,g=.42): n,tt,u=_p8(1.7); _pu(t,sum(np.tanh(2*_w8(1.7,f)) for f in(73.4,110,155.6))*np.exp(-tt/.5)*np.minimum(1,tt/.03)+.3*_n8(n,300,1500)*np.exp(-tt/.2),g,.03)
def tnkbub(t,k=8,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.13); add(sfx,_g8(_w8(.13,(300+60*(i*5%7))*2**(1.1*u))*_S(u)),t+.17*i,g*(1-.05*i),(-.5,.2,.5,-.1)[i%4])
def shpoff(t,g=.4): n,tt,u=_p8(1.8); _pu(t,_n8(n,180,2400)*u**.5*(1-u)**1.2+.6*_w8(1.8,110*2**(1.9*u))*_S(u),g,.032)
def ctyris(t,g=.4): _ar8(t,(174.6,233.1,293.7,349.2,466.2,587.3),.13,.6,g,_CH,1.8); n,tt=_n(1.4); _pu(t,_l8(tt,60,.8,.2,.5),g*.7)
def mstbrt(t,g=.3): n,tt,u=_p8(2.4); _pu(t,_n8(n,500,3400)*_S(u,1.2)*(.7+.3*np.sin(2*np.pi*1.7*tt))+.35*sum(_w8(2.4,f) for f in(466.2,587.3,698.5))*_S(u),g,.036)
def ftstmp(t,k=4,g=.24):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,_g8(_l8(tt,96,.5,.01,.04)+.4*_n8(n,300,1600)*np.exp(-tt/.02)),t+.36*i,g,-.3+.2*i)
def pwrup3(t,g=.36):
    for i,f in enumerate((349.2,440,587.3)): n,tt,u=_p8(.8); _pu(t+.35*i,_w8(.8,f*2**(.5*np.minimum(1,u*3)))*np.exp(-tt/.25)+.4*_n8(n,1200,6000)*np.exp(-tt/.08),g)
def askwhr(t,g=.26): _ar8(t,(440,466.2,622.3),.14,.16,g,_SO,.6)
def shpshf(t,k=4,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.5); _pu(t+.75*i,_w8(.5,(260,390,190,330)[i%4]*2**(.8*np.sin(6.28*u)))*_S(u)+.4*_n8(n,700,3000)*_S(u)**2,g)
def womhrt(t,k=3,g=.4):
    for i in range(int(k)): n,tt=_n(.6); _pu(t+.8*i,_l8(tt,52,.6,.02,.08)+.75*_r8(_l8(tt,46,.5,.02,.08),tt,.2),g)
def babwal(t,g=.34): n,tt,u=_p8(1.3); _pu(t,np.tanh(2.4*np.sin(_wh(1.3,(430+120*np.sin(np.pi*u)**.6)*(1+.02*np.sin(2*np.pi*6.5*tt)))))*_S(u,.5)*np.exp(-((u-.45)/.4)**4)+.2*_n8(n,900,3000)*_S(u),g,.02)
def wlcrac(t,k=4,g=.42):
    for i in range(int(k)): n,tt=_n(.5); _pu(t+.27*i,_n8(n,700,6500)*np.exp(-tt/.02)+.8*_l8(tt,130,.8,.01,.05)+.4*_r8(_n8(n,1500,5000)*np.exp(-tt/.04),tt,.07),g*(1-.1*i))
def dorsel(t,g=.44): n,tt,u=_p8(1.6); _pu(t,_n8(n,250,1300)*np.exp(-((u-.25)/.18)**2)+1.1*_r8(_l8(tt,64,1.5,.03,.2)+.3*_b8(294,tt,.12,_MT),tt,.72),g,.028)
def nosond(t,g=.24): n,tt,u=_p8(1.6); _pu(t,_w8(1.6,932)*(1-u)**2*np.minimum(1,u*4)+.5*_n8(n,150,600)*(1-u),g,.03)
def lonbox(t,g=.28): _ar8(t,(587.3,466.2,440,349.2),.3,.5,g,_SO,1.6)
def grlrun(t,k=5,g=.22):
    for i in range(int(k)): n,tt=_n(.14); add(sfx,_g8(_b8(520+70*(i%2),tt,.018,_CH)+.4*_n8(n,900,3500)*np.exp(-tt/.012)),t+.15*i,g,-.6+.15*i)
def hrswsh(t,g=.32): _pu(t,_z(1.1,600,3800,lambda tt,u:_S(u)*(.55+.45*np.sin(2*np.pi*(3+5*u)*tt))),g)
def glstap(t,g=.36): n,tt=_n(1.4); _pu(t,_b8(1396.9,tt,.3,_SO)+.5*_b8(2093,tt,.16,_SO)+.3*_n8(n,2000,7000)*np.exp(-tt/.006),g)
def hndair(t,k=4,g=.24):
    for i in range(int(k)): n,tt,u=_p8(.3); add(sfx,_g8(_n8(n,700+200*i,3200+300*i)*_S(u,1.5)),t+.32*i,g,(-.5,.5)[i%2])
def shyhrt(t,g=.32): _ar8(t,(698.5,880,1046.5,1174.7),.11,.4,g,_SO,1.3)
def dropen(t,g=.42): n,tt,u=_p8(1.5); _pu(t,_n8(n,250,1500)*_S(u,.8)+.7*_w8(1.5,87.3*2**(.8*u))*_S(u)+.4*_r8(_b8(587.3,tt,.4,_CH),tt,.7),g,.03)
def jlseye(t,g=.34): n,tt,u=_p8(1.4); _pu(t,(_w8(1.4,155.6)+_w8(1.4,164.8)+.5*_w8(1.4,233*2**(-.2*u)))*np.exp(-tt/.4)*np.minimum(1,tt/.05),g,.03)
def sctdel(t,g=.36): n,tt=_n(1.5); _pu(t,_l8(tt,82,.7,.02,.1)+.5*_r8(_b8(740,tt,.35,_MT),tt,.18)+.3*_n8(n,300,1500)*np.exp(-tt/.05),g)
def engflr(t,g=.42): n,tt,u=_p8(2.); _pu(t,_n8(n,160,2800)*np.minimum(1,u*5)*(1-u)+.8*np.tanh(2*_w8(2.,70*2**(1.2*u)))*_S(u),g,.032)
def vocbla(t,g=.6): n,tt,u=_p8(1.9); _pu(t,np.tanh(2.6*_w8(1.9,104*2**(-.5*u)*(1+.03*np.sin(2*np.pi*27*tt))))*np.exp(-tt/.6)*np.minimum(1,tt/.03)+.9*_n8(n,350,4200)*np.exp(-tt/.4)*(.7+.3*np.sin(2*np.pi*33*tt)),g,.028)
def shpdwn(t,d=1.3,g=.42): n,tt,u=_p8(d); _pu(t,_w8(d,620*2**(-2.2*u)*(1+.02*np.sin(2*np.pi*11*tt)))*u**.4*np.minimum(1,(1-u)/.05)+.5*_n8(n,300,3000)*u,g,.03)
def rofcrs(t,g=.64): n,tt=_n(2.5); _pu(t,1.2*_l8(tt,44,2.4,.05,.45)+_n8(n,250,4500)*np.exp(-tt/.22)+.5*_r8(_n8(n,400,2600)*np.exp(-tt/.5)*(rng.random(n)>.5),tt,.18),g,.028)
def frmsad(t,g=.32): _ar8(t,(293.7,349.2,440,415.3),.24,.8,g,_CH,2.2)
def glssnp(t,g=.34): n,tt=_n(.9); _pu(t,_n8(n,2500,9000)*np.exp(-tt/.03)+.5*sum(_r8(_b8(f,tt,.06,_SO),tt,.05*i) for i,f in enumerate((2349,1864,2093))),g)
def mndswl(t,g=.44): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f*(1+.09*np.sin(2*np.pi*(2.3+i*.8)*tt))) for i,f in enumerate((207,293,414)))*_S(u,.7)+.3*_n8(n,400,2400)*_S(u),g,.036)
def mdlaff(t,k=5,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.17); add(sfx,_g8(np.tanh(2*_w8(.17,(330-22*i)*2**(-.3*u)))*_S(u,.7)+.3*_n8(n,700,2500)*_S(u)),t+.19*i,g*(1-.08*i),.2)
def snwwnd(t,d=2.4,g=.2): n,tt,u=_p8(d); _pu(t,_n8(n,300,1500)*_S(u)*(.6+.4*np.sin(2*np.pi*.9*tt)),g,.036)
def onebre(t,k=2,g=.22):
    for i in range(int(k)): n,tt,u=_p8(1.); _pu(t+1.15*i,_n8(n,(500,300)[i%2],(2600,1400)[i%2])*_S(u,1.4),g,.02)
def lulaby(t,g=.26): _ar8(t,(698.5,587.3,466.2),.34,.6,g,_SO,1.6)
def snorez(t,k=2,g=.2):
    for i in range(int(k)): n,tt,u=_p8(.9); _pu(t+1.05*i,_n8(n,150,900)*_S(u,1.3)*(.55+.45*np.sin(2*np.pi*24*tt)),g)
def mumblq(t,g=.4): n,tt,u=_p8(1.4); _pu(t,np.tanh(2*_w8(1.4,(92+14*np.sign(np.sin(2*np.pi*3.1*tt)))))*_S(u,.6)*(.5+.5*np.abs(np.sin(2*np.pi*3.1*tt)))+.4*_n8(n,200,900)*_S(u),g,.03)
def rmshak(t,g=.52): n,tt,u=_p8(2.); _pu(t,_l8(tt,40,1.5,.08,.7)*(.7+.3*np.sin(2*np.pi*14*tt))+.5*_n8(n,250,2200)*np.exp(-tt/.5)*(rng.random(n)>.6),g,.03)
def pondrq(t,g=.28): _ar8(t,(233.1,349.2,329.6),.2,.3,g,_CH,.9)
def fngsgn(t,k=5,g=.28):
    for i in range(int(k)): n,tt=_n(.45); add(sfx,_g8(_b8((587.3,698.5,466.2,880,784)[i%5],tt,.09,_SO)+.25*_n8(n,1500,5000)*np.exp(-tt/.01)),t+.3*i,g,(-.45,.45)[i%2])
def vctalk(t,g=.34): n,tt,u=_p8(1.2); _pu(t,sum(_w8(1.2,f*(1+.007*np.sin(2*np.pi*5.5*tt))) for f in(466.2,587.3))*np.abs(np.sin(2*np.pi*2.6*tt))**.6*_S(u),g,.03)
def crnset(t,g=.4): _ar8(t,(466.2,587.3,698.5,932.3,1174.7),.075,.7,g,_CH,2.)
def famlin(t,k=5,g=.38):
    for i in range(int(k)): n,tt=_n(.6); _pu(t+.11*i,_l8(tt,84+7*i,.8,.02,.07)+.4*_b8((233.1,293.7,349.2,440,466.2)[i%5],tt,.18,_CH),g*(.8+.06*i))
def aimbep(t,k=3,g=.24):
    for i in range(int(k)): n,tt=_n(.3); add(sfx,_g8(_b8(1174.7*(1+.12*i),tt,.05,_SO)),t+.3*i,g,.35)
def rokspt(t,g=.52): n,tt=_n(1.7); _pu(t,_n8(n,900,7000)*np.exp(-tt/.03)+1.1*_r8(_l8(tt,54,1.7,.03,.25)+.7*_n8(n,200,1800)*np.exp(-tt/.2),tt,.09),g)
def hofstp(t,g=.62): n,tt=_n(2.2); _pu(t,1.3*_l8(tt,38,3.,.05,.5)+.7*_n8(n,150,1400)*np.exp(-tt/.25)+.4*_r8(_n8(n,300,2600)*np.exp(-tt/.4)*(rng.random(n)>.55),tt,.2),g,.026)
def dogwuf(t,k=2,g=.46):
    for i in range(int(k)): n,tt,u=_p8(.36); _pu(t+.42*i,np.tanh(3*_w8(.36,150*2**(-.8*u)))*np.exp(-tt/.09)*np.minimum(1,tt/.008)+.7*_n8(n,300,2200)*np.exp(-tt/.06),g)
def wrpjmp(t,g=.46): n,tt,u=_p8(1.5); _pu(t,_w8(1.5,174.6*2**(2.6*np.minimum(1,u*2.2)))*np.minimum(1,u*5)*np.exp(-np.maximum(0,tt-.6)/.2)+.6*_n8(n,700,6000)*np.exp(-((tt-.62)/.1)**2)+.7*_r8(_l8(tt,70,1.2,.03,.16),tt,.64),g,.03)
def ctyshm(t,g=.36): _ar8(t,(349.2,440,587.3,698.5,880,1174.7),.1,.8,g,_CH,2.2)
def smogcf(t,g=.32): n,tt,u=_p8(2.); _pu(t,_n8(n,120,800)*_S(u)*(.6+.4*np.sin(2*np.pi*6*tt))+.4*(_w8(2.,116.5)+_w8(2.,123.5))*_S(u),g,.034)
def ctylft(t,g=.56): n,tt,u=_p8(2.6); _pu(t,_n8(n,110,1300)*np.minimum(1,u*4)*(1-u)**.6+.9*_w8(2.6,46*2**(1.1*u))*_S(u,.7)+.35*sum(_w8(2.6,f*2**(.4*u)) for f in(233.1,349.2))*_S(u),g,.034)
def moonld(t,g=.46): n,tt=_n(1.9); _pu(t,_l8(tt,50,1.4,.05,.35)+.35*_n8(n,200,1300)*np.exp(-tt/.35)+.35*_r8(_b8(466.2,tt,.7,_CH)+_b8(698.5,tt,.6,_CH),tt,.3),g,.03)
def frkrng(t,g=.42): n,tt=_n(2.6); _pu(t,(np.sin(2*np.pi*880*tt)+.8*np.sin(2*np.pi*883.5*tt))*np.exp(-tt/.9)+.25*np.sin(2*np.pi*5500*tt)*np.exp(-tt/.05),g,.016)
def ctrlhm(t,g=.34): n,tt,u=_p8(1.6); _pu(t,sum(_w8(1.6,f*(1+.05*(1-u)*np.sin(2*np.pi*9*tt))) for f in(233.1,349.2,466.2))*_S(u,.7),g,.032)
def rcklft(t,g=.46): n,tt,u=_p8(1.4); _pu(t,_n8(n,130,1100)*_S(u,.7)+.7*_w8(1.4,62*2**(.7*u))*_S(u)+.5*_r8(_l8(tt,60,1.,.03,.14),tt,.6),g,.03)
def lytbem(t,g=.46): n,tt,u=_p8(1.3); _pu(t,(np.tanh(2*_w8(1.3,466*2**(-.12*u)))+.6*_w8(1.3,932))*np.exp(-tt/.35)*(1+.3*np.sin(2*np.pi*48*tt))+.6*_n8(n,1300,7500)*np.exp(-tt/.25),g)
def chrgsh(t,g=.42): n,tt,u=_p8(1.3); _pu(t,(_n8(n,400,3600)+1.2*_w8(1.3,87*2**(1.8*u)))*u**1.7*np.minimum(1,(1-u)/.05),g,.03)
def plntbr(t,g=.62): n,tt=_n(2.8); _pu(t,1.2*_l8(tt,36,2.8,.06,.65)+_n8(n,300,5000)*np.exp(-tt/.28)+.5*_r8(sum(_b8(f,tt,.12,_MT) for f in(523,740,622)),tt,.2),g,.03)
def tyrstp(t,k=2,g=.5):
    for i in range(int(k)): n,tt=_n(1.2); _pu(t+.62*i,_l8(tt,48,1.8,.03,.2)+.4*_n8(n,150,900)*np.exp(-tt/.08)+.3*sum(np.tanh(2*np.sin(2*np.pi*f*tt)) for f in(77.8,82.4))*np.exp(-tt/.3),g)
def dmndpt(t,g=.4): n,tt,u=_p8(1.4); _pu(t,sum(np.tanh(2*_w8(1.4,f)) for f in(103.8,146.8,155.6))*np.exp(-tt/.4)*np.minimum(1,tt/.02),g,.03)
def refuse(t,g=.46): n,tt=_n(1.4); _pu(t,_l8(tt,68,1.6,.02,.16)+.6*sum(_r8(_b8(f,tt,.25,_CH),tt,q) for f,q in((293.7,0),(440,.02),(587.3,.04))),g)
def evacrn(t,k=8,g=.26):
    for i in range(int(k)): n,tt=_n(.14); add(sfx,_g8(_l8(tt,140+20*(i%3),.4,.01,.03)+.4*_n8(n,500,2200)*np.exp(-tt/.02)),t+.13*i,g,-.6+.15*i)
def emptyw(t,g=.26): n,tt,u=_p8(2.6); _pu(t,_n8(n,220,1000)*_S(u)*(.6+.4*np.sin(2*np.pi*.7*tt))+.3*_w8(2.6,293.7*(1+.01*np.sin(2*np.pi*4*tt)))*_S(u,2),g,.036)
def inhalq(t,d=.9,g=.36): n,tt,u=_p8(d); _pu(t,_n8(n,700,5200)*u**1.3*np.minimum(1,(1-u)/.06),g,.02)
def grtsht(t,g=.86): n,tt,u=_p8(3.); _pu(t,np.tanh(3*(_w8(3.,98*2**(-.6*u)*(1+.03*np.sin(2*np.pi*23*tt)))+.7*_w8(3.,147*2**(-.5*u))))*np.exp(-tt/1.)*np.minimum(1,tt/.02)+_n8(n,250,5200)*np.exp(-tt/.7)*(.7+.3*np.sin(2*np.pi*29*tt))+1.1*_l8(tt,36,2.4,.05,.9),g,.03)
def ctyend(t,k=6,g=.56):
    for i in range(int(k)): n,tt=_n(1.6); _pu(t+.31*i,1.1*_l8(tt,46+5*(i%3),2.1,.04,.3)+.8*_n8(n,160,2600)*np.exp(-tt/.25)+.3*_r8(_n8(n,1200,6500)*np.exp(-tt/.1),tt,.12),g*(1-.07*i),.03)
def ashqui(t,g=.28): _ar8(t,(349.2,293.7,220),.36,.9,g,_CH,2.2)
def mstwav(t,g=.46): n,tt,u=_p8(2.6); _pu(t,_n8(n,250,3600)*np.exp(-((u-.3)/.2)**2)+.5*sum(_w8(2.6,f*2**(.3*u)) for f in(233.1,349.2,440))*_S(u,.8),g,.036)
def wrldsw(t,g=.34): _ar8(t,(466.2,587.3,698.5,880,1046.5,1174.7,1396.9),.12,.4,g,_SO,1.4)
def newpwr(t,k=3,g=.38):
    for i in range(int(k)): n,tt,u=_p8(1.); _pu(t+.26*i,_w8(1.,(293.7,349.2,466.2)[i%3]*2**(np.minimum(1,u*4)))*np.exp(-tt/.3)+.35*_n8(n,900,5500)*np.exp(-tt/.1),g)
def calmdn(t,g=.32): n,tt,u=_p8(1.8); _pu(t,_n8(n,250,2800)*(1-u)**2*np.minimum(1,u*8)+.5*_w8(1.8,466*2**(-1.*u))*(1-u)**1.5,g,.032)
def wrmtog(t,g=.36): _ar8(t,(233.1,349.2,440,587.3),.07,1.,g,_CH,2.4)
def chtter(t,k=8,g=.22):
    for i in range(int(k)): n,tt,u=_p8(.13); add(sfx,_g8(_w8(.13,(330,440,294,523,392)[i*3%5]*2**(.2*np.sin(6.28*u)))*_S(u)),t+.16*i,g,(-.5,0,.5)[i%3])
def hrtsnp(t,g=.44): n,tt=_n(1.5); _pu(t,_n8(n,800,5500)*np.exp(-tt/.018)+_l8(tt,72,1.2,.02,.15)+.5*_r8(_b8(440,tt,.4,_CH)+_b8(415.3,tt,.4,_CH),tt,.06),g)
def lstfrk(t,g=.4): n,tt=_n(3.2); _pu(t,sum(a*np.sin(2*np.pi*f*tt) for f,a in((466.2,1),(467.8,.8),(698.5,.5),(1174.7,.3)))*np.exp(-tt/1.2),g,.02)
FX.update({k:v for k,v in globals().items() if k in """shhfng dotmut whscrk twrfll thrnhm crwdaw cldcls kzpopr firnit krepad tnkbub shpoff ctyris mstbrt ftstmp pwrup3 askwhr shpshf womhrt babwal wlcrac dorsel nosond lonbox grlrun hrswsh glstap hndair shyhrt dropen jlseye sctdel engflr vocbla shpdwn rofcrs frmsad glssnp mndswl mdlaff snwwnd onebre lulaby snorez mumblq rmshak pondrq fngsgn vctalk crnset famlin aimbep rokspt hofstp dogwuf wrpjmp ctyshm smogcf ctylft moonld frkrng ctrlhm rcklft lytbem chrgsh plntbr tyrstp dmndpt refuse evacrn emptyw inhalq grtsht ctyend ashqui mstwav wrldsw newpwr calmdn wrmtog chtter hrtsnp lstfrk""".split()})
