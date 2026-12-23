"""KAHVALTI - 25 saniyelik 3B cizgi film. Kullanim: python3 kahvalti.py CIKTI KARELER [genislik] [ornek]"""
import sonisik
globals().update({k: v for k, v in vars(sonisik).items() if not k.startswith('__')})
for o in col.objects:
    if o != camo: o.hide_render = True                     # onceki filmler kapali; kedi kafasi odunc
OLD = set(col.objects)
NOCAP = [o for o in CAT if o.name.split('.')[0] in ('ncap', 'nband', 'npom')]; CATF = [o for o in CAT if o not in NOCAP]
GS = 9.; gcat.scale = (GS,)*3

# ================================================================ MODELLER
m_shell, n, o = newmat('shell'); tc = n('ShaderNodeTexCoord'); vo = n('ShaderNodeTexVoronoi', Vector=tc.outputs[3], Scale=13.); sp = n.ramp(vo.outputs[0], [(.10, '#b98a5e'), (.17, '#fbe9d2')])
b = n('ShaderNodeBsdfPrincipled', Roughness=.42, i0=sp); n.set(b, 'Coat Weight', .25); n.set(o, 0, b.outputs[0])
m_shell2 = pbr('shell2', '#f3dcc0', .45, Coat_Weight=.2); m_shin = pbr('shin', '#fff8ec', .6); m_elid = pbr('elid', '#eccfae', .5); m_blush = pbr('blush', '#ff9a86', .8); m_brow = pbr('brow', '#7a4a2c', .7); m_limb = pbr('limb', '#e8b98c', .55); m_shoe = pbr('shoe', '#e8413c', .3, Coat_Weight=.7); m_crack = pbr('crackm', '#4a2c1c', .9)
def eR(th): return .39*np.sin(th)*(1+.13*np.cos(th))
def ept(th, ph, k=1.): r = eR(th)*k; return np.stack([r*np.sin(ph), -r*np.cos(ph), .5+(-.5*np.cos(th))*k], -1)
def lath(name, t0, t1, mat, parent, inner=False, NP=96, NT=40):
    ph = np.linspace(0, TAU, NP, False); T0, T1 = (np.broadcast_to(t, NP) for t in (t0, t1)); V = np.concatenate([ept(T0+(T1-T0)*i/NT, ph) for i in range(NT+1)])
    o = mesh(name, V, [(i*NP+j, i*NP+(j+1) % NP, (i+1)*NP+(j+1) % NP, (i+1)*NP+j) for i in range(NT) for j in range(NP)], mat, parent)
    if inner: o.data.materials.append(m_shin); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .022; md.offset = -1; md.material_offset = 1
    return o
ZG = 1.62+.13*(2*np.abs(((np.arange(96)/96*9) % 1)-.5)*2-1)*(1+.35*np.sin(np.arange(96)*1.7))
egg = empty('egg'); eb = empty('eb', egg); eggW = lath('eggW', .001, math.pi-.001, m_shell, eb)
EE = [(s*.128, -.300, .565) for s in (-1, 1)]; ERR = .105; eeye, elid, elidb, ebrow = {}, {}, {}, {}; m_ee = eyemat('ee', [(0, '#5a2d12'), (.5, '#a8632a'), (1, '#e8b060')], '#ffffff'); ehl = []
for s, e in zip((-1, 1), EE):
    eeye[s] = sphere('ee', ERR, m_ee, eb, e, 48); elid[s] = halfsphere('elid', ERR*1.05, m_elid, eb); elid[s].location = e; elidb[s] = halfsphere('elidb', ERR*1.04, m_elid, eb); elidb[s].location = e
    ehl += [sphere('ehl', .021, m_hl, eb, (e[0]-.034, e[1]-ERR*.91, e[2]+.040), 16, (1, .45, 1.1)), sphere('ehl', .010, m_hl, eb, (e[0]+.036, e[1]-ERR*.93, e[2]-.030), 12, (1, .5, 1))]
    sphere('blush', .05, m_blush, eb, (s*.225, -.298, .435), 24, (1, .30, .62)).rotation_euler = (0, 0, s*.62); ebrow[s] = tube('ebrow', [(0, 0, 0)]*10, .014, m_brow, eb)
esm = tube('esm', [(0, 0, 0)]*17, .0085, m_line, eb); emo = sphere('emo', 1, m_mouth, eb, seg=32); eto = sphere('eto', 1, m_tongue, eb, seg=24)
earm = {s: tube('earm', [(0, 0, 0)]*14, .026, m_limb, eb) for s in (-1, 1)}; ehnd = {s: sphere('ehnd', .05, m_limb, eb, seg=24) for s in (-1, 1)}
eleg = {s: tube('eleg', [(0, 0, 0)]*8, .028, m_limb, egg) for s in (-1, 1)}; efoot = {}
for s in (-1, 1): efoot[s] = sdf('efoot', lambda P: np.maximum(ell(P, (0, -.035, .045), (.060, .095, .058)), -P[..., 2]), (-.09, -.16, -.02), (.09, .09, .13), .008, m_shoe, egg)
# catlaklar
_ph = np.arange(97)/96*TAU+math.pi; CRK = [ept(np.r_[ZG, ZG[:1]][(np.arange(97)+48) % 96], _ph, 1.004)]
def jag(th0, ph0, dth, dph, k=9): t = np.linspace(0, 1, k); z = rng.uniform(-.09, .09, k)*(t > 0); return ept(th0+dth*t+z, ph0+dph*t+z[::-1], 1.004)
CRK += [jag(1.62, .15, .75, .35), jag(1.6, -.5, -.6, -.3), jag(1.66, .9, .6, .5), jag(2.2, .4, .5, -.6), jag(1.6, 1.2, -.7, .1), jag(1.6, -1.1, .7, -.2)]
def lerp_path(P, q, N=60):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, max(1e-4, q)*d[-1], N); return np.stack([np.interp(t, d, P[:, i]) for i in range(3)], 1)
crk = [tube('crk', [(0, 0, 0)]*60, .007, m_crack, eb) for _ in CRK]
EGG = [o for o in tree(egg) if o.type != 'EMPTY']
# civciv
m_beak = pbr('beak', '#ff9326', .35, Coat_Weight=.5); m_bead = pbr('bead', '#0c0a10', .06, Coat_Weight=1.); m_yb = pbr('ybody', '#ffb82a', .9)
chick = empty('chick'); cbd = sdf('cbd', lambda P: smin(ell(P, (0, .01, .22), (.25, .235, .215)), ell(P, (0, -.02, .50), (.205, .195, .19)), .07), (-.32, -.32, -.05), (.32, .32, .76), .014, m_yb, chick)
CE_ = [(s*.095, -.190, .535) for s in (-1, 1)]
ycol = lambda P: mixc(np.tile(rgb('#ffac1c'), (len(P), 1)), rgb('#ffd64e'), sst(.1, .62, P[:, 2]+.05*pn(P*9)))
fur(cbd, 11000, .055, .0022, ycol, lambda P, Nn: np.min([np.linalg.norm(P-np.array(q), axis=1) for q in CE_+[(0, -.205, .47)]], 0) > .052, (0, .4, -.35), mat=m_fur)
fur(cbd, 5000, .13, .0024, ycol, lambda P, Nn: (P[:, 2] > .665) & (np.abs(P[:, 0]) < .05), (0, .2, .9), mat=m_fur)
for e in CE_: sphere('cey', .046, m_bead, chick, e, 28); sphere('chl', .014, m_hl, chick, (e[0]-.014, e[1]-.038, e[2]+.018), 12, (1, .5, 1));
for s in (-1, 1): sphere('cbl', .035, m_blush, chick, (s*.158, -.150, .455), 16, (1, .5, .7))
bkU = sdf('bkU', lambda P: np.maximum(cone(P, (0, 0, 0), (0, -.085, -.012), .048, .006), -P[..., 2]-.004), (-.07, -.12, -.03), (.07, .06, .07), .005, m_beak, chick); bkU.location = (0, -.200, .478)
bkL = sdf('bkL', lambda P: np.maximum(cone(P, (0, 0, 0), (0, -.062, .006), .040, .006), P[..., 2]-.004), (-.07, -.12, -.07), (.07, .06, .03), .005, m_beak, chick); bkL.location = (0, -.198, .474)
cw = {}
for s in (-1, 1):
    cw[s] = empty('cw', chick); cw[s].location = (s*.225, 0, .30); g_ = sphere('cwg', 1, m_yb, cw[s], (0, 0, 0), 24, noise=lambda v: v*np.array([.035, .085, .125])+np.array([s*.02, .02, -.09])); fur(g_, 1500, .05, .0022, ycol, None, (0, .3, -.8), mat=m_fur)
    tube('cft', [(s*.09, 0, .04), (s*.09, -.02, .01), (s*.09, -.10, .012)], [.016, .018, .014], m_beak, chick); tube('cft', [(s*.05, -.09, .012), (s*.09, -.02, .012), (s*.135, -.085, .012)], .013, m_beak, chick)
shB = lath('shB', .001, ZG, m_shell, None, True); shT = lath('shT', ZG, math.pi-.001, m_shell, None, True)
def clone(o, parent=None, m=None):
    q = o.copy(); col.objects.link(q); q.parent = parent; m = {} if m is None else m; m[o] = q
    for c in list(o.children): clone(c, q, m)
    return q, m
# asci sapkasi: buyuk ve mini
m_hat = pbr('hat', '#ffffff', .85, Sheen_Weight=.5)
def hatf(P):
    r = np.hypot(P[..., 0], P[..., 1]); d = np.maximum(r-.15-.008*np.cos(np.arctan2(P[..., 1], P[..., 0])*18), np.abs(P[..., 2]-.07)-.09)
    for k in range(6): a_ = TAU*k/6; d = smin(d, np.linalg.norm(P-np.array([.12*cs(a_), .12*sn(a_), .235]), axis=-1)-.105, .035)
    return smin(d, np.linalg.norm(P-np.array([0, 0, .29]), axis=-1)-.12, .04)
hat = sdf('hat', hatf, (-.28, -.28, -.04), (.28, .28, .46), .012, m_hat, ghead); hat.location = (0, .03, .485); hat.rotation_euler = (-.08, .10, 0)
minih = clone(hat, chick)[0]; minih.location = (.03, 0, .655); minih.scale = (.62,)*3
kerch = tube('kerch', np.c_[.175*np.cos(a[::2]), .02+.165*np.sin(a[::2]), np.full(48, .055)], .040, m_shoe, gcat, True); CATF += [hat, kerch]
# uzun kollu pati, pembe yastikli
def paw2(P):
    d = smin(ell(P, (0, 0, 0), (.115, .15, .085)), cone(P, (0, .05, .0), (0, 1.5, .0), .085, .125), .04)
    for x_, y_ in ((-.055, -.10), (0, -.115), (.055, -.10)): d = smin(d, ell(P, (x_, y_, -.01), (.05, .06, .06)), .02)
    return d
P2 = {}
for s in (-1, 1):
    g_ = sdf('gp2', paw2, (-.2, -.25, -.2), (.2, 1.6, .2), .013, m_skin); g_.scale = (GS,)*3; P2[s] = g_
    pads = [((0, .02, -.080), (.056, .050, .036)), ((-.055, -.125, -.045), (.025, .028, .030)), ((0, -.145, -.048), (.025, .028, .030)), ((.055, -.125, -.045), (.025, .028, .030))]
    fur(g_, 44000, .030, .0011, lambda P: mixc(CR, mixc(np.tile(OR, (len(P), 1)), DK, sst(.3, .7, np.sin(P[:, 1]*30))*(P[:, 1] > .2)), sst(-.02, .08, P[:, 1])), lambda P, Nn: np.min([np.linalg.norm((P-np.array(c))/np.array(r), axis=1) for c, r in pads], 0) > 1.15, (0, -.5, -.1), mat=m_fur)
    for c, r in pads: sphere('pad', 1, m_nose, g_, c, 28, r)
def pawat(s, pos, root, palm=False, twist=0.):
    q = (Vector(root)-Vector(pos)).to_track_quat('Y', 'Z') @ Matrix.Rotation((math.pi if palm else 0)+twist, 3, 'Y').to_quaternion(); P2[s].rotation_mode = 'QUATERNION'; P2[s].location = pos; P2[s].rotation_quaternion = q; show(tree(P2[s]), True)

# ---------------------------------------------------------------- mutfak
KT = []
def kt(o): KT.append(o); return o
def rb_(name, c, h, r, mat, res=None, rz=0., parent=None):
    m_ = max(h); res = res or m_/16; o = sdf(name, lambda P: rbox(P, (0, 0, 0), h, r), tuple(-x-3*res for x in h), tuple(x+3*res for x in h), res, mat, parent); o.location = c; o.rotation_euler = (0, 0, rz); return o
def slab(name, lo, hi, mat, bev=.08):
    lo, hi = np.array(lo, float), np.array(hi, float); c = (lo+hi)/2; x, y, z = (hi-lo)/2; o = mesh(name, [(i*x, j*y, k*z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, smooth=False); o.location = c
    if bev: m_ = o.modifiers.new('b', 'BEVEL'); m_.width = bev; m_.segments = 3
    return kt(o)
m_top, n, o = newmat('top'); g = n('ShaderNodeNewGeometry'); mp = n('ShaderNodeMapping', Vector=g.outputs[0]); mp.inputs['Scale'].default_value = (.10, 1.1, 1.)
nz = n('ShaderNodeTexNoise', Vector=mp.outputs[0], Scale=1.6, Detail=5.0, Distortion=1.2); c = n.ramp(nz.outputs[0], [(.3, '#c98a4e'), (.5, '#e8b778'), (.7, '#f6d3a0')]); b = n('ShaderNodeBsdfPrincipled', Roughness=.32, i0=c); n.set(b, 'Coat Weight', .5); n.set(o, 0, b.outputs[0])
def tiles(name, c1, c2, mort, sc, plane, check=False, rough=.2):
    m, n, o = newmat(name); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); v = n('ShaderNodeCombineXYZ', i0=s.outputs[0], i1=s.outputs[2 if plane == 'xz' else 1])
    if check: t = n('ShaderNodeTexChecker', Vector=v.outputs[0], Scale=sc); n.set(t, 1, lin(c1)); n.set(t, 2, lin(c2)); cc = t.outputs[0]
    else: t = n('ShaderNodeTexBrick', dict(offset=.5), Vector=v.outputs[0], Scale=sc); n.set(t, 1, lin(c1)); n.set(t, 2, lin(c2)); n.set(t, 3, lin(mort)); n.set(t, 'Mortar Size', .012); cc = t.outputs[0]
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=cc); n.set(b, 'Coat Weight', .4); n.set(o, 0, b.outputs[0]); return m
slab('ctop', (-22, -5, -.8), (14, 5.5, 0), m_top, .14); m_cab = pbr('cab', '#3fa9a0', .4, Coat_Weight=.4); slab('cab', (-21.6, -4.5, -15), (13.5, 5., -.8), m_cab, .05)
for k in range(6): z = -2.9-2.3*k; slab('drw', (13.45, -3.9, z-.95), (13.75, 4.4, z+.95), pbr('drw', '#57c0b5', .4, Coat_Weight=.4), .1); sphere('knob', .28, brass, None, (13.95, .2, z), 24); KT.append(bpy.data.objects[-1] if False else col.objects[-1])
m_kw = tiles('kwall', '#ffe9c9', '#ffdfb8', '#fff8ec', .42, 'xz'); kt(mesh('kwall', [(-60, 17, -16), (60, 17, -16), (60, 17, 40), (-60, 17, 40)], [(0, 1, 2, 3)], m_kw, smooth=False)); m_fl = tiles('kfloor', '#fff4e2', '#e2574c', '#ffffff', .36, 'xy', True); kt(mesh('kfl', [(-60, -40, -15), (60, -40, -15), (60, 17, -15), (-60, 17, -15)], [(0, 1, 2, 3)], m_fl, smooth=False))
# pencere, raf, perde
m_sky, n, o = newmat('sky'); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); f_ = n('ShaderNodeMapRange', i0=s.outputs[2], i1=3., i2=15.); nz = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=.22, Detail=4.0); c1 = n.ramp(f_.outputs[0], [(0, '#fff1cf'), (1, '#6cc4ff')]); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, n('ShaderNodeMapRange', i0=nz.outputs[0], i1=.5, i2=.62).outputs[0]); n.set(mx, 6, c1); n.set(mx, 7, (1, 1, 1, 1)); e = n('ShaderNodeEmission', Color=mx.outputs[2], Strength=.95); n.set(o, 0, e.outputs[0])
m_wfr = pbr('wfr', '#ffffff', .4, Coat_Weight=.3); m_cur = pbr('cur', '#ff8f86', .9, Sheen_Weight=.5)
for wx in (-13., 5.):
    kt(mesh('sky', [(wx-4.5, 16.9, 3), (wx+4.5, 16.9, 3), (wx+4.5, 16.9, 14), (wx-4.5, 16.9, 14)], [(0, 1, 2, 3)], m_sky, smooth=False))
    for x0, x1, z0, z1 in ((-4.9, 4.9, 2.4, 3.1), (-4.9, 4.9, 13.9, 14.5), (-4.9, -4.3, 3, 14), (4.3, 4.9, 3, 14), (-.2, .2, 3, 14), (-4.5, 4.5, 8.4, 8.8)): slab('wf', (wx+x0, 16.4-.04*(x1-x0 > 2), z0), (wx+x1, 17, z1), m_wfr, .05)
    for s in (-1, 1): u, v_ = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 10), indexing='ij'); V = np.stack([wx+s*(5.6-3.4*u*(.55+.45*v_)), 15.9+.28*np.sin(u*TAU*5), 14.8-9.5*(1-v_)], -1).reshape(-1, 3); kt(mesh('cur', V, [(i*10+j, (i+1)*10+j, (i+1)*10+j+1, i*10+j+1) for i in range(59) for j in range(9)], m_cur))
slab('raf', (-6.6, 14.6, 8.2), (-1.6, 17, 8.6), m_top); RC = ['#ff7b6b', '#ffd05a', '#5cc7b8', '#7f9bff']
for k in range(4): o = kt(sdf('jarp', lambda P: smin(rbox(P, (0, 0, 0), (.48, .48, .75), .22), rbox(P, (0, 0, .85), (.3, .3, .18), .1), .08), (-.6, -.6, -.85), (.6, .6, 1.15), .05, pbr('jp', RC[k], .3, Coat_Weight=.6))); o.location = (-5.8+1.15*k, 15.6, 9.4)
# ocak + tava + tereyagi
PX = -14.6; slab('ocak', (PX-3.4, -2.6, 0), (PX+3.2, 3.8, .28), pbr('ocak', '#2e3040', .2, Coat_Weight=.8), .1); m_iron = pbr('iron', '#33353f', .35, Metallic=.6, Coat_Weight=.5)
v, f = [], []; prof = [(0, .52), (1.75, .52), (1.95, .60), (2.2, 1.15), (2.32, 1.15), (2.1, .50), (1.9, .38), (0, .38)]
for r_, z_ in prof: v += [(r_*cs(TAU*j/72), r_*sn(TAU*j/72), z_) for j in range(72)]
pan = kt(mesh('pan', v, [(i*72+j, i*72+(j+1) % 72, (i+1)*72+(j+1) % 72, (i+1)*72+j) for i in range(7) for j in range(72)], m_iron)); pan.location = (PX, .3, 0); kt(tube('psap', [(PX-2.1, -.4, 1.0), (PX-3.2, -1.0, 1.25), (PX-5.2, -2.2, 1.35)], [.16, .2, .26], pbr('sap', '#c2452f', .4, Coat_Weight=.5)))
m_but = pbr('but', '#ffd84f', .3, Coat_Weight=.6); m_melt = pbr('melt', '#ffc83a', .08, Coat_Weight=1.); btr = kt(rb_('btr', (PX-.2, 0, .85), (.5, .42, .3), .12, m_but)); kt(sphere('melt', 1, m_melt, None, (PX-.1, .1, .53), 48, noise=lambda v: v*np.array([1.35, 1.15, .06])*(1+.10*np.sin(3*np.arctan2(v[:, 1], v[:, 0]))+.06*np.sin(7*np.arctan2(v[:, 1], v[:, 0])))[:, None]))
bub = [(kt(sphere('bub', .09, m_melt, None, seg=14)), rng.uniform(0, TAU), rng.uniform(.3, 1.5), rng.uniform(0, 1)) for _ in range(34)]
m_stm, n, o = newmat('stm'); lw = n('ShaderNodeLayerWeight', Blend=.35); n.set(o, 0, n('ShaderNodeMixShader', i0=n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1., lw.outputs[1]), 2.4), .06), i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Strength=1.1).outputs[0]).outputs[0]); stm_ = [(sphere('stm', .5, m_stm, None, seg=24), k/9) for k in range(9)]; STM = [q[0] for q in stm_]
# karton
CX, CY, PIT = -9.6, -1.6, .98; m_ctn = pbr('ctn', '#9db4c4', .95, Sheen_Weight=.3); SL = [((i-1)*PIT, (j-.5)*PIT) for j in range(2) for i in range(3)]     # 1 = kahramanin yeri (on orta)
def ctnf(P):
    d = rbox(P, (0, 0, .23), (1.62, 1.13, .26), .11)
    for x, y in SL: q = (P-np.array([x, y, .74]))/np.array([.43, .43, .50]); d = -smin(-d, (np.linalg.norm(q, axis=-1)-1)*.43, .03)
    return d+.006*np.sin(P[..., 0]*31)*np.sin(P[..., 1]*29)*np.sin(P[..., 2]*30)
ctn = empty('ctn'); sdf('ctng', ctnf, (-1.75, -1.25, -.06), (1.75, 1.25, .66), .028, m_ctn, ctn); clid = rb_('clid', (0, 1.52, .98), (1.62, .13, 1.02), .11, m_ctn, .05, 0, ctn); clid.rotation_euler = (-.28, 0, 0)
lbl = sphere('lbl', 1, m_shoe, ctn, (0, 1.36, 1.02), 40, (.52, .05, .52)); lbl.rotation_euler = (-.28, 0, 0); CTN = [o for o in tree(ctn) if o.type != 'EMPTY']
OEG = []      # diger yumurtalar + icindeki civcivler
for k, (x, y) in enumerate(SL):
    if k == 1: continue
    r_ = empty('oe', ctn); r_.location = (x, y, .30); wh, _ = clone(eggW, r_); B_, _ = clone(shB, r_); T_, _ = clone(shT, r_); ck, mp_ = clone(chick, r_); show([mp_[minih]], False)
    ck_vis = [q for q in tree(ck) if q.type != 'EMPTY' and q != mp_[minih]]; ct = [tube('oc', [(0, 0, 0)]*60, .007, m_crack, r_) for _ in range(3)]; OEG.append(dict(r=r_, w=wh, B=B_, T=T_, c=ck, m=mp_, v=ck_vis, k=ct))
OEV = [q for d in OEG for q in tree(d['r']) if q.type != 'EMPTY']
# kosu yolu esyalari
def tomato(x, y, s, rz):
    e = empty('tom'); e.location = (x, y, s*.80); e.scale = (s,)*3; e.rotation_euler = (0, .06, rz); g_ = sphere('tomg', 1, pbr('tom', '#ef3b2d', .14, Coat_Weight=1.), e, seg=96, noise=lambda v: np.c_[v[:, 0]*(1+.05*np.cos(5*np.arctan2(v[:, 1], v[:, 0]))*(1-v[:, 2]**2)), v[:, 1]*(1+.05*np.cos(5*np.arctan2(v[:, 1], v[:, 0]))*(1-v[:, 2]**2)), v[:, 2]*.82-.16*np.exp(-(v[:, 0]**2+v[:, 1]**2)/.05)*(v[:, 2] > 0)])
    gr = pbr('tgr', '#4c9a3a', .7); [kt(tube('tl', [(0, 0, .72), (.25*cs(t), .25*sn(t), .84), (.55*cs(t), .55*sn(t), .74)], [.07, .085, .008], gr, e)) for t in np.arange(5)*TAU/5]; kt(tube('ts', [(0, 0, .66), (.03, 0, .85), (.1, .02, 1.0)], .06, gr, e)); kt(g_)
for q in ((-4.6, 2.4, 1.35, .3), (-1.9, 3.4, 1.15, 1.), (-2.6, 1.2, .8, 2.), (9.3, 2.6, 1.3, .5)): tomato(*q)
sk_ = empty('salt'); sk_.location = (6.8, 2.6, 0); [kt(o) for o in (sphere('sg', 1, m_glass, sk_, (0, 0, 1.25), 48, (.78, .78, 1.25)), sphere('sw', 1, pbr('sw', '#ffffff', .9), sk_, (0, 0, .95), 40, (.70, .70, .9)), sphere('sc', .62, m_metal, sk_, (0, 0, 2.45), 40, (1, 1, .8)))]
BT0, BT1, BTZ = .4, 5.0, .62; kt(rb_('bdish', ((BT0+BT1)/2, -1.6, .08), (3.2, 1.25, .10), .09, pbr('dish', '#5aa7e8', .2, Coat_Weight=1.), .06)); bslab = kt(rb_('bslab', ((BT0+BT1)/2, -1.6, .40), (2.45, .80, .27), .10, m_but, .05))
mlk = empty('mlk'); mlk.location = (3.4, 3.4, 0); mlk.rotation_euler = (0, 0, .2); kt(rb_('mk', (0, 0, 1.9), (1.1, 1.1, 1.9), .12, pbr('mk', '#ffffff', .35, Coat_Weight=.4), .12, 0, mlk)); kt(rb_('mkb', (0, -.03, 1.3), (1.12, 1.10, .75), .12, pbr('mkb', '#4f8ff0', .35, Coat_Weight=.4), .1, 0, mlk)); kt(mesh('mkr', [(-1.05, -1.05, 3.75), (1.05, -1.05, 3.75), (1.05, 1.05, 3.75), (-1.05, 1.05, 3.75), (-1.05, 0, 4.9), (1.05, 0, 4.9)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], pbr('mk2', '#4f8ff0', .35), mlk, smooth=False))
splat = [(sphere('spl', 1, m_but, None, seg=14), rng.uniform(0, TAU), rng.uniform(.5, 1.6), rng.uniform(.05, .13)) for _ in range(20)]; SPL = [q[0] for q in splat]
# final tabagi: pankek
plate = empty('plate'); PL = [sphere('plt', 1, pbr('plt', '#fdfdff', .15, Coat_Weight=1.), plate, (0, 0, .10), 64, (1.75, 1.75, .11))]
for k in range(5): PL.append(sphere('pk', 1, pbr('pk', ['#d98b3e', '#e09a4c'][k % 2], .75), plate, (.05*sn(k*2), .05*cs(k*3), .30+.21*k), 56, (1.15-.03*k, 1.13-.03*k, .135)))
PL.append(sphere('sy', 1, pbr('sy', '#8a3c10', .05, Coat_Weight=1.), plate, (0, 0, 1.25), 72, noise=lambda v: np.c_[v[:, :2]*(.80+.24*np.sin(5*np.arctan2(v[:, 1], v[:, 0])))[:, None], v[:, 2]*.06-.30*np.clip(np.hypot(v[:, 0], v[:, 1])*(.80+.24*np.sin(5*np.arctan2(v[:, 1], v[:, 0])))-.86, 0, 1)*3])); PL.append(rb_('pb', (0, 0, 1.40), (.24, .24, .12), .05, m_but, .02, .4, plate))
# kabuk parcaciklari + kalpler
shp = [(tube('shp', [(0, 0, 0), (.05, .01, .07), (.11, 0, 0)], [.03, .045, .02], m_shell2), rng.normal(0, 1, 3), rng.uniform(.7, 1.5)) for _ in range(18)]; SHP = [q[0] for q in shp]
m_hrt = pbr('hrt', '#ff4d6d', .3, Coat_Weight=.6, Emission_Color='#ff4d6d', Emission_Strength=.4); hrt = [sdf('hrt', heartmesh(.13), (-.17, -.03, -.17), (.17, .03, .17), .008, m_hrt) for _ in range(5)]
NEW = [o for o in col.objects if o not in OLD]
# isik
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 3.0; sun.angle = .06; sun.color = (1, .86, .66); suno = link(bpy.data.objects.new('sun', sun)); suno.rotation_euler = (Vector((0, 0, 0))-Vector((-5, -7, 9))).to_track_quat('-Z', 'Y').to_euler()
kf = area('kf', (8, -14, 12), (0, 0, 0), 12, 520, (.80, .88, 1)); krim = area('krim', (0, 12, 13), (0, 0, 1), 9, 1300, (1, .82, .6)); kw_ = area('kwal', (0, 4, 16), (0, 17, 6), 12, 420, (1, .93, .8)); kfl = area('kfl', (20, -10, -2), (16, 0, -12), 8, 500, (1, .92, .85)); LRIG = empty('lrig'); kf.parent = krim.parent = LRIG
for l in scn.world.node_tree.links:
    if l.to_node.name == 'BG' and l.to_socket.name == 'Color': scn.world.node_tree.links.remove(l); break
scn.world.node_tree.nodes['BG'].inputs[0].default_value = lin('#cfe4ff'); scn.world.node_tree.nodes['BG'].inputs[1].default_value = .27
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass

# ================================================================ KUKLALAR
EDEF = dict(pos=(0, 0, 0), yaw=0., tilt=0., roll=0., sq=0., h=.15, legs=True, arms=True, L=(-.44, -.06, .36), R=(.44, -.06, .36), fL=(-.12, 0, 0), fR=(.12, 0, 0), gx=0., gz=0., pup=.5, lid=.05, mo=0., mw=1., mc=1., brow=0., bh=0., crack=0., piv=0.)
def eggpose(f, **k):
    p = {**EDEF, **k}; egg.location = p['pos']; egg.rotation_euler = (0, 0, p['yaw']); show(EGG, True)
    rot = Matrix.Rotation(p['roll'], 3, 'Y') @ Matrix.Rotation(p['tilt'], 3, 'X'); pv = Vector((0, 0, p['piv'])); eb.rotation_mode = 'QUATERNION'; eb.rotation_quaternion = rot.to_quaternion(); eb.location = Vector((0, 0, p['h']))+pv-rot @ pv; s_ = p['sq']; eb.scale = (1-.5*s_, 1-.5*s_, 1+s_)
    for s in (-1, 1):
        eeye[s].rotation_euler = (-p['gz']*.6, 0, p['gx']*.6); u = p['lid']; elid[s].rotation_euler = (-1.12+u*2, s*.1*(1-u), 0); elidb[s].rotation_euler = (math.pi+1.2-.62*u, 0, 0)
        t = np.linspace(-1, 1, 10); bx = s*.128+t*.062; bz = .715+.05*p['bh']+.012*(1-t**2)-s*t*.030*p['brow']; th = np.arccos(np.clip(1-2*bz, -1, 1)); settube(ebrow[s], np.c_[bx, -np.sqrt(np.maximum(eR(th)**2-bx**2, .001))-.012, bz], .013*(1-.4*t**2))
        h = np.array(p['L'] if s < 0 else p['R'], float); a_ = np.array([s*.355, -.04, .42]); m_ = (a_+h)/2+np.array([s*.05, .05, -.09]); settube(earm[s], bez([a_, m_, m_, h], 14), .025); ehnd[s].location = h
        ft = np.array(p['fL'] if s < 0 else p['fR'], float); hp_ = np.array([s*.12, 0, p['h']+.07]); an = ft+np.array([0, .01, .07]); kn = (hp_+an)/2+np.array([0, -.05, .02]); settube(eleg[s], bez([hp_, kn, kn, an], 8), .028); efoot[s].location = ft
    n_ = m_ee.node_tree.nodes; n_['pupil'].outputs[0].default_value = p['pup']; n_['iris'].outputs[0].default_value = .74; show(ehl, p['lid'] < .5)
    t = np.linspace(-1, 1, 17); mw, mc = p['mw'], p['mc']; mx_ = t*.070*mw; mz = .405-.030*mc*(1-t**2)+.012*mc; settube(esm, np.c_[mx_, -np.sqrt(np.maximum(.385**2-mx_**2, .01))-.004, mz], .0085)
    mo = p['mo']; esm.hide_render = mo > .04; show([emo, eto], mo > .04)
    if mo > .04: emo.scale = (.062*mw, .03, .070*mo); emo.location = (0, -.372, .395); eto.scale = (.040*mw, .022, .026*mo); eto.location = (0, -.383, .395-.040*mo)
    show([*earm.values(), *ehnd.values()], p['arms']); show([*eleg.values(), *efoot.values()], p['legs'])
    q = p['crack']
    for k, (c, P) in enumerate(zip(crk, CRK)):
        u = min(1, max(0, q*1.6-k*.12)); c.hide_render = u <= .01
        if u > .01: settube(c, lerp_path(P, u), .0065)
def chickpose(root, mp_=None, pos=(0, 0, 0), yaw=0., sc=1., sq=0., beak=0., flap=0., tilt=0., roll=0.):
    g_ = (lambda o: o) if mp_ is None else (lambda o: mp_[o]); root.location = pos; root.rotation_euler = (tilt, roll, yaw); root.scale = (sc*(1-.5*sq), sc*(1-.5*sq), sc*(1+sq)); g_(bkU).rotation_euler = (-.35*beak, 0, 0); g_(bkL).rotation_euler = (.75*beak, 0, 0)
    for s in (-1, 1): g_(cw[s]).rotation_euler = (0, -s*(.15+1.5*flap), 0)
CKV = [q for q in tree(chick) if q.type != 'EMPTY' and q != minih]
def shell(o, pos, rot=(0, 0, 0), sc=1.): o.hide_render = False; o.location = pos; o.rotation_euler = rot; o.scale = (sc,)*3
def cat_(loc, mo=0., **k):
    show(CATF, True); gcatpose(loc, mo=mo, **k); lv = G[lid[1]].rotation_euler[0]; show([G[h] for h in hls], lv < -.12); show(LASH.values(), lv > .70); show([G[mouth], G[tong]], mo > .04)

# ================================================================ ANIMASYON
CUT4 = (76, 130, 164, 214, 282, 340, 392, 470, 540); END = 612
def pose(f):
    sh = sum(f > c for c in CUT4)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p); br = sn(TAU*f/60)
    show(NEW, False); show(CAT, False); show(KT, True); show(CTN, True); show(STM, False); gs_bad = []
    ctn.location = (CX, CY, 0); ctn.rotation_euler = (0, 0, 0); full = set(range(5))
    def karton(shake=None):
        for i, d in enumerate(OEG): d['w'].hide_render = i not in full; d['r'].rotation_euler = (0, 0, i*1.7)
    slot = lambda k: (CX+SL[k][0], CY+SL[k][1], .30); LRIG.location = (CX, 0, 0)
    if sh == 1:       # gunaydin
        yawn = k_((24, 0), (31, 1), (40, 1), (46, 0)); up = k_((56, 0), (61, 1)); grab = k_((50, 0), (63, 1)); lift = k_((66, 0), (76, 1)); karton()
        eggpose(f, pos=slot(1), h=0, legs=False, arms=False, lid=max(k_((8, 1), (16, .45), (22, .5), (30, .9), (40, .9), (47, .05)), bl(52, 2.5)), gx=k_((44, 0), (49, .6), (56, .2)), gz=k_((44, 0), (56, 0), (61, .75)), mo=max(.95*yawn, .5*up), mw=.8+.3*(1-yawn)-.35*up, mc=1., pup=k_((56, .52), (62, .26)), bh=.5*yawn+up, brow=up, roll=.05*sn(f*.18)*(f < 56), tilt=-.10*yawn, sq=.07*yawn+.03*fl(8))
        i = 3; d = OEG[i]; p0 = Vector(slot(4)); P_ = p0+Vector((0, .55, 1.75+5.5*(1-grab)+4.5*lift)); d['r'].location = Vector((SL[4][0], SL[4][1], .30))+Vector((0, 0, 4.5*lift)); pawat(1, P_, P_+Vector((1.2, 5.5, 6.0)), False)
        camera((CX+.5-.004*f, -8.6+.012*f, 2.5), (CX, -1.2, 1.10), 30, 6.2, 2.8)
    else:
        for d, k in zip(OEG, (0, 2, 3, 4, 5)): d['r'].location = (SL[k][0], SL[k][1], .30)
    if sh == 2:       # asci kedi ve cizirdayan tava
        g = f-77; full = {0, 1, 2, 4}; karton(); LRIG.location = (PX, 0, 0); lick = k_((96, 0), (102, 1), (112, 1), (118, 0))
        cat_((PX+.2, 8.6, 1.9+.12*br), hrot=(.10, .05*sn(g*.09), k_((80, 0), (92, -.04), (112, .16))), gx=k_((80, -.1), (104, -.1), (112, .6)), gz=k_((80, -.45), (104, -.45), (112, -.35)), pup=k_((106, .42), (114, .20)), lidv=max(k_((78, .34), (106, .34), (112, .24)), bl(92)), earf=-.15, mw=1.6, mo=.55*lick, em=.12)
        q = Vector((PX+2.0, -.3, 1.35+.12*sn(g*.2))); pawat(1, q, (PX+5.2, 8.5, .6), True); shell(eggW, q+Vector((0, -.15, .75)), (0, .12*sn(g*.2), .5)); eggW.parent = None
        for j, (o, ph) in enumerate(stm_): u = (ph+g/46) % 1; o.hide_render = False; o.location = (PX-.6+1.2*sn(j*2.4)+.4*sn(u*5+j), .4*cs(j*3), .8+3.6*u); o.scale = (.5+1.3*u,)*3 if u < .8 else (1.54*(1-u)*5,)*3
        camera((PX+2.0-.010*g, -7.4+.02*g, 2.3), (PX+.25, 2.5, 3.05), 48, 14.5, 9.)
    elif sh == 3:     # yutkunma
        full = {0, 1, 2, 4}; karton(); fr = sn(f*2.7)*.012; gulp = fl(144, 3.); zip_ = k_((156, 0), (164, 1)); cr = k_((152, 0), (157, 1))-zip_
        eggpose(f, pos=(slot(1)[0]+fr, slot(1)[1], slot(1)[2]+2.6*zip_**1.5), h=0, legs=zip_ > 0, arms=zip_ > 0, lid=max(.0, bl(140, 2.5)), gx=k_((131, -.75), (142, -.7), (148, 0)), gz=k_((131, .2), (148, .1), (152, .85)), pup=k_((131, .24), (150, .18)), mo=.9*k_((150, 0), (154, 1)), mw=k_((131, .5), (150, .5), (154, 1.1)), mc=-1.3, brow=1.5, bh=1., sq=.10*gulp*sn(f*1.1)-.16*cr+.22*zip_, L=(-.5, -.1, .85), R=(.5, -.1, .85), fL=(-.12, 0, -.12), fR=(.12, 0, -.12))
        q = Vector((CX+.1, -.9, 3.0+3.4*(1-k_((148, 0), (163, 1))))); pawat(1, q, q+Vector((.8, 6, 3.6))); camera((CX+.15, -5.6, 1.35), (CX, -1.6, .95), 28, 3.55, 1.9)
    elif sh == 4:     # firlar, kosar; patiler kovalar
        full = {0, 1, 2, 4}; karton(); g = f-165; land = 173; run = max(0, f-178); x = CX+.2+.115*run+.0011*run**2; y = -3.95; z = max(0, 1.6*(1-((f-165)/8)**2)) if f < land else 0.; ph = f*1.25; r_ = float(f >= 178)
        eggpose(f, pos=(x, y, z+.05*abs(sn(ph))*r_), yaw=k_((172, 0), (180, 1.0)), h=.15, tilt=.10*r_, roll=.10*sn(ph)*r_, sq=.2*(f < land)-.25*fl(land, 2.5), fL=(-.12, -.20*sn(ph)*r_, .13*max(0, cs(ph))*r_), fR=(.12, .20*sn(ph)*r_, .13*max(0, -cs(ph))*r_), L=(-.50, -.05+.16*sn(ph), .66+.06*cs(ph*2)), R=(.50, -.05-.16*sn(ph), .66), gx=-.35*r_, gz=0, pup=.24, lid=0, mo=.95+.15*sn(ph), mw=1.15, brow=1.4, bh=1.)
        s1 = k_((171, 0), (176, 1), (182, 1), (190, 0)); s2 = k_((190, 0), (196, 1), (204, 1), (212, 0)); q1 = Vector((CX-.5, -1.6+.6*(1-s1), .85+4.2*(1-s1))); q2 = Vector((CX+.7, -2.9+.6*(1-s2), .85+4.2*(1-s2))); pawat(1, q1 if f < 190 else q2, (CX+.6, 9.0, 3.6))
        cat_((CX+4.0, 9.6, 1.9), hrot=(.22, 0, -.2), gx=-.3, gz=-.6, pup=.30, lidv=.16, mw=1.3, earf=.15); j = .10*(fl(176, 3)+fl(196, 3)); cx_ = x*.75+(CX+.9)*.25
        camera((cx_+1.5, -9.8, 1.7+j*sn(f*3)), (cx_-.15, -2.2, 1.55+j*cs(f*3.3)), 37, 7.0, 3.2)
    elif sh == 5:     # tereyaginda sorf
        full = {0, 1, 2, 4}; karton(); jump0, jump1, off, land = 232, 243, 262, 269; ph = f*1.25
        x = k_((214, -5.2), (215, -5.0)) if False else np.interp(f, [214, jump0, jump1, off, land, 283], [-5.0, -1.9, .9, 5.1, 6.6, 9.2]); on = jump1 <= f <= off; air1 = jump0 < f < jump1; air2 = off < f < land; hz_ = BTZ+.05
        z = 0.
        if air1: u = (f-jump0)/(jump1-jump0); z = hz_*u+1.5*u*(1-u)*2.2
        elif on: z = hz_
        elif air2: u = (f-off)/(land-off); z = hz_*(1-u)+.5*u*(1-u)*4
        rn = float(not (on or air1 or air2)); wob = sn(f*.55)*on
        eggpose(f, pos=(x, -1.75, z+.05*abs(sn(ph))*rn), yaw=k_((230, .95), (242, .55), (262, .55), (270, .95)), tilt=.10*rn-.12*on, roll=.10*sn(ph)*rn+.16*wob, sq=.18*(air1 or air2)-.18*fl(jump1, 2.5)*on-.2*fl(land, 2.5), fL=(-.12, -.20*sn(ph)*rn-.10*on, .13*max(0, cs(ph))*rn), fR=(.12, .20*sn(ph)*rn+.12*on, .13*max(0, -cs(ph))*rn), L=(-.56, -.05, .62+.12*wob) if on else (-.50, -.05+.16*sn(ph), .66), R=(.56, -.05, .62-.12*wob) if on else (.50, -.05-.16*sn(ph), .66), gx=.35 if on else 0, gz=0, pup=.55 if on else .26, lid=.0, mo=1. if on else .9, mw=1.45 if on else 1.1, brow=-.2 if on else 1.4, bh=.6 if on else 1.)
        s1 = k_((222, 0), (228, 1), (232, 1), (240, 0)); s2 = k_((248, 0), (254, 1), (264, 1), (272, 0)); q = Vector((np.interp(f, [222, 240], [-4.6, -3.0]), -1.4, .85+4.5*(1-s1))) if f < 242 else Vector((2.0, -1.5, 1.35+4.2*(1-s2))); pawat(1, q, (q.x+1.0, 9, 5.0)); bslab.scale = (1, 1, 1-.35*k_((252, 0), (254, 1)))
        for o, a_, v_, r_ in splat:
            u = (f-253)/16; o.hide_render = not 0 < u < 1
            if 0 < u < 1: o.location = (2.0+cs(a_)*v_*2.0*u, -1.6+sn(a_)*v_*1.6*u, .6+v_*3.2*u-4.2*u*u); o.scale = (r_, r_*.8, r_*1.2)
        j = .09*(fl(228, 3)+fl(254, 3)); LRIG.location = (x, 0, 0); camera((x+.9, -9.4, 1.9+j*sn(f*3)), (x+.05, -1.2, 1.35+j*cs(f*3)), 35, 7.7, 2.8)
    elif sh == 6:     # ucurum
        g = f-283; x = np.interp(f, [283, 292, 300], [9.6, 12.6, 13.78]); skid = float(292 <= f < 302); tet = k_((300, 0), (306, 1)); fall = k_((328, 0), (341, 1)); w = sn((f-300)*.42)*tet*(1-fall); ph = f*1.25; rn = float(f < 292); LRIG.location = (12, 0, 0)
        eggpose(f, pos=(x+.62*fall, -1.2, -.9*max(0, f-331)**2*.02), yaw=k_((283, 1.45), (300, 1.45), (308, 1.15)), h=.15, piv=-.1, tilt=.10*rn-.35*skid*(1-tet)+(.10+.24*w)*tet+1.0*fall, roll=.10*sn(ph)*rn+.05*w, fL=(-.12, -.20*sn(ph)*rn-.12*(1-rn), .13*max(0, cs(ph))*rn+.10*max(0, w)), fR=(.12, .20*sn(ph)*rn-.02, .13*max(0, -cs(ph))*rn+.10*max(0, -w)), L=(-.52, -.05+.2*sn(f*.9)*tet, .60+.22*cs(f*.9)*tet), R=(.52, -.05+.2*sn(f*.9+2)*tet, .60+.22*cs(f*.9+2)*tet), gx=0, gz=k_((300, 0), (306, -.8)), pup=.18, lid=0, mo=.75+.3*fall, mw=.9, brow=1.5, bh=1.1, mc=-1)
        r_ = k_((312, 0), (330, 1)); q = Vector((12.2, .6, 4.0-2.4*r_)); pawat(1, q, (12.5, 9, 6)); camera((17.6-.012*g, -5.6, 3.5), (13.7, -.6, -.35), 43, 6.5, 3.5)
    elif sh == 7:     # dusus
        g = f-341; u = g/51; zz = -1.0-1.6*u-8.0*u*u; ex_, ey_ = 16.2, -1.4; LRIG.location = (14, 0, -4); pass
        eggpose(f, pos=(ex_, ey_, zz), yaw=.05+.25*sn(g*.07), h=.15, piv=.5, tilt=.70+.16*sn(g*.10), roll=.35*sn(g*.09), L=(-.52, .02+.12*sn(g*.8), .74+.10*cs(g*.8)), R=(.52, .02+.12*sn(g*.8+2), .74+.10*cs(g*.8+2)), fL=(-.15, -.10+.09*sn(g*.6), -.06), fR=(.15, -.10-.09*sn(g*.6), -.06), gx=.3*sn(g*.08), gz=.1, pup=k_((342, .18), (366, .2), (378, .5)), lid=k_((376, 0), (386, 1.)), mo=1.1*k_((342, 1), (372, 1), (380, .0)), mw=1.1, brow=1.5, bh=1., mc=-1.2)
        cat_((16.0, 7.6, -.8), hrot=(.70, 0, 0), gz=-.55, pup=.62, lidv=.02, earf=.8, mw=.8, mo=.9); q = Vector((ex_+.5*(1-u), ey_+1.8-.6*u, zz+4.4-2.3*u)); pawat(1, q, (15.5, 8.0, 3.4), False)
        camera((ex_+.35, ey_-2.7, zz-3.4), (ex_+.10, ey_+.30, zz+.95), 46, 4.7, 4., .05*sn(g*.12))
    elif sh in (8, 9): # avucta: catirt...
        cr = sum(k_((a_, 0), (a_+2, 1))*w_ for a_, w_ in ((430, .22), (440, .22), (448, .26), (455, .30))); pop_ = f >= 460; LRIG.location = (0, -1, 2); B0 = Vector((0, -.9, 3.12)); jt = sum(fl(c, 2.5) for c in (430, 440, 448, 455))*sn(f*2.6)*.05; pz = 2.36+.05*br; dz = Vector((0, 0, pz-2.36))
        pawat(1, (0, -.95, pz), (1.6, 8.5, .4), True); aw = k_((478, 0), (490, 1))
        cat_((0, 7.4, 1.35+.05*br), hrot=(.10, .10*aw*sn(f*.09), 0), gx=-.02, gz=-.30, pup=k_((394, .58), (428, .58), (434, .24), (470, .24), (482, .22), (494, .78)), lidv=max(.04, bl(404), bl(476), bl(488, 4)), earf=k_((394, .6), (418, .1), (428, .1), (434, .85), (478, .8), (492, -.2)), mw=.8+.75*aw, mo=k_((458, 0), (463, .9), (478, .9), (488, .0)))
        if not pop_:
            wake = k_((404, 0), (412, 1)); eggpose(f, pos=B0+dz+Vector((jt, 0, 0)), h=0., legs=False, arms=True, tilt=k_((393, -.35), (406, -.10), (416, 0)), roll=k_((393, .35), (404, .10), (416, 0))+jt*2, lid=max(1-wake*(.98), bl(420, 2.5)), gx=k_((408, 0), (412, -.6), (418, .6), (424, 0)), gz=k_((424, .0), (433, -.9), (446, -.9), (452, .1)), pup=k_((408, .45), (428, .5), (434, .2)), mw=k_((410, .6), (418, 1.35), (429, 1.35), (433, .5)), mc=k_((410, -.8), (418, 1.2), (429, 1.2), (433, -1.4)), mo=.8*k_((449, 0), (453, 1)), brow=k_((416, 1), (420, -.2), (430, -.2), (434, 1.5)), bh=.8, L=(-.42, -.16, .34), R=(.42, -.16, .34), crack=cr)
        else:
            t = f-460; rise = back(t/9); peep = max(0, sn((f-486)*.55))*(486 <= f <= 503)+max(0, sn((f-520)*.5))*(520 <= f <= 533); hop = k_((503, 0), (512, 1)); hs = abs(sn((f-512)*.30))*(512 < f < 534); cp = B0+dz+Vector((0, -.62*hop, .16*(1-hop)+.55*math.sin(math.pi*min(1, max(0, (f-503)/9)))+.10*hs))
            shell(shB, B0+dz, (0, 0, .3)); show(CKV, True); chickpose(chick, pos=cp+Vector((0, 0, -.35*(1-min(1, rise)))), yaw=k_((474, 0), (482, .5), (488, -.45), (496, math.pi*.80), (512, math.pi*.80), (522, .1)), sc=1.12*max(.35, min(1.12, rise)), sq=.12*fl(460, 5)*cs(t)-.14*fl(512, 3), beak=peep, flap=.55*max(0, sn(f*1.1))*(486 <= f <= 503 or f > 512)+.6*(t < 10), tilt=-.18*k_((488, 0), (496, 1), (510, 1), (520, 0)))
            if f < 512: shell(shT, cp+Vector((0, 0, (.10+.16*back((t-3)/8))*1.0)), (.06, .10, .3), 1.)       # kabuk sapka
            else: u = (f-512)/14; shT.hide_render = u > 1; shell(shT, B0+Vector((-1.7*u, 1.0*u, .45+2.0*u-2.6*u*u)), (3*u, 4*u, 0)) if u <= 1 else None
            for o, d_, v_ in shp:
                u = t/20; o.hide_render = not 0 < u < 1
                if 0 < u < 1: o.location = B0+Vector((d_[0]*v_*.9*u, -abs(d_[1])*v_*.7*u, .6+v_*2.2*u-3.0*u*u)); o.rotation_euler = tuple(d_*u*5)
            for i, o in enumerate(hrt):
                u = (f-506-i*5)/26; o.hide_render = not 0 < u < 1
                if 0 < u < 1: o.location = B0+Vector((.55*sn(i*2.3)+.10*sn(u*7+i), -.7, .75+1.35*u)); o.scale = (1.15*math.sin(math.pi*min(1, u*1.05))**.6+.01,)*3
        u = k_((393, 0), (470, 1)) if sh == 8 else 1.; camera((.0, -5.9+.55*u, 4.05), (0, -.6, 3.78+.02*u), 33 if sh == 8 else 34, 4.75-.5*u, 1.9)
    elif sh == 10:    # mutlu kahvalti ... ve kartonun geri kalani
        LRIG.location = (0, 0, 0); X0 = 0.; ctn.location = (-1.35, -2.4, 0); ctn.rotation_euler = (0, 0, .12); plate.location = (2.15, -.2, 0); plate.scale = (.82,)*3; show(PL, True); show([bslab, *[o for o in KT if o.name.startswith(('bdish', 'tomg', 'tl', 'ts', 'mk', 's'))]], False); show([o for o in KT if o.name.startswith('sky')], True)
        full = set(range(5)); karton(); see = k_((578, 0), (584, 1)); st = k_((594, 0), (598, 1))
        cat_((.3, 8.6, 1.25+.12*br+.0*see), hrot=(.16-.05*st, k_((541, .12), (570, -.12), (582, 0)), k_((541, .25), (574, .25), (582, -.12), (592, -.12), (598, 0))), gx=k_((541, .3), (574, .3), (582, -.35), (592, -.35), (597, 0)), gz=k_((541, -.5), (590, -.55), (597, .02)), pup=k_((576, .6), (584, .45), (594, .45), (598, .13)), lidv=k_((541, 1.), (574, 1.), (580, .05)), mw=k_((576, 1.6), (584, .7)), earf=k_((576, -.1), (584, .3), (594, .3), (598, .9)), mo=.75*k_((590, 0), (598, 1)))
        pawat(1, (3.6, 1.6, .85), (4.0, 9, 2.2)); pawat(-1, (-3.2, 1.9, .85), (-3.6, 9, 2.2)); show(CKV+[minih], True); eat = max(0, sn(f*.8)); lk = k_((572, 0), (580, 1)); chickpose(chick, pos=(1.05, -2.5, 0), yaw=.85*(1-lk)-.9*lk, sc=1.05, tilt=.22*eat*(1-lk), beak=eat*.6*(1-lk)+max(0, sn(f*.7))*lk, flap=.5*lk*max(0, sn(f*1.2)))
        for i, d in enumerate(OEG):
            t0 = (566, 573, 578, 584, 588)[(i*2+1) % 5]; q = f-t0; c0 = max(0, min(1, (f-(t0-14))/12)); sk = sn(f*2.3+i)*.10*(0 < c0)*(q < 0); d['r'].rotation_euler = (0, sk, .12*(i-2)); op = q >= 0; d['w'].hide_render = op; show(d['k'], 0 < c0 and not op)
            if 0 < c0 and not op: [settube(c_, lerp_path(CRK[k], c0), .0075) for k, c_ in enumerate(d['k'])]
            show([d['B'], d['T']], op); show(d['v'], op)
            if op: r_ = back(q/7); hz_ = .22*r_+.05*abs(sn(f*.5+i)); chickpose(d['c'], d['m'], pos=(0, 0, hz_), yaw=.25*sn(f*.25+i*2), sc=1.0*max(.5, min(1.05, r_)), beak=max(0, sn(f*.75+i*1.7)), flap=.0); d['T'].location = (0, 0, hz_+.14+.25*fl(t0+2, 4)); d['T'].rotation_euler = (.05, .12*(i % 2*2-1), .3)
        g = f-541; z_ = k_((556, 0), (580, 1)); camera((.25-.45*z_, -17.6+.014*g+2.2*z_, 4.6-.35*z_), (.25-.42*z_, 0, 2.75-.18*z_), 39, 15.8-2.0*z_, 7.)
    if sh != 5: bslab.scale = (1, 1, 1)
    if sh != 2:
        if eggW.parent is None: eggW.parent = eb
        eggW.location = (0, 0, 0); eggW.rotation_euler = (0, 0, 0); eggW.scale = (1,)*3
    for o, a_, r_, ph in bub: u = (ph+f/9.) % 1; o.location = (PX-.1+cs(a_+ph*9)*r_*.85, .1+sn(a_+ph*9)*r_*.75, .56); o.scale = (.4+.9*u,)*3 if u < .85 else (.01,)*3
    btr.location = (PX-.2+.25*sn(f*.11), .1*cs(f*.13), .82); kfl.hide_render = False
    for l in (kf, krim, kw_, kfl, suno): l.hide_render = False
if __name__ == '__main__': cam.clip_end = 400; calistir(pose)
