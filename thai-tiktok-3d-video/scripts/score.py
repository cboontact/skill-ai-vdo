"""score.py  runs inside audio.py when project.json has "score". Four scores that follow the story instead of looping:
  organ   pipe organ waltz in A minor that keeps growing        synth  driving 80s space synth in E minor, drums
  piano   felt piano and slow strings, B minor / D, no drums    cosmic mysterious deep space in C sharp minor: drone, far choir, glass bells with echo, theremin; no beat
"score": {"style": ..., and optionally
  "end": start of the brighter closing section (default: start of the last scene), "hit": second of the biggest moment, "hush": second the music goes nearly silent until "end",
  "levels": [[second, 0..1], ...] how full the music is, under 0.12 = silent (default: a slow rise to the hit),
  "melody": cosmic only, [[[second, midi note], ..., [end second, 0]], ...] theremin lines (default: made from the chords)}
Bars are stretched slightly so that one always starts exactly at "end"."""
SCO=PJ['score']; _sc=PJ['scenes']; END=float(SCO.get('end',_sc[-1]['start'])); HZ=float(SCO.get('hit',END*.84)); _hush=float(SCO.get('hush',END))
_def=[[0,.40],[END*.12,.50],[END*.3,.58],[END*.45,.42],[END*.6,.62],[HZ-.1,.86],[HZ,1.],[HZ+.6,.70],[max(HZ+.7,_hush-.1),.70]]+([[_hush,.05],[END-.2,.05]] if _hush<END-.5 else [])+[[END,.72],[D-3,.86],[D,.90]]
_L=np.array(SCO.get('levels') or _def,float); _tp=np.arange(int(1.1*SR))/SR; _TC={}
def fit(x): return END/max(1,round(END/x))  # bar length near x seconds with a bar line at END
def fi(k,n,t,bar): return n-1 if last_bar(t,bar) else k%n  # closing chords go round, the last bar is home
def last_bar(t,bar): return D-t<1.6*bar  # a short leftover joins the last bar, so no new chord starts just before the end
def lv(t): return float(np.interp(t,_L[:,0],_L[:,1]))
def tone(m,d,amps,att=.02,rel=.2,det=.0,vib=0.,fc=None):  # additive stereo tone, m = midi note; repeated notes are kept
    key=(m,round(d,2),tuple(amps),att,rel,det,vib,fc and round(fc,-2))
    if key not in _TC: _TC[key]=_tone(m,d,amps,att,rel,det,vib,fc)
    return _TC[key]
def _tone(m,d,amps,att,rel,det,vib,fc):
    n=int((d+rel)*SR); t=np.arange(n)/SR; x=np.zeros((n,2)); f=f0(m)
    for c in (0,1):
        for dt in ((-det,det) if det else (0,)):
            ff=f*2**((dt+(c-.5)*.04)/12); ph=2*np.pi*ff*t+(vib*np.sin(2*np.pi*5.1*t+c)*np.minimum(1,t/.8) if vib else 0)
            z=np.exp(1j*ph).astype(np.complex64); p=np.ones(n,np.complex64); k=0  # whole harmonics by repeated multiplication, much faster than a sine each
            for h,a in amps:
                fh=ff*h
                if fh>14000: continue
                if fc: a=a/np.sqrt(1+(fh/fc)**4)
                if h!=int(h): x[:,c]+=a*np.sin(ph*h+rng.random()*6.28); continue
                while k<h: p*=z; k+=1
                if a>.002: x[:,c]+=(p*np.complex64(a*np.exp(1j*rng.random()*6.28))).imag
    return x*(np.minimum(1,t/att)*np.clip((d+rel-t)/rel,0,1)**1.5)[:,None]
SAW=[(h,1/h) for h in range(1,22)]; SQ=[(h,1/h) for h in range(1,16,2)]
ORG=[(.5,.45),(1,1.),(2,.62),(3,.30),(4,.40),(6,.14),(8,.18)]; FLU=[(1,1.),(2,.22),(3,.10),(4,.05)]
def put(b,t,x,g,pan=0.): add(b,x*np.array([min(1,1-pan),min(1,1+pan)]),t,g)
def snare(t,g): put(plk,t,np.repeat((noiseb(.32,300,7000,.001,.11)+.6*np.sin(2*np.pi*185*np.arange(int(.32*SR))/SR)*env(int(.32*SR),.001,.05))[:,None],2,1),g)
def organ():  # A minor waltz, pipe organ that keeps growing
    bar=fit(1.9); e=bar/6; pr=[(41,[57,60,64],76),(43,[59,62,67],79),(45,[60,64,69],81),(40,[60,64,67],79),(41,[57,60,65],84),(43,[59,62,67],83),(45,[60,64,69],84),(43,[59,62,67],86)]
    fin=[(36,[60,64,67],79),(43,[59,62,67],83),(41,[57,60,65],81),(36,[60,64,67],84),(36,[60,64,67],84)]
    i=0; t=0.
    while D-t>.6*bar:
        F=t>=END-.05; b,ch,me=(fin[fi(int(round((t-END)/bar)),5,t,bar)] if F else pr[i%8]); L=lv(t+.1); d=D-t-.05 if last_bar(t,bar) else bar
        if L>.12:
            put(mus,t,tone(b,d,ORG,.05,.5),.050*L+.012)
            if L>.45: [put(mus,t,tone(k,d,FLU,.10,.5,.04),.030*L) for k in ch]
            if L>.72: put(mus,t,tone(b-12,d,FLU,.05,.5),.075*L); [put(mus,t,tone(k+12,d,ORG,.06,.4),.012*L) for k in ch]
            if L>.52: put(mus,t,tone(me,d*.96,FLU,.08,.5,.05,.12),.034*L,.15)
            pat=[2,0,1,2,1,0] if i%2 else [2,1,0,1,2,1]
            for k in range(6):
                tk=t+k*e; l=lv(tk)
                if tk>D-1.6 or l<.12: continue
                put(plk,tk,tone(ch[pat[k]]+12,e*.55,FLU+[(8,.06)],.008,.22),.050*(.45+.75*l)*(1.15 if k%3==0 else .85),.45*np.sin(k*2.1))
                if l>.78: put(plk,tk+e/2,tone(ch[pat[(k+2)%6]]+24,e*.3,FLU,.006,.16),.020*l,-.45*np.sin(k*2.1))
            if L>.68: kick(t,.34*L,48); L>.9 and kick(t+bar/2,.22*L,52)
        elif L>.02: put(plk,t,tone(88,bar*.8,[(1,1.)],.4,.8),.014)
        i+=1; t=i*bar
def synth():  # E minor, driving 80s space synth
    bar=fit(1.9); bt=bar/4; pr=[(40,[64,67,71]),(36,[64,67,72]),(43,[62,67,71]),(38,[62,66,69])]; fin=[(36,[64,67,72]),(38,[62,66,69]),(43,[62,67,71]),(43,[62,67,71]),(43,[62,67,71])]
    i=0; t=0.; pump=np.ones(N)
    while D-t>.6*bar:
        F=t>=END-.05; b,ch=(fin[fi(int(round((t-END)/bar)),5,t,bar)] if F else pr[(i//2)%4]); L=lv(t+.1); d=D-t-.05 if last_bar(t,bar) else bar
        if L>.12:
            for k in ch: put(mus,t,tone(k,d,SAW,.12,.35,.09,0,500+1800*L),.022*(.5+.6*L))
            last=last_bar(t,bar)
            for k in range(8):
                tk=t+k*bt/2; l=lv(tk)
                if last or l<.12: continue
                put(mus,tk,tone(b+(12 if k%4==3 else 0),bt*.36,SAW,.006,.06,.04,0,260+1300*l),.085*(.5+.6*l))
            for k in range(16):
                tk=t+k*bt/4; l=lv(tk)
                if last or l<.4: continue
                nt=[0,1,2,1,2,0,1,2][k%8]; put(plk,tk,tone(ch[nt]+(12 if k%3 else 24),bt*.12,SQ,.004,.12,0,0,1200+3500*l),.026*l,.6*np.sin(k*.9))
                if l>.55: add(drm,noiseb(.06,7000,15000,.001,.016),tk,.05*l*(1.5 if k%4==2 else .7),.2)
            if not last:
                for k in range(4):
                    if lv(t+k*bt)>.5:
                        kick(t+k*bt,.42*L,47); j=int((t+k*bt)*SR); m=min(int(.3*SR),N-j); pump[j:j+m]=np.minimum(pump[j:j+m],.35+.65*np.linspace(0,1,m)**.7)
                    if k%2 and lv(t+k*bt)>.62: snare(t+k*bt,.12*L)
            else: put(mus,t,tone(b,d*.8,SAW,.01,.6,.05,0,700),.09)
        elif L>.02: put(plk,t,tone(83,bar*.8,[(1,1.)],.4,.8),.012)
        i+=1; t=i*bar
    mus[:]*=pump[:,None]
def pno(m,g,t,pan=0.):
    if m not in _PC: _PC[m]=_pno(m)
    add(plk,_PC[m],t,g*.13,pan)
_PC={}
def _pno(m):
    d=min(4.5,6.5*2**(-(m-48)/18)+1.2); n=int(d*SR); tt=np.arange(n)/SR; f=f0(m); x=np.zeros(n)
    for h in range(1,11):
        fh=f*h*np.sqrt(1+.0004*h*h)
        if fh<9000: x+=np.sin(2*np.pi*fh*tt+h)*np.exp(-tt*(1.0+.55*h)*(f/260)**.45)/h**1.55
    x=x*np.minimum(1,tt/.004)*np.clip((d-tt)/.3,0,1)+.05*filt(rng.normal(size=n),[200,1500],'band')*np.exp(-tt/.012); return x
def piano():  # D major / B minor, felt piano and slow strings, no drums
    bar=fit(3.42); q=bar/8; pr=[(43,[59,62,66,69]),(38,[57,62,64,69]),(40,[59,62,66,67]),(45,[57,61,64,71])]; fin=[(38,[57,62,66,69]),(43,[59,62,66,74]),(38,[57,62,66,69])]
    ml=[78,76,74,73,71,74,76,81]; i=0; t=0.
    while D-t>.6*bar:
        F=t>=END-.05; b,ch=(fin[fi(int(round((t-END)/bar)),3,t,bar)] if F else pr[i%4]); L=lv(t+.2); d=D-t-.05 if last_bar(t,bar) else bar
        if L>.12:
            pno(b,.9*(.5+.6*L),t,-.2); pno(b+12,.5*L,t+q*4,-.1)
            for k in ch: put(mus,t,tone(k,d,SAW,1.1,1.0,.07,.10,500+900*L),.017*(.25+L))
            put(mus,t,tone(b,d,SAW,.8,1.0,.05,.06,420),.030*(.3+L))
            if L>.7: [put(mus,t,tone(k+12,d,SAW,1.0,1.0,.08,.14,1700),.0085*L) for k in ch[1:]]
            for k in range(8):
                tk=t+k*q+rng.normal()*.008
                if tk>D-1.8 or lv(tk)<.12: continue
                if L>.38 or k%2==0: pno(ch[[0,2,1,3,2,1,3,2][k]]+(12 if k%4==3 else 0),(.42+.35*L)*(1.1 if k==0 else .8),tk,.35*np.sin(k*1.4))
            if L>.42 and t<D-3: pno(ml[i%8],.62,t+q*2,.25); pno(ml[(i+3)%8]+(0 if i%2 else -5),.45,t+q*5,.15)
            if L>.85: kick(t,.30,40); kick(t+bar/2,.2,40)
        elif L>.02: pno(90,.35,t+.2,.3)
        i+=1; t=i*bar
def cosmic():  # C sharp minor with chords that slip sideways; no beat: drone, far voices, glass bells with echo, a gliding theremin
    bar=fit(4.275); T=np.arange(N)/SR; LV=np.interp(T,_L[:,0],_L[:,1]); gate=np.interp(T,_L[:,0],np.minimum(1,_L[:,1]/.2)); lp=lambda x,f:filt(x,f,'low')
    pr=[(37,[61,64,68,75]),(33,[60,64,69,71]),(37,[61,64,68,73]),(41,[60,65,68,72]),(37,[61,64,68,75]),(40,[59,64,67,71]),(33,[60,64,69,76]),(42,[61,66,69,72])]; fin=[(45,[61,64,69,76]),(40,[59,64,68,75]),(40,[59,64,68,75])]
    # drone: slow beating partials
    for c in (0,1):
        d=sum(a*np.sin(2*np.pi*f0(m)*T*(1+.0012*(c-.5)*k)+k)*(.65+.35*np.sin(2*np.pi*(.05+.017*k)*T+k*2+c)) for k,(m,a) in enumerate([(25,.8),(37,1.),(44,.42),(49,.30),(56,.12),(63,.05)],1))
        mus[:,c]+=d*.055*(.45+.6*LV)*gate*np.where(T<END,1,np.clip(1-(T-END)/1.5,0,1))
    # solar wind: noise through three slowly drifting bands
    w=rng.normal(size=(N,2))
    for f,p,a in ((260,.041,1.),(620,.029,.55),(1500,.023,.22)): mus[:]+=filt(w,[f*.8,f*1.25],'band')*((.5+.5*np.sin(2*np.pi*p*T[:,None]+f+np.array([0,1.7])))**2)*(a*.055*(.3+.8*LV)*gate)[:,None]
    def voice(m,d,g,t):  # far choir: harmonics shaped by vowel peaks
        f=f0(m); amps=[(h,(np.exp(-((f*h-430)/190)**2)+.55*np.exp(-((f*h-900)/230)**2)+.10*np.exp(-((f*h-2500)/420)**2)+.10/h)) for h in range(1,16)]; put(plk,t,tone(m,d,amps,1.5,1.6,.10,.16),g)
    def bell(m,t,g,pan):
        n=int(3.2*SR); tt=np.arange(n)/SR; f=f0(m); x=sum(a*np.sin(2*np.pi*f*r*tt+r)*np.exp(-tt/dc) for r,a,dc in ((1,1.,1.1),(2.0,.35,.7),(2.76,.30,.45),(5.4,.12,.18)))*np.minimum(1,tt/.004)
        for k in range(6):  # echoes wander left and right, darker each time
            tk=t+k*.641
            if tk>=D-.5 or lv(tk)<.12: break
            add(plk,lp(x,5200*.68**k),tk,g*.055*.62**k,pan*(-1)**k)
    i=0; t=0.
    while D-t>.6*bar:
        F=t>=END-.05; b,ch=(fin[fi(int(round((t-END)/bar)),3,t,bar)] if F else pr[i%8]); L=lv(t+.3); d=D-t-.1 if last_bar(t,bar) else bar; u=min(d,max(.8,_hush-t)) if t<_hush else d
        if L>.12:
            for j,k in enumerate(ch[:3]): voice(k,u,.030*(.45+.7*L),t)
            voice(ch[0]-12,u,.030*(.4+.6*L),t); put(mus,t,tone(b,u,[(1,1.),(2,.5),(3,.18),(4,.07)],1.0,1.2,.05),.060*(.35+.6*L))
            if L>.6: voice(ch[3],u,.020*L,t); put(mus,t,tone(b-12,u,[(1,1.),(2,.8),(3,.5),(4,.3),(5,.2),(6,.12)],1.6,1.0,.06),.050*L)
            mo=[(0,ch[3]+12),(.24,ch[1]+12),(.55,ch[2]+12)] if i%2==0 else [(.12,ch[2]+24),(.47,ch[3]+12)]
            for q,m in mo:
                if t+q*bar<D-2: bell(m,t+q*bar+rng.normal()*.03,.9*(.6+.5*L),.55*(-1)**i)
            if L>.6 and not F:  # slow pulse deep below, closer together as the fall goes on
                for k in range(4 if L>.8 else 2): j=t+k*bar/(4 if L>.8 else 2); add(drm,np.sin(2*np.pi*(41*_tp+1.2*(1-np.exp(-14*_tp))))*np.exp(-_tp/.28)*np.minimum(1,_tp/.012),j,.34*lv(j))
        i+=1; t=i*bar
    # theremin: one gliding line, only where the voice of the story leaves room
    def line(ns,g):
        a,e=ns[0][0],ns[-1][0]; n=int((e-a)*SR); tt=a+np.arange(n)/SR; ts=np.array([x for x,_ in ns]); idx=np.clip(np.searchsorted(ts,tt,'right')-1,0,len(ns)-2); m=np.array([y for _,y in ns],float)[idx]; k=int(.32*SR); m=fftconvolve(np.pad(m,(k,k),'edge'),np.hanning(k)/np.hanning(k).sum(),'same')[k:-k]
        f=f0(m+.22*np.sin(2*np.pi*4.7*tt)*np.clip((tt-a)/1.5,0,1)); ph=2*np.pi*np.cumsum(f)/SR; x=(np.sin(ph)+.16*np.sin(2*ph)+.05*np.sin(3*ph))*np.clip((tt-a)/.9,0,1)*np.clip((e-tt)/1.1,0,1); add(plk,x,a,g,.15)
    mel=SCO.get('melody')
    if not mel:  # a phrase in every fourth bar, on chord notes, away from the silence
        mel=[]; nb=int(round(END/bar))
        for i0 in list(range(1,nb-1,4))+[nb]:
            a=i0*bar; q=[(pr[(i0+k)%8] if i0<nb else fin[k%3])[1] for k in (0,1)]; e=a+bar*1.95
            if e<D-.4 and not (a<END and e>_hush): mel.append([[a+.3*bar,q[0][3]],[a+.65*bar,q[0][2]+12],[a+bar,q[1][3]],[a+1.4*bar,q[1][1]+12],[e,0]])
    for ns in mel: line(ns,.026)
    # swells that breathe in backwards towards the big moments
    for tc,g in [(x['start'],.55) for x in _sc[1:] if x['start']>2.5 and x['start']<_hush]+[(HZ,1.)]:
        n=int(2.4*SR); q=np.linspace(0,1,n); x=sum(np.sin(2*np.pi*f0(m)*np.arange(n)/SR*(1+.002*k)+k) for k,m in enumerate((49,56,61,64,68)))[:,None]*q[:,None]**3.2*np.array([1.,.96])+filt(rng.normal(size=(n,2)),[500,4200],'band')*q[:,None]**4*1.2; x[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]; add(plk,x,tc-2.4,.030*g)
    n=int(4.5*SR); tt=np.arange(n)/SR; add(mus,sum(np.sin(2*np.pi*f0(m)*tt+m)*a for m,a in ((25,1.),(32,.6),(37,.7),(44,.35),(50,.16)))*np.minimum(1,tt/.05)*np.exp(-tt/1.5),HZ,.13)
dict(organ=organ,synth=synth,piano=piano,cosmic=cosmic)[SCO['style']]()
