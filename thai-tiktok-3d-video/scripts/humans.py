from common import *
import common as C, addon_utils, importlib, glob, logging
UD = f'{WORK}/blres/extensions/.user/blender_org/mpfb/data'
def svc():
    ('bl_ext.blender_org.mpfb' in bpy.context.preferences.addons) or addon_utils.enable('bl_ext.blender_org.mpfb', default_set=True)
    g = {}
    for a, b in (('humanservice', 'HumanService'), ('targetservice', 'TargetService'), ('objectservice', 'ObjectService')):
        g[b] = getattr(importlib.import_module('bl_ext.blender_org.mpfb.services.' + a), b)
    return g
def person(name, gender, age, skin, hair=None, clothes=(), race='asian', weight=.5, height=.5, muscle=.5, brows='eyebrow001', smile=0., extra=None, hair_col=None):
    g = svc(); H, T = g['HumanService'], g['TargetService']; before = set(bpy.data.objects)
    r = {k: 0.0 for k in ('asian', 'caucasian', 'african')}; r[race] = 1.0
    b = H.create_human(macro_detail_dict=dict(gender=gender, age=age, muscle=muscle, weight=weight, proportions=.6, height=height, cupsize=.4, firmness=.6, race=r)); b.name = name
    tg = dict(extra or {})
    if smile: tg.update({'mouth-corner-puller': smile, 'mouth-retraction': smile * .25, 'eye-left-slit': smile * .12, 'eye-right-slit': smile * .12, 'eyebrows-left-inner-up': .30, 'eyebrows-right-inner-up': .30, 'eyebrows-left-up': .15, 'eyebrows-right-up': .15, 'mouth-angles-up': smile * .35})
    for k, v in tg.items():
        fs = glob.glob(f'{WORK}/blres/extensions/blender_org/mpfb/data/targets/**/{k}.target.gz', recursive=True); f = next((x for x in fs if race in x.replace('\\', '/')), fs[0] if fs else None)
        if f: T.load_target(b, f, weight=v)
        else: print('NO TARGET', k)
    rig = H.add_builtin_rig(b, 'default')
    if skin: H.set_character_skin(f'{UD}/skins/{skin}/{skin}.mhmat', b, skin_type='ENHANCED_SSS')
    def add(kind, d, t):
        f = glob.glob(f'{UD}/{kind}/{d}/*.mhclo')[0]; return H.add_mhclo_asset(f, b, asset_type=t, subdiv_levels=1, material_type='MAKESKIN')
    parts = {}
    if skin:
        parts['eyes'] = add('eyes', 'high-poly', 'Eyes'); parts['brows'] = add('eyebrows', brows, 'Eyebrows'); parts['lash'] = add('eyelashes', 'eyelashes02', 'Eyelashes'); parts['teeth'] = add('teeth', 'teeth_base', 'Teeth')
        if hair: parts['hair'] = add('hair', hair, 'Hair')
        for c in clothes: parts[c] = add('clothes', c, 'Clothes')
    return dict(body=b, rig=rig, parts=parts, objs=[o for o in bpy.data.objects if o not in before])
def aim(rig, bone, d, twist=None):
    """point a pose bone's Y axis along world direction d; optional world vector for its Z axis"""
    pb = rig.pose.bones[bone]; bpy.context.view_layer.update(); M = rig.matrix_world.to_3x3().normalized(); cur = (M @ pb.matrix.to_3x3()).normalized(); d = Vector(d).normalized()
    if twist is None: new = cur.col[1].rotation_difference(d).to_matrix() @ cur
    else:
        z = Vector(twist); z = (z - d * z.dot(d)).normalized(); x = d.cross(z).normalized(); new = Matrix((x, d, z)).transposed()
    m = (M.inverted() @ new).to_4x4(); m.translation = pb.matrix.translation; pb.matrix = m; bpy.context.view_layer.update()
def wpos(rig, bone, tail=False):
    pb = rig.pose.bones[bone]; return rig.matrix_world @ (pb.tail if tail else pb.head)
def reach(rig, side, hand, pole):
    """two-bone analytic IK: wrist goes to world point `hand`, elbow bends toward pole"""
    bpy.context.view_layer.update(); s = wpos(rig, 'upperarm01.' + side); e = wpos(rig, 'lowerarm01.' + side); w = wpos(rig, 'wrist.' + side); a, b = (e - s).length, (w - e).length
    v = Vector(hand) - s; L = min(v.length, (a + b) * .995); v.normalize(); x = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - x * x)); p = Vector(pole); p = (p - v * p.dot(v)).normalized()
    el = s + v * x + p * h; aim(rig, 'upperarm01.' + side, el - s); aim(rig, 'lowerarm01.' + side, Vector(hand) - wpos(rig, 'lowerarm01.' + side))
def curl(rig, side, amt, thumb=.4, ax=0):
    for f in range(1, 6):
        for k in range(1, 4):
            pb = rig.pose.bones[f'finger{f}-{k}.{side}']; pb.rotation_mode = 'XYZ'; e = [0, 0, 0]; e[ax] = (amt if f > 1 else thumb) * (1 if k > 1 else .8); pb.rotation_euler = e
def hand(rig, side, d, palm):
    """orient the hand: fingers toward d, palm facing `palm` (world vectors)"""
    bpy.context.view_layer.update(); M = rig.matrix_world.to_3x3().normalized(); pb = rig.pose.bones['wrist.' + side]
    cur = (M @ pb.matrix.to_3x3()).normalized(); n = (M @ rig.pose.bones['finger3-1.' + side].matrix.to_3x3()).normalized().col[2]
    def fr(y, z): y = Vector(y).normalized(); z = Vector(z); z = (z - y * z.dot(y)).normalized(); return Matrix((y.cross(z), y, z)).transposed()
    R = fr(d, palm) @ fr(cur.col[1], n).transposed(); m = (M.inverted() @ R @ cur).to_4x4(); m.translation = pb.matrix.translation; pb.matrix = m; bpy.context.view_layer.update()
def recolor(o, top, bottom=None, zsplit=None):
    """replace printed clothing texture with plain woven fabric (no logos)"""
    def fab(n, c):
        N = NT(n); co = N.coord(); w = N.n('ShaderNodeTexWave', {'bands_direction': 'DIAGONAL'}, Scale=170., Vector=co).outputs[1]; f = N.noise(14, 5, co)
        b = N.n('ShaderNodeBsdfPrincipled', Base_Color=N.ramp(f, [(.3, tuple(x * .78 for x in c)), (.7, c)]), Roughness=.85, Sheen_Weight=.35, Normal=N.bump(N.math('ADD', N.math('MULTIPLY', w, .12), f), .35, .012)); N.surf(b.outputs[0]); return N.m
    o.data.materials.clear(); o.data.materials.append(fab('top', top))
    if bottom:
        o.data.materials.append(fab('bot', bottom)); vs = o.data.vertices
        for p in o.data.polygons: p.material_index = int(sum(vs[i].co.z for i in p.vertices) / len(p.vertices) < zsplit)
def darken(o, c, rough=.38):
    for m in o.data.materials:
        t = m.node_tree
        for n in [n for n in t.nodes if n.type == 'BSDF_PRINCIPLED']:
            s = n.inputs['Base Color']
            if s.is_linked:
                fr = s.links[0].from_socket; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; t.links.new(fr, x.inputs[6]); x.inputs[7].default_value = (*c, 1); t.links.new(x.outputs[2], s)
            else: s.default_value = (*c, 1)
            if rough: n.inputs['Roughness'].default_value = rough
