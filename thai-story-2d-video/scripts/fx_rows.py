# fx_rows.py: effects written as rows of text. ROWS("""name seconds gain [count gap] | layer ; layer | extras""")
#  layers: s f0 f1 env amp = gliding tone; t = the same, rough; n lo hi env amp = noise; b freq ring amp = struck metal/wood; l freq push ring amp = low thump; c f+f+f env amp = chord; v f0 formant env amp = voice; e f gap ring amp = second hit later
#  env: x.1 dies away in .1 s, s1.5 swells and falls, r2 rises, f1 falls, h held     extras: am rate depth, wob rate depth (pitch), cr share (crackle), step ratio (pitch of each repeat), pan (left right left), echo gap
def _env(e,tt,u):
    k,v=e[0],float(e[1:] or 1)
    return np.exp(-tt/v)*np.minimum(1,tt/.002) if k=='x' else np.sin(np.pi*u)**v if k=='s' else u**v*np.minimum(1,(1-u)/.06) if k=='r' else np.minimum(1,u*14)*(1-u)**v if k=='f' else np.minimum(1,u*12)*np.minimum(1,(1-u)*9)
def _row1(d,L,X,st):
    n,tt,u=_p8(d); y=0; wr,wd=X.get('wob',(0,0)); W=2**(wd*np.sin(2*np.pi*wr*tt))
    for a in L:
        k=a[0]; v=a[1:]
        if k in 'st':
            z=_wh(d,float(v[0])*st*(float(v[1])/float(v[0]))**u*W); q=np.sin(z) if k=='s' else np.tanh(2.2*(np.sin(z)+.5*np.sin(2*z)+.3*np.sin(3*z))); y=y+q*_env(v[2],tt,u)*float(v[3])
        elif k=='n':
            z=_n8(n,float(v[0]),float(v[1])); z=z/(np.abs(z).max()+1e-9)*1.6
            if 'cr' in X: z=z*(rng.random(n)<X['cr'][0])*2
            y=y+z*_env(v[2],tt,u)*float(v[3])
        elif k=='b': y=y+_b8(float(v[0])*st,tt,float(v[1]),X.get('par',((1,1),(2.76,.35),(5.4,.12))))*float(v[2])
        elif k=='l': y=y+_l8(tt,float(v[0]),float(v[1]),.03,float(v[2]))*float(v[3])
        elif k=='c':
            F=[float(f)*st for f in v[0].split('+')]; y=y+sum(np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt) for i,f in enumerate(F))/len(F)**.6*_env(v[1],tt,u)*float(v[2])
        elif k=='v':
            f=float(v[0])*st; z=_wh(d,f*(1+.02*np.sin(2*np.pi*5*tt))*W); y=y+sum(np.sin(h*z)*(np.exp(-((h*f-float(v[1]))/260)**2)+.3*np.exp(-((h*f-2.4*float(v[1]))/420)**2)) for h in range(1,int(4000/f)+1) if h<40)*_env(v[2],tt,u)*float(v[3])
        elif k=='e':
            z=np.maximum(0,tt-float(v[1])); y=y+np.sin(2*np.pi*float(v[0])*st*z)*np.exp(-z/float(v[2]))*(tt>float(v[1]))*float(v[3])
    if 'am' in X: r,p=X['am']; y=y*(1-p/2+p/2*np.sin(2*np.pi*r*tt))
    if 'echo' in X: k=int(X['echo'][0]*SR); y=np.concatenate([y,np.zeros(2*k)]); z=y.copy(); z[k:]+=.45*y[:-k]; z[2*k:]+=.2*y[:-2*k]; y=z
    return y
_NK=0
def ROWS(txt,suf=''):  # suf = clip number added to every name, so no name can clash
    for r in txt.strip().splitlines():
        p=[x.strip() for x in r.split('|')]; h=p[0].split()
        if not h or h[0][0]=='#': continue
        nm,d,gn=h[0]+suf,float(h[1]),float(h[2]); N=int(h[3]) if len(h)>3 else 1; gap=float(h[4]) if len(h)>4 else .3; L=[x.split() for x in p[1].split(';')]; X={}
        for e in (p[2].split(';') if len(p)>2 else []):
            w=e.split(); X[w[0]]=tuple(float(q) for q in w[1:]) or (1,)
        assert nm not in FX,nm+' exists'
        def go(t,g=None,k=None,d=d,gn=gn,N=N,gap=gap,L=L,X=X):
            for i in range(int(k or N)):
                x=_g8(_row1(d,L,X,X.get('step',(1,))[0]**i)); q=(g or gn)*(.94 if i%2 else 1)
                if 'pan' in X: add(sfx,x,t+gap*i,q,(-.5,.4,0)[i%3])
                else: _pu(t+gap*i,x,q,.03)
        FX[nm]=go
