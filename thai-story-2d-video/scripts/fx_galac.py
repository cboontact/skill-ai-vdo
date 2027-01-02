# fx_galac.py: effects of clip 41: a planet eaten, an egg between two universes, a silver board, a weapon that wipes out anything, a court of lost worlds, a golden giver of life. every name is new
_PL=((1,1),(2.4,.45),(4.1,.2)); _HN=((1,1),(2,.6),(3,.35),(4,.2)); _GS=((1,1),(2.93,.35),(5.1,.12))
def vdhumm(t,g=.26): n,tt,u=_p8(2.8); _pu(t,(sum(_w8(2.8,f) for f in(43.7,87.3,130.8))*(.75+.25*np.sin(2*np.pi*1.7*tt))+.4*_n8(n,120,700))*_S(u,.6),g,.036)
def plndrn(t,d=1.8,g=.44): n,tt,u=_p8(d); _pu(t,_n8(n,250,2600)*_S(u,.5)*(.5+.5*np.sin(2*np.pi*(5+9*u)*tt))+.8*np.tanh(1.8*_w8(d,87*2**(1.4*u)))*_S(u,.6),g,.034)
def hngrwl(t,g=.42): n,tt,u=_p8(1.6); _pu(t,np.tanh(2.4*_w8(1.6,58*2**(.6*np.sin(7*u))))*_S(u,.5)*(.55+.45*np.sin(2*np.pi*13*tt))+.4*_n8(n,120,600)*_S(u),g,.022)
def gltnam(t,g=.5): n,tt=_n(2.6); _pu(t,1.1*_l8(tt,41,2.,.05,.4)+.5*sum(np.tanh(1.6*np.sin(2*np.pi*f*tt))*np.exp(-tt/.7)*np.minimum(1,tt/.03) for f in(87.3,130.8,207.7)),g,.032)
def manfad(t,g=.32): _ar8(t,(415.3,349.2,311.1,261.6),.14,.7,g,_HN,1.8)
def pagspr(t,g=.28): n,tt,u=_p8(.7); _pu(t,_n8(n,700,4800)*_S(u,.7)*(.5+.5*np.sin(2*np.pi*(22-14*u)*tt)),g)
def wrnpip(t,g=.22):
    for q,f in((0,784),(.13,587.3),(.26,784)): n,tt=_n(.3); _pu(t+q,_b8(f,tt,.05,_PL),g)
def taawnd(t,g=.28): n,tt,u=_p8(2.2); _pu(t,_n8(n,300,1800)*_S(u)*(.6+.4*np.sin(2*np.pi*.8*tt))+.3*_w8(2.2,415.3*(1+.01*np.sin(2*np.pi*4*tt)))*_S(u,2),g,.036)
def shpidl(t,g=.24): n,tt,u=_p8(1.4); _pu(t,np.tanh(1.5*(_w8(1.4,104)+_w8(1.4,105.4)))*_S(u,.6)+.3*_n8(n,500,2400)*_S(u),g)
def twouni(t,g=.34): n,tt,u=_p8(2.); _pu(t,sum(_w8(2.,f*2**(.17*np.sin(np.pi*u)))*_S(u,.7) for f in(207.7,311.1,466.2))+.3*_n8(n,700,3000)*_S(u,2),g,.038)
def dyghum(t,g=.34): n,tt,u=_p8(2.4); _pu(t,_w8(2.4,174.6*2**(-1.1*u))*_S(u,.5)+.6*_w8(2.4,185*2**(-1.1*u))*_S(u,.5)+.3*_n8(n,150,900)*_S(u),g,.036)
def stroff(t,k=9,g=.26):
    for i in range(int(k)): n,tt,u=_p8(.32); add(sfx,_g8(_b8((1396.9,1244.5,1046.5,932.3)[i%4]*2**(-i//4/2),tt,.05,_GS)+.6*_n8(n,900,4000)*np.exp(-tt/.012)),t+.2*i+.05*(i%3),g,-.6+.15*i)
def nosurr(t,g=.42):
    for q in(0,.3): n,tt=_n(.9); _pu(t+q,_l8(tt,69,1.3,.02,.12)+.4*_n8(n,250,1800)*np.exp(-tt/.03),g*(.8+.7*q))
def cabbip(t,k=5,g=.16):
    for i in range(int(k)): n,tt=_n(.12); add(sfx,_g8(_b8((698.5,932.3,830.6)[i%3],tt,.03,_PL)),t+.24*i,g,(-.5,.4,.1)[i%3])
def rktigt(t,g=.46): n,tt,u=_p8(2.2); _pu(t,_n8(n,120,2600)*np.minimum(1,u*7)*(1-u)**.6+.7*_l8(tt,54,1.4,.05,.3)+.3*_w8(2.2,150*2**(1.2*u))*_S(u),g,.032)
def lgtswl(t,d=1.7,g=.44): n,tt,u=_p8(d); _pu(t,(sum(_w8(d,f) for f in(207.7,311.1,415.3,622.3))*.8+.7*_n8(n,900,6500))*u**1.7*np.minimum(1,(1-u)/.05),g,.036)
def crwfad(t,g=.32): _ar8(t,(622.3,523.3,415.3,349.2,311.1),.2,.9,g,_GS,2.2)
def tearon(t,g=.26): n,tt=_n(1.2); _pu(t,_b8(830.6,tt,.3,_GS)+.7*_r8(_b8(622.3,tt,.3,_GS),tt,.35),g)
def sntvox(t,g=.38): n,tt,u=_p8(2.6); _pu(t,sum(np.sin(2*np.pi*f*tt+1.4*np.sin(2*np.pi*5*tt+f))*np.exp(-((f-520)/420)**2) for f in(103.8,207.7,311.1,415.3,622.3,830.6))*_S(u,.6),g,.038)
def mrgsprl(t,d=1.9,g=.42): n,tt,u=_p8(d); _pu(t,sum(_w8(d,f*2**(.9*u+.05*np.sin(2*np.pi*(3+7*u)*tt+i*2))) for i,f in enumerate((155.6,207.7,311.1)))*_S(u,.6)+.35*_n8(n,700,4500)*u*_S(u,.5),g,.038)
def sucksl(t,d=.5,g=.36): n,tt,u=_p8(d); _pu(t,(_n8(n,300,4500)+.6*_w8(d,900*2**(-2*u)))*u**2*np.minimum(1,(1-u)/.04),g)
def bgbang(t,g=.85): n,tt=_n(3.8); _pu(t,1.4*_l8(tt,32,3.2,.08,1.)+_n8(n,150,5500)*np.exp(-tt/.6)+.5*sum(np.tanh(1.5*np.sin(2*np.pi*f*tt)) for f in(103.8,155.6,207.7))*np.exp(-tt/.9)*np.minimum(1,tt/.04)+.4*_r8(_n8(n,140,1400)*np.exp(-tt/1.),tt,.32),g,.034)
def sprdst(t,k=8,g=.24):
    for i in range(int(k)): n,tt=_n(.7); add(sfx,_g8(_b8((830.6,1046.5,1244.5,1396.9,1661.2)[i*3%5],tt,.12,_GS)),t+.12*i,g,(-.7,.6,-.3,.3,0)[i%5])
def bublfl(t,g=.32): n,tt,u=_p8(2.); _pu(t,_w8(2.,311.1*(1+.03*np.sin(2*np.pi*2.6*tt)))*_S(u,.6)+.5*_w8(2.,466.2*(1+.03*np.cos(2*np.pi*2.6*tt)))*_S(u,.6),g,.04)
def srvive(t,g=.38): _ar8(t,(415.3,523.3,622.3,830.6),.11,.9,g,_HN,2.)
def egghum(t,g=.32): n,tt,u=_p8(2.8); _pu(t,(_w8(2.8,103.8)+.7*_w8(2.8,155.6)+.4*_w8(2.8,311.1))*_S(u,.6)*(.6+.4*np.sin(2*np.pi*.9*tt)**2),g,.036)
def agespn(t,k=10,g=.22):
    for i in range(int(k)): n,tt=_n(.2); add(sfx,_g8(_l8(tt,220,.4,.01,.02)+.6*_b8(622.3*(1+.06*(i%3)),tt,.03,_PL)),t+.19*i*(1-.025*i),g,(-.5,.5)[i%2])
def wtcapp(t,g=.4): n,tt,u=_p8(2.2); _pu(t,sum(_r8(np.sin(2*np.pi*f*tt)*np.exp(-tt/.7)*np.minimum(1,tt/.08),tt,.12*i) for i,f in enumerate((174.6,261.6,311.1,466.2)))+.4*_l8(tt,62,1.,.02,.15),g,.034)
def dngsns(t,g=.4): n,tt,u=_p8(1.6); _pu(t,sum(np.tanh(1.8*_w8(1.6,f)) for f in(233.1,246.9,349.2))*np.minimum(1,u*14)*(1-u)**1.2*(.6+.4*np.sin(2*np.pi*9*tt)),g,.032)
def oathbl(t,g=.44): n,tt=_n(2.8); _pu(t,sum(np.sin(2*np.pi*155.6*q*tt)*np.exp(-tt*(.9+.5*q))*a for q,a in((.5,.7),(1,1),(1.19,.6),(1.5,.5),(2.02,.6),(2.7,.3)))+.3*_l8(tt,78,.8,.01,.05),g,.032)
def lvsltn(t,k=3,g=.26):
    for i in range(int(k)): n,tt=_n(.4); _pu(t+.55*i,_l8(tt,88,.6,.01,.05)+.6*_n8(n,300,1500)*np.exp(-tt/.03),g*(1-.22*i))
def eggcrk(t,k=6,g=.42):
    for i in range(int(k)): n,tt=_n(.5); _pu(t+.24*i*(1-.05*i),_n8(n,600,5200)*np.exp(-tt/.02)+.7*_b8(1046.5*(1-.07*i),tt,.04,_GS)+.6*_l8(tt,120,1.,.01,.04),g*(.6+.09*i))
def eggbst(t,g=.7): n,tt=_n(2.6); _pu(t,1.2*_l8(tt,42,2.2,.05,.4)+.9*_n8(n,250,5000)*np.exp(-tt/.22)+.5*_r8(_n8(n,1500,7000)*(rng.random(n)>.96)*np.exp(-tt/.5)*2,tt,.1),g,.034)
def glrise(t,g=.62): n,tt=_n(3.); _pu(t,1.1*_l8(tt,36,2.,.06,.6)+.65*sum(_r8(np.tanh(1.9*np.sin(2*np.pi*f*tt))*np.exp(-tt/.7)*np.minimum(1,tt/.03),tt,q) for f,q in((87.3,0),(130.8,.02),(174.6,.35),(207.7,.35))),g,.03)
def hngpng(t,k=3,g=.4):
    for i in range(int(k)): n,tt,u=_p8(.8); _pu(t+.5*i,np.tanh(2*_w8(.8,98*2**(.35*np.sin(np.pi*u))))*_S(u,.7)*(.5+.5*np.sin(2*np.pi*15*tt))+.5*_l8(tt,55,.8,.02,.1),g*(1-.12*i))
def plttap(t,k=5,g=.24):
    for i in range(int(k)): n,tt=_n(.4); add(sfx,_g8(_b8((1318.5,1174.7,1480,1244.5,1396.9)[i%5],tt,.06,_PL)+.4*_n8(n,1500,6000)*np.exp(-tt/.005)),t+.1*i,g,-.6+.3*i)
def nouse(t,g=.36): _ar8(t,(311.1,293.7,261.6),.2,.5,g,_HN,1.4)
def lfeeat(t,d=2.3,g=.56): n,tt,u=_p8(d); _pu(t,(_n8(n,180,3600)+.9*np.tanh(2.2*_w8(d,65*2**(1.8*u))))*np.minimum(1,u*5)*np.minimum(1,(1-u)/.06)*(.6+.4*np.sin(2*np.pi*(6+10*u)*tt)),g,.034)
def plncrk(t,k=5,g=.42):
    for i in range(int(k)): n,tt=_n(.8); add(sfx,_g8(_l8(tt,72-5*i,1.4,.02,.12)+.7*_n8(n,200,2400)*np.exp(-tt/.04)),t+.21*i,g,(-.4,.4,-.1,.2,0)[i%5])
def fcshft(t,k=4,g=.28):
    for i in range(int(k)): n,tt,u=_p8(.34); add(sfx,_g8(_w8(.34,(349.2,415.3,523.3,466.2)[i%4]*2**(.7*np.sin(np.pi*u)))*_S(u)+.4*_n8(n,900,4000)*_S(u,2)),t+.62*i,g,(-.4,.4)[i%2])
def cityhm(t,g=.18): n,tt,u=_p8(1.8); _pu(t,_n8(n,200,900)*_S(u,.5)+.25*(_w8(1.8,349.2)+_w8(1.8,440))*_S(u,4),g,.036)
def buzspc(t,g=.24): n,tt,u=_p8(.6); _pu(t,np.tanh(3*_w8(.6,185*(1+.05*np.sin(2*np.pi*21*tt))))*_S(u,.6),g)
def bblspc(t,k=4,g=.24):
    for i in range(int(k)): n,tt,u=_p8(.14); _pu(t+.1*i,_w8(.14,(330+70*(i%3))*2**(1.1*u))*_S(u),g)
def purspc(t,g=.28): n,tt,u=_p8(.9); _pu(t,_n8(n,120,700)*_S(u,.6)*(np.sin(2*np.pi*24*tt)>0)+.4*_w8(.9,110)*_S(u)*(.5+.5*np.sin(2*np.pi*24*tt)),g)
def leafsp(t,g=.26): n,tt,u=_p8(.8); _pu(t,_n8(n,1300,5500)*_S(u,.8)*np.abs(np.sin(2*np.pi*4.5*tt))+.4*_r8(_b8(784,tt,.12,_PL),tt,.15),g)
def shdwpl(t,g=.52): n,tt,u=_p8(2.6); _pu(t,1.*_l8(tt,39,1.8,.06,.5)+.6*np.tanh(1.8*(_w8(2.6,87.3)+_w8(2.6,92.5)))*_S(u,.5)+.3*_n8(n,150,900)*_S(u,.5),g,.034)
def nrnstp(t,g=.4):
    for q in(0,.34): n,tt=_n(.5); _pu(t+q,_l8(tt,94,.9,.012,.06)+.4*_n8(n,500,2800)*np.exp(-tt/.015),g)
def pactvw(t,g=.4): _ar8(t,(174.6,261.6,349.2,415.3,523.3),.1,.8,g,_HN,2.)
def hmwrld(t,g=.3): _ar8(t,(523.3,622.3,587.3,415.3),.24,.8,g,_GS,2.)
def shllov(t,g=.32): _ar8(t,(415.3,622.3,784,698.5),.18,.9,g,_HN,2.)
def slvtrn(t,g=.52): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f*2**(.5*np.minimum(1,u*2))) for f in(415.3,622.3,932.3))*_S(u,.5)*(1+.3*np.sin(2*np.pi*6*tt))+.5*_n8(n,1500,6500)*_S(u)+.7*_l8(tt,58,1.4,.04,.25),g,.036)
def brdwsh(t,d=1.4,g=.42): n,tt,u=_p8(d); _pu(t,_n8(n,500,5200)*_S(u,.7)*(.7+.3*np.sin(2*np.pi*3*tt))+.6*_w8(d,622.3*2**(.6*np.sin(np.pi*u)))*_S(u),g,.04)
def dedwld(t,g=.28): n,tt,u=_p8(2.); _pu(t,_n8(n,180,1100)*_S(u)+.4*_w8(2.,277.2*(1+.015*np.sin(2*np.pi*1.4*tt)))*_S(u,2),g,.036)
def okstmp(t,g=.34): n,tt=_n(.9); _pu(t,_b8(622.3,tt,.14,_PL)+.8*_r8(_b8(932.3,tt,.25,_PL),tt,.1)+.4*_l8(tt,130,.7,.01,.05),g)
def sultug(t,d=1.9,g=.46): n,tt,u=_p8(d); _pu(t,np.tanh(1.9*_w8(d,(207.7+40*np.sin(2*np.pi*3.1*tt))*(1-.3*u)))*_S(u,.5)+.5*_w8(d,622.3*2**(-.8*u))*_S(u)+.3*_n8(n,900,4200)*_S(u),g,.038)
def hrtgry(t,g=.36): n,tt,u=_p8(1.7); _pu(t,_l8(tt,60,.7,.02,.09)+.7*_r8(_l8(tt,54,.7,.02,.09),tt,.24)+.6*_w8(1.7,523.3*2**(-1.3*u))*_S(u),g,.034)
def fndear(t,g=.36): _ar8(t,(622.3,784,932.3,1244.5),.09,.7,g,_PL,1.6)
def gltstp(t,g=.72): n,tt=_n(2.6); _pu(t,1.3*_l8(tt,37,2.4,.05,.45)+.7*_n8(n,120,2000)*np.exp(-tt/.14)+.5*_r8(_n8(n,200,1500)*np.exp(-tt/.4),tt,.12),g,.032)
def crdgsp(t,g=.24): n,tt,u=_p8(1.); _pu(t,sum(_n8(n,f,f*1.5) for f in(500,900,1500))*u**.6*(1-u)**.7*(.7+.3*np.sin(2*np.pi*6*tt)),g,.04)
def fourup(t,k=4,g=.4):
    for i in range(int(k)): n,tt=_n(.8); add(sfx,_g8(_l8(tt,84+6*i,1.,.015,.09)+.5*_b8((261.6,311.1,415.3,523.3)[i%4],tt,.2,_HN)),t+.13*i,g,-.45+.3*i)
def firjet(t,d=1.1,g=.38): n,tt,u=_p8(d); _pu(t,_n8(n,250,3400)*np.minimum(1,u*9)*(1-u)**.6*(.7+.3*np.sin(2*np.pi*17*tt))+.4*_w8(d,220*2**(.8*u))*_S(u),g,.034)
def rckpnc(t,k=3,g=.5):
    for i in range(int(k)): n,tt=_n(.8); add(sfx,_g8(_l8(tt,63+5*i,1.5,.015,.11)+.7*_n8(n,250,2600)*np.exp(-tt/.022)),t+.42*i,g,(.4,-.2,.3)[i%3])
def shldrn(t,g=.32): n,tt,u=_p8(1.3); _pu(t,(_w8(1.3,932.3)+_w8(1.3,942))*_S(u,.6)*.7+.4*_n8(n,1500,5000)*_S(u,2),g,.038)
def tnkoff(t,k=4,g=.26):
    for i in range(int(k)): n,tt=_n(.4); add(sfx,_g8(_b8((1046.5,1174.7,932.3,1244.5)[i%4],tt,.07,_PL)+.3*_n8(n,1500,6000)*np.exp(-tt/.006)),t+.32*i,g,(-.5,.5)[i%2])
def clyrub(t,g=.24): n,tt,u=_p8(1.5); _pu(t,_n8(n,350,2000)*np.abs(np.sin(2*np.pi*2.3*tt))**1.5*_S(u,.4),g)
def alicht(t,g=.36): _ar8(t,(415.3,466.2,622.3,698.5),.16,.9,g,_HN,2.)
def goodvw(t,k=5,g=.28):
    for i in range(int(k)): n,tt=_n(1.); add(sfx,_g8(_b8((622.3,698.5,830.6,932.3,1244.5)[i%5],tt,.22,_GS)),t+.17*i,g,-.6+.3*i)
def cosray(t,d=2.,g=.54): n,tt,u=_p8(d); _pu(t,np.tanh(1.6*(_w8(d,311.1*(1+.03*np.sin(2*np.pi*31*tt)))+_w8(d,155.6)))*np.minimum(1,u*12)*(1-u)**.5+.6*_n8(n,900,6000)*np.minimum(1,u*12)*(1-u)**.6,g,.036)
def rblchd(t,g=.42): n,tt=_n(1.9); _pu(t,.9*_l8(tt,58,1.4,.02,.2)+.5*sum(np.tanh(1.5*np.sin(2*np.pi*f*tt)) for f in(174.6,261.6,349.2))*np.exp(-tt/.45),g,.03)
def jhnfly(t,d=2.,g=.4): n,tt,u=_p8(d); _pu(t,_n8(n,200,3800)*_S(u,.5)*(.65+.35*np.sin(2*np.pi*11*tt+2*np.sin(2*np.pi*2.3*tt)))+.5*_w8(d,174.6*2**(1.3*u))*_S(u),g,.036)
def nullbp(t,g=.5): 
    n,tt=_n(2.); _pu(t,1.1*_l8(tt,49,1.6,.03,.3)+.5*(np.sin(2*np.pi*466.2*tt)+np.sin(2*np.pi*493.9*tt))*np.exp(-tt/.4),g,.03)
    for i in range(3): n,tt=_n(.2); _pu(t+.6+.28*i,_b8(1108.7,tt,.05,_PL),g*.5)
def bckoff(t,k=3,g=.52):
    for i in range(int(k)): n,tt=_n(1.3); _pu(t+.6*i,_l8(tt,46,1.8,.03,.25)+.4*_n8(n,120,1100)*np.exp(-tt/.08),g*(1-.22*i))
def curslt(t,g=.44): n,tt,u=_p8(1.8); _pu(t,np.tanh(2*(_w8(1.8,138.6*2**(-.3*u))+_w8(1.8,146.8*2**(-.3*u))))*_S(u,.5)+.5*_n8(n,400,3500)*_S(u,.6),g,.034)
def barbmp(t,g=.5): n,tt=_n(1.8); _pu(t,_l8(tt,75,1.5,.02,.14)+.7*sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/.4) for f in(415.3,587.3,880))*.7+.4*_n8(n,900,5000)*np.exp(-tt/.03),g,.034)
def yrpass(t,g=.28): n,tt,u=_p8(1.6); _pu(t,_n8(n,400,3200)*_S(u,1.2)+.4*_w8(1.6,349.2*2**(-.6*u))*_S(u,2),g,.04)
def stagfl(t,g=.85): n,tt=_n(3.2); _pu(t,1.4*_l8(tt,35,2.6,.06,.6)+_n8(n,120,2400)*np.exp(-tt/.22)+.6*_r8(_n8(n,250,2800)*np.exp(-tt/.6)*(np.sin(2*np.pi*11*tt)>0),tt,.15),g,.034)
def wkbrth(t,g=.34): n,tt,u=_p8(1.8); _pu(t,_n8(n,180,1100)*_S(u,1.1)*(.7+.3*np.sin(2*np.pi*4*tt))+.3*_w8(1.8,82.4*2**(-.3*u))*_S(u),g,.03)
def rdthnk(t,g=.32): _ar8(t,(261.6,349.2,311.1,466.2),.2,.7,g,_HN,1.8)
def mchrev(t,k=4,g=.38):
    for i in range(int(k)): n,tt=_n(.6); add(sfx,_g8(_l8(tt,110+14*i,.8,.01,.06)+.6*_b8(415.3*2**(i*.25),tt,.14,_PL)),t+.24*i,g,-.3+.2*i)
def lfwarm(t,g=.42): n,tt,u=_p8(2.2); _pu(t,sum(_w8(2.2,f) for f in(207.7,311.1,415.3,523.3))*_S(u,.6)+.3*_n8(n,700,3500)*_S(u,1.2),g,.036)
def shklck(t,g=.4):
    for q in(0,.17): n,tt=_n(.6); _pu(t+q,_l8(tt,125,.6,.01,.04)+.7*_b8(880 if q else 740,tt,.07,_PL)+.4*_n8(n,1500,6000)*np.exp(-tt/.012),g)
def crdang(t,g=.36): n,tt,u=_p8(2.); _pu(t,sum(_n8(n,f,f*1.6)*(.6+.4*np.sin(2*np.pi*(3+i)*tt+i)) for i,f in enumerate((260,520,950)))*_S(u,.5),g,.04)
def lstwld(t,g=.4): n,tt=_n(2.2); _pu(t,.9*_l8(tt,52,1.4,.03,.25)+sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/.6) for f in(261.6,311.1,369.9))*.6,g,.032)
def etrnty(t,g=.6): n,tt,u=_p8(3.); _pu(t,sum(_r8(_w8(3.,f)*_S(u,.6),tt,.1*i) for i,f in enumerate((103.8,155.6,207.7,311.1,466.2,622.3)))+.6*_l8(tt,41,1.6,.08,.5)+.25*_n8(n,1500,6000)*_S(u),g,.038)
def vrfybl(t,g=.38): _ar8(t,(466.2,622.3,932.3),.1,1.1,g,_GS,2.2)
def scltip(t,g=.38): n,tt=_n(1.7); _pu(t,_b8(311.1,tt,.35,_PL)+.7*_r8(_b8(392,tt,.35,_PL),tt,.3)+.5*_r8(_l8(tt,98,.7,.02,.08),tt,.02),g)
def nohngr(t,g=.34): _ar8(t,(349.2,415.3,523.3,784),.15,.9,g,_HN,2.)
def gldtrn(t,g=.58): n,tt,u=_p8(2.8); _pu(t,.7*_l8(tt,52,1.6,.05,.4)+sum(_r8(_w8(2.8,f)*_S(u,.5),tt,.07*i) for i,f in enumerate((207.7,311.1,415.3,523.3,784)))+.3*_n8(n,1200,6000)*_S(u,.8),g,.038)
def lfpour(t,d=1.6,g=.4): n,tt,u=_p8(d); _pu(t,_n8(n,500,4200)*_S(u,.6)*(.7+.3*np.sin(2*np.pi*7*tt))+.7*sum(_w8(d,f*2**(.3*u)) for f in(311.1,466.2))*_S(u),g,.038)
def grenup(t,k=8,g=.3):
    for i in range(int(k)): n,tt,u=_p8(.36); add(sfx,_g8(_w8(.36,(311,349,415,466,523,622,698,831)[i%8]*2**(.35*u))*_S(u,.6)+.3*_n8(n,900,3500)*_S(u,2)),t+.11*i,g,-.6+.17*i)
def hngrtn(t,g=.6): n,tt,u=_p8(2.6); _pu(t,1.*_l8(tt,40,1.8,.05,.4)+.7*np.tanh(2.4*(_w8(2.6,77.8*2**(.4*np.sin(5*u)))+_w8(2.6,82.4)))*_S(u,.5)*(.6+.4*np.sin(2*np.pi*12*tt))+.3*_n8(n,200,1800)*_S(u,.5),g,.032)
def nvrchs(t,g=.32): _ar8(t,(415.3,392,349.2,311.1),.24,.8,g,_HN,2.)
def inrlgt(t,g=.42): n,tt,u=_p8(2.4); _pu(t,sum(_w8(2.4,f) for f in(261.6,392,523.3,622.3))*_S(u,.7)+.5*_l8(tt,65,.8,.02,.1)+.4*_r8(_l8(tt,60,.8,.02,.1),tt,.27),g,.038)
def tremfr(t,g=.42): n,tt,u=_p8(1.8); _pu(t,.9*_l8(tt,47,1.6,.03,.3)+.5*np.tanh(2*(_w8(1.8,116.5)+_w8(1.8,123.5)))*_S(u,.5),g,.032)
def lonely(t,g=.38): _ar8(t,(622.3,523.3,415.3,466.2,311.1),.42,1.3,g,_GS,3.2)
def smlstr(t,k=5,g=.2):
    for i in range(int(k)): n,tt=_n(1.); add(sfx,_g8(_b8((1244.5,1396.9,1046.5,1568,1244.5)[i%5],tt,.25,_GS)),t+.5*i,g,(-.6,.5,-.2,.6,0)[i%5])
FX.update({k:v for k,v in globals().items() if k in """vdhumm plndrn hngrwl gltnam manfad pagspr wrnpip taawnd shpidl twouni dyghum stroff nosurr cabbip rktigt lgtswl crwfad tearon sntvox mrgsprl sucksl bgbang sprdst bublfl srvive egghum agespn wtcapp dngsns oathbl lvsltn eggcrk eggbst glrise hngpng plttap nouse lfeeat plncrk fcshft cityhm buzspc bblspc purspc leafsp shdwpl nrnstp pactvw hmwrld shllov slvtrn brdwsh dedwld okstmp sultug hrtgry fndear gltstp crdgsp fourup firjet rckpnc shldrn tnkoff clyrub alicht goodvw cosray rblchd jhnfly nullbp bckoff curslt barbmp yrpass stagfl wkbrth rdthnk mchrev lfwarm shklck crdang lstwld etrnty vrfybl scltip nohngr gldtrn lfpour grenup hngrtn nvrchs inrlgt tremfr lonely smlstr""".split()})
