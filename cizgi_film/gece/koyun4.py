"""UYKUSUZ AY 4: KAZAK - Pitir citten atlarken yunu civiye takilir, kostukca kazak gibi sokulur. Yaprak kurk, karahindiba kurku... sonunda suru ipi bulur ve ona kendi yunlerinden kazak orer.
Planlar koyun4_plan.py dosyasinda."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koyun_kit as KK
from koyun_kit import *
KARE = 944
KESME = (58, 114, 164, 206, 282, 322, 360, 416, 456, 520, 560, 604, 680, 736, 766, 806)
POZ = [(1, 1.), (520, 1.), (521, 1.10), (604, 1.10), (605, 1.05), (680, 1.05), (681, .74), (714, 1.)]
KAPAK = 789
P, T, S, M = PITIR, TOPAK, SIRIK, MINIK; g_ = kirp; nef = lambda f, q=0.: .018*sn(f*.17+q); rk = np.random.default_rng(44)
# kitin gece tepesi kullanilmaz
for o in [KK.TEPE, KK.CIM, *tree(KK.CIT), *tree(KK.YAY), *KK.CICEK, *KK.UZAK, *KK.BLT]:
    try: bpy.data.objects.remove(o)
    except ReferenceError: pass
# ================================================================ CAYIR
def h_(x, y): x, y = np.asarray(x, float), np.asarray(y, float); return .07*np.sin(x*.55+.6)*np.cos(y*.5)+.05*np.sin(x*.23-y*.31+2)+.16*np.maximum(0, y-7)**1.12*(1+.18*np.sin(x*.21+1.3))-.010*np.maximum(0, np.abs(x)-9)**1.6
H = lambda x, y: float(h_(x, y))
def yer(x, y, z=0.): return Vector((x, y, H(x, y)+z))
m_cay = dokulu('cay', '#3f9a3a', '#86c94a', .95, .9, .35, .05, .3); CAY = zemin('cay', h_, m_cay, (-26, 26), (-9, 40), (190, 190))
def cimen4(name, n, X, Y, boy, kal, r1, r2, bos=None):
    x, y = rk.uniform(*X, n), rk.uniform(*Y, n)
    if bos is not None: k = ~bos(x, y); x, y = x[k], y[k]
    n = len(x); PP = np.c_[x, y, h_(x, y)]; L = boy*rk.uniform(.5, 1.35, n)[:, None]; d = rk.normal(0, .36, (n, 3)); d[:, 2] = 1; q = np.stack([PP-[0, 0, .01], PP+d*[.3, .3, 1]*L*.4, PP+d*[.7, .7, .98]*L*.75, PP+d*[1.15, 1.15, .93]*L], 1); c = bpy.data.hair_curves.new(name); c.add_curves([4]*n); c.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel()); ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.array([1, .95, .65, .1], np.float32)*kal, n))
    t = np.clip(.5+.45*np.sin(x*1.1+np.cos(y*.9)*1.7)*np.cos(y*.7+1)+rk.normal(0, .22, n), 0, 1); C_ = mixc(np.tile(rgb(r1), (n, 1)), rgb(r2), t); a = c.attributes.new('col', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[C_, np.ones(n)].astype(np.float32).ravel()); c.materials.append(m_tel); return link(bpy.data.objects.new(name, c))
CIM = [cimen4('cimA', 22000, (-5.5, 5.5), (-4.6, 4.5), .15, .0085, '#3c9a35', '#a4dc55'), cimen4('cimB', 11000, (-9, 10), (4.5, 12), .20, .013, '#3c9a35', '#9ad650')]
# cicekler (tek mesh ornekleri): papatya, lale, mavis
def elp(c, r, R=None, s=9, k=6):
    V = np.array([(sn(pi*i/k)*cs(TAU*j/s), sn(pi*i/k)*sn(TAU*j/s), cs(pi*i/k)) for i in range(k+1) for j in range(s)])*np.array(r); V = V if R is None else V @ np.array(R).T
    return V+np.array(c), [(i*s+j, (i+1)*s+j, (i+1)*s+(j+1) % s, i*s+(j+1) % s) for i in range(k) for j in range(s)]
def topla(name, L, mats):      # L: (V, F, malzeme no) listesi -> tek mesh
    V, F, I, n = [], [], [], 0
    for v, f, m in L: V.append(v); F += [tuple(a+n for a in q) for q in f]; I += [m]*len(f); n += len(v)
    o = mesh(name, np.concatenate(V), F, mats[0]); [o.data.materials.append(m) for m in mats[1:]]; o.data.polygons.foreach_set('material_index', np.array(I)); return o
m_sap = pbr('sap4', '#3f9a3c', .7); m_byz = pbr('byz4', '#fffaf0', .6, Emission_Color='#fffaf0', Emission_Strength=.10); m_sri = pbr('sri4', '#ffbf1f', .6, Emission_Color='#ffb51f', Emission_Strength=.12)
def _sap(h, r=.010): t = np.linspace(0, 1, 6); return np.array([(r*cs(a), r*sn(a), h*q) for q in t for a in np.linspace(0, TAU, 6, False)]), [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(5) for j in range(6)]
def papatya(name, ren, h=.24, r=.075, n=10): return topla(name, [(*_sap(h), 0)]+[(*elp((cs(a)*r, sn(a)*r, h+.012), (r*.62, r*.27, .010), np.array([(cs(a), -sn(a), 0), (sn(a), cs(a), 0), (0, 0, 1)])), 1) for a in np.linspace(0, TAU, n, False)]+[(*elp((0, 0, h+.015), (r*.45, r*.45, r*.26)), 2)], [m_sap, ren, m_sri])
def lale(name, ren, h=.26): return topla(name, [(*_sap(h, .011), 0)]+[(*elp((cs(a)*.022, sn(a)*.022, h+.045), (.036, .036, .062)), 1) for a in np.linspace(0, TAU, 4, False)]+[(*elp((.05*k, 0, .09), (.016, .035, .10), np.array([(cs(.45*k), 0, sn(.45*k)), (0, 1, 0), (-sn(.45*k), 0, cs(.45*k))])), 0) for k in (-1, 1)], [m_sap, ren])
ORN = [papatya('pap', m_byz), lale('lal1', pbr('l1', '#ff4d4d', .5, Coat_Weight=.3)), lale('lal2', pbr('l2', '#ffa62b', .5, Coat_Weight=.3)), papatya('pmb', pbr('pmb4', '#ff7fc0', .6), .20, .06), papatya('mav', pbr('mav4', '#5f8dff', .6), .17, .05, 6)]; CICEK = []
for i in range(210):
    x, y = (rk.uniform(-4.6, 4.6), rk.uniform(-3.6, 4.4)) if i < 120 else (rk.uniform(-8, 9), rk.uniform(4.4, 11)); q = kopya(ORN[rk.choice(5, p=[.42, .14, .12, .16, .16])]); q.location = (x, y, H(x, y)-.01); q.scale = (rk.uniform(.8, 1.3)*(1 if i < 120 else 1.35),)*3; q.rotation_euler = (rk.normal(0, .13), rk.normal(0, .13), rk.uniform(0, 6)); CICEK.append((q, x, y))
for q in ORN: q.location = (0, 0, -30)
def cicek(bos=()): [show([q], not any(math.hypot(x-a, y-b) < r for a, b, r in bos)) for q, x, y in CICEK]
# agaclar, calilar, uzak tepeler, ahir
AGC = [agac('agc%d' % i, *r_, boy=b) for i, (r_, b) in enumerate(((('#3f9f47', '#7cc94f'), 1.6), (('#4aa84a', '#93d354'), 2.0), (('#ff9fc4', '#ffc7dc'), 1.7), (('#3c9a4c', '#74c452'), 2.2), (('#54ad46', '#a0d85a'), 1.8)))]
for o, (x, y) in zip(AGC, ((-4.6, 9.5), (5.2, 11), (-2.2, 14.5), (9.5, 10), (-8.8, 12))): o.location = (x, y, H(x, y)-.05)
TEP = [puffs('tep%d' % i, np.c_[np.linspace(-30, 30, 9), np.zeros(9), rk.uniform(-.5, .9, 9)], rk.uniform(4.6, 6.6, 9), .7, dokulu('tepm%d' % i, a, b, 1., .35, 0, 0, .2, 0, .06)) for i, (a, b) in enumerate((('#5fae5a', '#8fcf6a'), ('#74b98a', '#a3d8a4')))]; TEP[0].location = (0, 40, -.6); TEP[1].location = (6, 58, 1.2)
BLT = [bulut('blt%d' % i, s_, dokulu('bltm%d' % i, '#ffffff', '#fff4ea', 1., 1.5, 0, 0, .3, 0, .35), i+2) for i, s_ in enumerate((3.2, 2.6, 3.8))]
AHR = empty('ahr'); m_krm = dokulu('ahrk', '#d8402f', '#e85a42', .8, 4, .3, .03); m_byt = pbr('ahrb', '#fff4e6', .7); m_cat = dokulu('ahrc', '#7a4a4a', '#8f5a55', .8, 6, .4, .03)
blok('ahg', (0, 0, 1.1), (1.5, 1.7, 1.1), m_krm, AHR, .04); _uc = mesh('ahu', [(-1.5, -1.7, 2.2), (1.5, -1.7, 2.2), (0, -1.7, 3.3), (-1.5, 1.7, 2.2), (1.5, 1.7, 2.2), (0, 1.7, 3.3)], [(0, 1, 2), (3, 5, 4)], m_krm, AHR, False)
for k in (-1, 1): q = blok('ahc', (k*.86, 0, 2.72), (1.10, 1.95, .07), m_cat, AHR, .03); q.rotation_euler = (0, k*.635, 0)
blok('ahk', (0, -1.72, .78), (.62, .04, .78), m_byt, AHR, .02); blok('ahk2', (0, -1.74, .78), (.53, .04, .69), m_krm, AHR, .02)
for a in (-.65, .65): q = blok('ahx', (0, -1.79, .78), (.045, .02, .86), m_byt, AHR, .01); q.rotation_euler = (0, a, 0)
q = donel('ahp', [(.0, 0), (.30, 0), (.30, .06), (0, .06)], m_byt, AHR, 32); q.location = (0, -1.70, 2.55); q.rotation_euler = (pi/2, 0, 0); AHR.location = (3.4, 17.5, H(3.4, 17.5)-.1); AHR.rotation_euler = (0, 0, -.35); AHR.scale = (1.25,)*3
# cit: x boyunca, y = CY0; CIV: civi dunya konumu
CY0 = 2.0; CIT4 = empty('cit4'); m_od = dokulu('od4', '#e2b07c', '#f3cf9e', .8, 5., .5, .02, .1, 0, .05); m_dr = dokulu('dr4', '#c08657', '#d9a673', .85, 5., .5, .02, .1, 0, .04); DRX = (-5.4, -4.05, -2.7, -1.35, .02, 1.36, 2.7, 4.05, 5.4)
for x in DRX: z = H(x, CY0); blok('dir4', (x, CY0, z+.36), (.070, .070, .50), m_dr, CIT4, .03); sphere('dirt4', .094, m_dr, CIT4, (x, CY0, z+.86), 20, (1, 1, .72))
for a, b in zip(DRX, DRX[1:]):
    for z in (.30, .60): za, zb = H(a, CY0), H(b, CY0); o = blok('ray4', ((a+b)/2, CY0-.075, z+(za+zb)/2), ((b-a)/2+.05, .030, .068), m_od, CIT4, .025); o.rotation_euler = (0, -math.atan2(zb-za, b-a)+.012*(-1)**int(z*10+a), 0)
m_civ = pbr('civ', '#c9ccd6', .28, Metallic=.9, Emission_Color='#ffffff', Emission_Strength=.05); CIV = Vector((1.36, CY0-.16, H(1.36, CY0)+.80)); civi = empty('civi', CIT4); civi.location = CIV; tube('civt', [(0, .14, -.03), (0, .0, .0), (.0, -.05, .045)], .013, m_civ, civi); sphere('civb', .030, m_civ, civi, (0, -.055, .05), 16, (1, 1, .55))
def civisal(a=0.): civi.rotation_euler = (a, 0, a*.5)
# ================================================================ GOK, ISIK
GOK4 = gok('gok4', [(0, '#ffffff'), (.12, '#ffffff'), (.40, '#ffffff'), (1, '#ffffff')], '#ffffff', .55, .85); GR4 = [n for n in GOK4.data.materials[0].node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp.elements; GB4 = [n for n in GOK4.data.materials[0].node_tree.nodes if n.type == 'MIX'][0]
HV = dict(gun=(('#dff3ff', '#a9ddff', '#4fa9f2', '#2a76dc'), '#ffffff', .30), altin=(('#ffd9a0', '#ffc09a', '#c79ae0', '#6f74d6'), '#fff0dc', .24), aksam=(('#f28fa0', '#a86fd6', '#4d48b8', '#26257c'), '#c79bea', .08), gece=(('#a06be0', '#7a55dc', '#4438b8', '#20206e'), '#8f7cf0', .05), sabah=(('#ffe3b8', '#ffd3c4', '#8fc6ff', '#4a92ea'), '#fff6ee', .28))
def hava(ad, c=(0, 0, 1), olcek=1.3, e=1., kf=1.):
    r, b, _ = HV[ad]; [setattr(x, 'color', lin(q)) for x, q in zip(GR4, r)]; GB4.inputs[7].default_value = lin(b); show([GOK4], True); show([KK.GOK], False); show([YIL], ad == 'gece')
    I = dict(gun=dict(gunes=2.5, gr='#fff0d4', gyon=(-.55, -.75, 1.05), key=95, kr='#fff2e0', fill=60, fr='#cfe6ff', rim=170, rr='#fff0d0', amb=.62, ar='#bfe0ff'),
             altin=dict(gunes=2.9, gr='#ffc98a', gyon=(.85, -.55, .62), key=90, kr='#ffe0bc', fill=60, fr='#d9c8ff', rim=300, rr='#ffc27a', amb=.66, ar='#e2ccf0'),
             aksam=dict(gunes=.0, key=200, kr='#ffd9c0', fill=90, fr='#a9a4ff', rim=260, rr='#ff9fb0', amb=.52, ar='#8f86ea'),
             gece=dict(gunes=.0, key=230, kr='#fff0dc', fill=105, fr='#a9b4ff', rim=260, rr='#ffe2a8', amb=.52, ar='#8f8cf5'),
             sabah=dict(gunes=2.4, gr='#ffe2ba', gyon=(-.75, -.6, .85), key=95, kr='#ffeed8', fill=60, fr='#d9e2ff', rim=220, rr='#ffe0b0', amb=.6, ar='#d0dcff'))[ad]
    I = dict(I); I['gunes'] *= e; I['key'] *= e*kf; I['amb'] *= .5+.5*e; isik(c, olcek=olcek, kp=(-3.4, -5.2, 4.6), **I)
def bulut4(f): BLT[0].location = (-9+.010*f, 48, 21); BLT[1].location = (9+.008*f, 52, 26.5); BLT[2].location = (1-.006*f, 60, 34)
# ================================================================ YUN: kivircik teller, sokulme maskesi, ciplak beden
HAT = .062      # bir sira yunun genisligi (y ekseni); kuyruktan boyna dogru sokulur
class Soyulan:
    """Koyun K'ye kivircik yun + sokulme ekler. soy(u): 0 tam yunlu .. 1 ciplak. uc(u, f): ipin cikis noktasi (gv uzayi)"""
    def __init__(s, K, n=5200, nb=1700, boy=.105, r1='#ffffff', r2='#ffffff', ten='#ffc3ae'):
        s.K = K; g = np.array(K.g); s.y0, s.y1 = g[1]*1.16, -g[1]*1.16; s.rr = (g[0]+g[2])/2*1.05
        m0 = K.my; nt = m0.node_tree; nd = N(nt); out = [q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'][0]; bs = out.inputs[0].links[0].from_socket; at = nd('ShaderNodeAttribute', dict(attribute_name='ky', attribute_type='GEOMETRY')); s.val = nd('ShaderNodeValue'); s.val.outputs[0].default_value = 9.; mk = nd.math('GREATER_THAN', at.outputs['Fac'], s.val.outputs[0]); m1 = m0.copy(); K.yun.data.materials.clear(); K.yun.data.materials.append(m1)      # bas ve kuyruk yunu maskesiz kalir
        nt.nodes.remove(at); [nt.nodes.remove(q) for q in (s.val,)]; [nt.nodes.remove(q) for q in [q for q in nt.nodes if q.type == 'MATH' and q.operation == 'GREATER_THAN']]
        nt = m1.node_tree; nd = N(nt); s._mask(nt, nd); s.v1 = s._v
        me = K.yun.data; V = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a = me.attributes.new('ky', 'FLOAT', 'POINT'); a.data.foreach_set('value', s.ky(V).astype(np.float32))
        s.tel = [s._tel(K.yun, n, boy, r1, r2, True), s._tel(K.sac, nb, boy*.82, r1, r2, False), s._tel([q for q in K.kuy.children][0], 260, boy*.75, r1, r2, False)]
        # ciplak beden
        m_ten = dokulu(K.kok.name+'tn', ten, '#ffd2c2', .62, 4., .15, .01, .35, .05, .05); s.cip = sdf('cip', lambda Q: smin(smin(ell(Q, (0, .03, 0), (g[0]*.72, g[1]*.86, g[2]*.74)), ell(Q, (0, g[1]*.45, -.005), (g[0]*.70, g[1]*.45, g[2]*.76)), .05), ell(Q, (0, -g[1]*.62, .03), (g[0]*.46, g[1]*.38, g[2]*.60)), .06), tuple(-g*1.05), tuple(g*1.05), .022, m_ten); s.cip.parent = K.gv
        s.ben = [duzyuzey('ben', [(x*.105, z*.105) for x, z in KALP], .012, pbr('benm', '#e8788a', .7), K.gv, .003) for _ in (0, 1)]
        for o, k in zip(s.ben, (-1, 1)): x = k*g[0]*.685; o.location = (x, g[1]*.52, g[2]*.18); o.rotation_euler = (pi/2, 0, k*pi/2)
        s.ip = tube('ipk', [(0, 0, 0)]*70, .021, s.tel[0].data.materials[0] if False else pbr(K.kok.name+'ip', r1, .85, Sheen_Weight=.6, Emission_Color=r1, Emission_Strength=.05), K.gv); s.hep = [*s.tel, s.cip, *s.ben, s.ip]; K.hep = [q for q in K.hep if q not in s.hep and q.type != 'EMPTY']
    def _mask(s, nt, nd):
        out = [q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'][0]; bs = out.inputs[0].links[0].from_socket; at = nd('ShaderNodeAttribute', dict(attribute_name='ky', attribute_type='GEOMETRY')); s._v = nd('ShaderNodeValue'); s._v.outputs[0].default_value = 9.; nd.set(out, 0, nd('ShaderNodeMixShader', i0=nd.math('GREATER_THAN', at.outputs['Fac'], s._v.outputs[0]), i1=bs, i2=nd('ShaderNodeBsdfTransparent').outputs[0]).outputs[0])
    def ky(s, V): return V[:, 1]-HAT*((np.arctan2(V[:, 2], V[:, 0])/TAU+.25) % 1)
    def _tel(s, o, n, L, r1, r2, mask):      # kucuk bukleler: yuzeyden cikan yarim sarmal teller
        m = o.data; m.calc_loop_triangles(); V = np.empty(len(m.vertices)*3); m.vertices.foreach_get('co', V); V = V.reshape(-1, 3); NN = np.empty(len(V)*3); m.vertices.foreach_get('normal', NN); NN = NN.reshape(-1, 3); TT = np.empty(len(m.loop_triangles)*3, int); m.loop_triangles.foreach_get('vertices', TT); TT = TT.reshape(-1, 3); A = np.linalg.norm(np.cross(V[TT[:, 1]]-V[TT[:, 0]], V[TT[:, 2]]-V[TT[:, 0]]), axis=1); t = rk.choice(len(TT), n, p=A/A.sum()); w = rk.dirichlet((1, 1, 1), n)[..., None]; Q = (V[TT[t]]*w).sum(1); Nn = (NN[TT[t]]*w).sum(1); Nn /= np.linalg.norm(Nn, axis=1, keepdims=True)
        e1 = np.cross(Nn, rk.normal(0, 1, (n, 3))); e1 /= np.linalg.norm(e1, axis=1, keepdims=True); e2 = np.cross(Nn, e1); k = 8; tq = np.linspace(0, 1, k); L_ = (L*rk.uniform(.6, 1.25, n))[:, None]; ph = rk.uniform(0, TAU, n)[:, None]; tur = rk.choice((-1, 1), n)[:, None]; pts = []
        for j, q in enumerate(tq): a = ph+tur*q*TAU*1.15; r = L_*.26*(1-.35*q); pts.append(Q-Nn*.012+Nn*L_*(.62*q-.20*q*q)+(e1*(np.cos(a)-np.cos(ph))+e2*(np.sin(a)-np.sin(ph)))*r)
        q = np.stack(pts, 1); c = bpy.data.hair_curves.new('yuntel'); c.add_curves([k]*n); c.attributes['position'].data.foreach_set('vector', q.astype(np.float32).ravel()); ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.linspace(1, .55, k).astype(np.float32)*.0085, n))
        C_ = mixc(np.tile(rgb(r1), (n, 1)), rgb(r2), rk.uniform(0, 1, n))*rk.uniform(.86, 1.06, (n, 1)); a = c.attributes.new('col', 'FLOAT_COLOR', 'CURVE'); a.data.foreach_set('color', np.c_[np.clip(C_, 0, 1), np.ones(n)].astype(np.float32).ravel())
        mt, nd, ou = newmat('yt'); at = nd('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')); b = nd('ShaderNodeBsdfPrincipled', Roughness=.9, i0=at.outputs[0]); nd.set(b, 'Sheen Weight', .5); nd.set(b, 'Emission Color', at.outputs[0]); nd.set(b, 'Emission Strength', .07); nd.set(ou, 0, b.outputs[0])
        if mask: s.tky = s.ky(Q); s.tr = ra; s.tr0 = np.tile(np.linspace(1, .55, k).astype(np.float32)*.0085, (n, 1)); s.tc = c; s.tv = None      # saydamlik yerine kil kalinligi: Cycles 5.3 saydam kilda cokuyor
        c.materials.append(mt); return link(bpy.data.objects.new('yuntel', c), o)
    def esik(s, u): return s.y0+(s.y1-s.y0)*u
    def uc(s, u):       # helisin ucu: aci ve konum
        y = s.esik(u); a = -((y/HAT) % 1)*TAU-pi/2; q = min(1, abs(y)/abs(s.y0)); r = s.rr*math.sqrt(max(.05, 1-q*q*.96)); g = s.K.g; return Vector((r*cs(a)*g[0]/s.rr, y, r*sn(a)*g[2]/s.rr)), a
    def _telkes(s, v):
        if s.tv != v: s.tr.data.foreach_set('value', (s.tr0*np.clip((v-s.tky)/.02, 0, 1)[:, None]).astype(np.float32).ravel()); s.tc.update_tag(); s.tv = v
    def soy(s, u=0., cip=True):
        yv = u < .995; v = s.esik(u) if u > .002 else 9.; s.v1.outputs[0].default_value = v; s._telkes(v); show([s.K.yun, s.tel[0]], yv); show(s.tel[1:], True); show([s.cip, *s.ben], u > .002); show([s.ip], .004 < u < .995)
        if .004 < u < .995:      # kenarda iki sira gevsek ip
            p0, a0 = s.uc(u); t = np.linspace(0, 1, 70); y = s.esik(u)-HAT*.9*t; a = a0+t*TAU*1.9; q = np.minimum(1, np.abs(y)/abs(s.y0)); r = np.sqrt(np.maximum(.05, 1-q*q*.96))*1.04; g = s.K.g; settube(s.ip, np.c_[r*np.cos(a)*g[0], y, r*np.sin(a)*g[2]], .021)
    def gizle(s): show(s.hep, False)
SY = {P: Soyulan(P, 5600, 1900, .105, '#fff4df', '#ffe9c9'), T: Soyulan(T, 7600, 2100, .120, '#f1eeff', '#d9d2ff'), S: Soyulan(S, 5200, 1500, .105, '#dff4ff', '#bfe3f7'), M: Soyulan(M, 5200, 1500, .105, '#ffe3ec', '#ffc6da')}
RNK = {P: '#fff0d6', T: '#cfc4ff', S: '#a9dcf7', M: '#ffb3cf'}
def koy(K, pos, yaw=0., u=0., **k): K.pose(pos, yaw, **k); SY[K].soy(u)
def gvM(K): return Matrix.LocRotScale(K.kok.location, K.kok.rotation_euler, K.kok.scale) @ Matrix.LocRotScale(K.gv.location, K.gv.rotation_euler, K.gv.scale)
def ucD(K, u): return gvM(K) @ SY[K].uc(u)[0]       # ip ucunun dunya konumu
def basD(K, p): B = K.bas; b = K.boy; return gvM(K) @ Matrix.LocRotScale(b.location, b.rotation_euler, b.scale) @ Matrix.LocRotScale(B.root.location, B.root.rotation_euler, B.root.scale) @ Matrix.LocRotScale(B.ic.location, B.ic.rotation_euler, B.ic.scale) @ Vector(p)
AGZ, GZS, GZG, BRN = (0, -.25, .14), (-.138, -.24, .30), (.138, -.24, .30), (0, -.27, .255)
# ip: iki nokta arasinda sarkan, dalgalanan yun ipligi
IPL = {K: tube('ipl', [(0, 0, 0)]*64, .017, pbr('iplm', RNK[K], .85, Sheen_Weight=.6, Emission_Color=RNK[K], Emission_Strength=.08)) for K in SURU}
def ip(K, A, B, sark=.2, dalga=0., f=0., r=.017, yerde=True, faz=0.):
    show([IPL[K]], True); A, B = np.array(A), np.array(B); t = np.linspace(0, 1, 64); Q = A[None]*(1-t[:, None])+B[None]*t[:, None]; w = np.sin(pi*t)*dalga; Q[:, 2] += -sark*4*t*(1-t)+w*np.sin(t*15-f*.8+faz); Q[:, 0] += w*.6*np.sin(t*11-f*.6+1+faz); Q[:, 1] += w*.5*np.cos(t*13-f*.7+faz)
    if yerde: Q[:, 2] = np.maximum(Q[:, 2], h_(Q[:, 0], Q[:, 1])+.05)
    settube(IPL[K], Q, r)
# ================================================================ YAPRAK KURK (3 isirik) + cali
def yaprakmesh(name, PN, mats, boy=.15):
    L = []
    for i, (p, n_, geri) in enumerate(PN):
        n_ = np.array(n_)/np.linalg.norm(n_); d = np.array(geri)-n_*np.dot(geri, n_); d = d/np.linalg.norm(d)+n_*.55; d /= np.linalg.norm(d); y = np.cross(n_, d); y /= np.linalg.norm(y); n2 = np.cross(d, y); b = boy*rk.uniform(.75, 1.25); t = np.linspace(0, 1, 6); w = np.sin(pi*t**.8)*.36*b; V = []
        for a, ww in zip(t, w): c = np.array(p)+d*a*b+n2*(-.25*a*a*b); V += [c-y*ww+n2*ww*.35, c, c+y*ww+n2*ww*.35]
        L.append((np.array(V), [(3*j+k, 3*j+k+1, 3*j+k+4, 3*j+k+3) for j in range(5) for k in (0, 1)], int(rk.integers(len(mats)))))
    return topla(name, L, mats)
YM = [pbr('yp%d' % i, c, .6, Sheen_Weight=.3, Emission_Color=c, Emission_Strength=.04) for i, c in enumerate(('#3f9f3a', '#5cb544', '#8fd04c', '#2f8a4a'))]; YAP = []
_g = np.array(P.g); _Q = fib(300, (1, 1, 1)); _Q = _Q[_Q[:, 1] > -.80]
for gr_ in range(3): sec = np.digitize(_Q[:, 1]+.12*np.sin(5*_Q[:, 0]+3*_Q[:, 2]), (-.18, .42)) == 2-gr_; o = yaprakmesh('yap', [(q*_g*(.80, .92, .82), q/_g, (0, 1, -.35)) for q in _Q[sec]], YM, .19); o.parent = P.gv; YAP.append(o)      # 0: arka, 1: orta, 2: on
YSC = [kopya(ORN[k], P.gv) for k in (0, 3, 4, 1, 0)]; [(setattr(o, 'location', p), setattr(o, 'rotation_euler', r)) for o, p, r in zip(YSC, ((.0, -.12, .20), (.17, .05, .14), (-.18, .10, .13), (.02, .22, .17), (-.13, -.16, .13)), ((-.1, .1, 0), (0, .7, 0), (0, -.8, 1), (.4, 0, 0), (-.2, -.6, 0)))]
TAC = kopya(ORN[0], P.bas.ic); TAC.location = (.16, -.10, .60); TAC.rotation_euler = (.5, .5, 0); TAC.scale = (1.5,)*3
def yaprak(n):      # n: kac parca kaldi (3 tam .. 0 yok)
    for i, o in enumerate(YAP): show([o], i >= 3-n)
    show([YSC[3]], n >= 3); show([YSC[1], YSC[2]], n >= 2); show([YSC[0], YSC[4]], n >= 1); show([TAC], n >= 1)
CAL = empty('cal'); _c = [(0, 0, .30), (.42, .05, .26), (-.42, .0, .27), (.20, -.22, .24), (-.20, -.25, .22), (.05, .1, .58), (.32, .1, .46), (-.30, .08, .48)]; q = puffs('cal', np.array(_c), np.array([.34, .30, .30, .27, .28, .30, .26, .27]), .05, dokulu('calm', '#2f8a3c', '#4faf45', .9, 5, .5, .04, .3)); q.parent = CAL
_f = fib(330, (1, 1, 1)); _PN = [(np.array(_c[i % 8])+q*(.29+.02*(i % 3)), q, (0, .1, 1)) for i, q in enumerate(_f) if (np.array(_c[i % 8])+q*.3)[2] > .02]; q = yaprakmesh('calyp', _PN, YM, .15); q.parent = CAL
PRC = Sacil(16, None, ornek=yaprakmesh('prc', [((0, 0, 0), (0, -1, .2), (0, .1, 1))], YM[1:2], .12))
# ================================================================ KARAHINDIBA: ucusan tohumlar (tel) + tarla
m_toh, _n, _o = newmat('toh'); _p = _n('ShaderNodeBsdfPrincipled', Roughness=.9, i0=lin('#f3e9da')); _n.set(_p, 'Emission Color', lin('#fff6e6')); _n.set(_p, 'Emission Strength', .07); _n.set(_o, 0, _p.outputs[0]); KIL = 15
class Tohum:
    """n tohum: sap + semsiye kili. yer(P, yon, boy): n x 3 konum, n x 3 birim yon, n boy (0: gizli)"""
    def __init__(s, n, kal=.0042):
        s.n = n; c = bpy.data.hair_curves.new('tohum'); c.add_curves([3]*(n*(KIL+1))); s.c = c; s.o = link(bpy.data.objects.new('tohum', c)); c.materials.append(m_toh); ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); s.ra = ra; a = np.arange(KIL)*TAU/KIL; s.ca, s.sa = np.cos(a), np.sin(a); s.kal = kal; s.jit = rk.uniform(.8, 1.2, (n, KIL)); s.r0 = np.tile(np.array([[1.4, 1.1, .9]]+[[.9, .7, .35]]*KIL, np.float32).ravel()*kal, n)
    def yer(s, Q, Y, B):
        n = s.n; Q, Y, B = np.asarray(Q, float), np.asarray(Y, float), np.broadcast_to(B, n).astype(float); ref = np.where(np.abs(Y[:, 2:3]) < .9, np.array([[0, 0, 1.]]), np.array([[1., 0, 0]])); e1 = np.cross(Y, ref); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)+1e-9; e2 = np.cross(Y, e1); b = B[:, None]; U = Q+Y*b
        A = np.empty((n, KIL+1, 3, 3), np.float32); A[:, 0] = np.stack([Q, Q+Y*b*.5, U], 1); d = e1[:, None]*s.ca[None, :, None]+e2[:, None]*s.sa[None, :, None]; L = (b*.62*s.jit)[..., None]; A[:, 1:, 0] = U[:, None]; A[:, 1:, 1] = U[:, None]+d*L*.55+Y[:, None]*L*.30; A[:, 1:, 2] = U[:, None]+d*L+Y[:, None]*L*.42
        s.c.attributes['position'].data.foreach_set('vector', A.ravel()); s.ra.data.foreach_set('value', s.r0*np.repeat(np.clip(B/.10, 0, 1.2), (KIL+1)*3).astype(np.float32)); s.o.data.update_tag(); show([s.o], True)
NT = 1050; TOH = Tohum(NT, .0021); TY = fib(NT+60, (1, 1, 1)); TY = TY[TY[:, 1] > -.995][:NT]; TY = np.r_[TY, TY[:max(0, NT-len(TY))]]; TJ = rk.uniform(0, 1, NT); TJ2 = rk.normal(0, 1, (NT, 3))
def karahindiba(name, n=90, r=.10):      # duran cicek: sap + top + tohumlar (tek tel nesnesi)
    e = empty(name); tube('khs', bez([(0, 0, 0), (.01, 0, .12), (-.01, 0, .24), (0, 0, .36)], 8), .011, m_sap, e); sphere('khb', .028, dokulu('khm', '#8a9a4a', '#a8b060', .8), e, (0, 0, .37), 14); t = Tohum(n, .0017); D_ = fib(n, (1, 1, 1)); t.yer(np.array([(0, 0, .37)])+D_*.024, D_, r); t.o.parent = e; return e, t.o
_kh, _kt = karahindiba('kh0'); KHN = []
def kh_kopya(): e = empty('kh'); [kopya(c, e) for c in _kh.children]; return e
for i in range(84): KHN.append(kh_kopya())
_kh.location = (0, 0, -30); KHX = [(float(a), float(b), float(c), float(d)) for a, b, c, d in zip(rk.uniform(-2.6, 2.6, 84), np.linspace(-3.1, 7.5, 84)+rk.uniform(-.2, .2, 84), rk.uniform(.85, 1.35, 84), rk.uniform(0, 6, 84))]
def tarla(f, var=True, patla=None, bos=()):      # patla(x, y) -> True ise tohumlari ucmus (yalniz sap)
    for e, (x, y, s_, p_) in zip(KHN, KHX):
        v = var and not any(math.hypot(x-a, y-b) < r for a, b, r in bos); show(list(e.children), v)
        if v: e.location = yer(x, y, -.01); e.scale = (s_,)*3; e.rotation_euler = (.06*sn(f*.10+p_), .08*sn(f*.08+p_*2), p_); (show([c for c in e.children if c.type == 'CURVES'], False) if patla and patla(x, y) else None)
# ================================================================ KAZAK: cizgili orgu govde, dort kol, boyunluk
SER = ['#fff0d6', '#b7a6ff', '#86cdf5', '#ff94bd']
def orgu(name, eksen=1, sik=5.2, renkler=SER, us=74., vs=46.):
    m, n, o = newmat(name); tc = n('ShaderNodeTexCoord').outputs[3]; x = n('ShaderNodeSeparateXYZ', i0=tc); q = n.math('FRACT', n.math('MULTIPLY', x.outputs[eksen], sik)); r = n('ShaderNodeValToRGB', i0=q); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements
    while len(e) < len(renkler): e.new(.5)
    for i, y in enumerate(e): y.position = i/len(renkler); y.color = lin(renkler[i])
    a = n.math('ARCTAN2', x.outputs[2 if eksen == 1 else 1], x.outputs[0]); u = n.math('MULTIPLY', a, us/TAU); v = n.math('MULTIPLY', x.outputs[eksen], vs); zz = n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', u), .5)); w = n.math('SINE', n.math('MULTIPLY', n.math('ADD', v, n.math('MULTIPLY', zz, 1.5)), TAU)); k = n.math('MULTIPLY', n.math('ADD', w, 1.), n.math('SUBTRACT', 1., n.math('MULTIPLY', n.math('POWER', n.math('ABSOLUTE', n.math('SUBTRACT', zz, .25)), 1.5), 7.)))
    c2 = n('ShaderNodeMix', dict(data_type='RGBA', blend_type='MULTIPLY')); n.set(c2, 0, n.math('SUBTRACT', .46, n.math('MULTIPLY', k, .23), True)); n.set(c2, 6, r.outputs[0]); n.set(c2, 7, lin('#8a6a80')); b = n('ShaderNodeBsdfPrincipled', Roughness=.95, i0=c2.outputs[2]); n.set(b, 'Sheen Weight', .6); n.set(b, 'Emission Color', r.outputs[0]); n.set(b, 'Emission Strength', .06); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.7, Distance=.012, Height=k).outputs[0]); n.set(o, 0, b.outputs[0]); return m
m_kzk = orgu('kzk'); m_lst = orgu('lst', 1, .01, ['#ff94bd']*2, 40., 3.); KZG = empty('kzg', P.gv); KY0, KY1 = -.425, .375; _y = np.r_[np.linspace(KY0, -.33, 12), np.linspace(-.315, KY1, 32)]; _a72 = np.linspace(0, TAU, 72, False)
_kp = np.array([(-.425, .012), (-.418, .070), (-.395, .125), (-.36, .175), (-.31, .220), (-.24, .265), (-.14, .297), (.05, .305), (.22, .285), (.32, .250), (.375, .215)]); _r = np.interp(_y, _kp[:, 0], _kp[:, 1]); _r[12:] = np.convolve(np.pad(_r, 2, 'edge'), np.ones(5)/5, 'valid')[12:]; _z = .030*np.clip((-.12-_y)/.28, 0, 1)**1.3
KZV = np.stack([_r[:, None]*np.cos(_a72)*1.0, np.repeat(_y[:, None], 72, 1), _r[:, None]*.94*np.sin(_a72)+_z[:, None]], -1); KZ = [mesh('kz', KZV.reshape(-1, 3), [(i*72+j, i*72+(j+1) % 72, (i+1)*72+(j+1) % 72, (i+1)*72+j) for i in range(43) for j in range(72)], m_kzk, KZG)]
def _hlk(y, r, k, mat): a = np.linspace(0, TAU, 40, False); return tube('kzl', [(r*cs(q), 0, r*.94*sn(q)) for q in a], k, mat, KZG, True)
KZ += [_hlk(0, .215, .040, m_lst), _hlk(0, .20, .040, m_lst)]; m_yk = orgu('yk', 2, .01, ['#ff94bd']*2, 44., 3.); YKA = empty('yka', KZG); YKA.location = (0, -.292, .098); YKA.rotation_euler = (.14, 0, 0); YK = [tube('yk', [(r*cs(q), r*.93*sn(q), z) for q in np.linspace(0, TAU, 44, False)], k, m_yk, YKA, True) for r, k, z in ((.190, .050, -.012), (.196, .044, .030))]; KZ += YK
KZK = {}
for q in P.bac: m_ = orgu('kzkol', 2, 7.5, SER, 26., 60.); KZK[q] = tube('kzkol', [(0, 0, 0)]*8, .088, m_, P.kok); KZK[q, 'm'] = tube('kzman', [(0, 0, 0)]*20, .026, pbr('mnt', '#ff94bd', .9, Sheen_Weight=.6), P.kok, True)
def kazak(v=1., kol=1.):      # v: 1 giyili, 0 yok, arasi: kuyruktan one dogru cekiliyor. kol: kollar. P.pose'dan sonra
    show(KZ, v > 0); show(list(KZK.values()), v > 0 and kol > .02)
    if v <= 0: return
    lim = KY1+(KY0-KY1)*v; V = KZV.copy(); d = np.clip(lim-V[..., 1], 0, 1); V[..., 1] = np.maximum(V[..., 1], lim-.10*d); b = 1+.10*np.sin(d*60)*np.clip(d*8, 0, 1); V[..., 0] *= b; V[..., 2] *= b; rl = float(np.interp(lim, _y, _r)); k_r = d > .02
    if v < .98: V[..., 0] = np.where(k_r, np.sign(V[..., 0])*np.maximum(np.abs(V[..., 0]), rl*.96*np.abs(np.cos(_a72))[None]), V[..., 0]); V[..., 2] = np.where(k_r, np.sign(V[..., 2])*np.maximum(np.abs(V[..., 2]), rl*.90*np.abs(np.sin(_a72))[None]), V[..., 2])
    KZ[0].data.vertices.foreach_set('co', V.astype(np.float32).ravel()); KZ[0].data.update(); KZ[1].location = (0, KY1, 0); KZ[2].location = (0, lim, float(np.interp(lim, _y, _z))); KZ[2].scale = (rl/.20, 1, rl/.20); show([KZ[2]], v < .97); q = min(1.1, max(0, back((v-.86)/.14))); YKA.scale = (1, 1, max(.01, q)); show(YK, v > .87)
    if kol <= .02: return
    for q, t in P.bac.items():
        pp = np.array([p.co[:3] for p in t.data.splines[0].points]); n = 6; Q = pp[:n+1]; Q = np.array([np.interp(np.linspace(0, n-.6, 8), np.arange(len(pp)), pp[:, i]) for i in range(3)]).T; settube(KZK[q], Q, np.linspace(.108, .086, 8)*kol); e = Q[-1]; d = Q[-1]-Q[-2]; d /= np.linalg.norm(d)+1e-9; x = np.cross(d, (0, 1, 0)); x /= np.linalg.norm(x)+1e-9; y = np.cross(d, x); a = np.linspace(0, TAU, 20, False); settube(KZK[q, 'm'], e+np.outer(np.cos(a), x)*.080+np.outer(np.sin(a), y)*.080*kol, .026*kol)
# orulmekte olan parca (duz bant), sisler, yun yumagi
SIS = []
for k in (-1, 1): e = empty('sis'); tube('sist', [(0, 0, -.42), (0, 0, .42)], .017, pbr('sism', '#f2c078', .35, Coat_Weight=.6), e); sphere('sisb', .042, pbr('sisb', '#ff5a6a', .35, Coat_Weight=.6), e, (0, 0, -.43), 18); SIS.append(e)
PAR = mesh('par', [(-.30+.60*j/20, 0, -i/30) for i in range(31) for j in range(21)], [(i*21+j, i*21+j+1, (i+1)*21+j+1, (i+1)*21+j) for i in range(30) for j in range(20)], orgu('parm', 2, 5.2, SER, 74., 46.))
def parca(f, c, boy, yaw=0.): show([PAR], boy > .02); x = np.linspace(-.30, .30, 21); z = np.linspace(0, 1, 31); X, Z = np.meshgrid(x, z); V = np.stack([X, .05*np.sin(Z*5-f*.35)*Z-.06*Z, -Z*boy], -1).reshape(-1, 3); PAR.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); PAR.data.update(); PAR.location = c; PAR.rotation_euler = (0, 0, yaw)
YUM = empty('yum'); sphere('yumc', .30, pbr('yumcm', RNK[P], .9), YUM, seg=32); _lp = []
for i in range(34): R_ = Matrix.Rotation(rk.uniform(0, 6), 3, 'X') @ Matrix.Rotation(rk.uniform(0, 6), 3, 'Y'); a = np.linspace(0, TAU, 40, False); of = rk.uniform(-.14, .14); rr = math.sqrt(.312**2-of*of); _lp.append(tube('yuml', [R_ @ Vector((rr*cs(q), rr*sn(q), of)) for q in a], .022, [IPL[K].data.materials[0] for K in SURU][int(rk.choice(4, p=[.55, .15, .15, .15]))], YUM, True))
# kalpler, isilti, toz, goz yasi, nefes
_kl = duzyuzey('kalp4', [(x*.22, z*.22) for x, z in KALP], .05, pbr('kalp4m', '#ff5f86', .4, Coat_Weight=.4, Emission_Color='#ff5f86', Emission_Strength=.25), None, .012); KLP = [kopya(_kl) for _ in range(7)]; show([_kl], False)
def kalpler(f, f0, c, n=6, ara=6, yay_=.6, boy=1.): 
    for i in range(n): t = (f-f0-i*ara)/34; o = KLP[i]; v = 0 < t < 1; show([o], v); o.location = Vector(c)+Vector((yay_*sn(i*2.4+1)+.10*sn(t*7+i), -.1*(i % 3), 1.25*t)); o.scale = (boy*min(1, t*6)*min(1, (1-t)*4)*(.8+.1*(i % 4)),)*3; o.rotation_euler = (pi/2, .2*sn(t*6+i), 0)
TZ = Toz(14, '#d9c9a0', .17); m_su = pbr('su4', '#7fd0ff', .08, Coat_Weight=1., Emission_Color='#7fd0ff', Emission_Strength=.25); YAS = [sphere('yas', .030, m_su, None, seg=16, noise=lambda v: np.c_[v[:, 0]*(1-.55*np.clip(v[:, 2], 0, 1)), v[:, 1]*(1-.55*np.clip(v[:, 2], 0, 1)), v[:, 2]*1.45]) for _ in range(5)]
def yas(i, p, s_=1.): show([YAS[i]], s_ > .02); YAS[i].location = p; YAS[i].scale = (s_,)*3
m_nf, _n, _o = newmat('nf4'); _lw = _n('ShaderNodeLayerWeight', Blend=.45); _k = _n.math('MULTIPLY', _n.math('POWER', _n.math('SUBTRACT', 1., _lw.outputs[1]), 1.9), .20); _n.set(_o, 0, _n('ShaderNodeMixShader', i0=_k, i1=_n('ShaderNodeBsdfTransparent').outputs[0], i2=_n('ShaderNodeEmission', Color=lin('#ffffff'), Strength=.95).outputs[0]).outputs[0]); m_tz4, _n, _o = newmat('tz4'); _lw = _n('ShaderNodeLayerWeight', Blend=.45); _k = _n.math('MULTIPLY', _n.math('POWER', _n.math('SUBTRACT', 1., _lw.outputs[1]), 1.6), .22); _n.set(_o, 0, _n('ShaderNodeMixShader', i0=_k, i1=_n('ShaderNodeBsdfTransparent').outputs[0], i2=_n('ShaderNodeEmission', Color=lin('#fff3d6'), Strength=.80).outputs[0]).outputs[0]); [(q.data.materials.clear(), q.data.materials.append(m_tz4), setattr(q, 'visible_shadow', False)) for q in TZ.o]
NEF = [sphere('nef', .16, m_nf, None, seg=20) for _ in range(14)]; [setattr(q, 'visible_shadow', False) for q in NEF]
def nefes(f, f0, A, B, n=14, dur=14, sc=1., ara=1.2):
    A, B = Vector(A), Vector(B)
    for i in range(n): t = (f-f0-i*ara)/dur; o = NEF[i]; v = 0 < t < 1; show([o], v); (setattr(o, 'location', A.lerp(B, t**.8)+Vector((.10*sn(i*2.1)*t, 0, .22*t*sn(i*1.7)))), setattr(o, 'scale', (sc*(.25+1.5*t)*min(1, (1-t)*3),)*3)) if v else None
# kelebek
KLB = []
for i, ren in enumerate(('#ffb52e', '#6fb8ff')):
    e = empty('klb'); sphere('klg', .017, m_kara, e, seg=12, scale=(.8, 2.6, .8)); W_ = []; mw_ = pbr('klm%d' % i, ren, .5, Emission_Color=ren, Emission_Strength=.15)
    for s_ in (-1, 1): w = empty('klw', e); W_.append(w); a = np.linspace(0, TAU, 20, False); V = np.r_[np.c_[.052+.050*np.cos(a), -.03+.05*np.sin(a), 0*a], np.c_[.040+.036*np.cos(a), .034+.036*np.sin(a), 0*a]]*np.array([s_, 1, 1]); mesh('klk', V, [tuple(range(20)), tuple(range(20, 40))], mw_, w, False)
    KLB.append((e, W_))
def kelebek(f, i, C_, R=(1.0, .7, .3), hz=.05, sc=1.7): e, W_ = KLB[i]; show([e], True); a = f*hz*(1 if i else -1)+i*2.1; e.location = Vector(C_)+Vector((R[0]*cs(a), R[1]*sn(a), R[2]*sn(a*2.3+i)+.05*sn(f*.6))); e.rotation_euler = (-.35, 0, a if i else a+pi); e.scale = (sc,)*3; [setattr(w, 'rotation_euler', (0, -s_*1.05*abs(sn(f*.95+i)), 0)) for s_, w in zip((-1, 1), W_)]
UCT = Tohum(170, .0024); UD = rk.uniform(0, 1, (170, 3)); TEK = Tohum(1, .0040); LF = [yaprakmesh('lf', [((0, 0, 0), (0, -.3, 1), (.9*k, -.6, -.1))], YM[:1], .15) for k in (1, -1, 1)]
HEPSI = [UCT.o, TEK.o, *LF, *IPL.values(), *YAP, *YSC, TAC, *KZ, *KZK.values(), *SIS, PAR, YUM, *KLP, *TZ.o, *PRC.o, *YAS, *NEF, TOH.o, *[e for e, _ in KLB], AY.k.root, CAL]
def sifirla(): [(k.gizle(), SY[k].gizle()) for k in SURU]; AY.gizle(); show(HEPSI, False)
def dunya(f, cit=True, bos=(), agac_=True): show([CAY, *CIM, *TEP, *BLT, AHR], True); show(AGC, agac_); show([CIT4], cit); cicek(bos); bulut4(f); tarla(f, False); civisal(0)
def kurk(K, prog=1., boy=.13, kab=1.):      # karahindiba kurku: K pozundan sonra
    M4 = gvM(K); g = np.array(K.g); Q = TY*g*(.74, .84, .76); Q = np.c_[Q, np.ones(NT)] @ np.array(M4).T; R3 = np.array(M4.to_3x3().normalized()); Y = TY/g; Y /= np.linalg.norm(Y, axis=1, keepdims=True); Y = Y @ R3.T; b = np.clip((prog*1.15-TJ)/.12, 0, 1)*boy*kab*(.85+.3*rk_kab); TOH.yer(Q[:, :3], Y, b); return Q[:, :3], Y
rk_kab = rk.uniform(0, 1, NT)
def ucusan(f, c, R=(2.2, 2.2, 1.6), n=170, b=.085, hz=.012, yuk=.006):      # havada suzulen tohumlar
    a = UD*np.array([1, 1, 1.]); X = (a[:, 0]*2-1)*R[0]+.25*np.sin(f*.05+a[:, 1]*9)+hz*f*.6*(a[:, 2]-.3); X = (X+R[0]) % (2*R[0])-R[0]; Z = ((a[:, 2]*R[2]+yuk*f*(.5+a[:, 0])) % R[2]); Q = np.c_[X, (a[:, 1]*2-1)*R[1], Z]+np.array(c); Y = np.c_[.3*np.sin(f*.07+a[:, 0]*20), .3*np.cos(f*.06+a[:, 1]*20), np.ones(170)]; Y /= np.linalg.norm(Y, axis=1, keepdims=True); yz_ = np.clip((np.abs(Q[:, 0])-.50)/.22+4*(Q[:, 1] > -.1), 0, 1); UCT.yer(Q, Y, np.where(np.arange(170) < n, b*yz_*np.clip(np.minimum(Z, R[2]-Z)/.25, 0, 1), 0))
def yuvarla(K, p, yaw, ang, yk=.50):      # pose'dan sonra: govde merkezinde takla
    R = (Matrix.Rotation(yaw, 3, 'Z') @ Matrix.Rotation(ang, 3, 'X')); K.kok.rotation_euler = R.to_euler(); K.kok.location = Vector(p)+Vector((0, 0, yk))-R @ Vector((0, 0, yk))
def yaprakagiz(i, K, v=True): show([LF[i]], v); LF[i].location = basD(K, (0, -.245, .15)); LF[i].rotation_euler = (0, 0, K.kok.rotation_euler[2])
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'koyun4_plan.py')).read())
if __name__ == '__main__': calistir(pose)
