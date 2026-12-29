import bpy, math, sys, os, time, random
import numpy as np
from mathutils import Vector, Matrix, noise
WORK = os.path.dirname(os.path.abspath(__file__))
FPS = 24
TEAL = (0.01, 0.62, 0.72)
ORANGE = (1.0, 0.20, 0.015)
S = None


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ss(a, b, x):
    x = clamp((x - a) / (b - a)); return x * x * x * (x * (6 * x - 15) + 10)
def lerp(a, b, k):
    if isinstance(a, (tuple, list, Vector)): return tuple(p + (q - p) * k for p, q in zip(a, b))
    return a + (b - a) * k
def keys(t, ks):
    """smooth interpolation through (time, value) keys"""
    if t <= ks[0][0]: return ks[0][1]
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if t <= b: return lerp(va, vb, ss(a, b, t))
    return ks[-1][1]
def spline(t, ks):
    """catmull-rom through keys: continuous camera moves"""
    n = len(ks)
    if t <= ks[0][0]: return ks[0][1]
    if t >= ks[-1][0]: return ks[-1][1]
    i = max(k for k in range(n - 1) if ks[k][0] <= t)
    def m(k):
        if k <= 0 or k >= n - 1: return np.zeros_like(np.array(ks[0][1], float))
        return (np.array(ks[k + 1][1], float) - np.array(ks[k - 1][1], float)) / (ks[k + 1][0] - ks[k - 1][0])
    h = ks[i + 1][0] - ks[i][0]; u = (t - ks[i][0]) / h
    a, b = np.array(ks[i][1], float), np.array(ks[i + 1][1], float)
    return (2*u**3 - 3*u*u + 1)*a + (u**3 - 2*u*u + u)*h*m(i) + (-2*u**3 + 3*u*u)*b + (u**3 - u*u)*h*m(i + 1)


def reset(world=(0.004, 0.012, 0.016), strength=1.0):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles')
    S = bpy.context.scene
    w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True
    bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg is None:
        bg = w.node_tree.nodes.new('ShaderNodeBackground'); o = w.node_tree.nodes.new('ShaderNodeOutputWorld')
        w.node_tree.links.new(bg.outputs[0], o.inputs[0])
    bg.inputs[0].default_value = (*world, 1); bg.inputs[1].default_value = strength
    return S


def setup_render(samples=20, res=(720, 1280), bounces=8, transp=12):
    r = S.render; r.engine = 'CYCLES'; c = S.cycles
    p = bpy.context.preferences.addons['cycles'].preferences; c.device = 'CPU'
    for kind in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):  # first GPU type this machine has
        try: p.compute_device_type = kind
        except TypeError: continue
        p.get_devices(); g = [d for d in p.devices if d.type == kind]
        for d in p.devices: d.use = d.type == kind
        if g: c.device = 'GPU'; break
    c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.04; c.adaptive_min_samples = 6
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = c.device == 'GPU'
    c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'
    c.max_bounces = bounces; c.transmission_bounces = bounces; c.transparent_max_bounces = transp
    c.diffuse_bounces = 2; c.glossy_bounces = 3; c.caustics_reflective = False; c.caustics_refractive = False
    c.sample_clamp_indirect = 4; c.sample_clamp_direct = 0; c.blur_glossy = 0.5
    r.resolution_x, r.resolution_y = res; r.resolution_percentage = 100; r.use_persistent_data = True
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.compression = 15
    r.use_motion_blur = False
    S.view_settings.view_transform = 'AgX'
    for l in ('AgX - Medium High Contrast', 'Medium High Contrast'):
        try: S.view_settings.look = l; break
        except TypeError: pass


def link(o): S.collection.objects.link(o); return o

def cam(lens=40, fstop=None, shift_y=-0.10):
    d = bpy.data.cameras.new('cam'); d.lens = lens; d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.shift_y = shift_y
    d.clip_start = 0.01; d.clip_end = 500
    o = link(bpy.data.objects.new('cam', d)); S.camera = o
    if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    return o

def look(c, pos, target, focus=None, roll=0.0):
    pos, target = Vector(pos), Vector(target); c.location = pos
    q = (target - pos).to_track_quat('-Z', 'Y'); c.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
    c.data.dof.focus_distance = focus if focus else (target - pos).length

def light(kind, loc, target=(0, 0, 0), energy=100, color=(1, 1, 1), size=1.0, size_y=None, visible=False):
    d = bpy.data.lights.new('L', kind); d.energy = energy; d.color = color
    if kind == 'AREA':
        d.size = size
        if size_y: d.shape = 'RECTANGLE'; d.size_y = size_y
    elif kind == 'SUN': d.angle = size
    else: d.shadow_soft_size = size
    o = link(bpy.data.objects.new('L', d)); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    o.visible_camera = visible; o.visible_transmission = visible
    return o


class NT:
    """tiny helper to wire nodes"""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree
        for n in list(s.t.nodes): s.t.nodes.remove(n)
        s.out = s.n('ShaderNodeOutputMaterial')
    def n(s, typ, props=None, **inp):
        x = s.t.nodes.new(typ)
        for k, v in (props or {}).items(): setattr(x, k, v)
        for k, v in inp.items(): s.set(x, k, v)
        return x
    def set(s, x, k, v):
        k2 = int(k[1:]) if k[0] == 'i' and k[1:].isdigit() else k.replace('_', ' ')
        sock = x.inputs[k2]
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else:
            if sock.type == 'RGBA' and len(v) == 3: v = (*v, 1)
            sock.default_value = v
    def surf(s, sock): s.t.links.new(sock, s.out.inputs['Surface'])
    def math(s, op, a, b=0.0): return s.n('ShaderNodeMath', {'operation': op}, i0=a, i1=b).outputs[0]
    def ramp(s, fac, stops):
        r = s.n('ShaderNodeValToRGB', Fac=fac); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(0.5)
        for el, (p, c) in zip(e, stops): el.position = p; el.color = (*c, 1) if len(c) == 3 else c
        return r.outputs[0]
    def noise(s, scale, detail=4, vec=None, rough=0.55):
        k = dict(Scale=float(scale), Detail=float(detail), Roughness=rough)
        if vec is not None: k['Vector'] = vec
        return s.n('ShaderNodeTexNoise', **k).outputs[0]
    def coord(s, which='Object'): return s.n('ShaderNodeTexCoord').outputs[which]
    def bump(s, h, strength=0.3, dist=0.05): return s.n('ShaderNodeBump', Height=h, Strength=strength, Distance=dist).outputs[0]


def pbr(name, color=(.5, .5, .5), rough=.5, metal=0., bump=None, spec=.5, coat=0., sss=0., vary=0.):
    """principled; bump=(scale,strength,dist); vary mixes darker noise into the colour"""
    N = NT(name); k = dict(Roughness=rough, Metallic=metal, Coat_Weight=coat); k['Specular_IOR_Level'] = spec
    co = N.coord()
    if vary:
        f = N.noise(vary, 6, co); k['Base_Color'] = N.ramp(f, [(.3, tuple(c * .45 for c in color)), (.7, color)])
    else: k['Base_Color'] = color
    if sss: k['Subsurface_Weight'] = sss
    if bump: k['Normal'] = N.bump(N.noise(bump[0], 6, co), bump[1], bump[2])
    b = N.n('ShaderNodeBsdfPrincipled', **k); N.surf(b.outputs[0]); return N.m

def glass(name, color=(1, 1, 1), rough=0., ior=1.45, shadow=.9):
    """glass whose shadow rays pass through (no caustic noise)"""
    N = NT(name); g = N.n('ShaderNodeBsdfGlass', Color=color, Roughness=rough, IOR=ior)
    tr = N.n('ShaderNodeBsdfTransparent', Color=tuple(c * shadow for c in color)); lp = N.n('ShaderNodeLightPath')
    f = N.math('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray'])
    m = N.n('ShaderNodeMixShader', i0=f, i1=g.outputs[0], i2=tr.outputs[0]); N.surf(m.outputs[0]); return N.m

def emit(name, color, strength, alpha=1.0):
    N = NT(name); e = N.n('ShaderNodeEmission', Color=color, Strength=strength)
    N.m['e'] = 1; e.name = 'E'
    if alpha < 1:
        tr = N.n('ShaderNodeBsdfTransparent'); m = N.n('ShaderNodeMixShader', i0=alpha, i1=tr.outputs[0], i2=e.outputs[0]); m.name = 'A'; N.surf(m.outputs[0])
    else: N.surf(e.outputs[0])
    try: N.m.cycles.emission_sampling = 'NONE'
    except Exception: pass
    return N.m
def set_emit(m, strength=None, color=None, alpha=None):
    e = m.node_tree.nodes['E']
    if strength is not None: e.inputs[1].default_value = strength
    if color is not None: e.inputs[0].default_value = (*color, 1)
    if alpha is not None: m.node_tree.nodes['A'].inputs[0].default_value = alpha


def mesh(name, verts, faces, mat=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(map(int, f)) for f in faces]); me.update()
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = link(bpy.data.objects.new(name, me))
    if mat: me.materials.append(mat)
    return o

def lathe(name, prof, mat=None, seg=96, loc=(0, 0, 0)):
    """revolve (r,z) profile; r==0 ends are collapsed rings (fine for shading)"""
    v = []; f = []; n = len(prof)
    for r, z in prof:
        for k in range(seg):
            a = 2 * math.pi * k / seg; v.append((max(r, 1e-4) * math.cos(a), max(r, 1e-4) * math.sin(a), z))
    for i in range(n - 1):
        for k in range(seg):
            k2 = (k + 1) % seg; f.append((i * seg + k, i * seg + k2, (i + 1) * seg + k2, (i + 1) * seg + k))
    o = mesh(name, v, f, mat); o.location = loc; return o

def cup_profile(rb, rt, h, th, base):
    """closed glass wall: outer bottom -> outer top -> inner top -> inner bottom"""
    p = [(0, 0), (rb * .9, 0), (rb, .03 * h)]
    p += [(lerp(rb, rt, k / 10), lerp(.03 * h, h, k / 10)) for k in range(1, 11)]
    p += [(rt - th * .3, h + th * .35), (rt - th * .7, h + th * .35)]
    p += [(lerp(rt, rb, k / 10) - th, lerp(h, base, k / 10)) for k in range(0, 11)]
    p += [(rb - th - .06 * rb, base - .015 * h), (0, base - .015 * h)]
    return p

def box(name, size, loc=(0, 0, 0), mat=None, bevel=0.0, rot=(0, 0, 0)):
    x, y, z = (s / 2 for s in size)
    o = mesh(name, [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)],
             [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, False)
    o.location = loc; o.rotation_euler = rot
    if bevel: m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = 3; o.data.polygons.foreach_set('use_smooth', [True] * 6)
    return o

def sphere(name, r=1, loc=(0, 0, 0), mat=None, sub=4):
    import bmesh
    me = bpy.data.meshes.new(name); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r); b.to_mesh(me); b.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if mat: me.materials.append(mat)
    o = link(bpy.data.objects.new(name, me)); o.location = loc; return o

def cyl(name, r, h, loc=(0, 0, 0), mat=None, rot=(0, 0, 0), seg=48, bevel=.0):
    b = bevel or min(r, h) * .04
    o = lathe(name, [(0, -h / 2), (r - b, -h / 2), (r, -h / 2 + b), (r, h / 2 - b), (r - b, h / 2), (0, h / 2)], mat, seg, loc); o.rotation_euler = rot; return o

def tube(name, pts, r, mat=None, cyclic=False):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = 12
    s = c.splines.new('NURBS' if not cyclic else 'POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyclic
    if not cyclic: s.use_endpoint_u = True; s.order_u = 4
    if mat: c.materials.append(mat)
    return link(bpy.data.objects.new(name, c))

class Points:
    """instanced small objects whose positions are pushed every frame"""
    def __init__(s, name, n, proto):
        s.n = n; me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, -999)] * n, [], []); s.me = me
        s.o = link(bpy.data.objects.new(name, me)); s.o.instance_type = 'VERTS'; proto.parent = s.o; proto.location = (0, 0, 0)
    def set(s, P):
        s.me.vertices.foreach_set('co', np.asarray(P, np.float32).ravel()); s.me.update(); s.o.update_tag()

def dots(name, n, r, color, strength, sub=2, mat=None):
    return Points(name, n, sphere(name + '_p', r, mat=mat or emit(name + '_m', color, strength), sub=sub))

def fbm(P, scale, oct=4, seed=0.0):
    """slow but simple python noise over Nx3"""
    return np.array([noise.fractal(Vector(p) * scale + Vector((seed, seed * 2, seed * 3)), 1.0, 2.0, oct) for p in P])

def text(name, body, size, mat, font='C:/Windows/Fonts/LeelaUIb.ttf' if sys.platform == 'win32' else os.path.abspath('Kanit-ExtraBold.ttf'), extrude=.0):
    c = bpy.data.curves.new(name, 'FONT'); c.body = body; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = extrude
    c.font = bpy.data.fonts.load(font, check_existing=True); c.materials.append(mat)
    return link(bpy.data.objects.new(name, c))


def run(num, t0, t1, update, **rs):
    """CLI: -- test t1,t2,..  |  -- render start end [stride offset]"""
    a = sys.argv[sys.argv.index('--') + 1:]
    if a[0] == 'test':
        res = (450, 800); setup_render(samples=rs.pop('samples', 20), res=res, **rs)
        for x in a[1].split(','):
            t = float(x); update(t); S.render.filepath = f'{WORK}/test/s{num}_{t:05.2f}.png'
            k = time.time(); bpy.ops.render.render(write_still=True); print('OK', num, t, round(time.time() - k, 1), flush=True)
        return
    setup_render(**rs)
    stride, off = (int(a[1]), int(a[2])) if len(a) > 2 else (1, 0)
    for f in range(round(t0 * FPS), round(t1 * FPS)):
        if f % stride != off: continue
        fp = f'{WORK}/frames/{f:05d}.png'
        if os.path.exists(fp) and os.path.getsize(fp) > 10000: continue
        update(f / FPS); S.render.filepath = f'{WORK}/frames/tmp_{f:05d}.png'
        k = time.time(); bpy.ops.render.render(write_still=True); os.replace(S.render.filepath, fp)
        print('F', f, round(time.time() - k, 2), flush=True)
    print('DONE', num, flush=True)
