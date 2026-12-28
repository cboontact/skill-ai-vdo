import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common as C
S = reset((.010, .016, .020)); rng = np.random.default_rng(1)

# table: dark oiled wood
N = NT('wood'); co = N.coord()
mp = N.n('ShaderNodeMapping', Vector=co, Scale=(.35, 5, 1)).outputs[0]
g = N.noise(2.2, 8, mp, .62)
col = N.ramp(g, [(.25, (.012, .006, .003)), (.5, (.06, .028, .012)), (.78, (.16, .075, .032))])
rg = N.math('ADD', .2, N.math('MULTIPLY', N.noise(5, 4, co), .25))
b = N.n('ShaderNodeBsdfPrincipled', Base_Color=col, Roughness=rg, Normal=N.bump(g, .25, .03), Coat_Weight=.25, Coat_Roughness=.12); N.surf(b.outputs[0])
box('table', (30, 14, .4), (0, 2, -.2), N.m)

G = glass('glass', (1, 1, 1), 0, 1.45, .95); W = glass('water', (.90, .985, 1.0), 0, 1.33, .95)
H, RB, RT, TH = 3.2, .86, 1.06, .055
lathe('cup', cup_profile(RB, RT, H, TH, .2), G, 128)
rad = lambda z: lerp(RB, RT, (z - .096) / (H - .096)) - TH + .012
ZT = 2.55; rings = np.linspace(rad(ZT), 0, 60)
prof = [(0, .16), (RB - TH - .04, .16), (rad(.22), .22)] + [(rad(z), z) for z in np.linspace(.3, ZT, 14)]
base = len(prof); prof += [(r, ZT) for r in rings[1:]]
water = lathe('water', prof, W, 128)
co0 = np.zeros(len(water.data.vertices) * 3, np.float32); water.data.vertices.foreach_get('co', co0); co0 = co0.reshape(-1, 3)
R = np.hypot(co0[:, 0], co0[:, 1]); top = np.arange(len(co0)) >= base * 128
drop = sphere('drop', .085, mat=W, sub=4)
splash = [sphere('sp', .022 + .02 * rng.random(), mat=W, sub=3) for _ in range(9)]
sa = rng.random((9, 3))
# condensation-like droplets on the table for realism
for _ in range(26):
    a, d = rng.random() * 6.28, 1.3 + rng.random() * 2.2; r = .03 + .07 * rng.random() ** 2
    o = sphere('td', r, (math.cos(a) * d, math.sin(a) * d, .0), W, 3); o.scale = (1, 1, .45)

# soft gradient backdrop + bokeh background
BD = NT('backdrop'); gz = BD.n('ShaderNodeSeparateXYZ', Vector=BD.coord('Generated'))
dd = BD.n('ShaderNodeVectorMath', {'operation': 'DISTANCE'}, i0=BD.coord('Generated'), i1=(.5, .5, .42)).outputs['Value']
be = BD.n('ShaderNodeEmission', Color=BD.ramp(dd, [(0, (.55, .60, .56)), (.28, (.16, .24, .25)), (.62, (.012, .028, .034))]), Strength=1.0); be.name = 'E'; BD.surf(be.outputs[0])
mesh('bd', [(-14, 15, -6), (14, 15, -6), (14, 15, 16), (-14, 15, 16)], [(0, 1, 2, 3)], BD.m)
bk = []
for i in range(70):
    c = TEAL if rng.random() < .6 else ORANGE
    m = emit('bk', c, 1); s = sphere('bk', .06 + .11 * rng.random(), (rng.uniform(-6, 6), rng.uniform(8, 13), rng.uniform(.2, 9)), m, 2); bk.append((m, rng.uniform(.8, 3), rng.random() * 6, c))

# glowing toxin particles inside the water
def seeds(n):
    z = rng.uniform(.35, ZT - .15, n); a = rng.random(n) * 6.283; r = np.sqrt(rng.random(n)) * .72; return z, a, r, rng.random((n, 3)) * 6.28
P1 = dots('p1', 130, .017, ORANGE, 0); s1 = seeds(130)
P2 = dots('p2', 60, .028, ORANGE, 0); s2 = seeds(60)
P3 = dots('p3', 110, .013, (.1, 1, .75), 0); s3 = seeds(110)
def pos(s, t):
    z, a, r, ph = s; a2 = a + .22 * t * (1.3 - r)
    return np.stack([np.cos(a2) * r + .04 * np.sin(t * .9 + ph[:, 0]), np.sin(a2) * r + .04 * np.cos(t * .8 + ph[:, 1]), z + .09 * np.sin(t * .7 + ph[:, 2])], 1)

key = light('AREA', (-5, -1, 6), (0, 0, 1.4), 900, (1, .93, .84), 3, 5)
back = light('AREA', (3.5, 6, 5), (0, 0, 1.5), 700, (.55, .85, 1), 2.5, 5)
rim = light('AREA', (5, 1.5, 2.2), (0, 0, 1.5), 60, ORANGE, .8, 4)
under = light('AREA', (0, 3.6, .8), (0, 0, 1.3), 0, (.05, .9, .75), 3, 2)
under.visible_glossy = False
glow = light('POINT', (0, 0, 1.4), energy=0, color=ORANGE, size=.5)
fill = light('AREA', (0, -8, 5), (0, 0, 1), 60, (.7, .9, 1), 6)
cm = cam(55, 1.1, -.10)

def update(t):
    T0 = .34
    zt = ZT if t > T0 else ZT + 4.9 * 5 * (T0 - t + .02) ** 1.6 * 1.5
    drop.location = (0, 0, zt if t < T0 else -50)
    h = np.zeros(len(co0))
    if t > T0:
        d = t - T0; wave = .11 * math.exp(-1.15 * d) * np.cos(9.5 * R - 13 * d) * np.exp(-((R - 1.25 * d).clip(0)) * 14) * np.exp(-R * .9)
        h = np.where(top, wave, 0) * np.clip((rad(ZT) - R) / .06, 0, 1)
        h += np.where(top, .28 * math.exp(-((d - .16) / .09) ** 2) * np.exp(-(R / .1) ** 2), 0)
    v = co0.copy(); v[:, 2] += h; water.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); water.data.update()
    for o, q in zip(splash, sa):
        d = t - T0 - .03; a = q[0] * 6.28; z = ZT + (1.6 + 1.5 * q[1]) * d - 4.9 * d * d
        o.location = (math.cos(a) * d * (.35 + .6 * q[2]), math.sin(a) * d * (.35 + .6 * q[2]), z if d > 0 and z > ZT else -50)
    e = ss(3.7, 5.6, t); fl = 1 + .10 * e * math.sin(t * 17) * math.sin(t * 7.3)
    key.data.energy = lerp(950, 50, e); key.data.color = lerp((1, .93, .84), (.1, .8, .8), e)
    back.data.energy = lerp(700, 330, e) * fl; back.data.color = lerp((.6, .86, 1), (.02, .75, .68), e)
    rim.data.energy = lerp(60, 420, e); under.data.energy = 150 * e * fl; glow.data.energy = 16 * ss(4.4, 6, t)
    fill.data.energy = lerp(80, 14, e)
    be.inputs[1].default_value = lerp(1.0, .10, e) * fl
    for m, s, p, c in bk: set_emit(m, s * lerp(1, .35, e) * (1 + .3 * math.sin(t * 1.3 + p)))
    q = ss(4.2, 6.2, t); pul = 1 + .25 * math.sin(t * 7.5)
    set_emit(bpy.data.materials['p1_m'], 2.4 * max(q, .75) * pul); set_emit(bpy.data.materials['p2_m'], 2.0 * max(ss(4.8, 6.6, t), .75) * pul); set_emit(bpy.data.materials['p3_m'], 1.6 * max(q, .75))
    hid = t < 4.15
    for P, s in ((P1, s1), (P2, s2), (P3, s3)): 
        ap = 4.2 + 2.0 * (s[3][:, 0] / 6.28) ** .8; P.set(np.where((t >= ap)[:, None], pos(s, t), -99.))
    k = ss(-1.5, 7.6, t); dv = ss(7.0, 8.05, t)
    y = lerp(-11.0, -6.1, k); p = lerp((lerp(1.3, .3, k), y, lerp(3.7, 2.1, k)), (0, -1.75, 1.5), dv)
    look(cm, p, lerp((0, 0, 1.75), (0, 0, 1.42), max(dv, k * .5)), focus=max(.5, -p[1] - .75))
run(1, 0, 8, update, samples=12, bounces=12)
