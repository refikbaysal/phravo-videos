"""DIKEN ILE POFUDUK 2 - "Golge": ogle gunesinde Pofuduk golge olur, erir; Diken icindeki suyu ona verir, kocaman golge herkese yeter.
PLANLAR (24 fps, 600 kare)
 1   1-64   Kertenkele kizgin kumda dans eder, serin sanip tasa oturur: TSSS! kadrajdan firlar. (alcak, yakin; Diken arkada baygin)
 2  65-120  Diken baygin, ter damlar, cicegi sarkar. Uzerine golge kayar: ohhh. (yukaridan 3/4 yakin)
 3 121-184  Pofuduk semsiye, Diken mutluluktan sallanir. Bir puf buhar: bulut bir boy kuculur, belli etmez. (dikey ikili)
 4 185-244  Pofuduk yakin: puf, puf, her pufta kuculur, her seferinde yine gulumser. (asagidan yukari, gok ve gunes)
 5 245-308  Diken'in yuzune gunes vurur, tek gozunu acar; avuc ici kadar Pofuduk eline duser. PANIK. (cok yakin)
 6 309-366  Karnina bakar: "lik lik" su! Pofuduk'u havaya kaldirir, kendini sikar, kizarir, titrer. (alttan yakin)
 7 367-436  Uc pompa fiskiye; Diken incelir, Pofuduk her pompada siser, kocaman olur. (alcak genis)
 8 437-520  Kocaman golge: kertenkele ve cali kosup girer; yagmur ciseler, Diken pit pit tombullasir. (yuksekten)
 9 521-600  Pofuduk Diken'in basina yaslanir, dortlu mutlu yigin. (yakin)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaktus1 import *
KARE = 600
KESME = (64, 120, 184, 244, 308, 366, 436, 520)
POZ = [(1, 1.), (436, 1.), (437, .86), (480, .92), (520, .94), (521, 1.)]      # golgeli plan biraz serin
KAPAK = 410

class Diken2(Diken):
    """ince 0..1 (eksi: tombul), kuru 0..1 sararma, kiz 0..1 kizarma"""
    def __init__(s):
        super().__init__(); s.renkler = []; tp = (np.hypot(s.dP[:, 0], s.dP[:, 1]) < .30) & (s.dP[:, 2] > 1.0); tp[:s.nk] = False; s.uz[tp] = .02      # cicegin altindaki dikenler yaprak delmesin
        for m, t0 in ((s.mat, None), (s.kt[1].data.materials[0], '#1fae51'), (s.lid[1].data.materials[0], '#1fa352')):
            t = m.node_tree; n = N(t); b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else lin(t0); x = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(x, 0, 0.); n.set(x, 6, src); n.set(x, 7, lin('#b8b04a')); y = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(y, 0, 0.); n.set(y, 6, x.outputs[2]); n.set(y, 7, lin('#ff6a3c')); n.set(b, 'Base Color', y.outputs[2]); (n.set(b, 'Emission Color', y.outputs[2]) if t0 != '#1fa352' else 0); s.renkler.append((x, y))
        a = np.arctan2(s.V0[:, 1], s.V0[:, 0]); on = np.exp(-((((a+pi/2+pi) % TAU)-pi)/.95)**4)*sst(.30, .48, s.V0[:, 2])*(1-sst(1.0, 1.1, s.V0[:, 2])); s.burusuk = -.045*(1-on)*(.5+.5*np.sin(s.V0[:, 2]*34+1.6*np.sin(a*3)))
    def pose(s, *a, ince=0., kuru=0., kiz=0., bx=0., **k):
        super().pose(*a, bx=bx, **k); w = 1-.36*ince; c = s.ic.scale; s.ic.scale = (c[0]*w, c[1]*w, c[2]*(1-.03*ince)); i = max(0, ince); P = s.V0.copy(); P[:, :2] *= (1+s.burusuk*i*1.2)[:, None]; t = np.clip(s.V0[:, 2]/s.H, 0, None)**2; P[:, 0] += bx*s.H*t; s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update(); s._eg = (9, 9)
        for q in (-1, 1): s.eye[q].scale = (1+.22*i, 1, 1-.12*i)
        g = s.cicek.g.scale; s.cicek.g.scale = (g[0]/w, g[1]/w, g[2])
        for q in s.yan: q.scale = (1+1.6*kiz, .22, .65*(1+1.6*kiz))
        for x, y in s.renkler: x.inputs[0].default_value = kuru; y.inputs[0].default_value = kiz*.22
class Buhar:
    """yukselen buhar: b(f, f0, f1, merkez, genislik, boy)"""
    def __init__(s, n=9):
        m = pbr('buhar', '#ffffff', 1., Emission_Color='#ffffff', Emission_Strength=.18); s.o = [sphere('buh', .1, m, None, seg=18, noise=lambda v: v*(1+.12*np.sin(v@np.array([33, 41, 27.])))[:, None]) for _ in range(n)]; [setattr(q, 'visible_shadow', False) for q in s.o]; s.k = np.random.default_rng(6).uniform(0, 1, (n, 3))
    def __call__(s, f, f0, f1, c, gen=.4, boy=1.):
        for i, o in enumerate(s.o):
            u = (f-f0-i*(f1-f0)/len(s.o))/18.; show([o], 0 <= u < 1)
            if 0 <= u < 1: x, y, h = s.k[i]; o.location = (c[0]+(x-.5)*2*gen+.08*sn(u*6+i), c[1]+(y-.5)*gen, c[2]+u*(.55+.35*h)*boy); o.scale = (max(.02, sn(pi*u**.7))*boy*(.7+.7*h),)*3
class Fiskiye:
    """uc su hortumu + damlalar: fs(f, kaynaklar, hedef, guc 0..1)"""
    def __init__(s, n=72): m = pbr('su', '#5cc8ff', .08, Coat_Weight=1., Emission_Color='#38b0ff', Emission_Strength=.35); s.h = [tube('hort', [(0, 0, 0)]*20, .03, m) for _ in range(3)]; s.k = np.random.default_rng(8).uniform(0, 1, (n, 4)); s.d = serp('fdam', s.k[:, :3]*0, .02, m)
    def __call__(s, f, K=None, T=None, guc=0.):
        show(s.h+[s.d], guc > .02)
        if guc <= .02: return
        u = np.linspace(0, 1, 20); E = [np.array([ark(k, T, q, h) for q in u]) for k, h in zip(K, (.0, .22, .22))]
        for i, (o, e) in enumerate(zip(s.h, E)): settube(o, e, (.052 if i == 0 else .036)*guc*(1+.28*np.sin(u*17-f*1.9+i))*(1+.5*u))
        a = (s.k[:, 0]+f*.075) % 1; j = np.arange(len(a)) % 3; P = np.array([E[q][min(19, int(v*19.99))] for q, v in zip(j, a)]); P = P+(s.k[:, 1:4]-.5)*(.10+.42*a[:, None]); P[:, 2] -= .30*np.abs(s.k[:, 1]-.5)*a; yerlestir(s.d, P, .030*(.5+s.k[:, 2])*guc)
class Gunes:
    """gokte isinli gunes diski (yalniz goruntu)"""
    def __init__(s):
        s.g = empty('gunesn'); m = glow('gunm', '#ffd23a', 1.25); m2 = glow('gunm2', '#ffb02a', 1.05); s.i = empty('isin', s.g); s.o = [sphere('gd', 1., m, s.g, seg=48, scale=(1, .1, 1))]
        for k in range(12): o = duzyuzey('is', [(-.17, 1.16), (.17, 1.16), (0, 1.62)], .02, m2, s.i, .03); o.rotation_euler = (pi/2, k*TAU/12, 0); s.o.append(o)
        for o in s.o: o.visible_diffuse = o.visible_shadow = False
    def __call__(s, f, p, r=4.): s.g.location = p; s.g.scale = (r*(1+.03*sn(f*.5)),)*3; s.i.rotation_euler = (0, f*.02, 0)
def pompa(f, *K): return sum(max(0, sn(pi*ur(f, a, b)))**.6 for a, b in K)

# ==== FILM
PM = ((378, 392), (395, 409), (412, 430))
if __name__ == '__main__':
    col_kur(); D = Diken2(); P = Pofuduk(); K = Kertenkele(); C = Cali(); GN = Gunes(); B1 = Buhar(); FS = Fiskiye(); Y = Yagmur(60)
    TAS = sphere('ktas', 1, dokulu('ktasm', '#b9705a', '#d99577', .85, 3, .5, .04), None, (0, 0, 0), 40, (.46, .36, .13), lambda v: np.c_[v[:, :2]*(1+.07*np.sin(np.arctan2(v[:, 1], v[:, 0])*3+1))[:, None], np.clip(v[:, 2], -1, .72)])
    m_ter = pbr('ter', '#9fe4ff', .08, Coat_Weight=1., Emission_Color='#6fd0ff', Emission_Strength=.35); TER = [sphere('ter', .030, m_ter, D.f, seg=16, noise=lambda v: v*np.c_[1-.5*np.clip(v[:, 2]/.03, 0, 1), 1-.5*np.clip(v[:, 2]/.03, 0, 1), 1+.5*np.clip(v[:, 2]/.03, 0, 1)]) for _ in range(3)]
def ogle(c=(0, 0, .8), **k): col_isik(c, **{**dict(gunes=3.0, gr='#fff0c4', gyon=(.12, -.42, 1.), key=85, kr='#ffe6c0', fill=50, rim=170, amb=.62), **k})
def ter(f, acik, f0=65):
    show(TER, acik)
    if acik:
        for i, (o, x, z0, d) in enumerate(zip(TER, (.02, -.285, .285), (1.03, .92, .96), (0, 13, 7))): u = ((f-f0+d) % 30)/30; z = z0-.05-.32*u**2*(i > 0)-.06*u*(i == 0); xx = x*(1+.12*(i > 0)*u); o.location = (xx, D.yuzey(xx, z)-.012, z); o.scale = (min(1, u*5)*(1-ur(u, .9, 1)),)*3
def pose(f):
    sh = 1+sum(f > c for c in KESME); n = nefes(f); kp = kirp(f, 12, 140, 168, 190, 262, 320, 442, 470, 530)
    D.goster(); (P.goster if sh >= 2 else P.gizle)(); (K.goster if sh in (1, 8, 9) else K.gizle)(); C.goster(sh in (8, 9)); B1(f, 9999, 9999, (0, 0, 0)); FS(f); Y(f, 0, oran=0); show([TAS], sh == 1); ter(f, sh == 2 and f < 104); GN(f, (9, 70, 34), .01); ogle()
    if sh == 1:
        # --- kizgin kum dansi, tas
        TAS.location = (.24, -.10, .0); w = f*1.15; dans = f < 30; t = ur(f, 30, 40); v = max(0, f-56); x = k_(f, (1, -.34), (14, -.16), (29, -.30)) if dans else -.30+.52*t; z = .10*abs(sn(w)) if dans else 4*.40*t*(1-t)+.095*t; tir = yum(f, 50, 53)*(f < 56); z += .31*v*(1-.012*v)
        if dans: FL = (-.13, -.05, max(0, sn(w))*.17); FR = (.13, -.05, max(0, -sn(w))*.17)
        elif t < 1: FL, FR = (-.20, -.1, .08*sn(pi*t)), (.20, -.1, .08*sn(pi*t))
        elif not v: FL, FR = (-.17, -.24, .02), (.17, -.24, .02)
        else: FL, FR = (-.34, -.05, .10+.05*sn(f*2.4)), (.34, -.05, .10-.05*sn(f*2.4))
        ot = yum(f, 40, 43)*(v == 0); L = Vector((-.52, -.28, .84+.12*sn(w))) if dans else kv(f, (30, (-.52, -.28, .84)), (41, (-.42, -.25, .30)), (50, (-.42, -.25, .30)), (54, (-.50, -.3, .80)), (57, (-.52, -.1, 1.2))); R = Vector((.52, -.28, .84-.12*sn(w))) if dans else kv(f, (30, (.52, -.28, .84)), (41, (.42, -.25, .30)), (50, (.42, -.25, .30)), (54, (.50, -.3, .80)), (57, (.52, -.1, 1.2)))
        K.pose((x+.012*sn(f*2.9)*tir, -.10, z-.10*ot), yaw=.10*sn(w*.5)*dans+.35*yum(f, 20, 28)*(f < 42)*(1-yum(f, 38, 42)), yan=.10*sn(w)*dans, sc=.93, L=L, R=R, FL=FL, FR=FR, kay=0, ez=n-.08*(1-abs(sn(w)))*dans-.10*yay(f, 40, 1.)+(.18 if v else 0)-.12*tir, kuyruk=f*.5, kalk=.4*dans+.5*(v > 0),
            lid=max(yum(f, 41, 43)*(1-yum(f, 48, 50)), kirp(f, 16)), mutlu=True, gx=k_(f, (1, 0), (18, 0), (22, .9), (38, .4), (44, 0)), gz=k_(f, (1, -.8), (17, -.8), (21, -.3), (44, 0)), pup=k_(f, (1, .34), (18, .36), (24, .62), (47, .6), (51, .22)), mo=k_(f, (1, .75), (18, .6), (24, .8), (40, .7), (43, .1), (49, 0), (52, .3), (55, .3), (57, 1.0)), mc=k_(f, (1, -.5), (18, -.3), (23, 1), (48, 1), (51, -.6), (57, -.1)), mw=k_(f, (1, .9), (48, 1), (52, .8), (57, 1.1)), dis=k_(f, (50, 0), (52, 1), (55, 1), (57, 0)), mz=.4*(v > 0), kas=k_(f, (1, .8), (20, .6), (24, 0), (49, 0), (52, .8)), kasy=k_(f, (1, .6), (24, .5), (50, .5), (53, 1.2)))
        B1(f, 47, 60, (.24, -.12, .12), .30, .95); D.pose((.82, 2.6, 0), yaw=-.1, L=D.AL, R=D.AR, cic=.75, dus=.5, tepe=.9, lid=.5, mc=-.6, kas=1, bx=.05+.02*sn(f*.1), ez=-.05+n, kuru=.15)
        GN(f, (-4.5, 60, 15.), 3.0); camera(Vector((-.30, -4.5, .62))+sars(f, 56, .03, 3), (.02, 0, .74), 31, fst=2.6)
    elif sh == 2:
        # --- baygin Diken, golge gelir
        g = yum(f, 92, 101); oh = yum(f, 97, 106); P.pose(kv(f, (88, (-2.6, -.75, 2.25)), (104, (-.10, -.75, 2.30))), sc=.92, lid=0, mc=1); pn_ = .5+.5*sn(f*.75)
        D.pose((0, 0, 0), yaw=.06, L=kv(f, (65, D.AL), (98, D.AL), (108, (-.60, -.25, .62))), R=kv(f, (65, D.AR), (98, D.AR), (108, (.60, -.25, .62))), cic=.72+.28*back(ur(f, 100, 112)), dus=.62*(1-oh)+.10*sn(f*.14)*(1-oh), tepe=.95-.33*oh, bx=.10*sn((f-65)*.11)*(1-oh), ez=n-.09*(1-oh)-.02*pn_*(1-oh)+yay(f, 104, .08), kuru=.22*(1-g), lid=k_(f, (65, .52), (84, .60), (94, .55), (98, 0), (104, 0), (108, 1)), mutlu=True, gx=k_(f, (65, .2), (80, -.2), (96, 0)), gz=k_(f, (65, -.5), (94, -.4), (98, .9)), pup=k_(f, (65, .45), (98, .62)), mo=k_(f, (65, .55), (92, .55), (97, .35), (104, .2), (110, .75), (120, .7))*(1-.35*pn_*(f < 94)), mc=k_(f, (65, -.7), (94, -.6), (99, 0), (108, 1)), mw=k_(f, (65, .8), (96, .6), (108, 1)), kas=k_(f, (65, 1.1), (96, .9), (106, .5)), kasy=k_(f, (65, .1), (98, 1), (120, .7)))
        camera((.75, -4.5+.15*yum(f, 65, 120), 2.0), (.02, 0, .84), 25.5, fst=2.6)
    elif sh == 3:
        # --- semsiye
        sc = .92-.14*back(ur(f, 156, 164), 2.6); sa = sn(f*.16)
        P.pose((.02+.03*sa, -.42, 1.60+.03*sn(f*.2)+(.92-sc)*.35), yaw=.04, sc=sc, L=kv(f, (121, (-.84, -.3, .52)), (156, (-.84, -.3, .52)), (166, (-.70, -.45, .50)), (180, (-.84, -.3, .56))), R=kv(f, (121, (.84, -.3, .52)), (156, (.84, -.3, .52)), (166, (.70, -.45, .50)), (180, (.84, -.3, .56))), ez=n*1.5+.03*sn(f*.4)*(f < 154)-.07*yum(f, 150, 156)*(f < 157), lid=kp, gx=k_(f, (121, 0), (158, 0), (163, -.8), (167, .8), (173, 0)), gz=k_(f, (121, -.9), (156, -.7), (162, -.2), (172, -.3), (177, -.9)), pup=k_(f, (121, .64), (155, .64), (160, .34), (172, .4), (178, .62)), mo=k_(f, (121, .9), (140, .7), (154, .3), (159, .35), (171, .3), (176, 0)), mc=k_(f, (121, 1), (154, 1), (160, -.4), (171, -.4), (177, 1)), mw=k_(f, (154, 1), (160, .6), (172, .6), (178, 1.25)), kas=k_(f, (155, 0), (161, .9), (178, .6)), kasy=k_(f, (121, .5), (160, 1.1), (180, .6)))
        B1(f, 153, 172, (0, -.38, 2.62), .42, 1.15)
        D.pose((0, 0, 0), yaw=.10*sa, L=(-.64, -.25, .72+.07*sa), R=(.64, -.25, .72-.07*sa), cic=1, bx=.06*sa, ez=n+.03*sn(f*.32), lid=1, mutlu=True, mo=k_(f, (121, .7), (140, .5), (150, 0)), mc=1, mw=1.05, kas=.4, kasy=.7); GN(f, (-9.5, 60, 25), 3.4)
        camera((.0, -6.3, 1.25), (0, 0, 1.40), 30.5, fst=3.4)
    elif sh == 4:
        # --- eriyen bulut
        A = (194, 211, 228); b_ = [back(ur(f, a, a+8), 2.4) for a in A]; sc = .78-.15*b_[0]-.14*b_[1]-.13*b_[2]; po = pompa(f, *[(a-7, a+1) for a in A]); a0 = max([a for a in A if f >= a-2] or [0]); d = f-a0; saf = yum(d, 2, 5)*(1-yum(d, 9, 13)) if a0 else 0; yk = b_[2]
        P.pose((.02*sn(f*.15), -.42, 1.85+(.78-sc)*.55+.02*sn(f*.23)), sc=sc, yaw=-.06, yan=.05*sn(f*.12), L=(-.80, -.35, .50-.10*saf), R=(.80, -.35, .50-.10*saf), ez=n+.08*po, lid=max(kp, .30*yk*(1-saf)), gx=.7*saf*sn(d*.9), gz=-.75*(1-saf), pup=.62-.30*saf, mo=.28*po+.45*saf, mc=1-1.5*saf, mw=1.2-.6*saf, kas=.3+.7*saf+.4*yk, kasy=.5+.6*saf)
        for a in A:
            if a-3 <= f < a+14: B1(f, a-3, a+2, (0, -.40, 1.95+sc*1.0), .34*sc/.6, .95)
        D.pose((0, 0, 0), L=(-.62, -.25, .66), R=(.62, -.25, .66), cic=1, lid=1, mutlu=True, mc=1, bx=.05*sn(f*.16), ez=n); GN(f, (6.5, 60, 29.5), 4.2); q = (yum(f, 196, 208)+yum(f, 213, 225)+yum(f, 230, 240))/3; camera((-.35, -4.6, .95), (.03, 0, 2.02+.18*q), 28-5.5*q, fst=2.6)
    elif sh == 5:
        # --- avuc ici kadar
        gz_ = yum(f, 247, 256); uy = yum(f, 263, 268); du = ur(f, 266, 282); pa = yum(f, 288, 293)
        R = kv(f, (245, (.58, -.30, .60)), (268, (.58, -.30, .60)), (279, (.44, -.70, .38)), (283, (.44, -.70, .33)), (300, (.43, -.70, .38))); L = kv(f, (245, (-.60, -.28, .62)), (268, (-.60, -.28, .62)), (286, (-.58, -.30, .55)), (293, (-.60, -.42, 1.02)), (308, (-.58, -.42, 1.0)))
        if pa > .5: L.x += .025*sn(f*2.3); L.z += .025*cs(f*2.7)
        D.pose((0, 0, 0), yaw=-.03+.05*pa*sn(f*1.7), L=L, R=R, dirR=(.22, -.18, -.16), cic=1, dus=.12*pa*sn(f*1.5), ez=n+.06*yum(f, 288, 292)+yay(f, 291, .06)-.03*gz_*(1-uy), bx=.03*yum(f, 276, 284)*(1-pa), kuru=.12*gz_, lid=max(kp*(f > 270), k_(f, (245, 1), (260, 1), (264, .30), (270, .18), (274, 0))), mutlu=f < 250, tek=1 if 256 < f <= 262 else 0, tekac=k_(f, (256, 0), (261, .6)), gx=k_(f, (262, .2), (268, .1), (276, .55), (308, .55)), gz=k_(f, (262, .9), (268, 1), (278, -.6), (308, -.7)), pup=k_(f, (262, .42), (284, .50), (291, .26)), mo=k_(f, (245, .45), (252, .1), (262, 0), (270, .25), (285, .2), (292, 1.05), (308, .9)), mc=k_(f, (245, 1), (253, -.4), (268, -.1), (285, -.2), (292, -.5)), mw=k_(f, (245, 1), (253, .8), (268, .55), (285, .55), (292, 1.05)), kas=k_(f, (245, .3), (253, -.5), (264, .4), (290, 1.3)), kasy=k_(f, (245, .7), (253, -.2), (266, .8), (292, 1.2)))
        av = D.dunya(R)+Vector((0, -.01, .095)); u = 1-(1-du)**1.6; q = Vector((.34, -.50, 2.10)).lerp(av, u); q.x += .07*sn(du*9)*(1-du); q = av if du >= 1 else q
        P.pose(q, sc=.25, yaw=-.25, yan=.16*sn(du*9)*(1-du)*(du > 0), L=(-.80, -.35, .30), R=kv(f, (245, (.80, -.35, .30)), (292, (.80, -.35, .30)), (298, (.72, -.45, .80)), (308, (.72, -.45, .80))), ez=n*2-.18*soner(f, 282, 4), lid=max(.30, kirp(f, 296)), gx=-.6, gz=.6, pup=.6, mo=k_(f, (284, 0), (296, .5), (308, .5)), mc=1, mw=1.2, kas=1.1, kasy=.6); camera((-.05, -4.5, 1.12), (.17, 0, .85), 28.5, fst=2.4)
    elif sh == 6:
        # --- karar, sikinma
        ka = yum(f, 322, 328)*(1-yum(f, 335, 339)); fi = yum(f, 336, 341); si = yum(f, 351, 357); t = sn(f*2.8)*si
        R = kv(f, (309, (.43, -.70, .38)), (340, (.43, -.70, .38)), (350, (.53, -.40, 1.04)), (366, (.53, -.40, 1.08))); L = kv(f, (309, (-.58, -.42, .95)), (321, (-.52, -.45, .55)), (327, (-.12, -.64, .30)), (336, (-.12, -.64, .30)), (344, (-.55, -.40, .60)), (354, (-.50, -.42, .34))); L.z += .05*sn(f*1.6)*ka
        D.pose((.010*t, 0, 0), yaw=.08*sn(f*.8)*(1-yum(f, 318, 322))-.02, L=L, R=R, dirR=(.24, -.12, -.14), cic=1-.25*si, titre=.12*t, dus=.05*t, kiz=.42*si, ez=n+.05*fi*(1-si)-.19*si+.05*sn(f*1.5)*ka+yay(f, 328, .05), ince=-.10*ka*abs(sn(f*.8))-.16*si, lid=max(kp, yum(f, 351, 355)), mutlu=False, gx=k_(f, (309, .55), (313, .7), (317, -.7), (322, 0), (336, 0), (341, .5)), gz=k_(f, (309, -.6), (316, 0), (324, -1), (335, -1), (340, .1), (348, .6)), pup=k_(f, (309, .28), (326, .45), (337, .45), (341, .66)), mo=k_(f, (309, .7), (322, .3), (330, .2), (337, .25), (341, .9), (349, .6), (353, .34), (366, .40)), mc=k_(f, (309, -.5), (330, -.1), (336, 0), (341, 1), (349, .8), (354, -.4)), mw=k_(f, (309, .9), (326, .55), (336, .6), (341, 1.1), (354, 1.35)), dis=k_(f, (350, 0), (353, 1)), kas=k_(f, (309, 1.3), (326, .5), (337, 0), (348, -.3), (354, -1.1)), kasy=k_(f, (309, 1), (328, .6), (340, 1.1), (352, -.1)))
        P.pose(D.dunya(R)+Vector((0, -.01, .095)), sc=.25, yaw=-.2, L=(-.80, -.35, .30), R=(.80, -.35, .30), ez=n*2, lid=max(.35, kirp(f, 332)), gx=-.6, gz=k_(f, (340, .5), (350, -.6)), mo=k_(f, (344, 0), (352, .4)), mc=k_(f, (340, .6), (352, 0)), mw=.9, kas=1.1, kasy=.6); camera((.26, -4.8, .66), (.16, 0, .87), 29, fst=2.6)
    elif sh == 7:
        # --- fiskiye
        i_ = sum(yum(f, a+1, b-1) for a, b in PM)/3; po = pompa(f, *PM); b_ = [back(ur(f, a+4, b+3), 2.2) for a, b in PM]; sc = .25+.30*b_[0]+.36*b_[1]+.42*b_[2]; haz = max([yum(f, a-4, a-1)*(f < a) for a, _ in PM]); so = yum(f, 428, 434); t = sn(f*2.7)*(370 < f < 430)
        pp = ark((.53, -.40, 1.26), (0, -.12, 1.98), yum(f, 367, 377), .18); pp.z += .05*po*abs(sn(f*.9))-.10*(b_[1]+b_[2]); P.pose(pp, sc=sc, yan=.05*sn(f*.5)*po, L=(-.84, -.3, .55+.12*po), R=(.84, -.3, .55+.12*po), ez=n+.05*sn(f*1.2)*po, lid=max(k_(f, (367, .3), (382, 0)), kirp(f, 393)), gx=0, gz=-.8, pup=k_(f, (367, .5), (380, .34), (396, .45), (416, .66)), mo=k_(f, (367, .3), (379, .3), (383, .7), (396, .6), (414, 1.0), (436, .95)), mc=k_(f, (367, .2), (380, -.2), (396, .6), (412, 1)), mw=k_(f, (367, .8), (382, .6), (412, 1.1)), kas=k_(f, (367, 1), (396, .4), (412, .1)), kasy=k_(f, (367, .5), (382, 1.2)))
        L = kv(f, (367, (-.60, -.35, .72)), (376, (-.70, -.22, 1.02)), (430, (-.72, -.22, 1.04)), (436, (-.66, -.25, .60))); R = kv(f, (367, (.53, -.40, 1.08)), (377, (.70, -.22, 1.02)), (430, (.72, -.22, 1.04)), (436, (.66, -.25, .60)))
        D.pose((.008*t, 0, 0), L=L, R=R, cic=.75+.25*yum(f, 377, 381)-.25*so, dus=.35*so, titre=.05*t*po, ince=-.16*(1-yum(f, 378, 384))+1.0*i_, kuru=.62*i_, kiz=.42*(1-i_), ez=n+.10*po-.13*haz-.05*so, lid=1-so, mutlu=False, gx=.3*sn(f*.9)*so, gz=.6, pup=.5, mo=k_(f, (367, .4), (378, .4), (382, .55), (429, .45), (434, .35)), mc=k_(f, (367, -.4), (429, -.3), (435, .8)), mw=k_(f, (367, 1.3), (429, 1.2), (434, .8)), dis=1-so, kas=k_(f, (367, -1.1), (428, -.8), (434, .9)), kasy=k_(f, (367, 0), (434, .5)))
        FS(f, (Vector((0, -.12, 1.33)), D.dunya(Vector(L)+Vector((0, 0, .1))), D.dunya(Vector(R)+Vector((0, 0, .1)))), pp+Vector((0, .02, .20*sc)), min(1, po)*(1-.5*yum(f, 420, 430))); GN(f, (-8.5, 60, 23), 3.2); camera((0, -6.5, .80), (0, 0, 1.47), 33, fst=3.6)
    elif sh == 8:
        # --- kocaman golge
        gk = ur(f, 440, 460); gc = ur(f, 446, 466); pk = [back(ur(f, a, a+7), 2.6) for a in (484, 495, 506)]; ic = 1-sum(pk)/3*1.14; hop = max(0, sn((f-512)*.5))*.09*(f > 512); FL, FR, zz, sl = yuru(f, .95, .20, .12); a = 1-yum(f, 457, 461); FL, FR = ayaklar(FL, FR, .13); FL = (FL[0], FL[1]*a, FL[2]*a); FR = (FR[0], FR[1]*a, FR[2]*a); kx = -2.1+1.32*(1-(1-gk)**1.5); se = yum(f, 474, 482)
        P.pose((0, .15, 1.76+.03*sn(f*.15)), sc=1.30, L=(-.84, -.3, .50), R=(.84, -.3, .50), ez=n*1.5+yay(f, 437, .05), yan=.03*sn(f*.12), lid=kp, gz=-.9, gx=k_(f, (437, 0), (444, -.6), (456, .6), (466, 0)), pup=.66, mo=k_(f, (437, .9), (470, .5), (480, .9)), mc=1, mw=1.05, kasy=.7)
        K.pose((kx, -.35, 0), yaw=k_(f, (440, .95), (456, .7), (463, .15)), yan=sl*a+.05*sn(f*.18)*(1-a), sc=.80, FL=FL, FR=FR, kay=zz*a+.05*se*abs(sn(f*.35)), L=kv(f, (440, (-.50, -.3, .85)), (456, (-.50, -.3, .85)), (466, (-.36, -.32, .42)), (476, (-.36, -.32, .42)), (484, (-.52, -.2, 1.05))), R=kv(f, (440, (.50, -.3, .85)), (456, (.50, -.3, .85)), (466, (.36, -.32, .42)), (476, (.36, -.32, .42)), (484, (.52, -.2, 1.05))), ez=n-.12*yay(f, 460, 1., .7), kuyruk=f*.2, lid=max(kirp(f, 492), yum(f, 461, 465)*(1-yum(f, 474, 477))), mutlu=True, gz=k_(f, (474, 0), (478, .9)), gx=.2, pup=.6, mo=k_(f, (440, .7), (458, .7), (464, .35), (474, .3), (480, .95)), mc=1, kas=0, kasy=.6)
        cx = 2.3-1.50*(1-(1-gc)**1.6); C.pose((cx, -.42, C.r+.045+.05*abs(sn(f*.8))*(gc < .8)+.05*se*abs(sn(f*.31+1))), (cx-.80)/C.r, yaw=-.15, ez=n-.08*yay(f, 466, 1., .8), lid=max(kirp(f, 488), yum(f, 468, 471)*(1-yum(f, 478, 481))), mutlu=True, gx=-.4, gz=k_(f, (466, 0), (482, .7)), pup=.6, mo=k_(f, (446, .7), (468, .6), (472, .3), (482, .9)), mc=1, kasy=.6)
        D.pose((0, -.05, hop), L=kv(f, (437, (-.60, -.25, .40)), (484, (-.58, -.25, .42)), (502, (-.56, -.28, .42)), (510, (-.40, -.56, .38)), (518, (-.15, -.56, .33))), R=kv(f, (437, (.60, -.25, .40)), (484, (.58, -.25, .42)), (502, (.56, -.28, .42)), (510, (.40, -.56, .38)), (518, (.15, -.56, .33))), cic=.70+.30*pk[0], dus=.45*(1-pk[0]), tepe=.75, bx=.11*sn(f*.17)*max(0, min(1, ic)), ince=ic, kuru=.62*max(0, min(1, ic)), ez=n+.05*pompa(f, (484, 491), (495, 502), (506, 513)), lid=max(kp, k_(f, (437, .42), (478, .42), (484, 0))), gx=k_(f, (437, -.5), (450, .4), (464, -.4), (478, 0)), gz=k_(f, (437, .3), (474, .2), (480, 1), (512, .6)), pup=.55, mo=k_(f, (437, .3), (474, .25), (483, .5), (512, 1.0)), mc=k_(f, (437, .8), (520, 1)), kas=k_(f, (437, .8), (490, .3)), kasy=k_(f, (437, .4), (486, 1)))
        Y(f, 466, (0, -.30, 1.84), k_(f, (466, .2), (480, 1)), (0, -.05, .42, 1.30), 1.12); ogle(fill=70, key=105, amb=.70); camera((0, -6.7, 1.90), (0, 0, 1.33), 32, fst=4)
    else:
        # --- mutlu yigin
        ya = yum(f, 524, 536); sal = sn(f*.12)
        P.pose((.02*sal, .42, 1.50-.12*ya+.015*sn(f*.17)), sc=1.12, L=kv(f, (521, (-.84, -.3, .5)), (536, (-.70, -.62, .02))), R=kv(f, (521, (.84, -.3, .5)), (536, (.70, -.62, .02))), dirL=(-.14, -.1, .02), dirR=(.14, -.1, .02), yan=.025*sal, ez=n*1.4-.07*yay(f, 535, 1.), lid=max(kp, yum(f, 538, 543)), mutlu=True, gz=-.9, pup=.66, mo=k_(f, (521, .9), (538, .6), (546, 0)), mc=1, mw=1.05, kasy=.6)
        D.pose((0, -.18, 0), L=(-.15, -.56, .33), R=(.15, -.56, .33), cic=1, tepe=.86, ince=-.14, bx=.03*sal, ez=n*1.3-.05*yay(f, 536, 1.), lid=max(kp, k_(f, (521, 0), (540, 0), (546, 1), (574, 1), (578, 0), (592, 0), (596, 1))), mutlu=True, gz=k_(f, (521, .9), (538, .9), (574, 0)), pup=.66, mo=k_(f, (521, .9), (540, .6), (548, 0), (574, 0), (580, .7), (592, .6), (597, 0)), mc=1, mw=1.05, kas=.35, kasy=.7)
        K.pose((-.66, -.42, 0), yaw=.28, yan=.16*yum(f, 530, 542)+.02*sal, sc=.74, FL=(-.13, 0, 0), FR=(.13, 0, 0), L=(-.36, -.32, .42), R=kv(f, (521, (.40, -.3, .5)), (542, (.42, -.20, .60))), ez=n, kuyruk=f*.12, lid=max(kirp(f, 533), yum(f, 546, 551)), mutlu=True, gx=.5, gz=.4, pup=.6, mo=k_(f, (521, .8), (550, 0)), mc=1, kasy=.5)
        C.pose((.70, -.52, C.r+.045), -.10+.03*sal, yaw=-.22, ez=n, lid=max(kirp(f, 540), yum(f, 552, 557)), mutlu=True, gx=-.5, gz=.6, pup=.6, mo=k_(f, (521, .8), (556, 0)), mc=1, kasy=.5)
        Y(f, 466, (0, -.05, 1.62), .55*(1-yum(f, 521, 548)), (0, -.05, .42, 1.30), 1.0); ogle(fill=70, key=105, amb=.70); camera((0, -6.2-.35*yum(f, 540, 600), 1.25), (0, 0, 1.21), 30, fst=3.6)
if __name__ == '__main__': calistir(pose)
