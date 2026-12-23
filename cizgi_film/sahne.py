"""YEM - 10 saniyelik 3B cizgi film. Tum modeller, isik ve animasyon kodla uretilir (Blender/bpy + Cycles).
Kullanim: python3 sahne.py CIKTI_KLASORU KARELER [genislik] [ornek]   (KARELER: 1-240, 1-240:8 veya 5,60,100)"""
import bpy, sys, os, math, time
import numpy as np
from mathutils import Vector, Matrix
from skimage.measure import marching_cubes
rng = np.random.default_rng(7)
TAU = 2*math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
col = scn.collection

# ---------------------------------------------------------------- yardimcilar
def link(o, parent=None):
    col.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, parent=None): return link(bpy.data.objects.new(name, None), parent)
def mesh(name, v, f, mat=None, parent=None, smooth=True):
    m = bpy.data.meshes.new(name); m.from_pydata([tuple(p) for p in v], [], [tuple(int(i) for i in q) for q in f])
    if smooth: m.shade_smooth()
    if mat: m.materials.append(mat)
    return link(bpy.data.objects.new(name, m), parent)
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
class N:
    """kisa dugum kurucu"""
    def __init__(s, tree): s.t = tree
    def __call__(s, typ, props=None, **inp):
        n = s.t.nodes.new(typ)
        for k, v in (props or {}).items(): setattr(n, k, v)
        for k, v in inp.items():
            key = int(k[1:]) if k[0] == 'i' and k[1:].isdigit() else k.replace('_', ' ')
            s.set(n, key, v)
        return n
    def set(s, n, key, v):
        if hasattr(v, 'is_output'): s.t.links.new(v, n.inputs[key])
        else: n.inputs[key].default_value = v
    def ramp(s, fac, stops):
        n = s.t.nodes.new('ShaderNodeValToRGB'); s.t.links.new(fac, n.inputs[0]); e = n.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for x, (p, c) in zip(e, stops): x.position = p; x.color = lin(c) if isinstance(c, str) else c
        return n.outputs[0]
    def math(s, op, a, b=0.0, clamp=False):
        n = s.t.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        s.set(n, 0, a); s.set(n, 1, b); return n.outputs[0]
def newmat(name):
    m = bpy.data.materials.new(name)
    if m.node_tree is None: m.use_nodes = True
    m.node_tree.nodes.clear(); n = N(m.node_tree)
    return m, n, n('ShaderNodeOutputMaterial')
def pbr(name, color, rough=.5, **k):
    m, n, o = newmat(name)
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough)
    n.set(b, 'Base Color', lin(color) if isinstance(color, str) else color)
    for kk, v in k.items(): n.set(b, kk.replace('_', ' '), lin(v) if isinstance(v, str) else v)
    n.set(o, 0, b.outputs[0]); return m
def glow(name, color, s):
    m, n, o = newmat(name); e = n('ShaderNodeEmission', Color=lin(color), Strength=s); n.set(o, 0, e.outputs[0]); m['e'] = 1
    return m
def setglow(m, s):
    for n in m.node_tree.nodes:
        if n.type == 'EMISSION': n.inputs['Strength'].default_value = s

# SDF modelleme
def smin(a, b, k):
    h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
def ell(P, c, r):
    r = np.array(r); q = (P-np.array(c))/r; k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q/r, axis=-1)
    return k0*(k0-1)/np.maximum(k1, 1e-6)
def cone(P, a, b, r1, r2):
    a, b = np.array(a), np.array(b); ab = b-a; t = np.clip(((P-a)@ab)/(ab@ab), 0, 1)
    return np.linalg.norm(P-a-t[..., None]*ab, axis=-1)-(r1+(r2-r1)*t)
def sdf(name, fn, lo, hi, res, mat, parent=None):
    ax = [np.arange(l, h, res) for l, h in zip(lo, hi)]
    P = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
    v, f, _, _ = marching_cubes(fn(P).astype(np.float32), 0, spacing=(res,)*3)
    return mesh(name, v+np.array(lo), f, mat, parent)
def sphere(name, r, mat, parent=None, loc=(0, 0, 0), seg=48, scale=None, noise=None):
    v, f = [], []; ri = seg//2
    for i in range(ri+1):
        th = math.pi*i/ri
        for j in range(seg):
            a = TAU*j/seg; v.append((r*math.sin(th)*math.cos(a), r*math.sin(th)*math.sin(a), r*math.cos(th)))
    for i in range(ri):
        for j in range(seg): f.append((i*seg+j, (i+1)*seg+j, (i+1)*seg+(j+1) % seg, i*seg+(j+1) % seg))
    v = np.array(v)
    if noise: v = noise(v)
    o = mesh(name, v, f, mat, parent); o.location = loc
    if scale: o.scale = scale
    return o
def tube(name, pts, r, mat, parent=None, cyc=False):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = cyc; s.use_smooth = True
    c.materials.append(mat); o = link(bpy.data.objects.new(name, c), parent); settube(o, pts, r); return o
def settube(o, pts, r):
    pts = np.asarray(pts, float); n = len(pts); r = np.broadcast_to(r, n)
    s = o.data.splines[0]
    s.points.foreach_set('co', np.c_[pts, np.ones(n)].ravel()); s.points.foreach_set('radius', np.array(r, float)); o.data.update_tag()
def bez(p, n=24):
    t = np.linspace(0, 1, n)[:, None]; a, b, c, d = [np.array(q, float) for q in p]
    return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def fur(o, n, length, rad, colf, keep=None, comb=(0, .5, -.6), lenf=None, mat=None, parent=None):
    m = o.data; m.calc_loop_triangles()
    V = np.empty(len(m.vertices)*3); m.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
    NN = np.empty(len(V)*3); m.vertices.foreach_get('normal', NN); NN = NN.reshape(-1, 3)
    T = np.empty(len(m.loop_triangles)*3, int); m.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3)
    A = np.linalg.norm(np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]), axis=1)
    t = rng.choice(len(T), n, p=A/A.sum()); w = rng.dirichlet((1, 1, 1), n)[..., None]
    P = (V[T[t]]*w).sum(1); Nn = (NN[T[t]]*w).sum(1)
    if keep is not None:
        k = keep(P, Nn); P, Nn = P[k], Nn[k]; n = len(P)
    g = np.broadcast_to(np.array(comb, float), P.shape); g = g-(g*Nn).sum(1, keepdims=True)*Nn
    d = Nn*.55+g+rng.normal(0, .22, P.shape); d /= np.linalg.norm(d, axis=1, keepdims=True)
    L = (length*rng.uniform(.65, 1.25, n)*(lenf(P) if lenf else 1))[:, None]
    q = np.stack([P-Nn*.004, P+(Nn*.5+d*.5)*L*.36, P+(Nn*.25+d*.75)*L*.7, P+d*L-Nn*L*.08], 1)
    c = bpy.data.hair_curves.new(o.name+'_f'); c.add_curves([4]*n)
    c.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel())
    ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT')
    ra.data.foreach_set('value', np.tile(np.array([1, .9, .6, .08], np.float32)*rad, n))
    C = np.clip(colf(P)*rng.uniform(.82, 1.15, (n, 1)), 0, 1)
    a = c.attributes.new('col', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[C, np.ones(n)].astype(np.float32).ravel())
    c.materials.append(mat); h = link(bpy.data.objects.new(o.name+'_fur', c), parent or o); return h
def rgb(h): return np.array(lin(h)[:3])
def mixc(a, b, t): t = np.clip(t, 0, 1)[:, None]; return a*(1-t)+b*t
def sst(a, b, x): x = np.clip((x-a)/(b-a), 0, 1); return x*x*(3-2*x)

# ---------------------------------------------------------------- malzemeler
m_fur, n, o = newmat('fur'); at = n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY'))
b = n('ShaderNodeBsdfPrincipled', Roughness=.55); n.set(b, 'Base Color', at.outputs[0]); n.set(b, 'Sheen Weight', .3); n.set(o, 0, b.outputs[0])
m_suit = pbr('suit', '#f4f1ea', .55, Sheen_Weight=.35, Coat_Weight=.1)
m_trim = pbr('trim', '#ff6a3d', .35, Coat_Weight=.5)
m_teal = pbr('teal', '#25b8b0', .35, Coat_Weight=.5)
m_metal = pbr('metal', '#d9dde6', .22, Metallic=1.0)
m_skin = pbr('skin', '#ee8a35', .7); m_earin = pbr('earin', '#ffb0a0', .6)
m_nose = pbr('nose', '#ff7d8c', .25, Coat_Weight=.8)
m_line = pbr('mouthline', '#3a1a1e', .6); m_mouth = pbr('mouth', '#6b1426', .5); m_tongue = pbr('tongue', '#ff7f8f', .35, Coat_Weight=.5)
m_whisk = pbr('whisk', '#ffffff', .4, Emission_Color='#ffffff', Emission_Strength=.15)
m_wood = pbr('wood', '#8a4f2a', .5, Coat_Weight=.4)
m_string = pbr('string', '#ffffff', .5, Emission_Color='#ffe9b0', Emission_Strength=.5)
m_star = glow('star', '#ffc23a', 7); m_starbg = glow('starbg', '#dfe8ff', 5); m_jar = glow('jarstar', '#ffd76a', 5)
m_hl = glow('hl', '#ffffff', 2.2)
m_glass, n, o = newmat('glass'); lw = n('ShaderNodeLayerWeight', Blend=.18)
g = n('ShaderNodeBsdfGlossy', Roughness=.02); t = n('ShaderNodeBsdfTransparent')
f = n.math('MULTIPLY', lw.outputs[0], .55); mx = n('ShaderNodeMixShader', i0=f, i1=t.outputs[0], i2=g.outputs[0]); n.set(o, 0, mx.outputs[0])

def eyemat(name, stops, rim):
    """goz: nesne koordinatinda -Y eksenine aciya gore gozbebegi/iris/ak. 'pupil' degeri animasyonla degisir"""
    m, n, o = newmat(name); tc = n('ShaderNodeTexCoord'); v = n('ShaderNodeVectorMath', dict(operation='NORMALIZE'), i0=tc.outputs[3])
    s = n('ShaderNodeSeparateXYZ', i0=v.outputs[0])
    ang = n.math('DIVIDE', n.math('ARCCOSINE', n.math('MULTIPLY', s.outputs[1], -1.0)), math.pi/2)
    pv = n('ShaderNodeValue'); pv.name = 'pupil'; pv.outputs[0].default_value = .4
    ir = n('ShaderNodeValue'); ir.name = 'iris'; ir.outputs[0].default_value = .72
    pm = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=ang, i1=n.math('SUBTRACT', pv.outputs[0], .03), i2=n.math('ADD', pv.outputs[0], .03))
    im = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=ang, i1=n.math('SUBTRACT', ir.outputs[0], .05), i2=n.math('ADD', ir.outputs[0], .03))
    zf = n.math('MULTIPLY_ADD', s.outputs[2], -.8); zf.node.inputs[2].default_value = .5
    icol = n.ramp(zf, stops)
    c1 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(c1, 0, pm.outputs[0]); n.set(c1, 6, (.004, .004, .012, 1)); n.set(c1, 7, icol)
    c2 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(c2, 0, im.outputs[0]); n.set(c2, 6, c1.outputs[2]); n.set(c2, 7, lin(rim))
    b = n('ShaderNodeBsdfPrincipled', Roughness=.12, i0=c2.outputs[2]); n.set(b, 'Coat Weight', 1.0)
    n.set(b, 'Emission Color', c2.outputs[2]); n.set(b, 'Emission Strength', .18); b.name = 'B'; n.set(o, 0, b.outputs[0]); return m
m_eye = eyemat('eye', [(0, '#0d7f5e'), (.45, '#35d07c'), (1, '#d8ff7a')], '#fbfbf4')
m_feye = eyemat('feye', [(0, '#e0561f'), (.5, '#ffb52e'), (1, '#fff07a')], '#fff6df')

# ---------------------------------------------------------------- gezegen
def pn(v, s=0.0):  # ucuz puruz
    x, y, z = v.T; return (np.sin(x*3.1+s)*np.cos(y*2.7+s*2)+np.sin(z*3.7+1.3*s)*np.cos(x*2.3-s)+.5*np.sin(x*6.1+y*5.3+s)*np.cos(z*5.9))
craters = [(np.array(c)/np.linalg.norm(c), r) for c, r in [((-.55, -.8, .1), .30), ((.62, -.75, -.25), .24), ((.1, -.85, -.62), .2), ((-.85, -.3, .55), .16), ((.8, -.35, .5), .17), ((-.3, -.7, -.8), .13)]]
def pdisp(v):
    d = v/np.linalg.norm(v, axis=1, keepdims=True); h = .022*pn(d)
    for c, r in craters:
        a = np.arccos(np.clip(d@c, -1, 1))/r; h += np.where(a < 1.45, .055*(np.minimum(a*a, 1)-1)+.035*np.exp(-((a-1.05)/.2)**2), 0)
    return d*(1+h)[:, None]
m_moss = pbr('moss', '#3f9a5a', .9)
planet = sphere('planet', 1, m_moss, seg=200, noise=pdisp)
def crat(P):
    d = P/np.linalg.norm(P, axis=1, keepdims=True); return np.min([np.arccos(np.clip(d@c, -1, 1))/r for c, r in craters], 0)
def gcol(P): return mixc(mixc(rgb('#1d8f7c'), rgb('#8be05a'), sst(-.7, 1., P[:, 2]+.25*pn(P*1.6))), rgb('#ff8fc0'), sst(.55, 1.3, pn(P*1.9, 2.))*.8)
fur(planet, 90000, .075, .0042, gcol, keep=lambda P, Nn: (crat(P) > .95) & ((P[:, 2] < .93) | (np.hypot(P[:, 0], P[:, 1]) > .12)), comb=(.15, 0, -.35), mat=m_fur)
m_crat = pbr('crat', '#c9a9e8', .85)
for c, r in craters:   # krater tabani
    u = np.cross(c, (0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(c, u); V, F = [], []
    for i in range(7):
        for j in range(40):
            a = r*.95*i/6; V.append((c*math.cos(a)+(u*math.cos(TAU*j/40)+w*math.sin(TAU*j/40))*math.sin(a)))
    V = pdisp(np.array(V))*1.004
    for i in range(6):
        for j in range(40): F.append((i*40+j, i*40+(j+1) % 40, (i+1)*40+(j+1) % 40, (i+1)*40+j))
    mesh('crf', V, F, m_crat)
def onplanet(d, h=0.):
    d = np.array(d, float); d /= np.linalg.norm(d); return pdisp(d[None])[0]+d*h, Vector(d).to_track_quat('Z', 'Y')
# isildayan mantarlar ve cicekler
m_cap = pbr('cap', '#ff5fa2', .3, Coat_Weight=.6, Emission_Color='#ff3d9a', Emission_Strength=.7); m_cap2 = pbr('cap2', '#4fd8ff', .3, Coat_Weight=.6, Emission_Color='#19b8ff', Emission_Strength=.8)
m_stem = pbr('stem', '#fff0dc', .6)
for i, (d, s) in enumerate([((-.62, -.42, .75), 1.), ((-.78, -.30, .62), .65), ((-.52, -.62, .66), .55), ((.88, -.3, .1), .8), ((.80, -.5, .02), .5), ((-.95, -.25, -.1), .8), ((-.2, -.98, .1), .6), ((-.32, -.95, .16), .4), ((.35, -.6, -.75), .7)]):
    p, q = onplanet(d); e = empty('mush'); e.location = p; e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = q; e.scale = (s,)*3
    tube('st', [(0, 0, -.02), (.01, 0, .08), (0, 0, .17)], [.035, .024, .022], m_stem, e)
    c = sphere('cp', .095, (m_cap, m_cap2)[i % 2], e, (0, 0, .16), 32, (1, 1, .72), noise=lambda v: np.c_[v[:, :2], np.where(v[:, 2] < 0, v[:, 2]*.15, v[:, 2])])
    for k in range(6):
        a = k*TAU/6+.4; sphere('dot', .014, m_stem, e, (.064*math.cos(a), .064*math.sin(a), .16+.045), 12)
m_petal = pbr('petal', '#ffffff', .6); m_yel = pbr('yel', '#ffc52e', .5)
for k in range(26):
    d = rng.normal(0, 1, 3); d[1] = -abs(d[1])*.9-.1
    d /= np.linalg.norm(d)
    if crat(d[None])[0] < 1.35 or d[2] > .9: continue
    p, q = onplanet(d, .055); e = empty('fl'); e.location = p; e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = q; e.scale = (rng.uniform(.7, 1.2),)*3
    sphere('c', .014, m_yel, e, seg=12)
    for j in range(5): sphere('p', .017, m_petal, e, (.024*math.cos(j*TAU/5), .024*math.sin(j*TAU/5), 0), 10, (1, 1, .4))

# ---------------------------------------------------------------- yildiz
def starmesh(name, R, mat, parent=None, depth=.42):
    def fn(P):
        x, z = P[..., 0]/R, P[..., 2]/R; a = np.arctan2(x, z); r = np.hypot(x, z); s = np.pi/5
        a = np.abs((a+s) % (2*s)-s); px, pz = r*np.sin(a), r*np.cos(a)
        A = np.array([0, .82]); B = np.array([.47*np.sin(s), .47*np.cos(s)]); e = B-A
        nrm = np.array([-e[1], e[0]]); nrm = nrm/np.linalg.norm(nrm); nrm = nrm if nrm@A > 0 else -nrm
        d2 = (px-A[0])*nrm[0]+(pz-A[1])*nrm[1]
        w = np.sqrt(np.maximum(d2+.28, 0)**2+(P[..., 1]/R/depth*.38)**2)-.40
        return np.where(d2 < -.28, np.abs(P[..., 1]/R/depth*.38)-.40, w)*R
    return sdf(name, fn, (-R*1.2, -R*.8, -R*1.2), (R*1.2, R*.8, R*1.2), R/22, mat, parent)
star = empty('star'); starmesh('starm', .24, m_star, star)
sl = bpy.data.lights.new('starL', 'POINT'); sl.color = (1, .62, .2); sl.shadow_soft_size = .2; starL = link(bpy.data.objects.new('starL', sl), star)
for x in (-.05, .05): sphere('se', .02, m_line, star, (x, -.115, .02), 16, (1, .5, 1.5))
tube('sm', [(-.035, -.118, -.03), (-.015, -.121, -.045), (.015, -.121, -.045), (.035, -.118, -.03)], .006, m_line, star)
# kavanozda yakalanmis yildizlar
p, q = onplanet((.55, -.38, .8)); jar = empty('jar'); jar.location = p; jar.rotation_mode = 'QUATERNION'; jar.rotation_quaternion = q
sphere('jg', .13, m_glass, jar, (0, 0, .15), 40, (1, 1, 1.15)); tube('jl', [(0, 0, .275), (0, 0, .315)], .085, m_trim, jar)
jst = []
for d in [(-.04, -.02, .1), (.045, .01, .16), (-.02, .02, .21)]:
    e = empty('js', jar); e.location = d; starmesh('jsm', .05, m_jar, e); jst.append(e)
jl = bpy.data.lights.new('jl', 'POINT'); jl.color = (1, .7, .3); jl.shadow_soft_size = .08; jL = link(bpy.data.objects.new('jL', jl), jar); jL.location = (0, 0, .15)

# ---------------------------------------------------------------- kedi
cat = empty('cat'); cat.location = (0, 0, .97); torso = empty('torso', cat)
def body(P):
    d = smin(ell(P, (0, 0, .24), (.235, .21, .24)), ell(P, (0, .01, .42), (.17, .15, .16)), .08)
    for s in (-1, 1):
        d = smin(d, cone(P, (s*.12, -.06, .12), (s*.17, -.33, .10), .105, .088), .05)
    return d
sdf('body', body, (-.4, -.55, -.05), (.4, .35, .66), .013, m_suit, torso)
for s in (-1, 1):
    sdf('boot', lambda P: smin(ell(P, (s*.18, -.41, .16), (.088, .075, .125)), ell(P, (s*.18, -.37, .09), (.085, .1, .08)), .04), (s*.18-.2, -.6, -.05), (s*.18+.2, -.2, .4), .012, m_trim, torso)
    for k, (dx, dz) in enumerate([(-.035, .245), (0, .258), (.035, .245)]): sphere('toe', .015, m_suit, torso, (s*.18+dx, -.475, dz-.03), 12)
tube('collar', [(.185*math.cos(a), .185*math.sin(a), .535) for a in np.linspace(0, TAU, 48, False)], .032, m_metal, torso, True)
tube('belt', [(.232*math.cos(a), .213*math.sin(a), .2) for a in np.linspace(0, TAU, 48, False)], .018, m_teal, torso, True)
sphere('btn', .035, m_teal, torso, (-.055, -.185, .36), 20, (1, .5, 1)); sphere('btn2', .028, m_trim, torso, (.04, -.185, .355), 20, (1, .5, 1))
sdf('pack', lambda P: np.linalg.norm(np.maximum(np.abs(P-np.array([0, .25, .36]))-np.array([.13, .05, .15]), 0), axis=-1)-.05, (-.25, .08, .1), (.25, .42, .62), .013, m_teal, torso)
armM = {s: tube('arm', [(0, 0, 0)]*14, .07, m_suit, torso) for s in (-1, 1)}
hand = {s: sphere('hand', .078, m_trim, torso, seg=32) for s in (-1, 1)}
thumb = {s: sphere('thumb', .035, m_trim, hand[s], (-s*.055, -.03, .045), 20) for s in (-1, 1)}
cuff = {s: sphere('cuff', .074, m_teal, torso, seg=32) for s in (-1, 1)}
tailT = tube('tail', [(0, 0, 0)]*30, .05, m_suit, torso)
neck = empty('neck', torso); neck.location = (0, 0, .53); head = empty('head', neck)   # bas yerel merkezi: (0,0,.29)
E_ = [(s*.135, -.205, .33) for s in (-1, 1)]; ER = .098
def skull(P):
    d = ell(P, (0, 0, .30), (.315, .265, .25))
    d = smin(d, ell(P, (-.16, -.05, .22), (.17, .17, .14)), .06); d = smin(d, ell(P, (.16, -.05, .22), (.17, .17, .14)), .06)
    for s in (-1, 1): d = smin(d, ell(P, (s*.05, -.235, .205), (.07, .062, .052)), .025)
    d = smin(d, ell(P, (0, -.2, .15), (.06, .055, .04)), .03)
    for e in E_: d = -smin(-d, np.linalg.norm(P-np.array(e), axis=-1)-ER*.97, .012)
    return d
skul = sdf('skull', skull, (-.42, -.36, -.02), (.42, .34, .62), .0125, m_skin, head)
OR, DK, CR = rgb('#f58a2b'), rgb('#b84a12'), rgb('#fff3de')
def hcol(P):
    x, y, z = P.T
    c = np.tile(OR, (len(P), 1))
    top = sst(.40, .47, z)*(np.abs(x) < .16); c = mixc(c, DK, top*sst(.1, .5, np.cos(x*62)))           # alin cizgileri
    sd = sst(.2, .25, np.abs(x)); c = mixc(c, DK, sd*sst(.2, .6, np.sin(z*46+y*6))*sst(-.24, -.12, y))      # yanak cizgileri
    mz = np.minimum(np.linalg.norm((P-np.array([0, -.25, .19]))/np.array([.15, .16, .085]), axis=1), np.linalg.norm((P-np.array([0, -.2, .1]))/np.array([.2, .2, .08]), axis=1))
    mz = np.minimum(mz, np.abs(x)/.03+sst(.42, .5, z)*5+ (y > 0)*9)
    return mixc(CR, c, sst(.85, 1.1, mz))
def hkeep(P, Nn):
    e = np.min([np.linalg.norm(P-np.array(q), axis=1) for q in E_], 0)
    return (e > ER*1.06) & (np.linalg.norm(P-np.array([0, -.297, .232]), axis=1) > .024)
fur(skul, 70000, .042, .0013, hcol, hkeep, (0, .75, -.25), lambda P: .45+.85*sst(-.28, -.05, P[:, 1])+.5*sst(.22, .3, np.abs(P[:, 0]))*(P[:, 2] < .3), m_fur)
ear = {}
for s in (-1, 1):
    ear[s] = empty('ear', head); ear[s].location = (s*.185, .01, .475)
    def efn(P):
        w = .105*(1-np.clip(P[..., 2]/.24, 0, 1)**1.3)+.012
        d = np.sqrt((P[..., 0]/w)**2+(P[..., 1]/(w*.5))**2)-1; d = np.maximum(d*w*.45, P[..., 2]-.225); d = np.maximum(d, -.06-P[..., 2])
        sc = np.sqrt((P[..., 0]/(w*.68))**2+((P[..., 1]+w*.72)/(w*.45))**2)-1
        return np.maximum(d, -np.maximum(sc*w*.4, np.maximum(P[..., 2]-.17, .0-P[..., 2])))
    eo = sdf('earm', efn, (-.17, -.12, -.08), (.17, .12, .26), .008, m_earin, ear[s])
    fur(eo, 9000, .03, .0012, lambda P: mixc(np.tile(OR, (len(P), 1)), DK, sst(.12, .2, P[:, 2])), lambda P, Nn: Nn[:, 1] > -.35, (0, .1, .7), mat=m_fur)
    fur(eo, 900, .07, .0012, lambda P: np.tile(CR, (len(P), 1)), lambda P, Nn: (Nn[:, 1] < -.3) & (P[:, 2] < .08) & (P[:, 1] > -.06), (0, -.4, .8), mat=m_fur)
eye, lid, lidb = {}, {}, {}
def halfsphere(name, r, mat, parent):
    v, f = [], []
    for i in range(17):
        for j in range(40):
            th = math.pi/2*i/16; a = TAU*j/40; v.append((r*math.sin(th)*math.cos(a), r*math.sin(th)*math.sin(a), r*math.cos(th)))
    for i in range(16):
        for j in range(40): f.append((i*40+j, (i+1)*40+j, (i+1)*40+(j+1) % 40, i*40+(j+1) % 40))
    return mesh(name, v, f, mat, parent)
m_lid = pbr('lid', '#e67a22', .75, Sheen_Weight=.5)
for s, e in zip((-1, 1), E_):
    eye[s] = sphere('eye', ER, m_eye, head, e, 64)
    sphere('hl', .019, m_hl, head, (e[0]-.034, e[1]-ER*.90, e[2]+.042), 20, (1, .45, 1.15)).name = 'hl'; sphere('hl2', .009, m_hl, head, (e[0]+.036, e[1]-ER*.92, e[2]-.032), 14, (1, .5, 1))
    lid[s] = halfsphere('lid', ER*1.045, m_lid, head); lid[s].location = e
    lidb[s] = halfsphere('lidb', ER*1.04, m_lid, head); lidb[s].location = e
hls = [o for o in bpy.data.objects if o.name.startswith('hl')]
sphere('nose', .027, m_nose, head, (0, -.302, .238), 28, (1.15, .7, .75))
smile = tube('smile', [(0, 0, 0)]*21, .0062, m_line, head)
mouth = sphere('mouth', 1, m_mouth, head, (0, -.262, .165), 40); tong = sphere('tongue', 1, m_tongue, head, (0, -.275, .14), 32)
for s in (-1, 1):
    for k in range(3): tube('wh', bez([(s*.085, -.27, .205-.014*k), (s*.17, -.32, .215-.02*k), (s*.25, -.30, .215-.035*k), (s*.33, -.24, .20-.055*k)], 12), np.linspace(.0026, .0007, 12), m_whisk, head)
helmet = sphere('helmet', .475, m_glass, torso, (0, 0, .875), 96)
rod = tube('rod', [(0, 0, 0)]*24, .02, m_wood); reel = sphere('reel', .045, m_metal, None, seg=24)
line = tube('line', [(0, 0, 0)]*24, .005, m_string)

# ---------------------------------------------------------------- bulut denizi
def rampmat(name, stops, z0, z1, em=0., rough=1.):
    m, n, o = newmat(name); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0])
    f = n('ShaderNodeMapRange', i0=s.outputs[2], i1=z0, i2=z1); c = n.ramp(f.outputs[0], stops)
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=c); n.set(b, 'Sheen Weight', .5); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', em); b.name = 'B'; n.set(o, 0, b.outputs[0]); return m
m_cloud = rampmat('cloud', [(0, '#2a1a6b'), (.45, '#8a3fb8'), (.8, '#ff86b8'), (1, '#ffd2c2')], -5.2, -1.6, .10)
def puffs(name, C, R, res, mat):
    lo, hi = (C-R[:, None]).min(0)-.3, (C+R[:, None]).max(0)+.3
    ax = [np.arange(l, h, res) for l, h in zip(lo, hi)]; X = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32)
    D = np.full(X.shape[:3], 9., np.float32)
    for c, r in zip(C, R):   # yalniz yakin bolge
        sl_ = tuple(slice(max(0, int((c[i]-r-.6-lo[i])/res)), int((c[i]+r+.6-lo[i])/res)+2) for i in range(3))
        D[sl_] = smin(D[sl_], np.linalg.norm(X[sl_]-c, axis=-1)-r, .16)
    x, y, z = X[..., 0], X[..., 1], X[..., 2]
    D += .05*np.sin(x*5.1+np.sin(z*4))*np.sin(y*4.7+1)*np.sin(z*5.3)+.022*np.sin(x*11+y*3)*np.sin(y*10.3)*np.sin(z*12.1+x*4)
    v, f, _, _ = marching_cubes(D, 0, spacing=(res,)*3); return mesh(name, v+lo, f, mat)
C, R = [], []
for i in range(420):
    y = rng.uniform(-4.5, 17); hw = 3+.45*(y+6); x = rng.uniform(-hw, hw)
    r = rng.uniform(.5, 1.05)*(1+.035*max(y, 0)); z = -4.0+rng.uniform(-.3, .5)+.10*max(0, y-2)+.5*math.exp(-(abs(x)-2.8)**2) - (1.2 if y < -2 else 0)
    C.append((x, y, z)); R.append(r)
puffs('cloud', np.array(C), np.array(R), .11, m_cloud)
pf = []   # balik cikarken savrulan bulut topaklari
for k in range(3):
    c = rng.normal(0, .55, (9, 3))*np.array([1, .8, .7]); pf.append(puffs('pf', c, rng.uniform(.35, .75, 9), .09, m_cloud))
burst = []
for k in range(22):
    o = link(bpy.data.objects.new('b', pf[k % 3].data)); burst.append((o, rng.uniform(0, TAU), rng.uniform(.6, 1.2), rng.uniform(.8, 1.7), rng.uniform(0, 14)))
for o in pf: o.hide_render = True

# ---------------------------------------------------------------- gokyuzu, yildizlar, "kaburgalar"
w = bpy.data.worlds.new('w'); scn.world = w
if w.node_tree is None: w.use_nodes = True
w.node_tree.nodes.clear(); n = N(w.node_tree); o = n('ShaderNodeOutputWorld'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[0])
c = n.ramp(n.math('MULTIPLY_ADD', s.outputs[2], .9), [(0, '#ff7eb0'), (.36, '#8a3cc0'), (.55, '#2f1c86'), (.78, '#0f0f4a'), (1, '#070a2c')]); w.node_tree.nodes[-2].inputs[2].default_value = .40
nz = n('ShaderNodeTexNoise', Vector=tc.outputs[0], Scale=2.4, Detail=5.0, Distortion=1.2); nc = n.ramp(nz.outputs[0], [(.45, '#000000'), (.62, '#23307f'), (.8, '#d24fb0')])
ad = n('ShaderNodeMix', dict(data_type='RGBA', blend_type='ADD'), i0=.55, i6=c, i7=nc); bg = n('ShaderNodeBackground', i0=ad.outputs[2]); bg.name = 'BG'; n.set(o, 0, bg.outputs[0])
stars = []; sm = starmesh('bgs', 1, m_starbg); sm.hide_render = True; ssp = sphere('bgp', .55, m_starbg, seg=16); ssp.hide_render = True
for k in range(330):
    y = 42.; x = rng.uniform(-17, 17); z = rng.uniform(-9, 27); big = rng.random() < .16
    e = link(bpy.data.objects.new('S', (sm if big else ssp).data)); e.location = (x, y, z); e.rotation_euler = (0, rng.uniform(0, 1), 0)
    stars.append((e, (.24 if big else .085)*rng.uniform(.6, 1.3), rng.uniform(0, 1), rng.uniform(0, TAU)))
m_rib, n, o = newmat('rib'); lw = n('ShaderNodeLayerWeight', Blend=.4); e = n('ShaderNodeEmission', Strength=.5)
n.set(e, 0, n.ramp(lw.outputs[1], [(0, '#4a2a9e'), (.6, '#7d46c9'), (1, '#ff8ad0')])); n.set(o, 0, e.outputs[0])
for k in range(5):   # mide duvari: ilk bakista nebula sanilir
    y = 19+4.6*k; W, H = 7.4+.7*k, 12.5+1.1*k
    a = np.linspace(-.35, math.pi+.35, 60); tube('rib', np.c_[W*np.cos(a), np.full(60, y), -2+H*np.sin(a)], .30+.22*np.sin(np.clip(a, 0, math.pi)), m_rib)

# ---------------------------------------------------------------- balik
R0 = 6.0; NA, NF, NB, NI = 128, 26, 26, 22; AA = np.linspace(0, TAU, NA, False); FS = np.array([1.06, 1.08, .97])*R0
def ring(op):
    x = (.62+.02*op)*np.cos(AA); z = (1-op)*(-.12+.02*np.sin(AA)+.17*np.cos(AA)**2)+op*(-.10+.50*np.sin(AA)+.02*np.cos(AA)**2); return x, z
def fishgeo(op, cav=None):
    x, z = ring(op); d0 = np.c_[x, -np.sqrt(np.maximum(1-x*x-z*z, .02)), z]
    jaw = np.clip(-np.sin(AA), 0, 1)*op
    de = np.c_[np.cos(AA), np.zeros(NA), np.sin(AA)]; rows = []
    om = np.arccos(np.clip((d0*de).sum(1), -1, 1))[:, None]; so = np.maximum(np.sin(om), 1e-4)
    for i in range(NF):
        t = i/(NF); p = (np.sin((1-t)*om)*d0+np.sin(t*om)*de)/so*FS
        p[:, 1] -= jaw*(1-t)**2*1.3; p += (1-t)**10*d0*.35*FS/R0; rows.append(p)
    for i in range(NB+1):
        t = i/NB*math.pi/2*.97; k = math.cos(t)**.85; p = np.c_[de[:, 0]*k, np.full(NA, math.sin(t)*1.35), de[:, 2]*k]*FS; rows.append(p)
    outer = np.array(rows); r0 = outer[0]; inn = []
    for i in range(NI):
        u = i/(NI-1); k = (1-u**2.4)**.5*(1+.30*math.sin(math.pi*min(1, u*1.25))) if u < 1 else 0.
        q = r0
        if cav is not None: w_ = min(1, u/.14); w_ = w_*w_*(3-2*w_); q = r0*(1-w_)+cav*w_   # agiz kapanirken bosluk sismis kalir
        c_ = q[:, 2].mean(); p = q.copy(); p[:, 0] *= k; p[:, 2] = c_+(q[:, 2]-c_)*k; p[:, 1] = q[:, 1]*(1-u)+u*R0*.95; inn.append(p)
    return outer, np.array(inn), r0, d0
m_fish, n, o = newmat('fish'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3])
nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.5, Detail=3.0)
h = n.math('ADD', n('ShaderNodeMapRange', i0=s.outputs[2], i1=-6., i2=6.).outputs[0], n.math('MULTIPLY', n.math('SUBTRACT', nz.outputs[0], .5), .5))
c = n.ramp(h, [(.05, '#ffb199'), (.28, '#e0608f'), (.48, '#5a3fae'), (.7, '#1c5fa8'), (.95, '#0f2f6e')])
vo = n('ShaderNodeTexVoronoi', Vector=tc.outputs[3], Scale=.95); sp = n.ramp(vo.outputs[0], [(.12, '#ffffff'), (.2, '#000000')])
mk = n('ShaderNodeMapRange', i0=h, i1=.45, i2=.65); se = n.math('MULTIPLY', sp, mk.outputs[0])
bp = n('ShaderNodeBump', Strength=.35, Distance=.12, Height=n('ShaderNodeTexVoronoi', Vector=tc.outputs[3], Scale=3.2).outputs[0])
b = n('ShaderNodeBsdfPrincipled', Roughness=.38, i0=c); n.set(b, 'Coat Weight', .5); n.set(b, 'Coat Roughness', .2); n.set(b, 'Normal', bp.outputs[0]); n.set(b, 'Emission Color', lin('#37f0e0')); n.set(b, 'Emission Strength', n.math('MULTIPLY', se, 2.6)); n.set(o, 0, b.outputs[0])
m_in, n, o = newmat('inside'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3])
nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.55, Detail=5.0, Distortion=1.0); c = n.ramp(nz.outputs[0], [(.3, '#0a0630'), (.5, '#34128a'), (.64, '#b02a9c'), (.78, '#ff8a6a')])
vo = n('ShaderNodeTexVoronoi', Vector=tc.outputs[3], Scale=2.3); sp = n.ramp(vo.outputs[0], [(.05, '#ffffff'), (.09, '#000000')])
dp = n('ShaderNodeMapRange', i0=s.outputs[1], i1=-5., i2=1.); ec = n('ShaderNodeMix', dict(data_type='RGBA', blend_type='ADD'), i0=1.0, i6=c, i7=sp)
b = n('ShaderNodeBsdfPrincipled', Roughness=.35, i0=lin('#8a2456')); n.set(b, 'Emission Color', ec.outputs[2]); gv = n('ShaderNodeValue'); gv.name = 'G'; gv.outputs[0].default_value = 1.
n.set(b, 'Emission Strength', n.math('MULTIPLY', dp.outputs[0], gv.outputs[0])); n.set(o, 0, b.outputs[0])
m_lip = pbr('lip', '#ff6f8d', .28, Coat_Weight=.7); m_tooth = pbr('tooth', '#fff8e6', .22, Coat_Weight=.8, Subsurface_Weight=.0)
fish = empty('fish')
def grid(nr, off=0): return [(off+i*NA+j, off+i*NA+(j+1) % NA, off+(i+1)*NA+(j+1) % NA, off+(i+1)*NA+j) for i in range(nr-1) for j in range(NA)]
ou, inn, r0, d0 = fishgeo(0.); CAV = fishgeo(.95)[2]
f_out = mesh('fout', ou.reshape(-1, 3), grid(len(ou)), m_fish, fish); f_in = mesh('fin', inn.reshape(-1, 3), grid(NI), m_in, fish)
f_lip = tube('flip', r0, .26, m_lip, fish, True)
teeth = []
for sgn, cnt in ((1, 14), (-1, 12)):
    for k in range(cnt):
        u = (k+.5)/cnt; a = (.10+u*.80)*math.pi*sgn; teeth.append((int(round((a % TAU)/TAU*NA)) % NA, sgn, rng.uniform(.75, 1.25)*(1.25 if k % 3 == 1 else .85)))
def toothgeo(r0):
    V = []
    for i, sgn, L in teeth:
        p = r0[i]+np.array([0, -.10-(.10 if sgn < 0 else 0), 0]); w = .27*(.8+.2*L)
        ax = np.array([-p[0]*.03, -.10, -sgn]); ax /= np.linalg.norm(ax)
        for q in range(7):
            t = q/6; rr = w*(1-t**1.7)**.8*(1 if q else .8); c = p+ax*(t*L*1.35)+np.array([0, .18*t*t, 0])
            for j in range(12): V.append(c+np.array([math.cos(j*TAU/12)*rr, math.sin(j*TAU/12)*rr*.75, 0]))
    return np.array(V)
F = [(b_*84+q*12+j, b_*84+q*12+(j+1) % 12, b_*84+(q+1)*12+(j+1) % 12, b_*84+(q+1)*12+j) for b_ in range(len(teeth)) for q in range(6) for j in range(12)]
f_teeth = mesh('teeth', toothgeo(r0), F, m_tooth, fish)
ftong = sphere('ftong', 1, m_lip, fish, (0, -2, -2.6), 64, (2.3, 3.2, .7))
feye, flid = {}, {}
m_flid = pbr('flid', '#24509c', .4, Coat_Weight=.5)
for s in (-1, 1):
    d = np.array([s*.37, -.62, .62]); d /= np.linalg.norm(d); e = empty('fe', fish); e.location = d*FS*.93; e.rotation_euler = (0, 0, s*.18)
    feye[s] = sphere('feye', 1.25, m_feye, e, seg=80); flid[s] = halfsphere('flid', 1.33, m_flid, e)
    sphere('fhl', .2, m_hl, e, (-.42, -1.10, .5), 24, (1, .5, 1.1)); sphere('fhl2', .1, m_hl, e, (.42, -1.14, -.3), 16, (1, .5, 1))
def fan(name, L, W, parent):
    v, f = [], []; a_, b_ = 40, 16
    for i in range(a_+1):
        for j in range(b_+1):
            th = (i/a_-.5)*W; r = L*(.12+.88*j/b_)*(1+.07*math.cos(i/a_*TAU*7)*j/b_); v.append((r*math.cos(th), .16*math.cos(i/a_*TAU*7)*(1-.5*j/b_), r*math.sin(th)))
    for i in range(a_):
        for j in range(b_): f.append((i*(b_+1)+j, i*(b_+1)+j+1, (i+1)*(b_+1)+j+1, (i+1)*(b_+1)+j))
    o = mesh(name, v, f, m_finm, parent); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .12; return o
m_finm = pbr('finm', '#ff7f9c', .4, Coat_Weight=.4, Emission_Color='#ff4f8a', Emission_Strength=.25)
fin = {s: fan('finp', 4.2, 1.7, fish) for s in (-1, 1)}
for s in (-1, 1): fin[s].location = (s*5.7, .5, -.8)
dors = fan('dors', 3.6, 2.2, fish); dors.location = (0, 1.2, 5.0); dors.rotation_euler = (0, -math.pi/2, 0)
stalk = tube('stalk', [(0, 0, 0)]*40, .1, pbr('stalk', '#3d57b5', .35, Coat_Weight=.5, Emission_Color='#5a7bff', Emission_Strength=.25))

# ---------------------------------------------------------------- isiklar
def area(name, loc, tgt, size, power, color):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = color; o = link(bpy.data.objects.new(name, l))
    o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o['p'] = power; o.visible_camera = False; return o
L_all = [area('key', (-5, -7, 8), (0, 0, 1), 3.5, 620, (1, .86, .72)), area('fill', (6, -8, 1), (0, 0, .8), 6, 130, (.55, .65, 1)),
         area('rimL', (-5, 5, 5), (0, 0, 1.2), 3, 520, (1, .35, .75)), area('rimR', (5, 4.5, 3.5), (0, 0, 1.2), 3, 560, (.25, .75, 1)),
         area('under', (0, -1, -3.2), (0, 0, 0), 4, 60, (1, .4, .8))]
L_fish = [area('fk', (-9, -9, 14), (0, 8, 3), 5, 0, (.75, .8, 1)), area('fr', (11, 10, 12), (0, 8, 4), 6, 0, (1, .4, .8)), area('fu', (0, -4, -3), (0, 5, 2), 5, 0, (1, .5, .5))]
mw = bpy.data.lights.new('mw', 'POINT'); mw.color = (1, .55, .8); mw.shadow_soft_size = 1.2; mwL = link(bpy.data.objects.new('mw', mw), fish); mwL.location = (0, 1, .2)
cam = bpy.data.cameras.new('cam'); camo = link(bpy.data.objects.new('cam', cam)); scn.camera = camo; cam.sensor_fit = 'VERTICAL'; cam.dof.use_dof = True; cam.clip_end = 200

# ================================================================ ANIMASYON
def K(f, *k, e=None):
    """anahtar kareler arasi yumusak gecis"""
    if f <= k[0][0]: return np.array(k[0][1], float)
    for (a, x), (b, y) in zip(k, k[1:]):
        if f <= b: t = (f-a)/(b-a); t = t*t*(3-2*t); return np.array(x, float)*(1-t)+np.array(y, float)*t
    return np.array(k[-1][1], float)
def back(t): t = min(max(t, 0), 1); c = 2.2; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def camera(pos, tgt, fov, foc, fst, roll=0.):
    camo.location = Vector(pos); q = (Vector(tgt)-Vector(pos)).to_track_quat('-Z', 'Y')
    camo.rotation_mode = 'QUATERNION'; camo.rotation_quaternion = q @ Matrix.Rotation(roll, 3, 'Z').to_quaternion()
    cam.angle = math.radians(fov); cam.dof.focus_distance = foc; cam.dof.aperture_fstop = fst
CUT = (60, 92, 146, 170, 196)   # sahne sonlari
S1a = dict(pos=np.array([.38, -11.2, 1.7]), tgt=np.array([.36, 0, .42]))
def pose(f):
    sh = sum(f > c for c in CUT)+1; P = TAU*f/240; idle = math.sin(P*4); sw = math.sin(P*2)
    # varsayilanlar
    d = dict(yaw=.22, lean=0., hy=.0, hp=0., hr=.05*sw, ear=0., lidu=.0, lidd=0., gx=.25, gz=-.18, pup=.42, mo=0., mw=1., bounce=0., tip=(1.28, -.95, 1.98), star=(1.34, -1.0, -1.35),
             hL=(-.05, -.36, .36), hR=(.17, -.36, .40), light=1., amb=1., rodv=True, fishp=None, op=0., fl=0., bend=0., inG=.62, eyeE=.18, mw_e=170., flid=.75, starE=1., scat=1.)
    bl = lambda c: max(0, 1-abs(f-c)/3.2)
    if sh == 1:
        tug = 0.
        for c in (40, 48, 54): tug += math.exp(-((f-c)/2.)**2)
        d.update(star=(1.34, -1.0, -1.35+.10*idle-.35*tug), bend=.10+.55*tug, gx=.32, gz=-.35-.05*tug, ear=-.12*tug, lidu=max(float(K(f, (0, .28), (36, .28), (42, 0))), bl(22)), pup=float(K(f, (0, .40), (38, .40), (46, .56))),
                 lean=.10*tug, hp=.10+.05*idle, hy=.10, yaw=.22, bounce=.02*tug)
        u = float(K(f, (0, 0), (60, 1))); camera(S1a['pos']+u*np.array([.05, 1.3, -.1]), S1a['tgt'], 35, 10.6-1.3*u, 1.1)
    elif sh == 2:
        g = f-60; pull = K(f, (61, 0), (68, .35), (72, .2), (80, 1)); sk = .012*math.sin(f*2.4)*(f < 82)
        d.update(yaw=.12, lean=float(-.22*pull), gx=float(K(f, (61, .5), (78, .45), (86, .1))), gz=float(K(f, (61, -.4), (76, -.35), (86, .05))), pup=float(K(f, (61, .5), (70, .64), (92, .70))), mo=float(K(f, (62, 0), (69, .55), (80, .5), (86, 1))), mw=1.1,
                 ear=-.18, hr=sk*2, hp=float(K(f, (61, .12), (82, -.10))), tip=tuple(K(f, (61, (1.1, -1.05, 1.95)), (80, (1.10, -1.0, 2.70)))), star=tuple(K(f, (61, (1.2, -1.0, -.4)), (78, (1.0, -1.0, .9)), (88, (.72, -1.0, 1.62)))), bend=float(K(f, (61, .7), (80, .5), (90, .15))), bounce=abs(sk)*1.5,
                 hL=(-.02, -.36, .40+.1*float(pull)), hR=(.17, -.35, .46+.12*float(pull)))
        camera((.42-.004*g, -4.3+.016*g, 1.85), (.12, 0, 1.66), 27, 4.05-.016*g, 1.6)
    elif sh == 3:
        g = f-92; r = K(f, (96, 0), (128, 1)); o = K(f, (126, 0), (145, 1))
        sy = float(K(f, (93, 1.5), (100, 1.42), (110, 1.46)))
        d.update(yaw=.10, hr=.10*math.sin(f*.35)*float(K(f, (92, 1), (128, 1), (134, 0))), gx=.45, gz=-.10, pup=float(K(f, (92, .68), (136, .68), (142, .5))), mo=float(K(f, (92, .8), (134, .8), (142, .2))), ear=float(K(f, (92, -.1), (132, -.1), (138, -.35))),
                 star=(.50, -.92, sy+.06+.03*math.sin(f*.3)), tip=(.95, -1.2, 2.72), hL=(-.02, -.46, .50+.03*math.sin(f*.6)), hR=(.24, -.40, .48), bounce=.03*abs(math.sin(f*.32))*float(f < 132),
                 fishp=(0, float(K(f, (92, 11.5), (146, 9.6))), float(K(f, (94, -12), (130, 2.4), (146, 2.7)))), op=float(o)*.9, fl=float(r), flid=float(K(f, (100, .95), (126, .62), (146, .35))))
        u = float(K(f, (92, 0), (128, 1))); u2 = (f-92)/54
        camera(np.array([.5, -7.4, 1.9])*(1-u)+np.array([.2, -13.2, -.3-.4*u2])*u, np.array([.05, 0, 1.0])*(1-u)+np.array([0, 2, 2.7])*u, 38+8*u, 7+6*u, 2.0, .02*math.sin(f*1.9)*float(K(f, (104, 0), (114, 1), (130, 0))))
    elif sh == 4:
        t = f-146; froz = float(K(f, (149, 0), (153, 1)))
        d.update(yaw=.0, hr=.0+.02*math.sin(f*2.9)*froz, gx=float(K(f, (147, .0), (156, 0), (160, .62), (170, .66))), gz=float(K(f, (147, 0), (156, .02), (160, .22))), pup=float(K(f, (147, .66), (150, .66), (154, .15))), mo=float(K(f, (147, .75), (150, .7), (155, .0))), mw=float(K(f, (147, 1), (155, .62))),
                 ear=float(K(f, (149, -.1), (156, 1.))), star=(.52, -.92, 1.35), tip=(.85, -1.2, 2.75), hL=(-.16, -.42, .42), hR=(.24, -.42, .46), hy=float(K(f, (158, 0), (166, .28))),
                 fishp=(0, 8.9-.04*t, 1.5), op=.93, fl=.8, inG=.50, flid=.3, lean=0., bounce=-.012*froz)
        camera((-.05, -3.75+.012*t, 1.72), (.02, 0, 1.76), 33, 3.45-.012*t, 1.8)
    elif sh == 5:
        t = f-170; sc = float(K(f, (171, 0), (176, 1))); u = float(K(f, (171, 0), (190, 1)))
        d.update(yaw=math.pi-.12, gx=0, gz=.22, pup=.17, mo=.3+1.15*sc, mw=1.15, ear=.9, hr=.05*math.sin(f*2.6), hp=-.12, star=(-.75, -1.35, 2.35), rodv=False,
                 hL=(-.36, -.18, .80+.05*math.sin(f*2.2)), hR=(.36, -.18, .80+.05*math.sin(f*2.2+1)), bounce=.05*sc,
                 fishp=(0, 7.2-4.6*u, 1.7), op=float(K(f, (171, .93), (183, 1.), (192, -.02))), fl=.35, inG=float(K(f, (183, .5), (194, 0))), mw_e=float(K(f, (184, 480), (194, 0))), amb=1., light=1.)
        fy = d['fishp'][1]; camera((.25, fy-.4, 1.9), (0, -.5, 1.30), 66, max(1.4, fy-.9), 4., .03*math.sin(f*1.7))
    else:
        t = f-196; on = K(f, (218, 0), (238, 1)); wide = float(K(f, (214, 0), (240, 1)))
        bk = max(float(K(f, (199, 1), (202, 0))), max(0, 1-abs(f-206)/2.2), max(0, 1-abs(f-211)/2.2))
        d.update(light=float(on), amb=float(on), starE=1. if f >= 233 else 0., eyeE=float(K(f, (218, .85), (236, .18))), lidu=max(bk, float(K(f, (222, 0), (239, .28)))), gx=float(K(f, (212, 0), (214, .0), (217, -.5), (221, -.5), (225, .4), (239, .32))), gz=float(K(f, (212, .05), (217, .3), (221, .3), (228, -.3), (240, -.35))),
                 pup=float(K(f, (199, .75), (218, .7), (238, .40))), star=(1.34, -1.0, -1.35+.10*idle), bend=.10, hp=float(K(f, (214, 0), (240, .10)))+.05*idle*wide, hy=.10*wide, scat=float(K(f, (216, 0), (238, 1))))
        a, b = np.array([.25, -4.6, 1.85]), S1a['pos']; camera(a*(1-wide)+b*wide, np.array([.08, 0, 1.75])*(1-wide)+S1a['tgt']*wide, 26*(1-wide)+35*wide, 4.4*(1-wide)+10.6*wide, 1.4)
    apply(f, d)
def apply(f, d):
    P = TAU*f/240; br = math.sin(P*4)
    cat.rotation_euler = (0, 0, d['yaw']); cat.location = (0, 0, .97+d['bounce']); torso.rotation_euler = (d['lean'], 0, 0); torso.scale = (1-.008*br, 1-.008*br, 1+.012*br)
    neck.rotation_euler = (d['hp'], d['hr'], d['hy'])
    for s in (-1, 1):
        fl = d['ear']; ear[s].rotation_euler = (-.12-.35*max(fl, 0), s*(.34+.95*fl if fl > 0 else .34+.6*fl)+.05*s*max(0, math.sin(P*6+s))**8, -s*.25)
        eye[s].rotation_euler = (-d['gz']*.55, 0, d['gx']*.55)
        u = d['lidu']; lid[s].rotation_euler = (-1.12+u*2.0, s*.10*(1-u), 0); lidb[s].rotation_euler = (math.pi+1.2-.62*u, 0, 0)
        ey = feye[s]; ey.rotation_euler = (.32, 0, -s*.30)
        flid[s].rotation_euler = (-1.15+d['flid']*1.7, s*.30, 0)
    for h in hls: h.hide_render = d['lidu'] > .5
    en = m_eye.node_tree.nodes; en['pupil'].outputs[0].default_value = d['pup']; en['iris'].outputs[0].default_value = .80; en['B'].inputs['Emission Strength'].default_value = d['eyeE']
    fn = m_feye.node_tree.nodes; fn['pupil'].outputs[0].default_value = .30; fn['iris'].outputs[0].default_value = .62; fn['B'].inputs['Emission Strength'].default_value = .55
    # agiz
    mo, mw_ = d['mo'], d['mw']; t = np.linspace(-1, 1, 21); fear = 1 if d['ear'] > .5 else 0
    sag = .020*(1-(2*np.abs(t)-1)**2)*mw_
    if fear: sag = .010*np.sin(t*11)
    settube(smile, np.c_[t*.082*mw_, -.301+.030*t**2+.0*t, .198-sag+.016*t**2*(1-2*fear)], .0062)
    vis = mo > .04; mouth.hide_render = tong.hide_render = not vis
    if vis: mouth.scale = (.062*mw_*(.75+.25*min(mo, 1)), .052, .058*mo); mouth.location = (0, -.254, .190-.050*mo); tong.scale = (.040*mw_, .040, .026*mo); tong.location = (0, -.272, .168-.062*mo)
    # kollar
    for s, h in ((-1, d['hL']), (1, d['hR'])):
        h = np.array(h); sh_ = np.array([s*.15, -.01, .44]); el = (sh_+h)/2+np.array([s*.13, .04, -.09])
        settube(armM[s], bez([sh_, el*.6+sh_*.4, el*.6+h*.4, h], 14), np.linspace(.078, .060, 14)); hand[s].location = h
        cuff[s].location = h+(el-h)/np.linalg.norm(el-h)*.055; cuff[s].scale = (1, 1, 1)
    ta = np.linspace(0, 1, 30); wv = .16*np.sin(P*6-ta*3)*ta
    pts = np.c_[-.02-.50*np.sin(ta*2.0)-.05, .22+.10*np.sin(ta*3), .10+.55*ta**1.6+wv*.3]+np.c_[wv, wv*0, wv*0]; settube(tailT, pts, np.where(ta > .97, .035, .045+.018*ta))
    # olta: dunya koordinati
    Mw = Matrix.Translation(cat.location) @ Matrix.Rotation(d['yaw'], 4, 'Z') @ Matrix.Rotation(d['lean'], 4, 'X')
    hr, hl = Mw @ Vector(d['hR']), Mw @ Vector(d['hL']); hr, hl = np.array(hr), np.array(hl); tip = np.array(d['tip']); ax = tip-hr
    grip = hr-ax/np.linalg.norm(ax)*.26; b = d['bend']; tipb = tip+np.array([.05, -.02, -.55])*b
    rp = bez([grip, hr+ax*.3+np.array([0, 0, .10*b]), hr+ax*.75+np.array([0, 0, .16*b]), tipb]); settube(rod, rp, np.linspace(.024, .007, 24)); reel.location = Vector(hr+ax/np.linalg.norm(ax)*.13+np.array([0, 0, -.05]))
    st = np.array(d['star']); stp = st+np.array([0, 0, .2]); settube(line, bez([tipb, tipb*.66+stp*.34+np.array([.03*br, 0, -.05]), tipb*.33+stp*.67, stp]), .005)
    for o in (rod, reel, line): o.hide_render = not d['rodv']
    on = d['starE']*1.0; star.location = st; star.rotation_euler = (0, .22*math.sin(P*6), .3*math.sin(P*4)+(math.pi if d['yaw'] > 2 else 0)); star.scale = (1+.04*math.sin(P*12),)*3
    setglow(m_star, 5.5*on); sl.energy = 38*on; 
    for c_ in star.children: c_.hide_render = on <= 0
    lg = d['light']; setglow(m_jar, 4*lg); jl.energy = 2.5*lg
    setglow(m_hl, 2.2 if lg > 0 else 1.5)
    for k, e in enumerate(jst): e.rotation_euler = (0, 0, P*(2+k)); e.location.z = (.1, .16, .21)[k]+.012*math.sin(P*4+k*2)
    fishon = d['fishp'] is not None
    for l in L_all: l.data.energy = l['p']*lg*((.10 if l.name[:3] == 'rim' else .55) if fishon else 1)
    for l, p in zip(L_fish, (1700, 1900, 600)): l.data.energy = p*d['fl']; l.hide_render = d['fl'] <= 0
    scn.world.node_tree.nodes['BG'].inputs[1].default_value = .55*d['amb']; setglow(m_rib, .30*d['amb'])
    for m, e in ((m_cap, .7), (m_cap2, .8), (m_finm, .25), (m_cloud, .10), (m_whisk, .15), (m_string, .5)):
        for q in m.node_tree.nodes:
            if q.type == 'BSDF_PRINCIPLED': q.inputs['Emission Strength'].default_value = e*lg
    for e, s, u, ph in stars:   # yildizlar tek tek yanar
        k = d['scat']; a = back((k*1.25-u)/.18) if k < 1 else 1.; e.scale = (max(1e-4, s*a*(1+.22*math.sin(P*4+ph))),)*3
    for o in [fish, f_out, f_in, f_lip, f_teeth, ftong, dors, stalk]+[c for s in (-1, 1) for c in [fin[s], flid[s]]+list(feye[s].parent.children)]: o.hide_render = not fishon
    mw.energy = 0
    for (o, a, r, s, t0) in burst:
        q = (f-98-t0)/46; vis = fishon and 93 <= f <= 146 and 0 < q < 1; o.hide_render = not vis
        if vis:
            ex = 1-(1-q)**2.2; o.location = (math.cos(a)*(3+5.*ex*r), 8+math.sin(a)*(3+4*ex*r)-2.5, -3.6+6.5*r*math.sin(min(1, q*1.15)*math.pi)*.75); o.scale = (s*(1.1-.9*q),)*3; o.rotation_euler = (q*2, a, q*3)
    if fishon:
        fish.location = d['fishp']; op = d['op']; ou, inn, r0, d0 = fishgeo(op, CAV if d['yaw'] > 2 else None); f_out.hide_render = d['yaw'] > 2
        for o, v in ((f_out, ou), (f_in, inn), (f_teeth, toothgeo(r0))): o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); o.data.update()
        settube(f_lip, r0, .27); ftong.location = (0, -1.6-1.0*op, -1.2-1.9*op); ftong.scale = (2.4, 3.0, .15+.55*max(op, 0)); ftong.hide_render = op < .25
        for s in (-1, 1): fin[s].rotation_euler = (.2, .35*math.sin(f*.22)*s+(math.pi if s < 0 else 0), -s*.5)
        fw = np.array(d['fishp'])+np.array([0, -3.2, 5.1]); tilt = st+np.array([0, .02, .17])
        settube(stalk, bez([tilt, tilt+np.array([1.0, .3, 2.2]), fw+np.array([5.0, -3.0, 4.6]), fw], 40), np.linspace(.022, .26, 40)); m_in.node_tree.nodes['G'].outputs[0].default_value = d['inG']; mw.energy = d['mw_e']

def calistir(pose):
    out, fr = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 360; sm_ = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    os.makedirs(out, exist_ok=True); fs = []
    for p in fr.split(','):
        st_ = 1
        if ':' in p: p, st_ = p.split(':'); st_ = int(st_)
        a, *b = p.split('-'); fs += range(int(a), int(b[0] if b else a)+1, st_)
    r = scn.render; r.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = sm_; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 20
    r.use_persistent_data = True; r.resolution_x = W; r.resolution_y = W*16//9; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'
    for f in fs:
        p = os.path.join(out, f'{f:04d}.exr')
        if os.path.exists(p): continue
        t = time.time(); pose(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('KARE', f, round(time.time()-t, 1), flush=True)

if __name__ == '__main__': calistir(pose)
