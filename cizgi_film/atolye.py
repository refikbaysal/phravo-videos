"""ATOLYE - yeni filmlerin hafif 3B kiti (Blender/bpy + Cycles). Kullanimi ATOLYE.md dosyasinda.
Film dosyasi:  from atolye import *  ...  def pose(f): ...  ;  if __name__ == '__main__': calistir(pose)"""
import os, sys, math, time
_D = os.path.dirname(os.path.abspath(__file__)); _s = open(_D+'/sahne.py').read()
_b, _r = _s.index('def eyemat('), _s.index("m_eye = eyemat(")
exec(_s[:_s.index('# ---------------------------------------------------------------- malzemeler')])   # link, empty, mesh, lin, N, pbr, glow, smin, ell, cone, sdf, sphere, tube, settube, bez, fur, rgb, mixc, sst
exec(_s[_b:_r]); exec(_s[_s.index('def pn(v'):_s.index('craters =')]); exec(_s[_s.index('def halfsphere('):_s.index("m_lid = pbr(")]); exec(_s[_s.index('def rampmat('):_s.index("m_cloud = rampmat(")]); exec(_s[_s.index('def puffs('):_s.index('C, R = [], []')])
from mathutils.bvhtree import BVHTree
sn, cs, pi = math.sin, math.cos, math.pi
V3 = lambda *a: Vector(a[0] if len(a) == 1 else a)

# ================================================================ ZAMANLAMA
def k_(*k):
    """sayi anahtarlari: k_(f, (kare, deger), ...) yumusak gecis"""
    f, k = k[0], k[1:]
    if f <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if f <= b: t = (f-a)/(b-a); t = t*t*(3-2*t); return x*(1-t)+y*t
    return k[-1][1]
def kv(*k):
    """vektor anahtarlari: kv(f, (kare, (x,y,z)), ...)"""
    f, k = k[0], k[1:]
    if f <= k[0][0]: return Vector(k[0][1])
    for (a, x), (b, y) in zip(k, k[1:]):
        if f <= b: t = (f-a)/(b-a); t = t*t*(3-2*t); return Vector(x)*(1-t)+Vector(y)*t
    return Vector(k[-1][1])
def ur(f, a, b): return min(1., max(0., (f-a)/(b-a)))                 # dogrusal 0..1
def yum(f, a, b): t = ur(f, a, b); return t*t*(3-2*t)                  # yumusak 0..1
def back(t, c=2.2): t = min(max(t, 0), 1); return 1+(c+1)*(t-1)**3+c*(t-1)**2   # hedefi asip oturur
def yay(f, f0, amp=.25, hiz=.9, son=.16): t = f-f0; return 0. if t < 0 else amp*math.exp(-son*t)*cs(hiz*t)   # carpinca sonen titresim (ezilme icin)
def soner(f, f0, n): return 0. if f < f0 else math.exp(-(f-f0)/n)      # sonen darbe (kamera sarsintisi)
def kirp(f, *kareler, n=2.2): return max([0.]+[max(0., 1-abs(f-c)/n) for c in kareler])   # goz kirpma -> lid degerine max ile kat
def zipla(f, f0, sure, yuk):
    """(z, ezilme) dondurur: f0'da kalkar, sure kare havada kalir; kalkmadan once comelir, inince ezilir"""
    t = (f-f0)/sure; z = 4*yuk*t*(1-t) if 0 < t < 1 else 0.; e = -.16*sn(pi*ur(f, f0-6, f0)) if f < f0 else .14*(1-abs(2*t-1))**.5 if t < 1 and t > 0 else -.22*soner(f, f0+sure, 4)*cs(.8*(f-f0-sure)); return z, e
def ark(a, b, t, h): t = min(1, max(0, t)); p = Vector(a).lerp(Vector(b), t); p.z += 4*h*t*(1-t); return p     # firlatma yayi

# ================================================================ GORUNURLUK, KAMERA, ISIK
def tree(o): return [o]+[q for c in o.children for q in tree(c)]
def show(o, v=True):
    for q in (o if isinstance(o, (list, tuple)) else [o]):
        for p in (tree(q) if q.type == 'EMPTY' else [q]):
            if p.type != 'EMPTY' and p.hide_render != (not v): p.hide_render = not v
cam = bpy.data.cameras.new('cam'); camo = link(bpy.data.objects.new('cam', cam)); scn.camera = camo; cam.sensor_fit = 'VERTICAL'; cam.dof.use_dof = True; cam.clip_end = 400
def camera(pos, tgt, fov=40, foc=None, fst=4., roll=0.):
    """fov DIKEY acidir (derece). foc verilmezse hedefe netlenir. fst kucukse arka plan bulanik."""
    camo.location = Vector(pos); q = (Vector(tgt)-Vector(pos)).to_track_quat('-Z', 'Y'); camo.rotation_mode = 'QUATERNION'; camo.rotation_quaternion = q @ Matrix.Rotation(roll, 3, 'Z').to_quaternion()
    cam.angle = math.radians(fov); cam.dof.focus_distance = foc or (Vector(tgt)-Vector(pos)).length; cam.dof.aperture_fstop = fst
def sars(f, f0, g=.12, n=5): a = g*soner(f, f0, n); return Vector((a*sn(f*2.9), 0, a*cs(f*3.3)))       # carpma aninda kameraya eklenir
def area(name, size, color, power=0.):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = color; o = link(bpy.data.objects.new(name, l)); o.visible_camera = False; return o
_K, _F, _R = area('key', 3.5, (1, .9, .78)), area('fill', 7, (.7, .8, 1)), area('rim', 3, (1, .8, .7))
_SUN = link(bpy.data.objects.new('gunes', bpy.data.lights.new('gunes', 'SUN'))); _SUN.data.angle = .06
w_ = bpy.data.worlds.new('w'); scn.world = w_
if w_.node_tree is None: w_.use_nodes = True
w_.node_tree.nodes.clear(); _wn = N(w_.node_tree); _wb = _wn('ShaderNodeBackground'); _wo = _wn('ShaderNodeOutputWorld', i0=_wb.outputs[0])
def _hedef(o, p, c): o.location = p; o.rotation_euler = (Vector(c)-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def isik(c=(0, 0, 1), key=450, kr='#ffe6c8', fill=120, fr='#bcd0ff', rim=300, rr='#ffd0c0', amb=.5, ar='#cfe0ff', gunes=0., gr='#fff0d8', gyon=(-.5, -.6, 1.), kp=(-4, -5, 5.5), fp=(5, -6, 2), rp=(3, 5, 5), olcek=1.):
    """uc nokta isik + ortam. c: sahnenin merkezi; guc olcek**2 ile buyur. gunes>0: sert gunes isigi (dis mekan icin 2-4)."""
    c = Vector(c); s2 = olcek**2
    for o, p, e, r in ((_K, kp, key, kr), (_F, fp, fill, fr), (_R, rp, rim, rr)): _hedef(o, c+Vector(p)*olcek, c); o.data.energy = e*s2; o.data.color = lin(r)[:3]; o.scale = (olcek,)*3; show(o, e > 0)
    _SUN.data.energy = gunes; _SUN.data.color = lin(gr)[:3]; _SUN.rotation_euler = Vector(gyon).to_track_quat('Z', 'Y').to_euler(); show(_SUN, gunes > 0)
    _wb.inputs[0].default_value = lin(ar); _wb.inputs[1].default_value = amb
def lamba(name, renk, boy=.15, guc=0.):
    """nokta isik nesnesi (location ve .data.energy ile oynatilir)"""
    l = bpy.data.lights.new(name, 'POINT'); l.color = lin(renk)[:3]; l.shadow_soft_size = boy; l.energy = guc; return link(bpy.data.objects.new(name, l))

# ================================================================ MALZEMELER  (pbr(ad, renk, puruz, Coat_Weight=.., Emission_Strength=..) de kullanilir)
def dokulu(name, renk, renk2=None, rough=.7, olc=9., bump=.25, uzak=.02, sheen=0., coat=0., em=0., oran=.5, metal=0.):
    """iki renkli, hafif kabartmali yuzey"""
    m, n, o = newmat(name); tc = n('ShaderNodeTexCoord'); t1 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=olc, Detail=3.); c = n.ramp(t1.outputs[0], [(max(0, oran-.12), renk), (min(1, oran+.12), renk2 or renk)])
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=c); n.set(b, 'Sheen Weight', sheen); n.set(b, 'Coat Weight', coat); n.set(b, 'Coat Roughness', .15); n.set(b, 'Metallic', metal); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', em); b.name = 'B'
    if bump: t2 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=olc*3.2, Detail=2.); n.set(b, 'Normal', n('ShaderNodeBump', Strength=bump, Distance=uzak, Height=t2.outputs[0]).outputs[0])
    n.set(o, 0, b.outputs[0]); return m
def kil(name, renk, renk2=None): return dokulu(name, renk, renk2, .55, 5., .30, .02, 0, .15, .04)          # oyun hamuru
def kece(name, renk, renk2=None): return dokulu(name, renk, renk2, .95, 24., .55, .015, .6, 0, .05)        # kece / kumas
def plastik(name, renk): return pbr(name, renk, .28, Coat_Weight=.7, Emission_Color=renk, Emission_Strength=.04)
def metal(name, renk='#d9dde6', r=.25): return pbr(name, renk, r, Metallic=1.)
def cam(name='cam_', renk='#ffffff', yog=.55):
    m, n, o = newmat(name); lw = n('ShaderNodeLayerWeight', Blend=.18); g = n('ShaderNodeBsdfGlossy', Roughness=.03); t = n('ShaderNodeBsdfTransparent', i0=lin(renk)); n.set(o, 0, n('ShaderNodeMixShader', i0=n.math('MULTIPLY', lw.outputs[0], yog), i1=t.outputs[0], i2=g.outputs[0]).outputs[0]); return m
camera_ = camo; cam_mat = cam; cam = camo.data
def cizgili(name, renkler, eksen=2, sik=3., rough=.8, sheen=.3, egri=0.):
    """nesne koordinatinda tekrar eden seritler (eksen 0x 1y 2z)"""
    m, n, o = newmat(name); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]); v = n.math('FRACT', n.math('ADD', n.math('MULTIPLY', s.outputs[eksen], sik), n.math('MULTIPLY', s.outputs[(eksen+1) % 3], egri*sik)))
    k = len(renkler); r = n('ShaderNodeValToRGB', i0=v); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements
    while len(e) < k: e.new(.5)
    for i, x in enumerate(e): x.position = i/k; x.color = lin(renkler[i])
    n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=r.outputs[0], Sheen_Weight=sheen).outputs[0]); return m
m_kara = pbr('kara', '#0b0a12', .10, Coat_Weight=1.); m_agiz = pbr('agiz', '#5a1020', .6); m_dil = pbr('dil', '#ff7f8f', .4, Emission_Color='#ff7f8f', Emission_Strength=.08); m_dis = pbr('dis', '#fffdf5', .3, Emission_Color='#ffffff', Emission_Strength=.1)
m_hl = glow('hl', '#ffffff', 2.2); m_kas = pbr('kas', '#2a1a22', .7); m_yanak = pbr('yanak', '#ff7d8c', .8, Emission_Color='#ff7d8c', Emission_Strength=.1); m_beyaz = pbr('beyaz', '#ffffff', .6)
IRIS = dict(mavi=[(0, '#1b3f9c'), (.5, '#3f8cf0'), (1, '#9fe0ff')], kahve=[(0, '#5a2a10'), (.5, '#a85f22'), (1, '#ffc46a')], yesil=[(0, '#0d7f5e'), (.45, '#35c07c'), (1, '#d8ff7a')], mor=[(0, '#3c1b8c'), (.5, '#8a4ff0'), (1, '#e0b0ff')], amber=[(0, '#c9561f'), (.5, '#ffae2e'), (1, '#fff07a')])

# ================================================================ MODELLEME
def kutu(P, c, h, r): q = np.abs(P-np.array(c))-(np.array(h)-r); return np.linalg.norm(np.maximum(q, 0), axis=-1)-r+np.minimum(np.max(q, -1), 0)     # yuvarlak koseli kutu SDF (h: yari boylar)
def silindir(P, c, R, h, r=.03): p = P-np.array(c); q = np.stack([np.hypot(p[..., 0], p[..., 1])-(R-r), np.abs(p[..., 2])-(h-r)], -1); return np.linalg.norm(np.maximum(q, 0), axis=-1)-r+np.minimum(np.max(q, -1), 0)   # z ekseninde
def halka(P, c, R, r): p = P-np.array(c); return np.hypot(np.hypot(p[..., 0], p[..., 1])-R, p[..., 2])-r
def donel(name, profil, mat, parent=None, n=64):
    """donel yuzey: profil [(yaricap, z), ...] asagidan yukari"""
    p = np.array(profil, float); a = np.linspace(0, TAU, n, False); v = np.stack([p[:, :1]*np.cos(a), p[:, :1]*np.sin(a), np.repeat(p[:, 1:], n, 1)], -1).reshape(-1, 3); k = len(p)
    return mesh(name, v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1], tuple(range((k-1)*n, k*n))], mat, parent)
def blok(name, c, h, mat, parent=None, r=.05):
    """yuvarlak koseli kutu nesnesi (c merkez, h yari boylar) - ucuz"""
    import bmesh
    b = bmesh.new(); bmesh.ops.create_cube(b, size=2.); [setattr(v, 'co', Vector((v.co.x*h[0], v.co.y*h[1], v.co.z*h[2]))) for v in b.verts]; bmesh.ops.bevel(b, geom=b.edges[:], offset=min(r, .98*min(h)), segments=4, profile=.5, affect='EDGES')
    m = bpy.data.meshes.new(name); b.to_mesh(m); b.free(); m.shade_smooth(); m.materials.append(mat); o = link(bpy.data.objects.new(name, m), parent); o.location = c; return o
def kopya(o, parent=None):
    """ayni mesh'i paylasan kopya (bedava bellek)"""
    q = o.copy(); col.objects.link(q); q.parent = parent; return q
def duzyuzey(name, noktalar, kal, mat, parent=None, bev=.02):
    """xz duzleminde kapali cokgeni -y yonune kalinlastirir (isaretler, yildiz, harf benzeri sekiller)"""
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = kal/2; c.bevel_depth = bev; c.bevel_resolution = 3; s = c.splines.new('POLY'); s.points.add(len(noktalar)-1); s.use_cyclic_u = True
    for p, (x, z) in zip(s.points, noktalar): p.co = (x, z, 0, 1)
    c.materials.append(mat); o = link(bpy.data.objects.new(name, c), parent); o.rotation_euler = (pi/2, 0, 0); return o
KALP = [(.062*16*sn(t)**3*.5, .062*(13*cs(t)-5*cs(2*t)-2*cs(3*t)-cs(4*t))*.5) for t in np.linspace(0, TAU, 40, False)]
YILDIZ = [((.5 if k % 2 == 0 else .23)*sn(k*pi/5), (.5 if k % 2 == 0 else .23)*cs(k*pi/5)) for k in range(10)]
def yazi(metin, boy, mat, parent=None, kal=.05, font=None):
    """3B yazi (Titan One; I ve i noktasi sorunlu, buyuk I kullanma)"""
    c = bpy.data.curves.new('yazi', 'FONT'); c.body = metin; c.size = boy; c.extrude = kal; c.bevel_depth = kal*.3; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(font or _D+'/kapak/TitanOne.ttf'); c.materials.append(mat); o = link(bpy.data.objects.new('yazi', c), parent); o.rotation_euler = (pi/2, 0, 0); return o

# ================================================================ YUZ + KARAKTER
class Karakter:
    """Tek parca beden + yuz + kollar + bacaklar. Beden -Y yonune bakar, tabani z=0. govde: SDF fonksiyonu veya hazir mesh nesnesi.
    yuz=(x, z) yuz merkezi (gozlerin ortasi); aral: gozler arasi yari mesafe; gr: goz yaricapi; agz: agzin gozden asagi mesafesi; agw: agiz yari genisligi"""
    def __init__(s, ad, govde, lo=None, hi=None, res=.03, mat=None, yuz=(0, .8), aral=.16, gr=.11, agz=.24, agw=.11, iris=None, kapak='#ffffff', kas=True, kasr=None, yanak=True, kol=None, bacak=None, kolr=.05, elr=.085, bacr=.055, ayr=.11, kolm=None, elm=None, bacm=None, aym=None, boy=None):
        s.root = empty(ad); s.ic = empty(ad+'ic', s.root); s.o = govde if hasattr(govde, 'data') else sdf(ad+'g', govde, lo, hi, res, mat); s.o.parent = s.ic
        me = s.o.data; V = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', V); s.V0 = V.reshape(-1, 3).copy(); s.H = boy or float(s.V0[:, 2].max()); s.bvh = BVHTree.FromPolygons([Vector(v) for v in s.V0], [tuple(p.vertices) for p in me.polygons]); s._eg = (0, 0)
        s.yx, s.yz = yuz; s.aral, s.gr, s.agz, s.agw = aral, gr, agz, agw; s.f = empty(ad+'f', s.ic); s.em = eyemat(ad+'e', IRIS.get(iris, iris) if isinstance(iris, str) else iris, '#ffffff') if iris else m_kara; s.iris = bool(iris); lm = pbr(ad+'l', kapak, .75, Sheen_Weight=.3)
        s.eye, s.lid, s.lidb, s.kas, s.hl, s.yan, s.ker = {}, {}, {}, {}, [], [], {}; s.c = {}
        for k in (-1, 1):
            x, z = s.yx+k*aral, s.yz; y = s.yuzey(x, z); c = np.array((x, y+gr*(.42 if iris else .55), z)); s.c[k] = c; g = empty('g', s.f); g.location = c; s.eye[k] = g; e = sphere(ad+'goz', gr, s.em, g, seg=40); s.ker[k] = e
            s.lid[k] = halfsphere(ad+'kap', gr*1.05, lm, g); s.lidb[k] = halfsphere(ad+'kapb', gr*1.04, lm, g)
            s.hl += [sphere('hl', gr*.24, m_hl, g, (-.36*gr, -.86*gr, .42*gr), 14, (1, .45, 1.1)), sphere('hl', gr*.11, m_hl, g, (.36*gr, -.90*gr, -.32*gr), 10, (1, .5, 1))]
            s.kas[k] = tube('kas', [(0, 0, 0)]*9, .02, pbr(ad+'kas', kasr, .7) if kasr else m_kas, s.f) if kas else None
            if yanak: xx, zz = s.yx+k*(aral+gr*1.05), s.yz-gr*1.25; q = sphere('yan', gr*.55, m_yanak, s.f, (xx, s.yuzey(xx, zz)-.002, zz), 20, (1, .22, .65)); nr = s.normal(xx, zz); q.rotation_euler = (0, 0, math.atan2(nr[0], -nr[1])); s.yan.append(q)
        s.cg = {k: tube('cg', [(0, 0, 0)]*13, .012, m_kas, s.eye[k]) for k in (-1, 1)}       # kapali goz cizgisi
        s.ag = tube('ag', [(0, 0, 0)]*17, .012, m_kas, s.f); nr, na = 7, 32; s._nr, s._na = nr, na
        F = [(0, 1+(j+1) % na, 1+j) for j in range(na)]+[(1+i*na+j, 1+i*na+(j+1) % na, 1+(i+1)*na+(j+1) % na, 1+(i+1)*na+j) for i in range(nr-1) for j in range(na)]; z0 = np.zeros((1+nr*na, 3))
        s.mo, s.di, s.ds = mesh('mo', z0, F, m_agiz, s.f), mesh('di', z0, F, m_dil, s.f), mesh('ds', z0, F, m_dis, s.f); s.du = tube('du', [(0, 0, 0)]*32, .01, m_kas, s.f, True)
        s.kol = kol; s.bacak = bacak; s.kt, s.el, s.bt, s.ay = {}, {}, {}, {}; mm = s.o.data.materials[0]; s.kolr, s.bacr, s.elr, s.ayr = kolr, bacr, elr, ayr
        for k in (-1, 1):
            if kol: s.kt[k] = tube('kol', [(0, 0, 0)]*16, kolr, kolm or mm, s.ic); s.el[k] = sphere('el', elr, elm or kolm or mm, s.ic, seg=28); s.pr = getattr(s, 'pr', {}); s.pr[k] = sphere('pr', elr*.42, elm or kolm or mm, s.el[k], (-k*elr*.75, -elr*.25, elr*.55), 16, (.8, .8, 1.25))
            if bacak: s.bt[k] = tube('bac', [(0, 0, 0)]*12, bacr, bacm or mm, s.root); s.ay[k] = sphere('ay', ayr, aym or bacm or mm, s.root, seg=28, scale=(.95, 1.35, .72))
        s.ek = []      # aksesuarlar: s.takip(nesne) ile yuz bosluguna baglanir
    def yuzey(s, x, z, yok=None):
        h = s.bvh.ray_cast(Vector((x, -20, z)), Vector((0, 1, 0)))[0]
        if h is None: h = s.bvh.find_nearest(Vector((x, -.3*s.H, z)))[0]
        return h.y
    def normal(s, x, z): h = s.bvh.ray_cast(Vector((x, -20, z)), Vector((0, 1, 0)))[1]; return h if h is not None else Vector((0, -1, 0))
    def yama(s, o, X, Z, off):      # xz egrisini yuzeye oturtulmus dolu yama yap
        nr, na = s._nr, s._na; cx, cz = X.mean(), Z.mean(); P = [(cx, s.yuzey(cx, cz)-off, cz)]
        for i in range(1, nr+1): q = i/nr; P += [(cx+(x-cx)*q, s.yuzey(cx+(x-cx)*q, cz+(z-cz)*q)-off, cz+(z-cz)*q) for x, z in zip(X, Z)]
        o.data.vertices.foreach_set('co', np.array(P, np.float32).ravel()); o.data.update()
    def gizle(s): show(tree(s.root)[1:], False)
    def goster(s): show(tree(s.root)[1:], True)
    def pose(s, pos=(0, 0, 0), yaw=0., egil=0., yan=0., sc=1., ez=0., bx=0., by=0., hiz=None, gx=0., gz=0., pup=.5, lid=0., alt=0., kas=0., kasy=0., mo=0., mw=1., mc=1., mz=0., dis=0., mutlu=None, L=None, R=None, dirL=None, dirR=None, FL=None, FR=None, dizL=0., dizR=0., kay=0.):
        """pos: ayak basilan nokta. yaw: + sola doner (kamera -Y'de). egil: + one egilir. yan: + saga yatar. ez: ezilme (+ uzar, - yassilir). bx,by: bedeni yana/one bukme.
        gx,gz -1..1 bakis. pup gozbebegi .3 kucuk .7 buyuk. lid 0 acik 1 kapali; alt alt kapak. kas + uzgun/endiseli, - kizgin; kasy yukseklik. mo 0..1.5 agiz acikligi, mw genislik, mc + gulus - uzgun. dis 0..1 ust dis.
        mutlu True: kapali goz ^ ^, False: u u. L,R: el hedefi (govde uzayinda, bedenden bagimsiz degil; None: gizli). dirL/dirR: dirsek itmesi (x,y,z). FL,FR: ayak hedefi (dunya yonunde, kok uzayinda), kay: ayaklar yerde kalirken govdeyi yukselt"""
        H = s.H; s.root.location = pos; s.root.rotation_euler = (0, 0, yaw); s.root.scale = (sc,)*3; s.ic.rotation_euler = (egil, yan, 0); s.ic.location = (0, 0, kay); e = 1+ez; s.ic.scale = (e**-.5, e**-.5, e)
        if (bx, by) != s._eg:
            s._eg = (bx, by); t = np.clip(s.V0[:, 2]/H, 0, None)**2; P = s.V0.copy(); P[:, 0] += bx*H*t; P[:, 1] -= by*H*t; s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update()
        tf = (s.yz/H)**2; s.f.location = (bx*H*tf, -by*H*tf, 0)
        for k in (-1, 1):
            u = lid; g = s.eye[k]; r = s.gr; s.lid[k].rotation_euler = (-1.25+u*2.12, k*.10*(1-u), 0); s.lidb[k].rotation_euler = (pi+1.25-.75*max(u*.95, alt), 0, 0); show([s.lid[k]], u > .02); show([s.lidb[k]], u > .02 or alt > .02)
            if s.iris: s.ker[k].rotation_euler = (-gz*.55, 0, gx*.55)
            else: s.ker[k].rotation_euler = (0, 0, 0); g.location = s.c[k]+np.array((gx*r*.30, 0, gz*r*.26))
            t = np.linspace(-1, 1, 13); ac = lid > .9; show([s.cg[k]], ac); y_ = 1 if (mutlu if mutlu is not None else mc > .35) else -1
            if ac: x = t*r*.86; z = y_*(r*.42*(1-t*t)-r*.18); settube(s.cg[k], np.c_[x, -np.sqrt(np.maximum((r*1.08)**2-x*x-z*z, 1e-5)), z], r*.13*(1-.35*t*t))
            if s.kas[k]: t = np.linspace(-1, 1, 9); x = s.yx+k*s.aral*1.04+t*r*.80; z = s.yz+r*(1.42+.55*kasy)+r*.16*(1-t*t)-k*t*r*.42*kas; settube(s.kas[k], [(a, s.yuzey(a, b)-r*.10, b) for a, b in zip(x, z)], r*.16*(1-.45*t*t))
        show(s.hl, lid < .45)
        if s.iris: q = s.em.node_tree.nodes; q['pupil'].outputs[0].default_value = pup; q['iris'].outputs[0].default_value = .76
        ac = mo > .05; W = s.agw*mw; zc = s.yz-s.agz+mz*s.gr; show([s.ag], not ac); show([s.mo, s.du], ac); show([s.di], mo > .22); show([s.ds], ac and dis > .05)
        if not ac: t = np.linspace(-1, 1, 17); x = s.yx+t*W; z = zc-W*.42*mc*(1-t*t)+W*.16*mc; settube(s.ag, [(a, s.yuzey(a, b)-.004*H, b) for a, b in zip(x, z)], s.gr*.115*(1-.35*t**4))
        else:
            A = np.linspace(0, TAU, s._na, False); t = np.cos(A); g = np.sin(A); h = s.agw*1.05*mo; m_ = max(-1, min(1, mc)); up = .95-.80*max(0, m_); dn = 1.-.30*max(0, -m_); lin_ = zc+W*.30*m_*t*t-W*.12*m_
            X = s.yx+W*t; Z = np.where(g > 0, lin_+h*up*np.abs(g)**.8, lin_-h*dn*np.abs(g)**.8); s.yama(s.mo, X, Z, .004*H); settube(s.du, [(a, s.yuzey(a, b)-.005*H, b) for a, b in zip(X, Z)], s.gr*.085)
            if mo > .22: Zl = Z.min(); Xd = s.yx+W*.62*t; Zd = np.maximum(Zl+h*.30+h*.34*g, Zl+h*.05+.55*h*(t*t)*.5); s.yama(s.di, Xd, Zd, .0075*H)
            if dis > .05: Zt = Z.max(); q = W*.80; s.yama(s.ds, s.yx+q*np.sign(t)*np.abs(t)**.45, np.minimum(Zt-h*.02-W*.02, Zt-h*.28*dis*(.55-.55*np.sign(g)*np.abs(g)**.45)-W*.03), .0078*H)
        if s.kol:
            kx, kz = s.kol
            for k, T, d in ((-1, L, dirL), (1, R, dirR)):
                show([s.kt[k], s.el[k], s.pr[k]], T is not None)
                if T is None: continue
                a = Vector((k*kx+bx*H*(kz/H)**2, -by*H*(kz/H)**2, kz)); b = Vector(T); d = Vector(d) if d else Vector((k*.16*H, .02*H, -.10*H)); m = (a+b)/2+d; settube(s.kt[k], bez([a, a.lerp(m, .75), b.lerp(m, .6), b], 16), s.kolr); s.el[k].location = b; v = (b-m).normalized(); s.el[k].rotation_mode = 'QUATERNION'; s.el[k].rotation_quaternion = v.to_track_quat('Z', 'Y')
        if s.bacak:
            bx_, bz = s.bacak
            for k, T, dz in ((-1, FL, dizL), (1, FR, dizR)):
                b = Vector(T) if T is not None else Vector((k*bx_*1.1, 0, 0)); b = b+Vector((0, -.02*H, s.ayr*.62)); M = Matrix.Translation(s.ic.location) @ s.ic.rotation_euler.to_matrix().to_4x4(); a = M @ Vector((k*bx_, 0, bz*e)); m = (a+b)/2+Vector((k*.03*H, -.10*H*(.4+dz), .02*H)); settube(s.bt[k], bez([a, a.lerp(m, .7), b.lerp(m, .7), b], 12), s.bacr); s.ay[k].location = b
    def tak(s, o, yuz=True): o.parent = s.f if yuz else s.ic; s.ek.append(o); return o      # sapka, gozluk vb. (koordinatlar govde uzayinda)
    def dunya(s, p):
        """govde uzayindaki noktayi dunyaya cevirir (elde tutulan nesneler icin; pose'dan SONRA cagir)"""
        M = Matrix.LocRotScale(s.root.location, s.root.rotation_euler, s.root.scale) @ Matrix.LocRotScale(s.ic.location, s.ic.rotation_euler, s.ic.scale); return M @ Vector(p)
def yuru(f, hiz=.55, adim=.22, kald=.13):
    """yuruyus: (FL, FR, zip, salla). Ayaklari pose(FL=, FR=)'ye, zip'i pos.z veya kay'a, salla'yi yan'a ver. hiz: kare basina faz; adim kok uzayinda y ekseninde"""
    a = f*hiz; F = lambda p, k: (k, -adim*cs(p), kald*max(0, sn(p))); return F(a, -1), F(a+pi, 1), .05*abs(sn(a)), .07*sn(a)
def ayaklar(FL, FR, x): return (FL[0]*x, FL[1], FL[2]), (FR[0]*x, FR[1], FR[2])

# ================================================================ SAHNE PARCALARI
def gok(name, renkler, bulut='#ffffff', bm=.5, guc=.8, R=150):
    """gokyuzu kubbesi: renkler [(0, ufuk), (.3, ..), (1, tepe)]; bm bulut miktari 0..1. Kamera gorur, isik vermez."""
    m, n, o = newmat(name); g = n('ShaderNodeNewGeometry'); nv = n('ShaderNodeVectorMath', dict(operation='NORMALIZE'), i0=g.outputs[0]); s = n('ShaderNodeSeparateXYZ', i0=nv.outputs[0]); c = n.ramp(s.outputs[2], renkler)
    if bm > 0: mp = n('ShaderNodeMapping', i0=nv.outputs[0]); mp.inputs[3].default_value = (1, 1, 2.6); t = n('ShaderNodeTexNoise', Vector=mp.outputs[0], Scale=3.1, Detail=4.); k = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=t.outputs[0], i1=.68-.22*bm, i2=.80-.18*bm); x = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(x, 0, k.outputs[0]); n.set(x, 6, c); n.set(x, 7, lin(bulut)); c = x.outputs[2]
    e = n('ShaderNodeEmission', Color=c, Strength=guc); n.set(o, 0, e.outputs[0]); q = sphere(name, R, m, None, seg=64); q.visible_diffuse = q.visible_shadow = False; return q
def yildizlar(n=220, R=120, r=.35, renk='#fff3d0', guc=3., zmin=.08):
    c = rng.normal(0, 1, (n*3, 3)); c /= np.linalg.norm(c, axis=1)[:, None]; c = c[c[:, 2] > zmin][:n]; return serp('yildizlar', c*R, r*rng.uniform(.4, 1.2, len(c)), glow('yl', renk, guc))
ICO = np.array([(sn(a)*cs(b), sn(a)*sn(b), cs(a)) for a, b in [(0, 0)]+[(1.107, k*TAU/5) for k in range(5)]+[(pi-1.107, (k+.5)*TAU/5) for k in range(5)]+[(pi, 0)]]); _IF = [(0, 1+k, 1+(k+1) % 5) for k in range(5)]+[(1+k, 6+k, 1+(k+1) % 5) for k in range(5)]+[(6+k, 6+(k+1) % 5, 1+(k+1) % 5) for k in range(5)]+[(11, 6+(k+1) % 5, 6+k) for k in range(5)]
def serp(name, P, r, mat):
    """cok sayida kucuk top tek mesh'te (cakil, yildiz, kar, kum). yerlestir(o, P, r) ile her kare tasinir"""
    n = len(P); o = mesh(name, np.zeros((12*n, 3)), [tuple(i+12*k for i in q) for k in range(n) for q in _IF], mat); yerlestir(o, P, r); return o
def yerlestir(o, P, r): P = np.asarray(P, float); r = np.broadcast_to(r, len(P)); o.data.vertices.foreach_set('co', (P[:, None]+ICO[None]*r[:, None, None]).astype(np.float32).ravel()); o.data.update()
def zemin(name, h, mat, X=(-14, 14), Y=(-9, 26), n=(160, 160)):
    """h(x, y) numpy yukseklik fonksiyonu; mat genelde dokulu(...)"""
    a, b = np.meshgrid(np.linspace(*X, n[0]), np.linspace(*Y, n[1]), indexing='ij'); q = n[1]; return mesh(name, np.stack([a, b, np.broadcast_to(h(a, b), a.shape)], -1).reshape(-1, 3), [(i*q+j, (i+1)*q+j, (i+1)*q+j+1, i*q+j+1) for i in range(n[0]-1) for j in range(q-1)], mat)
def cimen(name, n, X, Y, h, renk='#4fae3c', renk2='#a6e04c', boy=.16, kal=.007, bos=None):
    """zemine cim telleri (n 4000-15000). bos(x, y)->bool: buraya cim koyma"""
    x, y = rng.uniform(*X, n), rng.uniform(*Y, n)
    if bos is not None: k = ~bos(x, y); x, y = x[k], y[k]
    n = len(x); P = np.c_[x, y, h(x, y)]; L = boy*rng.uniform(.5, 1.3, n)[:, None]; d = rng.normal(0, .38, (n, 3)); d[:, 2] = 1; q = np.stack([P-[0, 0, .01], P+d*[.3, .3, 1]*L*.4, P+d*[.7, .7, 1]*L*.75, P+d*L], 1)
    c = bpy.data.hair_curves.new(name); c.add_curves([4]*n); c.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel()); ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.array([1, .9, .6, .1], np.float32)*kal, n))
    C = mixc(np.tile(rgb(renk), (n, 1)), rgb(renk2), rng.uniform(0, 1, n)); a = c.attributes.new('col', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[C, np.ones(n)].astype(np.float32).ravel()); c.materials.append(m_kil_); return link(bpy.data.objects.new(name, c))
m_kil_, _n, _o = newmat('telm'); _a = _n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')); _p = _n('ShaderNodeBsdfPrincipled', Roughness=.65); _n.set(_p, 'Base Color', _a.outputs[0]); _n.set(_p, 'Sheen Weight', .3); _n.set(_o, 0, _p.outputs[0]); m_tel = m_kil_     # fur(..., mat=m_tel)
def bulut(name, sc=1., mat=None, tohum=1, n=9, res=.09):
    r_ = np.random.default_rng(tohum); C = np.c_[np.linspace(-1.1, 1.1, n)+r_.normal(0, .12, n), r_.normal(0, .22, n), r_.uniform(-.05, .28, n)]; R = (.52-.24*np.abs(np.linspace(-1, 1, n))**1.5)*r_.uniform(.85, 1.15, n); o = puffs(name, C, R, res, mat or dokulu('blt', '#ffffff', None, 1., 3., 0, 0, .4, 0, .25)); o.scale = (sc,)*3; return o
def agac(name, renk='#4caf50', renk2='#8fd14f', govde='#8a5a35', boy=1.):
    g = empty(name); tube('ag', bez([(0, 0, -.1), (.05, 0, .5), (-.04, 0, 1.), (0, 0, 1.5)], 10), np.linspace(.17, .10, 10), dokulu(name+'gv', govde, None, .85, 6, .5, .03), g); r_ = np.random.default_rng(len(name)); C = np.array([(0, 0, 2.0), (.45, .1, 1.75), (-.45, 0, 1.72), (.1, -.3, 1.7), (0, .3, 1.8), (.22, 0, 2.35), (-.25, 0, 2.3)])+r_.normal(0, .06, (7, 3)); o = puffs(name+'y', C, np.array([.62, .45, .46, .42, .45, .42, .40]), .08, dokulu(name+'ym', renk, renk2, .9, 3.5, .6, .06, .3, 0, .05)); o.parent = g; g.scale = (boy,)*3; return g
class Toz:
    """toz/duman topaklari: t = Toz(8, '#fff'); her karede t(f, f0, merkez, guc, sure)"""
    def __init__(s, n=8, renk='#ffffff', r=.16): m = dokulu('tozm', renk, None, 1., 3., 0, 0, .5, 0, .15); s.o = [sphere('toz', r, m, None, seg=16, noise=lambda v: v*(1+.10*np.sin(v@np.array([23, 31, 17.])))[:, None]) for _ in range(n)]; s.a = [(k*TAU/n+rng.uniform(-.3, .3), rng.uniform(.6, 1.2), rng.uniform(.1, .7)) for k in range(n)]
    def __call__(s, f, f0, c=(0, 0, 0), guc=1., sure=14):
        t = (f-f0)/sure; show(s.o, 0 <= t < 1)
        if 0 <= t < 1: u = 1-(1-t)**2.2; [(setattr(o, 'location', (c[0]+cs(a)*r*u*guc, c[1]+sn(a)*r*u*guc*.7, c[2]+.05+h*u*guc*.6)), setattr(o, 'scale', ((.35+1.1*u)*(1-t)**.6*guc,)*3)) for o, (a, r, h) in zip(s.o, s.a)]
class Sacil:
    """sacilan parcalar (konfeti, kivilcim, damla, kalp): Sacil(mesh_veya_None, n, mat); her karede s(f, f0, merkez, hiz, yercekimi, sure)"""
    def __init__(s, n=14, mat=None, r=.05, ornek=None): s.o = [kopya(ornek) if ornek else sphere('sac', r, mat, None, seg=12) for _ in range(n)]; (show([ornek], False) if ornek else None); s.d = rng.normal(0, 1, (n, 3)); s.d /= np.linalg.norm(s.d, axis=1)[:, None]; s.d[:, 2] = np.abs(s.d[:, 2])*.9+.35; s.h = rng.uniform(.6, 1.2, n); s.b = [tuple(q.scale) for q in s.o]; s.r0 = [tuple(q.rotation_euler) for q in s.o]
    def __call__(s, f, f0, c=(0, 0, 0), hiz=.12, yer=.008, sure=24, don=.25):
        t = f-f0; show(s.o, 0 <= t < sure)
        if 0 <= t < sure:
            for o, d, h, b, r in zip(s.o, s.d, s.h, s.b, s.r0): o.location = (c[0]+d[0]*h*hiz*t, c[1]+d[1]*h*hiz*t, c[2]+d[2]*h*hiz*t-yer*t*t); q = min(1, (sure-t)/6); o.scale = tuple(v*q for v in b); o.rotation_euler = (r[0], r[1]+don*t*h, r[2]+don*t*.6)
class Yagis:
    """kar / yagmur: Yagis(260, kutu=(9,8,7), r=.03, uzun=1); y(f, merkez, dus=.03, ruzgar=.01)"""
    def __init__(s, n=260, kutu=(9, 8, 7), r=.03, mat=None, uzun=1.): s.k = rng.uniform(0, 1, (n, 3)); s.B = np.array(kutu, float); s.r = r*rng.uniform(.5, 1.2, n); s.o = serp('yagis', s.k*0, s.r, mat or pbr('karm', '#ffffff', .8, Emission_Color='#ffffff', Emission_Strength=.5)); s.o.scale = (1, 1, uzun); s.u = uzun
    def __call__(s, f, c=(0, 0, 2), dus=.03, ruzgar=.01, oran=1.):
        show([s.o], oran > 0); P = (s.k*s.B+np.stack([ruzgar*f+.2*np.sin(f*.05+s.k[:, 0]*9)*(s.u == 1), 0*s.k[:, 0], -dus*f*(.7+.6*s.k[:, 0])], 1)) % s.B-s.B/2+np.array(c); d = np.linalg.norm(P-np.array(camo.location), axis=1); P[:, 2] /= s.u; yerlestir(s.o, P, s.r*(np.arange(len(P)) < oran*len(P))*np.clip((d-1.2)/1., 0, 1))

# ================================================================ RENDER
def calistir(pose):
    """python3 film.py CIKTI KARELER [genislik=270] [ornek=3]. Ayni klasore birden cok islem yazabilir: kareleri paylasirlar. KARELER: 1-600, 1-600:12, 5,60,100"""
    out, fr = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 270; sm_ = int(sys.argv[4]) if len(sys.argv) > 4 else 3; os.makedirs(out, exist_ok=True); fs = []
    for p in fr.split(','):
        st_ = 1
        if ':' in p: p, st_ = p.split(':'); st_ = int(st_)
        a, *b = p.split('-'); fs += range(int(a), int(b[0] if b else a)+1, st_)
    for m in bpy.data.materials:
        try: m.cycles.emission_sampling = 'NONE'
        except Exception: pass
    r = scn.render; r.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = sm_; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'
    c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 6; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_light_tree = False
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('IPLIK', '1')); r.use_persistent_data = True; r.resolution_x = W; r.resolution_y = W*16//9; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'
    for f in fs:
        p = os.path.join(out, f'{f:04d}.exr')
        if os.path.exists(p): continue
        try: os.close(os.open(p+'.k', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        t = time.time(); pose(f); r.filepath = os.path.join(out, f'gecici_{f:04d}.exr'); bpy.ops.render.render(write_still=True); os.replace(r.filepath, p); os.remove(p+'.k'); print('KARE', f, round(time.time()-t, 1), flush=True)
