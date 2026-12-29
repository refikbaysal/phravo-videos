"""SAAT: uykucu yastik calar saati yutar, ama zil karninda calmaya devam eder"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
fon('#ffc414', '#ffc414')
# ---- yastik
def yastik(name, a, b, T, mat, n=56):
    q = np.sin(np.linspace(-1, 1, n)*pi/2); S, U = np.meshgrid(q, q, indexing='ij'); X = a*S*(1-.09*(1-U**2)); Z = b+b*U*(1-.07*(1-S**2)); Y = T*np.sqrt(np.clip((1-S**2)*(1-U**2), 0, None))**.86
    v = np.r_[np.stack([X, -Y, Z], -1).reshape(-1, 3), np.stack([X, Y, Z], -1).reshape(-1, 3)]; k = n*n
    kn = lambda i, j: i in (0, n-1) or j in (0, n-1); id2 = lambda i, j: i*n+j+(0 if kn(i, j) else k)
    F = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(n-1) for j in range(n-1)]+[(id2(i, j), id2(i, j+1), id2(i+1, j+1), id2(i+1, j)) for i in range(n-1) for j in range(n-1)]
    return mesh(name, v, F, mat)
a_, b_ = .62, .66
G = yastik('ystk', a_, b_, .44, dokulu('ym', '#a874f2', '#b688f7', .8, 5., .15, .01, .35, 0, .05))
A = Karakter('ya', G, yuz=(0, .93), aral=.205, gr=.155, agz=.36, agw=.15, iris='mavi', kapak='#9a63e6', kasr='#43207a')
q = np.linspace(-1, 1, 14, False); kn = [(s, -1) for s in q]+[(1, s) for s in q]+[(-s, 1) for s in q]+[(-1, -s) for s in q]
A.tak(tube('dikis', [(a_*s*(1-.09*(1-u*u)), 0, b_+b_*u*(1-.07*(1-s*s))) for s, u in kn], .022, pbr('dkm', '#6d35c4', .6), None, True), False)
for i, (s, u) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)]): A.tak(sphere('puskul', .055, pbr('psk', '#6d35c4', .7), None, (s*(a_+.01), 0, max(.05, b_+u*b_)), 20), False)
V0 = A.V0.copy(); ON = V0[:, 1] <= 0
KM = pbr('konm', '#6a2fc0', .7); KN = [tube('kon%d' % i, [(0, 0, 0)]*n, .011, KM, A.ic, i == 0) for i, n in enumerate((30, 11, 11, 7))]; _t = np.linspace(0, TAU, 30, False); _u = np.linspace(-.25, pi+.25, 11)
KP = [np.c_[.135*np.sin(_t), .135*np.cos(_t)]]+[np.c_[k*.092+.058*np.cos(_u-k*.65), .142+.052*np.sin(_u-k*.65)] for k in (-1, 1)]+[np.r_[np.linspace((-.055, .05), (0, 0), 4), np.linspace((0, 0), (.035, .085), 4)[1:]]]
kab = lambda x, z: .15*np.exp(-((x*x+z*z)/.150**2)**2)+.08*np.exp(-((np.abs(x)-.095)**2+(z-.155)**2)/.055**2)
def karin(g, zc, tit):          # karindaki saat cikintisi + konturu
    P = V0.copy(); show(KN, g > .3)
    if g > 0: P[:, 1] -= g*kab(V0[:, 0]-tit, V0[:, 2]-zc)*ON
    if g > .3:
        for o, q in zip(KN, KP): settube(o, [(x+tit, A.yuzey(x+tit, z+zc)-g*float(kab(x, z))-.004, z+zc) for x, z in q], .011)
    A.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); A.o.data.update()
# ---- calar saat (taban z=0)
S = empty('saat'); kr = plastik('kr', '#f0202c'); al = pbr('al', '#ff9d1c', .25, Metallic=.5, Emission_Color='#ff8a10', Emission_Strength=.12)
gv = donel('sg', [(.02, -.10), (.16, -.10), (.215, -.06), (.22, 0), (.215, .06), (.195, .095), (.172, .095), (.165, .06)], kr, S); gv.rotation_euler = (pi/2, 0, 0); gv.location = (0, 0, .26)
sphere('kad', .172, pbr('kd', '#fffbea', .5, Emission_Color='#fffbea', Emission_Strength=.15), S, (0, -.062, .26), 32, (1, .14, 1))
rk = [k*pi/6 for k in range(12)]; serp('cent', [(.135*sn(t), -.083, .26+.135*cs(t)) for t in rk], [.014 if k % 3 == 0 else .008 for k in range(12)], m_kas).parent = S
tube('ak1', [(0, -.095, .26), (-.03, -.095, .30), (-.06, -.095, .335)], .012, m_kas, S); tube('ak2', [(0, -.095, .26), (.03, -.095, .29), (.055, -.095, .312)], .014, m_kas, S)
for k in (-1, 1):
    c = sphere('can', .098, al, S, (k*.115, 0, .485), 28, (1, 1, .82)); c.rotation_euler = (0, k*.45, 0); sphere('ayk', .045, kr, S, (k*.12, -.01, .045), 18)
TOK = sphere('tok', .036, m_kas, S, (0, 0, .55), 18)
# ---- ses cizgileri
YM = pbr('yym', '#ff4a1c', .6, Emission_Color='#ff4a1c', Emission_Strength=.25); Y = {}
for k in (-1, 1):
    Y[k] = empty('yy'); Y[k, 0], Y[k, 1] = [tube('ya%d' % i, [(k*r*cs(t), 0, r*sn(t)) for t in np.linspace(-.62, .62, 11)], .018, YM, Y[k]) for i, r in enumerate((.12, .20))]
def tekgoz(k, u, mutlu=False):
    r = A.gr; A.lid[k].rotation_euler = (-1.25+u*2.12, k*.10*(1-u), 0); A.lidb[k].rotation_euler = (pi+1.25-.75*u*.95, 0, 0); show([A.lid[k], A.lidb[k]], u > .02); show([A.cg[k]], u > .9); i = 0 if k < 0 else 2; show(A.hl[i:i+2], u < .45)
    if u > .9: t = np.linspace(-1, 1, 13); x = t*r*.86; z = (1 if mutlu else -1)*(r*.42*(1-t*t)-r*.18); settube(A.cg[k], np.c_[x, -np.sqrt(np.maximum((r*1.08)**2-x*x-z*z, 1e-5)), z], r*.13*(1-.35*t*t))
ZIL = [(109, 127, .24), (143, 159, .32), (171, 185, .42)]
def pose(f):
    w = yum(f, 77, 135); camera((0, -7.2, 1.25), (0, 0, .80), 28.8-4.4*w, fst=11); studyo_isik(key=290)
    d = (f//2) % 2*2-1                                  # her cizimde yon degistirir
    cal1 = 17 <= f < 67; nf = .5-.5*cs(TAU*(f-1)/30)    # nefes
    z = e = tit = 0.; dis_ = 0
    for a, b, h in ZIL:
        if a <= f < b:
            dis_ = 1; t = (f-a+2)/12
            if t < 1: z = 4*h*t*(1-t); e = .16*(1-abs(2*t-1))
            else: t = ((f-a-10) % 6)/6; z = .10*4*t*(1-t); e = -.10+.16*t
            tit = .022*d
        elif b <= f < b+8: e = -.14*soner(f, b, 3)
        elif a-4 <= f < a: e = -.05
    if 195 <= f < 201: z = .5*(.0, .16, .0)[(f-195)//2]; dis_ = 1; tit = .02*d
    # --- yastik: konum, egilme
    X = k_(f, (57, -.25), (61, -.19), (67, -.10), (73, -.10), (83, -.12), (95, 0)); yan = k_(f, (31, 0), (41, .05), (57, .06), (61, -.05), (67, .17), (73, .15), (79, -.07), (87, .03), (95, 0)); yaw = k_(f, (31, 0), (43, .20), (57, .24), (61, .10), (67, .48), (73, .40), (81, .05), (95, 0))
    if cal1: e = -.07*soner(f, 17, 3)*1.4-.012*d
    if 57 <= f < 65: e = k_(f, (57, 0), (61, -.08), (65, .08))
    if 73 <= f < 90: e = -.16*soner(f, 73, 3)+yay(f, 79, .12, .8, .2)
    uyku = 1. if f < 17 else k_(f, (87, 0), (93, 1), (107, 1), (109, 0)) if f > 60 else 0
    # --- yuz
    acik = f >= 109; k = dict(mo=0., mc=0., mw=1., mz=0., kas=.3, kasy=0., gx=0., gz=0., pup=.5, lid=1., alt=0.)
    sag = None; gb = 1.; mut = False
    if f < 17: k.update(mo=.18+.34*nf, mw=.45, mc=0)
    elif f < 57: k.update(mc=-1., mw=.75+.12*d*(f < 37), kas=k_(f, (17, .3), (21, -.9)), kasy=k_(f, (17, 0), (21, -.55), (35, -.55), (41, -.25)), gx=.95, gz=-.55); sag = k_(f, (35, 1), (41, .38), (47, .38), (49, .5), (57, .42))
    elif f < 73: k.update(lid=.30, kas=-.9, kasy=-.1, gx=.6, gz=-.5, mc=0, mo=k_(f, (57, .1), (61, .7), (65, 1.5)), mw=k_(f, (57, .8), (65, 1.62)), mz=-.1)
    elif f < 91: k.update(mc=1., mw=.45 if f < 79 else 1.05, kas=.2, kasy=.2); mut = True; k['mo'] = 0
    elif f < 109: k.update(mo=.18+.34*nf, mw=.45)
    else:
        on = dis_ and f < 190; gb = 1.32 if on else 1.12
        if on: k.update(lid=0., pup=.28, kas=.4, kasy=.95, mo=.66+.10*d, mw=.85+.1*d, mc=-.2, mz=.25, gx=.10*d)
        elif f < 143: k.update(lid=k_(f, (127, .1), (131, .3), (137, 1)), pup=.45, gz=-1., kas=.8, kasy=.2, mc=-.7, mw=.7, alt=.2)
        elif f < 171: k.update(lid=k_(f, (159, .1), (163, .45), (169, .8)), pup=.4, gz=-.3, kas=.9, kasy=.1, mc=-.7, mw=.7, alt=.35)
        else: k.update(lid=.0, pup=.24, kas=.6, kasy=.8, mc=-.9, mw=.85+.06*d, alt=.95, gx=.06*d); gb = 1.31; sag = .55 if f in (189, 193, 197) else .0
    A.pose((X+tit, 0, z+.60*abs(sn(yan+tit*1.6))), yaw=yaw, yan=yan+tit*1.6, ez=e, mutlu=mut, **k)
    if sag is not None: tekgoz(1, sag)
    if f in (189, 193, 197): pass
    elif f >= 187: show([A.lidb[1]], True); A.lidb[1].rotation_euler = A.lidb[-1].rotation_euler
    for i in (-1, 1): A.eye[i].scale = (gb,)*3
    A.em.node_tree.nodes['iris'].outputs[0].default_value = .46 if gb > 1.3 else .62
    s = A.ic.scale; u = uyku*(nf-.3); sis = .10 if 73 <= f < 79 else 0; A.ic.scale = (s[0]*(1+.075*u+sis), s[1]*(1+.16*u+sis), s[2]*(1+.055*u-sis*.5))
    karin(0. if f < 75 else k_(f, (73, 0), (79, 1.15), (83, 1)), k_(f, (75, .29), (83, .235)), 1.6*tit)
    # --- saat
    show(S, f < 73); show([Y[i, j] for i in (-1, 1) for j in (0, 1)], False)
    if f < 73:
        P = Vector((.62, -.42, 0)); t = ((f-17) % 8)/8; r = 0.; sc = 1.; ez = 0.
        if cal1: P.z = (.10+.05*yum(f, 25, 55))*4*t*(1-t); r = .17*d; ez = -.10 if t == 0 else .06; P.x += .012*d
        elif f >= 11 and f < 17: ez = -.05*(f-9)/2; r = .05*d
        if f >= 67:
            M = A.dunya((0, A.yuzey(0, .50)-.20, .50)); M2 = A.dunya((0, A.yuzey(0, .50)+.02, .50)); sc, ez = {67: (.92, .22), 69: (.78, .10), 71: (.70, -.05)}.get(f-(1-f % 2), (.6, 0)); r = {67: -.5, 69: -.25, 71: .15}.get(f-(1-f % 2), 0)
            o = Vector((0, 0, .30*sc*(1+ez))); P = (P+Vector((-.13, -.12, .42)) if f < 69 else M-o if f < 71 else M2-o)
        S.location = P; S.rotation_euler = (0, r, -.12); S.scale = (sc*(1+ez)**-.5, sc*(1+ez)**-.5, sc*(1+ez)); TOK.location = (.045*d if cal1 else 0, 0, .545)
    # --- ses cizgileri
    if cal1 and f < 65:
        for i in (-1, 1): Y[i].location = P+Vector((i*.17, 0, .50)); Y[i].rotation_euler = (0, -i*.75, 0); Y[i].scale = (.85,)*3; show(Y[i, 0], True); show(Y[i, 1], d > 0)
    elif dis_:
        for i in (-1, 1): Y[i].location = (X+i*.60, -.15, z+.30); Y[i].rotation_euler = (0, 0, 0); Y[i].scale = (1.0, 1, 1.35); show(Y[i, 0], True); show(Y[i, 1], d > 0 and f < 190)
if __name__ == '__main__': calistir(pose)
