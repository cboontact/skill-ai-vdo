# fx_myth.py: effects of clip 38: parchment, sword and scabbard, a lake, a barge, a cult, a sword that rewrites the world, iron. every name is new
def _arr(t,F,gap,q,g,par,w=1.4):
    for i,f in enumerate(F): n,tt=_n(w); _pu(t+i*gap,_b8(f,tt,q,par),g*.55,.014)
_WI=((1,1),(2.01,.55),(3.03,.3),(4.07,.16)); _GL=((1,1),(2.76,.5),(5.4,.25))
def fairyw(t,k=9,g=.24):
    for i in range(int(k)): n,tt,u=_p8(.12); add(sfx,_g8(_n8(n,1400,5200)*_S(u,1.4)),t+.085*i,g*(1-.06*i),(-.5,.5)[i%2])
def wtchlt(t,g=.46): n,tt,u=_p8(1.6); _pu(t,_l8(tt,62,1.5,.04,.35)+.5*_n8(n,300,2600)*np.exp(-tt/.3)+.35*sum(_w8(1.6,f*2**(-.15*u)) for f in(311,329.6,466))*np.exp(-tt/.5),g,.03)
def halvsl(t,g=.4): n,tt,u=_p8(.9); _pu(t,_n8(n,2200,8000)*np.exp(-((u-.2)/.1)**2)+.7*_r8(_b8(1318,tt,.3,_WI),tt,.18),g)
def nameha(t,g=.4): _arr(t,(261.6,311.1,392,466.2,523.3,784),.075,.8,g,_WI,2.4)
def brosis(t,g=.34): _arr(t,(196,293.7),.28,.55,g,((1,1),(2.0,.6),(3.0,.35),(4.2,.12)),1.6)
def pgflap(t,g=.32): n,tt,u=_p8(.6); _pu(t,_n8(n,500,4200)*(_S(u*1.6)**2+.5*np.exp(-((u-.75)/.05)**2)),g)
def cmcpop(t,g=.36): n,tt,u=_p8(.4); _pu(t,_w8(.4,420*2**(1.6*u))*np.exp(-tt/.07)+.5*_n8(n,1500,6000)*np.exp(-tt/.02),g)
def spolhn(t,g=.25): n,tt=_n(.9); _pu(t,sum(np.tanh(2*np.sin(2*np.pi*f*tt))*np.exp(-tt/.22) for f in(349.2,440))+_r8(np.sin(2*np.pi*587.3*tt)*np.exp(-tt/.3),tt,.2),g)
def quills(t,k=4,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.34); add(sfx,_g8(_n8(n,2400,7600)*(.35+.65*(np.sin(2*np.pi*(13+2*i)*tt)>0))*_S(u)),t+.42*i,g,.25)
def ninesn(t,g=.32): _arr(t,(392,440,466.2,523.3,587.3,622.3,698.5,784,880),.085,.35,g,((1,1),(2,.25)),1.2)
def healgl(t,g=.38): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f*(1+.004*np.sin(2*np.pi*5*tt))) for f in(523.3,659.3,784))*_S(u)**1.3+.3*_n8(n,3000,8000)*_S(u)*(rng.random(n)>.93),g,.034)
def feathr(t,g=.4): n,tt,u=_p8(1.1); _pu(t,_n8(n,400,2800)*_S(u)*(.5+.5*np.sin(2*np.pi*(5+16*u)*tt))+.4*_l8(tt,90,1.,.05,.2),g)
def ravcaw(t,k=2,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.34); add(sfx,_g8(np.tanh(3*np.sin(_wh(.34,(620-170*u)*(1+.05*np.sin(2*np.pi*71*tt)))))*_S(u,.7)+.35*_n8(n,900,3200)*_S(u)),t+.42*i,g*(1-.2*i),.4)
def wngbt(t,k=5,g=.32):
    for i in range(int(k)): n,tt,u=_p8(.2); add(sfx,_g8(_n8(n,180,1100)*_S(u,1.2)),t+.2*i,g*(1-.1*i),-.3+.15*i)
def fairgl(t,g=.34): _arr(t,(1046.5,1244.5,1568,2093,1864.7),.09,.4,g,_GL,1.2)
def wavlap(t,g=.32): n,tt,u=_p8(2.6); _pu(t,_n8(n,220,1500)*(_S(u*2%1,1.5)+.3*_S(u)),g,.03)
def mirshm(t,g=.34): n,tt,u=_p8(2.4); _pu(t,sum(_w8(2.4,f*(1+.012*np.sin(2*np.pi*(2.1+.6*i)*tt))) for i,f in enumerate((466.2,622.3,932.3)))*_S(u),g,.036)
def talegr(t,k=3,g=.34):
    for i in range(int(k)): n,tt=_n(.8); _pu(t+.72*i,_b8((294,247,175)[i%3],tt,.16,((1,1),(1.5,.7),(2.3,.35)))+.5*_n8(n,250,1500)*np.exp(-tt/.05),g*(1+.12*i))
def merstf(t,g=.42): n,tt=_n(2.); _pu(t,_l8(tt,85,.9,.02,.12)+.6*_n8(n,300,1800)*np.exp(-tt/.02)+.8*_r8(sum(_b8(f,tt,.6,_GL) for f in(784,1174.7)),tt,.1),g)
def turnbk(t,g=.36): n,tt,u=_p8(.7); _pu(t,_n8(n,300,2200)*np.exp(-((u-.35)/.16)**2)+.5*_r8(_l8(tt,70,.8,.03,.14),tt,.3),g)
def riftbo(t,g=.48): n,tt=_n(1.5); _pu(t,_n8(n,600,7000)*np.exp(-tt/.05)*(1+.6*np.sin(2*np.pi*57*tt))+_l8(tt,48,2.,.04,.4),g,.028)
def swrdsh(t,g=.42): n,tt,u=_p8(1.3); _pu(t,_n8(n,2600,9000)*np.exp(-((u-.16)/.1)**2)+.8*_r8(sum(_b8(f,tt,.38,((1,1),(2.31,.6),(3.9,.3))) for f in(1480,1976)),tt,.22),g)
def swapsw(t,g=.34): n,tt,u=_p8(1.1); _pu(t,_n8(n,600,3600)*(_S(u*2%1,2)),g)
def lovcho(t,g=.28): _arr(t,(311.1,392,466.2,587.3),.05,.6,g,((1,1),(2,.4),(3,.15)),1.6)
def swrdcl(t,k=3,g=.46):
    for i in range(int(k)): n,tt=_n(1.); _pu(t+1.21*i,sum(_b8(f*(1+.05*i),tt,.2,((1,1),(2.71,.8),(4.6,.4))) for f in(1130,1693))+.9*_n8(n,1800,8000)*np.exp(-tt/.012),g)
def armfal(t,g=.46): n,tt=_n(1.3); _pu(t,_l8(tt,55,1.8,.03,.2)+.6*sum(_r8(_b8(f,tt,.07,_GL)+.3*_n8(n,1200,6000)*np.exp(-tt/.02),tt,q) for f,q in((640,.05),(910,.14),(760,.27))),g)
def rainfl(t,d=2.,g=.2): n,tt,u=_p8(d); _pu(t,_n8(n,1500,6500)*_S(u,.6)*(.7+.3*(rng.random(n)>.6)),g,.034)
def griefc(t,g=.32): n,tt,u=_p8(2.); _pu(t,sum(_w8(2.,f*(1+.004*np.sin(2*np.pi*5.4*tt))) for f in(155.6,196,233.1))*_S(u,.8)*np.exp(-tt/1.2),g,.034)
def stealt(t,k=5,g=.26):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,_g8(_b8(150+18*(i%2),tt,.03,((1,1),(2.2,.3)))+.4*_n8(n,300,1500)*np.exp(-tt/.02)),t+.25*i,g,-.4+.2*i)
def scabdr(t,g=.4): n,tt,u=_p8(.9); _pu(t,_n8(n,700,3400)*_S(u*1.3,.8)*(.6+.4*np.sin(2*np.pi*44*tt))+.6*_r8(_b8(700,tt,.12,_GL),tt,.62),g)
def hmmqst(t,g=.26): _arr(t,(293.7,415.3),.2,.2,g,((1,1),(3,.3)),.9)
def arwhit(t,k=5,g=.4):
    for i in range(int(k)): n,tt=_n(.6); _pu(t+.4*i,_n8(n,1500,6000)*np.exp(-((tt-.07)/.05)**2)+1.1*_r8(_l8(tt,150,.7,.012,.05)+.4*np.sin(2*np.pi*88*tt)*np.exp(-tt/.08),tt,.14),g*(1-.07*i))
def wardhm(t,g=.42): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f)*a for f,a in((130.8,1),(196,.7),(392,.5),(587.3,.35)))*np.minimum(1,tt/.12)*np.exp(-tt/.8),g,.03)
def throwh(t,g=.36): n,tt,u=_p8(1.2); _pu(t,_n8(n,500,3200)*_S(u,.9)*(.45+.55*np.abs(np.sin(2*np.pi*(4.2-1.2*u)*tt))),g)
def lakspl(t,g=.52): n,tt=_n(1.9); _pu(t,_n8(n,250,2400)*np.exp(-tt/.2)+.5*_n8(n,1800,7000)*np.exp(-((tt-.18)/.12)**2)+.6*_l8(tt,95,-.8,.1,.12)+.25*_r8(_n8(n,300,1400)*np.exp(-tt/.5),tt,.4),g)
def sinkbb(t,k=7,g=.28):
    for i in range(int(k)): n,tt,u=_p8(.16); add(sfx,_g8(_w8(.16,(210+40*(i*3%5))*2**(1.3*u))*_S(u)),t+.21*i+.05*(i%2),g*(1-.06*i),(-.4,.3,0,.5)[i%4])
def warcry(t,g=.42): n,tt,u=_p8(2.); _pu(t,_n8(n,350,1500)*_S(u,.7)*(.7+.3*np.sin(2*np.pi*7*tt))+.7*sum(np.tanh(2*_w8(2.,f)) for f in(196,293.7))*np.exp(-((u-.3)/.22)**2),g,.034)
def shldbr(t,g=.48): n,tt=_n(1.6); _pu(t,_n8(n,2000,9000)*np.exp(-tt/.06)+.7*sum(_r8(_b8(f,tt,.1,_GL),tt,.05*i) for i,f in enumerate((2093,1661,1244,988)))+.7*_l8(tt,60,1.3,.03,.22),g)
def kneedr(t,g=.42): n,tt=_n(1.2); _pu(t,_l8(tt,66,1.2,.03,.13)+.7*_r8(_l8(tt,58,1.,.03,.16)+.4*_b8(820,tt,.1,_GL),tt,.36),g)
def bargec(t,g=.32): n,tt,u=_p8(2.4); _pu(t,.7*np.sin(_wh(2.4,(150+40*np.sin(2*np.pi*.7*tt))*(1+.03*np.sin(2*np.pi*23*tt))))*_S(u*2%1,2)+.8*_n8(n,220,1100)*_S(u),g,.034)
def revlsw(t,g=.42): _arr(t,(233.1,311.1,466.2,622.3),.06,1.,g,((1,1),(2,.45),(3,.2)),2.6)
def gladev(t,g=.3): n,tt,u=_p8(1.3); _pu(t,_n8(n,700,4200)*_S(u,1.2)+.4*_w8(1.3,392*2**(.58*u))*_S(u),g,.032)
def avalnh(t,g=.4): _arr(t,(155.6,233.1,311.1,392,466.2,587.3,784,932.3),.1,.9,g,_WI,2.6)
def pageto(t,g=.42): n,tt,u=_p8(1.); _pu(t,_n8(n,600,5200)*np.exp(-((u-.25)/.14)**2)+_r8(_l8(tt,78,1.6,.03,.2)+.4*_b8(622,tt,.15,_GL),tt,.3),g)
def immrng(t,k=3,g=.32):
    for i in range(int(k)): n,tt=_n(1.3); _pu(t+.14*i,_b8((415.3,554.4,831)[i%3],tt,.4,_GL),g)
def bodybr(t,g=.5): n,tt=_n(1.8); _pu(t,_n8(n,900,8000)*np.exp(-tt/.04)+_l8(tt,46,2.,.04,.35)+.5*_r8(_n8(n,500,3800)*np.exp(-tt/.4)*(rng.random(n)>.55),tt,.12),g,.028)
def soulwl(t,g=.3): n,tt,u=_p8(2.2); _pu(t,(_w8(2.2,349*2**(.35*np.sin(np.pi*u))*(1+.01*np.sin(2*np.pi*4.8*tt)))+.4*_n8(n,300,1300))*_S(u),g,.036)
def rebody(t,g=.42): n,tt,u=_p8(1.5); _pu(t,_n8(n,400,4500)*u**2*np.minimum(1,(1-u)/.08)+.7*_w8(1.5,130.8*2**(1.5*u))*u*np.minimum(1,(1-u)/.08)+.0*tt,g)
def cultch(t,k=4,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.62); _pu(t+.62*i,sum(np.tanh(2*_w8(.62,f*(1+.01*(j-1)))) for j,f in enumerate((98,98.7,(116.5,103.8)[i%2])))*_S(u,.5)*(.6+.4*np.sin(2*np.pi*24*tt)),g)
def drkbok(t,g=.44): n,tt=_n(2.); _pu(t,_l8(tt,44,1.8,.05,.5)+.5*_n8(n,250,1700)*np.exp(-tt/.08)+.4*sum(_w8(2.,f) for f in(207.7,220,311.1))*np.exp(-tt/.6)*np.minimum(1,tt/.1),g,.03)
def chtror(t,g=.56): n,tt,u=_p8(2.2); _pu(t,np.tanh(3*np.sin(_wh(2.2,(62-16*u)*(1+.08*np.sin(2*np.pi*19*tt)))))*_S(u,.6)+.8*_n8(n,160,1100)*_S(u,.7)*(.6+.4*np.sin(2*np.pi*27*tt)),g,.03)
def panicq(t,k=6,g=.32):
    for i in range(int(k)): n,tt=_n(.3); _pu(t+.12*i,_b8(415*2**((i%2)/12)*(1+.06*i),tt,.06,((1,1),(1.41,.7))),g)
def mntsel(t,g=.54): n,tt=_n(2.4); _pu(t,_n8(n,120,900)*np.exp(-tt/.4)+1.1*_l8(tt,42,2.2,.05,.5)+.4*_r8(sum(_b8(f,tt,.5,_GL) for f in(523.3,784)),tt,.35),g,.03)
def doomst(t,k=3,g=.46):
    for i in range(int(k)): n,tt=_n(.7); _pu(t+.36*i,_l8(tt,64,1.3,.02,.1)+.5*_b8(370,tt,.07,((1,1),(2.7,.7),(4.9,.4)))+.3*_n8(n,900,4000)*np.exp(-tt/.02),g*(1-.1*i))
def tmprtl(t,g=.4): n,tt,u=_p8(1.8); _pu(t,_n8(n,350,3500)*_S(u)*(.5+.5*np.sin(2*np.pi*(3+15*u)*tt))+.5*_w8(1.8,196*2**(1.2*np.sin(np.pi*u)))*_S(u),g,.034)
def tikbak(t,k=6,g=.24):
    for i in range(int(k)): n,tt=_n(.12); add(sfx,_g8(_b8((1900,1500)[i%2],tt,.012,_GL)+.5*_n8(n,2500,7000)*np.exp(-tt/.004))[::-1],t+.16*i,g,(-.3,.3)[i%2])
def lovspk(t,g=.32): _arr(t,(587.3,698.5,880,1174.7),.07,.35,g,((1,1),(2,.3),(4,.1)),1.2)
def rivzap(t,g=.46): n,tt,u=_p8(1.3); _pu(t,_n8(n,900,7500)*np.exp(-tt/.4)*(np.sin(2*np.pi*(46+20*u)*tt)>.1)+.9*_l8(tt,58,1.4,.03,.2),g)
def capthm(t,g=.42): n,tt,u=_p8(1.8); _pu(t,sum(_r8(np.sin(2*np.pi*f*tt)*np.exp(-tt/.3)*np.minimum(1,tt/.01),tt,.12*i) for i,f in enumerate((293.7,349.2,415.3,493.9)))+.4*_n8(n,1200,5000)*np.exp(-tt/.1),g,.03)
def powdrn(t,g=.36): n,tt,u=_p8(1.9); _pu(t,_w8(1.9,523*2**(-1.4*u)*(1+.03*np.sin(2*np.pi*9*tt)))*_S(u,.7)+.6*_n8(n,400,2600)*_S(u),g,.034)
def twlswd(t,g=.6): n,tt=_n(2.8); _pu(t,1.1*_l8(tt,40,2.4,.05,.6)+_n8(n,400,3600)*np.exp(-tt/.3)*(.7+.3*np.sin(2*np.pi*31*tt))+.7*sum(np.tanh(1.8*np.sin(2*np.pi*f*tt))*np.exp(-tt/.7)*np.minimum(1,tt/.03) for f in(155.6,233.1,369.9)),g,.03)
def wrldrw(t,g=.44): n,tt,u=_p8(2.6); _pu(t,_n8(n,300,4500)*u**1.5*np.minimum(1,(1-u)/.06)+.6*sum(_w8(2.6,f*2**(.5*u)) for f in(155.6,196,233.1))*u*np.minimum(1,(1-u)/.06),g,.032)
def cstlup(t,k=5,g=.4):
    for i in range(int(k)): n,tt=_n(.8); _pu(t+.17*i,_l8(tt,72+9*i,1.2,.03,.11)+.7*_n8(n,200,1300)*np.exp(-tt/.09),g*(.75+.06*i))
def armron(t,g=.42): n,tt=_n(1.); _pu(t,sum(_r8(_b8(f,tt,.08,_GL)+.5*_n8(n,1500,6500)*np.exp(-tt/.012),tt,q) for f,q in((880,0),(1174.7,.11),(987,.21),(1480,.33))),g)
def fanfar(t,g=.34): n,tt=_n(1.6); _pu(t,sum(_r8(sum(np.sin(2*np.pi*f*h*tt)*np.exp(-((h*f-1000)/800)**2) for h in range(1,7))*np.minimum(1,tt/.03)*np.exp(-tt/w),tt,q) for f,q,w in((311.1,0,.1),(311.1,.16,.1),(466.2,.32,.4))),g,.03)
def blnkmn(t,g=.3): n,tt,u=_p8(1.6); _pu(t,_w8(1.6,440*2**(-.5*u))*_S(u)*(.6+.4*np.sin(2*np.pi*6*tt))+.3*_n8(n,250,1000)*_S(u),g,.036)
def calwnd(t,g=.42): n,tt,u=_p8(2.); _pu(t,sum(_w8(2.,f*(1+.012*np.sin(2*np.pi*5.6*tt)*np.minimum(1,tt/.4))) for f in(466.2,698.5))*np.minimum(1,tt/.08)*np.exp(-tt/.7)+.4*_n8(n,700,3500)*np.exp(-tt/.25),g,.034)
def awakpg(t,k=2,g=.36):
    for i in range(int(k)): _arr(t+.55*i,(523.3+130*i,784+196*i),.06,.25,g,_GL,.9)
def unityh(t,g=.46): n,tt,u=_p8(2.4); _pu(t,sum(_w8(2.4,f)*a for f,a in((155.6,1),(233.1,.8),(311.1,.7),(392,.6),(622.3,.3)))*np.minimum(1,u*3)*np.minimum(1,(1-u)/.3)+.3*_n8(n,800,5000)*u**2*np.minimum(1,(1-u)/.1),g,.034)
def snatch(t,g=.52): n,tt=_n(1.6); _pu(t,_n8(n,1000,7000)*np.exp(-((tt-.06)/.04)**2)+1.1*_r8(_l8(tt,56,1.9,.03,.28),tt,.12)+.7*_r8(sum(_b8(f,tt,.35,((1,1),(2.31,.6))) for f in(740,1108.7)),tt,.12),g,.028)
def worldb(t,g=.44): _arr(t,(311.1,392,466.2,622.3,784,932.3),.09,.9,g,((1,1),(2,.35),(3.01,.15)),2.4)
def ironkn(t,k=3,g=.46):
    for i in range(int(k)): n,tt=_n(1.2); _pu(t+.24*i,_b8((523.3,392,659.3)[i%3],tt,.26,((1,1),(2.62,.85),(4.35,.5),(6.7,.25)))+.4*_n8(n,1500,6000)*np.exp(-tt/.01),g*(1-.1*i))
def spfzzl(t,g=.38): n,tt,u=_p8(1.2); _pu(t,_n8(n,1500,7500)*np.exp(-tt/.3)*(.5+.5*np.sin(2*np.pi*38*tt))+.7*_w8(1.2,784*2**(-1.8*u))*np.exp(-tt/.3),g)
def pansiz(t,g=.36): n,tt,u=_p8(1.5); _pu(t,1.1*_b8(610,tt,.14,((1,1),(2.4,.7),(4.1,.35)))+.5*_r8(_n8(n,2500,8000)*np.exp(-tt/.6)*(.5+.5*(rng.random(n)>.7)),tt,.3),g)
def framhg(t,k=4,g=.32):
    for i in range(int(k)): n,tt=_n(.5); _pu(t+.35*i,_b8(240+30*(i*2%5),tt,.05,((1,1),(2.1,.5)))+.6*_n8(n,400,2400)*np.exp(-tt/.015),g)
def scaltp(t,g=.32): n,tt,u=_p8(1.6); _pu(t,.7*np.sin(_wh(1.6,(330+70*np.sin(2*np.pi*.9*tt))*(1+.04*np.sin(2*np.pi*31*tt))))*_S(u*2%1,2)+_r8(_b8(1318,tt,.25,_GL),tt,.7),g)
def tellch(t,g=.4): _arr(t,(261.6,392,466.2,587.3,784,1046.5),.13,1.1,g,_WI,3.)
FX.update({k:globals()[k] for k in """fairyw wtchlt halvsl nameha brosis pgflap cmcpop spolhn quills ninesn healgl feathr ravcaw wngbt fairgl wavlap mirshm talegr merstf turnbk riftbo swrdsh swapsw lovcho swrdcl armfal rainfl griefc stealt scabdr hmmqst arwhit wardhm throwh lakspl sinkbb warcry shldbr kneedr bargec revlsw gladev avalnh pageto immrng bodybr soulwl rebody cultch drkbok chtror panicq mntsel doomst tmprtl tikbak lovspk rivzap capthm powdrn twlswd wrldrw cstlup armron fanfar blnkmn calwnd awakpg unityh snatch worldb ironkn spfzzl pansiz framhg scaltp tellch""".split()})
