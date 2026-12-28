import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from humans import *
S = reset((0, 0, 0)); rng = np.random.default_rng(6)
wt = S.world.node_tree; bg = [n for n in wt.nodes if n.type == 'BACKGROUND'][0]; tc = wt.nodes.new('ShaderNodeTexCoord'); sx = wt.nodes.new('ShaderNodeSeparateXYZ'); rp = wt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'EASE'
wt.links.new(tc.outputs['Generated'], sx.inputs[0]); wt.links.new(sx.outputs[2], rp.inputs[0]); wt.links.new(rp.outputs[0], bg.inputs[0]); e = rp.color_ramp.elements; e[0].color = (1, .70, .36, 1); e[1].position = .7; e[1].color = (.25, .52, .60, 1); x = e.new(.18); x.color = (.95, .78, .52, 1); bg.inputs[1].default_value = .75
kw = dict(skin=None)
dad = person('dad', 1, .56, 'middleage_asian_male', 'short02', ['male_casualsuit04'], smile=.92, weight=.48); mom = person('mom', 0, .50, 'young_asian_female', 'long01', ['female_casualsuit01'], smile=.95, height=.45); kid = person('kid', 1, .19, 'young_asian_male', 'short02', ['male_casualsuit04'], smile=.72, weight=.5)
for p_, top, z in ((dad, (.62, .58, .50), .93), (mom, (.02, .30, .33), .88), (kid, (.85, .27, .08), .70)):
    c = next(v for k, v in p_['parts'].items() if 'suit' in k); recolor(c, top, (.05, .07, .10), z)
    darken(p_['body'], (.90, .72, .58), None)
    for k in ('hair', 'brows'): darken(p_['parts'][k], (.16, .13, .12) if k == 'hair' else (.35, .3, .28))
def place(p_, x, y, rz, z=0.): p_['rig'].location = (x, y, z); p_['rig'].rotation_euler = (0, 0, rz); bpy.context.view_layer.update()
place(dad, -.36, .46, .42); place(mom, .35, .40, -.22); place(kid, -.02, .0, .50, .06)
TZ = .80; wood = NT('tw'); co = wood.coord(); mp = wood.n('ShaderNodeMapping', Vector=co, Scale=(1.2, 14, 1)).outputs[0]; g = wood.noise(3, 8, mp, .6); wood.surf(wood.n('ShaderNodeBsdfPrincipled', Base_Color=wood.ramp(g, [(.25, (.10, .045, .018)), (.5, (.30, .15, .065)), (.8, (.52, .30, .14))]), Roughness=.32, Normal=wood.bump(g, .15, .01), Coat_Weight=.2).outputs[0])
for k in range(5): box('pl', (2.6, .148, .045), (0, -.95 + .15 * k, TZ - .0225), wood.m, .006)
cl = NT('cloth'); cw = cl.noise(60, 3, cl.coord()); cl.surf(cl.n('ShaderNodeBsdfPrincipled', Base_Color=(.022, .10, .11), Roughness=.9, Normal=cl.bump(cw, .2, .005)).outputs[0]); cx_ = np.linspace(-1.32, 1.32, 260); cz = np.linspace(TZ + .003, .02, 14)
mesh('drape', [(x, -1.034 - (.004 + .038 * k / 13) * math.sin(x * 31 + 1.2 * math.sin(x * 7)), z) for k, z in enumerate(cz) for x in cx_], [(j * 260 + i, j * 260 + i + 1, (j + 1) * 260 + i + 1, (j + 1) * 260 + i) for j in range(13) for i in range(259)], cl.m)
G = glass('G', (1, 1, 1), 0, 1.45, .96); Wm = glass('W', (.88, .98, 1), 0, 1.33, .96)
GH, GR = .125, .034
def tumbler(name, fill=.72):
    h = link(bpy.data.objects.new(name, None)); a = lathe(name + 'g', cup_profile(GR * .82, GR, GH, .0022, .008), G, 64); lev = GH * fill; rw = lambda z: lerp(GR * .82, GR, z / GH) - .0018
    b = lathe(name + 'w', [(0, .0068), (GR * .7, .0068)] + [(rw(z), z) for z in np.linspace(.011, lev, 6)] + [(rw(lev) * k, lev) for k in (.7, .4, 0)], Wm, 64); a.parent = b.parent = h; return h, b
gd, wd = tumbler('gd', .55); gm_, wm_ = tumbler('gm', .7); gk, wk = tumbler('gk', .5)
# table dressing: jug, fruit bowl, spare glass
lathe('jug', cup_profile(.062, .070, .24, .004, .012), G, 80, (.62, -.52, TZ)); lathe('jw', [(0, .011), (.052, .011), (.0585, .02), (.0655, .17), (0, .17)], Wm, 80, (.62, -.52, TZ)); tube('jh', [(.69, -.52, TZ + .21), (.75, -.52, TZ + .20), (.75, -.52, TZ + .08), (.69, -.52, TZ + .06)], .007, G)
lathe('bowl', [(0, .0), (.06, 0), (.07, .01), (.15, .075), (.155, .08), (.145, .08), (.06, .02), (0, .018)], pbr('cer', (.75, .72, .66), .25, coat=.4), 64, (-.56, -.55, TZ)); om = pbr('orr', (.95, .36, .03), .38, 0, (180, .25, .002), sss=.1); 
for q in ((-.61, -.57, .07), (-.52, -.59, .07), (-.55, -.50, .07), (-.565, -.555, .125)): sphere('of', .044, (q[0], q[1], TZ + q[2]), om, 4)
# garden: foreground of leafy bushes, trees out of focus, porch posts
lf = NT('leaf'); inf = lf.n('ShaderNodeObjectInfo').outputs['Random']; lc = lf.ramp(inf, [(0, (.05, .16, .02)), (.6, (.16, .32, .04)), (1, (.42, .42, .07))]); lf.surf(lf.n('ShaderNodeMixShader', i0=.55, i1=lf.n('ShaderNodeBsdfPrincipled', Base_Color=lc, Roughness=.4).outputs[0], i2=lf.n('ShaderNodeBsdfTranslucent', Color=lc).outputs[0]).outputs[0])
V, F = [], []
for i in range(260):
    q = rng.normal(size=3); q = q / np.linalg.norm(q) * rng.uniform(.55, 1); d = rng.normal(size=3); d /= np.linalg.norm(d); s = np.cross(d, q); s /= np.linalg.norm(s); L = .17; b0 = len(V); V += [q - d * L, q - s * .06, q + d * L, q + s * .06]; F.append((b0, b0 + 1, b0 + 2, b0 + 3))
lp = mesh('clump', V, F, lf.m); 
for i in range(150):
    o = link(bpy.data.objects.new('cl', lp.data)); y = rng.uniform(3.2, 9); o.location = (rng.uniform(-4.5, 4.5) * (y / 5), y, rng.uniform(.0, 1.2) if i < 85 else rng.uniform(2.2, 4.2)); o.rotation_euler = rng.random(3) * 6; o.scale = (rng.uniform(.4, .95),) * 3
lp.location = (0, 30, -9); trk = pbr('trk', (.12, .07, .04), .9); [cyl('tr', .10 + .06 * rng.random(), 5, (x, y, 2), trk) for x, y in ((-2.6, 5.5), (2.9, 6.5), (-.9, 8), (1.2, 7.4))]
box('gnd', (40, 30, .1), (0, 14, -.4), pbr('gr', (.16, .24, .05), .9)); box('deck', (6, 3.2, .1), (0, .3, -.06), wood.m); box('post', (.13, .13, 3.2), (-1.35, 1.5, 1.5), wood.m, .01); box('post', (.13, .13, 3.2), (1.35, 1.5, 1.5), wood.m, .01); box('rail', (2.7, .07, .07), (0, 1.5, .86), wood.m, .01); box('beam', (3.4, .15, .2), (0, 1.5, 2.72), wood.m, .01)
bk = [sphere('bk', rng.uniform(.03, .08), (rng.uniform(-3, 3), rng.uniform(4, 7), rng.uniform(.8, 4)), emit('bk', (1, .62, .22), rng.uniform(1.5, 3)), 2) for _ in range(46)]
ds = dots('mote', 130, .0032, (1, .72, .35), 2.2); dq = rng.random((130, 4))
light('SUN', (3.2, 6, 4.2), (0, 0, 1.1), 6.5, (1, .68, .36), .02); light('AREA', (-1.9, -2.6, 2.3), (0, 0, 1.15), 44, (1, .84, .68), 1.6); light('AREA', (2.4, -2.0, 1.6), (0, 0, 1.1), 24, (.62, .92, 1), 1.4)
cm = cam(52, 2.2, -.06)
def mouth(r): return wpos(r, 'head') + (r.matrix_world.to_3x3() @ Vector((0, -.105, .028))) * HS[r.name]
HS = {}; 
for p_ in (dad, mom, kid): L = (wpos(p_['rig'], 'head', True) - wpos(p_['rig'], 'head')).length; HS[p_['rig'].name] = 1.0; print('headlen', p_['rig'].name, L)
def hold(p_, g, w, side, k, tilt, chest, far=(0, 0, 0)):
    """k=0 glass at chest, k=1 rim at the lips"""
    r = p_['rig']; sg = -1 if side == 'R' else 1; Rz = r.matrix_world.to_3x3(); m = mouth(r); a = tilt * k; up = Rz @ Vector((0, math.sin(a), math.cos(a))); fw = Rz @ Vector((0, -1, 0)); lat = Rz @ Vector((1, 0, 0))
    rimc = m + fw * (GR * .85) + Vector((0, 0, .002)); c1 = rimc - up * GH; c0 = r.matrix_world @ Vector(chest); base = Vector(c0).lerp(c1, k); g.location = base; g.rotation_euler = up.to_track_quat('Z', 'Y').to_euler(); mid = base + up * GH * .46
    d = (fw * .92 - lat * sg * .30 + Vector((0, 0, .12))).normalized(); palm = (-lat * sg - fw * .18).normalized(); hs = p_['hs']
    wrist = mid + lat * sg * (GR + .020 * hs) - d * .078 * hs - palm * .006; reach(r, side, wrist, lat * sg * .75 + Vector((0, 0, -1)) - fw * .1); hand(r, side, d, palm); return base
for p_, h in ((dad, 1.05), (mom, .95), (kid, .80)): p_['hs'] = h
for p_ in (dad, mom, kid): curl(p_['rig'], 'R', .52, .28); curl(p_['rig'], 'L', .30, .2)
def rest(p_, side, tgt): r = p_['rig']; sg = -1 if side == 'R' else 1; reach(r, side, tgt, (sg * .8, .5, -.5)); hand(r, side, (-sg * .5, -.85, -.12), (0, 0, -1))
rest(kid, 'L', (.17, -.33, TZ + .035)); rest(dad, 'L', (-.05, .10, 1.02) if False else (-.13, .02, .98)); reach(mom['rig'], 'L', (.60, .36, .86), (.6, .6, 0)); hand(mom['rig'], 'L', (.05, -.18, -1), (-1, 0, 0))
def headrot(p_, pitch, yaw, roll=0): b = p_['rig'].pose.bones['head']; b.rotation_mode = 'XYZ'; b.rotation_euler = (pitch, yaw, roll)
def update(t):
    kk = ss(53.0, 54.2, t) * (1 - ss(57.2, 58.4, t)); kd = ss(54.2, 55.6, t) * (1 - ss(58.3, 59.6, t)); km = .0 + .92 * 0
    headrot(kid, -.16 * kk + .02 * math.sin(t), -.42 * (1 - kk) + .04 * math.sin(t * .8)); headrot(dad, -.14 * kd + .05 * (1 - kd), -.36 * (1 - kd)); headrot(mom, lerp(.12, .02, ss(57.5, 58.8, t)), lerp(.10, .20, ss(57.5, 58.8, t)) + .04 * math.sin(t * .9), .06); bpy.context.view_layer.update()
    hold(kid, gk, wk, 'R', kk, .85, (-.09, -.27, .84)); hold(dad, gd, wd, 'R', kd, .80, (-.13, -.30, 1.10)); hold(mom, gm_, wm_, 'R', 0, 0, (-.10, -.29, 1.08 + .008 * math.sin(t * 1.5)))
    q = dq; ds.set(np.stack([-1.4 + 2.8 * q[:, 0] + .05 * np.sin(t + q[:, 3] * 9), -.9 + 2.4 * q[:, 1], .8 + 1.4 * ((q[:, 2] + t * .02) % 1)], 1))
    k = ss(52.6, 60.6, t); look(cm, (lerp(.26, -.12, k), lerp(-1.75, -3.0, k), lerp(1.24, 1.42, k)), (lerp(.0, .0, k), 0, lerp(1.10, 1.20, k)), focus=lerp(1.70, 3.1, k))
run(6, 53, 60, update, samples=12, bounces=9)
