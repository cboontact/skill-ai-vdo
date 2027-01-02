"""Fourteen scores that do not resemble each other. audio.py runs this file when script.json has "score": "waltz" | "monk" | "raga" | "chase" | "tango" | "savanna" | "abyss" | "quark" | "aksak" | "norse".
One steady pulse runs from the first bar to the last; the mood of each section (mystery = calm, tense = dark, hopeful = warm) decides what is played on it.
waltz: music box, electric piano, brushes, 3/4 in F      monk: lute, harpsichord, flute, low choir, frame drum, bells, 6/8 in E phrygian
raga: sitar, tanpura drone, tabla, singing bowl, 4/4 in D  chase: biting low strings, timpani, brass, theremin, 7/8 in C minor
tango: accordion, violin, piano, plucked bass, castanets, 3-3-2 beat in G minor / B flat
savanna: kora, balafon, talking drum, djembe, shaker, bell, voices, 12/8 in A mixolydian / F# minor
abyss: clay flute, harp, slit log drum, conch, whale song, slow 5/4 in B dorian
quark: glass bells and soft synth plucks in groups of 3+3+3+3+4 with echoes, sub bass, small clicks, wide synth chords, 4/4 in B flat minor / D flat
aksak: hammered dulcimer, clarinet, oud, goblet drum, ticking clock, low strings, 9/8 counted 2+2+2+3 in F sharp hijaz / B minor
hush: vibraphone with a turning motor, plucked upright bass, brushes on a snare, tuning forks, a soft flugelhorn, men breathing an open vowel, felt kick, swung 4/4 in D minor / B flat major (clip 39)
ooze: baritone guitar with tremolo, fuzz bass, bass clarinet, muted trumpet, glass bowls, finger snaps, 14/8 as 4+4+3+3 in C sharp minor / E major (clip 42)
cosmo: twelve-string guitar, bowed vibraphone, euphonium, bass flute, glockenspiel, rain stick, giant's skin drum, 10/8 as 4+3+3 in F minor / A flat lydian (clip 41)
pyre: flamenco nylon guitar and rolled strums, palms, box drum, castanets, cello, english horn, 12 beats of 3+3+2+2+2 in E phrygian / E major (clip 40)
avalon: wire-strung harp, viols, crumhorn, handbells, a woman humming, frame drum with a stick, 6/4 that turns between 3+3 and 2+2+2, C dorian / E flat major (clip 38)
somnia: wind-up comb box, bowed crystal rods, muted horns, theorbo, a tone that sinks, sleeping breath, rocking chair, slow 9/8 as 3+3+3, F sharp minor / A lydian, stacked major thirds in the dark (clip 37)
dash: palm-muted guitar, slap bass, steel drum, melodica, quick pulse of a synth, box drum, ticking hats, 10/8 as 3+3+2+2, A dorian / C lydian (clip 36)
coven: kalimba, chord zither strums, harmonium, plucked cello, recorder, heartbeat drum, tambourine, twigs, 11/8 as 3+3+3+2, E dorian / G lydian (clip 35)
pactum: tack piano, contrabassoon, wah trumpet, singing saw, finger snaps, pen nib, coffin drum, 15/8 as 4+4+4+3, D flat-second with raised third / F six (clip 34)
colossus: alphorns, marimba, blown bottles, a person whistling, tuba, shaken steel sheet, giant's step drum, 17/16 as 4+4+4+5 in B lydian / B with a flat second (clip 33)
abysm: sequencer bass, clavinet through a wah, phased string machine, a machine singing vowels, slapped plastic tubes, waterphone, gated drums, 13/8 as 3+2+3+2+3 in A octatonic / C lydian (clip 32)
orrery: toy piano, electric wave with slides (ondes), stopped organ pipes, tine piano, wooden escapement, sub bell, 15/16 as 3+3+2+3+2+2, chords a major third apart (E, C, G sharp) / E lydian (clip 31)
lament: duduk, hurdy-gurdy drone, bowed psaltery, one child humming, deep bell, goatskin drum and sand, slow 12/8 as 3+2+2+3+2 in G with a flat second / B flat (clip 30)
jianghu: guqin with thumb slides, mouth organ (sheng) chords, moon lute, cloud gongs, low xiao, great drums and bamboo clapper, 14/8 as 3+4+3+4 in E yu / G gong (clip 26)
xue: celesta, standing harp, muted viola, strings trembling at the bridge, finger cymbals, felt drum and brush, slow 8/8 as 5+3 in B flat without a third / E flat (clip 28)
yama: snakeskin lute, stone chimes, gourd flute, throat singer, barrel drum with an iron ring, pilgrim staff, 15/8 as 4+4+4+3 in D with a flat second / F (clip 27)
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
def guqin(m,b=0,d=2.6):  # seven-string silk zither, low and dry; the thumb slides b semitones along the lacquer after the pluck
    x=ks_(f0(m),d,.55,.9972); n=len(x); t=np.arange(n)/SR; u=np.clip((t-.16)/.28,0,1); q=b*u*u*(3-2*u)+.13*np.sin(2*np.pi*4.3*t)*np.clip((t-.45)/.3,0,1); p=np.cumsum(2**(q/12)); y=np.interp(np.minimum(p,n-1),np.arange(n),x); return cut(norm(filt(y,[60,2100],'band')+.05*filt(R2.normal(size=n),[500,1900],'band')*np.exp(-t/.02)),.003,.35)
guqin=cached(guqin)
@cached
def ruan(m): x=ks_(f0(m),.9,.6,.990); n=len(x); t=np.arange(n)/SR; return cut(norm(filt(x,[70,2400],'band')+.4*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.16)),.002,.1)  # moon lute: round and woody
def sheng(ms,d,g=.5):  # mouth organ: many small reeds breathing together
    n,t=tt_(d); y=np.zeros(n)
    for k,m in enumerate(ms): w=2*np.pi*f0(m)*t*(1+.0007*(k%3-1)); y+=np.sin(w)+.42*np.sin(2*w+k)+.36*np.sin(3*w)+.16*np.sin(4*w+1)+.13*np.sin(5*w)+.05*np.sin(7*w)
    return cut(norm(y*(1-g*.22*(1+np.sin(2*np.pi*3.4*t)))),.16,.3)
def xiao(m,d,sl=0):  # low end-blown flute, more breath than tone
    n,t=tt_(d); f=f0(m); w=2*np.pi*np.cumsum(f*2**(sl/12*np.exp(-t/.06))*(1+.005*np.minimum(1,t/.8)*np.sin(2*np.pi*4.2*t)))/SR; return cut(norm(np.sin(w)+.16*np.sin(2*w)+.09*np.sin(3*w)+.25*filt(R2.normal(size=n),[f*.9,f*2.6],'band')),.12,.25)
@cached
def qinh(m): n,t=tt_(2.6); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.9)+.35*np.sin(2*w)*np.exp(-t/.5)+.12*np.sin(3*w)*np.exp(-t/.25)),.003,.4)  # guqin harmonics
@cached
def yunl(m): n,t=tt_(1.6); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.5)+.4*np.sin(2.76*w)*np.exp(-t/.16)+.18*np.sin(5.4*w)*np.exp(-t/.05)),.002,.3)  # frame of ten small cloud gongs
@cached
def tgu(k):  # 0 row of great drums, 1 bamboo clapper, 2 hand on the drum's rim
    n,t=tt_(.9 if k==0 else .3); f=(58+34*np.exp(-t/.04),1240+0*t,205+70*np.exp(-t/.015))[k]; return cut(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(.24,.012,.05)[k])+(.18,.6,.35)[k]*filt(R2.normal(size=n),((120,700),(1200,4200),(500,2400))[k],'band')*np.exp(-t/(.03,.007,.014)[k])),.002,.06)
def jianghu(t,j,i,mo,last):  # 14/8 counted 3+4+3+4; G gong (G A B D E) when hopeful, E yu with a flat fifth when tense
    e=.19; hit=(0,3,7,10)
    if mo=='hopeful':
        B,c=[(43,(59,62,67,69)),(40,(59,64,67,71)),(36,(60,64,67,74)),(38,(57,62,69,74))][j%4]
        M_(sheng(c[:3],6.4*e),t,.050,-.2); M_(sheng((c[1],c[2],c[3]),6.4*e),t+7*e,.046,.2)
        [P(ruan(B+a),t+q*e,.17 if q in hit else .09,(-.3,.25)[q%2]) for q,a in((0,0),(2,12),(3,19),(5,12),(7,7),(8,12),(10,19),(11,24),(13,12))]
        ln=[((0,83),(3,86),(5,91),(7,86),(12,83)),((0,83),(3,81),(7,79),(9,81),(10,83)),((0,88),(3,86),(5,83),(7,79),(11,81)),((0,81),(3,83),(4,86),(7,81))][j%4]
        [P(yunl(m-12*((j//4)%2)),t+q*e,.075,.3) for q,m in ln]
        if j%2: M_(xiao((71,71,76,74)[j%4],6*e,-2),t+7*e,.06,-.25)
        K(tgu(0),t,.2); K(tgu(0),t+7*e,.13); [K(tgu(2),t+q*e,g,.2) for q,g in((3,.06),(5,.035),(10,.07),(12,.04))]; [K(tgu(1),t+q*e,.03,-.3) for q in(3,10)]
    elif mo=='mystery':
        B,c=[(40,(64,71,76)),(36,(67,71,74)),(45,(64,69,76)),(47,(66,71,74))][j%4]
        P(guqin(B,0),t,.21,-.1); P(guqin(B+12,(3,2,3,-2)[j%4]),t+3*e,.15,.15); P(guqin(B+19 if j%2 else B+15 if j%4!=2 else B+14,-2 if j%2 else 0),t+10*e,.11,-.15)
        [P(qinh(c[k]),t+q*e,g,p) for q,k,g,p in((5,0,.10,.35),(7,1,.12,-.35),(12,2,.07,.4))]
        [M_(xiao(m,d*e,-2 if k==0 else 0),t+q*e,.07,-.1) for k,(q,m,d) in enumerate([((0,71,6),(7,67,3),(10,64,3.8)),((1,62,5.6),(7,64,6.4)),((0,69,3),(3,71,3.6),(7,64,6.4)),((0,66,6),(7,67,2.8),(10,59,3.8))][j%4])]
        M_(sheng((B+12,B+19),13*e,.8),t,.022,.3); K(tgu(0),t,.13); K(tgu(1),t+7*e,.04,.3); K(tgu(1),t+10*e,.025,-.3)
    else:
        B,c=[(40,(52,59,64)),(40,(52,58,64)),(43,(55,59,62)),(38,(50,57,62))][j%4]
        [P(ruan(B+a),t+q*e,.20 if q in hit else .11,(-.25,.25)[q%2]) for q,a in enumerate((0,12,7,12,0,12,10,12,0,12,7 if j%4!=1 else 6,12,10,12))]
        P(guqin(c[0]-12,0),t,.17,-.2); P(guqin(c[1],(2,-1,3,2)[j%4]),t+7*e,.14,.25)
        M_(sheng((c[0]+12,c[1]+(0 if j%4!=1 else 12),c[2]+(3 if j%4==0 else 0)),2.2*e,0),t+3*e,.045,.2); M_(sheng((c[0]+12,c[2]),3.4*e,0),t+10*e,.045,-.2)
        M_(bow(B if B>42 else B+12,13.2*e,1000,0),t,.05); M_(bow(B+7 if j%4!=1 else B+6,6.4*e,900,0),t+7*e,.035)
        if j%2: P(yunl((79,82,78,81)[j%4]),t+12*e,.06,-.4)
        [K(tgu(0),t+q*e,g) for q,g in((0,.28),(3,.15),(5,.09),(7,.22),(10,.18),(12,.10))]; [K(tgu(2),t+q*e,g,.3) for q,g in((1,.04),(2,.06),(6,.07),(8,.04),(9,.05),(13,.08))]; [K(tgu(1),t+q*e,.045,-.35) for q in(3,10)]
def sanx(m):  # three-string lute with a snakeskin belly: short, nasal, a slap with every note
    x=ks_(f0(m),.8,1.,.987); n=len(x); t=np.arange(n)/SR; return cut(norm(filt(x,[130,3000],'band')+.25*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.1)+.4*filt(R2.normal(size=n),[250,1500],'band')*np.exp(-t/.01)),.001,.1)
sanx=cached(sanx)
@cached
def lith(m): n,t=tt_(2.2); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.5)+.42*np.sin(1.52*w+.5)*np.exp(-t/.22)+.3*np.sin(2.44*w)*np.exp(-t/.14)+.12*np.sin(3.9*w)*np.exp(-t/.05)),.001,.3)  # hanging stone chime
def hulu(m,d,sl=0):  # gourd flute: a free reed, round and nasal, the drone pipe a fourth lower
    n,t=tt_(d); q=2**(sl/12*np.exp(-t/.08))*(1+.006*np.minimum(1,t/.7)*np.sin(2*np.pi*5*t)); w=2*np.pi*np.cumsum(f0(m)*q)/SR; v=2*np.pi*f0(m-5)*t; return cut(norm(np.sin(w)+.12*np.sin(2*w)+.38*np.sin(3*w)+.16*np.sin(5*w)+.06*np.sin(7*w)+.16*np.sin(v)+.06*np.sin(3*v)),.07,.16)
def thrt(m,d,a=7,b=10):  # throat singer: one deep note, the mouth picks partial a and glides to b
    n,t=tt_(d); w=2*np.pi*f0(m)*t*(1+.0008*np.sin(2*np.pi*3*t)); c=a+(b-a)*np.sin(np.pi*np.clip(t/d,0,1))**2; return cut(norm(sum(np.sin(h*w+h*h)*(h**-1.1+.55*np.exp(-((h-c)/.7)**2)) for h in range(1,15))),.35,.5)
@cached
def hdru(k):  # 0 barrel drum with a loose iron ring, 1 stick on its shell, 2 rings of a pilgrim's staff
    n,t=tt_((1.1,.25,.5)[k]); return cut(norm(np.sin(2*np.pi*np.cumsum(50+44*np.exp(-t/.05))/SR)*np.exp(-t/.3)+.5*np.sin(2*np.pi*131*t)*np.exp(-t/.09)+.2*filt(R2.normal(size=n),[700,2600],'band')*np.exp(-t/.05)*(.5+.5*np.sign(np.sin(2*np.pi*31*t))) if k==0 else np.sin(2*np.pi*760*t)*np.exp(-t/.014)+.5*filt(R2.normal(size=n),[500,2500],'band')*np.exp(-t/.01) if k==1 else sum(np.sin(2*np.pi*f*t+f)*np.exp(-t/q) for f,q in((2217,.13),(2960,.1),(3729,.08),(4699,.05)))),.002,.08)
def yama(t,j,i,mo,last):  # 15/8 counted 4+4+4+3, D with a flat second (D Eb G A C); F and B flat when hopeful
    e=.156; hit=(0,4,8,12)
    if mo=='hopeful':
        B,c=[(41,(60,65,69)),(46,(58,65,70)),(38,(57,62,69)),(43,(58,62,67))][j%4]
        [P(sanx(B+a),t+q*e,.15 if q in hit else .08,(-.3,.3)[q%2]) for q,a in((0,0),(2,12),(3,19),(4,12),(6,16 if j%4<2 else 15),(7,19),(8,24),(10,19),(11,12),(12,7),(14,12))]
        [P(lith(c[k]+12),t+q*e,.085,p) for q,k,p in((0,2,.35),(5,1,-.35),(9,0,.2))]
        ln=[((0,77,4),(4,81,4),(8,79,6)),((0,77,3),(4,74,4),(8,77,6)),((0,81,4),(4,84,3.6),(8,81,6)),((0,79,4),(4,77,4),(8,74,6))][j%4]
        [M_(hulu(m-12,d*e,-2 if q==0 else 0),t+q*e,.05,-.15) for q,m,d in ln]
        M_(bow(B+12,14.5*e,1300,0),t,.045); K(hdru(0),t,.17); K(hdru(0),t+8*e,.10); [K(hdru(1),t+q*e,.045,.3) for q in(4,12)]; K(hdru(2),t+12*e,.03,-.3)
    elif mo=='mystery':
        B,c=[(38,(62,69,75)),(38,(62,67,74)),(43,(62,67,70)),(45,(64,69,75))][j%4]
        M_(thrt(38 if j%4<2 else 43 if j%4==2 else 45,15*e,(7,8,6,7)[j%4],(10,9,9,8)[j%4]),t,.075)
        [P(sanx(B+a),t+q*e,g,.1) for q,a,g in((0,0,.18),(3,12,.10),(8,7 if j%4!=3 else 6,.13),(11,13 if j%2 else 12,.09))]
        [P(lith(c[k]),t+q*e,.11,p) for q,k,p in((4,0,-.35),(7,1,.35),(12,2,-.1))]
        if j%2: M_(hulu((62,63,67,69)[j%4],6*e,-1),t+8*e,.045,.25)
        K(hdru(0),t,.12); K(hdru(2),t+12*e,.045,.3)
    else:
        B,c=[(38,(50,57,63)),(38,(50,56,62)),(39,(51,58,62)),(36,(48,55,63))][j%4]
        [P(sanx(B+a),t+q*e,.21 if q in hit else .115,(-.25,.25)[q%2]) for q,a in enumerate((0,12,0,13 if j%4<2 else 12,0,12,7,12,0,12,0,7,0,12,6 if j%4==1 else 7))]
        [M_(brass(m,2.4*e),t+q*e,g,p) for q,m,g,p in((4,c[0],.04,-.2),(8,c[1],.04,.2),(12,c[2]-12,.045,0))]
        M_(thrt(B,15*e,5,8),t,.06); M_(bow(B+12,14*e,900,0),t,.035)
        if j%2: [P(lith(m),t+q*e,.075,.35) for q,m in((12,75),(13,74),(14,68 if j%4==1 else 67))]
        [K(hdru(0),t+q*e,g) for q,g in((0,.27),(4,.17),(6,.09),(8,.21),(12,.19),(13,.10))]; [K(hdru(1),t+q*e,g,.3) for q,g in((2,.06),(5,.045),(10,.06),(14,.05))]; K(hdru(2),t+8*e,.035,-.35)
def xcel(m): n,t=tt_(1.9); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.6)+.4*np.sin(4*w)*np.exp(-t/.13)+.07*np.sin(10.2*w)*np.exp(-t/.03)),.0015,.3)  # celesta: steel plates over wooden boxes
xcel=cached(xcel)
def xkon(m): a=ks_(f0(m),2.4,.4,.998); b=ks_(f0(m)*1.0016,2.4,.34,.998); n,t=tt_(2.4); return cut(norm(norm(a[:n])+.7*norm(b[:n])+.3*np.sin(2*np.pi*f0(m)*t)*np.exp(-t/.8)),.002,.5)  # standing harp with double strings
xkon=cached(xkon)
def xvla(m,d,sl=0):  # dark viola with a mute, slides into the note
    n,t=tt_(d); f=f0(m+sl*np.exp(-t/.07))*(1+.0045*np.minimum(1,t/.5)*np.sin(2*np.pi*5.3*t)); w=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*w+h)*h**-1.25*(1.5 if h in(2,3) else 1) for h in range(1,11)); return cut(norm(filt(x+.05*R2.normal(size=n)*np.sin(w)**2,2300,'low'))*np.minimum(1,.25+t/.28),.05,.22)
xvla=cached(xvla)
def xice(m,d):  # strings at the bridge, trembling: frost on glass
    n,t=tt_(d); x=sum(2*((f0(m+c)*t+p)%1)-1 for c,p in((-.05,.2),(.04,.7),(12.02,.4))); return cut(norm(filt(x,[700,4200],'band')*(.62+.38*np.sin(2*np.pi*9.5*t+1))),.35,.5)
xice=cached(xice)
def xcym(k): n,t=tt_(1.8); f=(2510,2090)[k]; return cut(norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,.6),(1.004,.9,.6),(2.73,.3,.2),(5.2,.12,.07)))),.001,.3)  # finger cymbals
xcym=cached(xcym)
def xdru(k):
    n,t=tt_((1.1,.42,.12)[k])
    if k==0: return cut(norm(np.sin(2*np.pi*np.cumsum(62+34*np.exp(-t/.03))/SR)*np.exp(-t/.26)+.12*filt(R2.normal(size=n),[90,700],'band')*np.exp(-t/.04)),.003,.2)  # felt beater
    if k==1: return cut(norm(filt(R2.normal(size=n),[900,5200],'band')*np.sin(np.pi*np.minimum(1,t/.42))**1.6),.01,.05)  # brush, a step in snow
    return cut(norm(np.sin(2*np.pi*840*t)*np.exp(-t/.016)+.5*np.sin(2*np.pi*1510*t)*np.exp(-t/.008)),.001,.03)  # rim
xdru=cached(xdru)
def xue(t,j,i,mo,last):  # slow 8/8 counted 5+3, B flat C E flat F A flat without a third; E flat when hopeful, G flat enters when dark
    e=.31
    if mo=='hopeful':
        B,c=[(39,(63,67,70)),(44,(60,63,68)),(41,(60,65,68)),(46,(58,65,70))][j%4]
        [P(xkon(B+a),t+q*e,.15 if q in(0,5) else .085,(-.3,.3)[int(q*2)%2]) for q,a in((0,0),(1,12),(2,19),(3,24),(4,19),(5,12),(6,19),(7,28 if j%4<2 else 24))]
        [P(xcel(c[k]+12),t+q*e,.075,p) for q,k,p in((.5,2,.35),(2.5,1,-.35),(5.5,2,.3),(6.5,0,-.2))]
        ln=[((0,70,3),(3,75,2),(5,77,3)),((0,79,3),(3,75,2),(5,72,3)),((0,72,2),(2,75,3),(5,77,3)),((0,75,3),(3,74,2),(5,70,3))][j%4]
        [M_(xvla(m,d*e,-1 if q==0 else 0),t+q*e,.062,-.1) for q,m,d in ln]
        M_(bow(B+12,7.6*e,1300,0),t,.045); K(xdru(0),t,.15); K(xdru(0),t+5*e,.10); [K(xdru(1),t+q*e,.035,p) for q,p in((2,.3),(4,-.3),(7,.3))]; K(xcym(0),t+3*e,.018,.4)
    elif mo=='mystery':
        B,c=[(34,(65,70,72)),(39,(63,68,70)),(32,(63,65,72)),(41,(60,65,68))][j%4]
        [P(xkon(B+a),t+q*e,g,.12) for q,a,g in((0,12,.17),(2.5,19,.09),(5,24,.12),(6.5,19,.07))]
        [P(xcel(c[k]+12),t+q*e,g,p) for q,k,g,p in((1,2,.085,-.35),(3,1,.07,.35),(4,0,.06,0),(7,1,.07,-.3))]
        M_(xice(c[0]+12,7.8*e),t,.02,(-.4,.4)[j%2]); M_(bow(B+12,7.6*e,900,0),t,.045)
        if j%2: M_(xvla((65,63,70,60)[j%4],3.4*e,-1),t+4.5*e,.05,.2)
        K(xdru(0),t,.09); [K(xdru(1),t+q*e,.03,p) for q,p in((3,-.3),(6,.3))]; K(xcym(1),t+5*e,.022,-.35)
    else:
        B,c=[(34,(58,65,66)),(34,(58,63,65)),(42,(58,61,66)),(41,(57,60,65))][j%4]
        [P(xkon(B+a),t+q*e/2,.17 if q in(0,6,10) else .09,(-.25,.25)[q%2]) for q,a in enumerate((0,12,19,12,24,12,0,12,19,12,0,12,19,20 if j%4<2 else 18,19,12))]
        [M_(xvla(m-12,1.9*e,1),t+q*e,.055,p) for q,m,p in((0,c[2],-.2),(3,c[1],.2),(5,c[2],0))]
        M_(xice(c[1]+12,7.8*e),t,.024,(-.4,.4)[j%2]); M_(bow(B,7.6*e,800,0),t,.05); M_(brass(B+12,2.6*e),t+5*e,.03)
        [P(xcel(m),t+q*e,.05,.35) for q,m in((4,78),(4.5,77),(7,75 if j%2 else 72))]
        [K(xdru(0),t+q*e,g) for q,g in((0,.23),(2,.08),(3,.14),(5,.21),(6.5,.10))]; [K(xdru(2),t+q*e,g,p) for q,g,p in((1,.05,.3),(4,.06,-.3),(6,.05,.3),(7.5,.045,-.3))]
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
# ---- clip 32, abysm: neon rot in a place without clocks. sequencer bass, clavinet through a wah, phased string machine, a machine that sings vowels, slapped plastic tubes, waterphone, gated drums; 13/8, A octatonic / C lydian
@cached
def seqb(m,b=1.):  # analog sequencer bass: a saw whose filter shuts at once
    n,t=tt_(.5); w=2*np.pi*f0(m)*t; c=(420+2600*b*np.exp(-t/.06))/f0(m); return cut(norm(sum(np.sin(h*w)/h/(1+(h/c)**4) for h in range(1,26)))*np.exp(-t/.2),.003,.08)
@cached
def clvn(m):  # clavinet: struck string, a wah that opens and closes
    n,t=tt_(.9); w=2*np.pi*f0(m)*t; p=700+1500*np.sin(np.pi*np.minimum(1,t/.34)); return cut(norm(sum(np.sin(h*w)*abs(np.sin(h*.55))/h**.7*(.12+np.exp(-((h*f0(m)-p)/520)**2)) for h in range(1,15)))*np.exp(-t/.22),.002,.12)
@cached
def phsr(m,d):  # string machine through a slow phaser
    n,t=tt_(d); x=0
    for q,(dt,ph) in enumerate(((-.0022,0),(.0004,2.1),(.0026,4.2))):
        w=2*np.pi*f0(m)*(1+dt)*t; x=x+sum(np.sin(h*w+ph*h)/h*(1-.75*np.cos(h*.9+2*np.pi*.16*t+q)**8) for h in range(1,12))
    return cut(norm(filt(x,3400,'low'))*np.minimum(1,t/.3),.03,.45)
@cached
def vowl(m,d,a=0):  # a machine that sings: the mouth goes from oo to ah (a=0) or from ee to oh (a=1)
    n,t=tt_(d); u=np.clip(t/d*1.3,0,1); w=2*np.pi*np.cumsum(f0(m)*(1+.005*np.sin(2*np.pi*4.6*t)*np.clip(t-.4,0,1)))/SR; F=((330,760,820,1220),(290,520,2250,880))[a]; A=F[0]+(F[1]-F[0])*u; B=F[2]+(F[3]-F[2])*u
    return cut(norm(sum(np.sin(h*w+h*h*.3)*(np.exp(-((h*f0(m)-A)/150)**2)+.6*np.exp(-((h*f0(m)-B)/190)**2)+.05/h) for h in range(1,18)))*np.minimum(1,t/.22),.03,.4)
@cached
def tubu(m): n,t=tt_(.7); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w+1.2*np.exp(-t/.02))*np.exp(-t/.13)+.35*np.sin(2.01*w)*np.exp(-t/.06)+.5*filt(R2.normal(size=n),[300,1500],'band')*np.exp(-t/.012)),.002,.1)
@cached
def wphn(k): n,t=tt_(4.); b=1+.05*np.sin(2*np.pi*(.5+.2*k)*t+k); w=2*np.pi*np.cumsum(b)/SR; return cut(norm(sum(np.sin(w*f+i)*a*(.5+.5*np.sin(2*np.pi*(.7+.31*i)*t+i)) for i,(f,a) in enumerate(((440+37*k,1),(667+41*k,.8),(1013+29*k,.6),(1391,.4),(1877,.2)))))*np.sin(np.pi*np.minimum(1,t/3.9))**1.3,.05,.4)
@cached
def gdrm(k):  # 0 boom, 1 gated tom, 2 hand clap machine, 3 closed ticking noise
    n,t=tt_((.5,.42,.3,.07)[k]); r=R2.normal(size=n)
    if k==0: x=np.sin(2*np.pi*(47*t+2.4*(1-np.exp(-t/.04))))*np.exp(-t/.16)
    elif k==1: x=(np.sin(2*np.pi*(96*t+3*(1-np.exp(-t/.07))))+.35*filt(r,[250,2600],'band'))*np.where(t<.24,1-.6*t/.24,.4*np.exp(-(t-.24)/.02))
    elif k==2: x=filt(r,[900,3200],'band')*(np.exp(-(t%.011)/.004)*(t<.033)+np.exp(-t/.07)*.7)
    else: x=filt(r,[5000,9500],'band')*np.exp(-t/.014)
    return cut(norm(x),.002,.05)
def abysm(t,j,i,mo,last):  # 13/8 as 3+2+3+2+3
    e=.226; big=(0,3,5,8,10)
    if mo=='hopeful':
        B,c=[(36,(55,59,64,66)),(43,(55,59,62,66)),(40,(55,59,62,64)),(38,(54,57,62,64))][j%4]
        [M_(phsr(m,12.6*e),t,.026,p) for m,p in zip(c[:3],(-.35,0,.35))]; M_(vowl(c[3]+(0 if j%2 else 5),12*e,0),t,.034,.1)
        [P(clvn(c[k%4]+(12 if k in(2,5,6) else 0)),t+q*e,.075,(-.4,.4)[k%2]) for k,q in enumerate((0,2,3,5,7,8,10,12))]
        [P(tubu(B+a),t+q*e,.17,.1) for q,a in((0,0),(3,7),(5,12),(8,7),(10,0))]; K(gdrm(0),t,.15); K(gdrm(0),t+8*e,.1); [K(gdrm(3),t+q*e,.022,(-.3,.3)[q%2]) for q in range(1,13,2)]; K(gdrm(2),t+5*e,.035)
    elif mo=='mystery':
        B,c=[(33,(57,60,64)),(36,(55,60,63)),(33,(57,60,66)),(39,(55,58,63))][j%4]
        M_(phsr(c[0],12.6*e),t,.030,-.3); M_(phsr(c[2],12.6*e),t,.022,.3); M_(vowl(c[1],(7.6 if j%2 else 12)*e,1),t,.036,0); j%2 and M_(vowl(c[2],4.6*e,0),t+8*e,.034,.1)
        [P(tubu(B+a),t+q*e,.13,p) for q,a,p in((0,0,0),(5,12,-.2),(10,7,.2))]; M_(wphn(j%3),t+(2 if j%2 else 6)*e,.018,(-.5,.5)[j%2]); [P(clvn(c[k]),t+q*e,.045,(-.4,.3,.45)[k]) for k,q in((0,3),(2,8),(1,11))]; K(gdrm(0),t,.09)
    else:
        B,c=[(33,(57,60,63)),(36,(57,60,66)),(39,(58,63,66)),(30,(57,60,66))][j%4]
        [M_(seqb(B+a,1. if q in big else .5),t+q*e,.105 if q in big else .062) for q,a in enumerate((0,12,0,1,12,0,12,3,0,12,1,0,12))]
        [M_(phsr(m,d*e),t+q*e,.030,p) for q,d in((0,4.8),(5,4.8),(10,2.8)) for m,p in((c[0],-.35),(c[2],.35))]; M_(vowl(c[1]+(12 if j%2 else 0),12*e,j%2),t,.032,.05)
        [P(clvn(c[k%3]+12*(k%2)),t+q*e,.052,(-.45,.45)[k%2]) for k,q in enumerate((1,4,6,9,12))]
        K(gdrm(0),t,.26); K(gdrm(0),t+5*e,.18); K(gdrm(0),t+10*e,.14); [K(gdrm(1),t+q*e,g,p) for q,g,p in((3,.09,-.2),(8,.11,.2))]; K(gdrm(2),t+8*e,.05); [K(gdrm(3),t+q*e,.02) for q in(2,6,7,11,12)]
        if j%4==2: M_(wphn(2),t+3*e,.016,-.4)
# ---- clip 33, colossus: giants who walk between stars. alphorns, marimba, blown bottles, a person whistling, tuba, steel sheet, big skins; 17/16, B lydian / B flat-second dark
@cached
def alph(m,d):  # alphorn: slow soft lip, open tube, wide air
    n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*(1-.012*np.exp(-t/.07)+.0025*np.sin(2*np.pi*4.1*t)))/SR; b=np.minimum(1,t/.16)*(1-.25*np.exp(-t/.5)); return cut(norm(sum(np.sin(h*w+h)*a*b**(h*.45) for h,a in enumerate((1,.85,.62,.4,.24,.13,.07),1))+.05*filt(R2.normal(size=n),[300,1400],'band'))*b,.03,.3)
@cached
def mrmb(m): n,t=tt_(1.1); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.28)+.3*np.sin(3.93*w)*np.exp(-t/.05)+.09*np.sin(9.6*w)*np.exp(-t/.015)+.12*filt(R2.normal(size=n),[250,1200],'band')*np.exp(-t/.008)),.002,.1)
@cached
def botl(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)+.12*np.sin(2*w)+.05*np.sin(3*w)+.34*norm(filt(R2.normal(size=n),[f0(m)*.8,f0(m)*2.4],'band'))*(.5+1.2*np.exp(-t/.05))),.06,.16)
@cached
def whsl(m,d,sl=0): n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*2**(sl/12*np.exp(-t/.09))*(1+.007*np.sin(2*np.pi*5.6*t)*np.clip((t-.25)/.4,0,1)))/SR; return cut(norm(np.sin(w)+.03*np.sin(2*w)+.05*filt(R2.normal(size=n),[1200,4200],'band')),.04,.14)
@cached
def tubb(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; b=np.minimum(1,t/.05)*np.exp(-t/(d*1.1)); return cut(norm(sum(np.sin(h*w)*a*b**(h*.35) for h,a in enumerate((1,.95,.7,.45,.25,.12),1))),.012,.09)
@cached
def stsh(k): n,t=tt_(3.2); r=R2.normal(size=n); return cut(norm(filt(r,[70,420],'band')*(1+.7*np.sin(2*np.pi*(5+k)*t))+.5*filt(r,[600,2600],'band')*np.sin(2*np.pi*(7.3+k)*t)**2)*np.minimum(1,t/(.7 if k else .06))*np.exp(-t/1.1),.02,.4)
@cached
def bskn(k):  # 0 giant's step, 1 hollow skin, 2 rim of wood
    n,t=tt_((.9,.5,.12)[k]); r=R2.normal(size=n)
    return cut(norm((np.sin(2*np.pi*(41*t+1.9*(1-np.exp(-t/.05))))*np.exp(-t/.26)+.1*filt(r,[80,500],'band')*np.exp(-t/.05)) if k==0 else (np.sin(2*np.pi*(104*t+1.4*(1-np.exp(-t/.03))))*np.exp(-t/.12)+.2*filt(r,[200,900],'band')*np.exp(-t/.03)) if k==1 else (np.sin(2*np.pi*930*t)+.6*np.sin(2*np.pi*1490*t))*np.exp(-t/.014)),.002,.08)
def colossus(t,j,i,mo,last):  # 17/16 as 4+4+4+5
    e=.17; big=(0,4,8,12)
    if mo=='hopeful':
        B,c=[(35,(59,63,66,70)),(37,(56,61,65,68)),(42,(58,61,66,70)),(40,(56,59,63,68))][j%4]
        [M_(mrmb(c[r]+(12 if q%4==2 else 0)),t+q*e,.062*(1.3 if q in big else .85),(-.35,.35)[q%2]) for q,r in enumerate((0,1,2,3,2,1,0,2,1,3,2,1,0,1,2,3,1))]
        [M_(alph(m,d*e),t+q*e,.046,p) for q,m,d,p in((0,B+12,8,-.2),(8,c[1],8.6,.2))]; [M_(botl(c[k],3.4*e),t+q*e,.024,(-.3,.3)[k%2]) for k,q in((0,0),(2,4),(1,8),(3,12))]
        [M_(whsl(m,d*e,s),t+q*e,.030,.1) for q,m,d,s in[((0,83,6,-2),(6,85,2,0),(8,87,8,0)),((0,85,3.6,0),(4,80,3.6,0),(8,82,8.4,2)),((0,78,3.6,-3),(4,82,3.6,0),(8,85,8.4,0)),((0,87,5.6,0),(6,85,2,0),(8,83,4,0),(12,80,4.6,0))][j%4]]
        P(tubb(B,3.6*e),t,.17); P(tubb(B+7,3*e),t+8*e,.12); K(bskn(0),t,.15); K(bskn(1),t+8*e,.07); [K(bskn(2),t+q*e,.018,(-.3,.3)[q%2]) for q in(4,10,12,15)]
    elif mo=='mystery':
        B,c=[(35,(54,59,62)),(36,(55,60,64)),(35,(54,59,62)),(31,(55,59,62))][j%4]
        M_(alph(B+12,16*e),t,.045,-.15); j%2 and M_(alph(c[1],8*e),t+8*e,.034,.25); [M_(botl(m,15.6*e),t,.026,p) for m,p in((c[0],-.35),(c[2],.35))]
        [P(mrmb(m),t+q*e,.085,p) for q,m,p in((0,c[0],-.3),(4,c[2]+12,.3),(8,c[1],0),(12,c[2],-.2),(14,c[1]+12,.4))]; M_(whsl((78,79,74,71)[j%4],7*e,-1),t+4*e,.020,.05); K(bskn(0),t,.12); K(bskn(0),t+12*e,.06); K(stsh(1),t,.010,(-.5,.5)[j%2])
    else:
        B,c=[(35,(59,62,66)),(36,(60,64,67)),(35,(59,62,67)),(33,(57,60,64))][j%4]
        [M_(tubb(B+a,1.8*e),t+q*e,.11,(-.1,.1)[q%2]) for q,a in((0,0),(2,0),(4,7),(6,0),(8,1),(10,0),(12,7),(14,6),(16,0))]
        [M_(mrmb(c[k%3]+12*(k%2)),t+q*e,.058,(-.4,.4)[k%2]) for k,q in enumerate((1,3,5,7,9,11,13,15))]; [M_(alph(m,d*e),t+q*e,.046,p) for q,m,d,p in((0,c[0],4.6,-.3),(4,c[1],4.6,.3),(8,c[2],8.4,0))]; [M_(botl(c[k],2*e),t+q*e,.022) for k,q in((2,0),(1,4),(2,8),(0,12))]
        K(bskn(0),t,.27); K(bskn(0),t+4*e,.13); K(bskn(0),t+8*e,.22); K(bskn(1),t+12*e,.12); K(bskn(1),t+14*e,.09); [K(bskn(2),t+q*e,.022) for q in(2,6,10,15)]
        if j%2: K(stsh(0),t+8*e,.014,.4)
# ---- clip 34, pactum: the devil at the bar with a pen. tack piano, contrabassoon, wah trumpet, singing saw, finger snaps, pen nib, coffin drum; 15/8 as 4+4+4+3, D with flat second and raised third / F six
@cached
def tackp(m):  # upright piano with tacks in the hammers, two strings apart
    n,t=tt_(1.3); f=f0(m); return cut(norm(sum(h**-.8*(np.sin(2*np.pi*f*c*h*t)*np.exp(-t*(1.6+.55*h))) for h in range(1,9) for c in(.9988,1.0012))+.35*filt(R2.normal(size=n),[1500,5000],'band')*np.exp(-t/.006)),.001,.1)
@cached
def cbsn(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; b=np.minimum(1,t/.04)*np.exp(-t/(d*1.6)); return cut(norm(sum(np.sin(h*w+.4*h)*a for h,a in enumerate((.7,1,.9,.55,.6,.3,.2,.12),1))*b),.012,.07)
@cached
def wahm(m,d,sl=0):  # trumpet with a plunger: the mouth opens and shuts
    n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*2**(sl/12*np.exp(-t/.06))*(1+.006*np.sin(2*np.pi*5.4*t)*np.clip((t-.2)/.3,0,1)))/SR; o=.5-.5*np.cos(2*np.pi*np.minimum(1,t/d*1.15)); return cut(norm(sum(np.sin(h*w)*np.exp(-((h-(1+4.2*o))/1.7)**2) for h in range(1,9))),.02,.08)
@cached
def sawm(m,d,sl=-2): n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*2**(sl/12*np.exp(-t/.14))*(1+.014*np.sin(2*np.pi*5.8*t)*np.clip(t/.4,0,1)))/SR; return cut(norm(np.sin(w)+.06*np.sin(2*w)+.02*np.sin(3*w)),.09,.2)
@cached
def snpr(k):  # 0 coffin drum, 1 finger snap, 2 pen nib, 3 brush
    n,t=tt_((.8,.12,.09,.3)[k]); r=R2.normal(size=n)
    return cut(norm((np.sin(2*np.pi*(52*t+1.6*(1-np.exp(-t/.04))))*np.exp(-t/.2)+.25*np.sin(2*np.pi*173*t)*np.exp(-t/.05)+.1*filt(r,[90,600],'band')*np.exp(-t/.03)) if k==0 else filt(r,[1100,2600],'band')*np.exp(-t/.013) if k==1 else filt(r,[2600,5200],'band')*np.sin(np.pi*np.minimum(1,t/.09))*(.4+.6*np.sin(2*np.pi*70*t)**2) if k==2 else filt(r,[1500,5000],'band')*np.sin(np.pi*np.minimum(1,t/.3))**2),.002,.03)
def pactum(t,j,i,mo,last):  # 15/8 as 4+4+4+3
    e=.19; big=(0,4,8,12)
    if mo=='hopeful':
        B,c=[(41,(57,60,65,67)),(38,(57,60,62,65)),(43,(58,62,65,69)),(36,(58,60,64,67))][j%4]
        [P(cbsn(B+a,1.7*e),t+q*e,.12) for q,a in((0,0),(4,7),(8,0),(12,7))]; [P(tackp(m),t+q*e,.030,p) for q in(2,6,10,14) for m,p in((c[0],-.3),(c[1],-.1),(c[3],.25))]
        [P(tackp(c[r]+12),t+q*e,.042,.35) for q,r in[((1,0),(3,2),(5,3),(9,1)),((0,3),(3,1),(7,2),(11,0)),((1,2),(5,1),(8,3),(13,2)),((3,1),(4,2),(7,3),(12,1))][j%4]]
        [M_(sawm(m,d*e,s),t+q*e,.028,.1) for q,m,d,s in[((0,81,7,-2),(8,79,6.6,2)),((0,77,7,2),(8,74,6.6,3)),((0,77,3.8,-3),(4,79,3.8,-2),(8,82,6.6,-3)),((0,79,7,3),(8,76,6.6,3))][j%4]]
        K(snpr(0),t,.10); K(snpr(0),t+8*e,.06); [K(snpr(1),t+q*e,.030,(-.35,.35)[k%2]) for k,q in enumerate((4,12))]; [K(snpr(3),t+q*e,.012) for q in(2,6,10)]
    elif mo=='mystery':
        B,c=[(38,(57,62,66)),(39,(58,63,67)),(38,(57,60,66)),(36,(58,60,64))][j%4]
        M_(cbsn(B,5*e),t,.085,-.1); M_(cbsn(B+(7,7,6,7)[j%4],4*e),t+8*e,.06,.1)
        [P(tackp(m),t+q*e,.055,p) for q,m,p in((0,c[2]+12,.3),(3,c[1]+12,-.3),(6,c[0]+12,.1),(11,c[2],-.2))]; j%2==0 and M_(sawm((74,75,78,79)[(j//2)%4],9*e,-1),t+3*e,.018,.15); j%2 and M_(wahm(c[1]+12,3.4*e,-1),t+4*e,.022,-.25)
        [K(snpr(1),t+q*e,.026,(-.4,.4)[k%2]) for k,q in enumerate((4,12))]; [K(snpr(2),t+q*e,.014,.2) for q in(7,8,9,14)]; K(snpr(0),t,.09)
    else:
        B,c=[(38,(57,62,66)),(39,(58,63,67)),(36,(58,63,67)),(33,(57,61,64))][j%4]
        [P(cbsn(B+a,.9*e+.08),t+q*e,.115,(-.1,.1)[q%2]) for q,a in((0,0),(2,7),(4,12),(5,11),(6,7),(8,0),(10,7),(12,1),(13,3),(14,1))]
        [P(tackp(m),t+q*e,.034,p) for q in(1,3,7,9,11) for m,p in((c[0],-.3),(c[1],0),(c[2],.3))]; [M_(wahm(m,d*e,s),t+q*e,.034,p) for q,m,d,s,p in((0,c[2]+7,3,-2,-.3),(8,c[1]+12,1.6,0,.3),(10,c[2]+12,4.4,-1,.3))]
        if j%2: M_(sawm(c[0]+24,8*e,4),t+4*e,.013)
        K(snpr(0),t,.24); K(snpr(0),t+6*e,.12); K(snpr(0),t+8*e,.17); K(snpr(0),t+12*e,.13); [K(snpr(1),t+q*e,.045,(-.3,.3)[k%2]) for k,q in enumerate((4,10,14))]; [K(snpr(2),t+q*e,.018) for q in(1,3,5,7,9,11,13)]
# ---- clip 35, coven: a boy, a wish said again and again. kalimba, chord zither, harmonium, plucked cello, recorder, heartbeat drum, tambourine, twigs; 11/8 as 3+3+3+2, E dorian / G lydian, dark bars in E phrygian
@cached
def kalb(m): n,t=tt_(1.5); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.42)+.3*np.sin(5.6*w)*np.exp(-t/.05)+.14*np.sin(2*w)*np.exp(-t/.2)+.1*np.sin(w*1.004)*np.exp(-t/.7)+.05*np.sign(np.sin(w*.5))*np.exp(-t/.06)),.001,.2)
@cached
def omnc(ch,up=1):  # a finger drawn across a chord zither: four octaves of one chord
    n,t=tt_(2.3); y=np.zeros(n); N=[m+12*o for o in(0,1,2) for m in ch]; N=N if up else N[::-1]
    for k,m in enumerate(N): q=int(k*.028*SR); y[q:]+=(np.sin(2*np.pi*f0(m)*t)+.25*np.sin(4*np.pi*f0(m)*t))[:n-q]*np.exp(-t[:n-q]/.5)*(.8-.03*k)
    return cut(norm(y),.002,.5)
@cached
def hmnm(m,d): n,t=tt_(d); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*c*h*t+h)*h**-1.25 for c in(.998,1.003) for h in range(1,8))*(1+.05*np.sin(2*np.pi*3.1*t))*np.minimum(1,t/.18)),.05,.25)
@cached
def pizc(m): n,t=tt_(.9); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(3+2.4*h))/h for h in range(1,9))+.12*filt(R2.normal(size=n),[200,1200],'band')*np.exp(-t/.01)),.002,.12)
@cached
def recr(m,d,sl=0): n,t=tt_(d); w=2*np.pi*np.cumsum(f0(m)*2**(sl/12*np.exp(-t/.04))*(1+.005*np.sin(2*np.pi*5.2*t)*np.clip((t-.25)/.3,0,1)))/SR; return cut(norm(np.sin(w)+.12*np.sin(2*w)+.2*np.sin(3*w)+.06*np.sin(5*w)+.05*filt(R2.normal(size=n),[1500,5000],'band')*(.3+np.exp(-t/.03))),.03,.09)
@cached
def hbdr(k):  # 0 heartbeat, 1 second beat, 2 tambourine, 3 twig, 4 shaken leaves
    n,t=tt_((.5,.4,.25,.07,.3)[k]); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(56*t+1.1*(1-np.exp(-t/.03))))*np.exp(-t/.11) if k==0 else np.sin(2*np.pi*(68*t+.8*(1-np.exp(-t/.02))))*np.exp(-t/.07) if k==1 else sum(np.sin(2*np.pi*f*t) for f in(3150,4270,5330))*np.exp(-t/.045)*.4+filt(r,[2500,7000],'band')*np.exp(-t/.05) if k==2 else (np.sin(2*np.pi*1240*t)+.6*filt(r,[900,3500],'band'))*np.exp(-t/.007) if k==3 else filt(r,[1800,5200],'band')*np.sin(np.pi*np.minimum(1,t/.3))**2),.002,.03)
def coven(t,j,i,mo,last):  # 11/8 as 3+3+3+2
    e=.21
    if mo=='hopeful':
        B,c=[(43,(59,62,66,69)),(45,(61,64,69,71)),(40,(59,62,64,67)),(48,(60,64,66,71))][j%4]
        [P(pizc(B+a),t+q*e,.13) for q,a in((0,0),(3,7),(6,12),(9,7))]; P(omnc(c[:3],j%2==0),t,.05,.2)
        [P(kalb(c[r]+12),t+q*e,.062,(-.35,.35)[k%2]) for k,(q,r) in enumerate([((1,0),(2,1),(4,2),(5,3),(7,2),(8,1),(10,2)),((0,3),(2,2),(4,1),(6,2),(7,3),(9,2)),((1,1),(3,2),(5,3),(6,2),(8,3),(10,1)),((0,2),(1,3),(4,2),(5,1),(7,0),(9,3))][j%4])]
        [M_(recr(m,d*e,s),t+q*e,.030,.1) for q,m,d,s in[((0,78,3,-1),(3,81,3,0),(6,83,4.6,-2)),((0,81,5.6,2),(6,76,4.6,0)),((0,79,3,-1),(3,78,3,0),(6,74,4.6,2)),((0,76,2.8,-2),(3,78,2.8,0),(6,79,4.8,-1))][j%4]]
        K(hbdr(0),t,.11); K(hbdr(1),t+6*e,.07); [K(hbdr(2),t+q*e,.016,(-.3,.3)[k%2]) for k,q in enumerate((3,9))]; [K(hbdr(4),t+q*e,.010) for q in(1,4,7,10)]
    elif mo=='mystery':
        B,c=[(40,(59,64,66)),(45,(61,64,67)),(40,(59,62,67)),(38,(57,62,66))][j%4]
        [M_(hmnm(m,10.6*e),t,g_,p) for m,g_,p in((B+12,.045,0),(c[0],.022,-.3),(c[2],.020,.3))]; P(pizc(B),t,.10); P(pizc(B+7),t+6*e,.06)
        [P(kalb(c[r]+12),t+q*e,.06,p) for q,r,p in[((0,2,.3),(3,1,-.3),(5,0,.1),(9,1,.3)),((1,0,-.3),(4,2,.3),(6,1,0)),((0,1,.3),(2,2,-.2),(6,0,.2),(8,2,-.3)),((3,0,.3),(5,1,-.3),(9,2,.1))][j%4]]
        j%2 and M_(recr((76,78,74,73)[(j//2)%4],5.5*e,-1),t+3*e,.020,-.15); K(hbdr(0),t,.09); K(hbdr(1),t+1.2*e,.05); K(hbdr(3),t+9*e,.014,.3)
    else:
        B,c=[(40,(59,64,67)),(41,(57,60,65)),(38,(57,62,65)),(40,(58,62,67))][j%4]
        [P(pizc(B+a),t+q*e,.135,(-.1,.1)[q%2]) for q,a in((0,0),(1,0),(3,7),(4,8),(6,0),(7,12),(9,1),(10,3))]; [M_(hmnm(m,d*e),t+q*e,.032,p) for q,m,d,p in((0,c[0]-12,5.4,-.3),(0,c[2]-12,5.4,.3),(6,c[1]-12,4.6,0))]
        [P(kalb(c[k%3]+12),t+q*e,.045,(-.4,.4)[k%2]) for k,q in enumerate((2,5,8,10))]; j%2 and P(omnc(c,0),t+6*e,.04,-.2); j%2==0 and M_(recr(c[2]+12,4*e,1),t+4*e,.024,.2)
        K(hbdr(0),t,.24); K(hbdr(1),t+1.1*e,.14); K(hbdr(0),t+6*e,.18); K(hbdr(1),t+7.1*e,.10); [K(hbdr(3),t+q*e,.026,(-.3,.3)[k%2]) for k,q in enumerate((3,5,9,10))]; K(hbdr(2),t+9*e,.02)
# ---- clip 36, dash: a boy who cannot stand still. palm-muted guitar, slap bass, steel drum, melodica, pulse synth, box drum, hats; 10/8 as 3+3+2+2, A dorian / C lydian, cell bars in A phrygian
@cached
def mutg(m,o=0):  # string stopped by the palm (o: left open)
    n,t=tt_(.9 if o else .32); f=f0(m); return cut(norm(np.tanh(1.7*norm(sum(np.sin(2*np.pi*f*h*t*(1+.00012*h*h)+h)*np.exp(-t*((3+.8*h) if o else (15+3.4*h)))/h**.85 for h in range(1,13))))+.1*filt(R2.normal(size=n),[900,4500],'band')*np.exp(-t/.006)),.001,.06)
@cached
def slpb(m): n,t=tt_(.6); f=f0(m); w=2*np.pi*f*t; return cut(norm(sum(np.sin(w*h)*np.exp(-t*(4+1.9*h))/h**.7 for h in range(1,11))+.35*np.sin(w)*np.exp(-t/.3)+.25*filt(R2.normal(size=n),[1200,4200],'band')*np.exp(-t/.007)),.001,.08)
@cached
def stld(m): n,t=tt_(1.6); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w+.5*np.sin(w)*np.exp(-t/.08))*np.exp(-t/.4)+.6*np.sin(2.003*w)*np.exp(-t/.26)*np.minimum(1,t/.02)+.22*np.sin(3.01*w)*np.exp(-t/.13)+.12*np.sin(4.98*w)*np.exp(-t/.05)),.002,.2)
@cached
def melo(m,d,bd=0): n,t=tt_(d); w=np.cumsum(f0(m)*2**(bd/12*np.exp(-t/.05))*(1+.004*np.sin(2*np.pi*5.6*t)*np.clip((t-.2)/.2,0,1)))/SR; return cut(norm(sum(np.sin(2*np.pi*w*h)*(1 if h%2 else .45)/h**1.05 for h in range(1,12))*(1+.12*np.sin(2*np.pi*5.6*t))+.03*filt(R2.normal(size=n),[2000,6000],'band')),.035,.08)
@cached
def puls(m,d): n,t=tt_(d); return cut(norm(sum(filt(np.sign(np.sin(2*np.pi*f0(m)*c*t)+.35),[60,1500],'band') for c in(.997,1.003))*(.35+.65*np.exp(-((t%.12)/.045)))),.03,.12)
@cached
def boxd(k):  # 0 box low, 1 box edge, 2 hat, 3 rim, 4 open hat
    n,t=tt_((.35,.16,.05,.06,.22)[k]); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(74*t+1.4*(1-np.exp(-t/.018))))*np.exp(-t/.09)+.2*filt(r,[200,1500],'band')*np.exp(-t/.012) if k==0 else filt(r,[900,4800],'band')*np.exp(-t/.035)+.5*np.sin(2*np.pi*310*t)*np.exp(-t/.03) if k==1 else filt(r,[5200,11000],'band')*np.exp(-t/.011) if k==2 else (np.sin(2*np.pi*1680*t)+.5*np.sin(2*np.pi*2410*t))*np.exp(-t/.009) if k==3 else filt(r,[4800,10500],'band')*np.exp(-t/.07)),.001,.015)
def dash(t,j,i,mo,last):  # 10/8 as 3+3+2+2
    e=.18
    if mo=='hopeful':
        B,c=[(36,(60,64,67,71)),(38,(62,66,69,72)),(33,(60,64,69,71)),(43,(59,62,67,69))][j%4]
        [P(slpb(B+a),t+q*e,.15) for q,a in((0,0),(3,0),(5,12),(6,7),(8,12))]
        [P(mutg(c[r]),t+q*e,.052,(-.4,.4)[k%2]) for k,(q,r) in enumerate(((0,0),(1,2),(2,1),(3,3),(4,2),(5,1),(6,0),(7,2),(8,3),(9,1)))]; P(mutg(c[2]+12,1),t+6*e,.03,-.3)
        [P(stld(m),t+q*e,.05,.2) for q,m in(((0,79),(3,83),(6,81),(8,78)),((1,81),(3,78),(5,74),(8,76)),((0,76),(2,79),(5,83),(6,81)),((0,79),(3,74),(6,71),(8,74)))[j%4]]
        j%2 and M_(melo((78,74)[(j//2)%2],4.6*e,-1),t+5*e,.020,-.2)
        K(boxd(0),t,.17); K(boxd(0),t+5*e,.10); [K(boxd(1),t+q*e,.045) for q in(3,8)]; [K(boxd(2),t+q*e/2,.012*(1+.5*(q%2==0)),.25) for q in range(20) if q%4!=3]
    elif mo=='mystery':
        B,c=[(33,(60,64,67,71)),(41,(57,60,64,67)),(38,(57,60,65,69)),(40,(59,62,64,69))][j%4]
        P(slpb(B),t,.10); P(slpb(B+7),t+6*e,.06); [M_(puls(m,9.6*e),t,g_,p) for m,g_,p in((B+12,.034,0),(c[1],.015,-.35),(c[3],.013,.35))]
        [P(stld(c[r]+12),t+q*e,.045,p) for q,r,p in(((0,3,.3),(3,1,-.3),(8,2,.1)),((1,2,-.3),(6,3,.3)),((0,1,.3),(5,3,-.2),(8,2,.2)),((3,0,-.3),(6,2,.3)))[j%4]]
        [P(mutg(c[k%3]),t+q*e,.024,.4) for k,q in enumerate((2,5,7,9))]; K(boxd(0),t,.09); [K(boxd(3),t+q*e,.012,(-.4,.4)[k%2]) for k,q in enumerate((3,6,8))]
    else:
        B,c=[(33,(57,60,64)),(34,(58,62,65)),(33,(57,60,64)),(31,(55,58,62))][j%4]
        [P(slpb(B+a),t+q*e,.15,(-.1,.1)[q%2]) for q,a in((0,0),(1,0),(3,0),(4,12),(6,0),(7,1),(8,0),(9,12))]; M_(puls(B+12,9.7*e),t,.05)
        [P(mutg(c[k%3]-(0 if k%4 else 12)),t+k*e/2,.034*(1+.5*(k in(0,6,12,16))),(-.45,.45)[k%2]) for k in range(20)]
        j%2 and M_(melo(c[2]+12,5*e,1),t+5*e,.026,.2); j%4==2 and [P(stld(m),t+q*e,.04,-.3) for q,m in((6,76),(7,77),(8,76),(9,72))]
        [K(boxd(0),t+q*e,g_) for q,g_ in((0,.24),(3,.18),(6,.2),(8,.15))]; [K(boxd(1),t+q*e,.06) for q in(2,5,9)]; [K(boxd(2),t+q*e/2,.014,-.25) for q in range(20)]; K(boxd(4),t+7*e,.02,.3)
# ---- clip 37, somnia: a lullaby that has forgotten its way home. wind-up comb box, cristal rods, muted horns, theorbo, bowed glass bowls, breath, a rocking chair; slow 9/8 as 3+3+3 with one bar in four short of a chord, F sharp minor with a raised fourth / A lydian, augmented chords in the dark
@cached
def cmbx(m): n,t=tt_(1.7); f=f0(m); r=R2.normal(size=n); return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.55)+.3*np.sin(2*np.pi*f*2.0*t)*np.exp(-t/.25)+.14*np.sin(2*np.pi*f*6.2*t)*np.exp(-t/.05)+.05*filt(r,[1800,5200],'band')*np.exp(-t/.006)),.001,.2)
@cached
def cris(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; a=np.clip(t/(.4*d),0,1)**1.4*np.clip((d-t)/(.35*d),0,1); return cut(norm((np.sin(w)+.32*np.sin(2*w+.6*np.sin(2*np.pi*.7*t))+.16*np.sin(3*w)+.06*np.sin(5*w))*a*(1+.12*np.sin(2*np.pi*3.3*t))),.02,.1)
@cached
def muhn(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.003*np.sin(2*np.pi*4.7*t)*np.clip((t-.4)/.4,0,1)))/SR; e=np.clip(t/.16,0,1)*np.clip((d-t)/.25,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*np.exp(-((h*f0(m)-620)/520)**2)*(.6+.4*e) for h in range(1,12))*e),.02,.08)
@cached
def theo(m): n,t=tt_(2.6); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*h*t*(1+.00006*h*h)+.7*h)*np.exp(-t*(1.1+.75*h))/h**.75 for h in range(1,13))+.12*filt(R2.normal(size=n),[600,3000],'band')*np.exp(-t/.01)),.002,.3)
@cached
def dwnc(m,d,s): n,t=tt_(d); w=np.cumsum(f0(m)*2**(s/12*np.clip(t/d,0,1)**2))/SR; e=np.sin(np.pi*np.clip(t/d,0,1))**.8; return cut(norm((np.sin(2*np.pi*w)+.35*np.sin(2*np.pi*w*1.006)+.2*np.sin(4*np.pi*w))*e),.03,.1)
@cached
def slpk(k):  # 0 soft low pulse, 1 the chair creaks, 2 breath in, 3 breath out, 4 the box's key, 5 dull hit
    d=(.6,.34,1.2,1.4,.09,.9)[k]; n,t=tt_(d); r=R2.normal(size=n); u=t/d
    return cut(norm(np.sin(2*np.pi*(52*t+.8*(1-np.exp(-t/.03))))*np.exp(-t/.16) if k==0 else np.sin(np.cumsum(2*np.pi*(310+130*u+40*np.sin(2*np.pi*31*t))/SR))*np.sin(np.pi*u)*(.5+.5*np.sign(np.sin(2*np.pi*47*t))) if k==1 else filt(r,[500,2600],'band')*u**1.5*np.clip((1-u)/.08,0,1) if k==2 else filt(r,[300,1700],'band')*np.clip(u/.08,0,1)*(1-u)**1.4 if k==3 else filt(r,[1500,5000],'band')*np.exp(-t/.007) if k==4 else np.sin(2*np.pi*(44*t+1.8*(1-np.exp(-t/.03))))*np.exp(-t/.3)+.12*filt(r,[120,700],'band')*np.exp(-t/.09)),.002,.06)
def somnia(t,j,i,mo,last):  # slow 9/8 as 3+3+3
    e=.31
    if mo=='hopeful':
        B,c=[(33,(61,64,68,71)),(35,(59,63,66,69)),(30,(61,64,66,69)),(38,(62,66,69,73))][j%4]
        P(theo(B),t,.15); [P(theo(m),t+q*e,.075,p) for q,m,p in((1,c[0]-12,-.2),(2,c[2]-12,.2),(3,B+12,0),(4,c[1]-12,-.2),(5,c[3]-12,.2),(6,B+7,0),(7,c[0],-.2))]
        [P(cmbx(m),t+q*e,.052,.25) for q,m in(((0,85),(2,88),(3,87),(6,83),(8,81)),((0,83),(3,87),(5,85),(6,78)),((0,81),(1,85),(3,88),(6,90)),((0,90),(3,88),(5,86),(6,85)))[j%4]]
        [M_(muhn(m,8.4*e),t,.026,p) for m,p in((c[0]-12,-.3),(c[2]-12,.3))]; j%2 and M_(cris(c[3]+12,5*e),t+3*e,.018,.1)
        K(slpk(0),t,.13); K(slpk(0),t+3*e,.06); K(slpk(0),t+6*e,.07); [K(slpk(4),t+q*e,.012,.3) for q in(2,5,8)]
    elif mo=='mystery':
        B,c=[(30,(61,66,69)),(32,(60,63,68)),(35,(59,62,66)),(29,(60,65,69))][j%4]
        P(theo(B),t,.12); P(theo(B+7),t+6*e,.06); [M_(cris(m,8.8*e),t,g_,p) for m,g_,p in((c[0],.020,-.35),(c[2],.018,.35))]
        [P(cmbx(m+12),t+q*e+(.05 if q==8 else 0),.050,p) for q,m,p in(((0,c[2],.3),(2,c[1],-.2),(3,c[2]+1,.3),(6,c[0],-.3)),((1,c[2],-.3),(3,c[0],.3),(5,c[1],0),(8,c[1]+2,.3)),((0,c[1],.3),(3,c[2],-.3),(4,c[2]+2,0)),((2,c[0],-.3),(3,c[2],.3),(6,c[1],-.1),(8,c[0]-1,.2)))[j%4]]
        K(slpk(0),t,.08); K(slpk(0),t+1.1*e,.045); j%2 and M_(dwnc(c[2]+12,4*e,-1),t+4*e,.012,-.2); K(slpk(2 if j%2==0 else 3),t+5*e,.010,.2); K(slpk(1),t+(3 if j%2 else 7)*e,.007,-.4)
    else:
        B,c=[(30,(58,62,66)),(31,(59,63,67)),(29,(57,61,65)),(30,(58,62,66))][j%4]
        [P(theo(B+a),t+q*e,.13,(-.1,.1)[q%2]) for q,a in((0,0),(2,1),(3,0),(5,6),(6,0),(8,-1))]; [M_(muhn(m-12,d*e),t+q*e,.036,p) for q,m,d,p in((0,c[0],5.6,-.3),(0,c[1],5.6,.3),(6,c[2],2.8,0))]
        [P(cmbx(c[k%3]+(24 if k%4==3 else 12)),t+k*e/2,.030*(1.4 if k%6==0 else 1),(-.45,.45)[k%2]) for k in range(18) if k%6!=5]
        j%2 and M_(dwnc(c[2]+12,6*e,-2),t+3*e,.020,.3); j%4==2 and M_(cris(c[1]+13,7*e),t+e,.014,-.3)
        [K(slpk(5),t+q*e,g_) for q,g_ in((0,.22),(3,.12),(6,.17))]; K(slpk(0),t+2*e,.09); K(slpk(0),t+8*e,.09); [K(slpk(4),t+k*e/2,.013,(-.3,.3)[k%2]) for k in range(18)]
# ---- clip 38, avalon: an old island court. wire-strung harp, consort of viols, crumhorn, small handbells, a woman humming, a skin drum beaten with a stick; 6/4 that turns between 3+3 and 2+2+2 like a galliard, C dorian / E flat major, C phrygian in the dark
@cached
def wirh(m): n,t=tt_(2.8); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*h*t*(1+.00012*h*h))*np.exp(-t*(.8+.5*h))/h**.9*(1+.5*np.sin(h*1.1)) for h in range(1,11))+.08*filt(R2.normal(size=n),[2200,7000],'band')*np.exp(-t/.006)),.001,.3)
@cached
def viol6(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.0022*np.sin(2*np.pi*5.1*t)*np.clip((t-.5)/.5,0,1)))/SR; e=np.clip(t/.22,0,1)*np.clip((d-t)/.3,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)/h*(1.3 if h in(2,3,5) else .7)*np.exp(-h*f0(m)/2600) for h in range(1,14))*e+.03*filt(R2.normal(size=n),[900,3000],'band')*e),.03,.1)
@cached
def krum(m,d): n,t=tt_(d); w=2*np.pi*f0(m)*t; e=np.clip(t/.035,0,1)*np.clip((d-t)/.06,0,1); return cut(norm(sum(np.sin(w*h)*(1 if h%2 else .35)*np.exp(-((h*f0(m)-900)/700)**2) for h in range(1,14))*e),.01,.04)
@cached
def hndb(m): n,t=tt_(2.2); f=f0(m); return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/.7)+.45*np.sin(2*np.pi*f*3.0*t)*np.exp(-t/.22)+.14*np.sin(2*np.pi*f*5.8*t)*np.exp(-t/.06)),.002,.3)
@cached
def womh(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.006*np.sin(2*np.pi*5.2*t)*np.clip((t-.35)/.4,0,1)-.02*np.exp(-t/.07)))/SR; e=np.clip(t/.18,0,1)*np.clip((d-t)/.3,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*(np.exp(-((h*f0(m)-420)/260)**2)+.22*np.exp(-((h*f0(m)-1150)/260)**2)) for h in range(1,8))*e+.02*filt(R2.normal(size=n),[600,2600],'band')*e),.03,.1)
@cached
def skdr(k):  # 0 deep skin, 1 stick on the skin, 2 stick on the rim, 3 rolled skin, 4 great drum
    d=(.55,.22,.09,.3,.9)[k]; n,t=tt_(d); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(74*t+.9*(1-np.exp(-t/.03))))*np.exp(-t/.14)+.15*filt(r,[200,900],'band')*np.exp(-t/.05) if k==0 else np.sin(2*np.pi*(165*t+.4*(1-np.exp(-t/.02))))*np.exp(-t/.05)+.35*filt(r,[500,2400],'band')*np.exp(-t/.025) if k==1 else np.sin(2*np.pi*930*t)*np.exp(-t/.012)+.5*filt(r,[1500,4500],'band')*np.exp(-t/.008) if k==2 else filt(r,[180,1200],'band')*np.exp(-t/.09)*(.5+.5*np.sin(2*np.pi*21*t)) if k==3 else np.sin(2*np.pi*(50*t+1.7*(1-np.exp(-t/.04))))*np.exp(-t/.28)+.14*filt(r,[120,800],'band')*np.exp(-t/.08)),.002,.05)
def avalon(t,j,i,mo,last):  # 6/4, two bars of 3+3, then 2+2+2
    e=.41; hm=j%4 in(2,3)
    if mo=='hopeful':
        B,c=[(39,(58,63,67,70)),(46,(58,62,65,70)),(44,(56,60,63,68)),(41,(57,60,65,69))][j%4]
        P(wirh(B),t,.12); P(wirh(B+7),t+(2 if hm else 3)*e,.07); [P(wirh(c[(0,2,1,3,2,1,0,2,3,1,2,3)[k]]+(12 if k%3==2 else 0)),t+k*e/2,.044,(-.35,.35)[k%2]) for k in range(1,12)]
        [M_(viol6(m,5.6*e),t,.020,p) for m,p in((c[0],-.3),(c[2],.3))]
        [M_(krum(m,d*e),t+q*e,.014,.15) for q,m,d in(((0,75,1.4),(1.5,77,.5),(2,79,1.),(3,82,1.8),(5,79,.9)),((0,77,1.4),(1.5,75,.5),(2,74,1.),(3,70,2.6)),((0,72,.9),(1,75,.9),(2,80,1.8),(4,79,.9),(5,77,.9)),((0,77,1.8),(2,75,.9),(3,74,.9),(4,72,1.8)))[j%4]]
        [K(skdr(0),t+q*e,g_) for q,g_ in((0,.16),((2 if hm else 3),.11),(4 if hm else 5,.06))]; [K(skdr(1),t+q*e,.035,.2) for q in(1,2.5,4.5,5)]; j%2==0 and P(hndb(c[3]+12),t,.022,.4)
    elif mo=='mystery':
        B,c=[(36,(60,63,67,70)),(41,(60,65,68,72)),(46,(58,62,65,69)),(43,(58,62,67,70))][j%4]
        P(wirh(B),t,.11); P(wirh(B+12),t+(4 if hm else 3)*e,.045); [P(wirh(c[a]),t+q*e,.048,p) for q,a,p in(((1,0,-.3),(1.5,1,.3),(2,2,-.2),(4,3,.2),(5,1,0)),((.5,2,.3),(1,1,-.3),(3.5,0,.3),(4,2,-.1)),((1,1,-.3),(2,2,.3),(3,3,0),(5,2,-.2)),((1.5,0,.3),(2,1,-.3),(4,2,.2),(4.5,3,-.2)))[j%4]]
        M_(viol6(c[0]-12,5.8*e),t,.024,-.25); j%2 and M_(viol6(c[2]-12,5.8*e),t,.017,.3)
        j%4 in(0,1) and M_(womh((72,75)[j%4]+(0,2)[j%2]*0,3.6*e),t+2*e,.019,.1); j%4==2 and M_(womh(74,2.*e),t+e,.016,.1); P(hndb((79,84,81,82)[j%4]),t+(5 if hm else 4)*e,.020,.45)
        K(skdr(0),t,.085); K(skdr(3),t+(4 if hm else 3)*e,.03,-.2); j%2 and K(skdr(2),t+5*e,.012,.3)
    else:
        B,c=[(36,(60,63,67)),(37,(61,65,68)),(34,(58,61,65)),(36,(60,64,67))][j%4]
        [M_(viol6(B+a,d*e*.92),t+q*e,.040,p) for q,a,d,p in((0,0,1.5,-.15),(1.5,0,.5,.15),(2,12,1,-.15),(3,7,1.5,.15),(4.5,8,.5,-.15),(5,7,1,.15))]
        [P(wirh(c[k%3]+(12 if k%4==1 else 0)),t+k*e/2,.040*(1.4 if k in((0,4,8) if hm else (0,6)) else 1),(-.4,.4)[k%2]) for k in range(12)]
        j%2 and [M_(krum(m,d*e),t+q*e,.020,.2) for q,m,d in((0,c[2]+12,1.8),(2,c[2]+13,.9),(3,c[2]+12,.9),(4,c[1]+12,1.8))]; j%4==2 and M_(womh(73,4.5*e),t+e,.018,-.2)
        [K(skdr(4),t+q*e,g_) for q,g_ in(((0,.2),(2,.13),(4,.15)) if hm else ((0,.2),(3,.16)))]; [K(skdr(1),t+k*e/2,.045 if k%3 else .07,(-.25,.25)[k%2]) for k in(1,2,3,5,7,8,9,11)]; K(skdr(2),t+5*e,.03,.3)
# ---- clip 39, hush: a king who may not speak. night-club quiet: vibraphone, upright bass, brushes, tuning forks, flugelhorn, men on an open vowel; swung 4/4, D minor / B flat major, a flat second in the dark
SWG=lambda q: int(q)+(2/3 if q%1 else 0)
@cached
def vbrm(m): n,t=tt_(2.4); f=f0(m); return cut(norm((np.sin(2*np.pi*f*t)*np.exp(-t/.9)+.34*np.sin(2*np.pi*f*4*t)*np.exp(-t/.16)+.08*np.sin(2*np.pi*f*10*t)*np.exp(-t/.03))*(1+.32*np.sin(2*np.pi*5.6*t))),.003,.4)
@cached
def upbs(m): n,t=tt_(1.3); f=f0(m)*(1-.012*np.exp(-t/.05)); w=2*np.pi*np.cumsum(f)/SR; return cut(norm(sum(np.sin(w*h)*np.exp(-t*(2.1+1.5*h))/h**.8 for h in range(1,8))+.12*filt(R2.normal(size=n),[300,1500],'band')*np.exp(-t/.012)),.003,.15)
@cached
def tfrk(m): n,t=tt_(3.2); f=f0(m); return cut(norm(np.sin(2*np.pi*f*t)*np.exp(-t/1.3)+.6*np.sin(2*np.pi*f*1.003*t)*np.exp(-t/1.2)+.2*np.sin(2*np.pi*f*6.27*t)*np.exp(-t/.05)),.004,.5)
@cached
def flug(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.0045*np.sin(2*np.pi*4.8*t)*np.clip((t-.4)/.4,0,1)-.018*np.exp(-t/.05)))/SR; e=np.clip(t/.09,0,1)*np.clip((d-t)/.18,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*np.exp(-(h-1)*f0(m)/620) for h in range(1,9))*e+.025*filt(R2.normal(size=n),[700,3000],'band')*e),.02,.08)
@cached
def menv(m,d): n,t=tt_(d); e=np.clip(t/.5,0,1)*np.clip((d-t)/.6,0,1); return cut(norm(sum(sum(np.sin(2*np.pi*f0(m)*q*h*t+q*9+.03*h*np.sin(2*np.pi*4.6*t+q*50))*np.exp(-((h*f0(m)-480)/300)**2) for h in range(1,9)) for q in(.996,1,1.005))*e),.05,.2)
@cached
def brus(k):  # 0 swept circle, 1 tapped brush, 2 felt kick, 3 closed hat with the foot, 4 low tom
    d=(.5,.16,.3,.06,.6)[k]; n,t=tt_(d); r=R2.normal(size=n)
    return cut(norm(filt(r,[1400,6500],'band')*np.sin(np.pi*t/d)**1.4 if k==0 else filt(r,[900,6000],'band')*np.exp(-t/.035)+.4*np.sin(2*np.pi*190*t)*np.exp(-t/.03) if k==1 else np.sin(2*np.pi*(54*t+.8*(1-np.exp(-t/.02))))*np.exp(-t/.09) if k==2 else filt(r,[4500,9000],'band')*np.exp(-t/.014) if k==3 else np.sin(2*np.pi*(78*t+1.1*(1-np.exp(-t/.03))))*np.exp(-t/.17)+.1*filt(r,[200,900],'band')*np.exp(-t/.04)),.002,.04)
def hush(t,j,i,mo,last):  # swung 4/4
    e=.51; T=lambda q: t+SWG(q)*e
    if mo=='hopeful':
        B,c=[((34,41,38,41),(62,65,69,74)),((43,38,41,43),(58,62,65,70)),((39,46,43,46),(62,67,70,74)),((41,36,39,33),(60,63,69,72))][j%4]
        [P(upbs(b),T(q),.13) for q,b in enumerate(B)]; [P(vbrm(c[a]+u),T(q),.046,p) for q,a,u,p in(((0,0,0,-.3),(.5,2,0,.3),(1.5,3,0,-.1),(2,1,0,.2),(3.5,2,0,-.2)),((.5,1,0,.3),(1,2,0,-.3),(2.5,3,0,.2),(3,2,0,-.2)))[j%2]]
        [M_(menv(m,4.2*e),t,.015,p) for m,p in((c[0]-12,-.3),(c[2]-12,.3))]; [M_(flug(m,d*e),T(q),.026,.1) for q,m,d in(((0,74,1.4),(1.5,77,.6),(2,81,1.7)),((.5,79,.9),(1.5,77,.6),(2,74,1.8)),((0,75,1.4),(1.5,79,.6),(2,82,1.4),(3.5,81,.5)),((0,79,1.),(1,77,.9),(2,72,1.8)))[j%4]]
        [K(brus(0),T(q),.026,.2) for q in(0,1,2,3)]; [K(brus(3),T(q),.02,-.2) for q in(1,3)]; [K(brus(1),T(q),.026,.2) for q in(1.5,3.5)]; K(brus(2),t,.12); K(brus(2),T(2.5),.07)
    elif mo=='mystery':
        B,c=[((38,45),(65,69,72,76)),((34,41),(65,69,70,74)),((43,38),(62,65,70,74)),((45,40),(61,67,70,76))][j%4]
        P(upbs(B[0]),t,.13); P(upbs(B[1]),T(2.5),.085); j%2 and P(upbs(B[0]+12),T(3.5),.05); [P(vbrm(c[a]),T(q),.042,p) for q,a,p in(((0,0,-.3),(1.5,2,.3),(2,3,-.1)),((.5,1,.3),(1,3,-.3),(3.5,2,.2)),((0,2,.2),(.5,1,-.3),(2.5,0,.3)),((1,3,-.2),(1.5,2,.3),(3,1,0)))[j%4]]
        P(tfrk((81,77,79,85)[j%4]),T(3 if j%2 else 2),.022,.45); M_(menv(c[0]-12,4.3*e),t,.013,-.2); j%4==1 and M_(flug(69,1.8*e),T(2),.017,.15); j%4==2 and M_(flug(67,2.6*e),T(1),.017,.15)
        [K(brus(0),T(q),.020,.2) for q in(0,2)]; [K(brus(3),T(q),.017,-.2) for q in(1,3)]; K(brus(2),t,.07)
    else:
        B,c=[((38,38,39,38),(62,65,69)),((38,38,41,39),(63,67,70)),((34,34,38,39),(62,65,70)),((33,33,37,40),(61,64,67))][j%4]
        [P(upbs(b),T(q),.13) for q,b in((0,B[0]),(.5,B[1]),(1.5,B[1]+12),(2,B[2]),(3,B[3]),(3.5,B[3]))]; [P(vbrm(c[k%3]+12*(k%4==3)),T(q),.040,(-.4,.4)[k%2]) for k,q in enumerate((0,1,1.5,2.5,3))]
        [M_(menv(m,4.2*e),t,.018,p) for m,p in((B[0]+12,-.2),(c[1]-12,.25))]; j%2 and [M_(flug(m,d*e),T(q),.022,.15) for q,m,d in((0,c[2],1.4),(1.5,c[2]+1,.6),(2,c[2],1.7))]; j%4==0 and P(tfrk(86),T(1),.018,-.45)
        [K(brus(4),T(q),g_,p) for q,g_,p in((0,.18,0),(1.5,.09,-.2),(2,.15,.1),(3.5,.08,.2))]; [K(brus(1),T(q),.05,.15) for q in(1,3)]; [K(brus(0),T(q),.022,-.2) for q in(0,1,2,3)]; [K(brus(3),T(q),.018,.25) for q in(.5,1.5,2.5,3.5)]
# ---- clip 40, pyre: a fire older than the stars in a kind heart. flamenco: nylon guitar, rolled strums, palms and a box drum, castanets, cello, english horn; 12 beats of 3+3+2+2+2, E phrygian / E major
@cached
def nylg(m): n,t=tt_(1.9); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*h*t)*abs(np.sin(np.pi*h*.19))*np.exp(-t*(1.7+.75*h))/h**.75 for h in range(1,11))+.10*filt(R2.normal(size=n),[900,3600],'band')*np.exp(-t/.007)),.002,.2)
@cached
def rasg(ms,up=0):  # a rolled strum
    n=int(1.5*SR); o=np.zeros(n)
    for i,m in enumerate(ms[::-1] if up else ms): x=nylg(m); q=int(i*.016*SR); L=min(len(x),n-q); o[q:q+L]+=x[:L]
    return cut(norm(o),.002,.3)
@cached
def palc(k):  # 0 box drum low, 1 box drum edge, 2 clap, 3 soft cupped clap, 4 castanet
    d=(.4,.14,.12,.12,.07)[k]; n,t=tt_(d); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(66*t+.9*(1-np.exp(-t/.02))))*np.exp(-t/.09)+.2*filt(r,[150,800],'band')*np.exp(-t/.03) if k==0 else np.sin(2*np.pi*240*t)*np.exp(-t/.02)+.8*filt(r,[1200,5000],'band')*np.exp(-t/.022) if k==1 else filt(r,[1100,3600],'band')*(np.exp(-t/.016)+.6*np.exp(-((t-.011)/.004)**2)) if k==2 else filt(r,[450,1500],'band')*np.exp(-t/.022) if k==3 else np.sin(2*np.pi*2300*t)*np.exp(-t/.008)+.6*filt(r,[1800,4800],'band')*np.exp(-t/.006)),.001,.02)
@cached
def celv(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.005*np.sin(2*np.pi*5.4*t)*np.clip((t-.25)/.35,0,1)))/SR; e=np.clip(t/.13,0,1)*np.clip((d-t)/.2,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)/h**.9*(.35+np.exp(-((h*f0(m)-330)/260)**2)+.5*np.exp(-((h*f0(m)-900)/420)**2)) for h in range(1,13))*e),.02,.1)
@cached
def corh(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.004*np.sin(2*np.pi*5*t)*np.clip((t-.35)/.4,0,1)))/SR; e=np.clip(t/.07,0,1)*np.clip((d-t)/.14,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*(.15+np.exp(-((h*f0(m)-950)/330)**2)+.6*np.exp(-((h*f0(m)-420)/200)**2)) for h in range(1,10))*e),.02,.08)
def pyre(t,j,i,mo,last):  # 12 beats, felt 3+3+2+2+2
    e=.212; T=lambda q: t+q*e
    if mo=='hopeful':
        B,c=[(40,(52,59,64,68,71)),(45,(52,57,61,64,69)),(42,(54,57,61,66,69)),(47,(51,57,59,66,69))][j%4]
        P(nylg(B),t,.13); P(nylg(B+12),T(6),.07); [P(nylg(c[a]),T(q),.052,(-.3,.3)[q%2]) for q,a in((1,2),(2,3),(3,1),(4,4),(5,3),(7,2),(8,4),(9,3),(10,1),(11,2))]
        P(rasg(c),T(8),.05,.15); P(rasg(c,1),T(10),.04,-.15); [M_(celv(m,d*e*.96),T(q),.024,-.15) for q,m,d in(((0,71,5),(5,73,1),(6,76,4),(10,75,2)),((0,73,6),(6,69,3),(9,71,3)),((0,69,3),(3,73,3),(6,78,4),(10,76,2)),((0,75,5),(6,71,6)))[j%4]]
        j%2 and M_(corh(c[4]+12-(12 if c[4]>70 else 0),5.5*e),T(6),.014,.3); [K(palc(0),T(q),g_) for q,g_ in((0,.13),(6,.09),(10,.06))]; [K(palc(3),T(q),.034,.25) for q in(3,6,8,10)]; [K(palc(1),T(q),.022,-.2) for q in(2,5,9,11)]
    elif mo=='mystery':
        B,c=[(40,(52,59,64,67,71)),(41,(53,60,65,69,72)),(45,(52,57,60,64,69)),(43,(50,55,59,62,67))][j%4]
        P(nylg(B),t,.12); P(nylg(B+7),T(8 if j%2 else 6),.05); [P(nylg(c[a]),T(q),.048,p) for q,a,p in(((2,2,-.3),(3,3,.2),(5,4,.3),(8,3,-.2),(10,1,0)),((1,4,.3),(3,2,-.3),(6,3,.2),(9,1,-.2)),((3,4,-.2),(4,3,.3),(6,2,-.3),(10,3,.2)),((2,1,.2),(5,3,-.3),(7,4,.3),(10,2,-.1)))[j%4]]
        M_(celv(c[0]-12 if c[0]>50 else c[0],11.5*e),t,.020,-.25); M_(corh(*((71,72,69,67)[j%4],5*e)),T(3 if j%2 else 5),.019,.2) if j%4!=2 else M_(corh(76,3.4*e),T(6),.016,.2)
        K(palc(0),t,.075); [K(palc(3),T(q),.018,.3) for q in((6,10) if j%2 else (8,))]; j%4==3 and [K(palc(4),T(q),.009,-.4) for q in(10,10.5,11)]
    else:
        B,c=[(40,(52,59,64,68,71)),(41,(53,60,65,69,72)),(40,(52,56,62,64,71)),(43,(55,59,62,65,71))][j%4]
        [P(rasg(c,u),T(q),g_,p) for q,u,g_,p in((0,0,.075,-.15),(3,0,.06,.15),(5,1,.03,0),(6,0,.065,-.15),(7,1,.028,.2),(8,0,.058,.15),(10,0,.062,-.15),(11,1,.03,.1))]; [P(nylg(b),T(q),.10) for q,b in((0,B),(3,B),(6,B+12),(8,B+1 if j%2==0 else B),(10,B))]
        [M_(celv(m,d*e*.95),T(q),.030,-.2) for q,m,d in(((0,B+12,6),(6,B+13,2),(8,B+12,4)),((0,B+12,3),(3,B+16,3),(6,B+19,6)))[j%2]]; j%2 and [M_(corh(m,d*e),T(q),.019,.25) for q,m,d in((0,76,3),(3,77,2),(5,76,1),(6,74,2),(8,72,2),(10,71,2))]
        [K(palc(0),T(q),g_) for q,g_ in((0,.17),(3,.10),(6,.14),(8,.08),(10,.11))]; [K(palc(2),T(q),.034,p) for q,p in((2,.3),(5,-.3),(7,.3),(9,-.3),(11,.3))]; [K(palc(1),T(q),.035,-.15) for q in(1,4,7,9,11)]; j%2 and [K(palc(4),T(q),.013,.4) for q in(10,10.5,11,11.5)]
# ---- clip 41, cosmo: a giant alone among the stars who has to eat. twelve-string guitar in pairs, bowed vibraphone bars, euphonium, bass flute, glockenspiel, rain stick, giant's skin drum; 10/8 as 4+3+3, F minor / A flat lydian
@cached
def twst(m):  # a string and its thin twin an octave up, a hair out of tune
    n,t=tt_(2.2); f=f0(m); return cut(norm(sum(sum(np.sin(2*np.pi*f*q*h*t+h)*abs(np.sin(np.pi*h*.14))*np.exp(-t*(1.5+.6*h*q**.5))/h**.7 for h in range(1,9))*a for q,a in((1,1),(1.0025,.6),(2.003,.42)))+.08*filt(R2.normal(size=n),[1500,4500],'band')*np.exp(-t/.005)),.002,.25)
@cached
def bwvb(m,d): n,t=tt_(d); f=f0(m); e=np.clip(t/(.42*d),0,1)**1.3*np.clip((d-t)/.5,0,1); return cut(norm((np.sin(2*np.pi*f*t)+.28*np.sin(2*np.pi*f*4*t)+.4*np.sin(2*np.pi*f*1.0018*t))*e*(1+.14*np.sin(2*np.pi*3.4*t))),.05,.25)
@cached
def euph(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.0035*np.sin(2*np.pi*4.6*t)*np.clip((t-.4)/.4,0,1)-.012*np.exp(-t/.04)))/SR; e=np.clip(t/.07,0,1)*np.clip((d-t)/.16,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*np.exp(-(h-1)*(.42+.35*np.exp(-t/.12))) for h in range(1,10))*e),.02,.08)
@cached
def basf(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.005*np.sin(2*np.pi*4.9*t)*np.clip((t-.3)/.4,0,1)))/SR; e=np.clip(t/.1,0,1)*np.clip((d-t)/.18,0,1); return cut(norm((np.sin(2*np.pi*w)+.5*np.sin(4*np.pi*w)+.16*np.sin(6*np.pi*w))*e+.10*filt(R2.normal(size=n),[500,2600],'band')*e*(1+2*np.exp(-t/.06))),.02,.08)
@cached
def gloc(m): n,t=tt_(1.8); w=2*np.pi*f0(m)*t; return cut(norm(np.sin(w)*np.exp(-t/.5)+.3*np.sin(2.76*w)*np.exp(-t/.1)+.12*np.sin(5.4*w)*np.exp(-t/.03)),.001,.2)
@cached
def gian(k):  # 0 giant skin drum, 1 its rim, 2 rain stick, 3 shaken seeds, 4 far low tom
    d=(1.1,.12,1.6,.09,.7)[k]; n,t=tt_(d); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(47*t+1.3*(1-np.exp(-t/.035))))*np.exp(-t/.3)+.22*filt(r,[90,600],'band')*np.exp(-t/.05) if k==0 else np.sin(2*np.pi*410*t)*np.exp(-t/.014)+.6*filt(r,[800,3200],'band')*np.exp(-t/.014) if k==1 else filt(r*(R2.random(n)>.986),[2200,7500],'band')*np.sin(np.pi*t/d)**.8 if k==2 else filt(r,[3200,8000],'band')*np.sin(np.pi*t/d)**2 if k==3 else np.sin(2*np.pi*(82*t+.8*(1-np.exp(-t/.03))))*np.exp(-t/.19)+.12*filt(r,[150,900],'band')*np.exp(-t/.04)),.001,.04)
def cosmo(t,j,i,mo,last):  # 10 beats, felt 4+3+3
    e=.268; T=lambda q: t+q*e
    if mo=='hopeful':
        B,c=[(44,(56,63,68,70,75)),(46,(58,62,65,70,74)),(41,(53,60,63,68,72)),(37,(56,61,65,68,72))][j%4]
        P(twst(B),t,.12); P(twst(B+12 if B<44 else B),T(4),.07); P(twst(B+7),T(7),.065); [P(twst(c[a]),T(q),.046,(-.3,.3)[q%2]) for q,a in((1,1),(2,2),(3,4),(5,3),(6,2),(8,3),(9,1))]
        [M_(euph(m,d*e*.95),T(q),.028,-.1) for q,m,d in(((0,60,3),(3,62,1),(4,63,3),(7,68,3)),((0,65,4),(4,62,3),(7,58,3)),((0,60,2),(2,63,2),(4,68,3),(7,67,3)),((0,65,6),(7,63,3)))[j%4]]
        [M_(bwvb(m,9.6*e),t,.012,p) for m,p in((c[2],-.35),(c[4],.35))]; [P(gloc(m),T(q),.013,.4) for q,m in(((7,84),(8,87)),((9,86),),((4,84),(6,80)),((7,89),(9,87)))[j%4]]
        [K(gian(k),T(q),g_,p) for k,q,g_,p in((0,0,.13,0),(4,4,.08,-.2),(4,7,.08,.2),(1,5.5,.02,.3))]; [K(gian(3),T(q),.017,.3) for q in range(1,10,2)]
    elif mo=='mystery':
        B,c=[(41,(53,60,63,67,72)),(37,(56,61,65,68,72)),(36,(55,60,63,67,70)),(34,(53,58,61,65,72))][j%4]
        P(twst(B),t,.11); P(twst(B+12),T(7 if j%2 else 4),.045); [P(twst(c[a]),T(q),.043,p) for q,a,p in(((2,2,-.3),(4,3,.2),(6,4,.3),(8,1,-.2)),((1,3,.3),(4,1,-.3),(5,2,.2)),((2,4,-.2),(3,3,.3),(7,2,-.3)),((3,1,.2),(6,3,-.3),(8,4,.3)))[j%4]]
        [M_(bwvb(m,9.8*e),t,.013,p) for m,p in((c[1],-.3),(c[3],.3))]; M_(basf(*((60,68,67,65)[j%4]-(0 if j%2 else 0),4.5*e)),T(4 if j%2 else 1),.020,.2); j%4==1 and M_(basf(63,2.6*e),T(0.5),.015,.2)
        K(gian(0),t,.07); j%2 and K(gian(2),T(3),.016,.4); j%4==2 and P(gloc(84),T(7),.011,-.45)
    else:
        B,c=[(41,(53,60,65,68)),(41,(54,58,61,66)),(39,(55,58,61,67)),(36,(52,58,60,64))][j%4]
        [P(twst(b),T(q),g_) for q,b,g_ in((0,B,.12),(1,B,.05),(2,B,.07),(3,B+12,.045),(4,B,.10),(5,B,.05),(6,B+12,.05),(7,B,.10),(8,B+1 if j%2 else B,.06),(9,B+12,.045))]; [P(twst(c[k%4]),T(q),.045,(-.35,.35)[k%2]) for k,q in enumerate((0,3,4,6,7,9))]
        [M_(euph(m,d*e*.95),T(q),.036,-.15) for q,m,d in(((0,B+12,4),(4,B+13,3),(7,B+12,3)),((0,B+7,4),(4,B+12,6)))[j%2]]; j%2 and [M_(euph(m,d*e*.95),T(q),.022,.25) for q,m,d in((0,c[2],4),(4,c[3],3),(7,c[2],3))]
        M_(bwvb(c[3]+12-(12 if c[3]>66 else 0),9.6*e),t,.010,.3); [K(gian(k),T(q),g_,p) for k,q,g_,p in((0,0,.18,0),(0,4,.13,-.1),(0,7,.13,.1),(4,2,.07,-.3),(4,6,.07,.3),(4,9,.08,0))]; [K(gian(1),T(q),.032,.25) for q in(1,3,5,8)]; j%4==3 and K(gian(2),T(5),.018,-.4)
# ---- clip 42, ooze: something black that wants to be held. baritone guitar with tremolo, fuzz bass, bass clarinet, muted trumpet, glass bowls, finger snaps and a wet kit; 14/8 as 4+4+3+3, C sharp minor / E major
@cached
def brgt(m):  # low electric string through a slow tremolo
    n,t=tt_(2.4); f=f0(m); return cut(norm(sum(np.sin(2*np.pi*f*h*t*(1+.00006*h*h))*abs(np.sin(np.pi*h*.23))*np.exp(-t*(1.1+.45*h))/h**.85 for h in range(1,12))*(1+.42*np.sin(2*np.pi*5.*t))+.05*filt(R2.normal(size=n),[1200,3800],'band')*np.exp(-t/.004)),.002,.3)
@cached
def fzbs(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.02*np.exp(-t/.03)))/SR; e=np.clip(t/.012,0,1)*np.clip((d-t)/.05,0,1)*np.exp(-t/1.2); return cut(norm(filt(np.tanh(3.2*(np.sin(2*np.pi*w)+.5*np.sin(4*np.pi*w)))*e,900,'low')),.004,.04)
@cached
def bclr(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.003*np.sin(2*np.pi*4.7*t)*np.clip((t-.4)/.4,0,1)-.01*np.exp(-t/.05)))/SR; e=np.clip(t/.06,0,1)*np.clip((d-t)/.13,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*(1 if h%2 else .16)/h**1.05*np.exp(-h*f0(m)/2400) for h in range(1,16))*e+.02*filt(R2.normal(size=n),[500,2200],'band')*e),.02,.07)
@cached
def mutr(m,d): n,t=tt_(d); w=np.cumsum(f0(m)*(1+.005*np.sin(2*np.pi*5.3*t)*np.clip((t-.25)/.3,0,1)-.025*np.exp(-t/.045)))/SR; e=np.clip(t/.045,0,1)*np.clip((d-t)/.1,0,1); return cut(norm(sum(np.sin(2*np.pi*w*h)*(.25+np.exp(-((h*f0(m)-1500)/520)**2)) /h**.35 for h in range(1,9))*e),.015,.06)
@cached
def glbw(m): n,t=tt_(3.); w=2*np.pi*f0(m)*t; return cut(norm((np.sin(w)+.7*np.sin(w*1.002)+.2*np.sin(2.71*w)*np.exp(-t/.4))*np.clip(t/.05,0,1)*np.exp(-t/1.1)),.01,.5)
@cached
def snpk(k):  # 0 soft kick, 1 finger snap, 2 brushed clap, 3 closed hat, 4 wet drop
    d=(.4,.14,.2,.06,.22)[k]; n,t=tt_(d); r=R2.normal(size=n)
    return cut(norm(np.sin(2*np.pi*(50*t+1.1*(1-np.exp(-t/.025))))*np.exp(-t/.13)+.1*filt(r,[120,700],'band')*np.exp(-t/.02) if k==0 else filt(r,[1500,3400],'band')*(np.exp(-t/.012)+.5*np.exp(-((t-.014)/.004)**2))+.4*np.sin(2*np.pi*1900*t)*np.exp(-t/.012) if k==1 else filt(r,[700,2800],'band')*np.exp(-t/.05) if k==2 else filt(r,[5000,9000],'band')*np.exp(-t/.012) if k==3 else np.sin(2*np.pi*(420*t+22*(1-np.cos(np.pi*t/d))))*np.sin(np.pi*t/d)**2),.001,.02)
def ooze(t,j,i,mo,last):  # 14 beats, felt 4+4+3+3
    e=.2; T=lambda q: t+q*e
    if mo=='hopeful':
        B,c=[(40,(52,59,64,68,71)),(45,(57,61,64,69,71)),(37,(56,61,64,68,71)),(47,(54,59,63,66,71))][j%4]
        P(brgt(B),t,.12); P(brgt(B+7),T(8),.07); [P(brgt(c[a]),T(q),.046,(-.3,.3)[q%2]) for q,a in((2,1),(3,2),(4,3),(6,4),(7,2),(9,3),(10,1),(11,4),(13,2))]
        [M_(mutr(m,d*e*.93),T(q),.017,.15) for q,m,d in(((0,71,4),(4,68,3),(8,76,3),(11,75,3)),((0,73,6),(8,69,3),(11,71,3)),((0,68,4),(4,71,4),(8,73,5)),((0,75,4),(4,71,3),(8,66,5)))[j%4]]
        [M_(bclr(m,d*e*.95),T(q),.024,-.2) for q,m,d in((0,B+12,7),(8,c[1],5))]; j%2 and P(glbw(83),T(11),.016,.4)
        [K(snpk(k),T(q),g_,p) for k,q,g_,p in((0,0,.12,0),(0,8,.09,0),(1,4,.035,.25),(1,11,.035,.25))]; [K(snpk(3),T(q),.011,-.3) for q in range(0,14,2)]
    elif mo=='mystery':
        B,c=[(37,(52,56,61,64,68)),(33,(52,57,61,64,68)),(42,(54,57,61,66,69)),(44,(51,56,60,63,68))][j%4]
        P(brgt(B),t,.12); P(brgt(B+7 if j%2 else B+12),T(8),.05); [P(brgt(c[a]),T(q),.042,p) for q,a,p in(((3,2,-.3),(5,3,.2),(9,4,.3),(12,1,-.2)),((2,4,.3),(6,2,-.3),(10,3,.2)),((3,3,-.2),(4,4,.3),(11,2,-.3)),((2,1,.2),(6,3,-.3),(9,2,.3),(12,4,0)))[j%4]]
        M_(bclr(*((49,52,54,51)[j%4],6.6*e)),T(1),.026,-.15); M_(bclr(*((56,57,57,56)[j%4],4.6*e)),T(8.5),.020,-.15); j%4==1 and M_(mutr(68,4*e),T(4),.012,.3); P(glbw((80,76,81,80)[j%4]),T(7),.014,.4)
        K(snpk(0),t,.075); [K(snpk(1),T(q),.022,.25) for q in((4,11) if j%2 else (11,))]; j%4==3 and [K(snpk(4),T(q),.018,-.4) for q in(5,6.5)]
    else:
        B,c=[(37,(56,61,64,67)),(37,(55,61,64,68)),(40,(55,59,64,67)),(44,(54,60,63,66))][j%4]; b=B if B<41 else B-12
        [P(fzbs(b+o,d*e),T(q),g_) for q,o,d,g_ in((0,0,1.6,.085),(2,0,.8,.06),(3,3,.8,.06),(4,0,1.6,.075),(6,5,.8,.06),(7,6,.8,.06),(8,0,1.4,.08),(10,3,.8,.06),(11,0,1.4,.075),(13,1,.8,.06))]
        [P(brgt(c[k%4]),T(q),.040,(-.35,.35)[k%2]) for k,q in enumerate((0,4,6,8,11))]; [M_(bclr(m,d*e*.92),T(q),.028,-.2) for q,m,d in(((0,B+12,4),(4,B+15,4),(8,B+18,3),(11,B+17,3)),((0,B+12,8),(8,B+13,6)))[j%2]]
        j%2 and [M_(mutr(m,d*e*.9),T(q),.017,.25) for q,m,d in((0,c[3]+5-(5 if c[3]>66 else 0),2),(4,c[2]+7-7,3),(8,c[3],5))]
        [K(snpk(0),T(q),g_) for q,g_ in((0,.17),(3,.08),(6,.10),(8,.15),(11,.12))]; [K(snpk(2),T(q),.045,.1) for q in(4,11)]; [K(snpk(1),T(q),.024,-.25) for q in(2,7,10,13)]; [K(snpk(3),T(q),.014,.3) for q in range(14)]
BAR=dict(ooze=2.8,cosmo=2.68,pyre=2.544,hush=2.04,avalon=2.46,somnia=2.79,dash=1.8,coven=2.31,pactum=2.85,colossus=2.89,abysm=2.938,orrery=2.88,lament=3.6,xue=2.48,yama=2.34,jianghu=2.66,jade=3.36,anvil=2.574,iron=2.8,khonsu=2.94,helheim=2.64,titan=3.0,norse=2.2,aksak=2.16,quark=2.144,abyss=3.1,savanna=2.4,tango=2.0,waltz=1.8,monk=2.04,raga=2.56,chase=1.47)
END=dict(ooze=((37,49,56,61,68),brgt),cosmo=((41,53,60,63,68),twst),pyre=((40,52,59,64,68),nylg),hush=((34,46,58,62,69),vbrm),avalon=((36,48,55,63,67),wirh),somnia=((42,49,57,61,68),cmbx),dash=((45,52,60,64,71),stld),coven=((43,50,59,66,69),kalb),pactum=((38,45,57,62,66),tackp),colossus=((35,47,54,58,63),mrmb),abysm=((36,48,55,62,66),clvn),orrery=((40,52,59,64,70),toyp),lament=((31,43,50,58,65),dbel),xue=((34,46,53,60,65),xkon),yama=((38,50,57,62,69),lith),jianghu=((40,52,59,64,71),guqin),jade=((36,48,55,63,67),zhen),anvil=((33,45,57,64,71),hpan),iron=((35,47,54,59,62),feltp),khonsu=((44,56,59,63,68),qan),helheim=((41,53,56,60,65),icet),titan=((39,51,58,63,66),gam),norse=((37,49,56,64,68),kant),aksak=((35,47,54,59,66),sant),quark=((34,49,58,61,65),glas),abyss=((35,47,54,62,66),harp),savanna=((45,57,61,64,69),kora),tango=((43,55,58,62,67),pno),waltz=((41,57,60,65,77),box),monk=((40,52,56,59,64),lute),raga=((38,50,57,62,66),lambda m:sitar(m,2.,1)),chase=((36,48,60,63,67),stac))
LPQ={}
# ---- from clip 43 on: a style written as rows of text (see SPEC in a clip's mus_<name>.py)
# ins: name: (partials a list of (ratio,amp) or a function h->amp with count), attack, decay s or 0 = held, vibrato depth, tremolo (rate,depth), breath noise, bend at start
SPECS={}
def _mk(sp):
    H,at,dc,vb,(tr,td),nz,bn=sp
    @cached
    def f(m,d):
        d=max(d,.12); D9=min(6,d+(.05 if not dc else max(.1,min(dc*2.6,3)))); n,t=tt_(D9); F=f0(m); w=np.cumsum(F*(1+vb*np.sin(2*np.pi*5.1*t)*np.clip((t-.25)/.3,0,1)+bn*np.exp(-t/.05)))/SR
        e=np.minimum(1,t/at)*(np.exp(-t/dc) if dc else np.clip((D9-t)/.1,0,1)); y=sum(a*np.sin(2*np.pi*w*r+i)*np.exp(-(t/dc if dc else 0*t)*.35*i) for i,(r,a) in enumerate(H) if F*r<9000)
        if td: y=y*(1-td/2+td/2*np.sin(2*np.pi*tr*t))
        if nz: y=y+nz*filt(R2.normal(size=n),[max(200,F),min(9000,F*6+900)],'band')*(np.exp(-t/.02) if dc else 1)
        return cut(norm(y*e),.002,.05)
    return f
DRM={'k':(.4,lambda t,r,n:np.sin(2*np.pi*(50*t+1.3*(1-np.exp(-t/.03))))*np.exp(-t/.14)),'K':(.8,lambda t,r,n:np.sin(2*np.pi*(41*t+2.2*(1-np.exp(-t/.04))))*np.exp(-t/.26)+.12*filt(r,[80,500],'band')*np.exp(-t/.06)),
 's':(.25,lambda t,r,n:filt(r,[900,5200],'band')*np.exp(-t/.06)+.5*np.sin(2*np.pi*190*t)*np.exp(-t/.05)),'b':(.3,lambda t,r,n:filt(r,[1800,7000],'band')*np.sin(np.pi*np.minimum(1,t/.28))**2),'h':(.07,lambda t,r,n:filt(r,[5600,10500],'band')*np.exp(-t/.014)),'o':(.35,lambda t,r,n:filt(r,[5200,10000],'band')*np.exp(-t/.11)),
 'c':(.22,lambda t,r,n:filt(r,[900,3000],'band')*(np.exp(-t/.03)+.6*np.exp(-((t-.02)/.006)**2))),'w':(.12,lambda t,r,n:np.sin(2*np.pi*920*t)*np.exp(-t/.02)+.4*np.sin(2*np.pi*1510*t)*np.exp(-t/.012)),'t':(.45,lambda t,r,n:np.sin(2*np.pi*(98*t+1.2*(1-np.exp(-t/.04))))*np.exp(-t/.15)),'T':(.5,lambda t,r,n:np.sin(2*np.pi*(72*t+1.4*(1-np.exp(-t/.05))))*np.exp(-t/.19)),
 'a':(.3,lambda t,r,n:sum(np.sin(2*np.pi*f*t) for f in(587,845,1270))*np.exp(-t/.08)),'r':(.1,lambda t,r,n:filt(r,[2600,6000],'band')*np.exp(-t/.02))}
@cached
def dkt_(k): d,f=DRM[k]; n,t=tt_(d); return cut(norm(f(t,R2.normal(size=n),n)),.001,.02)
def _rows(style,t,j,mo):
    SP=SPECS[style]; e=SP['e']
    for r in SP[mo].strip().splitlines():
        h,*B=[x.strip() for x in r.split('|')]; h=h.split(); bar=B[j%len(B)]; g_=float(h[1]); p=float(h[2]) if len(h)>2 else 0
        for a in bar.split():
            if h[0]=='dr':
                k,q=a.split(':'); [K(dkt_(k),t+float(x)*e,g_*(.8 if float(x)%1 else 1),p) for x in q.split(',')]; continue
            q,m=a.split(':'); m,_,d=m.partition('x'); d=float(d or 1.5)*e
            for i,z in enumerate(m.split('+')):
                s_=SP['fn'][h[0]](int(z),round(d,3)); (M_ if SP['ins'][h[0]][2]==0 else P)(s_,t+float(q)*e+.012*i,g_,p)
def STYLE(name,e,n,end,ins,**moods):
    SPECS[name]=dict(e=e,ins=ins,fn={k:_mk(v) for k,v in ins.items()},**moods); BAR[name]=e*n; b=SPECS[name]['fn'][end[1]]; END[name]=(end[0],lambda m:b(m,3)); LPQ[name]=4700
    globals()[name]=lambda t,j,i,mo,last:_rows(name,t,j,mo if mo in SPECS[name] else 'tense')
ODD=[(1,1),(3,.4),(5,.2),(7,.1)]; SAW=[(h,1/h**1.1) for h in range(1,12)]; SOFT=[(1,1),(2,.3),(3,.1)]; REED=[(1,.7),(2,1),(3,.7),(4,.5),(5,.35),(6,.2)]; BELL=[(1,1),(2.76,.35),(5.4,.12)]; PLK=[(h,abs(__import__('math').sin(h*.9))/h**.9) for h in range(1,11)]; ORG=[(.5,.5),(1,1),(2,.6),(4,.3)]
import glob as _gl
for _q in _gl.glob('mus_*.py'): exec(compile(open(_q,encoding='utf-8').read(),_q,'exec'))
def play(style):
    bar=BAR[style]; n=int((D-1.9)/bar); tend=n*bar; mood=None; j=0
    for i in range(n):
        t=i*bar; mo=[m['mood'] for m in PJ['music'] if m['from']<=t+bar*.4][-1]
        j=0 if mo!=mood else j+1; mood=mo; globals()[style](t,j,i,mo,i>n-6)
    ms,ins=END[style]; [P(ins(m),tend+.04*k,.3) for k,m in enumerate(ms)]; [M_(bow(m,D-tend-.7,1500,0),tend,.06) for m in ms[1:4]]
    if style=='chase': K(timp(36),tend,.5)
    plk[:]=filt(plk,{**dict(ooze=4500,cosmo=4700,pyre=4600,hush=4600,avalon=4700,somnia=4400,dash=4600,coven=4700,pactum=4400,colossus=4800,abysm=4600,orrery=5200,lament=4600,xue=4800,yama=4600,jianghu=4700,jade=5000,anvil=4800,iron=4800,khonsu=5200,helheim=5000,titan=4600,norse=5200,aksak=5000,quark=5000,abyss=4600,savanna=5200,tango=4600,monk=3200,raga=3000,waltz=6000,chase=5000),**LPQ}[style],'low',1)  # take the edge off, a voice speaks over it
    print('score',style,n,'bars of',bar,'s, last chord at %.1f of %.1f'%(tend,D))
