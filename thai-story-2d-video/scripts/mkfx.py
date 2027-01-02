"""mkfx.py NN ROOTHZ SCALE   reads sfx.txt: first line = music cuts ('T@0 H@2: ...'), then one effect per line: 'kind scene:word[+off] [gain multiplier]'.
Every line becomes its own new sound: the kind picks a recipe, the clip number seeds its pitches, bands and lengths, tones come from ROOT and SCALE (minor|major|phryg|hira|whole|dorian). Writes fx_tabNN.py and mk_sfx.py."""
import sys,random
NN,root,sc=sys.argv[1],float(sys.argv[2]),sys.argv[3]; R=random.Random(f'clip{NN}')
SC=dict(minor=[0,3,7,10,12],major=[0,4,7,9,12],phryg=[0,1,5,7,8],hira=[0,2,3,7,8],whole=[0,2,4,6,8],dorian=[0,2,3,7,9])[sc]
def q(a,b): return round(R.uniform(a,b),3)
def n(oc=0,i=None): i=R.randrange(len(SC)) if i is None else i%len(SC); return round(root*2**(oc+SC[i]/12),1)
def ch(oc,k=3): s=R.randrange(3); return '+'.join(str(n(oc+(s+j)//5,s+j)) for j in range(k))
def band(a,b): lo=int(q(a,a*1.5)); return f'{lo} {int(max(lo*2,q(b*.75,b*1.25)))}'
P={
'title':lambda:(q(1.7,2.1),.48,f'c {ch(-1,4)} f{q(.6,.9)} 1 ; b {n(1)} {q(.5,.9)} .5 ; l {int(q(42,54))} 2.3 .26 1'),
'hit':lambda:(q(1.2,1.6),.6,f'l {int(q(40,60))} {q(2,2.8)} {q(.2,.34)} 1.4 ; n {band(130,3600)} x{q(.08,.16)} 1 ; b {n(-1)} .3 .3'),
'boom':lambda:(q(1.9,2.4),.66,f'l {int(q(36,44))} {q(2.4,3)} {q(.4,.55)} 1.4 ; n {band(90,5200)} x{q(.26,.4)} 1.1 ; b {n(0)} .25 .25 | cr {q(.25,.4)}'),
'punch':lambda:(q(.4,.55),.48,f'l {int(q(66,90))} {q(1.8,2.4)} .08 1.2 ; n {band(400,4400)} x{q(.04,.06)} 1',2,q(.3,.45)),
'whoosh':lambda:(q(.8,1.2),.44,f'n {band(450,4200)} s{q(1.1,1.8)} 1 ; s {int(q(260,420))} {int(q(600,980))} s1 .25 | pan'),
'swoop':lambda:(q(.9,1.3),.4,f'n {band(700,5600)} s{q(1,1.5)} 1 ; s {int(q(800,1200))} {int(q(240,380))} s1 .35 | pan'),
'bell':lambda:(q(1.5,2),.32,f'b {n(2)} {q(.5,.8)} .8 ; e {n(3)} {q(.15,.3)} .5 .6 ; e {n(3)} {q(.4,.6)} .5 .4'),
'spark':lambda:(q(.2,.3),.33,f'b {n(3)} {q(.05,.1)} 1 ; b {n(4)} .05 .4 ; n {band(3000,9000)} x.03 .2 | step {q(1.05,1.14)} ; pan',R.randint(5,7),q(.1,.15)),
'pop':lambda:(q(.26,.36),.36,f's {int(q(260,420))} {int(q(700,1100))} x{q(.07,.1)} 1 ; b {n(2)} .05 .4 | step {q(1.07,1.16)}',3,q(.17,.24)),
'dark':lambda:(q(1.6,2.1),.44,f'c {n(-2)}+{round(n(-2)*1.06,1)}+{n(-1)} r{q(.7,1)} 1 ; l {int(q(44,54))} 1.4 .3 .8 ; n {band(120,800)} s1 .3'),
'growl':lambda:(q(1.2,1.6),.48,f'v {int(q(66,96))} {int(q(650,980))} r{q(.9,1.2)} 1 ; n {band(140,1500)} r1 .5 | am {int(q(17,29))} .5'),
'moan':lambda:(q(1.4,1.8),.4,f'v {int(q(110,165))} {int(q(600,1100))} s.6 1 ; v {int(q(170,210))} {int(q(900,1300))} s.7 .4 | wob {q(2.5,5)} {q(.05,.1)}'),
'zap':lambda:(q(.9,1.3),.52,f'v {int(q(95,135))} {int(q(2600,3600))} h .6 ; n {band(1800,9000)} x{q(.25,.45)} 1 ; s {int(q(1700,2500))} {int(q(180,340))} x.2 .4 | am {int(q(41,67))} .8 ; cr .3'),
'crowd':lambda:(q(1.4,1.8),.3,f'v {int(q(220,300))} {int(q(1000,1400))} s.6 .8 ; v {int(q(330,420))} {int(q(1300,1700))} s.7 .6 ; n {band(600,3400)} s1 .5 | wob {q(5,9)} .05'),
'cheer':lambda:(q(1.3,1.7),.3,f'v {int(q(262,320))} {int(q(900,1100))} s.6 .8 ; v {int(q(390,440))} {int(q(1200,1500))} s.7 .7 ; n {band(800,4200)} s1 .5'),
'steps':lambda:(q(.28,.36),.4,f'l {int(q(74,100))} 1.5 .05 1 ; n {band(300,2200)} x.04 .7',R.randint(4,6),q(.17,.26)),
'metal':lambda:(q(1,1.5),.44,f'b {n(1)} {q(.3,.5)} 1 ; b {round(n(1)*1.48,1)} {q(.2,.4)} .6 ; n {band(1600,8200)} x.05 .8'),
'clank':lambda:(q(.3,.42),.4,f'b {n(1)} {q(.08,.15)} 1 ; b {round(n(2)*1.33,1)} .07 .5 ; n {band(1100,5200)} x.03 .7 | step {q(.9,1.1)}',R.randint(3,4),q(.2,.3)),
'paper':lambda:(q(.35,.5),.34,f'n {band(1000,5600)} x{q(.04,.07)} 1 ; b {n(0)} .05 .4',R.randint(2,4),q(.24,.32)),
'shine':lambda:(q(1.1,1.5),.34,f'b {n(3)} {q(.3,.5)} .8 ; c {ch(2,3)} s{q(.3,.5)} .6 ; n {band(4200,11000)} s.8 .3 ; s {n(3)} {n(4)} s.5 .25 | pan'),
'choir':lambda:(q(2,2.5),.34,f'v {n(-1)} {int(q(620,820))} s1 1 ; v {n(0)} {int(q(900,1200))} s1.1 .7 ; v {n(0,2)} {int(q(700,1000))} s1.2 .6 ; l {int(q(40,50))} 1.3 .4 .5 | wob {q(4,5.5)} .03'),
'heart':lambda:(1.6,.44,f'l {int(q(50,58))} 1.6 .12 1.1 ; e {int(q(46,54))} .25 .12 .9 ; e {int(q(56,64))} {q(.95,1.05)} .12 1.1 ; e {int(q(48,55))} {q(1.2,1.3)} .12 .9'),
'rise':lambda:(q(1.4,1.9),.4,f'c {ch(0,3)} r{q(.9,1.3)} 1 ; n {band(500,5000)} r{q(1.4,2)} .4'),
'fall':lambda:(q(1.2,1.8),.38,f's {int(q(800,1100))} {int(q(180,280))} s.8 .6 ; n {band(300,2800)} s1.2 1'),
'sad':lambda:(q(1.9,2.4),.32,f'c {ch(0,4)} f{q(.6,.9)} 1 ; e {n(1)} {q(.6,.9)} .8 .3'),
'warm':lambda:(q(1.7,2.2),.31,f'c {ch(0,4)} s{q(.6,.9)} 1 ; b {n(2)} .6 .3 ; e {n(2)} .5 .6 .3'),
'magic':lambda:(q(1.4,1.9),.38,f'c {ch(1,4)} s.8 .8 ; n {band(2200,7800)} s1 .5 ; s {n(1)} {n(2)} s1 .3 | am {int(q(7,13))} .4 ; cr .1'),
'machine':lambda:(q(1.2,1.7),.42,f'v {int(q(58,88))} {int(q(700,1100))} r.8 1 ; n {band(300,3200)} s1 .5 ; b {n(0)} .1 .3 | am {int(q(19,37))} .5'),
'beep':lambda:(q(.2,.28),.28,f'c {n(2)} x{q(.08,.13)} 1 ; s {n(3)} {n(3)} x.06 .4 | step {q(1,1.06)}',R.randint(3,5),q(.14,.24)),
'wind':lambda:(q(2,2.6),.32,f'n {band(200,1500)} s.8 1 ; e {n(-1)} .2 1.4 .4 | wob {q(.5,1)} .3'),
'fire':lambda:(q(1.6,2.1),.42,f'n {band(300,4600)} s.7 1 ; l {int(q(46,58))} 1.3 .3 .7 | cr {q(.15,.3)}'),
'water':lambda:(q(.24,.34),.34,f's {int(q(240,340))} {int(q(560,780))} x.09 1 ; n {band(700,3600)} x.05 .4 | step {q(1.04,1.1)} ; pan',R.randint(5,7),q(.13,.2)),
'shock':lambda:(q(1.3,1.7),.46,f'c {n(0)}+{round(n(0)*1.414,1)}+{n(1)}+{round(n(1)*1.06,1)} x{q(.5,.7)} 1 ; b {n(2)} .5 .3'),
'laugh':lambda:(q(.28,.36),.4,f'v {int(q(200,330))} {int(q(1100,1600))} s.4 1 ; n {band(1200,4200)} h .12 | step {q(1.03,1.09)}',5,q(.15,.19)),
'glass':lambda:(q(1,1.4),.42,f'n {band(2600,9400)} x{q(.1,.2)} 1 ; b {n(4)} .3 .6 ; b {round(n(4)*1.37,1)} .2 .5 ; e {n(4)} .14 .2 .5 | cr .5'),
'wing':lambda:(q(.3,.4),.4,f'n {band(260,1900)} s1.4 1 ; l {int(q(60,80))} 1.2 .06 .5 | pan',R.randint(3,5),q(.2,.28)),
'bite':lambda:(q(.5,.7),.5,f'n {band(900,5800)} x.05 1 ; l {int(q(80,110))} 1.8 .06 1 ; b {n(0)} .05 .6',2,q(.12,.18)),
'think':lambda:(q(.3,.4),.3,f'b {n(2)} {q(.07,.12)} 1 ; s {n(2)} {n(3)} x.08 .3 | step {q(.94,1.08)}',4,q(.2,.28)),
'door':lambda:(q(1.1,1.5),.5,f'b {n(-1)} .3 1 ; l {int(q(56,70))} 1.8 .12 1 ; n {band(700,4400)} x.06 .7'),
'sword':lambda:(q(.7,1),.44,f'n {band(2000,9000)} s1.6 .8 ; b {n(3)} {q(.25,.4)} .7 ; b {round(n(3)*1.53,1)} .2 .5 | pan'),
'chirp':lambda:(q(.16,.24),.34,f's {int(q(1500,2100))} {int(q(2600,3600))} s1 1 ; n {band(3000,8000)} x.03 .2 | step {q(.94,1.1)} ; pan',R.randint(4,7),q(.11,.17)),
'end':lambda:(q(1.7,2.1),.36,f'c {ch(-1,4)} f{q(.6,.8)} .8 ; b {n(1)} .6 .5 ; e {n(2)} .3 .7 .5'),
}
L=[x.strip() for x in open('sfx.txt',encoding='utf-8') if x.strip()]; cuts,L=L[0],L[1:]; T,K=[],[]
for i,r in enumerate(L):
    a=r.split(); p=P[a[0]](); nm=f'{a[0][:5]}{i:02d}x'; m=float(a[2]) if len(a)>2 else 1
    T.append(f"{nm} {p[0]} {round(p[1]*m,3)}"+(f' {p[3]} {p[4]}' if len(p)>3 else '')+' | '+p[2]); K.append(f'{nm} {a[1]}')
open(f'fx_tab{NN}.py','w',encoding='utf-8').write(f"ROWS('''\n"+'\n'.join(T)+f"\n''','{NN}')\n")
open('mk_sfx.py','w',encoding='utf-8').write("from sfxh import *\nF('''"+'\n'.join(K)+f"''','{NN}')\ndone('{cuts}',.36)\n"); print(len(K),'sounds')
