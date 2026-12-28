"""UYKUSUZ AY 2: HORULTU - Ay sonunda uyur ama oyle horlar ki nefesi koyunlari surukler; Pitir horultuyu trompet cicegiyle ninniye cevirir.
1  1-58    Ay'in dibinde uyuyan Pitir ve Minik: nefes al -> agza dogru surukleme, ver -> kameraya savrulma
2  59-120  Pitir cit diregine tutunur, bayrak gibi ucar; Minik top gibi yuvarlanir; diregin dibindeki trompet cicegi ruzgarda 'tuu' der (ipucu)
3  121-152 uc torbali yuz, bos bakis, her horultuda ayni yana savrulur
4  153-210 kulaga papatya tikarlar, gulumserler... papatyalar mermi gibi firlar
5  211-288 Topak kicin kicin agza yapisir: sessizlik; Ay siser, pop! Topak firlar
6  289-318 uc kafa ucan Topak'i izler
7  319-368 trompet cicegi yine 'tuu': Pitir'in kulagi dikilir, fikir
8  369-424 cicek agzinda, ruzgara karsi yurur, nefes alista cicegi Ay'in agzina takar
9  425-494 horultu ninniye doner, notalar ucusur
10 495-546 Sirik agac gibi devrilir, Minik coker, Pitir esner
11 547-612 hepsi uyur; Topak gokten uyuyarak duser... ve horlamaya baslar. Pitir tek gozle kameraya bakar"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koyun_kit import *
KARE = 612
KESME = (58, 120, 152, 210, 288, 318, 368, 424, 494, 546)
POZ = [(1, .88), (58, .88), (59, 1.), (120, 1.), (121, 1.05), (152, 1.05), (153, .88), (210, .88), (211, .76), (288, .76), (289, 1.05), (318, 1.05), (319, 1.03), (368, 1.03), (369, 1.), (424, 1.), (425, .88), (494, .88), (495, 1.04), (546, 1.04), (547, .93), (612, .93)]
KAPAK = 242
P, T, S, M = PITIR, TOPAK, SIRIK, MINIK; kapi(0); yayli((0, 0, 0), .5, False)
H = lambda x, y: float(tepe_h(x, y))
# ---- goz alti torbalari (koyunlar)
TOR = {}
for K in SURU:
    B = K.bas; mt = pbr('ktor', '#a07cc4', .7, Emission_Color='#a07cc4', Emission_Strength=.06); TOR[K] = []
    for k in (-1, 1): A = np.linspace(pi*1.18, pi*1.82, 13); X = k*B.aral+B.gr*1.16*np.cos(A); Z = B.yz+B.gr*1.16*np.sin(A)*1.05; TOR[K].append(tube('ktor', [(a, B.yuzey(a, b)+.004, b) for a, b in zip(X, Z)], .026*np.sin(np.linspace(.08, pi-.08, 13))**.8, mt, B.f))
# ---- kulak papatyalari
KP = {}
for K in (P, S, M):
    for k in (-1, 1): q = kopya(CICEK[0], K.bas.ic); q.location = (k*.235, -.085, .475); q.rotation_euler = (1.25, 0, k*.55); q.scale = (2.0,)*3; KP[K, k] = q
UP = [kopya(CICEK[0]) for _ in range(6)]
# ---- trompet cicegi: ekseni +z, sap ucu asagida; agiz (0,0,.47)
def trompet(ad, parent=None, sap=.55, olc=1.25):
    g = empty(ad, parent); ic = empty(ad+'i', g); pr = [(.028, 0), (.05, .06), (.058, .16), (.075, .27), (.12, .36), (.20, .425), (.275, .45), (.285, .462), (.262, .466), (.19, .445), (.105, .375), (.055, .27), (.02, .18)]; n = 60; a = np.linspace(0, TAU, n, False); v = []
    for r, z in pr: w = sst(.10, .28, r); rr = r*(1+.13*w*np.cos(5*a)); v.append(np.stack([rr*np.cos(a), rr*np.sin(a), z-.035*w*np.cos(5*a+pi)-.03*w], -1))
    k = len(pr); o = mesh(ad+'h', np.concatenate(v), [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1], tuple(range((k-1)*n, k*n))], mtrd, ic); o.data.materials.append(mtri)
    for i, p in enumerate(o.data.polygons): p.material_index = int(i >= 9*n)
    sp = tube(ad+'s', bez([(0, 0, .03), (0, 0, -sap*.4), (.05, 0, -sap*.7), (.02, 0, -sap)], 10), .022, mtrs, g); sphere(ad+'k', .055, mtrs, ic, (0, 0, .015), 18, (1, 1, .8))
    y = sphere(ad+'y', .13, mtrs, g, (.13, 0, -sap*.55), 18, (1, .45, .14)); y.rotation_euler = (0, -.5, 0); g.scale = (olc,)*3; return g, ic
mtrd = dokulu('trd', '#ff4f9a', '#ff86bd', .6, 4, .2, .01, .2, .2, .12); mtri = pbr('tri', '#ffd84a', .6, Emission_Color='#ffc93c', Emission_Strength=.25); mtrs = kil('trs', '#4fc46a', '#6fdc82')
TD = [trompet('td0', None, .60, 1.0), trompet('td1', None, .42, .8)]; TP = trompet('tp', P.bas.f, .30, 1.15); TA = trompet('ta', AY.k.f, .20, 1.7); TU = trompet('tu', None, .20, 1.7)      # tu: agizdan agiza ucan cicek
TP[0].location = (.02, P.bas.yuzey(0, .16)-.05, .150); TP[0].rotation_euler = (pi/2-.35, 0, 0); TA[0].location = (0, AY.k.yuzey(0, 1.06)-.16, 1.08); TA[0].rotation_euler = (pi/2-.30, 0, 0)
def dikili(f, u, pos=(0, 0), gor=True, acik=0., al=1.):
    """yerdeki iki trompet cicegi; u ruzgar (+ aya dogru), acik: cicek nabzi"""
    for (g, ic), (dx, dy, h, y) in zip(TD, ((0, 0, .60, .1), (.22, .14, .34, -.4))):
        show(g, gor); x_, y_ = pos[0]+dx, pos[1]+dy; g.location = (x_, y_, H(x_, y_)+h*al); g.rotation_euler = (.85-.30*u+.05*sn(f*.9)*abs(u), y*.4+.06*sn(f*.7+dx), 0); ic.scale = (1+.22*acik, 1+.22*acik, 1-.10*acik)
# ---- notalar
def nota(i):
    g = empty('nt%d' % i); m = pbr('ntm%d' % (i % 3), ('#ffd24a', '#7fe8ff', '#ff9ad0')[i % 3], .35, Coat_Weight=.4, Emission_Color=('#ffc93c', '#5fd8ff', '#ff7ac0')[i % 3], Emission_Strength=.45); q = sphere('nb', .085, m, g, (0, 0, 0), 20, (1.25, .7, .92)); q.rotation_euler = (0, -.35, 0); tube('ns', [(.085, 0, .02), (.085, 0, .36)], .018, m, g)
    if i % 2: q = sphere('nb', .085, m, g, (.28, 0, .02), 20, (1.25, .7, .92)); q.rotation_euler = (0, -.35, 0); tube('ns', [(.365, 0, .04), (.365, 0, .40)], .018, m, g); tube('nk', [(.085, 0, .355), (.365, 0, .395)], .034, m, g)
    else: tube('nk', bez([(.085, 0, .35), (.13, 0, .27), (.23, 0, .27), (.20, 0, .15)], 10), np.linspace(.032, .012, 10), m, g)
    return g
NOT = [nota(i) for i in range(9)]
def notalar(f, zam, c, yon=(0, -.6, 1.), omur=42, yay_=.9):
    """zam: cikis kareleri; c cikis noktasi; notalar kivrilarak yukselir"""
    [show(n, False) for n in NOT]
    for i, z0 in enumerate(zam):
        t = (f-z0)/omur
        if not 0 <= t < 1: continue
        n = NOT[i % 9]; show(n, True); e = 1-(1-t)**1.6; s_ = (-1)**i; n.location = Vector(c)+Vector(yon)*e*1.5+Vector((s_*(.25+.12*(i % 3))*e*2.0*yay_+.10*sn(f*.16+i), 0, 0)); q = back(min(1, t*6))*min(1, (1-t)*5)*(1.05 if omur > 30 else .72); n.scale = (max(.001, q),)*3; n.rotation_euler = (0, .25*sn(f*.13+i*2), 0)
# ---- ruzgar: taç yapraklari + hava cizgileri
_my = pbr('yapm', '#ffd9f2', .6, Emission_Color='#ffc7ef', Emission_Strength=.55); YAP = [sphere('yap', .05, _my, None, seg=12, scale=(1, .22, .62)) for _ in range(22)]; _r2 = np.random.default_rng(11); YK = _r2.uniform(0, 1, (22, 4))
_mc = glow('cizgi', '#d9d2ff', .9); CZ = [tube('cz', [(0, 0, 0)]*14, .01, _mc) for _ in range(9)]; CK = _r2.uniform(0, 1, (9, 4))
def ruzgar(f, faz, g, a, b, gen=1.1, boy=1.7, kal=.011, cz=True):
    """faz: birikimli yol (nefes alista artar, veriste azalir); g 0..1 siddet; b: Ay'in agzi, a: karsi uc; gen: a ucundaki yayilma"""
    a, b = Vector(a), Vector(b); D = b-a; show(YAP+CZ, g > .04)
    if g <= .04: return
    def yer(t, k): r = gen*(1-t)**.8+.12; an = k[0]*TAU+t*1.6; return a+D*t+Vector((cs(an)*r*(.62+.45*k[1]), 0, sn(an)*r*.8*(.62+.45*k[1])))
    for o, k in zip(YAP, YK): t = (k[2]+faz*(.7+.6*k[3])) % 1; o.location = yer(t, k); q = min(1, g*1.4)*min(1, t*8, (1-t)*8)*(.7+.6*k[3]); o.scale = (max(.001, q), max(.001, .22*q), max(.001, .62*q)); o.rotation_euler = (faz*20+k[0]*6, faz*14+k[1]*6, 0)
    for o, k in zip(CZ, CK): t = (k[2]+faz*(.9+.4*k[3])) % 1; q = g*cz*min(1, t*5, (1-t)*5); L_ = .16*boy; settube(o, [yer(min(1, max(0, t+(u-.5)*L_)), k)+Vector((0, 0, .02*sn(u*4+f*.3))) for u in np.linspace(0, 1, 14)], kal*q*np.sin(np.linspace(.05, pi-.05, 14))+1e-4)
def ruz_yok(): show(YAP+CZ, False)
# ---- horlayan ay.  n: + nefes alis (0..1), - veris
def hay(f, n, pos, **k):
    i, v = max(0, n), max(0, -n); tit = sn(f*2.6)
    d = dict(lid=1., mutlu=False, torba=False, mo=.16+1.15*i+v*(.34+.13*tit), mw=.50+.55*i+v*(.10+.06*tit), mc=0., mz=.15*i+.05*v*tit, ez=.055*i-.045*v, egil=-.05*i+.07*v, kas=.25+.6*i, kasy=.7*i, sal=-.25+.35*sn(f*.1), uc=-.10*i+v*(1.15+.18*tit), alt=0., L=None, R=None); d.update(k); AY.pose(pos, **d)
    for o, s_ in zip(AY.k.yan, (1, 1)): o.scale = tuple(x*(1+.55*k.get('_y', 0)) for x in (1.05, .2, .7))
def agiz(pos): return Vector(pos)+Vector((0, -1.46, 1.08))
# ---- koyun yardimcilari
def ko(K, pos, yaw, tor=True, ruz=0., devir=0., kp=(0, 0), **k):
    """koyun + torba + ruzgarda percem (ruz + arkaya) + devrilme (kok y ekseni) + kulak papatyasi"""
    K.pose(pos, yaw, **k); show(TOR[K], tor); K.sac.rotation_euler = (-.22*ruz, 0, 0); K.sac.scale = (1, 1+.10*abs(ruz), 1-.06*abs(ruz)); K.kok.rotation_euler = (0, devir, yaw)
    for j, h in enumerate((-1, 1)):
        if (K, h) in KP: show([KP[K, h]], kp[j] > .02); KP[K, h].scale = (2.0*max(.01, kp[j]),)*3
def yer(x, y, z=0.): return Vector((x, y, H(x, y)+z))
YAT = {(a, b): (0, -.15 if b < 0 else .10, .03) for a in (-1, 1) for b in (-1, 1)}
def uyku(K, f, x, y, yaw, q=0., z=0., **k):
    d = dict(kay=-.22-(.26 if K is S else 0), ez=.03*sn(f*.105+q), ayak=YAT, begil=.14, lid=1, mutlu=False, mc=.5, kul=-.4, tor=False); d.update(k); ko(K, yer(x, y, z), yaw, **d)
def ucur(t):
    """cicek Pitir'in agzindan (t 0) Ay'in agzina (t 1) ucar; havada tepe uzerinden yarim takla atar"""
    [show(q[0], True) for q in (TP, TA, TU)]; bpy.context.view_layer.update(); (l0, q0, s0), (l1, q1, s1) = [q[0].matrix_world.decompose() for q in (TP, TA)]; Z = Vector((0, 0, 1)); I = Vector((0, 0, 1)).rotation_difference(Vector((0, 0, 1))); u = Vector((0, 0, 1))
    R0, R1 = [(q @ Z).rotation_difference(u) for q in (q0, q1)]; q = I.slerp(R0, 2*t) @ q0 if t < .5 else R1.slerp(I, 2*t-1) @ q1
    g = TU[0]; g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = q; g.location = l0.lerp(l1, t)+Vector((0, 0, .34*sn(pi*t))); g.scale = s0.lerp(s1, t)
def pose(f):
    sh = 1+sum(f > c for c in KESME); bulutlar(f); [k.gizle() for k in SURU]; [show(TOR[k], False) for k in SURU]; show(list(KP.values()), False); show(UP, False); AY.gizle(); dikili(f, 0, gor=False); tpg = tag = False; tu = 0; notalar(f, (), (0, 0, 0)); ruz_yok()
    A0 = (.15, 7.3, -.28); AG = agiz(A0); g = kirp
    if sh == 1:
        gece((0, 5.6, 1.2), 1.45); camera((.0, -.7, 1.55), (.05, 6, 1.42), 38)
        n = k_(f, (1, .0), (6, .12), (14, 1), (27, 1), (33, -1), (50, -.9), (58, -.2)); fa = k_(f, (1, 0), (8, 0), (28, 1.25), (31, 1.25), (52, -.3)); hay(f, n, A0)
        ruzgar(f, fa, abs(n), (0, 1.8, .9), AG, cz=False)
        a = yum(f, 9, 27); b = ur(f, 31, 47); b = 1-(1-b)**1.7
        for K, x0, y0, yw, q in ((P, -.58, 4.75, .30, 0), (M, .62, 4.95, -.30, 1.)):
            aa = yum(f, 9+q*2, 28); x = x0*(1-.35*aa)*(1-b)+b*x0*.86; y = (y0+.75*aa)*(1-b)+b*(3.35+.25*q); z = .22*aa*(1-b)+.75*sn(pi*b)*(.8+.2*q); uy = f < 12+q*2
            if uy: uyku(K, f, x, y, yw, q)
            elif f < 31: ko(K, yer(x, y, z), yw*(1-aa), tor=False, ruz=-aa, kay=-.1*(1-aa), egil=.18*aa, ez=.10*aa, ayak={(s_, b_): (0, -.24*aa+.05*sn(f*1.9+s_+b_), .04) for s_ in (-1, 1) for b_ in (-1, 1)}, pup=.32, kas=1.2, kasy=.6, mo=.75*aa, mc=-.5, mw=.9, kul=.2+.5*aa, can=.6*sn(f*1.3))
            else: lan = max(0, f-47); ko(K, yer(x, y, z), yw*b*.6, tor=False, ruz=1.*(1-ur(f, 46, 54)), egil=-.35*sn(pi*b)+.0, ez=.16*(1-b)-.24*soner(f, 47, 4)*(f >= 47), ayak={(s_, b_): (0, .20*sn(pi*b)*b_-.05, .10*sn(pi*b)) for s_ in (-1, 1) for b_ in (-1, 1)}, pup=.3, kas=1.2, kasy=.8, mo=1.0*(1-.6*ur(f, 47, 52)), mc=-.3, mw=.9, kul=1.2*(1-b)-.5*b, can=.9*sn(f*1.1)*(1-ur(f, 47, 58)), byaw=(.35 if K is P else -.35)*yum(f, 49, 55), gx=.7*yum(f, 49, 55)*(1 if K is P else -1), begil=-.05)
    elif sh == 2:
        gece((0, .4, 1.1), 1.4); PD = Vector((-.58*_c2, -.58*_s2, 0)); PD.z = H(PD.x, PD.y); AP = (2.25, 4.5, -.05); kx = k_(f, (82, -.05), (95, -.72)); camera((kx-.02, -7.2, 1.30), (kx, 0, 1.16), 32)
        n = k_(f, (59, .75), (64, 1), (82, 1), (89, -1), (110, -1), (119, -.2)); fa = k_(f, (59, 0), (83, 1.5), (87, 1.5), (112, -.4)); hay(f, n, AP, yaw=-.72); mz_ = Vector((1.3, 3.3, 1.05)); ruzgar(f, fa, abs(n), (-1.9, -1.6, .9), mz_, .9)
        # Pitir direk etrafinda bayrak: once Ay'a dogru (saga), sonra disari (sola)
        th = math.radians(k_(f, (83, 68), (93, -98))); yon = Vector((sn(th), cs(th), 0)); fl = sn(f*1.5); us = min(1, abs(n)+.25)*(1-.85*yum(f, 111, 119)); ks = yum(f, 85, 92); d_ = .74+.05*us
        pos = PD+yon*d_; pos.z = H(pos.x, pos.y)+(.32+.03*fl)*us+.18*sn(pi*ur(f, 83, 93)); yw = math.atan2(-yon.x, yon.y); al = {(s_, -1): (-s_*.08, -.17, .40-.10*us) for s_ in (-1, 1)}; al.update({(s_, 1): (s_*.03, .34*us, (.36+.13*sn(f*1.6+s_*.9))*us) for s_ in (-1, 1)})
        ko(P, pos, yw, tor=False, ruz=-us, egil=(-.16+.10*fl)*us, yan=.10*sn(f*1.1)*us, ez=.10*us, ayak=al, kuyr=1.0*sn(f*2.1)*us, pup=.32, kas=1.2, kasy=.6, mo=(.75+.12*sn(f*1.8))*us, mc=-.5, mw=1.0, dis=.7, kul=.5+.6*sn(f*1.9)*us, byaw=.62*(1-ks)-.95*ks, byan=.10*sn(f*.9)*us, can=1.0*sn(f*1.4)*us, gx=.2-.5*ks)
        t1, t2 = ur(f, 62, 79), ur(f, 92, 108)       # Minik top gibi: once saga, sonra sola
        if 0 < t1 < 1 or 0 < t2 < 1:
            x = -2.4+4.9*t1 if f < 85 else 2.5-4.9*t2; y = -1.5; hz_ = .58+.30*abs(sn(x*2.2)); ko(M, (x, y, 0), .0, tor=False, ayak={(s_, b_): (0, -.05*b_, .16) for s_ in (-1, 1) for b_ in (-1, 1)}, pup=.3, mo=.9, mc=-.3, kas=1., kul=.8, sc=.9); R_ = Matrix.Rotation(x*2.0, 3, 'Y'); M.kok.rotation_euler = R_.to_euler(); M.kok.location = Vector((x, y, H(x, y)+hz_))-R_ @ Vector((0, 0, .54))
        dikili(f, n, (-.30, -2.15), True, max(0, kirp(f, 94, 102, n=5)), .40)
        if f > 90: notalar(f, (93, 101), (-.25, -2.45, .62), (.1, -.1, .75), 26, .25)
    elif sh == 3:
        gece((0, 4.4, 1.0), 1.15); camera((.0, .55, 1.12), (.0, 4.4, .92), 35); n = k_(f, (121, -.1), (127, -.1), (132, -1), (138, -1), (143, .0), (148, .9), (152, 1)); w = k_(f, (121, 0), (128, 0), (131, 1), (138, .8), (143, 0), (149, -.6), (152, -.7)); wt = w+.10*sn(f*2.3)*abs(w)
        for K, x, y, yw, q, lb in ((M, -.47, 5.05, .12, 1, .45), (S, .44, 5.35, -.10, 2, .55), (P, .0, 4.15, .0, 0, .40)): ko(K, yer(x, y), yw, ruz=1.2*w, byan=.26*wt, yan=.12*wt, bile=(.05*wt, 0, 0), ez=nef(f, q), lid=max(lb, kirp(f, 124+q*3)), pup=.36, kas=.5, kasy=-.3, mc=-.55, mw=.8, mo=.0, alt=.25, kul=-.5+.9*abs(w), can=.8*wt, gz=.0)
        ruzgar(f, k_(f, (121, 1), (128, 1), (142, 0), (152, .8)), abs(w), (0, 2.2, .8), (.1, 7, 1.2), .9)
    elif sh == 4:
        gece((0, 4.8, 1.2), 1.3); camera((-.25, .15, 1.75), (.02, 5.2, 1.14), 37); FR = 193
        n = k_(f, (153, .0), (176, .0), (182, .7), (190, 1), (194, -1), (206, -1), (210, -.6)); hay(f, n, A0); gu = yum(f, 178, 184)
        for K, x, y, yw, q, t0 in ((M, -.50, 5.15, .12, 1, 156), (S, .46, 5.40, -.10, 2, 162), (P, .0, 4.25, .0, 0, 168)):
            kp = tuple(back(ur(f, t0+4*j, t0+4*j+4)) if f < FR else 0 for j in (0, 1)); tk_ = yay(f, t0, .5, 1.3, .3)+yay(f, t0+4, .5, 1.3, .3); hu = yum(f, t0+8, t0+13)*(1-ur(f, FR-1, FR+1)); r_ = (f >= FR)*(1-ur(f, FR+12, FR+17)*.4); iz = max(0, n)
            ko(K, yer(x, y), yw, kp=kp, ruz=r_*1.1-.7*iz, ez=.10*tk_+nef(f, q), byan=.16*tk_+.05*sn(f*.2+q)*hu, begil=-.04*hu-.15*r_, lid=max(.42*(1-hu)*(1-r_), 1.0*(hu > .85)*(1-r_)*1., .9*hu*(1-r_)) if not r_ else 0, mutlu=True, pup=.28 if r_ else .4, mc=-.4*(1-hu)+1.*hu if not r_ else -.5, mo=.85*r_, mw=.9, kas=.5*(1-hu)+.7*r_, kasy=.9*r_, kul=.2-.3*iz+.9*r_+.10*sn(f*2)*r_, can=.7*sn(f*1.2)*max(r_, iz), kuyr=0)
            for j, h in enumerate((-1, 1)):
                u = UP[(q*2+j)]; t = f-FR
                if 0 <= t < 17: show([u], True); u.location = Vector((x+h*(.33+.085*t), y-.15-.10*t, H(x, y)+1.02+(.26 if K is S else 0)+.06*t-.0040*t*t)); u.scale = (2.0+.03*t,)*3; u.rotation_euler = (1.2+t*.5, t*.7*h, 0)
        ruzgar(f, k_(f, (176, 0), (192, 1.2), (194, 1.2), (210, -.4)), abs(n)*(f > 176), (0, 2.0, .9), AG)
    elif sh == 5:
        gece((0, 5.6, 1.2), 1.45); PL, PO = 232, 270; sis = k_(f, (PL+4, 0), (PO-1, 1)) if f < PO else 1-back(ur(f, PO, PO+7)); ti = sn(f*2.7)*yum(f, 254, PO-2)*(f < PO)
        camera(Vector((-.1, .35-.0*sis, 1.25))+sars(f, PO, .07, 4), (.1, 6, 1.42-.0*sis), 37); apos = Vector(A0)+Vector((.02*ti, 0, 0))
        if f < PL: n = k_(f, (211, .2), (217, 1), (PL, 1))
        elif f < PO: n = .55
        else: n = k_(f, (PO, -.6), (PO+3, -1), (280, -1), (288, .1))
        ex = dict(ez=-.02-.06*sis+.03*ti, mo=1.25, mw=1.62, uc=.5*sis+.3*ti, kas=.3+.9*sis, kasy=.5*sis+.2*ti, sc=1+.10*sis, _y=1.0*sis) if PL <= f < PO else dict(sc=1+.10*max(-.2, sis))
        y_ = ex.pop('_y', 0); hay(f, n, apos, **ex); [setattr(o, 'scale', (1.05*(1+.5*y_), .2*(1+1.2*y_), .7*(1+.5*y_))) for o in AY.k.yan]
        sk = 1+.10*sis if PL <= f < PO else 1; ag = apos+(agiz(A0)-Vector(A0))*sk; hed = ag+Vector((0, -.16, -.47))
        if f < PO:
            a = ur(f, 215, PL); a = a**1.8; p0 = yer(.34, 3.95); p = p0.lerp(hed, a); p.z += .10*sn(pi*a) ; hv = yum(f, 219, 226); kk = f >= PL; bak = k_(f, (PL+4, 0), (PL+9, -.8), (PL+15, -.8), (PL+20, .7), (PL+25, .7), (PL+30, 0))
            ko(T, p, 0, sc=.92-.14*a, tor=True, ruz=-a*(not kk), ez=(-.20*soner(f, PL, 4)*cs((f-PL)*.9) if kk else .10*a)+.03*ti, egil=.12*a*(not kk), ayak={(s_, b_): (0, (-.20*(1-hv)-.12*hv if not kk else -.10)+.05*sn(f*(1.7 if not kk else .35)+s_+b_), .02+.08*hv) for s_ in (-1, 1) for b_ in (-1, 1)}, pup=.32 if not kk else .45, kas=.9, kasy=.5 if not kk else .3, mo=(.2+.7*a) if not kk else .5*yum(f, 262, 268), mc=-.5 if not kk else k_(f, (PL+12, -.2), (PL+22, .8), (258, .8), (264, -.6)), mw=.8, gx=bak, gz=0 if not kk else .3*yum(f, 256, 262), byaw=.35*bak, lid=max(kirp(f, PL+2, PL+17), .0), kul=.3+.5*a*(not kk)-.2*kk+.5*ti, begil=.05, byan=.0)
        elif f < PO+9: t = (f-PO)/8; p = hed+Vector((.10*t, -3.9*t, 1.5*t+.35*sn(pi*t))); ko(T, p, 0, tor=True, sc=.80, ruz=1, ez=.20, egil=-.25, ayak=havada(.5, 1.6), pup=.28, kas=1, kasy=1, mo=1.2, mc=-.1, mw=1, kul=1.4)
        fa = k_(f, (211, 0), (PL, 1.5)) if f < PO else 1.5-.075*(f-PO); ruzgar(f, fa, max(0, n) if f < PL else 0 if f < PO else max(0, -n), (0, 1.6, .9), AG)
    elif sh == 6:
        gece((0, 4.4, 1.2), 1.2); camera((.05, .1, .85), (.0, 4.6, 1.30), 34); t = ur(f, 291, 306); bx = k_(f, (289, .0), (308, .0)); w = yum(f, 289, 299)
        for K, x, y, yw, q in ((M, -.50, 5.05, .12, 1), (S, .47, 5.30, -.10, 2), (P, .0, 4.25, .0, 0)): ko(K, yer(x, y), yw, ez=nef(f, q)+.06*w, begil=-.50*w+.42*yum(f, 309+q, 315+q), gz=1.0*w-.6*yum(f, 309+q, 315+q), gx=k_(f, (289, -.2), (306, .4)), byaw=k_(f, (289, -.25), (306, .30)), pup=.36, mo=.55*w*(1-yum(f, 310, 315)), mw=.6, mc=-.2, kas=.5, kasy=.7*w, lid=max(kirp(f, 311+q), .35*yum(f, 312, 317)), kul=.6*w)
        if f < 311:
            p = Vector((-.9, 7.5, 2.2)).lerp(Vector((1.7, 26, 9.6)), t**.8); s_ = 1.; ko(T, p, 0, tor=False, sc=max(.02, 1.15-0*t)*(1 if f < 308 else (311-f)/3), ayak=havada(.5, 1.5), mo=1.1, pup=.3, kasy=1); T.kok.rotation_euler = (f*.33, f*.21, 0)
        YP = CZ[:1]
        if 307 <= f < 316: q = sn(pi*(f-307)/9); show(PAR, True); PAR.location = Vector((1.7, 26, 9.9)); PAR.scale = (2.6*q,)*3; PAR.rotation_euler = (pi/2, .4*q, 0)
    elif sh == 7:
        gece((0, 4.2, .9), 1.1); camera((-.10, .35, 1.05), (.27, 4.4, .90), 34); n = k_(f, (319, 0), (325, -.1), (330, -1), (339, -1), (345, 0), (351, .6), (368, .1)); IDE = 344; w = max(0, -n); fark = yum(f, 333, 338); u = back(ur(f, IDE, IDE+5)); al = yum(f, 354, 360)
        cx, cy = .69, 4.25; ac = kirp(f, 332, 339, n=5); dikili(f, n*.8, (cx, cy), True, ac); notalar(f, (331, 338), (cx, cy-.35, 1.05), (.02, -.1, .75), 26, .22)
        ko(P, yer(-.08, 4.35), .10, ruz=1.0*w, ez=nef(f)+.12*yay(f, IDE, 1., .8, .15), lid=max(.45*(1-fark), kirp(f, 356)), byan=.12*w*(1-fark), byaw=.62*fark-.25*u*(f > IDE)*(1-al)+.10*al, gx=.9*fark*(1-min(1, u)*.8*(1-al)), gz=-.15*fark, begil=.05-.12*min(1, u)+.20*al, bile=(.06*al, -.06*al, 0), pup=k_(f, (333, .36), (339, .42), (IDE, .42), (IDE+5, .72)), kas=.5*(1-fark), kasy=1.0*fark, kul=-.4+.9*w*(1-fark), kulR=-.4+1.7*back(ur(f, 332, 337)), mc=k_(f, (330, -.5), (338, -.1), (IDE, -.1), (IDE+5, 1.)), mo=.55*min(1, u)*(1-yum(f, 354, 358)), mw=1.05, dis=.4, can=.5*yay(f, IDE, 1., .9, .1), kuyr=.7*sn(f*1.3)*min(1, u))
        ruzgar(f, k_(f, (322, 1), (345, 0)), w, (0, 2.0, .8), (.1, 7, 1.2), .9)
    elif sh == 8:
        gece((-.3, 5.3, 1.1), 1.35); TK = 408; A8 = (.35, 7.3, -.28); u = yum(f, 392, 412); camera((-4.0, 3.2, 1.15), (.0, k_(f, (369, 4.42), (396, 4.88)), 1.02), k_(f, (392, 43), (408, 46))); M8 = agiz(A8)
        n = k_(f, (369, -.8), (372, -1), (392, -1), (398, .2), (402, 1), (TK, .9), (TK+4, .10), (424, .12)); kp_ = yum(f, 403, 410); i8 = max(0, n); hay(f, n, A8, **(dict(mo=(.16+1.15*i8)*(1-kp_)+.26*kp_, mw=(.50+.55*i8)*(1-kp_)+.52*kp_, kasy=.7*i8*(1-kp_)+kp_*(.5*yay(f, TK, 1., .6, .1)*(f >= TK)+.1), ez=.055*i8*(1-kp_)-.03*yay(f, TK, 1., .8, .15)*(f >= TK)) if f >= 403 else {})); fa = k_(f, (369, 2.2), (395, .6), (398, .6), (TK, 1.4)); ruzgar(f, fa, abs(n) if f < TK else 0, (-.4, 2.2, .8), M8, .8)
        # yurur: ruzgara karsi agir agir, sonra nefesle ileri firlar
        y = k_(f, (369, 3.80), (394, 4.35)); at = ur(f, 398, TK)**1.6; hd = Vector((M8.x-.02, M8.y-1.27-.45*yum(f, 400, 407), M8.z-.62)); p = yer(-.28, y).lerp(hd, at); p.z += .12*sn(pi*at); v = max(0, -n); yw = pi-.25*(1-at)-.05
        if f >= TK+3: ge = yum(f, TK+3, 419); p = hd.lerp(yer(-.34, 4.22), ge); p.z += .18*sn(pi*ge)
        a = yuruyus(f, .75, .9) if f < 396 else {}; a.update(egil=.20*v-.12*sn(pi*at)) if f < 400 else a.update(egil=-.10*at*(1-yum(f, TK+5, 420)))
        if f >= 398: a['ayak'] = {(s_, b_): (0, .12*b_*sn(pi*min(1, at))+.03*sn(f*1.8+s_+b_)*(f < TK+4), .06*(f < TK+8)) for s_ in (-1, 1) for b_ in (-1, 1)}
        ge = yum(f, TK+4, 422); ko(P, p, yw+(-.0)*ge, ruz=1.1*v-.8*max(0, n)*(1-yum(f, 402, 409)), **a, begil=.10*v-.15*at, byaw=.62*(1-.6*at)+.75*ge, byan=.05*sn(f*1.9)*v, kas=k_(f, (395, -1.), (402, .2)), lid=.30*v, pup=.45, mc=k_(f, (403, .1), (411, 1.)), mo=0, kul=1.0*v+.12*sn(f*2)*v+.4*yum(f, 403, 411), can=.6*sn(f*1.1)*(1-yum(f, 404, 411)))
        tpg, tag = f < 402, f >= TK; tu = (f-401)/7 if 402 <= f < TK else 0; TP[1].scale = (1,)*3; TA[1].scale = (1+.08*yay(f, TK, 1., .9, .15)*(f >= TK),)*3
    elif sh == 9:
        gece((0, 5.6, 1.3), 1.45); u = yum(f, 425, 494); camera((-.35, .15+.35*u, 1.35), (.03, 6, 1.44), 39); n = k_(f, (425, .22), (431, .25), (436, -.35), (484, -.35), (490, 0), (494, .15)); ZN = [434, 441, 446, 451, 461, 466, 471, 476, 481]; nb = max(kirp(f, *[z+1 for z in ZN], n=4), 0)
        hay(f, n, A0, mo=.24, mw=.50, mc=.1, ez=.03*max(0, n*4)-.02*nb, yan=.05*sn((f-434)*.13), sal=.5*sn((f-434)*.13), uc=.25*nb, kas=.3, kasy=.25*nb); tag = True; TA[1].scale = (1+.20*nb, 1+.20*nb, 1-.10*nb); notalar(f, ZN, AG+Vector((0, -.95, .35)), (.0, -.2, 1.05), 44, 1.05)
        sw = sn((f-434)*.13)*yum(f, 436, 446); fark = yum(f, 435, 440)
        ko(P, yer(-.50, 4.55), .30, ez=nef(f)+.05*nb*.5, byan=.16*sw, byaw=k_(f, (425, .75), (438, .75), (450, .10)), gx=k_(f, (425, .8), (440, .8), (450, .1)), gz=k_(f, (425, .5), (440, .7), (452, .15)), begil=-.10, pup=.6, lid=max(.15*(1-fark), kirp(f, 444), k_(f, (452, 0), (459, 1.), (482, 1.), (488, .55))), mutlu=True, mc=k_(f, (430, -.1), (440, 1.)), mo=.45*kirp(f, 440, n=7), kasy=.8*fark*(1-yum(f, 452, 459)), kul=.6*fark, kuyr=.8*sn(f*.26), can=.3*sw)
        ko(M, yer(.54, 4.75), -.30, ez=nef(f, 1), byan=.16*sw, byaw=k_(f, (425, -.6), (445, -.6), (455, -.05)), gx=k_(f, (425, -.7), (445, -.7), (455, 0)), gz=.4, begil=-.08, pup=.5, lid=max(k_(f, (425, .4), (437, .1), (460, .15), (484, .75)), kirp(f, 447)), mc=k_(f, (433, -.4), (445, .8)), mo=.4*kirp(f, 442, n=8), kasy=.6*fark, kul=.4*fark)
    elif sh == 10:
        gece((0, 4.6, 1.0), 1.2); camera((.05, .15, 2.05), (.04, 4.7, .84), 37); D1, D2, D3 = 506, 516, 530; sw = sn((f-495)*.13+1.6)
        # Sirik agac gibi yana devrilir (saga)
        a = ur(f, D1, D1+9)**2; ro = 1.36*a-.16*yay(f, D1+9, 1., 1.1, .25)*(f >= D1+9); ps = yer(.04, 5.35)+Vector((.10*a, 0, .28*a)); 
        ko(S, ps, .0, tor=True, devir=ro*(1 if 1 else 0)*-1, ez=nef(f, 2)*(1-a), byan=(-.10*sw*(1-a)), lid=max(k_(f, (495, .6), (503, 1.)), .0), mutlu=False, mc=.6, mw=.8, kul=-.3, begil=.10*(1-a), kas=.3)
        b = yum(f, D2, D2+6); ko(M, yer(.50, 4.45), -.22, kay=-.22*b, ayak={k_2: (0, v_[1]*b, v_[2]*b) for k_2, v_ in YAT.items()}, ez=-.14*soner(f, D2+6, 4)*(f >= D2+6)+nef(f, 1), begil=.12*b, byan=-.14*b+.10*sw*(1-b), lid=k_(f, (495, .55), (504, .75), (508, .3), (D2, 1.)), mutlu=False, mc=.6, mo=0, kul=-.4*b)
        e = sn(pi*ur(f, 511, 528)); c = yum(f, D3, D3+7); ko(P, yer(-.39, 4.25), .16, kay=-.20*c, ayak={k_2: (0, v_[1]*c, v_[2]*c) for k_2, v_ in YAT.items()}, ez=-.12*soner(f, D3+7, 4)*(f >= D3+7)+nef(f)+.06*e, begil=-.22*e+.14*c, byan=.16*c+.08*sw*(1-c), lid=max(k_(f, (495, .45), (510, .5), (512, .5), (518, 1.), (526, 1.), (529, .7), (D3+4, 1.)), 0), mutlu=False, mo=1.1*max(0, e)**.7 if 511 < f < 528 else 0, mw=.95-.1*e, mc=.6 if e < .1 else .1, kas=.4, kasy=.5*e, kul=-.3-.3*c, can=.3*sn(f*.5)*(1-c)); notalar(f, (488, 496, 504, 512, 520, 528), (.9, 5.6, 1.3), (-1.0, -.4, .55), 46, .3)
    else:
        gece((0, 5.6, 1.2), 1.45); camera((.02, -.35, 1.6), (.05, 6, 1.42), 41); LD = 562; HR = 582; ho = sn((f-547)*.105); n0 = k_(f, (547, .1), (553, .2), (560, -.3), (580, -.3), (590, .1), (612, .2))
        hay(f, n0, A0, mo=.22, mw=.48, mc=.1, yan=-.04, uc=.12*ho, sal=.3*ho); tag = True; nb = kirp(f, 551, 557, 563, 569, 575, 581, n=4); TA[1].scale = (1+.16*nb, 1+.16*nb, 1-.08*nb); notalar(f, (537, 545, 553, 561, 569, 577), AG+Vector((0, -.95, .35)), (.15, -.2, 1.0), 42, .9)
        zp = yay(f, LD, 1., .8, .18); hz = abs(zp)*.10; hr = k_(f, (HR, 0), (HR+7, 1), (HR+13, 1), (HR+18, -.8), (606, -.7), (612, 0)); i_ = max(0, hr); v_ = max(0, -hr); ti = sn(f*2.6)
        # Topak gokten iner, on orta sagda
        tx, ty = .66, 4.55; t = ur(f, 550, LD); z = 5.2*(1-t**1.8) if f < LD else .55*abs(sn(pi*ur(f, LD, LD+9)))*(1-ur(f, LD, LD+9))
        if f >= 550: ko(T, yer(tx, ty, z), -.28, tor=False, sc=.86, kay=-.26, ayak=YAT, ez=(.10 if f < LD else -.30*soner(f, LD, 4)*cs((f-LD)*.8))+.05*i_-.04*v_, begil=.10-.10*i_, byan=-.12+.03*ti*v_, lid=1, mutlu=False, mc=.4 if f < HR-1 else 0, mo=0 if f < HR-1 else .15+.85*i_+v_*(.35+.15*ti), mw=.7+.3*i_, kul=-.3 if f >= LD else 1.2, byaw=-.10)
        uy = back(ur(f, 592, 596)); bk = min(1, uy); cek = .10*i_-.08*v_
        ko(P, yer(-.52+cek, 4.45, hz), .28, tor=f > 588, ruz=0, kay=-.20, ez=.03*ho+.10*zp*.5, ayak=YAT, begil=.12-.12*bk, byan=.20-.12*bk+.16*i_-.14*v_+.03*ti*v_, byaw=-.18*bk, lid=1 if bk < .05 else .5, goz=(1-.52*bk, 1-.42*bk) if bk > .05 else None, mutlu=False, pup=.36, gx=.05, gz=.0, kas=.0, kasy=-.4*bk, mc=.6*(1-bk)-.35*bk, mw=.8, kul=-.4+.5*v_, can=.4*ti*max(i_, v_))
        uyku(M, f, .06+.6*cek, 5.05, .05, 1., hz)
        uyku(S, f, -.85, 5.75, .35, 2., hz)
    if sh != 6: show(PAR, False)
    if tu: ucur(tu)
    show(TU[0], tu > 0); show(TP[0], tpg); show(TA[0], tag)       # en sonda: K.pose alt nesneleri de acar
nef = lambda f, q=0.: .018*sn(f*.17+q)
_c2, _s2 = cs(CY), sn(CY)
PAR = duzyuzey('parilti', [((.5 if k % 2 == 0 else .13)*sn(k*pi/4), (.5 if k % 2 == 0 else .13)*cs(k*pi/4)) for k in range(8)], .02, glow('parm', '#fff3c0', 3.), None, .01)
if __name__ == '__main__': calistir(pose)
