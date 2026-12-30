"""Fourteen scores that do not resemble each other. audio.py runs this file when script.json has "score": "waltz" | "monk" | "raga" | "chase" | "tango" | "savanna" | "abyss" | "quark" | "aksak" | "norse".
One steady pulse runs from the first bar to the last; the mood of each section (mystery = calm, tense = dark, hopeful = warm) decides what is played on it.
waltz: music box, electric piano, brushes, 3/4 in F      monk: lute, harpsichord, flute, low choir, frame drum, bells, 6/8 in E phrygian
raga: sitar, tanpura drone, tabla, singing bowl, 4/4 in D  chase: biting low strings, timpani, brass, theremin, 7/8 in C minor
tango: accordion, violin, piano, plucked bass, castanets, 3-3-2 beat in G minor / B flat
savanna: kora, balafon, talking drum, djembe, shaker, bell, voices, 12/8 in A mixolydian / F# minor
abyss: clay flute, harp, slit log drum, conch, whale song, slow 5/4 in B dorian
quark: glass bells and soft synth plucks in groups of 3+3+3+3+4 with echoes, sub bass, small clicks, wide synth chords, 4/4 in B flat minor / D flat
aksak: hammered dulcimer, clarinet, oud, goblet drum, ticking clock, low strings, 9/8 counted 2+2+2+3 in F sharp hijaz / B minor
orrery: toy piano, electric wave with slides (ondes), stopped organ pipes, tine piano, wooden escapement, sub bell, 15/16 as 3+3+2+3+2+2, chords a major third apart (E, C, G sharp) / E lydian (clip 31)
lament: duduk, hurdy-gurdy drone, bowed psaltery, one child humming, deep bell, goatskin drum and sand, slow 12/8 as 3+2+2+3+2 in G with a flat second / B flat (clip 30)
jade: bending zither, two-string fiddle, bamboo flute, pear lute, bronze bells, hide drum, wooden fish, small gong, slow 4/4 in five notes, C minor / E flat (clip 25)
iron: solo cello, bowed saw, felt piano, tuba, struck iron rails, slow 5/4 as 3+2 in B minor / D (clip 23)
khonsu: reed flute, qanun, double clarinet, snared frame drum, sistrum, backwards piano, slow 7/4 as 4+3 in G sharp hijaz / E (clip 22)
helheim: glass harmonica, bass clarinet, far women's voices, ice bells, bowed double bass, ribs and heartbeat, 11/8 as 3+3+3+2 in F minor / A flat (clip 21)
titan: bronze metallophone, solo cello, church organ, gong, anvil and stone knocks, slow 6/4 in E flat minor (clip 20)
norse: folk fiddle with drone, jaw harp, kantele, horsehair lyre, humming men, war horn, stomps and claps, 10/8 counted 3+3+2+2 in C sharp dorian / E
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
# ----
# abyss: slow 5/4 under water; clay flute, harp, slit log drum, conch, whale song
@cached
def ocar(m,d): n,t=tt_(d); f=f0(m)*(1-.03*np.exp(-t/.03)+.005*np.minimum(1,t/.6)*np.sin(2*np.pi*4.3*t)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)+.07*np.sin(2*w)+.05*np.sin(3*w)+.5*filt(R2.normal(size=n),[f0(m)*.9,f0(m)*1.7],'band')*(.25+np.exp(-t/.05))),.06,.22)
@cached
def harp(m): x=norm(ks_(f0(m),2.6,.32,.9985)); n,t=tt_(2.6); return cut(norm(x+.35*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.9)),.003,.6)
@cached
def logd(m): n,t=tt_(.5); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.11)+.4*np.sin(2.73*w)*np.exp(-t/.03)+.25*filt(R2.normal(size=n),[500,2600],'band')*np.exp(-t/.006)),.0008,.08)
@cached
def conch(m,d): n,t=tt_(d); f=f0(m)*(1-.06*np.exp(-t/.18)+.004*np.sin(2*np.pi*4*t)); w=2*np.pi*np.cumsum(f)/SR; b=np.minimum(1,t/.5); return cut(norm(sum(np.sin(h*w)*np.exp(-h*(1.05-.45*b)) for h in range(1,8))),.18,.6)
@cached
def whale(k):  # one long call, k picks the curve; ends on b or f sharp
    c=[((0,47),(.5,54),(1.3,59),(2.2,54)),((0,66),(.5,59),(1.4,61),(2.4,59)),((0,54),(.9,59),(1.5,66),(2.6,59))][k]; n,t=tt_(c[-1][0]+.5); w=2*np.pi*np.cumsum(f0(np.interp(t,[a for a,_ in c],[b for _,b in c])+.12*np.sin(2*np.pi*6*t)))/SR; return cut(norm(np.sin(w)+.3*np.sin(2*w)+.1*np.sin(3*w)),.25,.6)
@cached
def dropl(k): n,t=tt_(.2); return cut(norm(np.sin(2*np.pi*((520,700,930)[k]*t+(520,700,930)[k]*3*t*t))*np.exp(-t/.035)),.001,.04)
def abyss(t,j,i,mo,last):
    b=.62
    if mo=='hopeful':
        B,c=[(35,(54,59,62,66)),(40,(56,59,64,68)),(38,(54,57,62,66)),(33,(57,61,64,69))][j%4]
        P(ub(B),t,.46); P(ub(B+7),t+3*b,.28); P(ub(B+12),t+4*b,.18)
        [P(harp(c[q]+(12 if k>5 else 0)),t+k*b/2,.17 if k in(0,6) else .115,.4*np.sin(k*1.3)) for k,q in enumerate((0,1,2,3,2,1,0,2,3,1))]
        mel=[((0,78,1.7),(3,76,.55),(4,74,.6)),((0,76,1.1),(2,80,.55),(3,78,1.2)),((0,74,1.7),(3,73,.55),(4,71,.6)),((0,73,1.1),(2,76,.55),(3,69,1.2))][j%4]
        if j>=1: [P(ocar(m,d),t+k*b,.15,-.2) for k,m,d in mel]
        [M_(bow(q,3.1,1200,0),t,.038) for q in c[:3]]; [K(logd(m),t+k*b,g,-.15) for k,m,g in((0,47,.24),(1.5,54,.13),(3,47,.2),(4,54,.14),(4.5,54,.08))]; [K(shk(),t+k*b/2,.032,.45) for k in range(10)]; K(djem(0),t,.24); K(djem(0),t+3*b,.16)
    elif mo=='mystery':
        B,c=[(35,(54,59,62)),(35,(54,57,61)),(31,(55,59,62)),(30,(54,57,61))][j%4]
        P(ub(B if B>31 else B+12),t,.36); [M_(bow(q,3.1,800,0),t,.045) for q in c]; [P(harp(m),t+k*b,.14,.45*(1-2*(int(k)%2))) for k,m in((0,c[0]),(1,c[1]),(2,c[2]),(3.5,c[1]+12))]
        if j%4==1: M_(whale((j//4)%3),t+.3,.055,.35*(-1)**(j//4))
        if j%2==0: P(ocar(*[(74,2.2),(78,2.2),(71,2.2)][(j//2)%3]),t+2*b,.085,-.3)
        P(dropl(j%3),t+4.4*b,.06,.5); K(logd(42),t,.12); K(logd(47),t+3*b,.08,.2)
    else:
        B,c=[(35,(54,59,62)),(36,(55,60,64)),(35,(54,59,62)),(33,(52,57,61))][j%4]
        [P(ub(B+q),t+k*b,g) for k,q,g in((0,0,.5),(1.5,0,.34),(3,0,.44),(4,7,.28))]; [P(stac(B+12+(12 if k in(3,8) else 0)),t+k*b/2,.15 if k in(0,3,6) else .08,-.2) for k in range(10)]
        [K(logd(m),t+k*b/2,g,.25) for k,m,g in((0,42,.3),(1,54,.1),(3,47,.22),(5,54,.12),(6,42,.28),(8,47,.2),(9,54,.13))]; K(timp(B+12),t,.36); K(timp(B+12),t+3*b,.24)
        if j%2==0: M_(conch(c[0],1.7),t,.13,-.1); M_(conch(c[1],1.3),t+3*b,.1,.15)
        [M_(bow(q,3.1,1500,1),t,.05) for q in c]
@cached
def glas(m): n,t=tt_(1.6); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w+2.1*np.exp(-t/.09)*np.sin(3.5*w))*np.exp(-t/.42)+.18*np.sin(2.0*w)*np.exp(-t/.2)),.002,.3)
@cached
def spl(m): n,t=tt_(.5); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*c*h*t+h)*h**-1.0*np.exp(-t*(5+3.2*h)) for c in(.997,1.003) for h in range(1,14) if h*f<9000)),.003,.08)
@cached
def subb(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)+.28*np.sin(2*w)+.1*np.sin(3*w))*np.minimum(1,.35+t/.22),.012,.09)
@cached
def spad(m,d):  # wide soft saws
    n,t=tt_(d); u=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.45); o=[sum(np.sin(2*np.pi*f0(m+c)*h*t+h*7*c+q)/h*np.exp(-h*.34) for c in(-.09,.03,.08) for h in range(1,9)) for q in(0,1.7)]; return np.stack([norm(x)*u for x in o],1)
@cached
def clik(k): n,t=tt_(.05); return cut(norm(np.sin(2*np.pi*(1900,2700,1300)[k]*t)*np.exp(-t/.006)+.5*filt(R2.normal(size=n),[2500,8000],'band')*np.exp(-t/.004)),.0005,.01)
@cached
def kik(): n,t=tt_(.32); f=48+95*np.exp(-t/.022); return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.1)),.002,.05)
@cached
def lead(m,d): n,t=tt_(d); f=f0(m)*(1+.007*np.minimum(1,t/.4)*np.sin(2*np.pi*5.1*t)-.02*np.exp(-t/.04)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)+.33*np.sin(3*w)+.12*np.sin(5*w)+.3*np.sin(2.004*w)),.05,.25)
def quark(t,j,i,mo,last):
    s=2.144/16; hit=(0,3,6,9,12)
    def echo(x,k,g,p): [P(x,t+k*s+q*3*s,g*(.42**q),p*(-1)**q) for q in range(3)]
    if mo=='hopeful':
        B,c=[(42,(54,58,61,65)),(37,(53,56,61,65)),(44,(51,56,60,63)),(34,(53,58,61,65))][j%4]
        [K(subb(B,d*s*.92),t+k*s,g) for k,d,g in((0,3,.3),(3,3,.2),(6,3,.24),(9,3,.18),(12,4,.26))]; [P(spl(c[(k*3+k//4)%4]+12),t+k*s,.13 if k in hit else .07,.45*np.sin(k*.9)) for k in range(16)]
        mel=[((0,77,6),(6,73,3),(9,75,7)),((0,72,6),(6,73,3),(9,68,7)),((0,75,6),(6,72,3),(9,68,7)),((0,70,3),(3,73,3),(6,77,10))][j%4]
        if j>=1: [P(lead(m,d*s),t+k*s,.075,-.15) for k,m,d in mel]
        [echo(glas(c[q]+24),k,.055,.4) for k,q in((0,3),(7,1))]; [M_(spad(m,2.144),t,.03) for m in c]; K(kik(),t,.3); K(kik(),t+6*s,.2); K(kik(),t+12*s,.24); [K(clik(k%3),t+k*s,.035 if k%2 else .06,.35*(-1)**k) for k in range(16)]
    elif mo=='mystery':
        B,c=[(34,(53,58,61,60)),(42,(54,58,65,60)),(39,(51,54,58,65)),(42,(54,58,61,68))][j%4]
        K(subb(B,1.9),t,.24); [M_(spad(m,2.144),t,.036) for m in c[:3]]; [echo(glas(m+12),k,g,p) for k,m,g,p in((0,c[0],.095,-.3),(3,c[1],.075,.2),(6,c[2],.085,.35),(9,c[3],.075,-.2),(12,c[1],.06,0))]
        [K(clik((k+j)%3),t+k*s,.05,.5*np.sin(k+j)) for k in((2,5,11,14) if j%2 else (1,4,7,13))]; K(kik(),t,.16)
    else:
        B,c=[(34,(53,58,61)),(35,(54,59,63)),(34,(53,58,61)),(41,(53,57,63))][j%4]
        [K(subb(B+(12 if k in(9,14) else 0),s*1.5),t+k*s,.3 if k in hit else .15) for k in(0,2,3,5,6,8,9,11,12,14)]; [P(spl(c[k%3]+(12 if k%4==3 else 0)),t+k*s,.15 if k in hit else .075,.4*(-1)**k) for k in range(16)]
        [M_(spad(m,2.144),t,.036) for m in c]; [K(kik(),t+k*s,.34 if k==0 else .24) for k in(0,6,12)]; [K(clik(1),t+k*s,.06,.3) for k in hit]
        if j%2==1: echo(glas(c[2]+24),6,.06,.5); echo(glas(c[1]+24),12,.05,-.5)
@cached
def sant(m):  # hammered dulcimer, pairs of strings a little apart
    n,t=tt_(1.9); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*c*h*(1+.0004*h*h)*t+h)*h**-.9*np.exp(-t*(1.5+1.1*h)) for c in(.9985,1.0017) for h in range(1,12) if h*f<9000)+.25*filt(R2.normal(size=n),[1800,6000],'band')*np.exp(-t/.005)),.001,.2)
@cached
def clar(m,d):
    n,t=tt_(d); f=f0(m)*(1-.03*np.exp(-t/.05)+.006*np.minimum(1,t/.4)*np.sin(2*np.pi*5.3*t)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)+.42*np.sin(3*w)+.2*np.sin(5*w)+.08*np.sin(2*w)+.07*np.sin(7*w)),.05,.13)
@cached
def darb(k):
    if k==0: n,t=tt_(.5); f=88+55*np.exp(-t/.025); return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.14)+.2*filt(R2.normal(size=n),900,'low')*np.exp(-t/.012)),.001)
    n,t=tt_(.16); return cut(norm(filt(R2.normal(size=n),[1500,6500],'band')*np.exp(-t/(.018 if k==1 else .009))+.5*np.sin(2*np.pi*(410 if k==1 else 620)*t)*np.exp(-t/.03)),.0006,.03)
@cached
def ticw(k): n,t=tt_(.06); return cut(norm(np.sin(2*np.pi*(2350,1750)[k]*t)*np.exp(-t/.008)+.4*filt(R2.normal(size=n),[3000,8000],'band')*np.exp(-t/.003)),.0005,.01)
def aksak(t,j,i,mo,last):
    e=.24; hit=(0,2,4,6)
    [K(ticw(k%2),t+q*e,.05,.4*(-1)**k) for k,q in enumerate(hit)]
    if mo=='hopeful':
        B,c=[(35,(59,62,66,71)),(43,(59,62,67,71)),(38,(57,62,66,69)),(42,(58,61,66,70))][j%4]
        [P(ub(B+a),t+q*e,g) for q,a,g in((0,0,.42),(4,7,.26),(6,12,.24))]; [P(sant(c[(0,1,2,3,2,1,0,2,3)[q]]),t+q*e,.16 if q in hit else .085,.42*np.sin(q*1.2)) for q in range(9)]
        mel=[((0,78,3.6),(4,76,1.8),(6,74,2.7)),((0,79,1.8),(2,78,1.8),(4,76,1.8),(6,74,2.7)),((0,73,1.8),(2,74,1.8),(4,76,1.8),(6,78,2.7)),((0,76,1.8),(2,74,1.8),(4,73,1.8),(6,70,2.7))][j%4]
        if j>=1: [P(clar(m,d*e),t+q*e,.095,-.2) for q,m,d in mel]
        [M_(bow(m,2.3,1300,0),t,.034) for m in c[:3]]; [K(darb(k),t+q*e,g,.2) for q,k,g in((0,0,.32),(2,1,.13),(4,0,.2),(6,1,.17),(7,2,.07),(8,1,.12))]
    elif mo=='mystery':
        B,c=[(42,(54,61,66)),(42,(55,59,66)),(35,(54,59,62)),(42,(54,58,61))][j%4]
        P(ub(B),t,.34); [M_(bow(m,2.3,800,0),t,.044) for m in c]
        [P(sant(m+12),t+q*e,g,p) for q,m,g,p in((0,c[2],.12,-.35),(4,c[1],.09,.3),(6,c[0]+(1 if j%2 else 0),.1,-.1))]
        if j%2==0: [P(clar(m,d*e),t+q*e,.07,.2) for q,m,d in [((4,67,1.8),(6,66,2.7)),((4,70,1.8),(6,67,2.7)),((4,73,1.8),(6,70,2.7))][(j//2)%3]]
        K(darb(0),t,.17); K(darb(2),t+6*e,.06,.3)
    else:
        B,c=[(42,(54,58,61)),(43,(55,59,62)),(42,(54,58,61)),(40,(55,59,64))][j%4]
        [P(lute(B+a),t+q*e,g,-.15) for q,a,g in((0,0,.34),(1,0,.14),(2,12,.2),(3,0,.14),(4,0,.28),(5,1,.14),(6,4,.24),(7,1,.16),(8,0,.16))]; P(ub(B-12 if B>41 else B),t,.36)
        [P(sant(c[q%3]+12),t+q*e,.13 if q in hit else .06,.4*(-1)**q) for q in range(9)]
        [K(darb(k),t+q*e,g,.2) for q,k,g in((0,0,.4),(1,2,.09),(2,1,.2),(3,2,.09),(4,0,.3),(6,1,.24),(7,1,.14),(8,1,.18))]; K(timp(B),t,.24)
        [M_(bow(m,2.3,1500,1),t,.044) for m in c]
        if j%2==1: M_(brass(c[2],1.0),t+4*e,.06,.1)
@cached
def fid(m,d,sl=0):  # folk fiddle: rough bow, little vibrato, sympathetic strings that ring on
    n,t=tt_(d+.5); f=f0(m)*2**(-sl/12*np.exp(-t/.05))*(1+.0035*np.minimum(1,np.maximum(0,t-.15)/.3)*np.sin(2*np.pi*5.6*t)); p=np.cumsum(f)/SR; e=np.minimum(1,t/.05)*np.minimum(1,np.maximum(0,d+.06-t)/.1)
    s=(2*(p%1)-1)*(1+.18*filt(R2.normal(size=n),40,'low')*6)+.22*filt(R2.normal(size=n),[1500,5000],'band'); x=(filt(s,[380,640],'band')+.8*filt(s,[900,1500],'band')+.55*filt(s,[2300,3400],'band')+.35*filt(s,500,'low'))*e
    r=sum(np.sin(2*np.pi*f0(k)*t+k)*np.exp(-t/.5) for k in(61,68,73,76)); return cut(norm(norm(x)+.05*r*np.minimum(1,t/.2)),.01,.2)
@cached
def jawh(k,d=.42):  # jaw harp: one low reed, the mouth moves the loud partial
    n,t=tt_(d); u=t/d; F=(700,1100,1700,500)[k]+(900,-500,-900,1300)[k]*np.sin(np.pi*u/1.1); F0=69.3; x=sum(np.sin(2*np.pi*F0*h*t+.7*h)*(.12*np.exp(-h/9)+np.exp(-((F0*h-F)/170)**2)) for h in range(1,40)); return cut(norm(x*np.exp(-t/.2)+.15*R2.normal(size=n)*np.exp(-t/.004)),.002,.06)
@cached
def kant(m): x=norm(ks_(f0(m),2.4,1.,.9988)); n,t=tt_(2.4); return cut(norm(.6*filt(x,700,'high')+.45*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.8)+.2*np.sin(2*np.pi*f0(m)*2.003*t)*np.exp(-t/.4)),.001,.4)
@cached
def tagl(m,d):  # horsehair lyre, bowed: two rough strings a hair apart
    n,t=tt_(d); s=sum(2*((f0(m+c)*t+.3*c)%1)-1 for c in(-.06,.05)); s=np.tanh(2.2*filt(s,[150,2100],'band'))+.25*filt(R2.normal(size=n),[600,2400],'band'); return cut(norm(s*(.75+.25*np.sin(2*np.pi*7*t))),.03,.07)
@cached
def humm(m,d):  # men humming, mouths closed
    n,t=tt_(d+.6); o=[]
    for c in(0,1): o.append(sum(np.sin(h*2*np.pi*np.cumsum(f0(m+q)*(1+.003*np.sin(2*np.pi*(4.2+.4*k)*t+k*2+c)))/SR+k*h)*(1,.55,.2,.1,.05)[h-1] for k,q in enumerate((-.12,-.03,.05,.13)) for h in range(1,6)))
    x=np.stack(o,1); return norm(x)*(np.minimum(1,t/.35)*np.minimum(1,(d+.6-t)/.6))[:,None]
@cached
def lurh(m,d): n,t=tt_(d); f=f0(m)*2**(-2.2/12*np.exp(-t/.09)); w=2*np.pi*np.cumsum(f)/SR; b=np.minimum(1,t/.35)*(1-.4*t/d); return cut(norm(sum(np.sin(h*w+h)*np.exp(-h*(.95-.55*b)) for h in range(1,12))),.08,.3)
@cached
def stmp(k):  # 0 boots and the big drum, 1 hands, 2 rim
    if k==1: n,t=tt_(.25); return cut(norm(sum(np.roll(filt(R2.normal(size=n),[800,3200],'band')*np.exp(-t/.014),int(q*SR)) for q in(0,.008,.017,.026))),.0005,.05)
    if k==2: n,t=tt_(.12); return cut(norm(np.sin(2*np.pi*820*t)*np.exp(-t/.012)+.6*filt(R2.normal(size=n),[600,2600],'band')*np.exp(-t/.008)),.0005,.02)
    n,t=tt_(1.1); f=52+34*np.exp(-t/.03); return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.26)+.6*filt(R2.normal(size=n),[70,600],'band')*np.exp(-t/.04)),.001,.2)
def norse(t,j,i,mo,last):  # 10/8 counted 3+3+2+2, C sharp dorian / E
    e=.22; hit=(0,3,6,8)
    if mo=='hopeful':
        B,c=[(40,(56,59,64)),(35,(54,59,63)),(37,(56,61,64)),(33,(57,61,64))][j%4]
        mel=[((0,71,2.8),(3,73,1),(4,71,1),(5,68,1),(6,66,1.9),(8,64,1.9)),((0,66,2.8),(3,68,1.4),(4.5,66,1.4),(6,63,1.9),(8,59,1.9)),((0,64,1.9),(2,66,.9),(3,68,2.8),(6,71,1.9),(8,73,1.9)),((0,73,1.9),(2,71,.9),(3,69,1.4),(4.5,68,1.4),(6,66,1.9),(8,68,1.9))][j%4]
        [P(fid(m,d*e,1 if q==0 else 0),t+q*e,.15,-.15) for q,m,d in mel]; [P(fid(64 if B in(40,37,33) else 59,2.8*e if q<6 else 1.9*e),t+q*e,.045,-.3) for q in hit]
        [P(kant(c[(0,1,2,1,2,0,1,2,0,2)[q]]+12),t+q*e,.13 if q in hit else .07,.45) for q in range(10)]
        P(ub(B),t,.36); P(ub(B+7 if B<38 else B-5),t+6*e,.24); [M_(humm(m,2.1),t,.05) for m in c[:2]]
        K(stmp(0),t,.3); K(stmp(0),t+6*e,.2); K(stmp(1),t+3*e,.13,.2); K(stmp(1),t+8*e,.13,-.2)
    elif mo=='mystery':
        B,c=[(37,(49,56)),(37,(49,56)),(35,(47,54)),(33,(45,52))][j%4]
        [M_(humm(m,2.3),t,.075) for m in c]; [P(jawh((i+k)%4,.6),t+q*e,.10,.25) for k,q in enumerate((0,6) if j%2 else (0,))]
        [P(kant(m),t+q*e,.13,p) for q,m,p in(((3,73,-.4),(5,75,.3),(6,80,.0)),((3,76,.4),(8,73,-.3)),((2,71,-.3),(3,78,.3)),((3,75,.3),(6,73,-.4),(8,68,0)))[j%4]]
        if j%4 in(1,3): P(fid((68,64)[j%4//2],7*e),t+3*e,.06,-.4)
        P(ub(B),t,.26); K(stmp(0),t,.13); K(stmp(2),t+6*e,.05,.4)
    else:
        B,c=[(37,(49,56)),(37,(49,56)),(40,(52,59)),(35,(47,54))][j%4]
        R=[(0,0),(2,0),(3,3),(5,2),(6,0),(7,-2),(8,2),(9,3)]; [P(tagl(B+12+a,1.7*e if q in(0,3) else .85*e),t+q*e,.15 if q in hit else .09,-.25) for q,a in R]
        [P(jawh((q+i)%4,.3),t+q*e,.10 if q in hit else .05,.35) for q in range(10)]
        [K(stmp(0),t+q*e,g) for q,g in((0,.42),(3,.26),(6,.34),(8,.2))]; [K(stmp(1),t+q*e,g,.3*(-1)**q) for q,g in((4,.1),(8,.16),(9,.12))]; K(stmp(2),t+5*e,.08,.4)
        [M_(humm(m,2.1),t,.05) for m in c]; P(ub(B),t,.32)
        if j%4==1: M_(lurh(B+12,1.7),t+3*e,.10,.15)
        if j%4==3: [P(fid(m,d*e),t+q*e,.09,.3) for q,m,d in((0,73,2.8),(3,71,1.4),(4.5,68,1.4),(6,66,1.9),(8,68,1.9))]
@cached
def gam(m): n,t=tt_(2.6); f=f0(m); return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.9)+.8*np.sin(2*np.pi*f*1.004*t)*np.exp(-t/.9)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.22)+.14*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.07)+.1*filt(R2.normal(size=n),[2000,8000],'band')*np.exp(-t/.006)),.001,.4)
@cached
def cel(m,d):  # one cello, close: warm body, vibrato that arrives late
    n,t=tt_(d); f=f0(m)*(1+.0055*np.minimum(1,t/.7)*np.sin(2*np.pi*5.2*t)-.012*np.exp(-t/.05)); w=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*w+h*h)*h**-1.0*(1.7 if 180<h*f0(m)<420 else 1) for h in range(1,22) if h*f0(m)<5200); return cut(norm(filt(x+.12*filt(R2.normal(size=n),[600,2600],'band'),2400,'low'))*np.minimum(1,.3+t/.3),.05,.16)
@cached
def org(m,d):  # church organ: pipes at 8, 4, 2 2/3 and 2 feet, a puff of air first
    n,t=tt_(d); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*(1+c)*t+r) for r,a,c in((1,1,0),(1,.5,.0021),(2,.5,-.0008),(3,.26,.0005),(4,.22,0),(6,.07,.001)))+.35*filt(R2.normal(size=n),[f*2,min(9000,f*7)],'band')*np.exp(-t/.03)),.05,.22)
@cached
def gongx(m): n,t=tt_(4.5); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*(1-.012*np.exp(-t/.5))*t+r)*np.exp(-t/q)*np.minimum(1,t/u) for r,a,q,u in((1,1,1.9,.004),(1.007,.6,1.9,.004),(1.52,.5,1.2,.02),(2.01,.55,1.4,.05),(2.74,.4,1.,.12),(3.9,.3,.8,.2),(5.3,.2,.6,.25)))),.003,.8)
@cached
def anvl(k): n,t=tt_(.6); f=(622.3,932.3)[k]; return cut(norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,.12),(2.41,.7,.09),(4.1,.35,.04)))+.5*filt(R2.normal(size=n),[1500,8000],'band')*np.exp(-t/.005)),.0008,.1)
@cached
def ston(k): n,t=tt_(.3); return cut(norm(np.sin(2*np.pi*(70*t+3.2*(1-np.exp(-t/.02))))*np.exp(-t/.09)+.5*filt(R2.normal(size=n),[150,1300],'band')*np.exp(-t/.02)) if k==0 else norm(filt(R2.normal(size=n),[700,2600],'band')*np.exp(-t/.012)+.5*np.sin(2*np.pi*430*t)*np.exp(-t/.015)),.001,.06)
def titan(t,j,i,mo,last):  # slow 6/4 counted 4+2, E flat minor with a flat second; G flat major when hopeful
    e=.5
    if mo=='hopeful':
        B,c=[(42,(54,58,61)),(39,(54,58,63)),(47,(54,59,63)),(37,(53,56,61))][j%4]
        [P(cel(m,d*e),t+q*e,.17,-.12) for q,m,d in [((0,61,2),(2,66,1.5),(3.5,65,.5),(4,63,2)),((0,58,2.5),(2.5,61,.5),(3,63,1),(4,61,2)),((0,59,1.5),(1.5,63,1.5),(3,66,1),(4,68,2)),((0,65,2),(2,63,1),(3,61,1),(4,56,1.9))][j%4]]
        [P(gam(c[k%3]+12+(12 if k==4 else 0)),t+k*e+(.25 if k==3 else 0),.10,(.4,-.4)[k%2]) for k in range(6)]; [M_(org(m,2.85),t,.032) for m in c]
        P(ub(B),t,.33); P(ub(B+7 if B<42 else B-5),t+4*e,.22); K(ston(0),t,.2); K(ston(1),t+4*e,.07,.3)
    elif mo=='mystery':
        B,c=[(39,(51,58)),(40,(52,59)),(39,(51,58)),(47,(54,59))][j%4]
        [M_(org(m,2.9),t,.042) for m in c]
        [P(gam(m),t+q*e,.15,p) for q,m,p in(((1,75,-.4),(2.5,76,.3),(4,70,0)),((1.5,71,.4),(4,76,-.3)),((1,78,-.3),(3,75,.4),(4.5,70,-.1)),((2,70,.3),(3.5,68,-.4),(5,66,.1)))[j%4]]
        if j%2: P(cel((63,59)[j%4//2],3.6*e),t+2*e,.10,-.2)
        P(ub(B),t,.27)
        if j%4==0: K(gongx(39),t,.12)
        K(ston(0),t+4*e,.1)
    else:
        B,c=[(39,(51,58,63)),(40,(52,59,64)),(42,(54,58,66)),(38,(53,58,62))][j%4]
        [M_(org(m,2.7),t,.055) for m in c]; [K(ston(0),t+q*e,g) for q,g in((0,.42),(1.5,.24),(2.5,.24),(4,.36),(5,.26))]; [K(ston(1),t+q*e,g,p) for q,g,p in((1,.1,.3),(3,.14,-.3),(4.5,.08,.4),(5.5,.1,-.4))]
        [P(cel(B+12+a,.46*e if a else .9*e),t+q*e,.15,-.25) for q,a in((0,0),(1,0),(1.5,1),(2,3),(2.5,1),(3,0),(4,7),(4.5,6),(5,3),(5.5,1))]
        K(anvl(0),t+3*e,.07,.45); K(anvl(1),t+5*e,.05,-.45); P(ub(B),t,.33); P(ub(B),t+4*e,.24)
        if j%4==0: K(gongx(39),t,.13)
        if j%2: [P(gam(c[2]+12+a),t+q*e,.10,.4) for q,a in((3,0),(3.5,1),(4,0))]
@cached
def glh(m,d):  # glass harmonica: wet finger on the rim, slow bloom, a slight beat
    n,t=tt_(d); f=f0(m); return cut(norm((np.sin(2*np.pi*f*t)+.7*np.sin(2*np.pi*f*1.0035*t+1)+.16*np.sin(4*np.pi*f*t)+.07*np.sin(2*np.pi*f*3.01*t)+.05*filt(R2.normal(size=n),[f*.97,f*1.03],'band')*6)*np.minimum(1,t/(d*.35))**.8),.03,.35)
@cached
def bclar(m,d):  # bass clarinet: odd partials, breathy start
    n,t=tt_(d); f=f0(m)*(1-.01*np.exp(-t/.04)+.003*np.minimum(1,t/.8)*np.sin(2*np.pi*4.6*t)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(sum(np.sin(h*w)*h**-1.15*(1 if h%2 else .18) for h in range(1,14) if h*f0(m)<4200)+.10*filt(R2.normal(size=n),[400,2200],'band')*np.exp(-t/.08))*np.minimum(1,.35+t/.16),.02,.09)
@cached
def fch(m,d):  # three women, far away, on "ah"
    n,t=tt_(d); o=0
    for k,(c,v) in enumerate(((0,5.1),(.09,5.6),(-.08,4.7))): w=2*np.pi*np.cumsum(f0(m+c)*(1+.006*np.minimum(1,t/.8)*np.sin(2*np.pi*v*t+k*2)))/SR; o=o+sum(np.sin(h*w+k)*h**-.9*(1+1.6*np.exp(-((h*f0(m)-900)/320)**2)+.9*np.exp(-((h*f0(m)-1250)/260)**2)) for h in range(1,12) if h*f0(m)<4500)
    return cut(norm(filt(norm(o)+.03*R2.normal(size=n),3400,'low'))*np.minimum(1,t/.4),.05,.4)
@cached
def icet(m): n,t=tt_(1.8); f=f0(m); return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.5)+.35*np.sin(2*np.pi*f*4.02*t)*np.exp(-t/.13)+.2*np.sin(2*np.pi*f*10.1*t)*np.exp(-t/.03)*(f*10<15000)+.12*filt(R2.normal(size=n),[5000,11000],'band')*np.exp(-t/.004)),.0008,.3)
@cached
def dbas(m,d): n,t=tt_(d); f=f0(m); w=2*np.pi*f*t; return cut(norm(filt(sum(np.sin(h*w+h*.7)*h**-.85*(1+.12*np.sin(2*np.pi*(3+h*.3)*t)) for h in range(1,18))+.25*filt(R2.normal(size=n),[200,1400],'band'),1300,'low'))*np.minimum(1,.25+t/.25),.03,.14)
@cached
def ribc(k): n,t=tt_(.45); return cut(norm(np.sin(2*np.pi*(58*t+4*(1-np.exp(-t/.03))))*np.exp(-t/.14)+.25*filt(R2.normal(size=n),[100,700],'band')*np.exp(-t/.02)) if k==0 else norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,q in((623,.02),(1127,.014),(1810,.008)))+.3*filt(R2.normal(size=n),[900,4000],'band')*np.exp(-t/.006)),.001,.05)
def helheim(t,j,i,mo,last):  # 11/8 counted 3+3+3+2, G sharp minor with a low second; B major when hopeful
    e=.24; hit=(0,3,6,9); glh,bclar,fch,icet,dbas,ub=[(lambda fn:(lambda m,*a:fn(m-3,*a)))(globals()[k]) for k in('glh','bclar','fch','icet','dbas','ub')]  # sounds a minor third lower than written: F minor / A flat
    if mo=='hopeful':
        B,c=[(35,(59,63,66)),(40,(59,64,68)),(44,(59,63,68)),(42,(58,61,66))][j%4]
        [M_(fch(m,2.5),t,.04) for m in c]; [P(icet(c[(0,1,2,1,2,0,2,1,0,1,2)[q]]+12),t+q*e,.11 if q in hit else .06,(.45,-.45)[q%2]) for q in range(11)]
        [P(bclar(m,d*e),t+q*e,.13,-.15) for q,m,d in [((0,66,2.8),(3,63,2.8),(6,59,2.8),(9,61,1.9)),((0,64,2.8),(3,63,1.4),(4.5,61,1.4),(6,59,4.8)),((0,63,2.8),(3,66,2.8),(6,68,2.8),(9,66,1.9)),((0,66,4),(4.5,64,1.4),(6,61,4.8))][j%4]]
        P(ub(B),t,.32); P(ub(B+7 if B<42 else B-5),t+6*e,.22); K(ribc(0),t,.18)
    elif mo=='mystery':
        B,c=[(44,(56,63)),(44,(56,63)),(45,(57,64)),(40,(56,59))][j%4]
        [M_(glh(m,2.55),t,.06) for m in c]
        [P(icet(m),t+q*e,.12,p) for q,m,p in(((3,80,-.4),(5,83,.3),(9,75,0)),((2,81,.4),(6,80,-.3)),((3,76,-.3),(6,81,.4),(9,80,-.1)),((1,75,.3),(6,71,-.4)))[j%4]]
        if j%2: M_(fch((75,71)[j%4//2],7*e),t+3*e,.045)
        P(dbas(B-12 if B>43 else B,2.4),t,.13); K(ribc(0),t,.15); K(ribc(0),t+1.1*e,.09)
    else:
        B,c=[(44,(56,59,63)),(45,(57,61,64)),(40,(56,59,64)),(39,(55,58,63))][j%4]
        [P(dbas(B-12+a if B>43 else B+a,.9*e),t+q*e,.2 if q in hit else .11,-.1) for q,a in((0,0),(1,0),(2,0),(3,7),(4,0),(5,0),(6,8),(7,7),(8,0),(9,3),(10,1))]
        [P(bclar(B+12+a,d*e),t+q*e,.11,.25) for q,a,d in([(0,0,2.8),(3,3,1.4),(4.5,1,1.4),(6,7,2.8),(9,8,1.9)] if j%2 else [(6,12,1.4),(7.5,8,1.4),(9,7,1.9)])]
        [K(ribc(0),t+q*e,g) for q,g in((0,.42),(3,.24),(6,.32),(9,.3))]; [K(ribc(1),t+q*e,g,p) for q,g,p in((2,.09,.4),(5,.1,-.4),(8,.09,.3),(10,.12,-.3))]
        [M_(fch(m,2.5),t,.035) for m in c[1:]]; M_(glh(c[2]+12,2.4),t,.03); P(ub(B if B<44 else B-12),t,.3)
@cached
def ney(m,d,sl=0):  # end-blown reed flute: much breath, slides in from below, wide slow vibrato
    n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.07))*(1+.011*np.minimum(1,t/.7)*np.sin(2*np.pi*4.4*t)); w=2*np.pi*np.cumsum(f)/SR; b=filt(R2.normal(size=n),[f0(m)*.9,min(9000,f0(m)*4)],'band'); return cut(norm(np.sin(w)+.42*np.sin(2*w)+.2*np.sin(3*w)+.07*np.sin(4*w)+.33*norm(b)*(.6+.8*np.exp(-t/.09)))*np.minimum(1,.3+t/.18),.03,.12)
@cached
def qan(m):  # qanun: three gut strings together, plucked close to the bridge
    return cut(norm(sum(ks_(f0(m)*c,1.5,.75,.9958) for c in(.9985,1,1.0014))+.25*filt(norm(ks_(f0(m),1.5,1.,.99)),2500,'high')),.001,.2)
@cached
def mijw(m,d):  # double clarinet: two buzzing pipes that disagree a little
    n,t=tt_(d); o=0
    for c in(-.07,.08): w=2*np.pi*f0(m+c)*t; o=o+sum(np.sin(h*w)*h**-.55*(1 if h%2 else .3) for h in range(1,16) if h*f0(m)<5200)
    return cut(norm(filt(norm(o),[f0(m)*.8,2600],'band')),.03,.1)
@cached
def bend(k):  # bendir: deep skin with snares inside; 1 rim; 2 brush of the fingers
    n,t=tt_(.6)
    if k==0: return cut(norm(np.sin(2*np.pi*(82*t+5*(1-np.exp(-t/.03))))*np.exp(-t/.17)+.35*filt(R2.normal(size=n),[900,4200],'band')*np.exp(-t/.09)*(.6+.4*np.sin(2*np.pi*82*t))),.002,.1)
    if k==1: return cut(norm(np.sin(2*np.pi*395*t)*np.exp(-t/.03)+.8*filt(R2.normal(size=n),[1500,6500],'band')*np.exp(-t/.02)),.001,.05)
    return cut(norm(filt(R2.normal(size=n),[2600,8500],'band')*np.sin(np.pi*np.minimum(1,t/.16))**1.5),.002,.05)
@cached
def sist(): n,t=tt_(.35); return cut(norm(sum(np.sin(2*np.pi*f*t+f)*np.exp(-t/q) for f,q in((4150,.05),(5330,.06),(6710,.04),(7980,.03)))*(.5+.5*np.sign(np.sin(2*np.pi*26*t)))+.6*filt(R2.normal(size=n),[5000,12000],'band')*np.exp(-t/.05)),.001,.05)
@cached
def revp(m,d):  # the other one: a piano note played backwards
    x=pno(m); k=int(d*SR); x=x[:k] if len(x)>=k else np.concatenate([x,np.zeros(k-len(x))]); return cut(norm(filt(x[::-1]*np.linspace(0,1,k)**1.2,3200,'low')),.02,.02)
def khonsu(t,j,i,mo,last):  # slow 7/4 counted 4+3, G sharp with a raised third and a low second (hijaz); E major light when hopeful
    e=.42; hit=(0,4)
    if mo=='hopeful':
        B,c=[(40,(56,59,64)),(37,(56,61,64)),(45,(57,61,64)),(47,(54,59,63))][j%4]
        [P(ney(m,d*e,1),t+q*e,.13,-.12) for q,m,d in [((0,68,2.8),(3,71,1),(4,73,1.4),(5.5,71,1.4)),((0,68,1.8),(2,66,1.8),(4,64,2.8)),((0,69,2.8),(3,68,1),(4,66,1.4),(5.5,64,1.4)),((0,66,3.8),(4,63,1.4),(5.5,64,1.4))][j%4]]
        [P(qan(c[(0,1,2,1,2,0,1,2,1,2,0,2,1,2)[q]]+12),t+q*e/2,.12 if q in(0,8) else .065,(.4,-.4)[q%2]) for q in range(14)]
        P(ub(B),t,.32); P(ub(B+7 if B<42 else B-5),t+4*e,.24); K(bend(0),t,.2); K(bend(0),t+4*e,.13); K(bend(2),t+2*e,.06,.3); K(bend(2),t+6*e,.06,-.3); [M_(revp(m,1.2),t+7*e-1.2,.035) for m in c[:1]]
    elif mo=='mystery':
        B,c=[(44,(56,63)),(44,(56,63)),(45,(57,61)),(42,(54,61))][j%4]
        [M_(revp(m,1.5),t+q*e-1.5+1.5*(q==0),.07) for q,m in((0,c[0]+12),(4,c[1]+12))]; M_(mijw(44,2.85),t,.018)
        [P(ney(m,d*e,1.5 if d>1 else 0),t+q*e,.12,p) for q,m,d,p in(((1,68,2.6,-.3),(4,69,.9,-.3),(5,72,1.8,-.3)),((2,75,1.8,.3),(4,73,.9,.3),(5,72,1.8,.3)),((1,69,1.8,0),(3,72,2.8,0)),((2,73,.9,.2),(3,72,.9,.2),(4,69,.9,.2),(5,68,1.9,.2)))[j%4]]
        P(ub(B-12 if B>43 else B),t,.27); K(bend(0),t,.15); K(sist(),t+4*e,.035,.4); K(bend(2),t+5.5*e,.04,-.4)
        if j%2: [P(qan(m),t+q*e,.08,.35) for q,m in((3,80),(3.5,81),(4,84))]
    else:
        B,c=[(44,(56,60,63)),(45,(57,61,64)),(44,(56,60,63)),(42,(54,57,61))][j%4]
        [P(mijw(B+12+a,d*e),t+q*e,.065,-.2) for q,a,d in((0,0,.9),(1,1,.45),(1.5,0,.45),(2,4,.9),(3,1,.9),(4,0,.9),(5,5,.45),(5.5,4,.45),(6,1,.9))]
        [P(qan(c[k%3]+12+(12 if k%4==3 else 0)),t+k*e/2,.10 if k in(0,3,6,8,11) else .055,(.45,-.45)[k%2]) for k in range(14)]
        [K(bend(0),t+q*e,g) for q,g in((0,.4),(1.5,.2),(2.5,.22),(4,.36),(5.5,.24))]; [K(bend(1),t+q*e,g,p) for q,g,p in((1,.12,.3),(3,.15,-.3),(3.5,.07,.4),(5,.13,-.3),(6,.12,.3),(6.5,.08,-.4))]; [K(sist(),t+q*e,.035,.45) for q in(1,3,5,6)]
        P(ub(B-12 if B>43 else B),t,.32); P(ub(B-12 if B>43 else B),t+4*e,.24)
        if j%4==3: P(ney(75,2.7*e,2),t+4*e,.09,.3)
@cached
def celo(m,d,sl=0):  # solo cello: rosin at the start, body resonances, vibrato that comes late
    n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.09))*(1+.0055*np.clip((t-.25)/.6,0,1)*np.sin(2*np.pi*5.3*t)); w=2*np.pi*np.cumsum(f)/SR; res=lambda q:1+1.1*np.exp(-((q-230)/90)**2)+.9*np.exp(-((q-480)/140)**2)+.7*np.exp(-((q-1100)/400)**2)
    o=sum(np.sin(h*w+h*h*.4)*h**-1.02*res(h*f0(m)) for h in range(1,22) if h*f0(m)<6000); return cut(norm(norm(o)+.05*norm(filt(R2.normal(size=n),[900,5200],'band'))*(.5+2*np.exp(-t/.06)))*np.minimum(1,.25+t/.22),.03,.16)
@cached
def msaw(m,d,sl=2):  # bowed saw: almost a pure tone, wide slow shake, slides into the note
    n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.16))*(1+.012*np.clip(t/.5,0,1)*np.sin(2*np.pi*5.0*t)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)+.10*np.sin(2*w)+.05*np.sin(3.01*w)+.02*filt(R2.normal(size=n),[2000,6000],'band'))*np.minimum(1,t/.3),.05,.4)
@cached
def feltp(m):  # upright piano with felt on the strings, the action can be heard
    n,t=tt_(1.9); f=f0(m); return cut(norm(sum(h**-1.75*np.sin(2*np.pi*f*c*h*np.sqrt(1+.0005*h*h)*t+h)*np.exp(-t*(1.0+.8*h)) for h in range(1,8) for c in(.9994,1.0006) if h*f<7000)*np.minimum(1,t/.006)+.10*filt(R2.normal(size=n),[250,1400],'band')*np.exp(-t/.012)),.002,.25)
@cached
def tubl(m,d): n,t=tt_(d); f=f0(m)*(1-.012*np.exp(-t/.05)); w=2*np.pi*np.cumsum(f)/SR; b=np.minimum(1,t/.09)*(.75+.25*np.exp(-t/.4)); return cut(norm(sum(np.sin(h*w)*h**(-1.25-.5*(1-b))*b for h in range(1,12) if h*f0(m)<1800)),.02,.12)
@cached
def rail(k):  # iron: 0 a rail struck with a hammer, 1 a small bolt, 2 heavy door far away
    n,t=tt_(1.5)
    if k==0: return cut(norm(sum(a*np.sin(2*np.pi*f*t+f)*np.exp(-t/q) for f,a,q in((311,1,.16),(742,.8,.22),(1213,.6,.18),(1987,.45,.12),(3071,.3,.07)))+.5*filt(R2.normal(size=n),[700,6000],'band')*np.exp(-t/.008)),.001,.2)
    if k==1: return cut(norm(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in((2093,1,.05),(3480,.6,.03),(5210,.3,.02)))+.6*filt(R2.normal(size=n),[2500,9000],'band')*np.exp(-t/.004))[:int(.4*SR)],.001,.1)
    return cut(norm(np.sin(2*np.pi*(52*t+3*(1-np.exp(-t/.05))))*np.exp(-t/.3)+.35*np.sin(2*np.pi*131*t)*np.exp(-t/.22)+.3*filt(R2.normal(size=n),[90,700],'band')*np.exp(-t/.06)),.002,.2)
def iron(t,j,i,mo,last):  # slow 5/4 counted 3+2, B minor; G and D major when hopeful
    e=.56; hit=(0,3)
    if mo=='hopeful':
        B,c=[(38,(57,62,66)),(43,(59,62,67)),(35,(59,62,66)),(45,(57,61,64))][j%4]
        [P(feltp(c[k]+o),t+q*e/2,g,p) for q,k,o,g,p in((0,0,0,.2,-.3),(1,1,0,.12,.1),(2,2,0,.14,.3),(3,1,12,.12,.35),(4,2,0,.10,.2),(6,0,12,.17,-.2),(7,2,0,.11,.2),(8,1,12,.12,.3),(9,2,0,.09,0))]
        [M_(celo(m,d*e),t+q*e,.075,-.2) for q,m,d in [((0,66,2.9),(3,69,1.9)),((0,67,1.9),(2,66,1),(3,62,1.9)),((0,66,2.9),(3,64,1),(4,62,1)),((0,64,3.9),(4,61,1))][j%4]]
        P(ub(B),t,.2); P(ub(B+7 if B<42 else B-5),t+3*e,.15); K(rail(2),t,.08)
    elif mo=='mystery':
        B,c=[(35,(54,59)),(35,(54,59)),(43,(55,59)),(42,(54,58))][j%4]
        M_(celo(B+12 if B<40 else B,4.9*e),t,.075,.2); [P(feltp(m),t+q*e,g,p) for q,m,g,p in((0,c[0],.17,-.3),(1.5,c[1],.11,.2),(3,c[1]+7 if j%4<3 else 73,.13,.35))]
        if j%2: M_(msaw((78,74,79,73)[j%4],3.6*e),t+1*e,.035,-.35)
        P(tubl(B-0 if B<40 else B-12,2.2*e),t,.08); K(rail(2),t,.12); K(rail(1),t+4*e,.035,.45)
    else:
        B,c=[(35,(59,62,66)),(38,(57,62,66)),(43,(59,62,67)),(42,(58,61,64))][j%4]
        [M_(celo(B+12+(a if k%2 else 0),.46*e),t+k*e/2,.10 if k in(0,3,6,8) else .06,(-.25,.1)[k%2]) for k,a in enumerate((0,12,0,7,0,12,0,7,3 if j%4!=1 else 4,2))]
        [K(rail(0),t+q*e,g,p) for q,g,p in((0,.10,.3),(3,.075,-.3))]; [K(rail(2),t+q*e,g) for q,g in((0,.26),(1.5,.12),(3,.21),(4.5,.1))]; [K(rail(1),t+q*e,.045,(.45,-.45)[int(q*2)%2]) for q in(1,2,2.5,4)]
        [P(feltp(m-12),t+q*e,.13,-.2) for q in hit for m in c[:2]]; P(tubl(B-12 if B>40 else B,2.7*e),t,.11); P(tubl(B-12 if B>40 else B,1.7*e),t+3*e,.09)
        if j%2: M_(msaw((78,74,79,76)[j%4],2.4*e,3),t+2.5*e,.028,.35)
# ---- clip 24, vibranium: vibraphone with its motor on, handpan, low marimba, fretless bass, bowed bars, clay pot
@cached
def vibr(m): n,t=tt_(2.4); w=2*np.pi*f0(m)*t; return cut(norm((np.sin(w)*np.exp(-t/.85)+.28*np.sin(4*w)*np.exp(-t/.16)+.07*np.sin(9.9*w)*np.exp(-t/.03))*(1-.28*(.5+.5*np.sin(2*np.pi*5.6*t+m)))),.002,.3)
@cached
def hpan(m): n,t=tt_(2.); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.55)+.55*np.sin(2*w+.4)*np.exp(-t/.38)+.3*np.sin(3.003*w)*np.exp(-t/.24)+.12*np.sin(5.1*w)*np.exp(-t/.04)),.004,.3)
@cached
def marl(m): n,t=tt_(.9); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.26)+.3*np.sin(3.93*w)*np.exp(-t/.05)+.1*filt(R2.normal(size=n),[300,1600],'band')*np.exp(-t/.006)),.002,.1)
def fretl(m,d,sl=0): n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.06))*(1+.004*np.minimum(1,t/.5)*np.sin(2*np.pi*4.7*t)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)+.5*np.sin(2*w+.3)*np.exp(-t/.7)+.22*np.sin(3*w)*np.exp(-t/.35)+.08*np.sin(5*w)*np.exp(-t/.12))*np.exp(-t/1.3),.008,.09)
def bvib(m,d):  # a vibraphone bar stroked with a bow: grows out of nothing
    n,t=tt_(d); w=2*np.pi*f0(m)*t; e=np.sin(np.pi*np.minimum(1,t/d)**.75)**1.2; return cut(norm((np.sin(w)+.16*np.sin(4*w)+.10*np.sin(2.01*w))*e*(1+.12*np.sin(2*np.pi*5.1*t))),.04,.2)
@cached
def udu(k):  # clay pot: 0 the deep breath of the hole, 1 slap, 2 fingertip on the neck
    n,t=tt_(.5); f=(72+34*np.exp(-t/.045),210+60*np.exp(-t/.02),520+0*t)[k]; return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(.16,.05,.028)[k])+(.12,.6,.4)[k]*filt(R2.normal(size=n),((90,500),(500,2600),(1200,4200))[k],'band')*np.exp(-t/(.03,.02,.009)[k])),.002,.05)
def anvil(t,j,i,mo,last):  # 13/8 counted 3+3+3+2+2, A dorian; C lydian when hopeful
    e=.198; hit=(0,3,6,9,11)
    if mo=='hopeful':
        B,c=[(36,(64,67,71,74)),(38,(62,66,69,74)),(33,(64,67,72,76)),(43,(62,67,71,74))][j%4]
        [P(vibr(c[k]),t+q*e,g,p) for q,k,g,p in((0,0,.17,-.3),(2,2,.11,.1),(3,1,.14,.3),(5,3,.12,-.1),(6,2,.15,.2),(8,1,.10,-.3),(9,3,.15,.1),(11,2,.13,.35))]
        [P(hpan(c[k]-12),t+q*e,.13,.25*(-1)**k) for q,k in((0,0),(4,1),(7,2),(10,0),(12,1))]
        M_(bvib((78,76,79,74)[j%4],8*e),t+3*e,.045,-.2); M_(fretl(B,5.6*e),t,.2); M_(fretl(B+7 if B<40 else B-5,3.6*e,1),t+6*e,.15); M_(fretl(B+12 if B<38 else B,1.8*e),t+11*e,.13)
        [K(udu(0),t+q*e,g) for q,g in((0,.2),(6,.13),(11,.12))]; [K(udu(1),t+q*e,.07,.2) for q in(3,9)]; [K(udu(2),t+q*e,.03,(-.4,.4)[q%2]) for q in(1,4,7,10,12)]
    elif mo=='mystery':
        B,c=[(33,(57,64,66)),(33,(57,64,67)),(38,(57,62,66)),(31,(59,62,66))][j%4]
        [P(hpan(m),t+q*e,g,p) for q,m,g,p in((0,c[0],.17,-.2),(3,c[1],.12,.3),(6,c[2],.13,-.3),(9,c[1],.10,.1),(11,c[2]+(5 if j%2 else -2),.10,.4))]
        M_(bvib((81,78,76,79)[j%4],10*e),t+1*e,.05,.3); M_(fretl(B,9*e),t,.17)
        if j%2: P(vibr((88,86,90,83)[j%4]),t+5*e,.07,-.4)
        K(udu(0),t,.17); K(udu(2),t+6*e,.045,.35); K(udu(2),t+8*e,.03,-.35)
    else:
        B,c=[(33,(57,60,64)),(33,(57,60,66)),(31,(55,59,62)),(29,(57,60,65))][j%4]
        [P(marl(B+a),t+q*e,.20 if q in hit else .10,(-.2,.2)[q%2]) for q,a in enumerate((12,24,19,12,24,19,12,24,22,12,19,12,15 if j%4!=2 else 16))]
        [P(vibr(c[k%3]+12),t+q*e,.12,(-.35,.35)[k%2]) for k,q in enumerate(hit)]
        M_(fretl(B if B>30 else B+12,2.6*e),t,.18); M_(fretl(B+12,2.4*e,2),t+6*e,.12); M_(fretl(B+10,1.7*e),t+11*e,.12)
        [K(udu(0),t+q*e,g) for q,g in((0,.27),(3,.15),(6,.2),(9,.15),(11,.18))]; [K(udu(1),t+q*e,.08,.25) for q in(5,8,10,12)]; [K(udu(2),t+q*e,.04,(-.45,.45)[q%2]) for q in(1,2,4,7)]
        if j%2: M_(bvib((84,81,83,81)[j%4],5*e),t+7*e,.035,-.3)
# ---- clip 25, Ta Lo: plucked zither that bends, two-string fiddle, bamboo flute with a buzzing skin, pear lute, bronze bells, big hide drum, wooden fish, small gong
@cached
def zhen(m,b=0): x=norm(ks_(f0(m),2.6,.9,.9975)); n,t=tt_(2.2); p=np.cumsum(2**(-b/12*np.exp(-t/.09))*(1+.0035*np.minimum(1,t/.35)*np.sin(2*np.pi*5.4*t))); return cut(norm(np.interp(p,np.arange(len(x)),x)*np.exp(-t/1.5)),.0015,.3)
def erhu(m,d,sl=2):  # slides up into the note, wide late vibrato, nasal box
    n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.07))*(1+.011*np.clip((t-.18)/.35,0,1)*np.sin(2*np.pi*5.7*t)); w=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*w+h*.4)/h**.9*(1.7 if h in(3,4) else 1) for h in range(1,13)); return cut(norm(filt(x+.05*R2.normal(size=n),[250,3600],'band')*(.75+.25*np.sin(np.pi*np.minimum(1,t/d)))),.07,.16)
def dizi(m,d,gr=0):
    n,t=tt_(d); f=f0(m)*2**(gr/12*(t<.07))*(1+.007*np.clip((t-.2)/.4,0,1)*np.sin(2*np.pi*5.2*t)); w=2*np.pi*np.cumsum(f)/SR; x=np.sin(w)+.42*np.sin(2*w)+.2*np.sin(3*w)+.12*np.sin(4*w); return cut(norm(x+.12*filt(np.tanh(3*x),2600,'high')+.10*filt(R2.normal(size=n),[1200,5000],'band')),.045,.12)
@cached
def pipa(m): return cut(norm(ks_(f0(m),.55,1.,.985)+.12*filt(R2.normal(size=int(.55*SR)),[1500,5000],'band')*np.exp(-np.arange(int(.55*SR))/SR/.004)),.001,.08)
@cached
def bzho(m): n,t=tt_(3.2); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t/q) for r,a,q in((1,1,1.1),(1.19,.32,.7),(2,.45,.6),(2.83,.22,.3),(4.1,.12,.12)))),.003,.6)
@cached
def tangu(k):  # 0 middle of the skin, 1 rim, 2 wooden fish low, 3 wooden fish high
    n,t=tt_(.9)
    if k==0: return cut(norm(np.sin(2*np.pi*(61*t+2.2*(1-np.exp(-t/.04))))*np.exp(-t/.26)+.4*np.sin(2*np.pi*103*t)*np.exp(-t/.14)+.4*filt(R2.normal(size=n),[120,900],'band')*np.exp(-t/.02)),.001,.2)
    if k==1: return cut(norm(filt(R2.normal(size=n),[600,3600],'band')*np.exp(-t/.012)+.5*np.sin(2*np.pi*390*t)*np.exp(-t/.03))[:int(.3*SR)],.0008,.1)
    f=(410,640)[k-2]; return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.035)+.4*np.sin(2*np.pi*f*2.3*t)*np.exp(-t/.014))[:int(.3*SR)],.001,.1)
@cached
def xluo(g=0): n,t=tt_(1.5); f=(560 if g else 430)*(1+.13*(1-np.exp(-t/.11))); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(np.sin(w)*np.exp(-t/.3)+.6*np.sin(1.53*w)*np.exp(-t/.2)+.4*np.sin(2.41*w)*np.exp(-t/.13)+.2*filt(R2.normal(size=n),[1000,5000],'band')*np.exp(-t/.03)),.002,.3)
def jade(t,j,i,mo,last):  # slow 4/4, C minor five notes (C Eb F G Bb); E flat major when hopeful
    e=.42; S5=(51,53,55,58,60,63,65,67,70,72,75,77,79,82,84,87)
    if mo=='hopeful':
        B,k0=[(39,1),(36,0),(41,2),(46,3)][j%4]
        [P(zhen(S5[k0+a],b),t+q*e/2,g,p) for q,a,b,g,p in((0,2,0,.17,-.35),(1,4,0,.10,-.15),(2,5,0,.12,0),(3,7,0,.10,.2),(4,9,2,.15,.35),(7,7,0,.09,.2),(8,5,0,.13,-.1),(10,4,0,.10,-.25),(12,6,2,.13,.1),(14,8,0,.10,.3))]
        [M_(dizi(m,d*e,gr),t+q*e,.052,-.2) for q,m,d,gr in[((0,75,2.8,2),(3,79,.9,0),(4,82,3.4,0)),((0,79,1.8,3),(2,77,.9,0),(3,75,.9,0),(4,72,3.4,0)),((0,77,2.8,2),(3,75,.9,0),(4,79,3.4,2)),((0,82,1.8,0),(2,79,1.8,0),(4,77,1.8,0),(6,75,1.8,2))][j%4]]
        P(bzho(B+12),t,.13,.2); P(ub(B),t,.2); P(ub(B+7),t+4*e,.13); M_(bow(B+12,8*e-.5,1100,0),t,.05)
        K(tangu(0),t,.13); [K(tangu(k),t+q*e,g,p) for k,q,g,p in((2,2,.05,-.3),(3,3,.035,.3),(2,6,.05,-.3),(3,7,.035,.3),(3,7.5,.025,.3))]
    elif mo=='mystery':
        B,m=[(36,(60,67,75)),(39,(63,70,77)),(41,(65,72,79)),(43,(62+1,70,74+1))][j%4]
        P(zhen(m[0]),t,.17,-.3); P(zhen(m[1],2),t+1.5*e,.12,.1); P(zhen(m[2],2),t+3*e,.13,.35); P(zhen(m[1]),t+6*e,.08,-.1)
        M_(erhu((72,75,77,70)[j%4],5.4*e,(2,5,2,3)[j%4]),t+2*e,.05,-.15); P(bzho(B+12),t,.11,.25); M_(bow(B,8*e-.5,700,0),t,.07); K(tangu(0),t,.10); K(tangu(2),t+5*e,.04,-.35); K(tangu(3),t+5.5*e,.028,.35)
        if j%2: M_(dizi((84,87,82,84)[j%4],1.6*e,2),t+6.2*e,.025,.4)
    else:
        B,c=[(36,(60,63,67)),(36,(60,65,67)),(41,(60,63,65)),(34,(58,65,67))][j%4]
        [P(pipa(c[(0,1,2,1,0,2,1,2)[q%8]]+(12 if q in(6,7,14,15) else 0)),t+q*e/2,.15 if q%4==0 else .085,(-.3,.3)[q%2]) for q in range(16)]
        [P(pipa(c[2]+12),t+7*e+k*e/6,.05+.008*k,.35) for k in range(6)]
        [M_(erhu(m,d*e,2),t+q*e,.055,-.1) for q,m,d in[((0,72,3),(3,75,.9),(4,70,3.6)),((0,79,2),(2,77,1.8),(4,75,3.6)),((0,77,3),(3,79,.9),(4,72,3.6)),((0,70,1.9),(2,72,1.9),(4,67,3.6))][j%4]]
        [M_(stac(B+a),t+q*e,.10) for q,a in((0,0),(1.5,0),(3,7),(4,0),(5.5,0),(7,3))]
        [K(tangu(0),t+q*e,g) for q,g in((0,.27),(1.5,.13),(3,.17),(4,.22),(5.5,.13),(6.5,.12),(7,.17))]; [K(tangu(1),t+q*e,.055,(-.4,.4)[int(q)%2]) for q in(2,6,6.25)]
        if j%2==0: K(xluo(j%4//2),t,.055,.3)
# ---- clip 30, Gorr: a double reed over a hurdy-gurdy drone, bowed psaltery, one child's voice, deep bell, sand and a big skin drum
@cached
def duk(m,d,sl=0):  # duduk: apricot-wood reed, dark and breathy, vibrato that opens slowly
    n,t=tt_(d); f=f0(m)*2**(-sl/12*np.exp(-t/.13))*(1+.0075*np.clip((t-.35)/.8,0,1)*np.sin(2*np.pi*4.9*t)); w=2*np.pi*np.cumsum(f)/SR; res=lambda q:1+1.3*np.exp(-((q-520)/170)**2)+.8*np.exp(-((q-1050)/260)**2)
    o=sum(np.sin(h*w+h*.7)*h**-1.25*(1 if h%2 else .62)*res(h*f0(m)) for h in range(1,15) if h*f0(m)<5200); return cut(norm(norm(o)+.045*norm(filt(R2.normal(size=n),[600,2600],'band')))*np.minimum(1,.12+t/.16)*(1-.14*np.clip((t-.35)/.8,0,1)*(.5+.5*np.sin(2*np.pi*4.9*t))),.045,.18)
@cached
def gurd(m,d,bz=0):  # hurdy-gurdy: two strings on a turning wheel, bz = the buzzing bridge at a wrist stroke
    n,t=tt_(d); w=2*np.pi*f0(m)*t; o=sum((np.sin(h*w+h*h)+.8*np.sin(h*w*1.0021+h))*h**-.95 for h in range(1,24) if h*f0(m)<4200)*(1+.10*np.sin(2*np.pi*3.3*t))
    o=norm(filt(o,[140,2600],'band')); 
    if bz: o=o+.5*norm(filt(np.sign(np.sin(w))*(np.sin(2*np.pi*94*t)>.2),[900,3400],'band'))*np.exp(-t/.09)
    return cut(norm(o),.07,.22)
@cached
def psal(m,d):  # bowed psaltery: a thin bright string, slow to speak, the others ring after it
    n,t=tt_(d+.8); f=f0(m); b=np.minimum(1,t/.14)*np.where(t<d,1,np.exp(-(t-d)/.28)); return cut(norm(sum(np.sin(2*np.pi*f*h*t+h*1.3)*h**-1.5*(1+.06*np.sin(2*np.pi*(4.1+h*.3)*t)) for h in range(1,9) if h*f<8000)*b),.02,.1)
@cached
def kidv(m,d):  # one child humming, far away
    n,t=tt_(d); f=f0(m)*(1+.006*np.clip((t-.2)/.5,0,1)*np.sin(2*np.pi*5.6*t)-.018*np.exp(-t/.07)); w=2*np.pi*np.cumsum(f)/SR; F=lambda q:np.exp(-((q-520)/190)**2)+.5*np.exp(-((q-1250)/260)**2)+.16*np.exp(-((q-3100)/500)**2)+.05
    return cut(norm(norm(sum(np.sin(h*w)*F(h*f0(m)) for h in range(1,11) if h*f0(m)<7000))+.03*norm(filt(R2.normal(size=n),[1500,6000],'band')))*np.minimum(1,t/.14),.05,.24)
@cached
def dbel(m): n,t=tt_(4.2); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t/q) for r,a,q in((1,.8,2.1),(2,1,1.5),(2.41,.55,1.1),(3.01,.4,.8),(4.05,.3,.5),(5.43,.16,.3)))),.004,.5)
@cached
def sdrm(k):  # 0 big goatskin struck with the palm, 1 fingers near the rim, 2 sand in a gourd
    n,t=tt_(.9 if k==0 else .3)
    if k==0: return cut(norm(np.sin(2*np.pi*(58*t+2.6*(1-np.exp(-t/.045))))*np.exp(-t/.22)+.3*np.sin(2*np.pi*121*t)*np.exp(-t/.1)+.25*filt(R2.normal(size=n),[150,900],'band')*np.exp(-t/.03)),.002,.1)
    if k==1: return cut(norm(np.sin(2*np.pi*(215*t+1.2*(1-np.exp(-t/.02))))*np.exp(-t/.05)+.5*filt(R2.normal(size=n),[600,2600],'band')*np.exp(-t/.018)),.001,.05)
    return norm(filt(R2.normal(size=n),[3000,8000],'band')*np.sin(np.pi*np.minimum(1,t/.26))**2)
def lament(t,j,i,mo,last):  # slow 12/8 counted 7+5 (3+2+2+3+2), G with a flat second; B flat major when hopeful
    e=.30; hit=(0,3,5,7,10)
    if mo=='hopeful':
        B,c=[(46,(58,62,65)),(43,(58,62,67)),(39,(58,63,67)),(41,(57,60,65))][j%4]
        [M_(psal(m,d*e),t+q*e,.05,p) for q,m,d,p in((0,c[0]+12,2.6,-.4),(3,c[1]+12,1.7,.3),(5,c[2]+12,1.7,-.2),(7,c[1]+12,2.6,.4),(10,c[2]+12,1.7,.1))]
        [M_((kidv if j%2 else duk)(m+(0 if j%2 else -0),d*e),t+q*e,.052,-.1) for q,m,d in [((0,74,4.6),(5,72,1.8),(7,70,4.6)),((0,70,2.7),(3,72,1.8),(5,74,1.8),(7,77,4.6)),((0,75,4.6),(5,74,1.8),(7,72,2.7),(10,70,1.8)),((0,72,2.7),(3,77,3.7),(7,74,2.7),(10,72,1.8))][j%4]]
        M_(gurd(B if B>42 else B+12,11.6*e),t,.035,.15); P(ub(B if B<44 else B-12),t,.19); P(ub(B+7 if B<42 else B-5),t+7*e,.13); M_(bow(B+12,12*e-.4,1100,0),t,.05); K(sdrm(0),t,.10); K(sdrm(1),t+5*e,.03,.3); K(sdrm(2),t+7*e,.022,-.35)
    elif mo=='mystery':
        B,m=[(43,(67,70,74)),(43,(68,70,72)),(39,(67,70,75)),(38,(66,69,74))][j%4]
        M_(gurd(43,11.8*e),t,.045,.1); M_(gurd(50,11.8*e),t,.025,-.2)
        [M_(duk(a,d*e,sl),t+q*e,.075,-.1) for q,a,d,sl in[((0,67,5.6,0),(7,70,1.8,1),(9,68,2.7,0)),((0,68,2.7,0),(3,70,1.8,0),(5,72,1.9,2),(7,70,4.6,0)),((0,75,4.6,3),(5,74,1.8,0),(7,72,2.7,0),(10,70,1.8,0)),((0,69,2.7,0),(3,70,1.8,0),(5,69,1.8,0),(7,66,4.6,1))][j%4]]
        P(dbel(B-0 if B<41 else B-0),t,.13,.2); P(ub(B if B<44 else B-12),t,.13); K(sdrm(0),t,.12); K(sdrm(2),t+5*e,.03,.4); K(sdrm(1),t+10*e,.028,-.3)
        if j%2: M_(psal(m[2]+12,3.6*e),t+7.5*e,.022,.4)
    else:
        B,c=[(43,(55,58,62)),(44,(56,60,63)),(39,(55,58,63)),(38,(54,57,62))][j%4]; L=B if B<42 else B-12
        [M_(gurd(B+(0 if B>41 else 12),d*e*.95,1),t+q*e,.05,(-.2,.2)[k%2]) for k,(q,d) in enumerate(((0,3),(3,2),(5,2),(7,3),(10,2)))]
        [M_(stac(L+12+a),t+q*e,g) for q,a,g in((0,0,.10),(1,12,.05),(2,0,.06),(3,7,.09),(4,12,.05),(5,8 if j%4==0 else 7,.09),(6,12,.05),(7,0,.10),(8,12,.05),(9,0,.06),(10,3,.09),(11,1 if j%4==0 else 2,.07))]
        [K(sdrm(0),t+q*e,g) for q,g in((0,.27),(3,.16),(5,.15),(7,.24),(10,.17))]; [K(sdrm(1),t+q*e,.055,(-.4,.4)[q%2]) for q in(1,2,4,6,8,9,11)]
        [M_(duk(a,d*e,2),t+q*e,.06,.1) for q,a,d in[((0,74,2.8),(3,72,1.8),(5,70,1.8),(7,68,4.6)),((0,72,4.6),(5,75,1.8),(7,74,4.6)),((0,75,2.8),(3,79,3.6),(7,74,2.8),(10,72,1.8)),((0,74,4.6),(5,72,1.8),(7,69,2.8),(10,66,1.8))][j%4]]
        P(ub(L if L>30 else L+12),t,.16); P(dbel(L+12 if L<36 else L),t,.08,-.2)
# ---- clip 31, orrery: a machine of planets. toy piano, sliding electric wave, small pipe organ, tine piano, wood escapement, sub bell; 15/16, chords a major third apart
@cached
def toyp(m):  # toy piano: a plastic hammer on a steel rod, a little sour above, short
    n,t=tt_(1.3); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.38)+.38*np.sin(2.76*w+.4)*np.exp(-t/.09)+.2*np.sin(2*w)*np.exp(-t/.2)+.12*np.sin(5.4*w)*np.exp(-t/.04)+.10*filt(R2.normal(size=n),[700,2600],'band')*np.exp(-t/.008)),.002,.15)
@cached
def onde(m,d,sl=0):  # a wave drawn with a ring on a wire: sl = semitones it slides in from
    n,t=tt_(d); f=f0(m)*2**(sl/12*np.exp(-t/.16))*(1+.0065*np.clip((t-.3)/.6,0,1)*np.sin(2*np.pi*5.2*t)); w=2*np.pi*np.cumsum(f)/SR
    return cut(norm(np.sin(w)+.3*np.sin(2*w+.5)+.17*np.sin(3*w)+.05*np.sin(5*w))*np.minimum(1,t/.18)*(1-.15*np.sin(2*np.pi*.35*t+m)),.03,.26)
@cached
def orgp(m,d):  # positive organ: a stopped 8' and an open 4' pipe, with the small breath at the start
    n,t=tt_(d); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)+.22*np.sin(3*w)+.07*np.sin(5*w)+.42*np.sin(2*w*1.0008)+.10*np.sin(4*w)+.12*norm(filt(R2.normal(size=n),[900,3200],'band'))*np.exp(-t/.05)),.045,.12)
@cached
def tine(m):  # electric piano: a tine near a pickup, bark at the attack
    n,t=tt_(1.8); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w+(.9*np.exp(-t/.22)+.12)*np.sin(w))*np.exp(-t/.62)+.10*np.sin(7.1*w)*np.exp(-t/.05)),.004,.2)
@cached
def esca(k):  # 0 low wooden tooth, 1 high tooth, 2 brass wheel brushed, 3 deep soft drum
    n,t=tt_(.6 if k==3 else .16)
    if k==3: return cut(norm(np.sin(2*np.pi*(52*t+1.8*(1-np.exp(-t/.05))))*np.exp(-t/.17)),.004,.08)
    if k==2: return cut(norm(filt(R2.normal(size=n),[4200,9000],'band')*np.exp(-t/.03)),.004,.03)
    f=(420,690)[k]; return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.008)),.001,.03)
@cached
def subb(m): n,t=tt_(3.); f=f0(m); return cut(norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,1.2),(2,.45,.9),(2.99,.2,.5),(4.2,.1,.25)))),.006,.4)
def orrery(t,j,i,mo,last):  # 15/16 as 3+3+2+3+2+2; roots E, C, G sharp turn in a circle of thirds; E lydian when hopeful
    e=.192; big=(0,3,6,8,11,13)
    if mo=='hopeful':
        B,c=[(40,(59,64,68,75)),(42,(58,64,66,73)),(45,(61,64,68,71)),(47,(59,63,66,70))][j%4]; r=(0,2,1,3,2,1,3,2,1,2,3,1,0,2,3)
        [M_(toyp(c[r[q]]+12),t+q*e,.048*(1.25 if q in big else .8),(-.4,.4)[q%2]) for q in range(15)]
        [M_(orgp(m,14.4*e),t,.022,p) for m,p in zip(c[:3],(-.3,0,.3))]
        [M_(onde(m,d*e,s),t+q*e,.05,.1) for q,m,d,s in[((0,80,7.6,-2),(8,82,3.6,0),(12,83,2.8,0)),((0,85,7.6,-2),(8,83,6.6,0)),((0,80,3.6,0),(4,83,3.6,0),(8,87,6.6,-4)),((0,85,3.6,0),(4,82,7.4,0),(12,78,2.8,0))][j%4]]
        P(ub(B),t,.18); P(ub(B+7),t+8*e,.12); P(ub(B),t+13*e,.07); K(esca(3),t,.13); [K(esca(k),t+q*e,g,p) for q,k,g,p in((3,1,.03,-.3),(6,1,.02,.2),(8,0,.035,.3),(11,1,.03,0),(13,2,.018,.4))]
    elif mo=='mystery':
        B,c=[(40,(55,59,64)),(36,(55,60,63)),(44,(56,59,63)),(36,(52,55,60))][j%4]
        M_(bow(c[0],14.6*e,1300,0),t,.05); M_(orgp(c[1],14.4*e),t,.028,-.25); M_(orgp(c[2],14.4*e),t,.022,.25)
        [P(tine(m),t+q*e,.10,p) for q,m,p in((0,c[0]+12,-.3),(3,c[2],.2),(8,c[1]+12,-.1),(11,c[2]+12,.35))]
        [M_(onde(m,d*e,s),t+q*e,.045,.05) for q,m,d,s in[((0,71,11,-5),(12,72,2.8,0)),((0,75,11,0),(12,72,2.8,0)),((0,71,7.5,0),(8,68,6.6,3)),((0,67,14,2),)][j%4]]
        P(subb(B),t,.17); [K(esca(q%8==0 and 0 or 1),t+q*e,.02,(-.35,.35)[q//2%2]) for q in(3,6,11,13)]
        if j%2: P(toyp(c[2]+24),t+10*e,.07,.45)
    else:
        B,c=[(40,(59,64,67)),(36,(60,63,67)),(44,(59,63,68)),(39,(58,63,66))][j%4]; L=B if B<42 else B-12
        [M_(stac(L+a),t+q*e,.085 if q in big else .05) for q,a in enumerate((0,12,7,12,0,12,8,12,0,12,7,12,0,11,12))]
        [P(tine(c[k%3]+(12 if k%2 else 0)),t+q*e,.075,(-.35,.35)[k%2]) for k,q in enumerate((1,4,7,9,12,14))]
        [M_(orgp(m,d*e),t+q*e,.030,p) for q,d in((0,2.4),(3,2.4),(6,1.6),(8,2.4),(11,1.6),(13,1.6)) for m,p in((c[0],-.3),(c[2],.3))]
        M_(onde(c[1]+12,14*e,-7 if j%2 else 5),t,.05,.1); K(esca(3),t,.30); K(esca(3),t+3*e,.14); K(esca(3),t+8*e,.24); K(esca(3),t+13*e,.16)
        [K(esca(0 if q in big else 1),t+q*e,.045,(-.4,.4)[q%2]) for q in range(15)]; [K(esca(2),t+q*e,.03,.2) for q in(6,11,13)]; P(ub(L if L>30 else L+12),t,.17)
BAR=dict(orrery=2.88,lament=3.6,jade=3.36,anvil=2.574,iron=2.8,khonsu=2.94,helheim=2.64,titan=3.0,norse=2.2,aksak=2.16,quark=2.144,abyss=3.1,savanna=2.4,tango=2.0,waltz=1.8,monk=2.04,raga=2.56,chase=1.47)
END=dict(orrery=((40,52,59,64,70),toyp),lament=((31,43,50,58,65),dbel),jade=((36,48,55,63,67),zhen),anvil=((33,45,57,64,71),hpan),iron=((35,47,54,59,62),feltp),khonsu=((44,56,59,63,68),qan),helheim=((41,53,56,60,65),icet),titan=((39,51,58,63,66),gam),norse=((37,49,56,64,68),kant),aksak=((35,47,54,59,66),sant),quark=((34,49,58,61,65),glas),abyss=((35,47,54,62,66),harp),savanna=((45,57,61,64,69),kora),tango=((43,55,58,62,67),pno),waltz=((41,57,60,65,77),box),monk=((40,52,56,59,64),lute),raga=((38,50,57,62,66),lambda m:sitar(m,2.,1)),chase=((36,48,60,63,67),stac))
def play(style):
    bar=BAR[style]; n=int((D-1.9)/bar); tend=n*bar; mood=None; j=0
    for i in range(n):
        t=i*bar; mo=[m['mood'] for m in PJ['music'] if m['from']<=t+bar*.4][-1]
        j=0 if mo!=mood else j+1; mood=mo; globals()[style](t,j,i,mo,i>n-6)
    ms,ins=END[style]; [P(ins(m),tend+.04*k,.3) for k,m in enumerate(ms)]; [M_(bow(m,D-tend-.7,1500,0),tend,.06) for m in ms[1:4]]
    if style=='chase': K(timp(36),tend,.5)
    plk[:]=filt(plk,dict(orrery=5200,lament=4600,jade=5000,anvil=4800,iron=4800,khonsu=5200,helheim=5000,titan=4600,norse=5200,aksak=5000,quark=5000,abyss=4600,savanna=5200,tango=4600,monk=3200,raga=3000,waltz=6000,chase=5000)[style],'low',1)  # take the edge off, a voice speaks over it
    print('score',style,n,'bars of',bar,'s, last chord at %.1f of %.1f'%(tend,D))
