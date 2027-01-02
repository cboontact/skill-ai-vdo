# club: Jersey club at 140, G major, chopped voices on the old tune Auld Lang Syne (traditional, 1799), slap-house bass, marimba, glassy chords
B=60/140; U=lambda b:b*B
def osc(f,n,k=12,saw=True,det=0.):
    t=np.arange(n)/SR; x=np.zeros(n)
    for h in range(1,k+1):
        if f*h<11000 and (saw or h%2): x+=np.sin(2*np.pi*f*h*t*(1+det)+h*1.3)/h
    return x
def E_(n,a,d,r=.01): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)*np.clip((n/SR-t)/r,0,1)
def form(x,ps): return sum(g*filt(x,[f*.88,f*1.13],'band') for f,g in ps)
AH=((760,1.),(1180,.8),(2650,.45)); OO=((380,1.),(860,.6),(2400,.2)); EH=((560,1.),(1800,.7),(2550,.5))
def vox(m,t,d,g,v=AH,pan=0.,sl=0.):  # one chopped "ah", with a quick slide into the note
    n=int((d+.05)*SR); tt=np.arange(n)/SR; f=f0(m)*2**(-sl/12*np.exp(-tt/.035)+.12/12*np.sin(2*np.pi*5.6*tt)*np.minimum(1,tt/.2)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph+h*.7)/h**.75 for h in range(1,18) if f0(m)*h<9000)
    x=form(x,v)*np.minimum(1,tt/.008)*np.clip((d+.05-tt)/.05,0,1); add(plk,x,t,g,pan); add(plk,x,t+.75*B,g*.25,-pan-.4)
def mar(m,t,g,pan=0.): n=int(.5*SR); tt=np.arange(n)/SR; f=f0(m); add(plk,(np.sin(2*np.pi*f*tt)*np.exp(-tt/.16)+.45*np.sin(2*np.pi*f*4*tt)*np.exp(-tt/.035)+.2*np.sin(2*np.pi*f*10*tt)*np.exp(-tt/.012)),t,g,pan)
def stab(ch,t,d,g):
    n=int((d+.08)*SR); tt=np.arange(n)/SR
    for c in (0,1):
        x=sum(osc(f0(m),n,9,True,(c-.5)*.006) for m in ch); x=filt(x,3400,'low')*np.minimum(1,tt/.006)*np.exp(-tt/(d*1.3))*np.clip((d+.08-tt)/.08,0,1); y=np.zeros((n,2)); y[:,c]=x; add(mus,y,t,g)
def sub(m,t,d,g):
    n=int((d+.03)*SR); tt=np.arange(n)/SR; f=f0(m); x=np.tanh(1.8*(np.sin(2*np.pi*f*tt)+.45*np.sin(2*np.pi*2*f*tt)*np.exp(-tt/.09)+.25*np.sin(2*np.pi*4*f*tt)*np.exp(-tt/.05)))*np.minimum(1,tt/.005)*np.clip((d+.03-tt)/.03,0,1); add(mus,np.stack([x,x],1),t,g)
def bd(t,g): n=int(.28*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*(46*tt+5.2*(1-np.exp(-tt/.028))))*np.exp(-tt/.10)+.25*noiseb(.28,2000,7000,.001,.004)[:n]; add(drm,x,t,g)
def clap(t,g):
    for k in (0,.011,.023): add(drm,noiseb(.22,900,6500,.001,.02 if k<.02 else .075),t+k,g*.6,(k-.01)*20)
def hat(t,g,d=.02): add(drm,noiseb(.1,7500,15000,.001,d),t,g,.25)
TUNE=[(0,55+12,1)]+[(1,72,1.5),(2.5,72,.5),(3,72,1),(4,76,1),(5,74,1.5),(6.5,72,.5),(7,74,1),(8,76,1),(9,72,1.5),(10.5,72,.5),(11,76,1),(12,79,1),(13,81,3),(16,81,1),(17,79,1.5),(18.5,76,.5),(19,76,1),(20,72,1),(21,74,1.5),(22.5,72,.5),(23,74,1),(24,76,1),(25,72,1.5),(26.5,69,.5),(27,69,1),(28,67,1),(29,72,3)]  # in C, pickup first
CH=[[60,64,67,71],[59,62,67,69],[57,60,64,71],[60,64,65,69],[60,64,67,71],[59,62,65,69],[57,60,64,65],[60,64,67,74]]; RT=[36,31,33,29,36,31,29,36]
def club():
    tr=-5; nb=int(round(D/B))
    for bar in range(nb//4):
        t=bar*4; intro=bar<1; lastb=bar==nb//4-1; ci=(bar-1)%8 if bar else 7; ch=[m+tr for m in CH[ci]]; r=RT[ci]+tr+12
        if lastb:  # closing chord rings
            stab([m+tr for m in CH[0]],U(t),3.2*B,.055); sub(RT[0]+tr+12,U(t),2.6*B,.25); bd(U(t),.9); clap(U(t),.3); continue
        for p,d in ((0,.7),(1.5,.45),(2.75,.45),(3.5,.4)): stab(ch,U(t+p),d*B*1.1,.05)
        if not intro or 1:
            for p in (0,1,2,2.75,3.5): bd(U(t+p),.85)      # the five-kick club pattern
            for p in (1,3): clap(U(t+p),.34)
            for p in range(8): hat(U(t+p*.5+.25),.10+.05*(p%2)); 
            hat(U(t+1.5),.13,.07); hat(U(t+3.5),.13,.07)
            for p in ((3.25,3.5,3.75) if bar%4==3 else ()): clap(U(t+p),.2)
        for p,d,o in ((0,.45,0),(.75,.3,0),(1.5,.4,12),(2,.45,0),(2.75,.5,0),(3.5,.35,12)): sub(r+o,U(t+p),d*B,.24)
        for k,q in enumerate((0,2,1,3,2,1,3,2)):           # marimba ripple
            if k%2 or bar%2: mar(ch[q]+12,U(t+k*.5),.055,.5*np.sin(k*1.7+bar))
    for c0 in (3,35):
        for p,m,d in TUNE:
            b=c0+p+0; m=m+tr+(12 if c0==35 and m<69 else 0)
            if b>nb-4: break
            vox(m,U(b),d*B*.62,.30,(AH,EH,OO)[int(p*2)%3],.15*(-1)**int(p),2 if p%1 else 5); mar(m+12,U(b),.05)
            if d>=1: vox(m,U(b+.75*d),.10,.13,EH,-.5,0)
    for p,m in ((72,72),(72.75,76),(73.5,79),(74.75,76),(76,79),(76.75,81),(77.5,84),(78.75,79)): vox(m+tr,U(p),.5*B,.26,AH,.1,3); mar(m+tr+12,U(p),.06)
# ---- effects made for this clip
def _s(x,t,g,pan=0.): add(sfx,x/(np.abs(x).max()+1e-9)*.5,t,g,pan)
def tt_(d): return np.arange(int(d*SR))/SR
def gl(f1,f2,d,c=.3): t=tt_(d); f=f1*(f2/f1)**((t/d)**c); return np.sin(2*np.pi*np.cumsum(f)/SR)
def bleat(t,g):  # "baa"
    u=tt_(.62); f=(330-60*u)*(1+.055*np.sign(np.sin(2*np.pi*11*u))*np.minimum(1,u/.1)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**.6 for h in range(1,22)); _s(form(x,((700,1.),(1650,.9),(2900,.5)))*(.62+.38*np.sin(2*np.pi*11*u))*np.minimum(1,u/.03)*np.clip((.62-u)/.15,0,1),t,g,.1)
def zoomout(t,g): u=tt_(.7); _s(gl(1500,120,.7,.6)*np.exp(-u/.3)+.5*filt(rng.normal(size=len(u)),[500,2500],'band')*u*np.exp(-u/.2)*3,t,g,.4)
def chatpop(t,g,up): a,b=((520,780) if not up else (780,1170)); u=tt_(.3); y=np.sin(2*np.pi*a*u)*np.exp(-u/.05); k=int(.085*SR); z=np.sin(2*np.pi*b*u)*np.exp(-u/.08); y[k:]+=z[:-k]; _s(y,t,g,-.2 if not up else .2)
def slam(t,g): u=tt_(.6); _s(np.sin(2*np.pi*(70*u+6*(1-np.exp(-u/.03))))*np.exp(-u/.14)+.5*filt(rng.normal(size=len(u)),[300,3000],'band')*np.exp(-u/.04)+.25*np.sin(2*np.pi*930*u)*np.exp(-u/.12),t,g)
def flip(t,g): u=tt_(.16); _s(filt(rng.normal(size=len(u)),[1500,8000],'band')*np.sin(np.pi*u/.16)**2*(1+np.sin(2*np.pi*42*u)),t,g)
def popper(t,g):
    u=tt_(.9); x=filt(rng.normal(size=len(u)),[700,6000],'band')*np.exp(-u/.025)*2+.7*gl(900,200,.9,.15)*np.exp(-u/.03)
    for k in range(40): j=int((.05+rng.random()*.7)*SR); m=300; x[j:j+m]+=rng.normal(size=m)*np.hanning(m)*.16*(1-j/len(x))
    _s(x,t,g)
def hop(t,g): u=tt_(.28); _s(gl(260,760,.28,.7)*np.sin(np.pi*u/.28)**.7,t,g)
def shine(t,g): u=tt_(1.); x=sum(np.where(u>k*.045,np.sin(2*np.pi*f*(u-k*.045))*np.exp(-(u-k*.045).clip(0)/.22),0) for k,f in enumerate((1568,1976,2349,3136,3951))); _s(x,t,g,.3)
def twirl(t,g): u=tt_(.6); _s(filt(rng.normal(size=len(u)),[600,3500],'band')*np.sin(np.pi*u/.6)**2*(.55+.45*np.sin(2*np.pi*(5*u+9*u*u))),t,g,-.3)
def coins(t,d,g):
    for k in range(16): u=tt_(.22); f=2600+rng.random()*2600; _s((np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.51*u))*np.exp(-u/.05),t+d*(k/16)+rng.random()*.03,g*(.4+.6*rng.random()),rng.random()*1.4-.7)
def cash(t,g): u=tt_(.5); y=filt(rng.normal(size=len(u)),[2000,7000],'band')*np.exp(-u/.012)*.8; k=int(.06*SR); z=(np.sin(2*np.pi*2093*u)+.6*np.sin(2*np.pi*2637*u)+.3*np.sin(2*np.pi*5300*u))*np.exp(-u/.16); y[k:]+=z[:-k]; _s(y,t,g,.1)
def strike(t,g): u=tt_(.24); _s(filt(rng.normal(size=len(u)),[1800,5200],'band')*np.clip(u/.02,0,1)*np.clip((.24-u)/.05,0,1)*(1+.5*np.sin(2*np.pi*55*u)),t,g,-.3)
def kiss(t,g): u=tt_(.2); _s(gl(700,1900,.2,.5)*np.exp(-((u-.07)/.03)**2)+.6*filt(rng.normal(size=len(u)),[1500,6000],'band')*np.exp(-((u-.1)/.008)**2),t,g)
def charge(t,d,g):
    for k in range(6): u=tt_(.16); f=392*2**(k*2/12); _s((np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3*f*u))*np.exp(-u/.07),t+d*k/6,g*(.7+.06*k))
def full(t,g): u=tt_(.8); _s(sum(np.where(u>k*.09,np.sin(2*np.pi*f*(u-k*.09))*np.exp(-(u-k*.09).clip(0)/.2),0) for k,f in enumerate((784,1175,1568))),t,g)
def wipe(t,g): u=tt_(.34); _s(filt(rng.normal(size=len(u)),[350,2400],'band')*np.sin(np.pi*u/.34)**2+.35*gl(180,620,.34,1.)*np.sin(np.pi*u/.34),t,g)
def rocket(t,g): u=tt_(.48); _s(gl(700,2600,.48,.8)*(u/.48)*.6+.4*filt(rng.normal(size=len(u)),[2500,8000],'band')*(u/.48),t,g,-.2)
def firew(t,g):
    u=tt_(1.5); x=filt(rng.normal(size=len(u)),[60,900],'band')*np.exp(-u/.16)*3
    for k in range(70): j=int((.18+rng.random()**1.4*1.1)*SR); m=180; x[j:j+m]+=filt(rng.normal(size=m),[2500,9000],'band')*np.hanning(m)*.9*np.exp(-j/SR/.6)
    _s(x,t,g,rng.random()*1.2-.6)
def cheer(t,g):  # a small crowd shouting "hey"
    u=tt_(1.0); x=np.zeros(len(u))
    for k in range(14):
        f=(150+190*rng.random())*(1+.22*np.exp(-((u-.18)/.16)**2))*(1+.01*np.sin(2*np.pi*(4+3*rng.random())*u)); ph=2*np.pi*np.cumsum(f)/SR; d=.07*rng.random(); x+=sum(np.sin(h*ph+rng.random()*6)/h**.7 for h in range(1,14))*np.clip((u-d)/.05,0,1)*np.exp(-np.maximum(0,u-.35-.2*rng.random())/.14)
    x=form(x,((480,1.),(1900,.8),(2700,.5)))+.06*filt(rng.normal(size=len(u)),[900,5000],'band')*np.exp(-u/.3)*np.abs(x).max()*.1
    _s(x,t,g,-.35); _s(np.roll(x,500),t+.012,g*.8,.4)
def buzz2(t,g): u=tt_(.26); _s((np.sin(2*np.pi*160*u)+.5*np.sin(2*np.pi*320*u)+.3*np.sin(2*np.pi*960*u))*(np.sin(2*np.pi*26*u)>-.2)*np.clip((.26-u)/.03,0,1)*np.clip(u/.01,0,1),t,g)
FX.update({k:globals()[k] for k in 'cheer buzz2 bleat zoomout chatpop slam flip popper hop shine twirl coins cash strike kiss charge full wipe rocket firew'.split()})
club()
