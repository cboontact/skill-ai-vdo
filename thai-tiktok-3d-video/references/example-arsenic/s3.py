import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import bmesh
S = reset((0, 0, 0)); rng = np.random.default_rng(3); random.seed(3)
wt = S.world.node_tree; bg = [n for n in wt.nodes if n.type == 'BACKGROUND'][0]
tc = wt.nodes.new('ShaderNodeTexCoord'); sx = wt.nodes.new('ShaderNodeSeparateXYZ'); rp = wt.nodes.new('ShaderNodeValToRGB')
wt.links.new(tc.outputs['Generated'], sx.inputs[0]); wt.links.new(sx.outputs[2], rp.inputs[0]); wt.links.new(rp.outputs[0], bg.inputs[0])
rp.color_ramp.interpolation = 'EASE'; e = rp.color_ramp.elements; e[0].position = 0; e[0].color = (1., .42, .14, 1); e[1].position = .6; e[1].color = (.02, .13, .20, 1)
for p, c in ((.09, (.85, .40, .19, 1)), (.24, (.16, .34, .38, 1))): x = e.new(p); x.color = c
bg.inputs[1].default_value = .8
XW, ZB, WX, WR = 4.6, -10.0, -1.35, .42; AQ0, AQ1 = -6.35, -8.0
MX, MZ, MR = 1.55, -4.0, .80   # mine tunnel
# ---- cut face with real relief
nx, nz = 300, 330; X, Z = np.meshgrid(np.linspace(-XW, XW, nx), np.linspace(ZB, 0, nz)); X = X.ravel(); Z = Z.ravel()
def n2(sc, o=4, s=0., ax=1.): return np.array([noise.fractal(Vector((x * sc * ax + s, z * sc, s)), 1., 2., o) for x, z in zip(X, Z)])
big = n2(.5, 3, 4); fine = n2(3.2, 4, 9); mid = n2(1.3, 4, 17); Zw = Z + .28 * big
vd = [noise.voronoi(Vector((x * 1.15, z * 1.6, 3.3 + .25 * m)))[0] for x, z, m in zip(X, Z, mid)]; v1 = np.array([d[0] for d in vd]); v2 = np.array([d[1] for d in vd]); edge = np.clip((v2 - v1) / .13, 0, 1)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
rockm = sm(-2.75, -2.95, Zw) * (1 - sm(AQ0 + .1, AQ0 - .1, Zw)) + sm(AQ1 + .1, AQ1 - .1, Zw); aq = sm(AQ0 + .1, AQ0 - .1, Zw) * (1 - sm(AQ1 + .1, AQ1 - .1, Zw))
topm = sm(-.55, -.42, Zw); clay = sm(-1.6, -1.5, Zw)
c = lambda *a: np.array(a)[None]
col = c(.20, .135, .075) * np.ones((len(X), 1)); col = col * (1 - clay[:, None]) + c(.30, .125, .05) * clay[:, None]; col = col * (1 - topm[:, None]) + c(.055, .030, .016) * topm[:, None]
band = .75 + .5 * sm(-.5, .5, n2(1.1, 3, 31, .16)); rc = c(.20, .205, .205) * band[:, None] * (.35 + .65 * edge[:, None])
col = col * (1 - rockm[:, None]) + rc * rockm[:, None]; col = col * (1 - aq[:, None]) + c(.025, .10, .12) * aq[:, None]; col *= (.7 + .6 * np.clip(fine * .5 + .5, 0, 1))[:, None]
vein = np.exp(-((n2(.62, 3, 55)) / .030) ** 2) * rockm * sm(-.35, .25, n2(.8, 2, 71))
Y = -.10 * fine - .10 * mid * (1 - rockm) - rockm * .30 * edge * (.6 + .5 * mid) + .35 * aq
hole = (np.abs(X - WX) < WR) & (Z > AQ0 - .55); mh = ((X - MX) ** 2 + ((Z - MZ) * (1.0)) ** 2 < MR ** 2) & (Z > MZ - .62)
idx = np.arange(nx * nz).reshape(nz, nx); q = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); q = q[~(hole | mh)[q].any(1)]
F = NT('face'); at = F.n('ShaderNodeAttribute', {'attribute_name': 'col'}); av = F.n('ShaderNodeAttribute', {'attribute_name': 'vein'}); oc = F.coord(); fn = F.noise(9, 8, oc, .65)
cm_ = F.n('ShaderNodeMix', {'data_type': 'RGBA', 'blend_type': 'MULTIPLY'}); F.set(cm_, 'i0', 1.0); F.t.links.new(at.outputs[0], cm_.inputs[6]); F.t.links.new(F.ramp(fn, [(.25, (.35, .35, .35)), (.7, (1.5, 1.5, 1.5))]), cm_.inputs[7])
fb = F.n('ShaderNodeBsdfPrincipled', Base_Color=cm_.outputs[2], Roughness=.78, Normal=F.bump(fn, .7, .06), Emission_Color=ORANGE, Emission_Strength=F.math('MULTIPLY', av.outputs[2], 1.2)); F.surf(fb.outputs[0]); veinmul = [n for n in F.t.nodes if n.type == 'MATH'][0]
face = mesh('face', np.stack([X, Y, Z], 1), q, F.m)
a = face.data.attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([col, np.ones((len(X), 1))], 1).astype(np.float32).ravel())
a = face.data.attributes.new('vein', 'FLOAT', 'POINT'); a.data.foreach_set('value', vein.astype(np.float32))
# stones protruding from soil + pebbles in aquifer
pm = [pbr('st%d' % i, c_, .75, 0, (7, .5, .04), vary=5) for i, c_ in enumerate([(.33, .29, .25), (.22, .20, .19), (.36, .24, .16)])]
def stone(r, loc, m):
    o = sphere('st', r, loc, m, 3); o.scale = (1.2, .8, .75 + .3 * rng.random()); o.rotation_euler = rng.random(3) * 6; return o
for _ in range(120):
    x, z = rng.uniform(-3.6, 3.6), rng.uniform(-2.7, -.5)
    if abs(x - WX) > WR + .2: stone(.04 + .13 * rng.random() ** 2, (x, -.02, z), pm[rng.integers(3)])
wetm = [pbr('pb%d' % i, c_, .22, 0, vary=4, coat=.6) for i, c_ in enumerate([(.10, .20, .21), (.16, .22, .21), (.05, .12, .14)])]
for _ in range(620):
    x, z = rng.uniform(-4, 4), rng.uniform(AQ1 + .1, AQ0 - .25); stone(.09 + .14 * rng.random(), (x, .30 + .1 * rng.random(), z), wetm[rng.integers(3)])
# groundwater slab
wv = NT('gw'); oc = wv.coord(); wn = wv.noise(1.6, 3, oc); wvn = wn.node
wt2 = wv.n('ShaderNodeMixShader', i0=.34, i1=wv.n('ShaderNodeBsdfTransparent', Color=(.42, .88, .95)).outputs[0], i2=wv.n('ShaderNodeEmission', Color=(.01, .42, .58), Strength=.75).outputs[0])
fr = wv.n('ShaderNodeMixShader', i0=.07, i1=wt2.outputs[0], i2=wv.n('ShaderNodeBsdfGlossy', Color=(.8, 1, 1), Roughness=.12, Normal=wv.bump(wn, .35, .2)).outputs[0]); wv.surf(fr.outputs[0])
gx = np.linspace(-XW, XW, 160); topz = AQ0 - .16 - .28 * np.array([noise.fractal(Vector((x * .5 + 4, AQ0 * .5, 4)), 1, 2, 3) for x in gx])
gv = [(x, -.08, AQ1 - .02) for x in gx] + [(x, -.08, z) for x, z in zip(gx, topz)] + [(x, .6, z) for x, z in zip(gx, topz)]; n = 160
slab = mesh('slab', gv, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n + i, n + i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)], wv.m)
# ---- mine tunnel
tr = pbr('tun', (.13, .12, .115), .85, 0, (5, 1., .12), vary=3); wood = pbr('wd', (.26, .135, .06), .7, 0, (12, .5, .02), vary=7); iron = pbr('iron', (.20, .12, .08), .5, .8, (14, .4, .02), vary=9)
pts = [(MX + (MR + .055) * math.cos(a), MZ + (MR + .055) * math.sin(a)) for a in np.linspace(-.72, math.pi + .72, 40)]; ys = np.linspace(-.50, 5, 30); V = []
for y in ys:
    for (x, z) in pts: d = (.012 if y < .1 else .09) * noise.fractal(Vector((x * 2, y * 2, z * 2)), 1, 2, 4); V.append((x + d, y, z + d))
m = len(pts); mesh('tunnel', V, [(i * m + k, i * m + k + 1, (i + 1) * m + k + 1, (i + 1) * m + k) for i in range(29) for k in range(m - 1)], tr)
box('tfloor', (1.36, 5.3, .1), (MX, 2.3, MZ - .62), tr); box('tend', (2, .1, 2), (MX, 5, MZ), tr)
for y in (.02, 1.3, 2.7, 4.1):
    for s_ in (-1, 1): box('post', (.12, .12, 1.15), (MX + s_ * .60, y, MZ - .05), wood, .012, (0, -s_ * .06, 0))
    box('beam', (1.42, .14, .13), (MX, y, MZ + .54), wood, .012)
for s_ in (-1, 1): box('rail', (.035, 5, .04), (MX + s_ * .2, 2.4, MZ - .54), iron)
for y in np.arange(.05, 4.6, .3): box('tie', (.62, .09, .03), (MX, y, MZ - .565), wood)
def cart(loc):
    b = bmesh.new(); vs = [b.verts.new(p) for p in [(-.2, -.26, 0), (.2, -.26, 0), (.2, .26, 0), (-.2, .26, 0), (-.29, -.34, .34), (.29, -.34, .34), (.29, .34, .34), (-.29, .34, .34)]]
    for f in ((0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): b.faces.new([vs[i] for i in f])
    me = bpy.data.meshes.new('cart'); b.to_mesh(me); me.materials.append(iron); o = link(bpy.data.objects.new('cart', me)); o.location = loc; mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .025
    for sx_ in (-1, 1):
        for sy in (-1, 1): cyl('wh', .075, .04, (loc[0] + sx_ * .2, loc[1] + sy * .17, loc[2] - .05), iron, (0, math.pi / 2, 0), 24)
    for _ in range(26): stone(.05 + .05 * rng.random(), (loc[0] + rng.uniform(-.2, .2), loc[1] + rng.uniform(-.24, .24), loc[2] + .32 + .06 * rng.random()), orem if rng.random() < .3 else pm[1])
orem = pbr('ore', (.5, .16, .03), .4, .3, (8, .5, .03)); ob = [n for n in orem.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]; ob.inputs['Emission Color'].default_value = (*ORANGE, 1); ob.inputs['Emission Strength'].default_value = .9
cart((MX, .85, MZ - .44)); lamp = light('POINT', (MX + .28, .5, MZ + .34), energy=26, color=(1, .52, .18), size=.05); light('POINT', (MX, 3.0, MZ + .3), energy=30, color=(1, .5, .2), size=.08)
sphere('bulb', .045, (MX + .28, .5, MZ + .34), emit('bulb', (1, .5, .16), 9), 3); tube('wire', [(MX + .28, .5, MZ + .38), (MX + .28, .5, MZ + .55)], .006, iron)
# ---- well shaft
brick = NT('brick'); bc = brick.coord('UV'); 
bk_ = brick.n('ShaderNodeTexBrick', Color1=(.34, .31, .28), Color2=(.22, .20, .18), Mortar=(.05, .045, .04), Scale=5.0, Mortar_Size=.03); 
pb = brick.n('ShaderNodeBsdfPrincipled', Base_Color=bk_.outputs[0], Roughness=.8, Normal=brick.bump(bk_.outputs[1], .8, -.05)); brick.surf(pb.outputs[0])
def shaft(name, r, z0, z1, a0, a1, mat, y0=0., segs=48):
    A = np.linspace(a0 - .8, a1 + .8, segs); XY = [(WX + r * math.cos(a), r * math.sin(a)) if 0 <= a <= math.pi else (WX + (r if a < 0 else -r), -.55 * (-a if a < 0 else a - math.pi)) for a in A]; o = mesh(name, [(x, y, z) for z in (z0, z1) for x, y in XY], [(i, i + 1, segs + i + 1, segs + i) for i in range(segs - 1)], mat)
    uv = o.data.uv_layers.new(name='UV'); L = []
    for p in o.data.polygons:
        for vi in p.vertices: L += [A[vi % segs] * r * 1.0, (z0 if vi < segs else z1) * .5]
    uv.data.foreach_set('uv', L); brick.t.links.new(bc, bk_.inputs['Vector']); return o
shaft('shaft', WR + .05, AQ0 - .6, .0, 0, math.pi, brick.m)
WY = .0; ringm = pbr('ring', (.40, .37, .33), .8, 0, (6, .6, .05), vary=4)
for lv in range(3):
    for k in range(15):
        a = 2 * math.pi * (k + .5 * (lv % 2)) / 15; r = .56
        box('bk', (.225, .17, .165), (WX + r * math.cos(a), WR + .16 + r * math.sin(a), .10 + lv * .175), ringm, .025, (0, 0, a + math.pi / 2))
WCY = WR + .16
wsurf = glass('wsurf', (.55, .95, 1), .02, 1.33); o = cyl('colw', WR * .99, 2.05, (WX, 0, AQ0 - .6 + 1.02), None); o.data.materials.append(wv.m)
for s_ in (-1, 1): box('wp', (.09, .09, 1.75), (WX + s_ * .62, WCY, .85), wood, .012)
box('wb', (1.45, .08, .08), (WX, WCY, 1.48), wood, .01); cyl('wind', .055, 1.3, (WX, WCY, 1.18), wood, (0, math.pi / 2, 0))
for s_ in (-1, 1):
    for i in range(6): box('rf', (1.75, .03, .17), (WX, WCY + s_ * (.09 + i * .125), 1.86 - i * .085), wood, .008, (-s_ * .60, 0, 0))
rope = tube('rope', [(WX, WCY - .06, 1.16), (WX, WCY - .06, .82)], .012, pbr('rope', (.5, .38, .22), .9)); 
bucket = lathe('bucket', cup_profile(.13, .17, .28, .02, .04), wood, 40); bucket.location = (WX, WCY - .06, .50); bw = cyl('bw', .145, .02, (WX, WCY - .06, .73), wsurf)
# ---- surface: grass bank left, paddy right
gm = pbr('ground', (.13, .15, .035), .95, 0, (5, .8, .08), vary=3); mud = pbr('mud', (.07, .045, .025), .6, 0, (4, .5, .05), vary=3)
def sheet(name, x0, x1, y0, y1, z, mat, amp, n=70):
    xs, ys_ = np.linspace(x0, x1, n), np.linspace(y0, y1, n); v = [(x, y, z + amp * noise.fractal(Vector((x, y, 0)), 1, 2, 4)) for y in ys_ for x in xs]
    return mesh(name, v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], mat)
sheet('g1', -14, WX - .43, -.05, 1.6, .0, gm, .05); sheet('g2', -.92, .35, -.05, 1.6, .0, gm, .05); sheet('g3', -14, .35, 1.05, 14, -.02, gm, .10); sheet('mud', .1, 14, -.05, 14, -.10, mud, .03)
box('bund', (.34, 14, .22), (.30, 7, .0), gm, .09); [box('bund2', (14, .28, .2), (7.3, y, .0), gm, .08) for y in (4.2, 9.2)]
pw = NT('paddyw'); PG = pw.n('ShaderNodeBsdfPrincipled', Base_Color=(.02, .05, .045), Roughness=.04, Normal=pw.bump(pw.noise(5, 2, pw.coord()), .05, .05)); pw.surf(PG.outputs[0]); mesh('pw', [(.35, -.04, .03), (14, -.04, .03), (14, 14, .03), (.35, 14, .03)], [(0, 1, 2, 3)], pw.m)
def blades(name, n, h, w, mat, droop, spread):
    V, Fc = [], []
    for i in range(n):
        a = rng.random() * 6.283; r = spread * math.sqrt(rng.random()); b0 = np.array([r * math.cos(a), r * math.sin(a), 0]); a2 = a + rng.normal() * .6; d = np.array([math.cos(a2), math.sin(a2), 0]); s_ = np.array([-d[1], d[0], 0]); H = h * rng.uniform(.65, 1.1); D = droop * H * rng.uniform(.4, 1.2); st = len(V)
        for k in range(6):
            u = k / 5; c_ = b0 + d * D * u * u + np.array([0, 0, H * (u - .25 * u ** 3 * droop)]); ww = w * (1 - u) ** .6 * (.5 + u) + .0004; V += [c_ - s_ * ww, c_ + s_ * ww]
        for k in range(5): Fc.append((st + 2 * k, st + 2 * k + 1, st + 2 * k + 3, st + 2 * k + 2))
    o = mesh(name, V, Fc, mat); return o
def leaf(name, c1, c2):
    N = NT(name); inf = N.n('ShaderNodeObjectInfo').outputs['Random']; C1 = N.ramp(inf, [(0, c1), (1, c2)])
    N.surf(N.n('ShaderNodeMixShader', i0=.45, i1=N.n('ShaderNodeBsdfPrincipled', Base_Color=C1, Roughness=.45).outputs[0], i2=N.n('ShaderNodeBsdfTranslucent', Color=C1).outputs[0]).outputs[0]); return N.m
rm = leaf('rice', (.10, .30, .025), (.30, .42, .05)); grm = leaf('grass', (.07, .17, .02), (.20, .26, .05))
rp_ = [blades('rice', 26, .62, .012, rm, .75, .05).data for _ in range(5)]; gp = [blades('gr', 22, .20, .007, grm, .8, .09).data for _ in range(4)]
for o in [o for o in S.objects if o.name.startswith(('rice', 'gr.')) or o.name == 'gr']: bpy.data.objects.remove(o)
plants = []
for iy, y in enumerate(np.arange(.12, 13, .33)):
    for x in np.arange(.62, 5.5 + y * .45, .30):
        if abs(y - 4.2) < .3 or abs(y - 9.2) < .3: continue
        o = link(bpy.data.objects.new('ri', rp_[rng.integers(5)])); o.location = (x + rng.normal() * .03, y + rng.normal() * .03, .0); o.rotation_euler = (0, 0, rng.random() * 6.28); s_ = rng.uniform(.85, 1.2); o.scale = (s_,) * 3; plants.append((o, x * 1.3 + y * .8))
for _ in range(1500):
    y = 13 * rng.random() ** 1.6; x = rng.uniform(-5.5 - y * .5, .4)
    if math.hypot(x - WX, y - WCY) < .72: continue
    o = link(bpy.data.objects.new('gg', gp[rng.integers(4)])); o.location = (x, y, 0.0); o.rotation_euler = (0, 0, rng.random() * 6.28); s_ = rng.uniform(.6, 1.35); o.scale = (s_,) * 3
# distant hills / tree line
hz = [(38, 5.5, (.035, .10, .11)), (28, 3.2, (.03, .075, .06)), (19, 1.5, (.018, .045, .022))]
for i, (y, h, c_) in enumerate(hz):
    xs = np.linspace(-40, 40, 300); tops = [h * (.55 + .5 * noise.fractal(Vector((x * (.06 + .05 * i), i * 9, 0)), 1, 2, 3 + 2 * i)) for x in xs]; HM = NT('hill%d' % i); HM.surf(HM.n('ShaderNodeEmission', Color=c_, Strength=1.0).outputs[0])
    mesh('hill', [(x, y, -1) for x in xs] + [(x, y, max(.1, z)) for x, z in zip(xs, tops)], [(k, k + 1, 301 + k, 300 + k) for k in range(299)], HM.m)
# ---- arsenic particles
glow_o = emit('ptm', ORANGE, 2.0)
vi = np.argwhere(vein > .55).ravel(); vi = vi[(Z[vi] > AQ0 + .2) & (np.abs(X[vi]) < 3.2)]; n1 = 150; src = np.stack([X, Z], 1)[rng.choice(vi, n1)]
Pn = dots('pn', n1, .024, ORANGE, 4, mat=glow_o); fn1 = rng.random((n1, 3))
n2_ = 80; Pm = dots('pm', n2_, .024, ORANGE, 4, mat=glow_o); fm = rng.random((n2_, 4))
n3 = 130; Pa = dots('pa', n3, .026, ORANGE, 4, mat=glow_o); fa = rng.random((n3, 4))
n4 = 60; Pw = dots('pw', n4, .026, ORANGE, 4, mat=glow_o); fw = rng.random((n4, 4))
n5 = 110; Pr = dots('pr', n5, .018, ORANGE, 4, mat=glow_o); fr_ = rng.random((n5, 4))
glows = [light('POINT', (x, -.7, z), energy=9, color=ORANGE, size=.4) for x, z in ((-2.3, -4.4), (.1, -5.2), (2.7, -5.4))]
sun = light('SUN', (6, 14, 5.2), (0, 0, 0), 4.6, (1, .66, .38), .03); 
# softbox travelling with the camera lights the cut face
key = light('AREA', (-3, -5, 0), (0, 0, 0), 230, (1, .86, .7), 2.5); rimL = light('AREA', (4, -4, 0), (0, 0, 0), 200, (.25, .85, 1), 2.5); aql = light('AREA', (0, -2.4, -6.5), (0, 0, -7.2), 60, (.1, .8, 1), 5, 1)
cm = cam(34, 3.2, -.085)
K = [(17.9, (-.6, -8.6, 1.9, -.5, 1.15)), (18.7, (-.55, -7.6, 1.3, -.45, .75)), (19.8, (-.9, -5.6, -3.7, -.9, -4.0)), (21.0, (-.5, -5.0, -4.9, -.4, -5.0)), (22.3, (1.0, -4.5, -4.0, 1.35, -4.05)), (23.6, (1.2, -4.0, -4.1, 1.45, -4.1)), (24.7, (-.6, -5.4, -6.4, -.7, -6.4)), (25.7, (-1.1, -5.6, -2.4, -1.1, -2.6)), (26.6, (-.9, -6.0, .9, -.9, .5)), (28.0, (-.15, -5.9, 1.2, -.15, .55)), (29.1, (.12, -5.5, 1.12, .10, .55))]
def update(t):
    c_ = spline(t, K); look(cm, c_[:3], (c_[3], 0, c_[4]), focus=-c_[1] + .1)
    key.location = (c_[0] - 3, -5.5, c_[2] + 2.5); key.rotation_euler = (Vector((c_[3], 0, c_[4])) - key.location).to_track_quat('-Z', 'Y').to_euler(); rimL.location = (c_[0] + 3.6, -3.5, c_[2] - .5); rimL.rotation_euler = (Vector((c_[3], 0, c_[4])) - rimL.location).to_track_quat('-Z', 'Y').to_euler()
    up = ss(-2.5, .6, c_[2]); key.data.energy = lerp(300, 240, up); rimL.data.energy = lerp(190, 40, up)
    veinmul.inputs[1].default_value = 1.25 + .4 * math.sin(t * 3.2); lamp.data.energy = 26 * (1 + .12 * math.sin(t * 19) * math.sin(t * 7))
    u = (fn1[:, 0] + t * (.16 + .08 * fn1[:, 1])) % 1; zt = AQ0 - .3 - .9 * fn1[:, 2]
    Pn.set(np.stack([src[:, 0] + .16 * np.sin(u * 7 + fn1[:, 1] * 9), np.full(n1, -.42) + .18 * u, src[:, 1] + (zt - src[:, 1]) * u ** 1.3], 1))
    u = (fm[:, 0] + t * (.17 + .1 * fm[:, 1])) % 1; x0 = MX + (fm[:, 2] - .5) * 1.2
    Pm.set(np.stack([x0 + .15 * np.sin(u * 8 + fm[:, 1] * 9) - .8 * u * fm[:, 3], -.38 - .1 * fm[:, 3], MZ - .60 + (AQ0 - .5 - .7 * fm[:, 3] - MZ + .6) * u], 1))
    u = (fa[:, 0] - t * (.05 + .03 * fa[:, 1])) % 1; Pa.set(np.stack([-4 + 8 * u, -.16 - .1 * fa[:, 2], AQ0 - .45 - 1.0 * fa[:, 3] + .06 * np.sin(t * 1.4 + fa[:, 1] * 20)], 1))
    u = (fw[:, 0] + t * (.13 + .05 * fw[:, 1])) % 1; Pw.set(np.stack([WX + (fw[:, 2] - .5) * .55 + .05 * np.sin(t * 2 + fw[:, 1] * 20), .05 + .12 * fw[:, 3], AQ0 - .5 + (.95 - AQ0) * u], 1) + np.where(u > .87, 1, 0)[:, None] * np.array([0, WCY - .1, 0]))
    u = (fr_[:, 0] + t * (.10 + .06 * fr_[:, 1])) % 1; Pr.set(np.stack([.6 + 3.0 * fr_[:, 2] + .08 * np.sin(u * 9 + fr_[:, 1] * 20), np.where(u < .6, -.30, .12 + .5 * fr_[:, 3]), -2.6 + 3.25 * u], 1))
    sw = ss(23.8, 25, t); glow_o.node_tree.nodes['E'].inputs[1].default_value = 2.0 + .4 * math.sin(t * 6)
    for o, ph in plants[:700]: o.rotation_euler[0] = .07 * math.sin(t * 1.7 + ph); o.rotation_euler[1] = .05 * math.sin(t * 1.3 + ph)
run(3, 18, 29, update, samples=9, bounces=6)
