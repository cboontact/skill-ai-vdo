"""Six scores that do not resemble each other. audio.py runs this file when script.json has "score": "waltz" | "monk" | "raga" | "chase" | "tango" | "savanna".
One steady pulse runs from the first bar to the last; the mood of each section (mystery = calm, tense = dark, hopeful = warm) decides what is played on it.
waltz: music box, electric piano, brushes, 3/4 in F      monk: lute, harpsichord, flute, low choir, frame drum, bells, 6/8 in E phrygian
raga: sitar, tanpura drone, tabla, singing bowl, 4/4 in D  chase: biting low strings, timpani, brass, theremin, 7/8 in C minor
tango: accordion, violin, piano, plucked bass, castanets, 3-3-2 beat in G minor / B flat
savanna: kora, balafon, talking drum, djembe, shaker, bell, voices, 12/8 in A mixolydian / F# minor
Only instruments made here from sums; no samples and no existing melody."""
from scipy.signal import lfilter
R2=np.random.default_rng(11); _C={}
def norm(x): return x/np.abs(x).max()
def cached(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in _C: _C[k]=f(*a)
        return _C[k]
    return g
def tt_(d): n=int(d*SR); return n,np.arange(n)/SR
def ks_(f,d,br,damp):  # plucked string
    L=int(SR/f); n=int(d*SR*1.03)+8; e=R2.normal(size=L); e=e if br>=1 else sosfilt(butter(1,max(.02,br*.45),output='sos'),e); e-=e.mean(); x=np.zeros(n); x[:L]=e
    a=np.zeros(L+2); a[0]=1; a[L]=a[L+1]=-damp*.5; y=lfilter([1.],a,x); m=int(d*SR); return np.interp(np.arange(m)*f*(L+.5)/SR,np.arange(n),y)
def cut(x,a=.002,r=.05): n=len(x); t=np.arange(n)/SR; return x*np.minimum(1,t/a)*np.minimum(1,(n/SR-t)/r)
@cached
def box(m): n,t=tt_(2.2); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.75)+.22*np.sin(2*w)*np.exp(-t/.4)+.16*np.sin(5.4*w)*np.exp(-t/.07)+.05*R2.normal(size=n)*np.exp(-t/.004)))
@cached
def ep(m): n,t=tt_(1.7); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w+1.3*np.exp(-t/.35)*np.sin(w))*np.exp(-t/.7)+.12*np.sin(14*w)*np.exp(-t/.05))*(1+.15*np.sin(2*np.pi*5*t)))
@cached
def ub(m): n,t=tt_(1.1); return cut(norm(filt(norm(ks_(f0(m),1.1,.25,.99)),900,'low')+.7*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.4)),.004,.1)
@cached
def lute(m): return cut(norm(ks_(f0(m),1.5,.5,.9945)))
@cached
def harpsi(m): return cut(norm(ks_(f0(m),1.,1.,.993)+.55*ks_(f0(m+12),1.,1.,.99)),.001)
@cached
def sitar(m,d,bend):
    x=norm(ks_(f0(m),d+.4,1.,.998)); n,t=tt_(d); p=np.cumsum(2**(-bend/12*np.exp(-t/.07))); y=np.interp(p,np.arange(len(x)),x); z=filt(np.tanh(5*y),1400,'high'); return cut(norm(y+.55*z*np.exp(-t/.5)),.002,.12)
@cached
def tanp(m): x=norm(ks_(f0(m),2.6,.8,.9985)); n,t=tt_(2.6); return cut(norm(x+.35*filt(np.tanh(4*x),1100,'high')*np.minimum(1,t/.25)),.02,.6)
@cached
def bowl(m): n,t=tt_(5.); f=f0(m); return cut(norm(sum(a*(np.sin(2*np.pi*f*r*t)+np.sin(2*np.pi*(f*r+b)*t))*np.exp(-t/q) for r,a,q,b in((1,1,2.2,1.1),(2.71,.5,1.3,1.7),(5.15,.2,.6,2.3)))),.01,.8)
@cached
def tab(k):  # tabla: open ring, low bend, dry tap
    if k=='na': n,t=tt_(.45); return cut(norm(sum(a*np.sin(2*np.pi*293.7*r*t)*np.exp(-t/q) for r,a,q in((1,1,.12),(2,.6,.09),(3.01,.35,.05)))+.5*filt(R2.normal(size=n),[1500,6000],'band')*np.exp(-t/.006)),.0005)
    if k=='ge': n,t=tt_(.6); f=78+34*(1-np.exp(-t/.09)); return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.17)+.3*filt(R2.normal(size=n),700,'low')*np.exp(-t/.02)),.001)
    n,t=tt_(.12); return cut(norm(filt(R2.normal(size=n),[600,4000],'band')*np.exp(-t/.012)+.4*np.sin(2*np.pi*440*t)*np.exp(-t/.02)),.0005,.02)
@cached
def frame(k):
    n,t=tt_(.6)
    if k: return cut(norm(filt(R2.normal(size=n),[700,5000],'band')*np.exp(-t/.03)),.001)
    return cut(norm(np.sin(2*np.pi*(72*t+1.6*(1-np.exp(-35*t))))*np.exp(-t/.2)+.35*filt(R2.normal(size=n),[200,1400],'band')*np.exp(-t/.04)),.001)
@cached
def brush(): n,t=tt_(.32); return norm(filt(R2.normal(size=n),[2500,9000],'band')*np.sin(np.pi*t/.32)**2)
@cached
def stac(m): n,t=tt_(.32); x=sum(2*((f0(m+c)*t+p)%1)-1 for c,p in((-.07,.1),(.0,.4),(.08,.7))); return cut(norm(filt(x+.5*R2.normal(size=n)*np.exp(-t/.012),2300,'low')*np.exp(-t/.085)),.006,.06)
@cached
def timp(m): n,t=tt_(1.5); f=f0(m)*(1+.03*np.exp(-t/.03)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)*np.exp(-t/.45)+.5*np.sin(1.5*w)*np.exp(-t/.25)+.3*np.sin(1.98*w)*np.exp(-t/.2)+.4*filt(R2.normal(size=n),500,'low')*np.exp(-t/.02)),.001,.3)
@cached
def flute(m,d): n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*(1+.006*np.minimum(1,t/.5)*np.sin(2*np.pi*4.8*t)))/SR; f=f0(m); return cut(norm(np.sin(w)+.28*np.sin(2*w)+.1*np.sin(3*w)+.35*filt(R2.normal(size=n),[f*.8,min(9000,f*3)],'band')*.5),.07,.14)
@cached
def brass(m,d): n,t=tt_(d); u=t/d; b=np.sin(np.pi*np.minimum(1,u*1.02))**1.5; return cut(norm(sum(np.sin(2*np.pi*f0(m+c)*h*t+h*c)*np.exp(-h*(1.1-.85*b))for c in(-.05,.06) for h in range(1,11))*b),.05,.1)
@cached
def bow(m,d,lp,trem):  # string section, stereo
    n,t=tt_(d+.7); o=[]
    for c in(0,1): x=sum(2*((f0(m+q+(c-.5)*.05)*(t+.0006*np.sin(2*np.pi*(4.6+.5*k)*t+k+c))+.37*k+.2*c)%1)-1 for k,q in enumerate((-.09,.01,.1))); o.append(filt(x,lp,'low'))
    x=np.stack(o,1); e=np.minimum(1,t/.45)*np.minimum(1,(d+.7-t)/.7); e=e*(1-.55*trem*(.5+.5*np.sin(2*np.pi*9*t))); return norm(x)*e[:,None]
def _monks(m,d):
    k=('monks',m,d)
    if k in _C: return _C[k]
    n,t=tt_(d+.8); o=[]
    for c in(0,1): s=sum(2*((f0(m+q+(c-.5)*.06)*(t+.0005*np.sin(2*np.pi*(4+.6*j)*t+j)))%1)-1 for j,q in enumerate((-.1,.02,.12))); o.append(filt(s,[260,620],'band')+.45*filt(s,[700,1000],'band')+.5*filt(s,240,'low'))
    _C[k]=norm(np.stack(o,1))*(np.minimum(1,t/.6)*np.minimum(1,(d+.8-t)/.8))[:,None]; return _C[k]
def ther(notes,t0,g):  # (beats seconds, midi) gliding voice
    d=sum(a for a,_ in notes); n,t=tt_(d); ts=[];ms=[];q=0
    for a,m in notes: ts+=[q+.09,q+a-.09]; ms+=[m,m]; q+=a
    w=2*np.pi*np.cumsum(f0(np.interp(t,ts,ms)+.22*np.sin(2*np.pi*5.6*t)))/SR; add(plk,cut(np.sin(w)+.2*np.sin(2*w)+.06*np.sin(3*w),.25,.4),t0,g,.25)
P=lambda x,t,g,p=0.: add(plk,x,t+R2.normal()*.003,g,p)
M_=lambda x,t,g,p=0.: add(mus,x,t,g,p)
K=lambda x,t,g,p=0.: add(drm,x,t,g,p)
def waltz(t,j,i,mo,last):
    b=.6
    if mo=='hopeful':
        B,c=[(41,(57,60,65)),(38,(57,62,65)),(46,(58,62,65)),(36,(58,60,64)),(41,(57,60,65)),(45,(57,60,64)),(46,(58,61,65)),(36,(58,60,64))][j%8]
        mel=[((0,81),(2,84)),((0,81),(1.5,79),(2,77)),((0,74),(1,77),(2,82)),((0,81),(2,79)),((0,81),(1,84),(2,89)),((0,88),(2,84)),((0,85),(1,82),(2,77)),((0,79),)][j%8]
        P(ub(B),t,.5); [P(ep(q),t+k*b,.1,-.3+.3*z) for k in(1,2) for z,q in enumerate(c)]; [P(box(m),t+k*b,.27,.25) for k,m in mel]; [M_(bow(q+12 if z<1 else q,1.8,1800,0),t,.045) for z,q in enumerate(c)]; [K(brush(),t+k*b-.05,.2,.3) for k in(1,2)]
    elif mo=='mystery':
        B,c=[(38,(65,69,72)),(46,(65,69,74)),(43,(65,70,74)),(36,(64,67,72))][j%4]; a=[c[0]+12,c[1]+12,c[2]+12] if j%2==0 else [c[2]+12,c[1]+12,c[0]+12]
        P(ub(B),t,.32); [P(box(m),t+k*b,.22-.03*k,.4*(k-1)) for k,m in enumerate(a)]; [M_(bow(q-12,1.8,900,0),t,.05) for q in c]
        if j%4==3: P(box(c[0]+24),t+2.5*b,.12,.5)
    else:
        B,c=[(38,(57,62,65)),(43,(58,62,67)),(39,(58,63,67)),(45,(57,61,64))][j%4]; mel=[((0,65),(2,69)),((0,67),(1.5,65),(2,62)),((0,63),(1,67),(2,70)),((0,69),(1,64),(2,61))][j%4]
        [P(stac(B+12*(k>0)),t+k*b,.36-.1*(k>0),-.2) for k in range(3)]; [M_(bow(q,1.8,1500,1),t,.06) for q in c]; [P(box(m),t+k*b,.2,.3) for k,m in mel]; K(frame(0),t,.3); K(frame(0),t+2*b,.14)
def monk(t,j,i,mo,last):
    e=.34
    if mo=='hopeful':
        B,c=[(43,(55,59,62)),(42,(57,62,66)),(40,(55,59,64)),(36,(55,60,64))][j%4]; a=[B+12,c[0],c[1],c[2],c[1]+12,c[2]]
        [P(lute(m),t+k*e,.34-.1*(k%3>0),.4*np.sin(k*2.1)) for k,m in enumerate(a)]; [M_(bow(q,2.04,1500,0),t,.05) for q in c]; M_(_monks(B+12,2.04),t,.06)
        for k,m,d in [((0,74,1.),(3,71,1.)),((0,69,1.4),(5,71,.4)),((0,67,.7),(2,69,.4),(3,71,1.)),((0,72,.7),(2,71,.4),(3,67,1.))][j%4]: P(flute(m,d),t+k*e,.16,-.2)
        if j%8!=7: K(frame(0),t,.26); K(frame(1),t+4*e,.1,.3)
    elif mo=='mystery':
        c=[(52,55,59),(53,57,60),(52,55,59),(50,53,57)][j%4]; [P(lute(m),t+k*e,.3-.08*(k%3>0),.4*np.sin(k*1.7)) for k,m in enumerate((c[0]-12,c[1],c[2],c[0]+12,c[2],c[1]))]
        M_(_monks(40,2.04),t,.09); M_(_monks(47,2.04),t,.05)
        if (j//4)%2==1 or j<4:
            for k,m,d in [((0,71,1.9),),((0,72,.7),(2,71,.4),(3,69,1.)),((0,67,1.),(3,69,.4),(4,67,.6)),((0,65,1.),(3,64,1.1))][j%4]: P(flute(m,d),t+k*e,.13,.25)
    else:
        r=[0,1,0,-2][j%4]; c=[(52,55,59),(53,57,60),(52,55,59),(50,53,58)][j%4]
        for k,m in enumerate((40,47,52,53,52,47,40,47,55,53,52,47)): P(harpsi(m+(r if m in(40,47,52) else 0)),t+k*e/2,.2 if k%6==0 else .11,.35*(-1)**k)
        [M_(_monks(q-12,2.04),t,.075) for q in c]; M_(_monks(40+r,2.04),t,.09)
        [K(frame(0),t+k*e,g) for k,g in((0,.42),(3,.2),(4,.28))]; [K(frame(1),t+k*e,.08,.4) for k in(2,5)]
        if j%4==0: P(cbell(52),t,.16)
@cached
def cbell(m): n,t=tt_(4.); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((.5,.6,2.2),(1,1,1.6),(1.2,.7,1.1),(1.5,.4,.9),(2,.8,.8),(2.74,.4,.4),(4.1,.25,.2)))),.002,.8)
def raga(t,j,i,mo,last):
    b=.64; [P(tanp(m),t+k*b,.14,.5*(-1)**k) for k,m in enumerate((45,50,50,38))]
    if mo=='hopeful':
        ph=[((0,62,0),(.5,64,0),(1,66,0),(1.5,69,0),(2,71,2),(3,69,0),(3.5,66,0)),((0,67,1),(1,66,0),(1.5,64,0),(2,62,0),(3,57,0),(3.5,59,0)),((0,74,2),(1,71,0),(1.5,69,0),(2,71,2),(3,66,0),(3.5,69,0)),((0,64,2),(1,66,0),(1.5,64,0),(2,62,0),(3,62,0))][j%4]
        [P(sitar(m,1.3,bd),t+k*b,.24,-.25) for k,m,bd in ph]; [M_(bow(q,2.56,1500,0),t,.05) for q in[(50,57,66),(55,59,62),(50,57,66),(52,57,61)][j%4]]
        [K(tab(q),t+k*b/2,g,.15) for k,q,g in((0,'ge',.34),(0,'na',.2),(1,'t',.1),(2,'na',.2),(3,'t',.1),(4,'na',.16),(5,'t',.12),(6,'ge',.26),(7,'na',.18))]
        if j%2==0: P(box(98),t+2*b,.05,.6)
    elif mo=='mystery':
        ph=[((0,62,1),(2.5,63,0),(3,62,0)),((0,66,3),(2,67,1),(3,66,1)),((0,69,2),(1.5,70,1),(2,69,0)),((0,66,1),(1,63,0),(1.5,62,1))][j%4]
        [P(sitar(m,2.,bd),t+k*b,.26,-.2) for k,m,bd in ph]
        if j%4==0: P(bowl(62),t,.2,.3)
        if j%4==2: P(bowl(57),t,.16,-.4)
        if j>=4: [K(tab(q),t+k*b/2,g,.15) for k,q,g in((0,'ge',.2),(3,'t',.08),(4,'na',.12),(7,'t',.08))]
    else:
        r=[0,0,0,1][j%4]; [P(sitar(m+(r if z%2 else 0),.7,0),t+z*b/2,.2 if z%4 else .27,.25*(-1)**z) for z,m in enumerate((50,57,62,57,51 if r else 50,57,63 if r else 65,62))]
        [M_(bow(q,2.56,1200,1),t,.07) for q in(38,50,58 if r else 57)]; [K(tab(q),t+k*b/4,g,.15) for k,q,g in((0,'ge',.42),(0,'na',.2),(2,'t',.12),(3,'t',.12),(4,'na',.2),(6,'ge',.3),(8,'ge',.36),(10,'na',.2),(11,'t',.12),(12,'na',.2),(14,'t',.14),(15,'t',.14))]; K(timp(38),t,.3)
def chase(t,j,i,mo,last):
    e=.21; r=[(36,(60,63,67)),(36,(60,63,67)),(44,(60,63,68)),(43,(59,62,67))][j%4]
    if mo=='hopeful':
        r=[(39,(58,63,67)),(46,(58,62,65)),(36,(60,63,67)),(44,(60,63,68))][j%4]
        [P(stac(m),t+k*e,.22 if k in(0,2,4) else .13,.4*np.sin(k*2)) for k,m in enumerate((r[1][0],r[1][1],r[1][2],r[1][1],r[1][0]+12,r[1][2],r[1][1]))]; [M_(bow(q,1.47,2200,0),t,.055) for q in r[1]]; P(ub(r[0]),t,.4); P(ub(r[0]),t+4*e,.25)
        if j%2==0: M_(brass([70,72,67,68][(j//2)%4],2.6),t,.17,-.1)
        if j%8!=7: K(timp(r[0]),t,.32); K(tab('t'),t+2*e,.12,.3); K(tab('t'),t+4*e,.16,.3)
    elif mo=='mystery':
        [P(stac(m),t+k*e,.16,.5*(-1)**k) for k,m in((0,r[0]+12),(2,r[1][0]),(4,r[1][1]))]; [M_(bow(q+12,1.47,1300,0),t,.03) for q in r[1]]; P(ub(r[0]),t,.3)
        if j%8==0 and not last: ther([(1.47,79),(1.47,75),(2.2,77),(.74,74),(2.9,72)],t,.07)
    else:
        for k,q in enumerate((0,0,7,0,12,8,7)): m=r[0]+q; P(stac(m),t+k*e,.36 if k in(0,2,4) else .2,-.25); P(stac(m+12),t+k*e,.2 if k in(0,2,4) else .1,.3)
        [M_(bow(q,1.47,1700,1),t,.05) for q in r[1]]; K(timp(r[0]),t,.44); K(timp(r[0]),t+4*e,.26)
        if j%4==3: K(timp(r[0]),t+5*e,.2); K(timp(r[0]),t+6*e,.28); M_(brass(43,1.47),t,.2)
        if j%4==0 and j: M_(brass(48,1.4),t,.16)
@cached
def acc(m,d):  # accordion: three reeds a little apart, bellows swell
    n,t=tt_(d); f=f0(m); o=[]
    for c in(0,1): o.append(sum(np.sin(2*np.pi*f*2**(q/1200)*h*t+h*q+c)*h**-.8*np.exp(-(h*f/4200)**2)*(1.25 if h%2 else .8) for q in((-7,0,8)if c else(-9,1,6)) for h in range(1,13) if h*f<9000))
    return norm(np.stack(o,1))*(np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)*(.75+.25*np.sin(np.pi*np.minimum(1,t/d))))[:,None]
@cached
def pno(m): n,t=tt_(1.6); f=f0(m); return cut(norm(sum(h**-1.1*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-t*(1.6+.9*h)) for h in range(1,11) if h*f<9000)+.12*filt(R2.normal(size=n),[600,3000],'band')*np.exp(-t/.008)),.001,.2)
@cached
def vio(m,d,sl=0):  # one violin, slides into the note from sl semitones away
    n,t=tt_(d); w=np.cumsum(f0(m+sl*np.exp(-t/.05)+.16*np.minimum(1,t/.35)*np.sin(2*np.pi*5.7*t)))/SR; x=2*(w%1)-1; return cut(norm(filt(filt(x,[260,3400],'band')+.5*filt(x,[2300,3300],'band')+.05*R2.normal(size=n),5200,'low')),.05,.12)
@cached
def cast(): n,t=tt_(.1); return cut(norm(filt(R2.normal(size=n),[1400,4200],'band')*np.exp(-t/.009)+.6*np.sin(2*np.pi*1750*t)*np.exp(-t/.012)),.0005,.02)
def tango(t,j,i,mo,last):
    b=.5
    if mo=='hopeful':
        B,c=[(46,(58,62,65)),(45,(57,60,65)),(43,(58,62,67)),(39,(58,63,67)),(46,(58,62,65)),(48,(60,63,67)),(41,(57,60,65)),(46,(58,62,65))][j%8]
        mel=[((0,74,.7),(1.5,72,.25),(2,70,.45),(3,77,.45)),((0,75,.7),(1.5,74,.25),(2,72,.9)),((0,74,.45),(1,70,.45),(2,67,.45),(3,70,.45)),((0,72,.7),(1.5,70,.25),(2,67,.9)),((0,74,.7),(1.5,72,.25),(2,70,.45),(3,77,.45)),((0,79,.7),(1.5,77,.25),(2,75,.9)),((0,74,.45),(1,72,.45),(2,69,.45),(3,72,.45)),((0,70,1.6),)][j%8]
        [P(ub(B+q),t+k*b,g) for k,q,g in((0,0,.5),(1.5,7,.3),(2,12,.34),(3,7,.32))]; [P(pno(q),t+k*b,.1,.3) for k in(1,3) for q in c]; [M_(acc(m,d),t+k*b,.12,-.15) for k,m,d in mel]; [K(cast(),t+k*b,g,.35) for k,g in((0,.1),(1.5,.09),(2,.07),(3,.1))]
        if j>=4: [P(vio(m-3 if (m-3)%12 in(7,10,0,2,3,5,9) else m-4,d),t+k*b,.06,.3) for k,m,d in mel]
    elif mo=='mystery':
        B,c=[(43,(58,62,67)),(39,(58,63,67)),(36,(60,63,67)),(38,(57,60,66))][j%4]
        P(ub(B),t,.42); P(ub(B+7 if j%4!=3 else B+4),t+1.5*b,.24); P(ub(B+12),t+3*b,.2); [M_(acc(q,1.95),t,.045) for q in c]
        [P(pno(m),t+k*b,.12,.35*(-1)**k) for k,m in enumerate((c[0]+12,c[1]+12,c[2]+12,c[1]+12))]
        if (j//4)%2==0: P(vio(*[(74,1.7,-1),(75,1.7,-2),(72,1.7,1),(69,1.7,-1)][j%4]),t+.1,.1,-.25)
        if j%2: K(cast(),t+3*b,.09,.4); K(cast(),t+3.5*b,.07,.4)
    else:
        B,c=[(43,(58,62,67)),(42,(57,62,66)),(36,(60,63,67)),(38,(57,60,66))][j%4]; r=[(0,0,.55),(1.5,0,.45),(3,12,.42)]
        [P(ub(B+q),t+k*b,g) for k,q,g in r]; [P(stac(B+q),t+k*b,g*.55,-.2) for k,q,g in r]; [M_(acc(q,.2),t+k*b,.1 if k in(0,1.5,3) else .05,.1) for k in(0,1.5,3,3.5) for q in c]
        run=[(67,69,70,72,74,72,70,69),(66,69,72,74,75,74,72,69),(67,70,72,75,79,75,72,70),(66,69,72,74,78,74,72,69)][j%4]; [P(pno(m),t+k*b/2,.17 if k in(0,3,6) else .09,.4*(-1)**k) for k,m in enumerate(run)]
        [K(cast(),t+k*b,.12,.35) for k in(0,1.5,3)]; K(timp(B),t,.34); K(timp(B),t+3*b,.18)
        if j%2==0: P(vio([79,82][(j//2)%2],1.5,-2),t,.11,.25)
# ----
# savanna: 12 quick beats to the bar, drums lead
@cached
def kora(m): x=norm(ks_(f0(m),1.5,.9,.9965)); return cut(norm(x+.18*ks_(f0(m+12),1.5,1.,.99)/1.5),.001,.2)
@cached
def bala(m): n,t=tt_(.7); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.16)+.32*np.sin(3.98*w)*np.exp(-t/.045)+.12*np.sin(9.2*w)*np.exp(-t/.015)+.06*np.sign(np.sin(w))*np.exp(-t/.1)+.12*R2.normal(size=n)*np.exp(-t/.003)),.0005,.1)
@cached
def talk(a,b,d):  # talking drum: the pitch is squeezed from a to b (Hz)
    n,t=tt_(d+.12); u=np.minimum(1,t/d); f=a+(b-a)*u*u*(3-2*u); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)*np.exp(-t/(d*.8))+.3*np.sin(1.6*w)*np.exp(-t/.06)+.3*filt(R2.normal(size=n),[400,3000],'band')*np.exp(-t/.008)),.0008,.05)
@cached
def djem(k):
    if k==0: n,t=tt_(.5); return cut(norm(np.sin(2*np.pi*(66*t+1.3*(1-np.exp(-30*t))))*np.exp(-t/.16)+.25*filt(R2.normal(size=n),900,'low')*np.exp(-t/.015)),.001)
    n,t=tt_(.22); return cut(norm(filt(R2.normal(size=n),[900,6500],'band')*np.exp(-t/(.03 if k==2 else .016))+(.9 if k==1 else .3)*np.sin(2*np.pi*(330 if k==1 else 520)*t)*np.exp(-t/.05)),.0005,.04)
@cached
def shk(): n,t=tt_(.11); return norm(filt(R2.normal(size=n),[4500,11000],'band')*np.sin(np.pi*np.minimum(1,t/.11))**1.5)
@cached
def gank(k): n,t=tt_(.5); f=(740,1108)[k]; return cut(norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,.12),(1.51,.5,.08),(2.7,.3,.04)))),.0008,.1)
@cached
def vox(m,d):  # a few voices on "oh"
    n,t=tt_(d); x=0
    for c,p,v in((-.08,.1,4.7),(0,.5,5.2),(.07,.8,4.9)): w=np.cumsum(f0(m+c)*(1+.005*np.sin(2*np.pi*v*t+p*6)*np.minimum(1,t/.4)))/SR; x=x+2*((w+p)%1)-1
    y=sum(a*filt(x,[f*.88,f*1.12],'band',1) for f,a in((450,1.),(830,.7),(2700,.12)))+.25*filt(x,600,'low'); return cut(norm(y),.09,.22)
def savanna(t,j,i,mo,last):
    b=.2
    if mo=='hopeful':
        B,c=[(45,(57,61,64,69)),(50,(57,62,66,69)),(43,(55,59,62,67)),(45,(57,61,64,69))][j%4]
        [P(ub(B+q),t+k*b,g) for k,q,g in((0,0,.46),(5,7,.24),(6,12 if B<48 else 0,.32),(9,7,.24))]
        ar=[(0,2,1,3,2,1,0,3,2,1,2,3),(0,1,2,1,3,2,0,1,3,2,3,1)][j%2]; [P(kora(c[q]+12*(k%4==3)),t+k*b,.12 if k%3==0 else .075,.35*(-1)**k) for k,q in enumerate(ar)]
        mel=[((0,76),(2,78),(3,76),(5,73),(6,71),(8,73)),((0,74),(3,78),(5,76),(6,74),(9,69)),((0,71),(2,74),(3,79),(6,78),(8,76),(9,74)),((0,73),(3,76),(6,69),)][j%4]
        if j>=2: [P(bala(m),t+k*b,.13,-.3) for k,m in mel]
        if j%4==3: [M_(vox(m,1.3),t+6*b,.055,.2) for m in(57,64,69)]
        [K(djem(q),t+k*b,g,-.1) for k,q,g in((0,0,.34),(3,1,.12),(4,1,.09),(6,0,.26),(8,2,.12),(10,1,.12),(11,1,.09))]; [K(shk(),t+k*b,.05 if k%3 else .085,.4) for k in range(12)]; [K(gank(k in(0,7)),t+k*b,.032,.5) for k in(0,2,4,5,7,9,11)]
    elif mo=='mystery':
        B,c=[(42,(54,61,66,69)),(42,(54,61,64,69)),(38,(54,57,62,69)),(40,(56,59,64,68))][j%4]
        P(ub(B),t,.42); P(ub(B+7),t+6*b,.2); [P(kora(c[q]+(12 if k>5 else 0)),t+k*b,.125,.4*(-1)**k) for k,q in((0,0),(2,1),(3,2),(5,3),(7,1),(9,2))]
        [M_(vox(m,2.2),t,.034,-.2) for m in(c[0],c[2])]
        if j%2: P(flute([73,69,66,71][(j//2)%4],1.3),t+4*b,.05,.3); K(talk(150,215,.24),t+9*b,.09,-.4)
        [K(shk(),t+k*b,.05,.4) for k in(0,3,6,9)]; K(djem(0),t,.22)
    else:
        B,c=[(42,(54,61,66)),(42,(54,61,66)),(43,(55,62,67)),(41,(53,60,65))][j%4]
        [P(ub(B+q),t+k*b,g) for k,q,g in((0,0,.5),(3,0,.3),(5,0,.34),(8,12,.3),(10,0,.34))]; [P(stac(B+12),t+k*b,.14 if k in(0,5,8) else .07,-.2) for k in(0,2,3,5,6,8,9,11)]
        [K(djem(q),t+k*b,g,-.1) for k,q,g in((0,0,.46),(2,1,.13),(3,2,.17),(5,0,.36),(7,1,.14),(8,2,.18),(10,0,.32),(11,1,.14))]; K(talk(130,250,.2),t+3*b,.16,-.45); K(talk(260,140,.26),t+(9 if j%2 else 6)*b,.16,.45)
        [K(shk(),t+k*b,.075,.4) for k in range(0,12,1)]; [P(bala(c[q]+12),t+k*b,.1,.3) for k,q in((0,0),(1,2),(3,1),(6,2),(7,0),(9,1))]
        if j%2: [M_(brass(m,1.),t+6*b,.05,.1) for m in(c[0],c[1])]
        else: [M_(vox(m,.9),t,.06,-.1) for m in(c[0],c[0]+12)]
BAR=dict(savanna=2.4,tango=2.0,waltz=1.8,monk=2.04,raga=2.56,chase=1.47)
END=dict(savanna=((45,57,61,64,69),kora),tango=((43,55,58,62,67),pno),waltz=((41,57,60,65,77),box),monk=((40,52,56,59,64),lute),raga=((38,50,57,62,66),lambda m:sitar(m,2.,1)),chase=((36,48,60,63,67),stac))
def play(style):
    bar=BAR[style]; n=int((D-1.9)/bar); tend=n*bar; mood=None; j=0
    for i in range(n):
        t=i*bar; mo=[m['mood'] for m in PJ['music'] if m['from']<=t+bar*.4][-1]
        j=0 if mo!=mood else j+1; mood=mo; globals()[style](t,j,i,mo,i>n-6)
    ms,ins=END[style]; [P(ins(m),tend+.04*k,.3) for k,m in enumerate(ms)]; [M_(bow(m,D-tend-.7,1500,0),tend,.06) for m in ms[1:4]]
    if style=='chase': K(timp(36),tend,.5)
    plk[:]=filt(plk,dict(savanna=5200,tango=4600,monk=3200,raga=3000,waltz=6000,chase=5000)[style],'low',1)  # take the edge off, a voice speaks over it
    print('score',style,n,'bars of',bar,'s, last chord at %.1f of %.1f'%(tend,D))
