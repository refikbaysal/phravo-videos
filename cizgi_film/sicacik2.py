"""SICACIK 2 - IGLO: serinin 2. bolumu (29 sn). Kullanim: python3 sicacik2.py CIKTI KARELER [genislik] [ornek]"""
import sicacik
globals().update({k: v for k, v in vars(sicacik).items() if not k.startswith('__')})
rng = np.random.default_rng(52); sahne.rng = rng; OLD2 = set(col.objects)
from mathutils import Quaternion

# ================================================================ HARFLER
m_hrf, n, o = newmat('hrf'); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[3]); nz = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=6., Detail=3.); f_ = n('ShaderNodeMapRange', i0=n.math('ADD', s.outputs[2], n.math('MULTIPLY', nz.outputs[0], .35)), i1=.72, i2=.82)
mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, f_.outputs[0]); n.set(mx, 6, lin('#e2303f')); n.set(mx, 7, lin('#f4f8ff')); n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=.42, i0=mx.outputs[2]).outputs[0])
FNT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def harf(t, sz, zs=1.6):
    c = bpy.data.curves.new('hrf', 'FONT'); c.body = t; c.font = FNT; c.size = sz; c.extrude = .13*sz; c.bevel_depth = .035*sz; c.bevel_resolution = 4; c.offset = .012*sz; c.align_x = 'CENTER'; c.materials.append(m_hrf); o = link(bpy.data.objects.new('hrf', c)); o.rotation_euler = (pi/2, 0, 0); o.scale = (1, zs, 1); return o
HS, HZ = .50, 2.0; HRF = [harf(c, HS, HZ) for c in 'SICACIK']; bpy.context.view_layer.update(); WD = [o.dimensions.x for o in HRF]; x = -(sum(WD)+.055*6)/2; Q_ = []
for w in WD: Q_.append(x+w/2); x += w+.055
HRF = list(zip(HRF, Q_)); print('HARF', round(2*x, 2)); IKI = harf('2', 2.35, 1.12); HARF = [q[0] for q in HRF]+[IKI]

# ================================================================ IGLO
IGL = empty('igl'); IR = 2.1; EL = math.radians(12.6); BRK = []; DOR = []
def tugla(az, el, da, de, R=IR, th=.34):
    c = np.array([R*cs(el)*cs(az), R*cs(el)*sn(az), R*sn(el)]); q0 = rng.uniform(0, 9)
    def fn(v):
        w = v/((np.abs(v)**7).sum(1, keepdims=True)**(1/7)); a, e, r = az+w[:, 0]*da/2, np.minimum(el+w[:, 1]*de/2, pi/2), R+w[:, 2]*th/2+.022*pn(v*2.3, q0); return np.c_[r*np.cos(e)*np.cos(a), r*np.cos(e)*np.sin(a), r*np.sin(e)]-c
    o = sphere('tgl', 1, m_snow, IGL, tuple(c), 28, noise=fn); return o, Vector(c), az, el
for j in range(7):
    el = (j+.5)*EL; nb = max(3, round(TAU*cs(el)*IR/.86))
    for k in range(nb):
        az = -pi/2+(k+.5*(j % 2))*TAU/nb; dd = abs((az+pi/2+pi) % TAU-pi)
        (DOR if j < 3 and dd < .36 else BRK).append((*tugla(az, el, TAU/nb-.035/cs(el), EL-.022), j, dd))
BRK.append((sphere('tgl', .30, m_snow, IGL, (0, 0, IR), 28, (1.1, 1.1, .6)), Vector((0, 0, IR)), 0, pi/2, 7, 9)); NB = len(BRK)
ARK = [sphere('ark', 1, m_snow, IGL, (.80*cs(a), -IR-dy, .92*sn(a)+.04), 24, noise=lambda v: (v/((np.abs(v)**6).sum(1, keepdims=True)**(1/6)))*np.array([.19, .20, .20])) for dy in (-.05,) for a in np.linspace(.05, pi-.05, 8)]
for o, a in zip(ARK, np.linspace(.05, pi-.05, 8)): o.rotation_euler = (0, pi/2-a, 0)
PEN = (-.62, .62, -1.75, 1.75); WIN = []
for a in PEN: q = min([b for b in BRK if b[4] == 2], key=lambda b: abs((b[2]+pi/2-a+pi) % TAU-pi)); WIN.append((q[0], (q[2]+pi/2+pi) % TAU-pi))
m_ic, n, o = newmat('ic'); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); f_ = n('ShaderNodeMapRange', i0=s.outputs[2], i1=0., i2=2.0); icE = n('ShaderNodeEmission', Color=n.ramp(f_.outputs[0], [(0, '#ffc766'), (.5, '#ff9a3c'), (1, '#e8702a')]), Strength=1.5); n.set(o, 0, icE.outputs[0])
ICK = sphere('ick', IR-.24, m_ic, IGL, (0, 0, 0), 48, noise=lambda v: np.c_[v[:, 0], v[:, 1], np.clip(v[:, 2], .03, .80)]); ICK.visible_shadow = False; TGL = [q[0] for q in BRK]
def iglo(loc=(0, 0, 0), sc=1., rot=(0, 0, 0), isik=1.5, sec=None, ark=True, ic=True):
    IGL.location = loc; IGL.scale = (sc,)*3; IGL.rotation_euler = rot; icE.inputs[1].default_value = isik; show(ARK, ark); ICK.hide_render = not ic
    for o, c, az, el, j, dd in BRK: o.location = c; o.rotation_euler = (0, 0, 0); o.scale = (1,)*3; o.hide_render = bool(sec is not None and not sec(j, az, dd))
    show([q[0] for q in DOR], False)
def kazak(loc, rot, isik=1.45): iglo(loc, 1.08, rot=rot, isik=isik, ark=False, sec=lambda j, az, dd: j < 4); show([q[0] for q in DOR], True); show([w[0] for w in WIN], False)
def pencere(f, W_, yaw, **k):
    for i, (o, a) in enumerate(WIN): r = 1.95; e = .55; q = -pi/2+a; kuyruk(f, i, W_ @ Vector((r*cs(e)*cs(q), r*cs(e)*sn(q), KZ+1.08*2.1*sn(e)-.36)), yaw=a+yaw, us=0, buz=False, sc=.66, **{kk: (v(i) if callable(v) else v) for kk, v in k.items()})
KZ = .62
ARD = sphere('ard', IR+.14, m_snow, IGL, (0, 0, 0), 64, noise=lambda v: np.c_[v[:, 0], np.abs(v[:, 1])-.02, v[:, 2]])
for nd in m_bh.node_tree.nodes:      # yumusak kenarli duman
    if nd.type == 'MATH' and nd.operation == 'MULTIPLY': nd.inputs[1].default_value = .42
    if nd.type == 'MATH' and nd.operation == 'POWER': nd.inputs[1].default_value = 3.2
    if nd.type == 'EMISSION': bhE = nd
    if nd.type == 'MIX_SHADER': bhM = nd
m_dm, n, o = newmat('dumn'); lw = n('ShaderNodeLayerWeight', Blend=.4); tc = n('ShaderNodeTexCoord'); dmZ = n('ShaderNodeValue'); mp_ = n('ShaderNodeMapping'); n.set(mp_, 0, tc.outputs[3]); cz = n('ShaderNodeCombineXYZ'); n.set(cz, 2, dmZ.outputs[0]); n.set(mp_, 1, cz.outputs[0])
nz = n('ShaderNodeTexNoise', Vector=mp_.outputs[0], Scale=2.6, Detail=4.); f_ = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=nz.outputs[0], i1=.42, i2=.68); al = n.math('MULTIPLY', n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1., lw.outputs[1]), 2.2), f_.outputs[0]), .50); n.set(o, 0, n("ShaderNodeMixShader", i0=al, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=lin('#d9d4d2'), Strength=.55).outputs[0]).outputs[0])
DMN = [(sphere('dmn', .5, m_dm, None, seg=24), k/16) for k in range(16)]
for q, _ in DMN: q.visible_shadow = False
def duman(f, f0, base, sp=1.1, up=2.6, sc=1.):      # tuten duman: suruk suruk
    dmZ.outputs[0].default_value = -.045*f
    for i, (o, ph) in enumerate(DMN): u = (f-f0-i*2.6)/42; ok = u > 0; u = u % 1; o.hide_render = not ok; a = i*2.4; s_ = sc*(.45+1.25*u)*min(1, u*5)*min(1, (1-u)*2.2); o.location = Vector(base)+Vector((sp*cs(a)*(.8+.35*u)+.12*sn(u*5+i), sp*.55*sn(a)-.15*u, .05+up*(.32+.78*abs(cs(a))**1.5)*u**.85)); o.rotation_euler = (0, .4*sn(i), i*1.3); o.scale = (s_+.001, s_*.7+.001, s_*1.5+.001)
eltgl = sphere('eltgl', 1, m_snow, None, seg=28, noise=lambda v: (v/((np.abs(v)**7).sum(1, keepdims=True)**(1/7)))*np.array([.30, .17, .19])+.012*pn(v*3, 2.)[:, None])
fnr = empty('fnr'); m_fn = pbr('fnm', '#c23a33', .4, Coat_Weight=.4); sphere('fng', .13, glow('fng', '#ffd070', 5.), fnr, (0, 0, .20), 24, (1, 1, 1.25)); lathe('fn1', [(0, 0), (.17, 0), (.17, .05), (.12, .07), (0, .07)], m_fn, fnr, 32); lathe('fn2', [(.13, .34), (.17, .35), (.10, .43), (0, .46)], m_fn, fnr, 32); tube('fn3', [(.11*cs(a), 0, .44+.13*sn(a)) for a in np.linspace(0, pi, 12)], .012, m_fn, fnr); FNR = [q for q in tree(fnr) if q.type != 'EMPTY']

# ================================================================ AYI mimikleri, TAVSAN
AYG = [q for q in ayi.children if q.name.startswith(('aye', 'ayh'))]; AYK = [q for q in ayi.children if q.name.startswith('aybr')]; ayarc = {k: tube('ayarc', [(0, 0, 0)]*9, .030, m_coal, ayi) for k in (-1, 1)}; ayag = sphere('ayag', 1, pbr('ayag', '#3a1418', .7), ayi, (0, -1.02, 2.60), 24)
def ayipoz(loc, yaw=0., sc=(1, 1, 1), roll=0., goz=1., mut=0., ag=0., kas=0., pitch=0.):
    show(AYI, True); ayi.location = loc; ayi.rotation_euler = (pitch, roll, yaw); ayi.scale = sc; acik = goz > .25; show(AYG, acik); show(ayarc.values(), not acik)
    for q in AYG: q.scale[2] = max(.15, goz)*(1 if q.name.startswith('aye') else 1.1)
    t = np.linspace(-1, 1, 9); [settube(ayarc[k], np.c_[k*.29+t*.13, -.885+.03*t*t, 3.13+.085*(1-t*t)-.04], .028) for k in (-1, 1)]
    q = np.linspace(-1, 1, 5); w = np.abs(np.sin(q*pi)); settube(aym2, np.c_[q*.19, -1.09+.06*q*q, 2.62+.05*w*(1-abs(mut))+mut*.10*q*q-.03*mut], .022); ayag.hide_render = bool(ag < .05); ayag.scale = (.13, .07, .16*ag+.001)
    for o, k in zip(AYK, (-1, 1)): settube(o, [(k*.14, -.86, 3.40+.05*kas), (k*.29, -.86, 3.39+.02*kas), (k*.42, -.78, 3.33-.03*kas)], .032)
tav = empty('tav'); tvh = empty('tvh', tav); m_tb = pbr('tb', '#cfc3b4', .9); m_pmb = pbr('pmb', '#ff9fae', .6); TK = [rgb('#efe6da'), rgb('#c9a987')]
ck = sdf('tvhd', lambda P: smin(ell(P, (0, 0, 0), (.205, .19, .185)), np.minimum(ell(P, (.055, -.155, -.055), (.075, .065, .058)), ell(P, (-.055, -.155, -.055), (.075, .065, .058))), .04), (-.26, -.28, -.24), (.26, .24, .24), .011, m_tb, tvh); TE = [(k*.112, -.150, .035) for k in (-1, 1)]
tcol = lambda P: mixc(np.tile(TK[1], (len(P), 1)), TK[0], sst(-.02, .10, -P[:, 1]-.6*P[:, 2]+.03*pn(P*12)))
fur(ck, 9000, .045, .0019, tcol, lambda P, N_: np.min([np.linalg.norm(P-np.array(q), axis=1) for q in TE+[(0, -.225, -.03)]], 0) > .055, (0, .5, -.3), mat=m_fur)
tge = {}; tke = {}; tpc = {}; TAC = []; TKP = []
for k, e in zip((-1, 1), TE):
    q0 = [sphere('tge', .056, m_eyeb, tvh, e, 28), sphere('tgh', .018, m_hl, tvh, (e[0]-.015, e[1]-.046, e[2]+.024), 12, (1, .5, 1)), sphere('tgh', .008, m_hl, tvh, (e[0]+.02, e[1]-.047, e[2]-.018), 8, (1, .5, 1))]; TAC += q0
    tke[k] = empty('tke', tvh); tke[k].location = (k*.075, .02, .15); g_ = sphere('tkl', 1, m_tb, tke[k], (0, 0, 0), 24, noise=lambda v: v*np.array([.058, .032, .22])+np.array([0, 0, .20])); fur(g_, 2600, .035, .0018, lambda P: np.tile(TK[1], (len(P), 1)), lambda P, N_: N_[:, 1] > -.55, (0, .2, .8), mat=m_fur); sphere('tki', 1, m_pmb, tke[k], (0, -.022, .20), 20, (.036, .016, .165))
    tpc[k] = sphere('tpc', 1, m_tb, tav, (0, 0, 0), 20, noise=lambda v: v*np.array([.060, .075, .050])); fur(tpc[k], 1300, .032, .0018, lambda P: np.tile(TK[0], (len(P), 1)), None, (0, -.4, -.3), mat=m_fur)
    tube('tkas', [(k*.055, -.195, .105), (k*.11, -.185, .118), (k*.165, -.150, .150)], .011, m_coal, tvh); slab_ = sphere('tds', 1, pbr('tds', '#ffffff', .25, Coat_Weight=.6), tvh, (k*.021, -.208, -.112), 16, noise=lambda v: (v/((np.abs(v)**6).sum(1, keepdims=True)**(1/6)))*np.array([.019, .009, .034]))
sphere('tbn', .024, m_pmb, tvh, (0, -.222, -.022), 16, (1.25, .8, .85))
tgv = empty('tgv', tav); bg_ = sdf('tvbd', lambda P: smin(ell(P, (0, .20, 0), (.165, .29, .175)), np.minimum(ell(P, (.10, .36, -.03), (.10, .165, .17)), ell(P, (-.10, .36, -.03), (.10, .165, .17))), .06), (-.28, -.16, -.26), (.28, .60, .26), .014, m_tb, tgv); fur(bg_, 9000, .055, .0020, lambda P: np.tile(TK[1], (len(P), 1)), None, (0, .7, -.3), mat=m_fur); g_ = sphere('tky', .085, m_tb, tgv, (0, .55, .06), 20); fur(g_, 1800, .06, .002, lambda P: np.tile(rgb('#ffffff'), (len(P), 1)), None, (0, .3, .3), mat=m_fur)
tar = {k: sphere('tar', 1, m_tb, tgv, (k*.11, .42, -.17), 20, noise=lambda v: v*np.array([.055, .17, .045])) for k in (-1, 1)}; [fur(o, 1400, .032, .0018, lambda P: np.tile(TK[0], (len(P), 1)), None, (0, .4, -.2), mat=m_fur) for o in tar.values()]
hv, _ = clone(car); HV = [q for q in tree(hv) if q.type != 'EMPTY']; TAV = [q for q in tree(tav) if q.type != 'EMPTY']; TGV = [q for q in tree(tgv) if q.type != 'EMPTY']
def tavsan(loc, yaw=0., sc=1., basyaw=0., baseg=0., kulak=(0, 0), kork=0., lid=0., govde=True, pati=None, sq=0., pitch=0., bacak=0.):
    show(TAV, True); show(TGV, govde); tav.location = loc; tav.rotation_euler = (pitch, 0, yaw); tav.scale = (sc*(1-.4*sq), sc*(1-.4*sq), sc*(1+sq)); tvh.location = (0, -.10, .47) if govde else (0, 0, 0); tvh.rotation_euler = (baseg, 0, basyaw); tgv.location = (0, -.05, .22)
    for k, a in zip((-1, 1), kulak): tke[k].rotation_euler = (-.10+.9*kork, k*.12+a, 0)
    for q in TAC: q.scale[2] = max(.12, 1-lid)*(1. if q.name.startswith('tge') else .9)
    for k in (-1, 1): tpc[k].location = (pati[0]*k, pati[1], pati[2]) if pati else (k*.09, -.20-.10*bacak, .05+.10*abs(bacak)); tar[k].rotation_euler = (.9*bacak, 0, 0)
def havuc(M, sc=1., kis=1.): show(HV, True); hv.rotation_mode = 'QUATERNION'; hv.location = M.to_translation(); hv.rotation_quaternion = M.to_quaternion(); hv.scale = (sc, sc*kis, sc)
NEW7 = [o for o in col.objects if o not in OLD2 and o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass

# ================================================================ KARDAN ADAM (ters surat) ve KUYRUK
SB = [((0, 0, .30), (.36, .36, .33)), ((0, 0, .86), (.45, .45, .40)), ((.04, 0, 1.72), (.64, .64, .60))]
def adam(f, pos, s=1., yaw=.22, burun=True, **k):
    sm_.scale = (s,)*3; d = dict(wrong=True, scarf=False, S=SB, mw=1.05, mc=-1.1, brow=1.6, bh=1., L=(-.95, -.25, .78+.06*sn(f*.2)), R=(1.02, -.25, 2.05), hat=(Vector(), Quaternion(), 1.)); d.update(k); d['mc'] = -d['mc']; snowman(f, pos, yaw=yaw, **d)      # ters suratta agiz isareti de ters
    M = sm_.matrix_basis @ Matrix.LocRotScale(hd_.location, hd_.rotation_quaternion, Vector((1.68,)*3)) @ Matrix.LocRotScale(Vector((-.235, .03, .325)), Matrix.Rotation(-.55, 3, 'Y').to_quaternion(), None); sht.location = M.to_translation(); sht.rotation_quaternion = M.to_quaternion(); sht.scale = (.92*s**.75,)*3; show(CAR, burun)
def kuyruk(f, i, pos, yaw=0., us=1., lid=None, buz=True, **k):
    r_, mp = QB[i]; j = .014*sn(f*2.7+i*2)*us; d = dict(sc=.60*(1+.14*sn(i*5.3)), lid=.22+.12*sn(i*2) if lid is None else lid, beak=.35*(sn(f*2.6+i) > .2)*us, flap=.02, sq=-.05); d.update(k); kuspose((pos[0]+j, pos[1], pos[2]), yaw=yaw, root=r_, mp=mp, **d); show([mp[icc]], buz and i % 3 == 0)
QP = [(.62+1.05*sn(i*.41)+.045*i, -1.45+.62*i) for i in range(11)]
UST = [(-.62, -.80, .56), (.62, -.80, .56), (0, -1.50, 0), (-.50, -1.62, 0), (.52, -1.58, 0), (-.30, -1.17, 2.02), (.32, -1.17, 2.02), (-1.02, -.05, 2.50), (1.02, -.05, 2.50), (.02, -.12, 3.66), (1.15, -1.25, 0)]
def bhp(f, f0, base, n0=14, dur=30, sp=.5, up=2.4, sc=1., don=False):     # buhar / duman / kar tozu
    for i, (o, ph) in enumerate(bhr[:n0]): u = (f-f0-i*(2.2 if don else .9))/dur; u = u % 1 if don and u > 0 else u; o.hide_render = not 0 < u < 1; u = min(1, max(0, u)); a = i*2.4; o.location = Vector(base)+Vector((sp*cs(a)*(.5+1.3*u), sp*.7*sn(a)*(.5+1.1*u), .1+up*u**.8*(.6+.4*sn(i*3.1)))); o.scale = (max(.001, sc*(.35+.8*u)*min(1, u*6)*min(1, (1-u)*3)),)*3

CUT7 = (48, 112, 160, 214, 300, 362, 430, 478, 560, 640); END2 = 690
def pose(f):
    KARG.clear(); poz(f)
    if KARG: karyap(*KARG['a'][0], **KARG['a'][1])
def poz(f):
    sh = sum(f > c for c in CUT7)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p)
    show(NEW6+NEW7+hrt, False); GR.hide_render = False; show(PINE, True); gc = sh >= 7; NGT.hide_render = not gc; DWN.hide_render = gc; aym.hide_render = not gc; m_gece.node_tree.nodes['T'].outputs[0].default_value = f*.012+3.; show(TNT, sh in (2, 3, 5)); tnt.location = (4.6, 4.8, .02); pl.shadow_soft_size = .35
    if sh in (2, 3, 5): show([PINE[3], PINE[21]], False)
    if sh == 9: show([PINE[k] for k in (6, 23, 24, 25)], False)
    m_bf2.node_tree.nodes['F'].outputs[0].default_value = .42 if sh < 6 else k_((301, .30), (325, 0)); sm_.scale = (1,)*3
    def gun(lr, e=1., fire=0., kfe=300, fp=(0, 0, .85)): env(2.1*e, (1, .74*e+.52*(1-e), .52+.30*(1-e)), (7, -5, 4.2), .05, '#b9b4ea', .36*(.6+.4*e), kfe*e, (.92, .86, 1), 300, (1, .72, .55), lr, p=fire, pc=(1, .55, .22), pp=fp)
    def gece(lr, fire=0., fp=(0, 0, .85), kfe=150, amb=.20, p2=0., p2p=(0, 0, 0)): env(.85, (.62, .76, 1), (-6, 7, 8), .06, '#3f62b8', amb, kfe, (.62, .74, 1), 330, (.45, .95, .95), lr, p=fire, pc=(1, .55, .22), pp=fp, p2=p2, p2c=(1, .62, .30), p2p=p2p)
    X0 = -26.; bhE.inputs[1].default_value = .95 if sh in (1, 4) else .42 if sh < 7 else .30
    if sh == 1:       # dev harfler, "2" gokten iner
        gun((X0, 0, 0)); show(HARF, True); L = 20; dz = max(0, .115*(L-f)**2) if f < L else .20*fl(L, 4)*abs(sn((f-L)*.55)); IKI.location = (X0+.05, .35, .02+dz); q = .20*fl(L, 3)*cs((f-L)*.8); IKI.scale = (1+.4*q, 1.12*(1-q), 1); IKI.rotation_euler = (pi/2, 0, .05*fl(L, 6)*sn(f*1.3))
        for i, (o, x) in enumerate(HRF): u = f-L-abs(x-.05)*2.2; z = max(0, .28*sn(pi*u/9)) if 0 < u < 9 else max(0, .07*sn(pi*(u-9)/5)) if 9 <= u < 14 else 0; o.location = (X0+x, -.85, .02+z); o.rotation_euler = (pi/2, 0, .22*(z*2)*sn(i*2+1)); o.scale = (1, HZ*(1-.12*max(0, 1-abs(u-9)/2)), 1)
        tp = .02+.727*HS*HZ+.03; u = f-L-1; z = .75*4*(u/14)*(1-u/14) if 0 < u < 14 else 0; bk = k_((3, 0), (7, 1), (13, 1), (16, 0)); don = k_((36, 0), (40, 1))
        kuspose((X0+HRF[3][1], -.85, tp+z), yaw=.15*sn(f*.2)*(1-don)-.0+k_((33, 0), (36, 2.6), (41, 2.6), (45, .1)), tilt=-.55*bk, sc=.62, scarf=True, flap=.9*abs(sn(f*1.3))*(z > 0)+.12*bl(46, 3), beak=.9*(0 < u < 12), lid=max(bl(9, 2), bl(31, 2)), sq=.10*sn(pi*u/14)*(z > 0)-.18*fl(L+15, 3)); bhp(f, L-1, (X0+.05, .2, 0), 14, 22, .85, .55, .75)
        kar(f, (X0, -.5, 2.6), .012, .034, box=(8, 7, 7), frac=.6); u = k_((1, 0), (48, 1)); sk = .05*fl(L, 4); camera((X0-.55+.5*u+sk*sn(f*2.9), -7.3+.35*u, 1.45+sk*cs(f*3.3)), (X0, -.4, 1.42), 35, 6.5, 4.)
    elif sh == 2:     # kaldigimiz yer; ayi atese yurur, USTUNE oturur
        son = f >= 100; fk = ates(f, .95); gun((0, 0, 0), 1., 110*fk*(not son)); show(FL and [q[0] for q in FL]+[q[0] for q in spk], not son); w = k_((60, 0), (91, 1)); otur = k_((92, 0), (95, -.25), (100, 1)); st = min(1, 4*w*(1-w)*2)*(0 < w < 1); bx, by = 1.25-.95*w, 6.6-6.25*w; don = 0
        ayipoz((bx+(.022*sn(f*2.6) if f < 60 else 0), by, (float(gh(1.25, 6.6))-.05)*(1-w)+.10*st*abs(sn(f*.42))-.10*max(0, otur)+.25*max(0, -otur)), yaw=-.12*(1-w)-.12*w, sc=(1+.08*max(0, otur)+.10*fl(100, 3), 1+.08*max(0, otur), 1-.15*max(0, otur)-.10*fl(100, 3)), roll=.10*st*sn(f*.42), goz=1. if f < 74 else 0., mut=k_((55, 0), (68, 1.2)), kas=k_((55, 0), (64, 1.4)))
        for i, (x, y) in enumerate(QP): p = sst(62+(6-min(6, i))*0, 80, f)*(1. if y > -.5 else .55); kuyruk(f, i, (x+.95*p*(1+.15*sn(i)), y-.25*p*(y < 1), float(gh(x, y))+.02+.10*abs(sn(f*.8+i))*(0 < p < .99 and p < 1)), yaw=-.75+.25*sn(i*3)-.4*p)
        see = k_((66, 0), (72, 1), (86, .85), (92, .45)); adam(f, (-1.62, -.2, 0), sq=.05*fl(100, 4), hr=(-.10*see, .12*see, .72*see-.12*(1-see)), gx=.3*see, gz=.35*see, lid=max(bl(57, 2), bl(80, 2)), mc=k_((50, -1.1), (90, -1.1), (99, -.2)), mo=.95*k_((93, 0), (99, 1)), R=(.90, -.35, 1.85))
        z, sq = hop(f, 84, 8, .30) if 84 <= f < 92 else (0, 0); w2 = k_((84, 0), (92, 1)); kuspose((-.40-.35*w2, -1.15-.65*w2, .02+z), yaw=k_((49, 1.6), (62, 1.9), (82, 1.9), (92, 2.3)), tilt=-.25, sc=.60, scarf=True, flap=.8*abs(sn(f*1.3))*(z > 0), sq=sq, beak=.7*(f > 95), lid=bl(70, 2)); duman(f, 100, (.25, -.95, .1))
        kar(f, (-.5, -1, 2.6), .012, .034, box=(9, 9, 7), frac=.55); u = k_((49, 0), (100, 1)); sk = .07*fl(100, 4); camera((-.40+.05*u+sk*sn(f*2.7), -9.9+.4*u, 2.90-.25*u+sk*cs(f*3.1)), (-.32+.05*u, .5-.4*u, 1.40+.25*u), 40, 8.8-.6*u, 5.)
    elif sh == 3:     # keyif... sonra "ayy"
        gun((0, 0, 0), .86); show(FIRE, True); show([q[0] for q in FL]+[q[0] for q in spk], False); ac = k_((128, 0), (131, 1.18), (140, 1.)); shv = .020*sn(f*2.6)*(f > 142); ex_ = k_((128, 0), (131, 1))
        ayipoz((.30+shv, .35, -.10), yaw=-.05, sc=(1.08, 1.08, .85+.012*sn(f*.3)+.05*fl(129, 4)), goz=ac, mut=1.3*(1-ex_)-.9*ex_*(f > 138), ag=.9*k_((129, 0), (132, 1), (138, 1), (142, 0)), kas=1.4*(1-ex_)+2.2*ex_*k_((136, .3), (144, 1)), roll=.03*sn(f*.12), pitch=k_((132, 0), (137, .10), (150, .02)))
        for i, (x, y, yw) in enumerate(((-1.45, -1.25, .75), (1.00, -1.55, -.6), (1.42, -1.0, -.9))): kuyruk(f, i, (x+.3, y, .02), yaw=pi-yw*1.0 if False else (2.3 if x < 0 else -2.2)*(f < 146)+(.4 if x < 0 else -.4)*(f >= 146), lid=.25)
        kuspose((-.52, -1.95, .02), yaw=k_((113, 2.7), (145, 2.7), (150, .15)), sc=.60, scarf=True, tilt=-.35*(f < 147)+.15*(f >= 149), lid=max(0, bl(122, 2), .5*(f > 151)), beak=.8*(f < 146)*(sn(f*.9) > 0), flap=.5*abs(sn(f*.9))*(130 < f < 145)); duman(f, 86, (.30, -.85, .05))
        kar(f, (0, -1, 2.6), .012, .034, box=(9, 9, 7), frac=.6); u = k_((113, 0), (160, 1)); camera((-.25+.15*u, -8.0+.5*u, 2.15), (.22, 0, 1.75), 37, 6.6, 4.)
    elif sh == 4:     # fikir! kendi karnindan tugla koparir
        gun((X0, 0, 0), .80); shake = .010*sn(f*2.7); dn = k_((166, 0), (171, 1), (182, 1), (185, 0)); idea = k_((183, 0), (187, 1)); pull = k_((190, 0), (198, 1)); out = k_((198, 0), (204, 1)); dent = .45-.07*out; Sx = [((0, 0, .30), (.36, .36, .33)), ((0, .02*out, .86), (dent, dent, .40-.03*out)), SB[2]]
        hx = (.42+.42*out, -.52-.18*out, .95+.42*out); adam(f, (X0, 0, 0), S=Sx, yaw=.12, sq=.05*fl(185, 4)*cs(f*.9)+.09*fl(198, 4)*cs(f), hr=(.42*dn-.08*idea, .10*sn(f*.08), .28*k_((161, 1), (165, 1), (168, 0), (187, 0))-.05), gz=-.9*dn+.35*idea*(1-pull)-.5*pull*(1-out)+.1, gx=.4*out, lid=max(bl(163, 2), bl(181, 2), .55*pull*(1-out), bl(209, 2)), mc=k_((161, -1.1), (182, -1.1), (187, 1.3)), mo=.7*bl(186, 4), brow=1.6*(1-idea), bh=.6+.8*idea, L=(-.95+.55*pull*(1-out), -.35-.15*pull, .85+.05*sn(f*.3)), R=(hx[0], hx[1], hx[2]) if f > 187 else (1.02-.55*dn, -.25-.35*dn, 2.05-1.1*dn))
        if out > 0: eltgl.hide_render = False; p = yeri(hx); eltgl.location = p+Vector((.02, -.05, .20)); eltgl.rotation_euler = (.1, .12*sn(f*.4), .2); eltgl.scale = (.95*back((f-198)/7),)*3
        bhp(f, 198, (X0+.35, -.55, .85), 8, 14, .28, .30, .42); z, sq = hop(f, 200, 7, .22) if f >= 200 else (0, 0); kuspose((X0+.80, -1.20, .02+z), yaw=k_((161, .3), (184, .3), (188, -1.1)), tilt=-.15-.15*idea, sc=.60, scarf=True, lid=max(.4*(1-idea), bl(195, 2)), flap=.8*abs(sn(f*1.2))*(z > 0), sq=sq, beak=.8*(z > 0))
        kar(f, (X0, -1, 2.4), .012, .034, box=(8, 7, 6), frac=.6); u = k_((161, 0), (214, 1)); camera((X0+.45-.2*u, -6.3+.4*u, 1.45), (X0+.20, -.2, 1.16), 38, 5.5, 3.)
    elif sh == 5:     # iglo yukselir, adam kuculur
        n_ = (f-217)/70; e = 1-.45*sst(215, 300, f); gun((0, 0, 0), e, 60*k_((286, 0), (296, 1)), fp=(0, 0, 1.0)); iglo((.42, 1.2, .0), 1.0, isik=1.5*k_((286, 0), (298, 1)), ark=f > 284, ic=f > 286); s_ = 1-.58*min(1, max(0, n_)); A0 = Vector((-1.30, -2.0, 0))
        for k, (o, c, az, el, j, dd) in enumerate(BRK):
            t0 = 217+70*(k/NB); u = (f-t0)/9
            if u <= 0: o.hide_render = True; continue
            u = min(1, u); src = Vector((-1.30-.42+.45, -2.0-1.2, 1.3*s_)); p = src.lerp(c, u)+Vector((0, 0, 1.6*4*u*(1-u)*.6)); o.location = p; o.rotation_euler = ((1-u)*7, (1-u)*5, 0); q = min(1, .45+.55*u)*(1+.16*max(0, 1-abs(f-t0-10)/2)); o.scale = (q,)*3
        for i, o in enumerate(ARK): q = back((f-285-i*.8)/6); o.scale = (max(.01, q),)*3
        ph = f*.75; adam(f, A0, s=s_, yaw=.45, sq=.07*sn(ph)*(n_ > 0), hr=(.05, .06*sn(ph), .45), gx=.4, lid=max(bl(240, 2), bl(268, 2)), hap=True, mc=1.3, brow=0, bh=.6+.4*sn(ph*.5), L=(-.95, -.35, 1.35+.45*sn(ph)), R=(.95, -.45, 1.75-.45*sn(ph)))
        ayipoz((1.55, 4.3, .0), yaw=-.25, goz=1., mut=.9, kas=1.3, roll=.05*sn(f*.35), sc=(1, 1, 1+.02*sn(f*.7)))
        for i in range(7): x, y = (-2.15+.0*i, .9+.9*i) if i < 3 else (1.55+.35*(i-3), -1.7+.45*(i-3)); z, sq = hop(f+i*3, 215, 9, .22); kuyruk(f, i, (x, y, .02+z), yaw=(.7 if i < 3 else -1.6), us=0, sq=sq, lid=.05, flap=.6*abs(sn(f*.9+i))*(z > .05), beak=.6*(sn(f*.7+i) > 0), buz=False)
        a = f*.13; kuspose((.35+2.7*cs(a)*.62, 1.0+2.3*sn(a)*.8, 2.3+.4*sn(f*.09)+n_*.5), yaw=a+pi, tilt=.25, roll=.3, sc=.62, scarf=True, flap=abs(sn(f*1.5))); kar(f, (0, -1, 2.6), .012, .034, box=(10, 9, 7), frac=.5); u = k_((215, 0), (300, 1)); camera((-1.3+1.2*u, -10.2, 2.6+.35*u), (.0, .2, 1.18), 40, 9., 6.)
    elif sh == 6:     # icerisi: sicacik
        br = sn(f*.16); show(PINE, False); env(0, (1, 1, 1), (0, 0, 1), .05, '#ff9d5c', .20, 0, (1, 1, 1), 0, (1, 1, 1), (0, 0, 0), p=210*(1+.03*sn(f*.9)), pc=(1, .66, .34), pp=(-.9, -2.5, 1.3), p2=90, p2c=(1, .50, .22), p2p=(1.7, 1.6, 3.2)); pl.shadow_soft_size = .5; ARD.hide_render = False; iglo((0, .55, 0), 1.78, ark=False, ic=False, sec=lambda j, az, dd: sn(az) > -.10); DWN.hide_render = True
        szc = (1.05, 1.05, .87+.014*br); L_ = Vector((0, .75, -.05)); ayipoz(L_, sc=szc, goz=0, mut=1.4, kas=1.3, roll=.018*sn(f*.08))
        for i, p in enumerate(UST): q = Vector((p[0]*szc[0], p[1]*szc[1], p[2]*szc[2]))+L_; q.z = max(.02, q.z+(.012*br if p[2] > 0 else 0)); kuyruk(f, i, q, yaw=.25*sn(i*2.7)-.10*p[0], us=0, lid=1. if (f+i*7) % 997 > 306 or i % 3 else .6, hap=True, sq=.03*sn(f*.16+i*.4), buz=False)
        show(FNR, True); fnr.location = (-1.02, -1.55, .02); fnr.scale = (1.5,)*3; u = k_((336, 0), (340, 1)); lk = k_((338, 0), (342, .9), (347, .9), (350, -.9), (355, -.9)); kuspose((-.50, -2.15, .02), yaw=.1+lk, sc=.60, scarf=True, lid=1. if f < 334 else max(0, bl(337, 2)), hap=True, sq=.03*br+.14*fl(335, 3), beak=.7*(f > 356), tilt=-.1*u)
        hearts(f, 306, (.1, -1.6, 1.6), 5, 6, .6, 1.3, .9); u = k_((301, 0), (362, 1)); camera((.05, -7.3+.55*u, 1.95), (0, .3, 1.66-.10*u), 41, 6.5, 4.)
    elif sh == 7:     # disarida tek basina
        up = k_((372, 0), (380, 1), (386, 1), (392, 0)); gece((0, 0, 0), 42, (-.1, -1.75, .85), kfe=130); iglo((-.55, 1.35, 0), 1.0, isik=1.35); P0 = Vector((.50, -1.75, 0)); kd = f >= 398; sn_ = k_((408, 0), (413, 1))
        adam(f, P0, s=.42, yaw=-.35+.25*sn_, sq=.02*sn(f*.15)-.06*fl(410, 4), lean=(-.06*sn_, 0), hr=(.05-.05*up, .06*sn(f*.07)-.10*sn_, -.55*(1-sn_)+.05), gx=-.5*(1-sn_)-.6*sn_, gz=.15*(1-sn_)-.5*sn_, lid=max(bl(369, 2.5), bl(396, 2.5), k_((413, 0), (417, 1))), hap=True, mc=k_((363, .5), (386, .5), (392, -.5), (406, -.5), (412, 1.3)), brow=1.5*(1-sn_)+.4, bh=.6, L=(-.95-.25*up, -.35, .80+.75*up), R=(.92, -.35, .75))
        if 380 < f < 392: o = drp[0][0]; o.data.materials[0] = wtr.data.materials[0]; u = (f-381)/9; o.hide_render = not 0 <= u < 1; p = yeri((-1.2, -.38, 1.45)); o.location = (p.x, p.y, max(.03, p.z-.55*u*u)); o.scale = (.9, .9, 1.4)
        for i in range(3): kuyruk(f, i, (-.98+.40*i, -.42-.10*(i == 1), .02), yaw=.2*(1-i), us=0, lid=1., sq=.03*sn(f*.16+i), buz=False)
        w = k_((398, 0), (410, 1)); z, sq = hop(f, 398, 6, .14) if 398 <= f < 410 else (0, 0); kuspose((-.60+.72*w, -.95-.92*w, .02+z), yaw=k_((398, .5), (406, .8), (411, .35)), sc=.60, scarf=True, roll=.16*sn_, sq=sq+.03*sn(f*.16)*sn_, lid=k_((413, 0), (417, 1)), hap=True, flap=.7*abs(sn(f*1.2))*(z > 0)+.25*sn_) if kd else None
        hearts(f, 413, (.35, -1.95, .75), 3, 6, .22, .8, .7); kar(f, (0, -1, 2.2), .010, .030, box=(8, 7, 6), frac=.8); u = k_((363, 0), (430, 1)); camera((.62-.25*u, -6.0+.55*u, 1.05), (.10+.03*u, -.6, .98), 36-2*u, 4.35-.4*u, 2.8)
    elif sh == 8:     # iglo kipirdar... AYAGA KALKAR
        t = f-448; tit = .035*(434 < f < 448)*k_((434, .2), (447, 1)); up = back((f-452)/12) if f > 452 else 0; pop = f >= 447; IY = 1.6; gece((0, 0, 0), 42, (0, -1.6, .9), kfe=150, p2=80*k_((446, 0), (452, 1)), p2p=(.7, -2.6, 3.7)); z = -2.05*(1-up); bz = z+.02
        if f > 454: kazak((-.35, IY, max(0, KZ*up)), (0, 0, 0), 1.35)
        else: iglo((-.35+tit*sn(f*3.1), IY, 0), 1.0+.08*(f > 452), rot=(0, tit*sn(f*2.3), 0), isik=1.35, sec=(lambda j, az, dd: j < 4) if pop else None)
        if pop: ayipoz((-.35, IY, bz+.55*max(0, back((f-447)/7))*(1-min(1, max(0, up)))), goz=1.15, mut=1.2, kas=1.5, ag=.0, sc=(1.0, 1.0, 1+.05*fl(464, 3)))
        for k, (o, c, az, el, j, dd) in enumerate(BRK):
            if j >= 4 and pop and t < 24: u = max(0, f-447); o.hide_render = False; o.location = c+Vector((cs(az+k)*(.14*u), sn(az+k)*.14*u-.05*u, .36*u-.022*u*u)); o.rotation_euler = (u*.3, u*.25, 0)
        if f > 454: pencere(f, Matrix.Translation((-.35, IY, KZ*up-KZ)), 0, lid=lambda i: bl(466+i*2, 2), beak=lambda i: .7*(sn(f*.8+i) > 0))
        ur = k_((436, 0), (442, 1)); z2, s2 = hop(f, 447, 8, .16) if 447 <= f < 455 else (0, 0); adam(f, (.80, -1.55, z2*.7), s=.42, yaw=-.30, sq=s2, hr=(-.35*ur*k_((447, .3), (456, 1)), 0, -.75*ur+.0), gx=-.4*ur, gz=.7*ur, lid=k_((431, 1), (434, 1), (437, 0)), hap=True, mc=k_((431, 1.3), (436, 1), (440, -.6), (462, -.6), (468, 1.4)), mo=.95*k_((445, 0), (449, 1), (464, 1), (468, 0)), brow=k_((436, .4), (440, 1.4), (464, 1.4), (468, 0)), bh=1.2*ur, L=(-.95, -.35, .8+1.0*k_((464, 0), (469, 1))), R=(.95, -.35, 1.2+.8*k_((464, 0), (469, 1))))
        kuspose((.34, -1.72, .02+z2), yaw=k_((431, .35), (436, .35), (440, 2.5)), sc=.60, scarf=True, roll=0, lid=k_((431, 1), (434, 1), (437, 0)), hap=True, sq=s2, flap=.8*(447 < f < 456)*abs(sn(f*1.3)), beak=.8*(446 < f < 466), tilt=-.25*ur); bhp(f, 447, (-.35, 2.9, 1.9), 14, 22, 1.2, .9, .8)
        kar(f, (0, -1, 2.6), .010, .030, box=(9, 8, 7), frac=.7); sk = .05*(fl(447, 4)+fl(462, 4)); u = k_((431, 0), (450, .3), (466, 1)); camera((.10+sk*sn(f*2.8), -7.9-2.0*u, 1.35+.65*u+sk*cs(f*3.2)), (-.05, .4, 1.15+.85*u), 40, 7.8+1.6*u, 5.)
    elif sh in (9, 10): # iglo-kazakli ayi, tepesinde dostlar
        if sh == 9: g = f-479; x, y = -17.6+.062*g, -.9; bob = abs(sn(f*.24)); ro = .075*sn(f*.24); yw = .62
        else: x, y, bob, ro, yw = X0, 0, 0, .012*sn(f*.12), 0.
        z0 = float(gh(x, y)); gece((x, y, 0), 30, (x+.4, y-3.0, z0+1.3), kfe=190, p2=95, p2p=(x+1.2, y-3.0, z0+4.3)); A = Vector((x, y, z0-.03+.13*bob)); R_ = Matrix.Rotation(yw, 4, 'Z') @ Matrix.Rotation(ro, 4, 'Y'); W_ = Matrix.Translation(A) @ R_
        ayipoz(A, yaw=yw, roll=ro, goz=1. if sh == 9 else k_((561, 1), (590, 1), (593, .1), (600, .1), (604, 1)), mut=1.3, kas=1.4, ag=.5*(sh == 9)*(sn(f*.25) > .3)); kazak(W_ @ Vector((0, 0, KZ)), R_.to_euler()); pencere(f, W_, yw, lid=lambda i: bl(500+i*9, 2), beak=lambda i: .7*(sn(f*.7+i*2) > .1), sq=.06*sn(f*.48))
        tp = W_ @ Vector((-.12, -.10, 3.72)); nf = sh == 10 and f >= 617
        if sh == 9: adam(f, tp, s=.46, yaw=yw-.2, sq=.05*sn(f*.48), lean=(.06*sn(f*.24), 0), hr=(-.08, .10*sn(f*.24), .05), lid=k_((492, 0), (495, 1), (535, 1), (538, 0)), hap=True, mc=1.4, mo=.55*(sn(f*.24) > .2), brow=0, bh=.9, L=(-.95, -.25, 1.9+.35*sn(f*.48)), R=(1.0, -.25, 2.2-.35*sn(f*.48))); kuspose(W_ @ Vector((.36, -.34, 3.68)), yaw=yw-.1, sc=.55, scarf=True, flap=.6*abs(sn(f*.7)), beak=.8*(sn(f*.48) > 0), sq=.06*sn(f*.48), lid=bl(520, 2)); kar(f, (x, y-1, 2.8), -.05, .036, box=(10, 9, 8), frac=.8); camera((x+.9, y-9.6, 2.0), (x+.15, y, 2.42), 40, 9.4, 5., .010*sn(f*.24))
        else:
            fz = k_((617, 0), (619, 1)); ch = k_((625, 0), (629, 1)); un = k_((632, 0), (635, 1)); adam(f, tp, s=.46, yaw=.05, burun=f < 617, sq=.02*sn(f*.2)+.10*fl(617, 4)*sn(f*1.5), hr=(-.05, .05*sn(f*.1), .20*k_((575, 0), (585, 1), (612, 1), (617, 0))), gx=.5*k_((575, 0), (585, 1), (612, 1), (617, 0))-.8*ch*(1-un), gz=.1+1.0*ch, lid=max(k_((566, 0), (570, 1), (584, 1), (588, 0)), bl(605, 2), bl(621, 1.8), bl(624, 1.8)), hap=True, mc=k_((561, 1.4), (617, 1.3), (621, 0), (631, -1.2)), mo=1.*un, brow=1.8*un, bh=.4+.9*fz, L=(-.95+.45*ch, -.35-.45*ch, 1.0+.95*ch), R=(1.0, -.25, 1.7+.5*un))
            hx, hy, hz = tp.x-.10, tp.y+.42, tp.z+.70; rise = k_((574, -.95), (584, -.42), (592, -.42), (599, .30), (612, .30), (614, .38), (621, .30), (627, -1.3)); lean_ = k_((608, 0), (616, 1), (619, 1), (622, .2)); lkc = k_((601, 0), (604, 1), (608, 1), (610, 0)); tw = .22*sn(f*1.1)*bl(590, 5)
            if f < 628: tavsan((hx-.42+.05*lean_, hy-.30*lean_, hz+rise), yaw=0, sc=.95, basyaw=k_((594, -.5), (598, -.5), (602, .05), (608, .05), (611, .45), (620, .45)), baseg=.12*lean_, kulak=(tw, -tw+.35*k_((596, 0), (600, 1))), lid=max(.30, bl(606, 2.5)), govde=False, pati=(.0, 0, -5.) if f < 610 else (.05, -.24-.22*lean_, .02))
            if 617 <= f < 628: M = tav.matrix_basis @ Matrix.Translation((.05, -.42, .04)) @ Matrix.Rotation(1.25, 4, 'Z') @ Matrix.Rotation(-.3, 4, 'X'); havuc(M, .62)
            kuspose(W_ @ Vector((.42, -.34, 3.68)), yaw=k_((561, .1), (612, .1), (620, .9)), sc=.50, scarf=True, lid=max(k_((561, 0), (568, 1), (612, 1), (616, 0)), bl(627, 2)), hap=True, sq=.03*sn(f*.2), beak=.8*(f > 621), flap=.7*(620 < f < 632)*abs(sn(f*1.3))); kar(f, (X0, -1, 4.2), .010, .030, box=(6, 6, 5), frac=.75); u = k_((561, 0), (598, 1)); camera((X0+.05, -5.2+.2*u, 4.45+.15*u), (X0-.13, 0, 4.24+.18*u), 32, 5.0, 3.)
    else:             # hirsiz kacar, katir kutur
        gece((X0, 0, 0), 35, (X0+.2, 4.0, 1.5), kfe=230, p2=110, p2p=(X0+1.2, 3.6, 4.6)); B = Vector((X0+.15, 7.2, float(gh(X0+.15, 7.2))-.03)); j_ = abs(sn(f*.5))*.10*(f > 650); W_ = Matrix.Translation(B+Vector((0, 0, j_))); show([PINE[k] for k in range(len(PP)) if abs(PP[k][0]-X0-.15) < 2.4 and PP[k][1] > 0], False); ayipoz(B+Vector((0, 0, j_)), goz=1.2, mut=-.5, kas=1.6, ag=.8); kazak(W_ @ Vector((0, 0, KZ)), (0, 0, 0)); pencere(f, W_, 0, lid=0, beak=lambda i: .7*(sn(f*.9+i) > 0))
        adam(f, W_ @ Vector((-.12, -.10, 3.72)), s=.46, yaw=.05, burun=False, mc=-1.2, mo=.8*(sn(f*.45) > -.2), bh=1.2, L=(-.95, -.35, 1.9+.4*sn(f*.7)), R=(.95, -.35, 1.9-.4*sn(f*.7))); kuspose(W_ @ Vector((.42, -.34, 3.68)), yaw=0, sc=.50, scarf=True, flap=abs(sn(f*1.1)), beak=.8*(sn(f*.8) > 0))
        u = min(1, (f-641)/27); d = u < 1; T0 = Vector((X0+1.5, 3.6, 0)); T1 = Vector((X0-.10, -2.35, 0)); ph = ((f-641)/9) % 1; p = T0.lerp(T1, u); z = .55*4*ph*(1-ph) if d else 0; sq = (.12*sn(pi*ph)-.18*max(0, 1-min(ph, 1-ph)*7)) if d else -.20*fl(668, 3)
        lk = k_((670, 0), (672, .55), (675, .55), (677, 0)); is_ = f >= 681; tavsan((p.x, p.y, float(gh(p.x, p.y))+(.02 if d else -.05)+z), yaw=-.27*d*1.0+.0, sc=1., basyaw=lk, kork=.75*d*(ph if ph > .3 else .3), kulak=(.0, .30*(not d)), lid=max(.28*(not d), bl(674, 2)), sq=sq+(-.05*abs(sn(f*2.2)) if is_ else 0), pitch=(.28*(ph-.5)*2 if d else 0), bacak=(sn(TAU*ph)*.9 if d else 0), pati=None if d else (.075, -.27, .30))
        M = tav.matrix_basis @ tvh.matrix_basis @ Matrix.Translation((-.20 if not is_ else -.06, -.225, -.10)) @ Matrix.Rotation(pi/2-.08, 4, 'Z'); havuc(M, .95, 1. if not is_ else .62); show([HARF[0]], False)
        if d: bhp((f-641) % 9+641, 641, (p.x+.15, p.y+.6, .0), 5, 9, .16, .22, .24)
        kar(f, (X0, -2, 2.2), .012, .032, box=(9, 9, 7), frac=.65); u2 = k_((641, 0), (668, 1)); camera((X0-.05, -5.6+.5*u2, 1.0-.18*u2), (X0+.05, 0, 1.75-.72*u2), 40, 8.2-5.5*u2, 5.)
if __name__ == '__main__': cam.clip_end = 500; calistir(pose)
