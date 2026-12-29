"""HICKIRIK: karpuz dilimi hickirik tutar, agzini kapatir, sisip butun cekirdeklerini firlatir; tertemiz kalir, minicik bir hik daha"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
fon('#ffc21a', '#ffc21a')
R0, TEPE, ACI = 1.45, 1.50, math.radians(31)
def govde(P):
    x = np.sqrt(P[..., 0]**2+.07**2); d = TEPE-P[..., 2]; r = np.hypot(P[..., 0], d); a = r-R0; b = x*cs(ACI)-d*sn(ACI)
    e = -smin(-a, -b, .16); h = .34-.10*np.clip((P[..., 0]/.7)**2+((P[..., 2]-.55)/.95)**2, 0, 1.5); q = np.stack([e+.17, np.abs(P[..., 1])-h+.17], -1)
    return (np.linalg.norm(np.maximum(q, 0), axis=-1)-.17+np.minimum(np.max(q, -1), 0))*.8
def karpuz(name):
    m, n, o = newmat(name); s = n('ShaderNodeSeparateXYZ', i0=n('ShaderNodeTexCoord').outputs[3]); dz = n.math('SUBTRACT', TEPE, s.outputs[2])
    r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', s.outputs[0], s.outputs[0]), n.math('MULTIPLY', dz, dz)))
    c = n.ramp(n.math('DIVIDE', r, 1.5), [(0, '#ff4152'), (.60, '#ff2f45'), (.85, '#ff3a4c'), (.865, '#fff3dc'), (.888, '#f4ffd2'), (.903, '#5cc94a'), (.94, '#1f9a3f'), (1, '#12803a')])
    b = n('ShaderNodeBsdfPrincipled', Roughness=.38, i0=c); n.set(b, 'Coat Weight', .4); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .05); n.set(o, 0, b.outputs[0]); return m
YES = plastik('yes', '#2fae48')
A = Karakter('kar', govde, (-1, -.5, -.1), (1, .5, 1.6), .03, karpuz('krp'), yuz=(0, .74), aral=.165, gr=.145, agz=.27, agw=.12, iris='yesil', kapak='#f02a40', kol=(.47, .52), bacak=(.20, .14), kolr=.048, elr=.105, ayr=.12, kolm=YES, elm=YES, bacm=YES, aym=YES)
YAN0 = [o.location.copy() for o in A.yan]
YC = np.array([[-.36, -.2, .52], [.36, -.2, .52]])
def puf(P, a):
    """yanak sismesi: noktalari disari-one iter"""
    P = np.array(P, float); Q = P.copy()
    for k, c in zip((-1, 1), YC): g = np.exp(-((P[:, 0]-c[0])**2+(P[:, 2]-c[2])**2)/(2*.15**2))*np.clip(.55-P[:, 1]*2., 0, 1); Q += (a*g)[:, None]*np.array([k*.62, -.62, 0])
    return Q
CEK = pbr('cek', '#050304', .55)
S0 = sphere('cek0', .070, CEK, None, (0, 0, -5), 20, (.62, .42, 1.))
# (x, z) yuzdeki yeri, (x, y) dustugu yer, ucus aci (derece, 0 yukari), sure; son 6'si agizdan cikar
YER = [(0, 1.20, -.12, -1.30, -8, 20), (-.12, 1.05, -.66, -.95, -32, 20), (.12, 1.05, .60, -1.00, 30, 20), (0, .90, .20, -1.05, 12, 22), (-.50, .40, -.86, -.45, -84, 14), (.50, .40, .84, -.40, 82, 14),
       (-.335, .345, -.84, -.80, -105, 12), (.335, .345, .80, -.85, 104, 12), (-.17, .30, -.38, -1.20, -62, 16), (.17, .30, .44, -1.25, 60, 16),
       (-.05, .5, -.55, -1.45, -50, 18), (.05, .5, .66, -1.40, 48, 18), (0, .5, .06, -1.55, 74, 16), (-.03, .5, -.88, -1.15, -74, 16), (.03, .5, .88, -1.10, 95, 14), (0, .5, -.26, -1.60, -18, 22)]
NY = 10
CE = [S0]+[kopya(S0) for _ in YER[1:]]; P0 = np.array([(x, A.yuzey(x, z)-.008, z) for x, z, *_ in YER])
H = (9, 31, 49); PAT = 125; SON = 185
AGZ = [(H[0], -.66, -.80, .45, 16, 1.), (H[1], .67, -.75, .5, 16, 1.), (H[2], -.40, -1.15, .6, 18, 1.), (SON, .30, -1.25, .50, 14, .9)]
AC = [kopya(S0) for _ in AGZ]
def ucus(o, f, f0, a, x, y, h, n, boy=1., aci=None):
    t = (f-f0)/n; b = (x, y, .035); o.scale = (.62*boy, .42*boy, boy)
    if t < 1:
        if aci is None: o.location = ark(a, b, t, h)
        else: g = math.radians(aci); q = t**.72; m = Vector((.76*sn(g), -.75, 1.05+1.12*cs(g)))*2-(Vector(a)+Vector(b))*.5; o.location = Vector(a)*(1-q)**2+m*2*q*(1-q)+Vector(b)*q*q
        o.rotation_euler = (t*pi*2.5, 0, t*(x*3))
    else: u = min(1, (f-f0-n)/6); o.location = (x+.06*x*u, y-.05*u, .035+.10*4*u*(1-u)); o.rotation_euler = (pi*2.5, 0, x*3+.4*u)
def hik(f, f0, n, yuk): return zipla(f, f0, n, yuk) if f > f0-6 else (0., 0.)
def pose(f):
    studyo_isik(key=300)
    s_ = sars(f, PAT, .05, 4); camera(V3(0, -7.9, 1.15)+s_, V3(0, 0, .93)+s_, 24.4, fst=11)
    # ---- ziplama ve ezilme
    if f < 41: z, e = hik(f, H[0], 10, .22) if f < 26 else hik(f, H[1], 10, .30)
    elif f < 64: z, e = hik(f, H[1], 10, .30) if f < 44 else hik(f, H[2], 12, .36)
    elif f < PAT-5: z, e = 0., 0.
    elif f < 176: z, e = zipla(f, PAT, 18, .42)
    else: z, e = hik(f, SON, 8, .10)
    if SON-6 < f: e *= .5
    IC = (79, 93, 107); j = sum(soner(f, c, 3) for c in IC); basi = yum(f, 64, 71)*(1-yum(f, PAT-1, PAT+1))
    tit = basi*(.010+.035*ur(f, 78, 121)); sag = tit*(1 if (f//2) % 2 else -1)
    sis = k_(f, (68, 0), (74, .30), (78, .30), (82, .55), (92, .52), (96, .78), (106, .74), (110, 1.), (121, 1.25), (124, 1.3), (125, 0))
    e += basi*(.07*j-.05*ur(f, 75, 121))+.015*sn(f*.25); z += basi*.07*j
    hv = [f0 for f0 in H if f0 <= f < f0+8]; acik = bool(hv); pat = PAT <= f < 143; mini = SON <= f < SON+6
    # ---- yuz
    lid = kirp(f, 23, 59, 147, 153); gx = gz = kas = 0.; kasy = .1; mc = .8; mo = 0.; mw = 1.; pup = .55; dis = 0.; mut = None
    if acik: mo = 1.05; mw = .85; mc = -.1; pup = .36; kasy = .8; lid = 0
    elif f < 27: gx = k_(f, (17, 0), (20, -.7), (25, -.7), (28, 0)) if f > 16 else 0; gz = -.5*(f > 18); mc = .8 if f < 9 else -.1; kas = 0 if f < 9 else .5; kasy = .1 if f < 9 else .4
    elif f < 64: gx = .7*(39 <= f < 46); gz = -.5*(39 <= f < 46); mc = -.6; kas = .9; kasy = .4; mw = .8
    elif f < PAT: mc = -.3; mw = .5; pup = k_(f, (66, .5), (121, .28)); kas = .8; kasy = .5+.4*ur(f, 78, 110); gx = .6*(83 <= f < 89)-.6*(97 <= f < 103); lid = 0 if f < 119 else 1.; mut = True if f >= 119 else None
    elif pat: mo = 1.5 if f < 139 else .7; mw = 1.25; mc = -.05; pup = .32; kas = .5; kasy = 1.; lid = 0; dis = .6
    elif f < 159: gz = k_(f, (143, 0), (146, -.9), (155, -.9), (158, 0)); gx = -.35*(149 <= f < 153)+.35*(f >= 153 and f < 157); mo = .3; mw = .6; mc = .1; kasy = .7; pup = .5
    elif f < SON: lid = yum(f, 160, 165); mut = False if f < 172 else True; mc = 1.; mw = 1.1; kasy = .5; mo = .55*yum(f, 160, 164)*(1-yum(f, 170, 174))
    elif mini: mo = .55; mw = .55; mc = 0; pup = .34; kasy = 1.; lid = 0
    else: lid = kirp(f, 195, n=2.5); gx = k_(f, (190, 0), (192, .5), (196, .5), (198, 0)); gz = -.5*(191 <= f < 197); mc = -.35 if f < 197 else .9; mw = .75 if f < 197 else 1.; kas = .7; kasy = .6; pup = .5; dis = 0
    # ---- kollar (govde uzayi)
    ya = A.yuzey(.1, .47)-.10; ag = lambda k: (k*(.095+.004*j), ya-.03*sis, .47+.02*j); din = lambda k: (k*.68, -.14, .40+.03*sn(f*.25)); hav = lambda k: (k*.72, -.15, .80); acl = lambda k: (k*.74, -.12, 1.04); kar = lambda k: (k*.30, A.yuzey(.3, .30)-.10, .30)
    def el(k):
        p = Vector(din(k))
        for h0, n in ((H[0], 10), (H[1], 10), (H[2], 12)): p = p.lerp(Vector(hav(k)), yum(f, h0-1, h0+2)*(1-yum(f, h0+n-2, h0+n+4)))
        p = p.lerp(Vector((k*.42, -.62, .50)), yum(f, 63, 67)); p = p.lerp(Vector(ag(k)), yum(f, 67, 71)); p = p.lerp(Vector((k*.62, -.45, .75)), yum(f, PAT-1, PAT)); p = p.lerp(Vector(acl(k)), yum(f, PAT, PAT+3))
        p = p.lerp(Vector((k*.60, -.50, .50)), yum(f, 141, 147)); p = p.lerp(Vector(kar(k)), yum(f, 147, 153)); p = p.lerp(Vector((k*.62, -.45, .42)), yum(f, SON-2, SON+1)); return p.lerp(Vector(din(k)), yum(f, SON+1, SON+7))
    on = max(yum(f, 62, 67)*(1-yum(f, PAT-1, PAT+2)), yum(f, 141, 147)*(1-yum(f, SON-1, SON+5))); dr = lambda k: (k*(.16+.10*on), -.02-.30*on, -.12)
    A.pose((sag, 0, z), yan=sag*.8+.03*sn(f*.13), egil=-.06*ur(f, 78, 121)*basi, ez=e, kay=.13, lid=min(1, lid), gx=gx, gz=gz, pup=pup, kas=kas, kasy=kasy, mo=mo, mw=mw, mc=mc, dis=dis, mutlu=mut, L=el(-1), R=el(1), dirL=dr(-1), dirR=dr(1))
    # ---- yanak sismesi (govde agi her karede yeniden)
    A.o.data.vertices.foreach_set('co', puf(A.V0, .30*sis).astype(np.float32).ravel()); A.o.data.update()
    for o, p in zip(A.yan, YAN0): o.location = puf([p], .30*sis)[0]
    # ---- cekirdekler
    Q = puf(P0, .30*sis)
    for i, (o, (x, zz, lx, ly, aci, n)) in enumerate(zip(CE, YER)):
        show([o], i < NY or f >= PAT)
        if f < PAT: o.scale = (.62, .42, 1.); o.location = A.dunya(Q[i]); o.rotation_euler = (0, sag*.8-math.atan2(x, TEPE-zz), 0)
        else: ucus(o, f, PAT-1, Vector((P0[i][0], P0[i][1]-.06, P0[i][2]+.13)), lx*.84, ly, 0, n, 1., aci)
    for o, (f0, x, y, h, n, b) in zip(AC, AGZ):
        show([o], f >= f0)
        if f >= f0: ucus(o, f, f0-1, Vector((0, ya-.02, .62)), x, y, h, n, b)
if __name__ == '__main__': calistir(pose)
