import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
S = reset((0, 0, 0)); rng = np.random.default_rng(2)
# deep-water world: brighter teal overhead, near black below, soft caustic streaks
wt = bpy.context.scene.world.node_tree; bg = [n for n in wt.nodes if n.type == 'BACKGROUND'][0]
tc = wt.nodes.new('ShaderNodeTexCoord'); sx = wt.nodes.new('ShaderNodeSeparateXYZ'); rp = wt.nodes.new('ShaderNodeValToRGB')
mr = wt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1
wt.links.new(tc.outputs['Generated'], sx.inputs[0]); wt.links.new(sx.outputs[2], mr.inputs[0]); wt.links.new(mr.outputs[0], rp.inputs[0]); wt.links.new(rp.outputs[0], bg.inputs[0])
e = rp.color_ramp.elements; e[0].position = .2; e[0].color = (.001, .014, .022, 1); e[1].position = 1; e[1].color = (.10, .62, .70, 1)
for p, c in ((.5, (.003, .045, .06, 1)), (.72, (.008, .12, .15, 1))): x = e.new(p); x.color = c

# nucleus: 75 glossy grey spheres, relaxed packing
Q = rng.normal(size=(75, 3)); Q *= (rng.random(75) ** (1 / 3))[:, None] / np.linalg.norm(Q, axis=1)[:, None]
for it in range(400):
    d = Q[:, None] - Q[None]; L = np.linalg.norm(d, axis=2) + np.eye(75) * 9; ov = np.clip(.40 - L, 0, None)
    Q += (d / L[..., None] * ov[..., None]).sum(1) * .3; Q *= .996
Q *= 1.05
nuc = link(bpy.data.objects.new('nuc', None))
g1 = pbr('grey1', (.62, .64, .66), .18, 1., (9, .12, .02)); g2 = pbr('grey2', (.30, .315, .335), .24, 1., (9, .15, .02))
for i, q in enumerate(Q): o = sphere('n', .235, q, g1 if i % 2 else g2, 4); o.parent = nuc
# shells 2,8,18,5
ring = emit('ring', TEAL, 1.7); el = emit('electron', ORANGE, 2.2); shells = []
for k, (n, r) in enumerate(((2, 1.55), (8, 2.05), (18, 2.6), (5, 3.1))):
    h = link(bpy.data.objects.new('h', None)); h.rotation_euler = (math.radians([72, 58, 80, 66][k]), math.radians([18, -32, 12, 48][k]), 0)
    c = tube('r', [(r * math.cos(a), r * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 160, endpoint=False)], .009, ring, True); c.parent = h
    sp = link(bpy.data.objects.new('sp', None)); sp.parent = h
    for i in range(n):
        a = 2 * math.pi * i / n; o = sphere('e', .058, (r * math.cos(a), r * math.sin(a), 0), el, 3); o.parent = sp
    shells.append((sp, [1.9, -1.35, .9, -1.15][k]))
# hologram As 33
hm = emit('holo', (.15, .95, 1.), 3.2, .85); hd = emit('holo2', (.05, .6, .75), 1.0, .16); holo = link(bpy.data.objects.new('H', None))
a = text('As', 'As', 1.25, hm); b = text('33', '33', .52, hm); a.location = (0, -.17, .0); b.location = (0, .55, .0)
pl = mesh('panel', [(-.95, -.95, -.02), (.95, -.95, -.02), (.95, .95, -.02), (-.95, .95, -.02)], [(0, 1, 2, 3)], hd)
fr = tube('frame', [(-.95, -.95, 0), (.95, -.95, 0), (.95, .95, 0), (-.95, .95, 0)], .014, hm, True)
scan = mesh('scan', [(-.93, -.015, .01), (.93, -.015, .01), (.93, .015, .01), (-.93, .015, .01)], [(0, 1, 2, 3)], emit('scan', (.2, 1, 1), 2, .5))
for o in (a, b, pl, fr, scan): o.parent = holo
# rock, soil, groundwater samples
def lump(name, r, mat, amp, sc, seed):
    o = sphere(name, r, mat=mat, sub=6); n = len(o.data.vertices); v = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3)
    u = v / r; f = fbm(u, sc, 6, seed); cr = np.array([noise.voronoi(Vector(p) * 1.5 + Vector((seed,) * 3))[0][0] for p in u])
    v *= (1 + amp * f + amp * .9 * (cr - .4))[:, None]; o.data.vertices.foreach_set('co', v.ravel()); o.data.update(); return o
rock = lump('rock', .5, pbr('rockm', (.30, .29, .28), .7, 0, (14, .6, .03), vary=6), .42, .9, 3)
soil = lump('soil', .48, pbr('soilm', (.23, .105, .045), .95, 0, (26, 1., .05), vary=16), .30, 2.6, 8)
drop = sphere('wd', .46, mat=glass('wdm', (.75, .97, 1), 0, 1.33), sub=5)
samples = [(rock, -1.32, 14.15), (soil, 0, 14.55), (drop, 1.32, 15.5)]
sr = [tube('sr', [(.68 * math.cos(a), .68 * math.sin(a), 0) for a in np.linspace(0, 6.283, 64, endpoint=False)], .01, emit('srm', ORANGE, 2), True) for _ in range(3)]
inn = dots('inner', 24, .03, ORANGE, 2.2); inp = rng.normal(size=(24, 3)); inp *= (.3 * rng.random(24) ** .33 / np.linalg.norm(inp, axis=1))[:, None]

# drifting dust, bubbles
n1 = 900; d1 = dots('d1', n1, .016, (.08, .8, 1), 2.2); p1 = np.stack([rng.uniform(-7, 7, n1), rng.uniform(-11, 9, n1), rng.uniform(-6, 34, n1)], 1)
n2 = 220; d2 = dots('d2', n2, .026, ORANGE, 3); p2 = np.stack([rng.uniform(-6, 6, n2), rng.uniform(-10, 8, n2), rng.uniform(-6, 30, n2)], 1)
bm = glass('bub', (1, 1, 1), 0, 1.02, 1); NB = NT('bubm'); lw = NB.n('ShaderNodeLayerWeight', Blend=.25)
mx = NB.n('ShaderNodeMixShader', i0=lw.outputs['Facing'], i1=NB.n('ShaderNodeBsdfTransparent').outputs[0], i2=NB.n('ShaderNodeBsdfGlossy', Color=(.8, 1, 1), Roughness=.02).outputs[0]); NB.surf(mx.outputs[0])
bs = []
for r, n in ((.05, 110), (.12, 60), (.26, 16)):
    B = Points('b%g' % r, n, sphere('bp', r, mat=NB.m, sub=4)); ang = rng.random(n) * 6.283; rr = rng.uniform(.9, 4.5, n)
    bs.append((B, np.stack([np.cos(ang) * rr, np.sin(ang) * rr - 4, rng.uniform(4, 34, n)], 1), rng.random(n) * 6))
light('AREA', (-5, -4, 5), energy=700, color=(.35, .92, 1), size=3); light('AREA', (5.5, -1, -1), energy=900, color=(1, .42, .12), size=2.5)
light('AREA', (0, 6, 5), energy=700, color=(.2, .85, 1), size=4); light('AREA', (0, -8, 1), energy=900, color=(.85, .96, 1), size=5); light('AREA', (0, -3, 8), energy=900, color=(.8, .97, 1), size=5)
# god rays: soft-edged additive planes
GR = NT('ray'); sp = GR.n('ShaderNodeSeparateXYZ', Vector=GR.coord('Generated'))
ed = GR.math('SUBTRACT', 1.0, GR.math('ABSOLUTE', GR.math('SUBTRACT', GR.math('MULTIPLY', sp.outputs[0], 2.0), 1.0)))
al = GR.math('MULTIPLY', GR.math('POWER', ed, 2.0), GR.math('MULTIPLY', GR.math('POWER', sp.outputs[2], 1.0), .20))
GR.surf(GR.n('ShaderNodeMixShader', i0=al, i1=GR.n('ShaderNodeBsdfTransparent').outputs[0], i2=GR.n('ShaderNodeEmission', Color=(.25, .95, 1), Strength=1.1).outputs[0]).outputs[0])
rays = []
for i in range(9):
    x = rng.uniform(-6, 6); w = rng.uniform(.5, 1.5); y = rng.uniform(3, 7)
    o = mesh('gr', [(-w * 1.6, 0, -9), (w * 1.6, 0, -9), (w * .6, 0, 34), (-w * .6, 0, 34)], [(0, 1, 2, 3)], GR.m); o.location = (x, y, 0); o.rotation_euler = (0, .16 + .05 * rng.random(), 0); o.visible_glossy = False; rays.append((o, rng.random() * 6))
cm = cam(42, 1.6, -.085)
def update(t):
    nuc.rotation_euler = (.35 + .1 * t, .2, .75 * t)
    for s, w in shells: s.rotation_euler = (0, 0, w * t)
    p = p1.copy(); p[:, 2] += .12 * np.sin(t * .6 + p[:, 0] * 3); p[:, 0] += .1 * np.sin(t * .5 + p[:, 1] * 2); d1.set(p)
    p = p2.copy(); p[:, 2] += .15 * np.sin(t * .7 + p[:, 1] * 3); d2.set(p)
    for B, q, ph in bs: r = q.copy(); r[:, 2] += 2.4 * (t - 8); r[:, 0] += .12 * np.sin(5 * t + ph); B.set(r)
    for o, ph in rays: o.rotation_euler[1] = .18 + .05 * math.sin(t * .5 + ph)
    k = ss(7.6, 10.0, t); an = lerp(-.5, .42, ss(9, 19, t)); D = lerp(14.6, 13.2, ss(10, 18, t)) if t > 10 else lerp(8, 14.6, ss(8.6, 10, t))
    D -= 3.2 * ss(17.2, 18.1, t); z = lerp(27, .5, k); pc = Vector((math.sin(an) * D, -math.cos(an) * D, z))
    tg = Vector((0, 0, lerp(z - 9, .10, ss(8.6, 10.1, t)))); look(cm, pc, tg, focus=max(3, D - .6), roll=.18 * (1 - k))
    hv = ss(10.55, 11.1, t) * (1 if t > 11.2 else (.35 if int(t * 24) % 3 == 0 else 1)); holo.scale = (hv * .80,) * 3
    toc = (cm.location - Vector((0, 0, 0))).normalized(); right = Vector((0, 0, 1)).cross(toc).normalized()
    holo.location = toc * 2.2 + Vector((0, 0, 2.62 + .05 * math.sin(t * 1.5))); holo.rotation_euler = toc.to_track_quat('Z', 'Y').to_euler()
    fl = 1 + .12 * math.sin(t * 31) * math.sin(t * 13); set_emit(hm, 3.2 * fl); scan.location = (0, ((t * .7) % 1) * 1.8 - .9, 0)
    for i, (o, x, ts) in enumerate(samples):
        s = ss(ts - .1, ts + .3, t); s *= 1 + .25 * math.sin(clamp((t - ts - .1) / .45) * math.pi)
        c = toc * 3.0 + right * x * .90 + Vector((0, 0, -1.98 + .05 * math.sin(t * 1.7 + i))); o.location = c; o.scale = (max(s, 1e-3),) * 3; o.rotation_euler = (.3, .2 * i, t * .7)
        sr[i].location = c; sr[i].scale = (max(s, 1e-3),) * 3; sr[i].rotation_euler = toc.to_track_quat('Z', 'Y').to_euler()
        if i == 2: inn.set((inp + .02 * np.sin(t * 2 + inp * 40)) * s + np.array(c) if s > .02 else np.full((24, 3), -99.))
run(2, 8, 18, update, samples=10, bounces=8)
