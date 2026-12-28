"""UYKUSUZ AY - serinin ortak modelleri (koyun1, koyun2, koyun3):  from koyun_kit import *
Koyun(...)  dort ayakli, topak yunlu koyun (bas bir Karakter: K.bas).  PITIR, TOPAK, SIRIK, MINIK hazir;  AY: Ay(); cit, kapi, yay, tepe, gok hazir.
C(x, y, z): cit uzayi -> dunya (x cit boyunca, -y gecis yonu = kameraya dogru saga).  CY: cite dik gecen koyunun yaw'i."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
rg = np.random.default_rng(5)
# ---------------------------------------------------------------- yun
def yun(name, C, R, mat, res=.026, k=.045, ic=None):
    """topak yun: toplarin birlesimi (ic: (merkez, yaricap) elipsoid cekirdek)"""
    C, R = np.array(C, float), np.array(R, float); lo, hi = (C-R[:, None]).min(0)-.06, (C+R[:, None]).max(0)+.06; ax = [np.arange(l, h, res) for l, h in zip(lo, hi)]; X = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); D = np.full(X.shape[:3], 9., np.float32) if ic is None else ell(X, *ic).astype(np.float32)
    for c, r in zip(C, R): s = tuple(slice(max(0, int((c[i]-r-.2-lo[i])/res)), int((c[i]+r+.2-lo[i])/res)+2) for i in range(3)); D[s] = smin(D[s], np.linalg.norm(X[s]-c, axis=-1)-r, k)
    v, f, _, _ = marching_cubes(D, 0, spacing=(res,)*3); return mesh(name, v+lo, f, mat)
def fib(n, rad, atla=None):
    i = np.arange(n)+.5; z = 1-2*i/n; a = i*2.39996; q = np.sqrt(1-z*z); P = np.c_[q*np.cos(a), q*np.sin(a), z]; P = P[[not (atla and atla(p)) for p in P]]; return P*np.array(rad)
def yunmat(ad, a, b): return dokulu(ad, a, b, .95, 7., .45, .012, .7, 0, .06)
# ---------------------------------------------------------------- koyun
class Koyun:
    """-Y'ye bakar, toynaklar z=0. g: govde yari boylari, bl: bacak uzatmasi, bs: bas olcegi"""
    def __init__(s, ad, yn, yuz, g=(.36, .46, .33), bl=0., bs=1., gr=.105, aral=.125, iris='kahve', kap=None, percem='duz', can=False, kasr='#fff3e6', kb=.55, pf=.135):
        s.kok = empty(ad); s.gv = empty(ad+'gv', s.kok); s.cz = .56+bl; s.g = g; s.bs = bs; m = yunmat(ad+'y', *yn); s.my = m
        P = fib(40, (g[0]*.80, g[1]*.84, g[2]*.80)); s.yun = yun(ad+'yn', P, pf*rg.uniform(.92, 1.22, len(P)), m, k=.018, ic=((0, 0, 0), (g[0]*.78, g[1]*.82, g[2]*.78))); s.yun.parent = s.gv
        md = kil(ad+'d', yuz, yuz); s.md = md; mt = plastik(ad+'t', '#2a1f3a')
        s.kuy = empty(ad+'ky', s.gv); s.kuy.location = (0, g[1]*.98, .10); q = yun(ad+'kq', [(0, .05, 0), (.03, .11, .05), (-.03, .11, .02), (0, .15, .06)], [.085, .075, .075, .06], m); q.parent = s.kuy
        s.bac, s.toy = {}, {}; s.br = .062
        for a in (-1, 1):
            for b in (-1, 1): s.bac[a, b] = tube('kb', [(0, 0, 0)]*8, s.br, md, s.kok); s.toy[a, b] = sphere('ty', .082, mt, s.kok, seg=24, scale=(1, 1.12, .72))
        kf = lambda P: smin(ell(P, (0, 0, .36), (.255, .225, .31)), ell(P, (0, -.075, .19), (.185, .185, .15)), .10)
        s.boy = empty(ad+'by', s.gv); s.boy.location = (0, -g[1]*.80, .08)
        s.bas = Karakter(ad+'bs', kf, (-.36, -.36, -.06), (.36, .32, .76), .022, md, yuz=(0, .365), aral=aral, gr=gr, agz=.215, agw=.085, iris=iris, kapak=kap or yuz, kasr=kasr); B = s.bas; B.root.parent = s.boy
        ml = pbr(ad+'cz', '#f7b9bd', .6, Emission_Color='#f7b9bd', Emission_Strength=.15)     # koyu yuzde agiz/kapali goz cizgisi acik renk
        for o in (B.ag, B.du, B.cg[-1], B.cg[1]): o.data.materials.clear(); o.data.materials.append(ml); o.data.bevel_depth = .62 if o is B.du else .9
        for k, o in zip((-1, 1), B.yan): o.location = (k*.172, B.yuzey(k*.172, .20)-.001, .20); nr = B.normal(k*.172, .20); o.rotation_euler = (0, 0, math.atan2(nr[0], -nr[1])); o.scale = (.62*.105/gr, .16, .40*.105/gr)
        s.brn = sphere('brn', .038, pbr(ad+'br', '#ff9aa8', .4, Coat_Weight=.6), B.f, (0, B.yuzey(0, .255)-.006, .255), 18, (1.35, .6, .85))
        s.kul = {}
        for k in (-1, 1): e = empty('kl', B.ic); e.location = (k*.215, .03, .47); s.kul[k] = e; sphere('kl', .15, md, e, (k*.13, 0, 0), 24, (1, .42, .58)); sphere('kli', .10, pbr(ad+'ki', '#ff9db0', .7), e, (k*.13, -.035, -.005), 20, (1, .42, .52))
        T = [(x, y, z+.035) for x, y, z in [(0, .02, .68), (.13, .03, .64), (-.13, .03, .64), (0, .14, .62), (.10, -.09, .635), (-.10, -.09, .635), (0, -.12, .655), (.17, .12, .55), (-.17, .12, .55), (0, .19, .50)]]; R = [.125, .11, .11, .12, .085, .085, .085, .10, .10, .12]
        if percem == 'yamuk': T += [(.05, -.17, .69), (.12, -.215, .655), (.185, -.225, .595), (.225, -.21, .535), (-.04, -.12, .74), (.03, -.05, .80), (-.03, .0, .87)]; R += [.095, .090, .075, .055, .085, .080, .055]
        if percem == 'topuz': T += [(0, .03, .80), (.07, .04, .86), (-.06, .02, .88), (0, .03, .94)]; R += [.10, .08, .08, .07]
        if percem == 'kabarik': T += [(.21, .02, .70), (-.21, .02, .70), (0, .0, .80), (.12, .02, .79), (-.12, .02, .79)]; R += [.10, .10, .11, .11, .11]
        s.sac = yun(ad+'sc', T, R, m, res=.018, k=.016); s.sac.parent = B.ic
        s.can = None
        if can: s.can = empty('can', B.ic); s.can.location = (0, -.06, .05); tube('krd', [(.205*cs(a), .185*sn(a)+.02, .012*sn(a)) for a in np.linspace(0, TAU, 28, False)], .032, kece('krdm', '#ff5a5f', '#ff7a70'), s.can, True); s.cn = empty('cnn', s.can); s.cn.location = (0, -.185, -.02); cm = pbr('cnm', '#ffc93c', .22, Metallic=.55, Emission_Color='#ffb52e', Emission_Strength=.18); sphere('cn', .062, cm, s.cn, (0, -.02, -.05), 28); sphere('cn2', .02, mt, s.cn, (0, -.055, -.095), 12, (1, 1, 1)); tube('cnh', [(.062*cs(a), .062*sn(a)-.02, -.052) for a in np.linspace(0, TAU, 20, False)], .008, cm, s.cn, True)
        s.hep = tree(s.kok)[1:]
    def gizle(s): show(s.hep, False)
    def pose(s, pos, yaw=0., ez=0., egil=0., yan=0., kay=0., by=0., bz=0., byaw=0., begil=0., byan=0., bile=(0, 0, 0), ayak=None, kuyr=0., kul=0., kulR=None, can=0., goz=None, sc=1., **yz):
        """pos: ayak noktasi. egil + one, yan + saga yatar, kay govde yuksekligi. byaw/begil/byan: basin govdeye gore donusu. bile: basin kaymasi. ayak: {(+-1 sag, -1 on/1 arka): (dx, dy, dz)} ofset. kul: kulak (+ kalkik, - dusuk). goz=(solKapak, sagKapak) ayri kapak (goz kirpma). yz: Karakter.pose yuz degerleri"""
        s.kok.location = pos; s.kok.rotation_euler = (0, 0, yaw); s.kok.scale = (sc,)*3; e = 1+ez; s.gv.location = (0, 0, s.cz*(1+ez*.6)+kay); s.gv.rotation_euler = (egil, yan, 0); s.gv.scale = (e**-.5, e**-.5, e); show(s.hep, True)
        M = Matrix.LocRotScale(s.gv.location, s.gv.rotation_euler, s.gv.scale); a_ = ayak or {}
        for (a, b), t in s.bac.items():
            h = M @ Vector((a*s.g[0]*.52, b*s.g[1]*.56, -s.g[2]*.45)); o = Vector(a_.get((a, b), (0, 0, 0))); q = Vector((a*s.g[0]*.56, b*s.g[1]*.60, .055))+o; d = (Vector((h.x, h.y, 0))-Vector((q.x, q.y, 0))); m = (h+q)/2+Vector((0, .05*b, 0))+d*.12; settube(t, bez([h, h.lerp(m, .7), q.lerp(m, .7), q], 8), s.br); s.toy[a, b].location = q; s.toy[a, b].rotation_euler = (min(.9, max(-.9, -o.y*1.2)), 0, 0)
        s.boy.location = Vector((0, -s.g[1]*.80, .08))+Vector(bile); s.boy.scale = tuple(s.bs/x for x in s.gv.scale); s.boy.rotation_euler = (-egil*.75, -yan*.6, 0)
        yz.setdefault('mc', .6); s.bas.pose((0, by, bz), yaw=byaw, egil=begil, yan=byan, **yz); s.kuy.rotation_euler = (0, 0, kuyr)
        B = s.bas; t = np.linspace(-1, 1, 9); ka, ky = yz.get('kas', 0.), yz.get('kasy', 0.)
        for k in (-1, 1): x = k*B.aral*.98+t*.068; z = B.yz+B.gr*1.30+.045*ky+.016*(1-t*t)-k*t*.034*ka; settube(B.kas[k], [(a, B.yuzey(a, b)-.012, b) for a, b in zip(x, z)], .0155*(1-.45*t*t))      # kisa kas: yunun icinden cikmasin
        for k in (-1, 1): q = kulR if (kulR is not None and k > 0) else kul; s.kul[k].rotation_euler = (0, k*(.45-.75*q), k*.25)
        if s.can: s.can.rotation_euler = (.12, 0, 0); s.cn.rotation_euler = (0, can, 0)
        if goz: tekgoz(s.bas, goz, yz.get('mutlu', True))
def tekgoz(K, goz, mutlu=True):
    """goz=(sol, sag) kapak degerleri: pose(lid=max) sonrasi tek tek ayarlar"""
    for k, u in zip((-1, 1), goz):
        r = K.gr; K.lid[k].rotation_euler = (-1.25+u*2.12, k*.10*(1-u), 0); K.lidb[k].rotation_euler = (pi+1.25-.75*u*.95, 0, 0); show([K.lid[k], K.lidb[k]], u > .02); show([K.cg[k]], u > .9); i = 0 if k < 0 else 2; show(K.hl[i:i+2], u < .45)
        if u > .9: t = np.linspace(-1, 1, 13); y_ = 1 if mutlu else -1; x = t*r*.86; z = y_*(r*.42*(1-t*t)-r*.18); settube(K.cg[k], np.c_[x, -np.sqrt(np.maximum((r*1.08)**2-x*x-z*z, 1e-5)), z], r*.13*(1-.35*t*t))
def kosu(f, hiz=1.05, g=1.):
    """dortnala: pose'a ** ile verilir"""
    a = f*hiz; F = lambda p: (0, .17*g*cs(p), .15*g*max(0, sn(p))); return dict(ayak={(-1, -1): F(a), (1, -1): F(a+.6), (-1, 1): F(a+pi), (1, 1): F(a+pi+.6)}, kay=.05*g*abs(sn(a*1.)), egil=.10*g*sn(a+.7), kuyr=.5*sn(a))
def yuruyus(f, hiz=.55, g=1.):
    a = f*hiz; F = lambda p: (0, .11*g*cs(p), .07*g*max(0, sn(p))); return dict(ayak={(-1, -1): F(a), (1, -1): F(a+pi), (-1, 1): F(a+pi*1.0), (1, 1): F(a)}, kay=.018*g*abs(sn(a)), yan=.035*g*sn(a), kuyr=.45*sn(a*1.0))
def havada(t, g=1.): o = -.16*g*sn(pi*t); q = .13*g*sn(pi*t); return {(-1, -1): (0, o, q), (1, -1): (0, o*.8, q*1.2), (-1, 1): (0, -o*1.1, q*.8), (1, 1): (0, -o*1.2, q*.6)}     # ziplarken bacaklar acilir
# ---------------------------------------------------------------- Ay
KRT = [((1.18, -.72, 2.35), .27), ((1.40, -.62, 1.00), .20), ((-1.42, -.55, 1.22), .24), ((-1.15, -.80, 2.42), .17), ((.62, -1.28, .52), .16), ((1.5, .1, 1.7), .3)]
class Ay:
    """Kocaman uykusuz ay: tabani z=0, boyu 3.2 + takke. root'u pose(pos) ile tasinir; altinda bulut yastik"""
    R = 1.6
    def __init__(s):
        R = s.R; c0 = np.array((0, 0, R)); KR = [(c0+(np.array(p)-c0)/np.linalg.norm(np.array(p)-c0)*R*np.array((1, .92, 1)), r) for p, r in KRT]
        def g(P):
            d = ell(P, (0, 0, R), (R, R*.92, R))
            for c, r in KR: q = np.linalg.norm(P-c, axis=-1); d = d+.075*np.exp(-(q/r)**4)*(r/.25)-.03*np.exp(-((q-r*1.15)/(r*.25))**2)
            return d
        m, n, o = newmat('aym'); tc = n('ShaderNodeTexCoord'); t1 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=1.6, Detail=3.); c = n.ramp(t1.outputs[0], [(.35, '#ffd884'), (.65, '#ffeab0')]); k = None
        for q, r in KR: d = n('ShaderNodeVectorMath', dict(operation='DISTANCE'), i0=tc.outputs[3], i1=tuple(q)); w = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=d.outputs['Value'], i1=r*.75, i2=r*1.05, i3=.75, i4=0.); k = w.outputs[0] if k is None else n.math('MAXIMUM', k, w.outputs[0])
        x = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(x, 0, k); n.set(x, 6, c); n.set(x, 7, lin('#e9b765')); c = x.outputs[2]; t2 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=9., Detail=2.); b = n('ShaderNodeBsdfPrincipled', Roughness=.75, i0=c); n.set(b, 'Sheen Weight', .3); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .22); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.3, Distance=.03, Height=t2.outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0]); s.m = m; mk = dokulu('aykm', '#ffc566', '#ffd684', .75, 3, .2, .02, .3, 0, .20)
        s.k = K = Karakter('ay', g, (-1.8, -1.7, -.2), (1.8, 1.7, 3.4), .05, m, yuz=(0, 1.86), aral=.50, gr=.335, agz=.80, agw=.33, iris='mor', kapak='#f3c57e', kasr='#b9793f', kol=(1.42, 1.25), kolr=.13, elr=.27, kolm=mk)
        for k, o in zip((-1, 1), K.yan): xx, zz = k*.98, 1.22; o.location = (xx, K.yuzey(xx, zz)-.002, zz); nr = K.normal(xx, zz); o.rotation_euler = (0, 0, math.atan2(nr[0], -nr[1])); o.scale = (1.05, .2, .7)
        mt = pbr('torba', '#cf8f9c', .7, Sheen_Weight=.3); mc = pbr('torbac', '#d59aa0', .7); s.tor = []
        for k in (-1, 1):
            for r1, kal, mm in ((1.13, .085, mt), (1.36, .022, mc)): A = np.linspace(pi*1.17, pi*1.83, 15); X = k*.50+.335*r1*np.cos(A); Z = 1.86+.335*r1*np.sin(A)*1.04; s.tor.append(tube('torb', [(a, K.yuzey(a, b)-(.0 if kal > .05 else .02), b) for a, b in zip(X, Z)], kal*np.sin(np.linspace(.06, pi-.06, 15))**.8, mm, K.f))
        s.par = {}
        for k in (-1, 1): s.par[k] = [sphere('prm', .27, mk, K.el[k], (0, 0, 0), 20) for _ in range(3)]
        # takke
        s.tk = empty('tk', K.ic); s.tk.location = (0, .05, 2.72); s.tk.rotation_euler = (-.10, -.16, 0); mr = cizgili('tkm', ['#ff6b7a', '#ff6b7a', '#ff6b7a', '#ffd9d0'], 2, 2.6, .85, .4, .0); s.tkt = tube('tkt', [(0, 0, 0)]*26, 1., mr, s.tk); A = np.linspace(0, TAU, 22, False); mp = yunmat('tkb', '#fff6ea', '#ffffff')
        s.tkb = yun('tkb', [(1.10*cs(a), 1.02*sn(a), .02*sn(5*a)) for a in A], [.19]*22, mp, .04, .06); s.tkb.parent = s.tk; s.pon = yun('pon', fib(16, (.17, .17, .17)), [.12]*16, mp, .03, .04, ic=((0, 0, 0), (.2, .2, .2))); s.pon.parent = s.tk
        # bulut yastik
        r_ = np.random.default_rng(3); C = [(x, -1.05+.55*(x/2)**2+r_.uniform(-.1, .1), .02+(-1)**i*.13-.10*abs(x)) for i, x in enumerate(np.linspace(-1.95, 1.95, 9))]+[(x, -.2, -.12) for x in np.linspace(-1.9, 1.9, 6)]+[(x, -1.0, -.38) for x in (-1.2, -.5, .3, 1.)]; s.bul = yun('aybul', C, [.37+.16*cs(c[0]*.75)+(-1)**i*.05 for i, c in enumerate(C)], dokulu('aybm', '#cfc6ff', '#f1ecff', 1., 2., .1, .02, .5, 0, .16), .055, .05, ic=((0, -.4, -.2), (1.8, .7, .30))); s.bul.parent = K.root
        s.hep = tree(K.root)[1:]
    def gizle(s): show(s.hep, False)
    def pose(s, pos, sal=0., uc=0., parL=(0, 0, 0), parR=(0, 0, 0), bulut=True, goz=None, torba=True, yonL=None, yonR=None, **k):
        """yonL/yonR: elin (parmaklarin) baktigi yon, verilmezse on kol yonu. sal: takke ucunun sallanmasi (-1..1), uc: ucun kalkmasi; parL/parR: 3 parmagin acikligi 0..1; geri kalani Karakter.pose"""
        K = s.k; show(s.hep, True); K.pose(pos, **k); show([s.bul], bulut); show(s.tor, torba)
        P = bez([(0, 0, -.12), (.02, .02, 1.05), (.85+.15*sal, -.05, 1.35+.35*uc), (1.42+.30*sal, -.18, .10+.7*uc+.12*abs(sal))], 26); u = np.linspace(0, 1, 26); settube(s.tkt, P, 1.04*(1-u)**.80+.085); s.pon.location = P[-1]
        for h, T, q, yn in ((-1, k.get('L'), parL, yonL), (1, k.get('R'), parR, yonR)):
            show(s.par[h], T is not None)
            if T is None: continue
            e = K.el[h]; z = (Vector(yn) if yn else e.rotation_quaternion @ Vector((0, 0, 1))).normalized(); y = Vector((0, 1, 0)); y = (y-z*y.dot(z)).normalized() if abs(y.dot(z)) < .95 else Vector((0, 0, 1)); x = y.cross(z).normalized(); y = z.cross(x); e.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
            for i, (o, v) in enumerate(zip(s.par[h], q)): v = max(0, v); t = (i-1)*-h; o.location = (t*.165, -.02, .13+.20*v); o.scale = (.33, .33, .30+.72*v); o.rotation_euler = (0, t*.22*v, 0)
        if goz: tekgoz(K, goz, k.get('mutlu', False))
# ---------------------------------------------------------------- sahne: tepe, gok, cit, kapi
CY = math.radians(40); _c, _s = cs(CY), sn(CY)
def tepe_h(x, y): r = np.hypot(np.asarray(x)*.72, np.asarray(y)-.3); return -.055*np.maximum(0, r-2.3)**1.75+.03*np.sin(x*1.3+1)*np.cos(y*1.1)*sst(1.5, 4, r)
def C(x, y, z=0.): X, Y = x*_c-y*_s, x*_s+y*_c; return Vector((X, Y, z+float(tepe_h(X, Y))))
GOK = gok('gok', [(0, '#a06be0'), (.10, '#7a55dc'), (.35, '#4438b8'), (1, '#20206e')], '#8f7cf0', .35, .85)
_q = rng.normal(0, 1, (900, 3))*(.55, .25, .8)+(0, 1, .55); _q /= np.linalg.norm(_q, axis=1)[:, None]; _q = _q[(_q[:, 2] > .05) & (_q[:, 1] > .1)][:420]; YIL = serp('yil', _q*120, .24*rng.uniform(.5, 1.9, len(_q))**1.3, glow('yilm', '#fff1c4', 2.4))
TEPE = zemin('tepe', tepe_h, dokulu('tepem', '#2f9a86', '#4fc08f', .95, 1.1, .3, .05, .3), (-9, 9), (-8, 9), (130, 130))
CIM = cimen('cim', 8000, (-4.2, 4.2), (-5.5, 7.2), tepe_h, '#2f9f86', '#7fe0a0', .13, .0075)
_ck = mesh('cicek', *(lambda T: (np.concatenate([(np.array([(sn(a)*cs(b), sn(a)*sn(b), cs(a)*.55) for a in np.linspace(.001, pi, 7) for b in np.linspace(0, TAU, 10, False)])*r+c) for c, r in T]), [tuple(q+70*k for q in (i*10+j, (i+1)*10+j, (i+1)*10+(j+1) % 10, i*10+(j+1) % 10)) for k in range(len(T)) for i in range(6) for j in range(10)]))([(np.array((.048*cs(a), .048*sn(a), 0)), .032) for a in np.linspace(0, TAU, 5, False)]+[(np.array((0, 0, .014)), .026)]), pbr('cicm', '#ffd9f2', .6, Emission_Color='#ffc7ef', Emission_Strength=.30)); _ck.data.materials.append(pbr('cicg', '#ffc93c', .6, Emission_Color='#ffc93c', Emission_Strength=.2)); [setattr(p, 'material_index', int(p.index >= 300)) for p in _ck.data.polygons]; CICEK = [_ck]
for _ in range(56):
    a, b = rng.uniform(-3.4, 3.4), rng.uniform(-3.6, 6.5)
    if abs(-a*_s+b*_c) < .3: continue
    q = kopya(_ck); q.location = (a, b, float(tepe_h(a, b))+rng.uniform(.07, .12)); q.scale = (rng.uniform(.8, 1.4),)*3; q.rotation_euler = (rng.uniform(.2, .8), rng.uniform(-.3, .3), rng.uniform(0, 1)); CICEK.append(q)
_ck.location = (0, 0, -9)
UZAK = [puffs('uzak%d' % i, np.c_[np.linspace(-13, 13, 9), np.zeros(9), r_.uniform(-.3, .6, 9)], r_.uniform(2.2, 3.4, 9), .35, dokulu('uzm%d' % i, a, b, 1., .6, 0, 0, .2, 0, .10)) for i, (a, b, r_) in enumerate((('#4a4fc4', '#5b60d8', np.random.default_rng(2)), ('#6a55d2', '#8468e4', np.random.default_rng(8))))]
UZAK[0].location = (0, 17, -5.2); UZAK[1].location = (2, 26, -4.6)
BLT = [bulut('b%d' % i, s_, dokulu('bm%d' % i, '#8d80f0', '#b3a6ff', 1., 1.5, 0, 0, .3, 0, .22), i+1) for i, s_ in enumerate((1.3, 1.7, 1.1))]
def bulutlar(f): BLT[0].location = (-4.6+.004*f, 15, 8.4); BLT[1].location = (5.4+.003*f, 19, 5.2); BLT[2].location = (3.6-.003*f, 14, 11.2)
CIT = empty('cit'); CIT.rotation_euler = (0, 0, CY); m_odun = dokulu('odun', '#e8b27a', '#f6cd98', .8, 5., .5, .02, .1, 0, .05); m_kapi = dokulu('kapim', '#ffb52e', '#ffcb52', .7, 5., .4, .02, .1, .1, .08); m_dir = dokulu('dirm', '#c98d5c', '#dba672', .85, 5., .5, .02, .1, 0, .04)
KX, KW = .72, 1.25       # kapi: x=KX menteşe tarafi degil sol direk; genislik KW
def _dir(x, h=.74): y = float(C(x, 0).z); blok('dir', (x, 0, h/2-.12+y), (.062, .062, h/2+.12), m_dir, CIT, .03); sphere('dirt', .085, m_dir, CIT, (x, 0, h+y), 20, (1, 1, .75))
for q in (-2.75, -1.65, -.58, KX, KX+KW, KX+KW+1.05, KX+KW+2.1): _dir(q)
def _ray(a, b):
    za, zb = float(C(a, 0).z), float(C(b, 0).z)
    for z in (.27, .52): o = blok('ray', ((a+b)/2, -.0, z+(za+zb)/2), ((b-a)/2, .032, .062), m_odun, CIT, .025); o.rotation_euler = (0, -math.atan2(zb-za, b-a)+.012*(-1)**int(z*100), 0)
for a, b in ((-2.75, -1.65), (-1.65, -.58), (-.58, KX), (KX+KW, KX+KW+1.05), (KX+KW+1.05, KX+KW+2.1)): _ray(a, b)
KAPI = empty('kapi', CIT); KAPI.location = (KX+KW-.075, 0, float(C(KX+KW, 0).z)); _w = KW-.17      # mentese sag direkte; kapi(0) kapali, eksi aci gecis yonune acilir
for z in (.20, .60): blok('kpy', (-_w/2, 0, z), (_w/2, .03, .05), m_kapi, KAPI, .022)
for x in (-.05, -_w*.36, -_w*.64, -_w+.05): blok('kpd', (x, -.0, .42), (.052, .036, .36), m_kapi, KAPI, .025)
_kl = duzyuzey('kkalp', [(.062*8*.30*sn(t)**3, .062*.5*.30*(13*cs(t)-5*cs(2*t)-2*cs(3*t)-cs(4*t))) for t in (np.arange(26)+.5)*TAU/26], .035, pbr('kkm', '#ff5a78', .4, Coat_Weight=.4, Emission_Color='#ff5a78', Emission_Strength=.15), KAPI, .006); _kl.location = (-_w/2, -.055, .43)
def kapi(a=0.): KAPI.rotation_euler = (0, 0, a)       # a>0: gecis yonune (-y) dogru acilir
# yay (trambolin)
YAY = empty('yayk'); YAY.rotation_euler = (0, 0, CY); m_yay = pbr('yaym', '#ffc83d', .3, Metallic=.35, Coat_Weight=.5, Emission_Color='#ffb52e', Emission_Strength=.1); s_yay = tube('yay', [(0, 0, 0)]*90, .035, m_yay, YAY); d_yay = donel('yayd', [(.02, 0), (.40, 0), (.44, .03), (.44, .07), (.40, .10), (.02, .11)], plastik('yayp', '#ff6b7a'), YAY); t_yay = donel('yayt', [(.02, 0), (.40, 0), (.42, .03), (.40, .06), (.02, .06)], plastik('yayt', '#7a5cf0'), YAY)
def yayli(pos, h=.5, var=True):
    """pos zemindeki yer, h yayin boyu (ust yuzey z = pos.z+h+.17)"""
    show([s_yay, d_yay, t_yay], var); YAY.location = pos; A = np.linspace(0, TAU*4.5, 90); settube(s_yay, np.c_[.25*np.cos(A), .25*np.sin(A), .06+h*np.linspace(0, 1, 90)], .035); d_yay.location = (0, 0, .06+h)
def gece(c=(0, 0, 1.6), olcek=1.7, key=250, fill=110, rim=260, amb=.55): isik(c, key=key, kr='#fff0dc', fill=fill, fr='#a9b4ff', rim=rim, rr='#ffe2a8', amb=amb, ar='#8f8cf5', kp=(-3.2, -5.5, 4.5), olcek=olcek); show([YIL, GOK, TEPE, CIM], True)
# ---------------------------------------------------------------- oyuncular
PITIR = Koyun('pitir', ('#ffe9c9', '#fff6e6'), '#5b4470', g=(.31, .38, .285), bl=-.05, bs=1.02, gr=.128, aral=.138, iris=[(0, '#0b7f9c'), (.5, '#22c0c8'), (1, '#b4ffe6')], percem='yamuk', can=True, pf=.125)
TOPAK = Koyun('topak', ('#d8d4ff', '#f3f1ff'), '#3f3560', g=(.47, .53, .43), bl=.06, bs=1.08, gr=.092, aral=.12, iris='kahve', percem='kabarik', pf=.165)
SIRIK = Koyun('sirik', ('#bfe3f5', '#e6f7ff'), '#38406b', g=(.32, .42, .30), bl=.26, bs=.94, gr=.10, aral=.115, iris='amber', percem='topuz', pf=.125)
MINIK = Koyun('minik', ('#ffcfe0', '#ffeaf1'), '#5a3a5c', g=(.33, .40, .30), bl=-.02, bs=.98, gr=.10, aral=.13, iris='kahve', percem='duz')
SURU = [PITIR, TOPAK, SIRIK, MINIK]; AY = Ay()
