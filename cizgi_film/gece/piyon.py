"""PIYON - sirasinin en minigi, tahtanin ucundaki kocaman taca gitmek ister; tac ona buyuk gelir, cunku iki kisiliktir.
PLANLAR (24 fps, 624 kare)
 1   1-64   Minik piyon iki iri piyonun arasina sikismis; POP! one firlar. Tacin isigi gozune vurur. Buyukler tepeden bakip kikirdar. (alcak, onden)
 2  65-112  Arkasindan: tahtanin ucunda parlayan tac. Petrol mavisi devler gumm-gumm yan yana gelip yolu kapatir. (alcak, uzun derinlik)
 3 113-188  At gokten iner, yolu keser, burun kivirir. Ziplayinca Piyon ALTINDAN gecer; at saskin saskin arar. (yandan)
 4 189-256  Kale gumbur gumbur gelir; her vurusta Piyon biraz daha havaya sicrar, ucuncude mazgalin icine duser. (yandan, yukari tilt)
 5 257-300  Kale farkinda degil, mirildanarak tasir. Fil gorur; Piyon "sssst" yapar; fil goz kirpar. (tepe hizasi)
 6 301-392  Uca bir kala karsi rengin minigiyle burun buruna: ikisi de ayni yana, ikisi de obur yana... kikirdarlar. (ikili)
 7 393-440  Birlikte kursuye varirlar. Tek tac! Mavi minik "sen tak!" diye iter. (kursu)
 8 441-512  Tac iner... gozunun ustune SLUP. Kaldirir, gene duser. Arkadasini gorur: fikir! (yakin)
 9 513-568  Mavi minik yanina ziplar, tac ikisine TAM oturur. (cok yakin)
10 569-624  Iki rengin devleri birlikte ziplar, minikler koridor dansini yapar. (genis)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
from scipy.ndimage import gaussian_filter1d
KARE = 624
KESME = (64, 112, 188, 256, 300, 392, 440, 512, 568)
POZ = [(1, 1.), (256, 1.), (257, 1.08), (300, 1.08), (301, 1.)]
KAPAK = 556

# ================================================================ MODELLER
def torna(ad, prof, mat, parent=None, n=72, m=110, yum_=1.7):
    """kosesi yumusatilmis donel govde: profil [(r, z), ...] asagidan yukari"""
    p = np.array(prof, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; t = np.linspace(0, d[-1], m); q = np.stack([np.interp(t, d, p[:, i]) for i in (0, 1)], 1); s = gaussian_filter1d(q, yum_, axis=0, mode='nearest'); s[0], s[-1] = q[0], q[-1]; s[:, 0] = np.maximum(s[:, 0], .002); s[0, 0] = max(s[0, 0], .002)
    return donel(ad, s, mat, parent, n)
def top_(R, z, a0, n=9): return [(R*cs(a), z+R*sn(a)) for a in np.linspace(a0, pi/2, n)]
def tasm(ad, H, govde, sus, bant, ic=None, rough=.32):
    """lake tas malzemesi: z yuksekligine gore renk bantlari (govde bukulse de bantlar yerinde kalir)"""
    m, n, o = newmat(ad); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]); v = n.math('DIVIDE', s.outputs[2], H); st = [(0, govde)]; e = .004
    for a, b, *c in bant: r = c[0] if c else sus; st += [(max(.0001, a/H-e), govde), (a/H, r), (b/H, r), (min(1., b/H+e), govde)]
    c = n.ramp(v, st)
    if ic: g = n('ShaderNodeVectorMath', dict(operation='DISTANCE'), i0=tc.outputs[3], i1=ic[0]); x = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(x, 0, n.ramp(g.outputs[1], [(ic[1]-.02, '#ffffff'), (ic[1]+.02, '#000000')])); n.set(x, 6, c); n.set(x, 7, lin(ic[2])); c = x.outputs[2]
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=c); n.set(b, 'Coat Weight', .55); n.set(b, 'Coat Roughness', .18); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .05); n.set(o, 0, b.outputs[0]); return m
KREM, ALTIN, PET, AKU = '#ffe2ad', '#f7a81c', '#0c7f9c', '#4fe0d2'
def tak_kol(k): return dict(kol=(.21, .47), kolr=.043, elr=.088, kolm=k, elm=k)
def minik(ad, renk, yaka, taban, iris, kapak, kasr, kol):
    pr = [(0, 0), (.42, 0), (.44, .04), (.44, .10), (.37, .15), (.29, .24), (.24, .36), (.24, .45), (.385, .47), (.42, .515), (.385, .56), (.26, .58)]+top_(.40, .93, -.95)
    m = tasm(ad+'m', 1.33, renk, yaka, [(.03, .115, taban), (.462, .57)]); return Karakter(ad, torna(ad+'g', pr, m), yuz=(0, .965), aral=.165, gr=.135, agz=.235, agw=.085, iris=iris, kapak=kapak, kasr=kasr, **tak_kol(pbr(ad+'k', kol, .35, Coat_Weight=.5, Emission_Color=kol, Emission_Strength=.05)))
def iripiyon(ad, iris='kahve'):
    pr = [(0, 0), (.62, 0), (.66, .06), (.66, .20), (.52, .28), (.42, .5), (.37, .85), (.38, 1.0), (.56, 1.04), (.60, 1.11), (.56, 1.18), (.36, 1.21)]+top_(.50, 1.62, -.95)
    m = tasm(ad+'m', 2.12, KREM, ALTIN, [(.05, .20), (1.02, 1.20)]); return Karakter(ad, torna(ad+'g', pr, m), yuz=(0, 1.67), aral=.19, gr=.125, agz=.27, agw=.11, iris=iris, kapak='#f2c987', kasr='#8a5414')
class Kale(Karakter):
    """tepesi oyuk kale: tepe tabani z=TZ_ (icine minik sigar)"""
    TZ_ = 2.02
    def __init__(s, ad='kale', govde=PET, sus=AKU, kapak='#0a6c86', kasr='#04303f', iris='amber'):
        pr = [(0, 0), (.80, 0), (.85, .06), (.85, .24), (.70, .33), (.62, .50), (.60, 1.2), (.61, 1.85), (.66, 1.98), (.82, 2.10), (.85, 2.18), (.85, 2.46), (.83, 2.50), (.62, 2.50), (.59, 2.46), (.58, 2.06), (.55, 2.02), (0, 2.02)]
        m = tasm(ad+'m', 2.5, govde, sus, [(.05, .24), (2.13, 2.26)]); super().__init__(ad, torna(ad+'g', pr, m, m=170), yuz=(0, 1.50), aral=.215, gr=.15, agz=.37, agw=.15, iris=iris, kapak=kapak, kasr=kasr, boy=2.5)
        dm = pbr(ad+'d', govde, .32, Coat_Weight=.55, Emission_Color=govde, Emission_Strength=.05)
        for i in range(7): a = -pi/2+(i+.5)*TAU/7; b = blok('dis', (.725*cs(a), .725*sn(a), 2.63), (.125, .20, .20), dm, None, .06); b.rotation_euler = (0, 0, a); s.tak(b, False)
def cizgi_fil(ad='fil', govde=PET, sus=AKU):
    pr = [(0, 0), (.66, 0), (.70, .06), (.70, .22), (.56, .31), (.42, .58), (.34, 1.2), (.33, 1.75), (.52, 1.81), (.56, 1.88), (.52, 1.95), (.40, 2.0), (.50, 2.22), (.555, 2.5), (.52, 2.8), (.40, 3.10), (.22, 3.34), (.09, 3.44)]+[(.115*cs(a), 3.54+.115*sn(a)) for a in np.linspace(-.7, pi/2, 7)]
    m = tasm(ad+'m', 3.66, govde, sus, [(.05, .22), (1.80, 1.96), (3.42, 3.66)]); k = Karakter(ad, torna(ad+'g', pr, m, m=170), yuz=(0, 2.56), aral=.19, gr=.13, agz=.29, agw=.11, iris='mor', kapak='#0a6c86', kasr='#04303f')
    q = tube('yarik', [(x, k.yuzey(x, z)+.004, z) for x, z in ((.10, 3.18), (.16, 3.10), (.22, 3.01), (.28, 2.92))], .030, pbr('yarikm', AKU, .4, Emission_Color=AKU, Emission_Strength=.1), None); k.tak(q, True); return k
class At(Karakter):
    """tombul oyuncak at"""
    def __init__(s, ad='at', govde=PET, sus=AKU):
        def g(P):
            t = np.minimum(np.minimum(silindir(P, (0, 0, .12), .76, .12, .07), silindir(P, (0, 0, .30), .58, .10, .08)), 9)
            b = smin(cone(P, (0, .06, .45), (0, .10, 1.15), .50, .42), cone(P, (0, .10, 1.15), (0, .02, 1.95), .42, .40), .15); h = smin(b, ell(P, (0, -.06, 2.02), (.47, .44, .42)), .12); h = smin(h, ell(P, (0, -.44, 1.68), (.36, .37, .27)), .10)
            for k in (-1, 1): h = smin(h, cone(P, (k*.27, .03, 2.34), (k*.37, .0, 2.60), .15, .085), .06)
            return smin(t, h, .10)
        m = tasm(ad+'m', 2.7, govde, sus, [(.03, .19)], ic=((0, -.60, 1.66), .34, '#7fdde0')); super().__init__(ad, sdf(ad+'g', g, (-.9, -.9, -.05), (.9, .9, 2.8), .036, m), yuz=(0, 2.06), aral=.215, gr=.145, agz=.44, agw=.13, iris='yesil', kapak='#0a6c86', kasr='#04303f', yanak=False)
        ym = pbr(ad+'y', sus, .5, Coat_Weight=.3, Emission_Color=sus, Emission_Strength=.08); C, R = [], []
        for i, u in enumerate(np.linspace(0, 1, 9)): C.append((0, .47-.06*u-.36*max(0, u-.62)*2.2, .95+1.62*u-.10*max(0, u-.8)*5)); R.append(.17+.05*sn(u*pi))
        C += [(-.02, -.14, 2.56), (.07, -.31, 2.50), (-.07, -.40, 2.42), (.04, -.46, 2.33)]; R += [.19, .17, .13, .09]; s.tak(puffs(ad+'yele', np.array(C), np.array(R), .04, ym), False)
        bd = pbr('burdel', '#04303f', .6); [s.tak(sphere('bd', .035, bd, None, (k*.12, s.yuzey(k*.12, 1.80)-.002, 1.80), 14, (1, .4, 1.25))) for k in (-1, 1)]
        for k in (-1, 1): q = sphere('yanA', .075, m_yanak, None, (k*.375, s.yuzey(k*.375, 1.86)-.002, 1.86), 20, (1, .25, .7)); nr = s.normal(k*.375, 1.86); q.rotation_euler = (0, 0, math.atan2(nr[0], -nr[1])); s.tak(q)
def vezir(ad='vezir', govde=KREM, sus=ALTIN):
    pr = [(0, 0), (.70, 0), (.74, .06), (.74, .24), (.60, .33), (.44, .62), (.36, 1.3), (.35, 1.75), (.56, 1.82), (.60, 1.90), (.56, 1.98), (.44, 2.03), (.50, 2.3), (.54, 2.62), (.58, 2.9), (.66, 3.10), (.67, 3.17), (.60, 3.18), (.46, 3.08), (.0, 3.12)]
    k = Karakter(ad, torna(ad+'g', pr, tasm(ad+'m', 3.2, govde, sus, [(.05, .24), (1.81, 1.99), (3.03, 3.2)]), m=170), yuz=(0, 2.56), aral=.185, gr=.13, agz=.29, agw=.10, iris='mor', kapak='#e9a4b4', kasr='#8a5414', boy=3.2)
    b = pbr(ad+'t', sus, .3, Coat_Weight=.6, Emission_Color=sus, Emission_Strength=.06); [k.tak(sphere('vt', .095, b, None, (.60*cs(a), .60*sn(a), 3.24), 18), False) for a in np.linspace(0, TAU, 9, False)-pi/2]; k.tak(sphere('vt', .17, b, None, (0, 0, 3.26), 24), False); return k
def sah(ad='sah', govde=KREM, sus=ALTIN):
    pr = [(0, 0), (.76, 0), (.80, .06), (.80, .26), (.66, .35), (.52, .66), (.44, 1.3), (.43, 1.85), (.64, 1.92), (.68, 2.0), (.64, 2.09), (.52, 2.14), (.56, 2.4), (.62, 2.8), (.70, 3.12), (.71, 3.20), (.66, 3.26), (.45, 3.36), (.20, 3.46), (0, 3.47)]
    k = Karakter(ad, torna(ad+'g', pr, tasm(ad+'m', 3.47, govde, sus, [(.05, .26), (1.91, 2.10), (3.10, 3.28)]), m=170), yuz=(0, 2.74), aral=.20, gr=.125, agz=.40, agw=.11, iris='mavi', kapak='#f2c987', kasr='#8a5414', boy=3.47)
    b = pbr(ad+'t', sus, .3, Coat_Weight=.6, Emission_Color=sus, Emission_Strength=.06); k.tak(sphere('st', .15, b, None, (0, 0, 3.58), 24), False); bm = pbr('biyik', '#c07a22', .6)
    for q in (-1, 1): X = np.linspace(.0, .30, 10); k.tak(tube('biyik', [(q*x, k.yuzey(q*x, 2.52)-.02, 2.525-.10*sn(x/.30*pi*.9)+.10*(x/.3)**3) for x in X], .055*np.sin(np.linspace(.6, pi-.12, 10))**.7, bm, None))
    return k
class Tac:
    """altin tac: ic yaricap .56, taban z=0. taslar iki takimin rengi. t(konum, egim, donme, olcek)"""
    def __init__(s, R=.56, h=.26, sivri=.24, n=7):
        s.g = empty('tac'); m = pbr('tacm', '#ffb71f', .22, Metallic=.35, Coat_Weight=.8, Emission_Color='#ffb02a', Emission_Strength=.22); na = n*24; A = np.linspace(0, TAU, na, False)-pi/2; ph = (A+pi/2)*n/TAU; w = np.abs((ph % 1)-.5)*2; top = h+sivri*w**1.35; v = []; k = 9; fl = lambda z: R+.10*z
        for i in range(k): z = top*(i/(k-1)); v += list(np.c_[(fl(z)+.075)*np.cos(A), (fl(z)+.075)*np.sin(A), z])
        for i in range(k)[::-1]: z = top*(i/(k-1)); v += list(np.c_[fl(z)*np.cos(A), fl(z)*np.sin(A), z])
        K = 2*k; mesh('tacg', v, [(i*na+j, i*na+(j+1) % na, ((i+1) % K)*na+(j+1) % na, ((i+1) % K)*na+j) for i in range(K) for j in range(na)], m, s.g)
        for z, r in ((.015, .030), (h*.80, .020)): c = np.linspace(0, TAU, 60, False); tube('tach', np.c_[(fl(z)+.075)*np.cos(c), (fl(z)+.075)*np.sin(c), 0*c+z], r, m, s.g, True)
        T = [pbr('tas%d' % i, c, .15, Coat_Weight=1., Emission_Color=c, Emission_Strength=.25) for i, c in enumerate(('#ff5a5f', '#19c3c9'))]
        for i in range(n): a = -pi/2+i*TAU/n; r = fl(h+sivri)+.0375; sphere('tacb', .062, m, s.g, (r*cs(a), r*sn(a), h+sivri+.03), 18); a += pi/n; q = sphere('tact', .058, T[i % 2], s.g, ((fl(.1)+.078)*cs(a), (fl(.1)+.078)*sn(a), .10), 18, (.5, 1, 1)); q.rotation_euler = (0, 0, a)
        s.isik = lamba('taci', '#ffc65a', .3, 0); s.p = [sphere('pir', .035, glow('pirm', '#fff0b0', 2.), None, seg=10) for _ in range(9)]
    def __call__(s, p, egim=(0, 0), don=0., sc=1., en=1., guc=14., pir=0., f=0): s.g.location = p; s.g.rotation_euler = (egim[0], egim[1], don); s.g.scale = (sc*en, sc, sc); show(s.g, True); s.isik.location = Vector(p)+Vector((0, -.75, .5)); s.isik.data.energy = guc; show([s.isik], guc > 0); show(s.p, pir > 0); [(setattr(o, 'location', Vector(p)+Vector((sc*(.95+.12*sn(i*3+f*.05))*cs(i*TAU/9+f*.035), sc*.9*sn(i*TAU/9+f*.035), sc*(.25+.42*sn(i*2.1+f*.06))))), setattr(o, 'scale', (max(.02, pir*sc*(.45+.55*sn(f*.23+i*2.2))),)*3)) for i, o in enumerate(s.p)]
    def gizle(s): show(s.g, False); show(s.p+[s.isik], False)
# ---------------------------------------------------------------- tahta dunyasi
KA = 1.7      # kare boyu
def tahta(nx=5, ny=(-4, 9)):
    """parlak kareler; (0,0) bir karenin ortasi. ustu z=0"""
    ms = [pbr('kr%d' % i, c, .20, Coat_Weight=.5, Coat_Roughness=.08) for i, c in enumerate(('#7d3c93', '#ffb8a6'))]; b = [blok('kare', (0, 0, -99), (KA/2-.012, KA/2-.012, .14), m, None, .045) for m in ms]; show(b, False)
    for i in range(-nx, nx+1):
        for j in range(*ny): q = kopya(b[(i+j) % 2]); q.location = (i*KA, j*KA, -.14); q.hide_render = False
    ym = (ny[0]+ny[1]-1)/2*KA; L, B = (nx+.5)*KA, (ny[1]-ny[0])/2*KA; blok('alt', (0, ym, -.32), (L+.1, B+.1, .20), pbr('altm', '#4a1f63', .6)); km = pbr('kenar', '#f7a81c', .3, Coat_Weight=.6)
    for x in (-1, 1): blok('ken', (x*(L+.22), ym, -.12), (.2, B+.42, .24), km, None, .10)
    for y in (-1, 1): blok('ken', (0, ym+y*(B+.22), -.12), (L+.42, .2, .24), km, None, .10)
    mesh('masa', [(-90, -60, -.6), (90, -60, -.6), (90, 120, -.6), (-90, 120, -.6)], [(0, 1, 2, 3)], pbr('masam', '#f58f86', .9))
    gok('gokp', [(0, '#ff9d7a'), (.05, '#ff8f80'), (.20, '#e5609a'), (.45, '#8b45b8'), (1, '#4a2a90')], '#ffffff', 0, .85)
def isikp(c=(0, 0, 1), **k):
    bpy.data.objects['gunes'].data.angle = .22; isik(c, **{**dict(gunes=1.7, gr='#ffe3bd', gyon=(-.75, -.75, 1.15), key=130, kr='#ffe0b8', fill=55, fr='#ffc4e0', rim=260, rr='#ffb0d8', amb=.62, ar='#ffd9e6'), **k})
def yol(f, p0, *hops):
    """ardisik ziplama: (kalkis, sure, (x, y, z), yukseklik) -> konum, ezilme"""
    p, ez = Vector(p0), 0.
    for f0, su, q, h in hops:
        t = (f-f0)/su; zz, e = zipla(f, f0, su, h)
        if t <= 0: return p, max(-.21, ez+e*(f > f0-6))
        if t < 1: r = p.lerp(Vector(q), t); r.z += zz; return r, e
        p, ez = Vector(q), e
    return p, ez

class Kursu:
    """yuvarlak altin-mercan kursu; ustu z=.45"""
    def __init__(s): s.g = empty('kursu'); a, b = pbr('kua', '#f7a81c', .3, Coat_Weight=.6), pbr('kub', '#ff6a6a', .55, Sheen_Weight=.4); torna('ku1', [(0, 0), (1.10, 0), (1.14, .05), (1.14, .17), (1.10, .21), (0, .21)], a, s.g); torna('ku2', [(0, .2), (.96, .2), (.99, .24), (.99, .40), (.96, .44), (0, .44)], pbr('kuc', '#fff0d2', .3, Coat_Weight=.5), s.g); torna('ku3', [(0, .43), (.90, .43), (.92, .45), (0, .45)], b, s.g)
    def __call__(s, p=None): show(s.g, p is not None); s.g.location = p or (0, 0, 0)

# ==== FILM
if __name__ == '__main__':
    tahta(); PI = minik('piyon', '#ffd073', '#ff5a5f', '#ff9a3c', 'kahve', '#ffc766', '#a8521a', '#ffd27a'); MA = minik('mavis', '#29bdca', '#ffd23e', '#0c7f9c', 'mor', '#1fa3b3', '#075266', '#25b3c1')
    I1, I2 = iripiyon('iri1'), iripiyon('iri2', 'yesil'); KL, FI, AT, VZ, SH = Kale(), cizgi_fil(), At(), vezir(), sah(); TC = Tac(); KU = Kursu()
    HER = [PI, MA, I1, I2, KL, FI, AT, VZ, SH]; TZ = [Toz(12, '#ffc2c4', .10), Toz(12, '#ffc2c4', .10), Toz(12, '#ffc2c4', .10)]
    KF = [Sacil(15, pbr('kf%d' % i, c, .5, Emission_Color=c, Emission_Strength=.15), .075) for i, c in enumerate(('#ffd23e', '#4fe0d2', '#ff5a5f', '#ffe9c4'))]
    for s_ in KF:
        for o in s_.o: o.scale = (1, .25, .7)
        s_.b = [(1, .25, .7)]*len(s_.o)
KL_, KR_ = (-.44, -.20, .36), (.44, -.20, .36)      # rahat kollar
YL, YR = (-.60, -.18, .92), (.60, -.18, .92)          # kollar yukarida
def kol(f, *k): return [kv(f, *[(a, q[i]) for a, *q in k]) for i in (0, 1)]
def pose(f):
    sh = 1+sum(f > c for c in KESME); n = .012*sn(f*.17); n2 = .012*sn(f*.15+2); kp = kirp(f, 24, 49, 72, 120, 147, 200, 262, 274, 313, 347, 399, 427, 445, 500, 520, 585, 606); kp2 = kirp(f, 30, 143, 268, 318, 347, 364, 404, 421, 448, 497, 533, 590, 611); kb = kirp(f, 20, 38, 61, 99, 150, 183, 207, 288, 330, 372, 410, 430, 581, 600)
    GOR = {1: (PI, I1, I2, VZ, SH), 2: (PI, KL, AT, FI), 3: (PI, AT, SH, I1), 4: (PI, KL, VZ, I2), 5: (PI, KL, FI, SH, I1, AT), 6: (PI, MA, KL, AT), 7: (PI, MA, KL, VZ, AT, SH), 8: (PI, MA, KL, VZ, FI, I1), 9: (PI, MA, KL, VZ, FI, I1), 10: (PI, MA, KL, AT, VZ, SH, FI)}[sh]
    for k in HER: k.goster() if k in GOR else k.gizle()
    TC.gizle(); KU(); [t(f, -99) for t in TZ]; [k(f, -99) for k in KF]; isikp()
    if sh == 1:
        # --- sikisik: iki irinin arasi
        p, ez = yol(f, (0, .60, 0), (9, 10, (0, -.75, 0), .62), (54, 9, (0, -1.35, 0), .30)); s0 = 1-yum(f, 8, 11); it = s0*sn(f*1.7); y = yum(f, 27, 33)
        L, R = kol(f, (1, (-.50, -.42, .62), (.50, -.42, .62)), (9, (-.50, -.40, .55), (.50, -.40, .55)), (13, YL, YR), (20, (-.58, -.1, .50), (.58, -.1, .50)), (28, KL_, KR_), (36, (-.13, -.42, .42), (.13, -.42, .42)), (48, (-.13, -.42, .42), (.13, -.42, .42)), (54, KL_, KR_), (58, YL, YR), (64, YL, YR))
        if s0 > .5: L.z += .12*sn(f*2.1); R.z -= .12*sn(f*2.1)
        PI.pose(p, yan=.10*it, ez=ez+.26*s0+n, L=L, R=R, lid=max(kp, s0*(.5+.5*(f % 6 < 3))*(f < 9)), mutlu=False, gx=k_(f, (19, 0), (23, .5), (27, 0)), gz=k_(f, (12, 0), (26, .1), (30, .45)), pup=k_(f, (10, .45), (26, .48), (33, .70)), mo=k_(f, (1, .55), (8, .75), (12, 1.0), (20, .25), (27, .1), (32, .75), (42, .55), (50, .9)), mc=k_(f, (1, -.5), (9, -.2), (13, 1), (20, .3), (30, .4), (40, 1)), mw=k_(f, (1, 1), (26, .8), (32, .7), (44, 1.1)), dis=(f < 9)*.8, kas=k_(f, (1, -.5), (9, .3), (30, .5), (46, -.3)), kasy=k_(f, (8, 0), (12, .9), (22, .4), (31, 1.1), (50, .4)))
        TZ[0](f, 19, (0, -.75, .01), .55, 12); ac = .5+.5*s0; gul = yum(f, 38, 42)
        for k, q, ph in ((I1, -1, 0), (I2, 1, 1.4)): sal = .16*yay(f, 9, 1., .7, .13)*q; k.pose((q*(.96+.04*yum(f, 8, 12)), .62, 0), yaw=-q*.14, yan=q*.05*s0+.02*it-sal*.35, ez=n2+.045*gul*sn(f*1.05+ph), gx=-q*.6, gz=k_(f, (1, -.2), (12, -.5), (30, -.75)), lid=max(kb, .30*(f > 20), gul*.0), kasy=k_(f, (8, .1), (11, .9), (24, .3)), kas=-.3*s0, mo=k_(f, (1, 0), (8, 0), (11, .45), (20, 0), (38, 0), (42, .55)), mc=k_(f, (1, -.6), (9, -.2), (24, .2), (40, 1)), mw=k_(f, (11, .6), (22, .8), (40, 1.1)))
        for k, q in ((VZ, -1), (SH, 1)): k.pose((q*1.12, 2.7, 0), yaw=-q*.12, ez=n+.03*gul*sn(f*1.05+q), gx=-q*.4, gz=k_(f, (8, .1), (18, -.8)), lid=max(kb, .42), kasy=.3, mc=k_(f, (12, 0), (40, .8)))
        TC.isik.hide_render = not y > 0; TC.isik.location = (0, -3.4, 1.9); TC.isik.data.energy = 26*y
        camera((0, -7.6, .80+.05*yum(f, 1, 40)), (0, 0, 1.38-.10*yum(f, 20, 60)), 33-2.*yum(f, 20, 60), 6.9, 3.)
    elif sh == 2:
        # --- tacin yolu kapanir
        KU((.15, 7.6, 0)); TC((.15, 7.6, 1.15+.08*sn(f*.12)), don=f*.02, sc=1.45, guc=40, pir=1.6, f=f); g1, g2, g3 = 84, 92, 100
        p, ez = yol(f, (-.42, -.55, 0), (68, 8, (-.42, -.55, 0), .28), (g1, 6, (-.42, -.55, 0), .10), (g2, 6, (-.42, -.55, 0), .13), (g3, 6, (-.42, -.55, 0), .16))
        L, R = kol(f, (65, KL_, KR_), (69, YL, YR), (80, YL, YR), (86, KL_, KR_), (104, (-.18, -.40, .55), (.18, -.40, .55))); don = yum(f, 102, 108)
        PI.pose(p, yaw=pi-.45-1.95*don, ez=ez+n-.10*yum(f, 90, 106), L=L, R=R, lid=kp, gx=.35*don, gz=.05, pup=.36, mo=.45*don, mc=-.6, mw=1.05, dis=.9*don, kas=1., kasy=.7)
        q, e = yol(f, (-3.6, 3.5, 0), (74, 10, (-1.02, 3.5, 0), .7)); KL.pose(q, yaw=.15, ez=e*.6+n2, gx=.1, gz=-.35, kas=-.8, lid=.12, mc=-.5)
        q, e = yol(f, (1.05, 3.5, 7), (78, 14, (1.05, 3.5, 0), .3)); AT.pose(q, yaw=-.15, ez=e*.6+n, gx=-.1, gz=-.4, kas=-.9, lid=.15, mc=-.6)
        q, e = yol(f, (.02, 4.5, 8), (86, 14, (.02, 4.5, 0), .3)); FI.pose(q, ez=e*.6+n2, gz=-.5, kas=-.9, lid=.12, mc=-.6)
        TZ[0](f, g1, (-1.02, 3.0, 0), 1.1, 14); TZ[1](f, g2, (1.05, 3.0, 0), 1.1, 14)
        camera(Vector((.30, -5.8, 1.62))+sars(f, g1, .03, 3)+sars(f, g2, .035, 3)+sars(f, g3, .04, 3), (0, 1.5, 1.42), 34, k_(f, (76, 9.), (90, 9.), (103, 5.3)), 2.8)
    elif sh == 3:
        # --- at
        v0 = 133; gc = ur(f, 166, 175)
        p, ez = yol(f, (-1.45, 0, 0), (112, 9, (-.72, 0, 0), .35), (v0, 9, (-.72, 0, 0), .42), (166, 10, (.74, -.10, 0), .05), (178, 5, (.74, -.10, 0), .12), (183, 9, (2.0, -.15, 0), .30))
        L, R = kol(f, (113, YL, YR), (123, KL_, KR_), (v0, KL_, KR_), (136, YL, YR), (145, (-.16, -.42, .46), (.16, -.42, .46)), (164, (-.16, -.42, .46), (.16, -.42, .46)), (168, (-.55, .15, .40), (.40, -.4, .40)), (176, KL_, KR_), (179, (-.44, -.2, .36), (.05, -.50, .70)), (182, (-.44, -.2, .36), (.05, -.50, .70)), (185, YL, YR))
        AT_ = yol(f, (.58, .12, 7), (120, 13, (.58, .12, 0), .2), (162, 15, (-.62, .12, 0), 1.75)); go = ur(f, 124, 133)
        PI.pose(p, yaw=k_(f, (113, .75), (133, .55), (163, .5), (167, 1.0), (176, .5), (179, -.35), (182, -.35), (185, .9)), ez=ez+n-.22*sn(pi*gc)-.05*yum(f, 140, 150)*(1-yum(f, 164, 168)), egil=.10*sn(pi*gc), L=L, R=R, lid=max(kp, .9*(f > 181)*0), gx=k_(f, (113, .2), (134, .6), (165, .5), (176, 0), (179, -.7), (182, -.7), (186, .3)), gz=k_(f, (113, 0), (122, .2), (127, .9), (165, .9), (170, .2), (182, .45)), pup=k_(f, (113, .6), (124, .6), (134, .34), (150, .45), (162, .5), (176, .58)), mo=k_(f, (113, .7), (124, .4), (134, .9), (142, .25), (158, .15), (166, .7), (174, .6), (180, 0)), mc=k_(f, (113, 1), (126, 0), (145, -.6), (160, -.3), (166, .6), (180, 1)), mw=k_(f, (124, .9), (134, .7), (160, .7), (166, 1)), kas=k_(f, (124, 0), (134, 1.2), (160, .8), (166, -.4), (180, 0)), kasy=k_(f, (124, .3), (134, 1.2), (160, .4), (180, .8)))
        q, e = AT_; ar = f > 177; bak = k_(f, (178, 0), (181, -.9), (184, -.9), (187, .8))
        AT.pose(q, yaw=k_(f, (133, -.45), (162, -.45), (170, -.1), (177, .25), (181, .05), (184, .05), (187, .45)) , egil=.10*yum(f, 138, 144)*(1-yum(f, 156, 160)), ez=(e if f > 133 else 0)*(1. if f > 150 else .8)+n2, gx=k_(f, (133, -.5), (160, -.5), (172, .0), (178, .1), (181, -.8), (184, -.8), (187, .7)), gz=k_(f, (133, -.8), (160, -.9), (164, .3), (174, -.6), (180, -.7)), lid=max(kb, k_(f, (134, 0), (140, .42), (157, .42), (161, .1))), kas=k_(f, (133, -.8), (158, -.8), (164, -.3), (178, .6)), kasy=k_(f, (158, 0), (178, .9)), mo=k_(f, (142, 0), (145, .35), (149, 0), (152, .3), (156, 0), (176, 0), (180, .35)), mc=k_(f, (133, .3), (158, .7), (176, .3), (180, -.4)), mw=k_(f, (160, 1.1), (180, .6)), pup=k_(f, (170, .5), (180, .32)))
        TZ[0](f, 133, (.55, -.35, .01), 1., 14); TZ[1](f, 177, (-.6, -.35, .01), .9, 14); TZ[2](f, 168, (-.62, -.1, .01), .45, 12)
        SH.pose((.15, 8., 0), yaw=.0, ez=n, lid=kb); I1.pose((1.75, 6.6, 0), yaw=-.1, ez=n2, lid=kb)
        camera(Vector((-.10, -8.0, 1.25))+sars(f, 133, .06, 4)+sars(f, 177, .045, 4), (0, 0, 1.62+.42*yum(f, 158, 168)*(1-yum(f, 172, 180))), 33, fst=3.2)
    elif sh == 4:
        # --- kale
        a, b, c = 198, 212, 229; u = ur(f, c, c+20); X = -.86
        p, ez = yol(f, (-1.85, 0, 0), (186, 11, (X, 0, 0), .32), (a+1, 8, (X, 0, 0), .28), (b, 12, (X, 0, 0), .85))
        if u > 0: g = min(1, u/.80)**1.7; p = Vector((X+(.62-X)*g, 0, 2.02*u+4*2.55*u*(1-u))); ez = .16*(1-u) if u < 1 else -.24*soner(f, c+20, 4)*cs(.8*(f-c-20)); p.z += .24*yum(f, c+22, c+26)
        L, R = kol(f, (189, KL_, KR_), (a-2, KL_, KR_), (a+3, YL, YR), (a+9, KL_, KR_), (b+2, YL, YR), (b+13, (-.16, -.42, .46), (.16, -.42, .46)), (c, KL_, KR_), (c+4, YL, YR), (c+17, YL, YR), (c+22, (-.40, -.42, .74), (.40, -.42, .74)))
        if 0 < u < 1: L.z += .14*sn(f*1.9); R.z -= .14*sn(f*1.9)
        PI.pose(p, yaw=k_(f, (189, .7), (c, .6), (c+8, .1), (c+20, 0)), yan=.16*sn(f*.55)*sn(pi*u), ez=ez+n+.012*sn(f*2.7)*(f < a+16), L=L, R=R, lid=kp, gx=k_(f, (189, .7), (c, .7), (c+8, 0)), gz=k_(f, (189, .3), (b, .6), (c, .5), (c+4, -.3), (c+18, -.4), (c+24, -.2)), pup=k_(f, (189, .5), (a, .34), (c+20, .34), (c+25, .55)), mo=k_(f, (189, 0), (a, .5), (a+10, .2), (b, .8), (b+13, .3), (c, .6), (c+4, 1.15), (c+17, 1.0), (c+22, 0)), mc=k_(f, (189, -.2), (b, -.4), (c, -.4), (c+17, .1), (c+24, .9)), mw=k_(f, (189, .8), (c, .8), (c+4, .95)), kas=k_(f, (189, .6), (c+18, 1.1), (c+24, .1)), kasy=k_(f, (189, .4), (a, 1), (c+20, 1.1), (c+27, .5)))
        q, e = yol(f, (3.4, .02, 0), (188, 10, (2.15, .02, 0), .35), (202, 10, (1.45, .02, 0), .5), (218, 11, (.62, .02, 0), .75))
        KL.pose(q, yaw=k_(f, (189, -.40), (c, -.35), (c+10, -.25), (c+16, .1), (c+20, 0)), ez=e*.8+n2, gx=k_(f, (189, -.7), (c+4, -.8), (c+9, -.8), (c+13, .7), (c+17, .7), (c+22, 0)), gz=k_(f, (189, -.6), (c+16, -.7), (c+22, .95)), kas=k_(f, (189, -1), (c+2, -1), (c+9, .5)), kasy=k_(f, (c+2, 0), (c+9, .8), (c+21, 1.1)), lid=kb, mo=k_(f, (189, .5), (c+3, .6), (c+7, .2), (c+12, 0), (c+20, .0), (c+23, .3)), mc=k_(f, (189, .2), (c+3, .4), (c+9, -.5)), mw=k_(f, (189, 1.1), (c+8, .7)), dis=.8*(f < c+6), pup=k_(f, (c+3, .5), (c+9, .36)))
        TZ[0](f, a, (1.75, -.5, .01), 1., 13); TZ[1](f, b, (1.1, -.6, .01), 1.1, 14); TZ[2](f, c, (.45, -.6, .01), 1.35, 15)
        VZ.pose((.35, 7.8, 0), yaw=.0, ez=n, lid=max(kb, .2)); I2.pose((1.9, 6.6, 0), yaw=-.1, ez=n2, lid=kb)
        t = yum(f, c-1, c+13); camera(Vector((-1.5+1.2*t, -8.2, 1.3+.9*t))+sars(f, a, .04, 4)+sars(f, b, .06, 4)+sars(f, c, .08, 4), (0+.12*t, 0, 1.55+.75*t+.45*yum(f, c+2, c+10)*(1-yum(f, c+12, c+22))), 34, fst=3.2)
    elif sh == 5:
        # --- kalenin tepesinde
        x = .14*(f-257); z = .06*abs(sn(f*.42)); rx = 2.7-1.38*yum(f, 260, 272)+2.2*yum(f, 296, 306)
        KL.pose((x, 0, z), yaw=.12, yan=.018*sn(f*.42), ez=n, gx=.5, gz=.1, lid=max(kb, .12), mo=.22+.18*max(0, sn(f*.5)), mw=.6, mc=.3, kasy=.6)
        L, R = kol(f, (257, (-.42, -.40, .66), (.42, -.40, .66)), (277, (-.42, -.40, .66), (.42, -.40, .66)), (281, (-.42, -.40, .66), (.05, -.56, .74)), (292, (-.42, -.40, .66), (.05, -.56, .74)), (297, (-.42, -.40, .66), (.42, -.40, .66)))
        PI.pose(Vector((x, 0, z+2.26)), yaw=k_(f, (257, .2), (268, .1), (274, .5), (292, .45), (299, .1)), ez=n-.10*yum(f, 273, 277)*(1-yum(f, 279, 283))+.03*sn(f*.42), L=L, R=R, lid=max(kp, .5*yum(f, 282, 285)*(1-yum(f, 288, 291))), gx=k_(f, (257, .1), (262, -.3), (268, .4), (274, .85), (292, .85), (298, 0)), gz=k_(f, (257, .2), (274, .1), (290, .1), (299, .2)), pup=k_(f, (257, .58), (272, .58), (276, .34), (282, .45), (294, .6)), mo=k_(f, (257, .5), (270, .5), (275, .3), (280, .16), (291, .16), (295, .6)), mc=k_(f, (257, 1), (271, 1), (275, -.5), (280, 0), (290, 0), (295, 1)), mw=k_(f, (271, 1), (276, .8), (280, .32), (291, .32), (295, 1)), kas=k_(f, (271, 0), (276, 1.1), (283, .3), (294, 0)), kasy=k_(f, (257, .5), (276, 1.2), (290, .7)))
        gk = yum(f, 289, 291)*(1-yum(f, 296, 298))
        FI.pose((x+rx, .45, .05*abs(sn(f*.42+1))), yaw=k_(f, (257, -.1), (272, -.35), (296, -.25)), yan=.03*sn(f*.42+1), ez=n2-.05*yay(f, 276, 1.), gx=k_(f, (257, 0), (273, -.2), (276, -.8), (296, -.8)), gz=k_(f, (273, 0), (277, .25)), lid=max(kirp(f, 270), gk), mutlu=True, pup=k_(f, (273, .5), (277, .30), (287, .45)), mo=k_(f, (274, 0), (278, .65), (284, .5), (288, 0)), mc=k_(f, (273, .2), (278, 0), (288, .9)), mw=k_(f, (274, 1), (278, .7), (288, 1)), kas=k_(f, (274, -.3), (278, .8), (290, .1)), kasy=k_(f, (274, 0), (278, 1.2), (290, .5)), egil=-.05*yum(f, 276, 279)*(1-yum(f, 286, 291)))
        SH.pose((-.2, 7.5, 0), ez=n); I1.pose((3.6, 7., 0), ez=n2); AT.pose((6.6, 7.6, 0), ez=n)
        camera((x+.44, -7.4, 2.75), (x+.44, 0, 2.40), 34, fst=3.)
    elif sh == 6:
        # --- burun buruna
        o = Vector((0, 0, 0)); v1, v2 = Vector((-.24, -.62, 0)), Vector((.26, .62, 0)); h0, m0 = Vector((-.53, .12, 0)), Vector((.53, -.12, 0)); A = ((334, 8, v1, .26), (350, 8, v2, .30), (366, 7, o, .22))
        p, ez = yol(f, h0, *[(a, b, h0+q, h) for a, b, q, h in A]); q, eq = yol(f, (2.3, -.4, 0), (305, 8, (1.45, -.3, 0), .3), (315, 7, m0, .3), *[(a+1, b, m0+w, h) for a, b, w, h in A])
        if f < 312: t = ur(f, 301, 311); p = ark((-1.05, 3.6, 2.2), h0, t, .8); ez = .14*(1-t)
        elif f < 330: ez = -.22*soner(f, 311, 4)*cs(.8*(f-311))
        gu = yum(f, 376, 379); si = gu*.055*sn(f*1.15); si2 = gu*.055*sn(f*1.15+1.3); L, R = kol(f, (301, YL, YR), (311, YL, YR), (317, KL_, KR_), (322, KL_, KR_), (325, (-.5, -.1, .62), (.5, -.25, .66)), (333, KL_, KR_), (374, KL_, KR_), (379, (-.13, -.43, .55), (.13, -.43, .55))); L2, R2 = kol(f, (322, KL_, KR_), (325, (-.5, -.25, .66), (.5, -.1, .62)), (333, KL_, KR_), (374, KL_, KR_), (380, (-.13, -.43, .55), (.13, -.43, .55)))
        SN = dict(pup=k_(f, (320, .56), (324, .34), (345, .42), (374, .42), (378, .6)), mo=k_(f, (320, .4), (324, .6), (332, .2), (341, .1), (344, .30), (349, 0), (357, .1), (360, .4), (366, 0), (374, 0), (378, .95)), mc=k_(f, (318, .9), (323, 0), (340, .3), (344, -.3), (360, -.3), (374, .1), (378, 1)), mw=k_(f, (321, 1), (324, .6), (374, .7), (378, 1.1)), kas=k_(f, (321, 0), (325, .7), (344, .3), (358, 1.), (374, .3), (379, 0)), kasy=k_(f, (321, .3), (325, 1.2), (340, .5), (344, .8), (360, 1), (379, .4)))
        gl = yum(f, 379, 381)*(1-.0*f)
        PI.pose(p, yaw=k_(f, (301, .2), (312, .72), (376, .72), (384, .55)), ez=ez+n+si, yan=.04*gu*sn(f*.4), L=L, R=R, lid=max(kp, gl), mutlu=True, gx=k_(f, (311, .2), (320, .6), (376, .6)), gz=k_(f, (311, -.2), (320, 0)), **SN)
        MA.pose(q, yaw=k_(f, (301, -.9), (320, -.72), (376, -.72), (384, -.55)), ez=eq+n2+si2, yan=-.04*gu*sn(f*.4+1), L=L2, R=R2, lid=max(kp2, gl), mutlu=True, gx=-.6, **SN)
        KL.pose((-1.05, 3.6, 0), yaw=k_(f, (301, -.3), (368, -.3), (378, .45)), ez=n-.06*yay(f, 301, 1.)+.03*gu*sn(f*1.1), gx=k_(f, (366, -.4), (374, .5)), gz=k_(f, (366, .2), (376, -.6)), lid=kb, kasy=.5, mc=k_(f, (366, 0), (380, 1)), mo=.0); AT.pose((1.35, 4.2, 0), yaw=-.3, ez=n2+.03*gu*sn(f*1.1+1), gx=-.4, gz=-.6, lid=kb, mc=k_(f, (366, 0), (380, 1)), kasy=.4)
        TZ[0](f, 311, (-.5, -.1, .01), .7, 12); camera((-.25, -8.2, 1.95), (0, 0, k_(f, (301, 1.12), (370, 1.12), (390, .98))), k_(f, (301, 31.5), (370, 31.5), (390, 27)), fst=2.8)
    elif sh == 7:
        # --- tek tac
        KU((0, -2.45, 0)); TC((0, -2.45, 1.86+.05*sn(f*.13)), don=.12*sn(f*.05), guc=16, pir=1., f=f)
        p, ez = yol(f, (-.48, 1.2, 0), (393, 8, (-.48, .3, 0), .28), (403, 8, (-.48, -.62, 0), .28), (436, 9, (0, -2.45, .45), .45)); q, eq = yol(f, (.48, 1.2, 0), (394, 8, (.48, .3, 0), .28), (404, 8, (.48, -.62, 0), .28))
        it = [yum(f, a, a+3)*(1-yum(f, a+4, a+8)) for a in (420, 427)]; i_ = sum(it); L, R = kol(f, (393, YL, KR_), (411, KL_, KR_), (433, KL_, KR_), (437, YL, YR)); L2, R2 = kol(f, (393, KL_, YR), (411, KL_, KR_), (417, (-.40, -.42, .52), KR_), (433, (-.40, -.42, .52), KR_), (437, YL, YR)); L2 = L2+Vector((-.16, 0, .04))*i_
        z = 1.; PI.pose(p+Vector((-.05*i_, 0, 0)), yaw=k_(f, (393, 0), (416, 0), (421, .45), (430, .4), (434, 0)), yan=-.10*i_, ez=ez+n+.05*yay(f, 434, 1.), L=L, R=R, lid=kp, gx=k_(f, (404, .4), (411, .1), (417, .0), (421, .8), (431, .7), (435, 0)), gz=k_(f, (404, .1), (411, .85), (417, .85), (422, 0), (431, 0), (435, .8)), pup=k_(f, (404, .55), (411, .70), (418, .7), (423, .5), (436, .68)), mo=k_(f, (393, .8), (406, .6), (412, .7), (418, .4), (422, .35), (430, .2), (435, .95)), mc=k_(f, (393, 1), (410, .6), (421, -.1), (430, .3), (434, 1)), mw=k_(f, (404, 1), (411, .7), (430, .7), (435, 1.1)), kas=k_(f, (411, .3), (421, .9), (434, 0)), kasy=k_(f, (404, .3), (411, 1.1), (430, .7)))
        MA.pose(q+Vector((-.04*i_, 0, 0)), yaw=k_(f, (393, 0), (415, 0), (419, -.5), (434, -.35)), yan=-.13*i_+.05*sn(f*.9)*(434 < f), ez=eq+n2, L=L2, R=R2, lid=max(kp2, yum(f, 431, 433)*(1-0)), mutlu=True, gx=k_(f, (404, -.4), (411, -.1), (416, -.8), (440, -.7)), gz=k_(f, (404, .1), (411, .85), (416, .1)), pup=k_(f, (404, .55), (411, .70), (420, .58)), mo=k_(f, (393, .8), (406, .6), (412, .6), (417, .4), (420, .8), (424, .3), (427, .8), (433, .7)), mc=k_(f, (393, 1), (410, .6), (417, 1)), mw=k_(f, (404, 1), (411, .7), (418, 1)), kas=.1, kasy=k_(f, (404, .3), (411, 1.1), (430, .6)))
        for i, (k, c) in enumerate(((AT, (-1.62, 3.2, 0)), (VZ, (1.55, 3.4, 0)), (KL, (-.62, 5.6, 0)), (SH, (1.0, 6.4, 0)))): k.pose(c, yaw=-.12*np.sign(c[0]), ez=n+.02*sn(f*.3+i), gz=.05, gx=-.3*np.sign(c[0]), lid=kb, mc=.5, kasy=.5)
        camera((0, -7.6, 1.16), (0, 0, 1.38), 31, 6.8, 2.6)
    elif sh in (8, 9):
        # --- tac takilir
        KU((0, 0, 0)); zk = .45; TB = Vector((1.16, -.90, 0))
        for i, (k, c) in enumerate(((KL, (-1.9, 3.4, 0)), (VZ, (-.35, 4.6, 0)), (FI, (1.25, 4.4, 0)), (I1, (2.4, 3.2, 0)))):
            k.pose(c, yaw=-.12*np.sign(c[0]), ez=n+.02*sn(f*.3+i)+.05*yum(f, 541, 545)*sn(f*1.0+i), gz=-.35, gx=-.25*np.sign(c[0]), lid=max(kb, yum(f, 543, 547)*(1-yum(f, 562, 566))), mutlu=True, mo=k_(f, (453, 0), (457, .5), (464, .1), (486, 0), (488, .4), (494, 0), (540, 0), (545, .7)), mc=k_(f, (450, .8), (457, -.2), (510, -.3), (536, .2), (543, 1)), mw=k_(f, (450, 1), (457, .6), (536, .7), (543, 1.1)), kas=k_(f, (450, 0), (457, .9), (536, .8), (542, 0)), kasy=k_(f, (450, .5), (457, 1.), (540, .6)))
        if sh == 8:
            p = Vector((0, 0, zk)); ez = -.20*soner(f, 441, 3.5)*cs(.8*(f-441))-.13*yay(f, 456, 1., .9, .22)-.10*yay(f, 489, 1., .9, .22)
            D_ = .80; zt = k_(f, (441, 1.62), (451, 1.38), (453, 1.34)) if f <= 453 else 1.34-(1.34-D_)*min(1, ((f-453)/3.))**2+.06*abs(yay(f, 456, 1., 1., .22)) if f < 470 else k_(f, (470, D_), (478, 1.17), (485, 1.17)) if f <= 485 else 1.17-(1.17-D_)*min(1, ((f-485)/3.))**2+.05*abs(yay(f, 488, 1., 1., .22)) if f < 495 else k_(f, (495, D_), (502, 1.20), (512, 1.24))
            eg = (.10*yay(f, 456, 1., .8, .12)+.05 if f < 470 else k_(f, (470, .05), (478, -.10), (485, -.10), (488, .05), (495, .05), (502, -.12)), .14*yay(f, 456, 1., .65, .10) if f < 470 else k_(f, (470, 0), (478, -.17), (485, -.17), (488, .06), (494, .04), (502, -.08)))
            ku = yum(f, 474, 478)*(1-yum(f, 485, 487))+yum(f, 499, 502); tut = lambda q: Vector((q*.655, -.20, zt+.10+(.655*q*-eg[1])))
            L, R = kol(f, (441, (-.13, -.43, .46), (.13, -.43, .46)), (454, (-.13, -.43, .46), (.13, -.43, .46)), (458, (-.62, -.2, .70), (.62, -.2, .70)), (467, (-.60, -.3, .5), (.60, -.3, .5)), (470, tut(-1), tut(1)), (486, tut(-1), tut(1)), (489, (-.62, -.25, .42), (.62, -.25, .42)), (495, tut(-1), tut(1)), (512, tut(-1), tut(1)))
            if 457 < f < 468: L += Vector((0, -.12*cs(f*1.3), .24*sn(f*1.3))); R += Vector((0, -.12*sn(f*1.3), -.24*sn(f*1.3)))
            PI.pose(p, ez=ez+n, yan=.05*sn(f*1.1)*(457 < f < 468), L=L, R=R, dirL=(-.24, -.04, -.12), dirR=(.24, -.04, -.12), yaw=k_(f, (478, 0), (497, 0), (503, .30)), lid=max(kp, yum(f, 443, 446)*(1-yum(f, 454, 456)), .35*ku*(f < 487)), mutlu=True, gx=k_(f, (456, 0), (478, -.2), (485, .3), (500, .3), (505, .8)), gz=k_(f, (456, .5), (478, .3), (497, 0), (504, -.45)), pup=k_(f, (456, .5), (480, .42), (500, .45), (506, .66)), mo=k_(f, (441, .5), (447, 0), (453, 0), (456, .55), (467, .4), (472, 0), (487, 0), (489, .4), (494, 0), (503, .1), (507, .9)), mc=k_(f, (441, 1), (452, 1), (456, -.4), (500, -.7), (506, 1)), mw=k_(f, (452, 1), (456, .8), (502, .8), (507, 1.1)), kas=k_(f, (452, 0), (472, 1.1), (500, 1.1), (506, 0)), kasy=k_(f, (452, .4), (470, .2), (500, .2), (506, .9)))
            TC(PI.dunya((0, 0, zt)) if f > 453 else (0, 0, zk+zt), eg, guc=9, pir=1-yum(f, 450, 455), f=f)
            q, eq = yol(f, TB, (443, 7, TB, .16), (455, 6, TB, .12)); L2, R2 = kol(f, (441, (-.16, -.43, .5), (.16, -.43, .5)), (453, (-.16, -.43, .5), (.16, -.43, .5)), (457, (-.34, -.42, .72), (.34, -.42, .72)), (468, (-.34, -.42, .72), (.34, -.42, .72)), (476, (-.13, -.43, .42), (.13, -.43, .42)), (505, (-.13, -.43, .42), (.13, -.43, .42)))
            if f < 454: d_ = .09*sn(f*1.6); L2.x -= d_+.05; R2.x += d_+.05
            MA.pose(q, yaw=-.55, ez=eq+n2, L=L2, R=R2, lid=kp2, gx=-.7, gz=k_(f, (441, .7), (456, .45), (505, .5)), pup=k_(f, (441, .6), (452, .6), (457, .34), (475, .5), (500, .55)), mo=k_(f, (441, .9), (451, .8), (456, .65), (468, .5), (474, .1), (485, .1), (488, .5), (495, .1), (507, .1), (510, .3)), mc=k_(f, (441, 1), (452, 1), (456, -.2), (505, -.6), (510, .1)), mw=k_(f, (452, 1), (456, .65), (505, .75)), kas=k_(f, (452, 0), (457, 1.1)), kasy=k_(f, (452, .5), (457, 1.2), (475, .6)))
            camera((.36, -7.6, 1.5), (.43, 0, 1.24), 33.5, 7.4, fst=3.)
        else:
            p, ez = yol(f, (0, 0, zk), (514, 6, (-.455, 0, zk), .10)); q, eq = yol(f, TB, (515, 11, (.455, 0, zk), .50)); bi = yum(f, 534, 541); de = .055*bi; o = yay(f, 541, 1., .8, .16)
            zt = k_(f, (513, 1.24), (518, 1.62), (532, 1.62), (541, 1.247))+(.03*abs(o) if f > 541 else 0); xt = k_(f, (513, 0), (520, -.30), (527, -.30), (534, 0)); gu = yum(f, 551, 554); sal = .035*sn((f-548)*.33)*yum(f, 546, 552)
            tl = Vector((xt-.62, -.20, zt+zk+.08)); tr = Vector((xt+.62, -.20, zt+zk+.08)); H, M = p, Vector((q.x, q.y, q.z)); e1 = yum(f, 543, 548); el = Vector((0, -.40, zk+.40))
            k1 = yum(f, 527, 531); Lh = (tl-H).lerp(Vector(KL_), e1); Rh = (tr-H).lerp(Vector((.42, -.36, .36)), max(e1, k1)) if f >= 527 else tr-H; Lm = Vector((-.42, -.36, .36)) if f > 526 else Vector(YL); Rm = Vector(YR).lerp(tr-M, k1).lerp(Vector(KR_), e1) if f > 526 else Vector(YR)
            HB = dict(lid=max(kirp(f, 562), yum(f, 536, 539)*(1-yum(f, 543, 546)), gu*0), mutlu=True, pup=k_(f, (513, .6), (546, .72)), mo=k_(f, (513, .8), (530, .5), (537, 0), (543, .1), (547, .7), (553, 1.0)), mc=1, mw=k_(f, (537, .9), (547, .9), (553, 1.12)), kasy=k_(f, (513, .6), (536, .2), (546, .55)), kas=.15)
            PI.pose(p, yan=de+sal, ez=ez+n-.07*o*(f >= 541)+gu*.03*sn(f*1.1), yaw=k_(f, (513, .3), (528, .3), (536, .02), (549, .02), (554, .20)), L=Lh, R=Rh, gx=k_(f, (513, .8), (530, .7), (536, 0), (546, 0), (550, .75)), gz=k_(f, (513, -.3), (528, 0), (536, .2), (546, .75), (550, 0)), **HB)
            MA.pose(q, yan=-de+sal, ez=eq+n2-.07*o*(f >= 541)+gu*.03*sn(f*1.1+1.5), yaw=k_(f, (513, -.5), (528, -.3), (536, -.02), (549, -.02), (554, -.20)), L=Lm, R=Rm, gx=k_(f, (513, -.8), (530, -.6), (536, 0), (546, 0), (550, -.75)), gz=k_(f, (513, .4), (528, .3), (536, .2), (546, .75), (550, 0)), **HB)
            TC((xt+sal*1.2, 0, zk+zt+n*.6), (0, sal), en=1+.12*bi, guc=9, pir=yum(f, 541, 545), f=f); KF[0](f, 542, (0, .5, 1.9), .06, .0026, 26); KF[1](f, 542, (0, .5, 1.9), .055, .0026, 26)
            camera((k_(f, (513, -1.9), (540, -.5)), -7.3, 1.25+.3*yum(f, 513, 540)), (k_(f, (513, .05), (536, 0)), 0, 1.45-.06*yum(f, 520, 545)), k_(f, (513, 29), (530, 29), (568, 25)), 7.2, fst=2.9)
    else:
        # --- iki renk birlikte
        KU((0, 0, 0)); zk = .45; B = 12; f0 = 571
        def zip(k, h, dx=0., n_=6): return yol(f, (k[0], k[1], 0), *[(f0+B*i, 9, (k[0]+dx*(-1)**i, k[1], 0), h) for i in range(n_)])
        for i, (k, c, h, dx) in enumerate(((KL, (-1.62, 1.7), .30, .10), (AT, (1.64, 1.7), .42, .10), (VZ, (-1.22, 3.6), .42, .13), (SH, (1.25, 3.6), .36, .13), (FI, (0, 4.3), .42, .13))):
            q, e = zip(c, h, dx); k.pose(q, yaw=-.22*np.sign(c[0])+.12*sn((f-f0)*pi/B+i), yan=.05*sn((f-f0)*pi/B), ez=e*.6+n, lid=max(kb, 1.*((f+i*9) % 40 > 22)), mutlu=True, mo=.7, mc=1, mw=1.1, gx=-.3*np.sign(c[0]), gz=-.2, kasy=.6)
        q, e = yol(f, (0, 0, zk), *[(f0+6+B*i, 8, (0, 0, zk), .20) for i in range(5)]); sal = .10*sn((f-f0-6)*pi/B); de = .055
        for k, s_, g in ((PI, -1, 1), (MA, 1, -1)): k.pose(q+Vector((s_*.455*cs(sal), 0, max(0, -s_*0*sal))), yan=-s_*de+sal*.7, ez=e*.7, L=Vector(YL) if s_ < 0 else (-.42, -.36, .36), R=Vector(YR) if s_ > 0 else (.42, -.36, .36), yaw=-s_*.08, lid=max(kp if s_ < 0 else kp2, yum(f, 586, 588)*(1-yum(f, 600, 602))), mutlu=True, mo=.95, mc=1, mw=1.12, pup=.68, gx=g*k_(f, (569, .1), (576, .7), (600, .7), (606, 0)), gz=.05, kasy=.6)
        TC(q+Vector((sal*1.0, 0, 1.25+.05*max(0, e)+(-.05*(1.33) if False else 0)+e*.7*1.25)), (0, sal*.7), en=1.12, guc=12, pir=1., f=f)
        for i, k in enumerate(KF): k(f, 571+9*i, ((-1.5, 1.5, 0, 0)[i], 1.0+i*.25, .8), .13, .0042, 44)
        camera((0, -10.9+.6*yum(f, 569, 624), 1.55), (0, 0, 1.66), 30.5, 10.7, fst=3.)
if __name__ == '__main__': calistir(pose)
