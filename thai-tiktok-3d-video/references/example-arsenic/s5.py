import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
S = reset((.62, .74, .78), .55); rng = np.random.default_rng(5)
white = pbr('white', (.80, .83, .84), .22, coat=.3); grey = pbr('grey', (.32, .36, .38), .35); dark = pbr('dark', (.03, .04, .045), .25, coat=.5); steel = pbr('steel', (.72, .74, .76), .16, 1.); teal = pbr('tealp', (.01, .22, .26), .3, coat=.4); orange = pbr('orangep', (.75, .16, .02), .35, coat=.3)
G = glass('G', (1, 1, 1), 0, 1.45, .96); Wm = glass('Wm', (.86, .97, 1), 0, 1.33, .96); WB = glass('WB', (.55, .90, 1.), 0, 1.33, .9)
STA = [0., 7., 15.]   # stations along x
top = NT('bench'); tb = top.n('ShaderNodeBsdfPrincipled', Base_Color=(.70, .74, .75), Roughness=.13, Coat_Weight=.4); top.surf(tb.outputs[0])
box('bench', (40, 5, .3), (7, 1, -.15), top.m, .03); box('wall', (60, .2, 16), (7, 9, 5), pbr('wall', (.46, .58, .60), .7))
# back shelves with out-of-focus glassware & light panels
for z in (1.9, 3.7, 5.5): box('shelf', (44, 1.1, .09), (7, 6.8, z), white, .02)
liq = [glass('l%d' % i, c, 0, 1.33, .9) for i, c in enumerate([(.35, .85, .9), (1, .62, .25), (.7, .95, 1), (.25, .6, .75)])]
fl = [pbr('fl%d' % i, c, .12, coat=.6) for i, c in enumerate([(.02, .42, .48), (.85, .30, .05), (.75, .85, .88), (.03, .20, .28)])]
for z in (1.95, 3.75, 5.55):
    x = -12.
    while x < 27:
        r = rng.uniform(.13, .3); h = rng.uniform(.5, 1.25); y = 6.6 + rng.uniform(-.2, .2); x += r + rng.uniform(.12, .7)
        lathe('bt', [(0, 0), (r, 0), (r, h * .7), (r * .4, h * .86), (r * .4, h), (0, h)], fl[rng.integers(4)] if rng.random() < .8 else white, 24, (x, y, z)); x += r
pan = emit('pan', (.80, .97, 1), 2.6)
for x in np.arange(-10, 28, 5.): box('pn', (3.2, .1, .5), (x, 8.8, 8.2), pan)
bok = [sphere('bk', .07, (rng.uniform(-8, 24), rng.uniform(5.6, 6.1), rng.uniform(.5, 6)), emit('bk', TEAL if rng.random() < .6 else ORANGE, 2), 2) for _ in range(40)]
# ---- A: hotplate + boiling beaker, arsenic stays behind
box('hp', (1.9, 1.7, .5), (0, 0, .28), white, .08); box('hpt', (1.55, 1.4, .07), (0, 0, .565), dark, .03); cyl('kn', .15, .1, (-.5, -.88, .26), grey, (math.pi / 2, 0, 0)); cyl('kn', .15, .1, (.5, -.88, .26), grey, (math.pi / 2, 0, 0)); sphere('led', .04, (0, -.87, .3), emit('led', ORANGE, 4), 3)
coil = tube('coil', [((.1 + .045 * a) * math.cos(a), (.1 + .045 * a) * math.sin(a), .606) for a in np.linspace(0, 11, 80)], .02, emit('coil', (1, .12, .01), 2.6))
BR, BH = .68, 1.55; bz = .615; lathe('beaker', cup_profile(BR, BR, BH, .04, .06), G, 96, (0, 0, bz)); 
for k in range(5): tube('tick', [(BR * 1.004 * math.cos(a), BR * 1.004 * math.sin(a), bz + .3 + .2 * k) for a in np.linspace(-1.25, -1.25 + (.35 if k % 2 else .5), 8)], .006, white)
WT = 1.12; rr = np.linspace(BR - .028, 0, 26); prof = [(0, .055), (BR - .10, .055), (BR - .028, .12)] + [(BR - .028, z) for z in np.linspace(.2, WT, 8)]; nb = len(prof); prof += [(r, WT) for r in rr[1:]]
bw = lathe('bw', prof, Wm, 96, (0, 0, bz)); v0 = np.zeros(len(bw.data.vertices) * 3, np.float32); bw.data.vertices.foreach_get('co', v0); v0 = v0.reshape(-1, 3); topv = np.arange(len(v0)) >= nb * 96; rad = np.hypot(v0[:, 0], v0[:, 1])
bub = NT('bubm'); lw = bub.n('ShaderNodeLayerWeight', Blend=.35); bub.surf(bub.n('ShaderNodeMixShader', i0=lw.outputs['Facing'], i1=bub.n('ShaderNodeBsdfTransparent').outputs[0], i2=bub.n('ShaderNodeEmission', Color=(.85, .97, 1), Strength=1.0).outputs[0]).outputs[0])
BB = [(Points('b%d' % i, n, sphere('bp', r, mat=bub.m, sub=3)), rng.random((n, 4))) for i, (r, n) in enumerate(((.02, 150), (.037, 80), (.06, 26)))]
glo = emit('tox', ORANGE, 2.2); TX = Points('tox', 110, sphere('tp', .024, mat=glo, sub=2)); tx = rng.random((110, 5))
stm = NT('steam'); sc = stm.coord('Generated'); mp = stm.n('ShaderNodeMapping', Vector=sc, Scale=(2.2, 1, 1.3)); sn = stm.noise(1.8, 5, mp.outputs[0]); sp = stm.n('ShaderNodeSeparateXYZ', Vector=sc)
ex = stm.math('SUBTRACT', 1., stm.math('ABSOLUTE', stm.math('SUBTRACT', stm.math('MULTIPLY', sp.outputs[0], 2.), 1.))); vz = stm.math('MULTIPLY', stm.math('POWER', stm.math('SUBTRACT', 1., sp.outputs[2]), .9), stm.math('MINIMUM', 1., stm.math('MULTIPLY', sp.outputs[2], 6.)))
al = stm.math('MULTIPLY', stm.math('MULTIPLY', stm.math('POWER', ex, 1.6), vz), stm.math('MULTIPLY', stm.math('MAXIMUM', 0., stm.math('SUBTRACT', sn, .42)), 2.2))
stm.surf(stm.n('ShaderNodeMixShader', i0=al, i1=stm.n('ShaderNodeBsdfTransparent').outputs[0], i2=stm.n('ShaderNodeEmission', Color=(.9, .97, 1), Strength=.95).outputs[0]).outputs[0])
for y in (-.2, .25): mesh('st', [(-.75, y, 1.72), (.75, y, 1.72), (1.0, y, 4.6), (-1.0, y, 4.6)], [(0, 1, 2, 3)], stm.m)
flask = lathe('flask', [(0, 0), (.5, 0), (.54, .05), (.17, .95), (.16, 1.3), (.20, 1.33)], G, 64, (-1.75, .9, 0)); lathe('fw', [(0, .02), (.48, .03), (.505, .06), (.34, .5), (0, .5)], liq[0], 64, (-1.75, .9, 0)); lathe('fw2', [(0, .0), (.42, .0), (.42, 1.0), (.18, 1.2), (.18, 1.5), (0, 1.5)], fl[1], 48, (1.9, 1.2, 0))
# ---- B: rack of sample vials, pipette, analyser
B = STA[1]; box('rk1', (2.9, .75, .08), (B, 0, .62), white, .02); box('rk0', (2.9, .75, .08), (B, 0, .06), white, .02); [box('rks', (.08, .75, .7), (B + s_ * 1.41, 0, .35), white, .02) for s_ in (-1, 1)]
VG = glass('VG', (.93, .99, 1), 0, 1.12, .96); vx = [B - 1.05 + .42 * i for i in range(6)]
for i, x in enumerate(vx):
    for y in (-.17,):
        lathe('vial', [(0, .1), (.05, .11), (.11, .15), (.135, .22), (.135, 1.35), (.15, 1.37), (.15, 1.4), (.115, 1.4), (.115, .24), (.09, .17), (0, .14)], VG, 40, (x, y, 0))
        h = rng.uniform(.75, 1.0); lathe('vw', [(0, .135), (.092, .165), (.119, .24), (.119, h), (0, h)], Wm if i != 3 else liq[1], 40, (x, y, 0))
pip = link(bpy.data.objects.new('pip', None))
for o in (lathe('ptip', [(0, 0), (.018, 0), (.026, .05), (.075, .62), (.075, .7), (0, .7)], glass('tipm', (.80, .95, 1), .05, 1.4), 32), lathe('pb', [(0, .66), (.09, .66), (.10, .95), (.17, 1.1), (.18, 2.3), (.13, 2.5), (.13, 2.6), (0, 2.6)], white, 48), cyl('pbtn', .085, .22, (0, 0, 2.7), teal), box('ptr', (.12, .3, .08), (0, .17, 2.35), teal, .02), box('pscr', (.17, .03, .5), (0, -.175, 1.75), dark, .02)): o.parent = pip
dr = sphere('dr', .045, mat=Wm, sub=3)
box('an', (2.7, 1.7, 2.3), (B + 2.9, 1.7, 1.15), white, .12); box('scr', (1.35, .05, .85), (B + 2.75, .83, 1.55), dark, .03); GRN = emit('wave', (.02, .9, .75), 1.8)
wave = tube('wave', [(B + 2.18 + 1.12 * k / 60, .795, 1.35 + .02 * math.sin(k) + .55 * math.exp(-((k - 38) / 2.5) ** 2) + .22 * math.exp(-((k - 17) / 2.2) ** 2)) for k in range(61)], .009, GRN); box('ansl', (1.4, .06, .12), (B + 2.75, .84, .7), teal, .02); sphere('ld', .045, (B + 3.75, .84, 1.9), GRN, 3)
box('mb', (1.0, 1.3, .16), (B - 2.7, 1.2, .1), grey, .05); tube('marm', [(B - 2.7, 1.65, .1), (B - 2.7, 1.9, 1.3), (B - 2.7, 1.5, 2.2), (B - 2.7, 1.1, 2.3)], .14, white); cyl('mtb', .14, 1.2, (B - 2.7, .85, 2.0), white, (.35, 0, 0)); cyl('mey', .10, .4, (B - 2.7, .55, 2.75), dark, (.35, 0, 0)); cyl('mob', .07, .35, (B - 2.7, 1.05, 1.25), steel, (.35, 0, 0)); box('mst', (.8, .7, .06), (B - 2.7, 1.1, .85), dark, .02)
# ---- C: RO system: 3 clear housings + membrane, tap, glass
Cx = STA[2]; box('pnl', (3.5, .18, 1.0), (Cx - .55, .75, 3.0), white, .06)
hous = glass('hous', (.62, .92, 1.), 0, 1.2, .9); med = [pbr('sed', (.86, .87, .85), .8, 0, (30, .4, .01)), pbr('carb', (.018, .018, .02), .85, 0, (40, 1, .02)), pbr('carb2', (.05, .10, .12), .7, 0, (30, .8, .02))]
hx = [Cx - 1.75, Cx - .85, Cx + .05]
for i, x in enumerate(hx):
    cyl('cap', .37, .32, (x, .28, 2.72), teal, bevel=.04); lathe('hs', cup_profile(.31, .33, 1.65, .035, .06), hous, 64, (x, .28, .93)); cyl('ct', .20, 1.42, (x, .28, 1.75), med[i])
    for z in np.arange(1.15, 2.4, .16): tube('rb', [(x + .203 * math.cos(a), .28 + .203 * math.sin(a), z) for a in np.linspace(0, 6.283, 40, endpoint=False)], .010, med[i], True)
cyl('mem', .27, 2.7, (Cx - .85, .42, 3.72), white, (0, math.pi / 2, 0), bevel=.06); cyl('me2', .29, .28, (Cx - 2.1, .42, 3.72), teal, (0, math.pi / 2, 0), bevel=.04); cyl('me3', .29, .28, (Cx + .4, .42, 3.72), teal, (0, math.pi / 2, 0), bevel=.04)
ro = text('RO', 'RO', .36, pbr('rot', (.01, .22, .27), .35)); ro.location = (Cx - .85, .145, 3.72); ro.rotation_euler = (math.pi / 2, 0, 0)
pipm = glass('hose', (.55, .92, 1), 0, 1.3, .9)
paths = [[(Cx - 3.4, .3, 1.2), (Cx - 3., .3, 2.7), (Cx - 2.5, .28, 2.74), (hx[0] - .37, .28, 2.74)], [(hx[0] + .37, .28, 2.74), (hx[1] - .37, .28, 2.74)], [(hx[1] + .37, .28, 2.74), (hx[2] - .37, .28, 2.74)], [(hx[2] + .37, .28, 2.74), (Cx + .8, .28, 2.8), (Cx + 1.05, .35, 3.4), (Cx + .85, .42, 3.72), (Cx + .52, .42, 3.72)]]
for p in paths: tube('hose', p, .055, hous); tube('hw', p, .035, emit('hwm', (.05, .6, .8), .7))
TXx = Cx + 1.45; cyl('tb', .14, .08, (TXx, .5, .04), steel); tube('tap', [(TXx, .5, 0), (TXx, .5, 1.5), (TXx, .5, 2.55), (TXx, .28, 2.85), (TXx, -.12, 2.85), (TXx, -.30, 2.62), (TXx, -.30, 2.36)], .062, steel); cyl('tl', .035, .42, (TXx + .22, .5, 1.5), steel, (0, math.pi / 2, 0))
gl = lathe('gl', cup_profile(.36, .45, 1.25, .028, .08), G, 96, (TXx, -.30, .02))
glw = lathe('glw', [(0, .075), (.30, .075), (.336, .11)] + [(.336 + .08 * k / 10, .11 + .11 * k) for k in range(1, 11)] + [(r, 1.21) for r in np.linspace(.41, 0, 20)[1:]], Wm, 96, (TXx, -.30, .02)); g0 = np.zeros(len(glw.data.vertices) * 3, np.float32); glw.data.vertices.foreach_get('co', g0); g0 = g0.reshape(-1, 3); gR = np.hypot(g0[:, 0], g0[:, 1])
sN = 60; stv = lathe('strm', [(.05, 0)] * sN, Wm, 24, (TXx, -.30, 0)); sv0 = np.zeros((sN, 24, 2)); 
spark = dots('sp', 90, .012, (.35, .95, 1), 2.4); sk = rng.random((90, 4)); GB = Points('gb', 60, sphere('gbp', .018, mat=bub.m, sub=2)); gb = rng.random((60, 4))
fx = [Points('fx%d' % i, 46, sphere('fxp', .022, mat=glo if i < 1 else (glo if i == 1 else None) or emit('cln', (.1, .9, 1), 2), sub=2)) for i in range(3)]; fq = rng.random((3, 46, 4))
for z in (0,): lathe('plant', [(0, 0), (.26, 0), (.32, .5), (.29, .5), (0, .46)], white, 40, (Cx - 3.1, 1.9, 0))
lm = pbr('lf', (.05, .24, .04), .4); 
for i in range(26):
    a = rng.random() * 6.28; l = rng.uniform(.5, 1.0); V = []; 
    for k in range(7): u = k / 6; w = .075 * math.sin(math.pi * min(1, u * .95 + .05)); c = np.array([math.cos(a) * l * u * .8, math.sin(a) * l * u * .8, .45 + l * (1.3 * u - .8 * u * u)]); s_ = np.array([-math.sin(a), math.cos(a), 0]); V += [c - s_ * w, c + s_ * w]
    o = mesh('leaf', V, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(6)], lm); o.location = (Cx - 3.1, 1.9, 0)
key = light('AREA', (-3, -4, 6), (0, 0, 1), 520, (1, .95, .88), 4); fil = light('AREA', (4, -4, 4), (0, 0, 1), 260, (.75, .95, 1), 4); bkL = light('AREA', (1, 4.5, 5.5), (0, 0, 1), 420, (.6, .92, 1), 5, 2)
heat = light('POINT', (0, 0, .75), energy=7, color=ORANGE, size=.4)
cm = cam(46, 1.5, -.09)
K = [(40.9, (-.9, -6.6, 2.5, .0, 1.5)), (42.6, (-.35, -5.6, 1.95, .0, 1.45)), (44.2, (.25, -5.0, 1.75, .05, 1.45)), (45.0, (3.6, -6.4, 2.1, 3.7, 1.4)), (45.8, (B - .5, -5.9, 2.0, B - .05, 1.38)), (47.9, (B + .35, -4.9, 1.75, B + .12, 1.30)), (48.75, (11.6, -8.6, 2.4, 11.9, 2.1)), (49.6, (Cx - .5, -9.6, 2.5, Cx - .25, 2.2)), (51.2, (Cx - .1, -7.4, 2.35, Cx - .05, 2.1)), (53.1, (Cx + 1.0, -5.2, 1.75, Cx + 1.15, 1.45))]
def update(t):
    c_ = spline(t, K); look(cm, c_[:3], (c_[3], 0, c_[4]), focus=-c_[1] - .15); cx = c_[3]
    for L, d in ((key, -3), (fil, 4), (bkL, 1)): L.location.x = cx + d
    h = np.where(topv, (.030 * np.sin(17 * v0[:, 0] + 14 * t) * np.cos(15 * v0[:, 1] - 12 * t) + .022 * np.sin(29 * v0[:, 1] + 21 * t + 9 * v0[:, 0])) * np.clip((BR - .03 - rad) / .05, 0, 1), 0); v = v0.copy(); v[:, 2] += h; bw.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); bw.data.update()
    for P, q in BB:
        u = (q[:, 0] + t * (.8 + .6 * q[:, 1])) % 1; a = q[:, 2] * 6.283; r = np.sqrt(q[:, 3]) * .52 * (.75 + .3 * u); P.set(np.stack([np.cos(a) * r + .025 * np.sin(t * 9 + q[:, 1] * 30), np.sin(a) * r, bz + .09 + (WT - .1) * u], 1))
    a = tx[:, 0] * 6.283 + t * .9; r = np.sqrt(tx[:, 1]) * .55; TX.set(np.stack([np.cos(a) * r, np.sin(a) * r, bz + .15 + (WT - .25) * (.5 + .5 * np.sin(t * (1.0 + tx[:, 2]) + tx[:, 3] * 6.283))], 1))
    mp.inputs['Location'].default_value = (0, 0, -.75 * (t - 40)); heat.data.energy = 7 + 1.5 * math.sin(t * 9)
    x = vx[3]; dn = ss(45.4, 46.2, t) - ss(47.7, 48.3, t); pip.location = (x, -.17, 2.75 - 1.15 * dn); tt = (t - 46.35) % .62; zd = pip.location.z - .02 - 4.9 * tt * tt; dr.location = (x, -.17, zd) if 46.35 < t < 47.6 and zd > .95 else (0, 0, -50)
    wave.data.bevel_factor_end = ss(45.4, 47.4, t)
    lvl = lerp(.12, .92, clamp((t - 49.0) / 4.1)); g = g0.copy(); z = g[:, 2]; g[:, 2] = np.where(z > .11, .11 + (z - .11) * lvl, z); wall = lambda zz: .336 + .08 * np.clip((zz - .11) / 1.1, 0, 1); f = wall(g[:, 2]) / wall(z); g[:, :2] *= f[:, None]
    tp = z > 1.2; d = gR * f; g[:, 2] += np.where(tp, .016 * np.cos(26 * d - 16 * t) * np.exp(-2.5 * d) * np.clip((.40 - d) / .05, 0, 1), 0); glw.data.vertices.foreach_set('co', g.astype(np.float32).ravel()); glw.data.update(); surf = .02 + .11 + 1.1 * lvl
    zz = np.linspace(2.36, surf, sN); rs_ = .050 * (1 - .32 * ss(0, 1, 0)) * np.sqrt(1 / (1 + 1.6 * (2.36 - zz))) * (1 + .07 * np.sin(zz * 22 + t * 34)); rs_[0] = rs_[-1] = 1e-4; an = np.arange(24) / 24 * 6.283
    V = np.stack([rs_[:, None] * np.cos(an) * (1 + .1 * np.sin(2 * an + zz[:, None] * 9 + t * 11)), rs_[:, None] * np.sin(an), np.repeat(zz[:, None], 24, 1)], -1).reshape(-1, 3); stv.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); stv.data.update()
    u = (gb[:, 0] + t * 1.2) % 1; a = gb[:, 1] * 6.283; r = .05 + .22 * u * gb[:, 2]; GB.set(np.stack([TXx + np.cos(a) * r, -.30 + np.sin(a) * r, surf - .06 - .45 * np.sin(u * 3.14) * lvl * gb[:, 3]], 1))
    a = sk[:, 0] * 6.283 + t * .4; r = .5 + 1.2 * sk[:, 1]; spark.set(np.stack([TXx + np.cos(a) * r, -.3 + np.sin(a) * r * .6, .2 + 3 * ((sk[:, 2] + t * .06) % 1)], 1))
    for i, P in enumerate(fx):
        q = fq[i]; u = (q[:, 0] + t * (.35 + .3 * q[:, 1])) % 1; a = q[:, 2] * 6.283; keep = q[:, 3] < (1, .4, 1)[i]; P.set(np.where(keep[:, None], np.stack([hx[i] + np.cos(a) * .255, .28 + np.sin(a) * .255, 1.05 + 1.45 * u], 1), -99.))
run(5, 41, 53, update, samples=8, bounces=12)
