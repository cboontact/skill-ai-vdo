import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from humans import *
S = reset((.0015, .009, .013), 1.0); rng = np.random.default_rng(4)
p = person('body', .72, .5, None, race='asian', height=.55); b, r = p['body'], p['rig']
for s_, sg in (('R', -1), ('L', 1)):
    aim(r, 'upperarm01.' + s_, (sg * .46, .02, -.88)); aim(r, 'lowerarm01.' + s_, (sg * .38, -.16, -.90)); hand(r, s_, (sg * .30, -.12, -.94), (sg * .1, -1, .1)); curl(r, s_, .12, .1)
dg = bpy.context.evaluated_depsgraph_get(); ev = b.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev, depsgraph=dg); body = link(bpy.data.objects.new('holo', me)); mw = b.matrix_world.copy(); me.transform(mw)
gi = {g.index: g.name for g in b.vertex_groups}; n = len(me.vertices); P = np.zeros(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); Nn = np.zeros(n * 3, np.float32); me.vertices.foreach_get('normal', Nn); Nn = Nn.reshape(-1, 3)
sm_ = np.zeros(n, bool); hd = np.zeros(n); 
for v in me.vertices:
    for g in v.groups:
        nm = gi.get(g.group, '')
        if nm in ('nipple', 'nippleTip', 'genitals') and g.weight > .01: sm_[v.index] = True
        if nm.startswith(('finger', 'metacarpal', 'wrist')): hd[v.index] += g.weight
# neutral mannequin surface
E = np.zeros(len(me.edges) * 2, np.int64); me.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
for _ in range(2):
    for a, c in ((0, 1), (1, 0)): sm_[E[sm_[E[:, a]], c]] = True
for _ in range(80):
    acc = np.zeros((n, 3)); cnt = np.zeros(n); np.add.at(acc, E[:, 0], P[E[:, 1]]); np.add.at(acc, E[:, 1], P[E[:, 0]]); np.add.at(cnt, E[:, 0], 1); np.add.at(cnt, E[:, 1], 1); P[sm_] = (acc / cnt[:, None])[sm_]
me.vertices.foreach_set('co', P.astype(np.float32).ravel()); me.update(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); body.modifiers.new('s', 'SUBSURF').render_levels = 1
Zn, Zs, Zp = [wpos(r, x).z for x in ('neck01', 'spine01', 'spine05')]; H = P[:, 2].max(); print('body', H, Zn, Zs, Zp)
f1 = np.array([noise.noise(Vector(q) * 21) for q in P]); f2 = np.array([noise.noise(Vector(q) * 7 + Vector((5, 5, 5))) for q in P])
sm = lambda a, b_, x: np.clip((x - a) / (b_ - a), 0, 1)
hc = np.array([0, P[P[:, 2] > Zn + .06][:, 1].mean(), Zn + .16]); dv = P - hc; rr0 = np.linalg.norm(dv, axis=1); th = np.arccos(np.clip(dv[:, 2] / rr0, -1, 1)); ph = np.arctan2(dv[:, 1], dv[:, 0]); bi, bj = (th / math.pi * 13).astype(int), ((ph + math.pi) / 6.2832 * 26).astype(int) % 26; mxr = np.zeros((14, 26)); hdm = P[:, 2] > Zn + .03
np.maximum.at(mxr, (bi[hdm], bj[hdm]), rr0[hdm]); inner = hdm * sm(.93, .84, rr0 / np.maximum(mxr[bi, bj], 1e-3)) if False else hdm * np.clip((.94 - rr0 / np.maximum(mxr[bi, bj], 1e-3)) / .06, 0, 1)
A = {'inner': inner, 'spot': 1. * (P[:, 2] < Zn - .02) * np.clip(1 - hd * 2, 0, 1), 'thick': np.clip(sm(.4, .9, hd) * sm(-.2, .5, -Nn[:, 1]) + sm(.055, .025, P[:, 2]), 0, 1), 'can': sm(Zp - .40, Zp - .15, P[:, 2]) * np.clip(1 - hd * 2, 0, 1)}
for k, v in A.items(): a = me.attributes.new(k, 'FLOAT', 'POINT'); a.data.foreach_set('value', v.astype(np.float32))
me.materials.clear(); N = NT('holo'); lw = N.n('ShaderNodeLayerWeight', Blend=.32).outputs['Facing']; rim = N.math('POWER', lw, 1.7)
wp = N.n('ShaderNodeSeparateXYZ', Vector=N.coord('Object')); sl = N.math('POWER', N.math('ADD', N.math('MULTIPLY', N.math('SINE', N.math('MULTIPLY', wp.outputs[2], 420.)), .5), .5), 3.0)
sw = N.n('ShaderNodeValue'); sw.name = 'sweep'; swp = N.math('POWER', N.math('MAXIMUM', 0., N.math('SUBTRACT', 1., N.math('MULTIPLY', N.math('ABSOLUTE', N.math('SUBTRACT', wp.outputs[2], sw.outputs[0])), 14.))), 2.)
base = N.n('ShaderNodeEmission', Color=(.01, .55, .70), Strength=N.math('ADD', .35, N.math('ADD', N.math('MULTIPLY', rim, 1.5), N.math('MULTIPLY', swp, 1.2))))
al = N.math('ADD', N.math('MULTIPLY', rim, .60), N.math('ADD', N.math('MULTIPLY', sl, .045), N.math('ADD', .018, N.math('MULTIPLY', swp, .22)))); last = N.n('ShaderNodeMixShader', i0=al, i1=N.n('ShaderNodeBsdfTransparent').outputs[0], i2=base.outputs[0]).outputs[0]
oc_ = N.coord('Object'); pat = {'spot': N.n('ShaderNodeMapRange', Value=N.noise(34, 3, oc_, .5), i1=.585, i2=.635).outputs[0], 'can': N.n('ShaderNodeMapRange', Value=N.noise(11, 4, oc_, .6), i1=.50, i2=.66).outputs[0], 'thick': 1.0}
gz = N.n('ShaderNodeNewGeometry').outputs['Backfacing']; amp = {}
for k, c in (('spot', (.95, .20, .02)), ('thick', (1., .30, .02)), ('can', (1., .012, .012))):
    at = N.n('ShaderNodeAttribute', {'attribute_name': k}).outputs[2]; v = N.n('ShaderNodeValue'); amp[k] = v.outputs[0]; v.outputs[0].default_value = 0
    fr = N.math('MULTIPLY', N.math('MULTIPLY', N.math('MULTIPLY', at, pat[k]), v.outputs[0]), N.math('SUBTRACT', 1., N.math('MULTIPLY', gz, .75))); last = N.n('ShaderNodeMixShader', i0=fr, i1=last, i2=N.n('ShaderNodeEmission', Color=c, Strength=1.7).outputs[0]).outputs[0]
last = N.n('ShaderNodeMixShader', i0=N.n('ShaderNodeAttribute', {'attribute_name': 'inner'}).outputs[2], i1=last, i2=N.n('ShaderNodeBsdfTransparent').outputs[0]).outputs[0]; N.surf(last); me.materials.append(N.m)
for o in p['objs']: o.hide_render = True
# ---- organs
def organ(name, col, k=0.):
    N = NT(name); f = N.n('ShaderNodeLayerWeight', Blend=.45).outputs['Facing']; nz = N.noise(60, 4, N.coord()); st = N.n('ShaderNodeEmission', Color=col, Strength=N.math('ADD', .25, N.math('MULTIPLY', N.math('ADD', f, N.math('MULTIPLY', nz, .5)), 1.1))); st.name = 'E'
    mul = st.inputs[1].links[0].from_node; m = N.n('ShaderNodeMixShader', i0=N.math('ADD', .16, N.math('MULTIPLY', f, .55)), i1=N.n('ShaderNodeBsdfTransparent').outputs[0], i2=st.outputs[0]); m.name = 'A'; N.surf(m.outputs[0]); return N.m, st, m.inputs[0].links[0].from_node, st.inputs[1].links[0].from_node
Lm, Le, La, Ls = organ('lung', (.02, .5, .6)); Bm, Be, Ba, Bs = organ('blad', (.02, .5, .6)); zl = (Zs + Zn) / 2 - .045
lungs = []
for sg in (-1, 1):
    o = sphere('lung', 1, mat=Lm, sub=5); v = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); z = v[:, 2]; w = np.where(z > 0, 1 - .42 * z ** 2, 1 + .05 * z)
    q = np.stack([v[:, 0] * .060 * w, v[:, 1] * .072 * w, z * .125], 1); med_ = v[:, 0] * sg < 0; q[:, 0] = np.where(med_, q[:, 0] * .55, q[:, 0]); q[:, 2] += np.where(z < -.35, (-.35 - z) * .10, 0) * (1 - (v[:, 0] ** 2 + v[:, 1] ** 2)).clip(0, 1)
    fis = np.exp(-((z * .9 + v[:, 1] * .55 - .05) / .05) ** 2); q *= (1 - .07 * fis)[:, None]; 
    if sg > 0: q[:, 0] -= sg * .022 * np.exp(-((z + .45) / .25) ** 2) * med_ * -1
    o.data.vertices.foreach_set('co', q.astype(np.float32).ravel()); o.data.update(); o.location = (sg * .072, .005, zl); o.rotation_euler = (0, sg * -.10, 0); lungs.append(o)
tm = organ('tra', (.02, .5, .6))[0]; tube('trachea', [(0, -.01, Zn + .05), (0, -.005, zl + .10), (0, 0, zl + .045)], .010, tm)
for sg in (-1, 1): tube('br', [(0, 0, zl + .05), (sg * .025, 0, zl + .03), (sg * .06, 0, zl - .01)], .0065, tm); [tube('br2', [(sg * .055, 0, zl - .005), (sg * (.07 + .015 * k), .01 * k, zl - .03 - .02 * k), (sg * (.075 + .02 * k), .01, zl - .05 - .015 * k)], .003, tm) for k in range(3)]
zb = Zp - .035; bl = sphere('bladder', .043, (0, -.045, zb), Bm, 5); bl.scale = (1.15, .95, 1.0); tube('neck', [(0, -.045, zb - .035), (0, -.043, zb - .062)], .009, Bm)
for sg in (-1, 1): tube('ur', [(sg * .035, -.03, zb + .02), (sg * .05, .0, zb + .09), (sg * .045, .02, zb + .19)], .0035, tm)
spm = organ('spine', (.01, .25, .32))[0]
for k in range(17): z = Zp + .02 + (Zn - Zp + .02) * k / 16; sphere('v', .017, (0, .045 + .012 * math.sin(k * .5), z), spm, 3).scale = (1.2, .8, .7)
rl = light('POINT', (0, -.12, zl), energy=0, color=(1, .05, .03), size=.08); 
# reticles that snap onto each organ
def ret(rad): m = emit('ret', (1., .10, .03), 1.8, .9); h = link(bpy.data.objects.new('ret', None)); [setattr(tube('a', [(rad * math.cos(a), 0, rad * math.sin(a)) for a in np.linspace(q, q + 1.15, 16)], .0022, m), 'parent', h) for q in (0.2, 1.77, 3.34, 4.91)]; return h, m
R1, rm1 = ret(.175); R1.location = (0, -.16, zl); R2, rm2 = ret(.082); R2.location = (0, -.16, zb)
# ---- stage
fl = pbr('floor', (.012, .03, .036), .22, coat=.5); box('floor', (14, 14, .1), (0, 0, -.051), fl); tm2 = emit('ring', TEAL, 1.6); tor = emit('ringo', ORANGE, 1.5)
rs_ = [tube('rg', [(q * math.cos(a), q * math.sin(a), .006) for a in np.linspace(0, 6.283, 120, endpoint=False)], w, m, True) for q, w, m in ((.42, .004, tm2), (.50, .0015, tm2), (.66, .003, tor), (.92, .002, tm2))]
tk = link(bpy.data.objects.new('tk', None))
for k in range(72): a = 6.283 * k / 72; o = box('t', (.028 if k % 6 else .06, .003, .002), (.57 * math.cos(a), .57 * math.sin(a), .005), tm2, 0, (0, 0, a)); o.parent = tk
bc = NT('beam'); s_ = bc.n('ShaderNodeSeparateXYZ', Vector=bc.coord('Generated')); bc.surf(bc.n('ShaderNodeMixShader', i0=bc.math('MULTIPLY', bc.math('POWER', bc.math('SUBTRACT', 1., s_.outputs[2]), 2.2), .10), i1=bc.n('ShaderNodeBsdfTransparent').outputs[0], i2=bc.n('ShaderNodeEmission', Color=(.02, .7, .85), Strength=1.).outputs[0]).outputs[0]); lathe('beam', [(.42, .01), (.50, 1.9)], bc.m, 64)
grid = emit('grid', (.01, .30, .36), .5)
for k in range(-9, 10): box('g', (.004, 9, .004), (k * .4, 3.8, 1.5), grid, 0, (math.pi / 2, 0, 0)); box('g', (9, .004, .004), (0, 3.8, k * .4 + 1.5), grid)
for k in range(26): sphere('bk', .03 + .05 * rng.random(), (rng.uniform(-3.4, 3.4), rng.uniform(2.6, 3.6), rng.uniform(.1, 4)), emit('b', TEAL if rng.random() < .65 else ORANGE, rng.uniform(.3, .9)), 2)
nd = 420; D = dots('dust', nd, .0042, (.05, .8, 1), 2.0); dq = rng.random((nd, 5)); DO = dots('dusto', 90, .0048, ORANGE, 2.0); do_ = rng.random((90, 5))
light('AREA', (-2.5, 1, 2.8), (0, 0, .6), 50, (.1, .8, 1), 1.5); light('AREA', (2.5, 1, 2), (0, 0, .6), 40, ORANGE, 1.2)
for o in S.objects:
    if o.type == 'LIGHT': o.visible_glossy = False
cm = cam(50, 2.6, -.075)
def beat(t):   # lub-dub envelope, 1.0 s period, shared with the audio
    u = t % 1.0; return math.exp(-((u - .06) / .055) ** 2) + .6 * math.exp(-((u - .30) / .06) ** 2)
RED, CY = (1., .015, .012), (.02, .5, .6)
def update(t):
    bt = beat(t); on = ss(28.7, 29.6, t); amp['spot'].default_value = ss(31.9, 32.8, t) * lerp(1, .35, ss(36, 36.8, t)) * (.85 + .15 * bt); amp['thick'].default_value = ss(33.4, 34.0, t) * lerp(1, .15, ss(35.8, 36.6, t)) * (.8 + .2 * bt)
    k1, k2, k3 = ss(36.9, 37.5, t), ss(37.95, 38.35, t), ss(38.75, 39.2, t); amp['can'].default_value = k1 * lerp(.85, .45, k2) * (.75 + .25 * bt)
    for k, e, a, s in ((k2, Le, La, Ls), (k3, Be, Ba, Bs)): e.inputs[0].default_value = (*lerp(CY, RED, k), 1); a.inputs[0].default_value = lerp(.16, .62, k) + .1 * k * bt; s.inputs[0].default_value = lerp(.25, 1.0 + .7 * bt, k)
    for o in lungs: f = 1 + .025 * math.sin(t * 2.2); o.scale = (f, f, f)
    f = 1 + .05 * k3 * bt; bl.scale = (1.15 * f, .95 * f, f); rl.data.energy = 1.2 * k2 * (.6 + .5 * bt)
    for h, m, k, t0 in ((R1, rm1, k2, 37.95), (R2, rm2, k3, 38.75)): h.scale = (max(1e-3, k * (1.5 - .5 * ss(t0, t0 + .5, t))),) * 3; h.rotation_euler = (0, t * .8, 0); set_emit(m, 1.8 * k, alpha=.9 * k)
    sw.outputs[0].default_value = ((t - 29) * .75) % 2.6 - .2; tk.rotation_euler = (0, 0, t * .35)
    for P_, q in ((D, dq), (DO, do_)): u = (q[:, 0] + t * (.03 + .05 * q[:, 1])) % 1; a = q[:, 2] * 6.283 + t * .15; rr = .35 + 1.15 * q[:, 3]; P_.set(np.stack([np.cos(a) * rr, np.sin(a) * rr, 2.3 * u], 1))
    an = spline(t, [(28.8, -.55), (33, .12), (36.5, .42), (39, .10), (41.2, -.22)]); d = keys(t, [(28.8, 5.0), (30.6, 4.15), (33.2, 4.0), (35.8, 3.9), (37.6, 2.35), (41.1, 2.05)]); z = keys(t, [(29, .86), (35.6, .84), (37.6, 1.08), (41, 1.04)]); hz = keys(t, [(28.8, 1.7), (31, 1.05), (34, .75), (37.5, 1.2), (41, 1.1)])
    look(cm, (math.sin(an) * d, -math.cos(an) * d, hz), (0, 0, z), focus=d - .1)
run(4, 29, 41, update, samples=10, bounces=6, transp=28)
