"""SICACIK 3 - HAVUC HIRSIZI: serinin 3. bolumu (27,5 sn). Kullanim: python3 sicacik3.py CIKTI KARELER [genislik] [ornek]"""
import sicacik2
globals().update({k: v for k, v in vars(sicacik2).items() if not k.startswith('__')})
rng = np.random.default_rng(71); sahne.rng = rng; OLD3 = set(col.objects); X0 = -26.; Z3 = -1.6

# ================================================================ DEV AYAK IZI (son sahnenin zemini)
AYAKP = [((0, -5.0), (3.3, 4.2)), ((0, 2.4), (4.7, 4.9)), ((-4.1, 8.1), (1.15, 1.35)), ((-2.15, 9.7), (1.05, 1.35)), ((0, 10.3), (1.05, 1.4)), ((2.15, 9.8), (1.05, 1.35)), ((4.15, 8.3), (1.3, 1.5))]
def iz2(x, y, cx=X0, cy=0., m=1):
    d = [(np.hypot((x-cx)*m-a, y-cy-b), ra, rb, np.hypot(((x-cx)*m-a)/ra, (y-cy-b)/rb)) for (a, b), (ra, rb) in AYAKP]; q = [(k-1)*min(ra, rb) for _, ra, rb, k in d]; r = smin(q[0], q[1], 1.6)
    for t in q[2:]: r = np.minimum(r, t)
    return r
def gh3(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.minimum(iz2(x, y), iz2(x, y, X0+10.5, 27., -1)); w = 1-sst(-1.0, .25, d); return gh(x, y)*(1-w)+(Z3+.02*np.sin(x*2.7+y)*np.cos(y*3.1))*w+.38*np.exp(-((d-.55)/.55)**2)
xs = np.unique(np.r_[np.linspace(-46, 22, 160), np.linspace(X0-7, X0+18, 330)]); ys = np.unique(np.r_[np.linspace(-20, 48, 160), np.linspace(-11, 13, 320)]); gx3, gy3 = np.meshgrid(xs, ys, indexing='ij'); n1_, n2_ = len(xs), len(ys)
GR3 = mesh('zemk3', np.stack([gx3, gy3, gh3(gx3, gy3)], -1).reshape(-1, 3), [(i*n2_+j, (i+1)*n2_+j, (i+1)*n2_+j+1, i*n2_+j+1) for i in range(n1_-1) for j in range(n2_-1)], m_snow)
IZP = [k for k, (x, y, s_) in enumerate(PP) if min(float(iz2(x, y)), float(iz2(x, y, X0+10.5, 27., -1))) < 1.2]; print('izdeki camlar', IZP)
DEVB = empty('devb'); DEV = [sphere('devt', 1, m_snow, DEVB, (a, b, 0), 40, (ra*.94, rb*.94, .5)) for (a, b), (ra, rb) in AYAKP]+[sphere('devt', 1, m_snow, DEVB, (0, -1.4, 0), 40, (3.4, 4.5, .5))]
for q in DEV: q.visible_camera = False; q.visible_glossy = False; q.visible_diffuse = False
EZK = PINE[0].copy(); col.objects.link(EZK); EZK.location = (X0-2.3, 4.6, Z3+.30); EZK.rotation_euler = (0, 1.50, .9); EZK.scale = (.62, 1.0, .9)   # ezilmis cam

# ================================================================ TAVSAN YUVASI
def tumf(P): d = smin(ell(P, (0, .1, .05), (1.45, 1.25, 1.35)), ell(P, (.9, .2, 0), (.95, .9, .75)), .3); r = np.hypot(P[..., 0], P[..., 2]-.56)-.55; c = np.maximum(r, np.maximum(P[..., 1]-.45, -P[..., 1]-3)); q = np.hypot(np.hypot(P[..., 0], P[..., 2]-.56)-.62, P[..., 1]+1.02)-.13; return smin(np.maximum(d, -c), np.maximum(q, -c-.02), .10)
tum = empty('tum'); TUM = [sdf('tumg', tumf, (-1.9, -1.6, -.3), (2.2, 1.7, 1.7), .04, m_snow, tum), sphere('tumi', .62, glow('tumi', '#8a4a1e', .55), tum, (0, .10, .56), 32, (1, .12, 1))]
m_tpr, n, o = newmat('tpr'); g = n('ShaderNodeNewGeometry'); n1 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=5., Detail=6.); b = n('ShaderNodeBsdfPrincipled', Roughness=.95, i0=n.ramp(n1.outputs[0], [(.3, '#6b4128'), (.55, '#8f5b38'), (.75, '#b07a4c')])); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.7, Distance=.10, Height=n1.outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0])
MGR = [sphere('mgr', 1, m_tpr, None, (0, 0, 0), 96, noise=lambda v: np.c_[v[:, 0]*2.3, np.where(v[:, 1] > 0, v[:, 1]*2.4, v[:, 1]*7.5), np.maximum(v[:, 2]*2.75, -.02)]*(1+.05*pn(v*5, 3.)[:, None]))]
gx_, gy_ = np.meshgrid(np.linspace(-3, 3, 90), np.linspace(-8, 3, 150), indexing='ij'); MGR.append(mesh('mgz', np.stack([gx_, gy_, .02+.03*np.sin(gx_*3+gy_)*np.cos(gy_*2.3)], -1).reshape(-1, 3), [(i*150+j, (i+1)*150+j, (i+1)*150+j+1, i*150+j+1) for i in range(89) for j in range(149)], m_tpr))
m_kok = pbr('kok', '#a9784f', .9); m_smn = pbr('smn', '#e6bd62', .8)
for k in range(13): a = rng.uniform(-1.6, 1.6); y = rng.uniform(-1.0, 1.4); L_ = rng.uniform(.35, .95); z = 2.75*math.sqrt(max(.05, 1-(a/2.3)**2-(max(y, 0)/2.4)**2)); MGR.append(tube('kok', [(a+.10*sn(q*5+k)*q, y+.05*sn(q*4), z+.1-L_*q) for q in np.linspace(0, 1, 9)], np.linspace(.040, .008, 9), m_kok))
for k in range(150): a, r = rng.uniform(0, TAU), rng.uniform(0, 1)**.5; x, y, t = .25+1.45*r*cs(a), .35+1.15*r*sn(a), rng.uniform(0, pi); MGR.append(tube('smn', [(x-.16*cs(t), y-.16*sn(t), .05+.03*rng.uniform()), (x, y, .085+.03*rng.uniform()), (x+.16*cs(t), y+.16*sn(t), .05)], .009, m_smn))
m_agz = glow('agz', '#7fa8ff', .9); MGR.append(sphere('agz', .55, m_agz, None, (-1.45, 1.55, .85), 32, (.7, .15, 1)))

# ================================================================ YAVRULAR ve burun adaylari
SAD = {k: [q for q in tvh.children if q.name.startswith('tkas')][i] for i, k in enumerate((-1, 1))}
def kasla(u): [settube(SAD[k], [(k*.055, -.195, .105+.050*u), (k*.11, -.185, .118+.022*u), (k*.165, -.150, .150-.045*u)], .011) for k in (-1, 1)]
YV = []
for i in range(8): r_, mp = clone(tav); YV.append((r_, mp, [q for q in tree(r_) if q.type != 'EMPTY']))
m_goz = glow('goz', '#ffe7a0', 2.6); GOZ = [[sphere('gozp', .054, m_goz, h, (e[0]*1.02, e[1]-.020, e[2]), 20) for e in TE] for h in [tvh]+[mp[tvh] for _, mp, _ in YV]]
def yavru(i, loc, yaw=0., sc=.52, basyaw=0., baseg=0., kulak=0., kork=0., lid=0., sq=0., pati=None, roll=0., pitch=0.):
    r_, mp, V = YV[i]; show(V, True); r_.location = loc; r_.rotation_euler = (pitch, roll, yaw); r_.scale = (sc*(1-.4*sq), sc*(1-.4*sq), sc*(1+sq)); h = mp[tvh]; h.location = (0, -.10, .46); h.rotation_euler = (baseg, 0, basyaw); h.scale = (1.28,)*3; mp[tgv].location = (0, -.05, .22)
    for k in (-1, 1): e = mp[tke[k]]; e.rotation_euler = (-.10+.9*kork, k*.16+kulak, 0); e.scale = (1.05, 1, .70); mp[tpc[k]].location = (pati[0]*k, pati[1], pati[2]) if pati else (k*.10, -.22, .05); mp[tar[k]].rotation_euler = (0, 0, 0)
    for q in TAC: mp[q].scale[2] = max(.12, 1-lid)*(1. if q.name.startswith('tge') else .9)
kzl = empty('kzl'); m_kzl = pbr('kzl', '#7a4a2c', .7); m_kz2 = pbr('kz2', '#a87245', .7); sphere('kzg', .10, m_kzl, kzl, (0, 0, 0), 24, (1, 1.45, 1))
for k in range(64): u = (k+.5)/64; a = k*2.39996; y = .14-.29*u; r = .105*math.sqrt(max(.03, 1-(y/.16)**2)); s_ = sphere('kzp', .034, m_kz2 if k % 2 else m_kzl, kzl, (r*cs(a), y, r*sn(a)), 12, (1, .45, 1)); s_.rotation_euler = (.5*sn(a), a, 0)
sus = empty('sus'); sphere('susg', .15, pbr('susm', '#d3202f', .12, Coat_Weight=1., Metallic=.35), sus, (0, -.05, 0), 40); sphere('susk', .042, pbr('susk', '#e8c25a', .25, Metallic=.9), sus, (0, -.05, .155), 20, (1, 1, .8)); KZL = [q for q in tree(kzl) if q.type != 'EMPTY']; SUS = [q for q in tree(sus) if q.type != 'EMPTY']
TOP = [sphere('ktop', 1, m_snow, None, seg=36, noise=lambda v: v*(1+.05*pn(v*4, 6.))[:, None]) for _ in range(4)]; HP = [(q, [w for w in tree(q) if w.type != 'EMPTY']) for q in (clone(car)[0] for _ in range(5))]
NEW8 = [o for o in col.objects if o not in OLD3 and o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass

CUT8 = (60, 108, 178, 240, 304, 364, 432, 490); END3 = 660
def koy(e, M, sc=1.): e.rotation_mode = 'QUATERNION'; e.location = M.to_translation(); e.rotation_quaternion = M.to_quaternion(); e.scale = (sc,)*3 if not hasattr(sc, '__len__') else sc
def basM(): return sm_.matrix_basis @ Matrix.LocRotScale(hd_.location, hd_.rotation_quaternion, Vector((1.68,)*3))
def yer(e, sc): M = basM(); s = M.to_scale()[0]; return Matrix.Translation(M @ Vector(sdir(.02, -.04, .385+e))) @ M.to_quaternion().to_matrix().to_4x4() @ Matrix.Scale(sc*s/1.68, 4)
def pose(f):
    KARG.clear(); poz3(f)
    if KARG: karyap(*KARG['a'][0], **KARG['a'][1])
def poz3(f):
    sh = sum(f > c for c in CUT8)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p)
    show(NEW6+NEW7+NEW8+hrt, False); gc = sh <= 2; iz = sh >= 6; GR.hide_render = sh >= 3; GR3.hide_render = not iz; show(PINE, True); NGT.hide_render = not gc; DWN.hide_render = gc; aym.hide_render = not gc; m_gece.node_tree.nodes['T'].outputs[0].default_value = f*.012+12.; pl.shadow_soft_size = .35; m_bf2.node_tree.nodes['F'].outputs[0].default_value = 0.; sm_.scale = (1,)*3; bhE.inputs[1].default_value = .30 if gc else .62 if sh < 6 else .95; kasla(0.)
    if iz: show([PINE[k] for k in IZP], False); EZK.hide_render = False
    def gun(lr, e=1., kfe=300, sd=(7, -5, 6.2)): env(2.0*e, (1, .78, .58), sd, .05, '#b9b4ea', .36, kfe*e, (.92, .86, 1), 300, (1, .72, .55), lr)
    def gece(lr, fire=0., fp=(0, 0, .85), kfe=150, amb=.20, p2=0., p2p=(0, 0, 0)): env(.85, (.62, .76, 1), (-6, 7, 8), .06, '#3f62b8', amb, kfe, (.62, .74, 1), 330, (.45, .95, .95), lr, p=fire, pc=(1, .55, .22), pp=fp, p2=p2, p2c=(1, .62, .30), p2p=p2p)
    if sh == 1:       # kovalamaca: kameraya dogru
        yb = 9.6-.112*(f-1); xb = X0+.10; ph = f*TAU/22; zb = float(gh(xb, yb)); bob = abs(sn(ph)); ro = .075*sn(ph); show([PINE[k] for k, (x, y, _) in enumerate(PP) if abs(x-xb) < 2.6 and y > -9], False)
        gece((X0, yb-7, 0), 35, (X0+.2, yb-3.2, 1.5), kfe=230, p2=110, p2p=(X0+1.2, yb-3.4, 4.6)); A = Vector((xb, yb, zb-.05+.20*bob)); R_ = Matrix.Rotation(ro, 4, 'Y') @ Matrix.Rotation(.10, 4, 'X'); W_ = Matrix.Translation(A) @ R_; z2 = .10*abs(sn(ph-.7))
        ayipoz(A, roll=ro, pitch=.10, goz=1.1, mut=-.7, kas=.2, ag=.55+.25*sn(ph*2)); kazak(W_ @ Vector((0, 0, KZ+z2)), R_.to_euler()); pencere(f, Matrix.Translation((0, 0, z2)) @ W_, 0, lid=0, beak=lambda i: .8*(sn(f*.9+i*2) > 0), flap=.3, sq=.08*sn(ph*2))
        tp = W_ @ Vector((-.12, -.10, 3.72)); adam(f, tp+Vector((0, 0, .16*bob)), s=.46, yaw=.05, burun=False, sq=.10*sn(ph*2), lean=(.10*sn(ph), .10), hr=(.10, .08*sn(ph), 0), mc=-1.3, mo=.9*(sn(f*.55) > -.3), bh=.2, brow=-1.2, L=(-.95, -.35, 1.5+.5*sn(ph*2)), R=(.55, -1.05, 1.55+.10*sn(f*.9)))
        kuspose(W_ @ Vector((.42, -.34, 3.68))+Vector((0, 0, .22*abs(sn(ph-.4)))), sc=.52, scarf=True, flap=abs(sn(f*1.3)), beak=.9*(sn(f*.8) > 0), tilt=.15)
        if f > 5: [bhp((f-6-t) % 11+t, t, (xb+s_*.6, yb-.2, zb-.1), 7, 11, .35, .45, .55) for t, s_ in ((0, 1 if (f-6)//11 % 2 else -1),)]
        yr = yb-4.6; ph2 = ((f-1)/10) % 1; xr = X0-.05+.42*sn(f*.11); zr = float(gh(xr, yr)); z = .62*4*ph2*(1-ph2); bak = k_((22, 0), (26, 1), (33, 1), (37, 0)); tavsan((xr, yr, zr+z), yaw=.35*cs(f*.11), basyaw=1.0*bak, kork=.85*max(.3, ph2), lid=.0, sq=.12*sn(pi*ph2)-.18*max(0, 1-min(ph2, 1-ph2)*7), pitch=.28*(ph2-.5)*2, bacak=.9*sn(TAU*ph2))
        havuc(tav.matrix_basis @ tvh.matrix_basis @ Matrix.Translation((-.20, -.225, -.10)) @ Matrix.Rotation(pi/2-.08, 4, 'Z'), .95)
        kar(f, (X0, yb-7, 2.6), .012, .034, box=(9, 9, 8), frac=.7); sk = .03*bob; cy = yb-9.6; camera((X0-.05+sk*sn(f*2.7), cy, float(gh(X0, cy))+1.02+sk), (X0+.05, yb, zb*.5+1.95), 40, 4.6, 5., .02*sn(ph))
    elif sh == 2:     # deliğe dalar; ayi sigmaz, kucukler sigar
        gece((0, 0, 0), 46, (.5, -2.2, 1.6), kfe=190, p2=95, p2p=(1.4, .3, 4.6)); show(TUM, True); tum.location = (0, .3, -.03); show([PINE[k] for k, (x, y, _) in enumerate(PP) if abs(x) < 3.2 and 0 < y < 9.5], False)
        u = f-61
        if f < 78:
            if f < 71: ph = (u % 5)/5; w = u/10; p = Vector((1.75-1.45*w, -2.15+.45*w, .02+.42*4*ph*(1-ph))); pt = .25*(ph-.5)*2; s_ = 1.
            else: w = (f-71)/7; p = Vector((.30*(1-w), -1.70+2.3*w, .03+.75*w*(1-w)*2.2+.12*w)); pt = .7*(1-w); s_ = 1-.25*w; ph = w
            tavsan(p, yaw=-1.15*(f < 71)-(.4+2.6*min(1, (f-70)/3))*(f >= 71), kork=.9, pitch=pt, bacak=.8*sn(ph*TAU), sc=s_); havuc(tav.matrix_basis @ tvh.matrix_basis @ Matrix.Translation((-.20, -.225, -.10)) @ Matrix.Rotation(pi/2-.08, 4, 'Z'), .95*s_)
        ge = sst(66, 81, f); dn = k_((82, 0), (90, 1)); B = Vector((.55+3.2*(1-ge), 3.0+5.0*(1-ge), 0)); B.z = float(gh(B.x, B.y))-.05+.18*abs(sn(f*.5))*(ge < 1); ro = .06*sn(f*.5)*(1-ge); W_ = Matrix.Translation(B) @ Matrix.Rotation(-.10, 4, 'Z') @ Matrix.Rotation(ro, 4, 'Y') @ Matrix.Rotation(.10*dn, 4, 'X')
        ayipoz(B, yaw=-.10, roll=ro, pitch=.10*dn, goz=1.15, mut=-.6, kas=1.5, ag=.6*bl(84, 4), sc=(1, 1, 1-.08*fl(81, 3))); kazak(W_ @ Vector((0, 0, KZ)), W_.to_euler()); pencere(f, W_, -.1, lid=lambda i: bl(92+i*3, 2), beak=lambda i: .7*(sn(f*.8+i) > 0))
        tp = W_ @ Vector((-.12, -.10, 3.72)); a = min(1, max(0, (f-82)/8)); P1 = Vector((-.98, -1.55, .02)); P2 = Vector((.0, .60, .16)); g_ = min(1, max(0, (f-99)/7)); p = tp.lerp(P1, a)+Vector((0, 0, 1.0*4*a*(1-a)*.5)) if g_ == 0 else Vector((P1.x+(P2.x-P1.x)*min(1, g_*1.7)**.8, P1.y+(P2.y-P1.y)*g_**2.4, P1.z+(P2.z-P1.z)*g_+.22*4*g_*(1-g_))); bk = k_((91, 0), (93, 1), (96, 1), (98, 0))
        if f < 106: adam(f, p, s=.44*(1-.42*g_), yaw=.15+.45*(a == 1), burun=False, sq=(.14*sn(pi*a) if a < 1 else -.16*fl(90, 3))+.12*sn(pi*g_)-.10*bl(98, 2), hr=(.06, .0, .30-.75*bk), gx=.2, gz=-.2, lid=bl(97, 2), mc=k_((61, -1.2), (90, -1.0), (96, .3)), brow=k_((61, -1.), (92, 1.)), bh=.6, mo=.8*(82 < f < 92), L=(-.95, -.35, 1.0+.9*sn(pi*a)*(a < 1)+.9*sn(pi*g_)), R=(.95, -.35, 1.3+.7*sn(pi*a)*(a < 1)+.7*sn(pi*g_)))
        t2 = W_ @ Vector((.42, -.34, 3.68)); a2 = min(1, max(0, (f-84)/9)); K1 = Vector((-.30, -1.95, .02)); g2 = min(1, max(0, (f-101)/7)); p = t2.lerp(K1, a2)+Vector((0, 0, .8*4*a2*(1-a2)*.5)) if g2 == 0 else K1.lerp(Vector((0, .5, .35)), g2)+Vector((0, 0, .5*4*g2*(1-g2)*.6))
        if f < 108: kuspose(p, yaw=(-.7*bk if a2 == 1 else 0)+2.6*k_((99, 0), (102, 1)), sc=.56*(1-.35*g2), scarf=True, flap=abs(sn(f*1.4))*(0 < a2 < 1 or g2 > 0), beak=.8*(82 < f < 96), sq=-.15*fl(93, 3), lid=bl(98, 2))
        if f >= 74: bhp(f, 73, (0, -1.35, .1), 9, 14, .55, .45, .42)
        kar(f, (0, -1, 2.6), .012, .032, box=(9, 8, 7), frac=.65); sk = .06*fl(81, 4); w = k_((61, 0), (86, .3), (100, 1)); camera((-.55+sk*sn(f*2.8), -9.4+2.2*w, 1.75-.25*w+sk*cs(f*3.1)), (.05-.15*w, .4, 1.95-.75*w), 40-1.*w, 8.0-2.0*w, 5.)
    elif sh in (3, 4, 5): # yuva
        show(PINE, False); show(MGR, True); DWN.hide_render = True; isk = k_((157, 0), (173, 1)) if sh == 3 else 1.; fi = 1+.03*sn(f*.9)+.02*sn(f*1.7); env(0, (1, 1, 1), (0, 0, 1), .05, '#8f9ad8' if sh == 3 and isk < .02 else '#c79c98' if sh == 3 and isk < .6 else '#ff9d5c', (.085-.025*isk if sh == 3 else .05)+.12*isk, 0, (1, 1, 1), 0, (1, 1, 1), (0, 0, 0), p=(150 if sh == 3 else 195)*isk*fi, pc=(1, .66, .34), pp=(.95, -1.35, 1.35) if sh == 3 else (.15, -2.1, 1.75), p2=(105-65*isk), p2c=(.50, .66, 1), p2p=(-1.1, .7, 1.9)); pl.shadow_soft_size = .4; kasla(k_((150, .5), (165, 1)) if sh == 3 else 1.); tit = .010*sn(f*2.7)
        if sh == 3:   # karanlikta gozler... lamba yaninca: yavrular
            gir = k_((109, 0), (126, 1)); pa = Vector((-1.10+.62*gir, 1.0-1.35*gir, .03+.05*abs(sn(f*.5))*(gir < 1))); sok = k_((137, 0), (141, 1), (164, 1), (170, 0)); yum = k_((164, 0), (172, 1))
            adam(f, pa, s=.52, yaw=.08*(1-yum), burun=False, sq=.10*fl(139, 3)+.015*sn(f*2.6)*sok, hr=(.0, -.05, k_((112, -.4), (120, .45), (128, -.35), (137, .30))), gx=k_((112, -.6), (120, .6), (128, -.5), (137, .7)), gz=.1-.4*yum, lid=max(bl(122, 2), bl(160, 2), bl(166, 2)), mc=k_((109, -.2), (137, -1.1), (166, -1.1), (174, .2)), mo=.95*sok, brow=1.7*sok+.6, bh=.5+.8*sok, L=(-.95+.45*sok, -.45, .85+.95*sok), R=(.95, -.45, .95+.75*sok))
            kuspose((-.80+.62*gir-.10*sok, .6-1.75*gir, .04), yaw=k_((112, .3), (122, -.4), (138, .6)), sc=.60, scarf=True, lid=max(bl(130, 2), bl(167, 2)), beak=.8*sok, flap=.35*sok*abs(sn(f*1.4)), sq=.10*fl(139, 3)); GZ = [124, 128, 131, 133, 136, 138, 140, 142]
            yp = [(-.02, .35, .04), (.22, -.28, .04), (.88, -.22, .04), (1.02, .55, .04), (.12, 1.05, .04), (.88, 1.20, .04)]; GZ_ = lambda i: float(f < GZ[i]+2); tavsan((.48, .55, .04), yaw=-.35, lid=max(.25, GZ_(0)), kork=.25*isk, basyaw=-.1, pati=(.075, -.27, .30), kulak=(-.05, .30)); havuc(tav.matrix_basis @ Matrix.Translation((-.20, -.34, .33)) @ Matrix.Rotation(pi/2, 4, 'Z'), .95)
            for i, (x, y, z) in enumerate(yp): yavru(i, (x+tit*cs(i*2), y, z), yaw=-.45+.2*sn(i*2), basyaw=.12*sn(i*3), kork=.5*isk, sq=.02*sn(f*.3+i), lid=max(bl(172+i, 2), GZ_(i+1)), sc=.52+.04*sn(i*4))
            for q in GOZ[7]+GOZ[8]: q.hide_render = True
            for i, g_ in enumerate(GOZ[:7]):
                ac = back((f-GZ[i])/4)*(f > GZ[i])*(1-max(bl(149+i*.7, 2), bl(GZ[i]+9, 1.6))); show(g_, ac > .05 and isk < .55)
                for q in g_: q.scale = (1-.4*isk, .35, max(.06, ac)*(1-.4*isk))
            show(FNR, isk > .02); fnr.location = (.86, -1.15, .05); fnr.scale = (1.3*min(1, .3+isk),)*3; u = k_((109, 0), (178, 1)); camera((.0+.06*u, -5.8+.5*u, 1.25), (.02+.04*u, 0, .86-.04*u), 39, 5.0-.4*u, 3.5)
        elif sh == 4: # suclu anne: "yavrularim ac"
            uz = k_((214, 0), (226, 1)); yk = k_((180, .1), (185, -.55), (193, -.55), (198, .50), (205, .50), (211, -.05)); eg = k_((180, .15), (205, .22), (212, -.02), (228, .10)); tavsan((.35, .35, .04), lid=max(.12, bl(209, 2), bl(230, 2.5)), basyaw=yk, baseg=eg, kork=.55+.25*uz, kulak=(-.12, .12), sq=-.03+.02*sn(f*.25), pati=(.075, -.27-.16*uz, .30+.04*uz), sc=1.05)
            havuc(tav.matrix_basis @ Matrix.Translation((-.20, -.34-.16*uz, .33+.04*uz)) @ Matrix.Rotation(pi/2, 4, 'Z'), .95)
            for i, (x, y, yw) in enumerate(((-.22, .02, .5), (.02, -.35, .75), (.72, -.33, -.7), (.95, .05, -.5), (-.12, .85, .3), (.86, .90, -.3))): bakis = .35*(1 if x < .35 else -1); yavru(i, (x+tit*cs(i*2), y, .04+.05*max(0, sn(f*.35+i*1.7))*(i in (1, 2))), yaw=yw+.10*sn(f*.09+i), basyaw=bakis*(1-uz), baseg=-.30*(1-.4*uz), kork=.45, lid=max(bl(190+i*7, 2.5), bl(222+i*3, 2.5)), sq=.03*sn(f*.35+i), pati=(.06, -.25, .26) if i in (0, 1, 2) else None, sc=.52+.03*sn(i*4))
            show(FNR, False); show([q for g_ in GOZ for q in g_], False); u = k_((179, 0), (240, 1)); camera((.30, -4.05+.55*u, .92), (.35, .2, .60), 34, 3.7-.55*u, 2.8)
        else:         # kalbi erir: havuc sizin olsun
            show([q for g_ in GOZ for q in g_], False); el_ = k_((250, 0), (255, 1), (260, 1), (264, 0)); gul = k_((262, 0), (269, 1)); it = k_((266, 0), (274, 1)); sap = back((f-285)/7) if f > 285 else 0.; yuk = k_((286, 0), (290, 1))
            adam(f, (-.42, .15, .03), s=.56, yaw=.22, burun=False, sq=.03*sn(f*.2)+.10*fl(274, 4)*cs(f*.9)-.06*fl(286, 3), hr=(.06*(1-gul), .06*sn(f*.1)*gul, .22), gx=k_((243, .7), (249, .7), (252, 0), (260, 0), (263, .6)), gz=k_((243, -.7), (249, -.7), (252, .3), (260, .3), (263, -.7), (285, -.6), (290, 1.2)), lid=max(bl(247, 2), bl(262, 2.5), bl(296, 2), .0), hap=True, mc=k_((241, -1.0), (260, -1.0), (268, 1.4)), brow=k_((241, 1.7), (260, 1.7), (268, .2)), bh=.6+.5*yuk, mo=0, L=(-.95+.42*el_, -.35-.45*el_, .85+1.0*el_), R=(.92+.10*it, -.62, .98+.12*it-.35*k_((276, 0), (282, 1))))
            tavsan((.52, .10, .04), yaw=-.55, lid=max(.05, bl(256, 2), 1.*k_((276, 0), (280, 1), (290, 1), (294, 0))), basyaw=-.10, baseg=-.18, kork=.75-.55*gul, kulak=(-.10*(1-gul), .12), pati=(.075, -.43+.16*it, .34), sc=.95, sq=.02*sn(f*.25)+.08*fl(274, 4)*cs(f)); 
            if f < 276: havuc(tav.matrix_basis @ Matrix.Translation((-.20, -.50+.16*it, .37)) @ Matrix.Rotation(pi/2, 4, 'Z'), .95)
            for i, (x, y, yw) in enumerate(((-.62, -.98, .5), (-.10, -1.15, .15), (.42, -1.05, -.35), (.98, -.42, -.6), (.95, .75, -.5))):
                ye = f >= 276+i; z, sq = hop(f+i*2, 268, 8, .10) if 268 <= f < 284 else (0, 0); yavru(i, (x+tit*(not ye), y, .04+z), yaw=yw+(.0 if ye else pi*.0), basyaw=0, baseg=-.05, kork=.5*(1-gul), lid=(.9 if (f+i*3) % 14 < 9 else .1) if ye and f > 286 else bl(252+i*3, 2), sq=sq+(.035*sn(f*2.0+i) if ye else 0), pati=(.055, -.30, .30), sc=.50)
                if ye: h_, V = HP[i]; show(V, True); koy(h_, YV[i][0].matrix_basis @ Matrix.Translation((0, -.38, .42)) @ Matrix.Rotation(pi*.5+.4, 4, 'Z') @ Matrix.Translation((0, .10, 0)), (.50*back((f-275-i)/5),)*3)
            if sap > 0:
                M = basM(); up = M.to_quaternion() @ Vector((.12, 0, 1)); T_ = M @ Vector((.02, .02, .30)); sht.location = sht.location+up*(.30*sap)+Vector((.02, 0, 0)); sht.rotation_quaternion = sht.rotation_quaternion @ Matrix.Rotation(.18*sap, 3, 'Y').to_quaternion(); yavru(6, T_-up*(.16*(1-sap)+.07), yaw=.15, sc=.46, kork=1.25, lid=bl(299, 2), basyaw=.25*sn(f*.25))
            hearts(f, 272, (.0, -.75, 1.05), 6, 5, .55, .9, .7); u = k_((241, 0), (304, 1)); camera((.12, -5.0+.25*u, 1.12), (.08, 0, .78+.05*u), 36, 4.7-.2*u, 3.2)
    else:             # disarisi: devin ayak izinin ici (henuz bilmiyoruz)
        gun((X0, 0, Z3)); P0 = Vector((X0-.05, -.6, Z3)); yb = Z3+.02; BA = Vector((X0+1.35, 4.2, Z3-.05))
        if sh in (6, 7, 8): show(TUM, sh == 6); tum.location = (X0-2.15, 3.2, Z3-.03)
        def ayi_(j=0., ro=0., **k): W_ = Matrix.Translation(BA+Vector((0, 0, j))) @ Matrix.Rotation(-.22, 4, 'Z') @ Matrix.Rotation(ro, 4, 'Y'); ayipoz(BA+Vector((0, 0, j)), yaw=-.22, roll=ro, **k); kazak(W_ @ Vector((0, 0, KZ)), W_.to_euler(), .9); return W_
        if sh == 6:   # borc odenir: kartopu kartopu buyur
            H = [(319, -1, .30), (331, 1, .36), (344, -1, .42), (354, 1, .46)]; s_ = .46+sum(d*back((f-h)/7) for (h, _, _), d in zip(H, (.12, .14, .15, .15)) if f >= h); vur = sum(fl(h, 4)*cs((f-h)*.9) for h, _, _ in H); W_ = ayi_(.10*abs(sn(f*.3)), .05*sn(f*.3), goz=0., mut=1.3, kas=1.4); pencere(f, W_, -.22, lid=0, beak=lambda i: .8*(sn(f*.9+i) > 0), sq=.05*sn(f*.6))
            adam(f, P0, s=s_, yaw=.05, burun=False, sq=.12*vur, hr=(-.05, .05*sn(f*.2), .35*sum((bl(h-5, 7)*d) for h, d, _ in H)), gx=.6*sum(bl(h-5, 7)*d for h, d, _ in H), gz=-.4, lid=max(sum(bl(h, 2.5) for h, _, _ in H), 0), hap=True, mc=k_((305, .4), (320, 1.), (356, 1.4)), mo=.8*max(bl(h+3, 4) for h, _, _ in H), brow=.3, bh=.9, L=(-.95, -.35, 1.1+.25*sn(f*.4)), R=(.95, -.35, 1.6-.25*sn(f*.4)))
            for i, (h, d, r) in enumerate(H):
                u = min(1, (f-(h-20))/20); x = P0.x+d*(2.6*(1-u)+.42*s_); y = P0.y-.45-.12*i; go = 0 < u < 1; yo = f-h; z, sq = hop(f+i, 0, 6, .10)
                if go: TOP[i].hide_render = False; rr = r*(.75+.25*u); TOP[i].location = (x, y, yb+rr*.95); TOP[i].scale = (rr,)*3; TOP[i].rotation_euler = (0, -d*(2.6*u)/r, 0)
                if u > 0: q = Vector((x+d*(r+.20), y, yb+z)) if yo < 0 else Vector((P0.x+d*(.42*s_+.62+.22*(i//2)), y-.25*(i//2), yb+(hop(f+i*2, 0, 9, .20)[0]))); (yavru(i, q, yaw=-d*1.35 if yo < 0 else -d*.35, sc=.54, kork=.4*(yo < 0), sq=sq, pati=(.06, -.30, .30) if yo < 0 else None, pitch=.12*(yo < 0)) if i < 3 else tavsan(q, yaw=-d*1.35 if yo < 0 else -d*.35, sc=.95, sq=sq, kork=.4*(yo < 0), pati=(.07, -.30, .34) if yo < 0 else None, lid=.9 if yo > 4 else 0)); kasla(1.)
            hh = [h for h, _, _ in H if f >= h]; h, d, r = next((q for q in H if hh and q[0] == hh[-1]), H[0])
            if hh: bhp(f, h, (P0.x+d*.35, P0.y-.35, yb+.35), 12, 14, .55, .7, .8)
            a = f*.12; kuspose((P0.x+1.0*cs(a), P0.y+.5+.8*sn(a), yb+1.25+1.35*s_+.12*sn(f*.3)), yaw=a+pi, sc=.60, roll=.25, scarf=True, flap=abs(sn(f*1.5)), beak=.6*(sn(f*.7) > 0)); kar(f, (X0, -1, 1.5), .012, .034, box=(9, 8, 7), frac=.6); u = sst(312, 360, f); camera((X0-.35+.2*u, -6.4-1.3*u, Z3+1.05+.45*u), (X0+.05, 0, Z3+.95+.45*u), 38, 5.6+1.2*u, 4.)
        elif sh == 7: # burun denemeleri: kozalak, fener, sus, yavru
            H = [370, 384, 398, 412]; i = sum(f >= h for h in H)-1; t = f-H[i] if i >= 0 else -1; on = i >= 0 and t < 13; ag_ = (.22*back((t-1)/5) if i == 0 else 0)*on; W_ = ayi_(0, .03*sn(f*.1), goz=1., mut=.5, kas=1.2); pencere(f, W_, -.22, lid=.1); bos = k_((423, 0), (428, 1)); BR3 = [(1.4, .6, 1.4), (.2, -.6, 1.), (0., 1., .2), (-.3, 1.3, 1.6)][max(0, i)]
            adam(f, P0, s=1., yaw=.02, burun=False, sq=.05*(fl(H[max(i, 0)], 3) if i >= 0 else 0)*cs(t*1.1), hr=(ag_+.30*bos, .14*(i == 1)*sn(f*.9)*(t < 8)*0+.10*(i == 3), (.10 if i % 2 else -.10)*on), gx=0. if on else .3*sn(f*.2), gz=(-.5 if on else .1)-.8*bos, lid=max(bl(366, 2), bl(424, 3), .55*(i == 1)*(t > 2 and t < 12), *(bl(h, 1.6) for h in H)), hap=True, mc=k_((365, .2), (370, .2), (374, -.6), (392, -.4), (402, .8), (409, .8), (414, .6), (424, -1.1)), brow=BR3[0]*(1-bos)+1.8*bos, bh=.6+.3*(i == 3), mo=.7*(i == 3)*(3 < t < 9), L=(-.95, -.35, .95), R=(1.02, -.25, 1.9-.5*bos))
            if on:
                q = back((t+1)/4); dus = max(0, t-9); dz = -.022*dus*dus*1.8; D_ = Matrix.Translation((0, -.02*dus, dz))
                if i == 0: show(KZL, True); koy(kzl, D_ @ yer(.10, 1.) @ Matrix.Rotation(.10, 4, 'X'), 1.9*q)
                if i == 1: show(FNR, True); koy(fnr, D_ @ yer(.05, 1.) @ Matrix.Rotation(.10*sn(f*.9), 4, 'Y') @ Matrix.Translation((0, -.12, -.40)), 1.35*q); pl.energy = 40*(t < 12); plo.location = yer(.35, 1.).to_translation(); pl.color = (1, .7, .35)
                if i == 2: show(SUS, True); koy(sus, D_ @ yer(.06, 1.) @ Matrix.Rotation(.2*sn(f*.8)*fl(H[2], 5), 4, 'Y'), 1.6*q)
                if i == 3: M = D_ @ yer(.02, 1.); p = M.to_translation(); yavru(6, p+Vector((0, -.12, -.24)), yaw=.0, sc=.58*q, kork=.2+.4*(t > 8), kulak=.12*sn(f*.6), lid=bl(418, 2), sq=.05*sn(t), pati=(.16, -.10, .30))
            for j, d in ((0, -1), (1, 1)): z, sq = hop(f+j*3, 0, 11, .16); yavru(j, (P0.x+d*1.05, P0.y-.75, yb+z*(1-bos)), yaw=-d*.75, sc=.60, baseg=-.35, sq=sq*(1-bos), kork=.7*bos)
            kar(f, (X0, -1, 1.2), .012, .034, box=(7, 6, 5), frac=.6); u = k_((365, 0), (432, 1)); camera((X0-.20+.14*u, -5.65+.35*u, Z3+1.58), (X0-.14, 0, Z3+1.60), 34, 4.45-.35*u, 3.2)
        elif sh == 8: # aranan burun
            L = 444; g_ = min(1, max(0, (f-433)/(L-433))); kon = f >= L; mut_ = k_((452, 0), (458, 1)); sar = k_((464, 0), (469, 1)); W_ = ayi_(.12*abs(sn(f*.35))*(f > 452), 0, goz=0. if f > 452 else 1., mut=1.4, kas=1.4); pencere(f, W_, -.22, lid=.1, beak=lambda i: .8*(sn(f*.9+i) > 0)*(f > 452))
            adam(f, P0, s=1., yaw=.02+.03*sn(f*.12)*sar, burun=False, sq=.09*fl(L, 4)*cs((f-L)*.9)+.02*sn(f*.25)*sar, hr=(k_((433, .28), (442, .0)), .10*sn(f*.13)*sar, .0), gx=k_((433, .4), (442, .5), (446, 0)), gz=k_((433, -.6), (442, .4), (446, -.3)), lid=max(bl(436, 2), bl(L, 1.8), bl(450, 1.8), bl(453, 1.8), sar), hap=True, mc=-1.1+2.6*mut_, brow=1.7*(1-mut_), bh=.5+.7*(kon and not sar), mo=.5*bl(448, 4), L=(-.95+.30*sar, -.35-.45*sar, .95+.55*sar), R=(1.02-.25*sar, -.30-.55*sar, 1.55+.10*sar))
            Q = yer(.0, 1.); q1 = Q.to_translation()+Vector((0, -.055, -.155)); q0 = Vector((P0.x+1.9, P0.y-1.2, Z3+2.6)); p = q0.lerp(q1, g_)+Vector((0, 0, .35*sn(pi*g_))); kuspose(p, yaw=-1.2*(1-g_), roll=.10*sn(f*.13)*sar, sc=.56, scarf=True, flap=abs(sn(f*1.5))*(not kon)+.55*kon*(1-.0)*fl(L, 5)+.22*sar, lid=max(bl(450, 1.8), sar), hap=True, beak=.6*(448 < f < 453), sq=-.16*fl(L, 3), tilt=-.12*kon)
            for j, d in ((0, -1), (1, 1)): z, sq = hop(f+j*3, 0, 9, .24); on = f > 452; yavru(j, (P0.x+d*1.05, P0.y-.75, yb+z*on), yaw=-d*.75, sc=.60, baseg=-.35, sq=sq*on, kork=.7*(not on), lid=.9*(on and z > .1))
            hearts(f, 458, (P0.x, P0.y-.95, Z3+2.0), 6, 4, .75, 1.0, .8); kar(f, (X0, -1, 1.2), .012, .034, box=(7, 6, 5), frac=.6); u = k_((433, 0), (490, 1)); camera((X0+.02-.10*u, -5.35+.45*u, Z3+1.64), (X0-.13, 0, Z3+1.70), 33, 4.15-.4*u, 3.0)
        else:         # hep birlikte... kamera yukselir... ve
            c_ = sst(540, 612, f); G1, G2 = 616, 640; kor = k_((617, 0), (622, 1)); oy = 1-kor; ph = f*TAU/24; bat = fl(G1, 5)+fl(G2, 5); W_ = ayi_(.14*abs(sn(ph))*oy, .07*sn(ph)*oy, goz=0. if f < 560 else 1.15, mut=1.4*oy-.8*kor, kas=1.5, ag=.7*kor, pitch=-.22*kor); pencere(f, W_, -.22, lid=0, beak=lambda i: .8*(sn(f*.9+i) > 0)); show(TUM, True); tum.location = (X0-2.15, 3.2, Z3-.03)
            adam(f, P0, s=1., yaw=.12*sn(ph)*oy, burun=False, sq=.07*sn(ph*2)*oy+.05*bat, lean=(.10*sn(ph)*oy, .15*kor), hr=(-.75*kor, .10*sn(ph)*oy, 0), gz=.8*kor, lid=oy*(f < 560), hap=True, mc=1.4-2.6*kor, mo=kor, brow=1.6*kor, bh=.8, L=(-.95, -.35, 1.35+.55*sn(ph)), R=(1.0, -.35, 1.7-.45*sn(ph))); Q = yer(.0, 1.); kuspose(Q.to_translation()+Vector((0, -.055, -.155)), yaw=.12*sn(ph)*oy, roll=.10*sn(ph)*oy, sc=.56, scarf=True, flap=.35*abs(sn(ph*2)), lid=oy*(f < 560), hap=True, tilt=-.12-.5*kor, beak=.8*(sn(f*.6) > 0))
            for i in range(8):
                a = i*TAU/8+f*.045*1.+0; a = i*TAU/8+min(f, 618)*.030; x, y = P0.x+1.95*cs(a), P0.y+.35+1.55*sn(a); z, sq = hop(f+i*3, 0, 12, .30); yavru(i, (x, y, yb+z*oy), yaw=a+pi, sc=.56, basyaw=0, baseg=-.6*kor, sq=sq*oy, lid=.9*(z > .2)*oy, kork=.8*kor)
            z, sq = hop(f, 0, 12, .25); tavsan((P0.x+1.15, P0.y-.55, yb+z*oy), yaw=-.25, sc=1., sq=sq*oy, lid=.9*(f < 560)*oy, baseg=-.6*kor, kork=.8*kor); kasla(1.)
            env(2.0+.9*c_, (1, .78, .58), (7, -5, 6.2), .035, '#a9aef0', .36-.20*c_, 300*(1-c_), (.92, .86, 1), 300*(1-c_), (1, .72, .55), (X0, 0, Z3)); sd = Vector((7, -5, 6.2)).normalized(); w = 1-min(1, max(0, (f-606)/40))**1.25; show(DEV, f > 606); DEVB.location = Vector((X0, 0, Z3))+sd*42+Vector((15*float(w), 4*float(w), 0)); DEVB.scale = (1.0,)*3
            T_ = Vector((X0+.25, .6, Z3+1.45)).lerp(Vector((X0+.6, 2.6, -1.0)), c_); C_ = Vector((X0-.25, -9.6, Z3+2.1)).lerp(Vector((X0+.6, -15.5, 33.5)), c_); C_ += Vector((0, 0, 0)); sk = (.05+.40*c_)*bat; C_ += Vector((sk*sn(f*2.7), 0, sk*cs(f*3.1))); kar(f, C_.lerp(T_, .35 if c_ > .3 else .7), .012, .034, box=(9, 9, 7), frac=.55); camera(C_, T_, 40+2*c_, (C_-T_).length, 5.+6*c_)
if __name__ == '__main__': cam.clip_end = 500; calistir(pose)
