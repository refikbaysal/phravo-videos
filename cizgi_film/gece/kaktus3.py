"""DIKEN ILE POFUDUK 3 (FINAL) - "Ruzgar": ruzgar Pofuduk'u goturur; koklu Diken ayaklanip kosar, cicegi ruzgar gulu olur, sonunda herkesi kokleriyle tutar.
PLANLAR (24 fps, 588 kare)
 1   1-66   Firtina: Pofuduk bayrak gibi savrulur, el ele tutunurlar... parmaklar kayar, gider. (yakin ikili)
 2  67-126  Pofuduk uzaklasip kuculur; Diken uzanir uzanir, kumdaki govdesi birakmaz: boing. Uzgun. (soldan 3/4)
 3 127-196  Kendini ceker: PIT! PIT! altindan iki minik ayak cikar. Saskin, parmak oynatir, karar. (kum hizasindan)
 4 197-262  Ilk kosu! Kertenkele caliyi iterek yetisir, Diken calinin ustune sicrar. (yandan takip)
 5 263-326  Cali binek: Diken ustunde kosar, Pofuduk'a uzanir, bir karis kala TOK: tas! Diken firlar. (takip, genis)
 6 327-398  Havada yakalar, sikica sarilir. Oh... asagi bakarlar: eyvah. (gokyuzu)
 7 399-462  Dusus; cicek donmeye baslar: ruzgar gulu! Suzulerek inerler. (gokten yere, yakin)
 8 463-520  Ayaklarini kuma gomer, kok salar. Ruzgar herkesi savurur ama hepsi Diken'e tutunur. (alttan)
 9 521-588  Ruzgar diner, gun batar; dortlu sarilma, kumdan bir minik ayak cikip el sallar gibi oynar. (yavas uzaklasma)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaktus2 import *
KARE = 588
KESME = (66, 126, 196, 262, 326, 398, 462, 520)
POZ = [(1, 1.)]
KAPAK = 372

def yerel(w, pos, yaw=0., egil=0., yan=0., sc=1., ez=0., kay=0.):
    """dunya noktasini karakterin govde uzayina cevirir (el tutusmak icin)"""
    e = 1+ez; M = Matrix.LocRotScale(Vector(pos), Matrix.Rotation(yaw, 3, 'Z').to_quaternion(), Vector((sc,)*3)) @ Matrix.LocRotScale(Vector((0, 0, kay)), (Matrix.Rotation(yan, 3, 'Y') @ Matrix.Rotation(egil, 3, 'X')).to_quaternion(), Vector((e**-.5, e**-.5, e))); return M.inverted() @ Vector(w)
class Diken3(Diken2):
    """ayakli Diken. FL, FR: ayak yerleri (kok uzayi) ya da None (kuma gomulu); don: ayak yana acilmasi; cev: cicek donme acisi; kum=False tumsek gizli"""
    def __init__(s):
        super().__init__(); m = pbr('kokayak', '#ff6fa8', .55, Sheen_Weight=.3, Emission_Color='#ff6fa8', Emission_Strength=.05); s.cicek.g.rotation_mode = 'ZYX'; s.bc, s.pt = {}, {}
        for k in (-1, 1): s.bc[k] = tube('dbac', [(0, 0, 0)]*8, .055, m, s.root); s.pt[k] = sphere('dayak', .105, m, s.root, seg=24, scale=(.95, 1.35, .72)); [sphere('parmak', .040-.004*abs(i), m, s.pt[k], (.052*i, -.098+.012*abs(i), .012), 14) for i in (-1, 0, 1)]
    def pose(s, *a, FL=None, FR=None, don=(0, 0), kalk=(0, 0), cev=0., kum=True, **k):
        super().pose(*a, **k); show([s.kum], kum); kay = k.get('kay', 0.); r = s.ic.rotation_euler.to_matrix()
        for q, F, d, h in ((-1, FL, don[0], kalk[0]), (1, FR, don[1], kalk[1])):
            show([s.bc[q]]+tree(s.pt[q]), F is not None)
            if F is None: continue
            b = Vector(F)+Vector((0, -.03, .066)); c = Vector((0, 0, kay))+r @ Vector((q*.15, 0, .07)); settube(s.bc[q], bez([c, c.lerp(b, .4)+Vector((0, -.02, 0)), c.lerp(b, .8), b], 8), .055); s.pt[q].location = b; s.pt[q].rotation_euler = (h, 0, d)
        s.cicek.g.rotation_euler[2] = cev
class Esinti:
    """ruzgar: kivrimli beyaz cizgiler + ucusan kum. e(f, merkez, guc 0..1, en, boy)"""
    def __init__(s, n=6, m=46): mt = glow('esin', '#fff6ea', 1.0); s.t = [tube('esc', [(0, 0, 0)]*64, .01, mt) for _ in range(n)]; r_ = np.random.default_rng(12); s.k = r_.uniform(0, 1, (n, 3)); s.p = r_.uniform(0, 1, (m, 3)); s.o = serp('ucus', s.p*0, .012, pbr('ucm', '#ffc890', .9)); [setattr(q, 'visible_shadow', False) for q in s.t+[s.o]]
    def __call__(s, f, c=(0, 0, 1), guc=1., en=1.5, boy=1.6, kum=True):
        show(s.t, guc > .03); show([s.o], guc > .03 and kum)
        if guc <= .03: return
        for i, o in enumerate(s.t):
            a, h, d = s.k[i]; per = 26; t = ((f+a*per) % per)/per; u = np.linspace(0, 1, 64); x = -en*1.5+3.4*en*(t*1.25-.12+u*.24-.12); loop = .09*np.exp(-((u-.72)/.13)**2)*(i % 2); an = (u-.72)*26*(i % 2)
            z = (h-.5)*2*boy+.05*np.sin(u*5+i+f*.1); settube(o, np.c_[c[0]+x+loop*np.cos(an), np.full(64, c[1]+(d-.35)*1.5), c[2]+z+loop*np.sin(an)], 0.017*guc*np.sin(np.linspace(.02, pi-.02, 64))**.8*min(1, 5*t, 5*(1-t)))
        if kum: x = ((s.p[:, 0]+f*(.045+.03*s.p[:, 1])) % 1-.5)*2*en*1.3; yerlestir(s.o, np.c_[c[0]+x, c[1]+(s.p[:, 1]-.5)*2.2, np.maximum(c[2]+(s.p[:, 2]-.5)*2*boy+.06*np.sin(f*.5+s.p[:, 0]*20), .02)], (.008+.014*s.p[:, 2])*guc)
_GUN = ['#ffcf9a', '#ffc898', '#8fdccf', '#35bcc6', '#1597b4', '#0f7fa6']; _BAT = ['#ffc062', '#ffa25e', '#ff8a78', '#e07fae', '#7d6fc8', '#4a55b0']
_ARA = ['#ffc87c', '#ffb98c', '#f7c0b0', '#9fb0ee', '#5f8fe0', '#3a6fc4']      # ara: griye dusmeden mavi > leylak
def gokrenk(q):
    r = next(x for x in bpy.data.materials['gokk'].node_tree.nodes if x.type == 'VALTORGB' and len(x.color_ramp.elements) == 6)
    A, B, q = (_GUN, _ARA, 2*q) if q < .5 else (_ARA, _BAT, 2*q-1)
    for e, a, b in zip(r.color_ramp.elements, A, B): e.color = tuple(u*(1-q)+v*q for u, v in zip(lin(a), lin(b)))

# ==== FILM
if __name__ == '__main__':
    col_kur(); D = Diken3(); P = Pofuduk(); K = Kertenkele(); C = Cali(); GN = Gunes(); ES = Esinti(); TZ = Toz(9, '#ffd8ac'); TB = sphere('tkaya', .24, dokulu('tkm', '#b9705a', '#d99577', .85, 4, .5, .04), None, (0, 0, 0), 30, (1.2, 1, .85), lambda v: v*(1+.08*np.sin(v[:, 0]*17+1)*np.cos(v[:, 2]*15))[:, None])
    UZAK = [o for o in bpy.data.objects if o.name.split('.')[0] in ('uk', 'tas', 'cakil')]
def cev8(f): return .010*196+.28*39+.22*(f-463)-.088*max(0, f-473)      # ruzgar gulu acisi (8 yaprak: kare basina en cok 16 derece, yoksa ters doner gorunur)
def renkara(a, b, q): x, y = ([int(c[i:i+2], 16) for i in (1, 3, 5)] for c in (a, b)); return '#'+''.join('%02x' % round(u*(1-q)+v*q) for u, v in zip(x, y))
def oturus(f): return dict(yaw=.35, L=(-.10, -.52, .56), R=(.44, -.42, .62), FL=(-.15, -.24, .02), FR=(.15, -.24, .02), kalk=.5, gx=.5, gz=.1)      # calinin ustunde, Diken'e tutunmus kertenkele
def bayrak(f, H, g=1., pos=None, **k):
    """Pofuduk ruzgarda bayrak: sol eli H noktasinda"""
    a = dict(yaw=-.10, egil=0., yan=.34*g+.09*g*sn(f*.62), sc=.80, ez=-.10*g+.05*g*sn(f*.83)); p = pos if pos is not None else Vector(H)+Vector((.44, .60, .32+.05*sn(f*.55)*g)); L = yerel(H, p, **a); P.pose(p, L=L, R=(.86, -.20, .62+.16*sn(f*.9)*g), dirL=(-.02, -.10, .03), **a, **k)
def kucak(f, o, so=1., dx=-.46, dz=0., sal=0.):
    """kaktus1'deki sarilma yerlesimi; o: yer. (Pofuduk pozu, L, R, dirL, dirR, Diken kollari)"""
    return dict(pos=Vector(o)+Vector((.43, .10, .13+dz)), yaw=-.16, yan=-.07*so, sc=.92, L=(-1.36, -.16, .34), R=(-.60, -1.06, .19), dirL=(.05, .55, -.05), dirR=(.26, -.24, -.29)), dict(L=(.16, -.56, .25), R=(.85, .02, .50), dirL=(-.28, -.22, -.19), dirR=(.001, 0, 0))
def pose(f):
    sh = 1+sum(f > c for c in KESME); n = nefes(f); kp = kirp(f, 12, 120, 170, 222, 300, 390, 442, 492, 536)
    D.goster(); P.goster(); (K.goster if sh in (4, 5, 8, 9) else K.gizle)(); C.goster(sh in (4, 5, 8, 9)); TZ(f, -99); GN(f, (9, 70, 40), .01); gokrenk(0); col_isik(); show([TB], sh == 5); show(UZAK, sh not in (6,)); ES(f, guc=0)
    if sh == 1:
        # --- el ele, kayip gider
        kay_ = yum(f, 30, 50); git = max(0, f-54); H = Vector((.06+.03*sn(f*.6), -.42, .92+.03*sn(f*.55))); a = dict(yaw=.10, egil=0., yan=.05+.02*sn(f*.6), sc=1., ez=n+.05*kay_-.04*soner(f, 55, 6)); pD = (-.52, 0, 0)
        hP = H+Vector((.10+.10*kay_, 0, .02)) if not git else H+Vector((.20, 0, .02)); g = min(1, .75+.25*kay_); pp = None
        if git: pp = Vector(hP)+Vector((.24, .60, .32))+Vector((.012*git**2, 0, .010*git**2)); hP = Vector(hP).lerp(pp+Vector((-.70, -.42, .20)), yum(git, 0, 7))
        bayrak(f, hP, g, pp, lid=0, gx=-.7, gz=-.1+.2*(git > 0), pup=.32, mo=k_(f, (1, .55), (28, .35), (48, .7), (56, 1.05)), mc=k_(f, (1, -.4), (56, -.3)), mw=.85, kas=1.1, kasy=.8)
        R = yerel(H, pD, **a); bir = git > 0
        D.pose(pD, **a, L=(-.60, -.20, .55+.03*sn(f*.7)), R=R if not bir else yerel(H+Vector((.06*yum(f, 54, 58), 0, .04)), pD, **a), dirR=(.10, -.05, -.10), cic=1, dus=.35+.10*sn(f*.7), titre=.06*sn(f*1.7), cev=.12*sn(f*.4), bx=.07, lid=max(kp, .25*kay_*(1-bir)), gx=.75, gz=.15+.2*bir, pup=k_(f, (1, .42), (54, .42), (58, .26)), mo=k_(f, (1, .3), (30, .3), (50, .36), (54, .36), (58, 1.05)), mc=k_(f, (1, -.4), (54, -.4), (58, -.3)), mw=k_(f, (1, 1.0), (30, 1.2), (52, 1.25), (58, .85)), dis=k_(f, (52, 1), (56, 0)), kas=k_(f, (1, .7), (30, -.5), (52, -.6), (57, 1.2)), kasy=k_(f, (1, .5), (30, 0), (52, 0), (57, 1.2)))
        ES(f, (0, -.1, 1.0), 1., 1.3, 1.2); camera(Vector((.02, -5.7, 1.0))+Vector((.012*sn(f*1.3), 0, .010*sn(f*1.7))), (.10, 0, 1.20), 36.5, fst=3.4)
    elif sh == 2:
        # --- uzaklasir, Diken uzanir
        t = ur(f, 67, 122); p = Vector((.80, .9, 1.45)).lerp(Vector((2.7, 13., 4.0)), t**1.25); P.pose(p, yaw=-.25, yan=.20*sn(f*.35)+.15, sc=.92, L=(-.86, -.35, .66+.10*sn(f*.8)), R=(.80, -.3, .70+.10*sn(f*.8+1)), ez=n+.05*sn(f*.6), gx=-.7, gz=-.3, pup=.34, mo=.85, mc=-.35, mw=.8, kas=1.2, kasy=1)
        uz = yum(f, 70, 97)*(f < 103); g = yum(f, 104, 114); tr = .012*sn(f*2.7)*yum(f, 90, 98)*(f < 103); y = yay(f, 103, .16, .85, .13); uz_ = uz*(1+0)
        D.pose((-.36+tr, 0, 0), yaw=k_(f, (67, .45), (76, .70), (108, .70), (120, .25)), egil=.26*uz_-.5*y, ez=n+.20*uz_-.6*y, L=kv(f, (67, (-.60, -.20, .55)), (78, (-.55, -.35, .66)), (103, (-.50, -.42, .70)), (118, (-.55, -.22, .28))), R=kv(f, (67, (.66, -.42, .95)), (80, (.36, -.86, .96)), (102, (.30, -1.02, 1.00)), (106, (.50, -.50, .60)), (118, (.55, -.22, .28))), dirR=(.18, -.05, -.10), cic=1, dus=.30*(1-g)+.18*g+.08*sn(f*.6), titre=.05*sn(f*1.6)*(1-g), lid=max(kp, .30*yum(f, 108, 116)), gx=k_(f, (67, .7), (108, .7), (116, .1)), gz=k_(f, (67, .3), (106, .4), (114, -.2), (120, -.9)), pup=k_(f, (67, .28), (108, .34), (118, .5)), mo=k_(f, (67, 1.05), (78, .7), (92, .4), (102, .4), (105, .7), (114, 0)), mc=k_(f, (67, -.3), (100, -.4), (114, -1)), mw=k_(f, (67, .85), (90, 1.15), (103, 1.2), (112, .9)), dis=k_(f, (86, 0), (92, 1), (101, 1), (104, 0)), kas=k_(f, (67, 1.2), (90, .2), (102, .1), (110, 1.4)), kasy=k_(f, (67, 1.2), (92, .2), (112, .2)))
        TZ(f, 103, (-.36, -.35, 0), .45, 12); ES(f, (.2, 0, 1.0), 1-.6*g, 1.5, 1.3); camera((-.50, -5.4, 1.05), (.02, 0, 1.02), 31, fst=4.5)
    elif sh == 3:
        # --- iki minik ayak
        st = yum(f, 136, 142)*(f < 153); p1, p2 = back(ur(f, 153, 159), 2.4)*(f >= 153), back(ur(f, 163, 169), 2.4)*(f >= 163); t = sn(f*2.8)*yum(f, 140, 146)*(f < 153); ky = .09*p1+.12*p2; ba = yum(f, 172, 176)*(1-yum(f, 186, 189)); w1 = ba*sn(f*1.1); hop = max(0, sn((f-188)*.75))*.09*(f > 188)
        FL = (-.17, -.06, hop) if f >= 163 else None; FR = (.17+.03*(1-p2), -.10-.10*(1-p2)*p1, .02*(1-p2)+hop) if f >= 153 else None
        D.pose((.012*t, 0, 0), yaw=k_(f, (127, .22), (134, 0), (186, 0), (194, .45)), yan=-.15*p1*(1-p2)+.05*w1, kay=ky+hop, ez=n-.13*st+.16*(p1*(f < 163))*soner(f, 153, 5)+yay(f, 163, .13, .9, .18), L=kv(f, (127, (-.55, -.22, .28)), (134, (-.52, -.30, .30)), (141, (-.52, -.34, .10)), (152, (-.52, -.34, .10)), (156, (-.66, -.2, .80)), (163, (-.64, -.22, .76)), (168, (-.68, -.2, .92)), (178, (-.40, -.48, .62)), (187, (-.42, -.46, .62)), (194, (-.60, -.28, .80))), R=kv(f, (127, (.55, -.22, .28)), (134, (.52, -.30, .30)), (141, (.52, -.34, .10)), (152, (.52, -.34, .10)), (156, (.64, -.2, .84)), (163, (.62, -.22, .80)), (168, (.68, -.2, .94)), (178, (.40, -.48, .62)), (187, (.42, -.46, .62)), (194, (.60, -.28, .80))), cic=1, dus=.18*(1-p1)+.05*sn(f*.6), titre=.10*t, kiz=.35*st,
            FL=FL, FR=FR, don=(-.35*p2*abs(w1)-.12, .35*abs(ba*sn(f*1.1+1.2))+.12), kalk=(-.35*ba*max(0, sn(f*1.1)), -.35*ba*max(0, -sn(f*1.1))-.3*(1-p2)*p1), lid=max(kirp(f, 150+30), yum(f, 139, 143)*(f < 153)), mutlu=False, gx=k_(f, (127, .1), (156, .5), (168, 0), (186, 0), (190, .9)), gz=k_(f, (127, -.9), (152, -.9), (170, -1), (186, -1), (190, .3)), pup=k_(f, (127, .5), (153, .5), (157, .30), (170, .34), (178, .62)), mo=k_(f, (127, 0), (138, 0), (142, .34), (152, .36), (156, .65), (166, .8), (174, .5), (181, .9), (190, 1.0)), mc=k_(f, (127, -.9), (141, -.4), (152, -.4), (157, -.1), (168, 0), (178, 1)), mw=k_(f, (127, .9), (142, 1.3), (152, 1.3), (157, .6), (172, .7), (180, 1.1)), dis=k_(f, (139, 0), (142, 1), (152, 1), (154, 0)), kas=k_(f, (127, 1.3), (136, .4), (142, -1.1), (152, -1.1), (157, .6), (186, .3), (192, -.4)), kasy=k_(f, (127, .1), (142, -.1), (152, -.1), (156, 1.2), (180, .9), (192, .4)), kum=f < 163)
        TZ(f, 153, (.25, .05, .02), .45, 11) if f < 163 else TZ(f, 163, (0, .10, .02), .6, 12); P.gizle(); ES(f, (0, .3, 1.0), .45, 1.2, 1.1); camera(Vector((.12, -4.3, .42))+sars(f, 163, .025, 3), (.0, 0, .74), 32, fst=2.8)
    elif sh == 4:
        # --- kosu
        X = -4.2+.085*(f-197); z0 = lambda x: float(kumh(np.float64(x), np.float64(0.))); w = (f-197)*.78; FL, FR, zz, sl = yuru(f, .78, .20, .16); u = ur(f, 218, 243); at = ur(f, 249, 259); cr = .40; cx = X-2.6+(2.6-.92)*(1-(1-u)**1.7)+.92*yum(f, 249, 258); ust = .85
        zD = z0(X)+(ust*at+.32*4*at*(1-at)); hv = 0 < at < 1; FL, FR = ayaklar(FL, FR, .16)
        if hv: FL, FR = (-.24, .02, .06), (.24, -.10, .10)
        fl = sn(w*1.0); D.pose((X, 0, zD), yaw=k_(f, (197, .55), (238, .60), (246, .10), (252, .35), (262, .6)), egil=.14*(1-at), yan=.06*fl, kay=.21+zz, ez=n+.05*abs(fl)-.12*yum(f, 244, 248)*(f < 249)+(.12 if hv else 0)-.12*soner(f, 259, 4)*(f >= 259), L=(-.64, -.26+.10*fl, .80+.14*fl), R=(.64, -.26-.10*fl, .80-.14*fl), cic=1, dus=-.12+.10*sn(w*2), titre=.05*sn(w*2), FL=FL, FR=FR, kum=False, lid=kp, gx=k_(f, (197, .6), (232, .6), (238, -1), (246, -.9), (250, .3), (258, .7)), gz=k_(f, (197, .4), (238, -.2), (246, -.3), (256, .5)), pup=k_(f, (197, .5), (238, .36), (250, .6)), mo=k_(f, (197, 1.0), (212, .7), (230, .8), (240, .9), (262, 1.05)), mc=1, mw=1.05, kas=k_(f, (197, -.3), (238, .3), (256, -.3)), kasy=.7)
        zc = z0(cx); C.pose((cx, -.02, zc+cr+.045+.03*abs(sn(f*.9))), (cx-X)/cr*0+(f-197)*.215+(cx-X)/cr, yaw=0., ez=n-.14*soner(f, 259, 4)*(f >= 259), lid=0, pup=.5, mo=.8, mc=.6, kas=.2, kasy=.8)
        kF = yuru(f, .95, .24, .14); a_, b_ = ayaklar(kF[0], kF[1], .13); kx = cx-.74; K.pose((kx, .05, z0(kx)), yaw=.95, egil=.22, yan=.04*sn(f*.95), sc=.86, kay=kF[2], L=(-.20, -.62, .62), R=(.24, -.62, .60), FL=a_, FR=b_, ez=n, kuyruk=f*.5, kalk=.4, lid=kirp(f, 236), gx=.4, gz=.2, pup=.55, mo=.85, mc=1, kasy=.7); show(tree(P.root)[1:], False)
        if f < 214: C.goster(False); K.gizle()
        q = yum(f, 214, 240); q2 = yum(f, 249, 260); cxm = X+.10-.50*q+.22*q2; ES(f, (cxm, .2, 1.0), .7, 1.5, 1.3, True); camera((cxm-.2, -5.6-.7*q, .85+.2*q2), (cxm, 0, .92+.24*q2), 31+7.5*q, fst=4)
    elif sh == 5:
        # --- binek
        v_ = .12; fc = 311; X = -4.4+v_*(min(f, fc)-263); z0 = lambda x: float(kumh(np.float64(x), np.float64(0.))); w = f*.9; cr = .40; ust = .85; XT = -4.4+v_*(fc-263)+.62; TB.location = (XT, -.02, z0(XT)+.08); up = max(0, f-fc); FL, FR, zz, sl = yuru(f, -.9, .18, .13); FL, FR = ayaklar(FL, FR, .16); fl = sn(f*.7); uz = yum(f, 284, 300)
        dp = Vector((X+.03*sn(f*.33), 0, z0(X)+ust+.03*abs(sn(f*.9)))) if not up else Vector((X+.07*up, 0, z0(X)+ust+.215*up-.0025*up**2)); hv = up > 0
        if hv: FL, FR = (-.24, .05, .02+.03*sn(f*2)), (.24, .05, .02-.03*sn(f*2))
        L = Vector((-.64, -.26, .80+.12*fl)).lerp(Vector((-.45, -.5, .95)), uz*.4); R = Vector((.64, -.26, .80-.12*fl)).lerp(Vector((.62, -.40, 1.22-.20*yum(up, 0, 4))), uz)
        D.pose(dp, yaw=.38, egil=.04+.05*uz, yan=.07*fl*(1-uz)+.10*uz+.18*yum(up, 0, 5), kay=.21+zz*(not hv), ez=n+.08*uz+(.12 if hv else 0), L=L, R=R, cic=1, dus=.10*sn(f*.8)-.10, titre=.05*sn(f*1.5), FL=FL, FR=FR, kum=False, lid=kp, gx=.75, gz=.65, pup=k_(f, (263, .6), (308, .6), (313, .30)), mo=k_(f, (263, 1.05), (285, .7), (306, .7), (313, 1.15)), mc=k_(f, (263, 1), (286, .6), (308, .7), (313, 0)), mw=1., kas=k_(f, (263, -.3), (308, -.2), (313, .7)), kasy=k_(f, (263, .6), (308, .6), (313, 1.3)))
        C.pose((X, -.02, z0(X)+cr+.045+.03*abs(sn(f*.9))*(not hv)), (X+4.4)/cr*.92+1.2, ez=n-.22*soner(f, fc, 5)*(f >= fc)*cs((f-fc)*.8), lid=yum(f, 311, 313)*(1-yum(f, 320, 324)), mutlu=False, pup=.45, mo=k_(f, (263, .8), (310, .9), (313, .3)), mc=k_(f, (263, .3), (312, -.4)), kas=.6, kasy=.8)
        kF = yuru(f, 1.05, .24, .14); a_, b_ = ayaklar(kF[0], kF[1], .13); kx = X-.74; K.pose((kx-.06*yay(f, fc, 1.), .05, z0(kx)), yaw=.95, egil=.22, sc=.86, kay=kF[2] if not hv else 0, L=(-.20, -.62, .62), R=(.24, -.62, .60), FL=a_ if not hv else (-.13, 0, 0), FR=b_ if not hv else (.13, 0, 0), ez=n-.12*soner(f, fc, 5)*(f >= fc), kuyruk=f*.5, kalk=.4, lid=kirp(f, 280, 318), gx=.4, gz=k_(f, (308, .2), (318, .9)), pup=.55, mo=k_(f, (263, .85), (310, .8), (314, .5)), mc=k_(f, (310, 1), (314, 0)), kasy=k_(f, (310, .7), (314, 1.2)))
        pc = Vector((X+k_(f, (263, 1.20), (286, 1.05), (302, 1.02), (311, 1.12)), .15, k_(f, (263, 2.55), (290, 2.36), (311, 2.42)))) if not up else Vector((X+1.12+.078*up, .15, 2.42+.15*up)); P.pose(pc, yaw=-.2, yan=.12+.10*sn(f*.6), sc=.80, L=(-.84, -.42, .30+.05*sn(f*.9)), R=(.82, -.3, .66+.10*sn(f*.8)), ez=n+.04*sn(f*.7), lid=kirp(f, 290), gx=-.7, gz=-.7, pup=k_(f, (263, .34), (280, .6)), mo=.85, mc=k_(f, (263, -.3), (276, .9), (309, .9), (314, 0)), kas=.8, kasy=.8)
        TZ(f, fc, (XT-.1, -.3, .1), .6, 13); ES(f, (X+.25, .2, 1.4), .8, 1.7, 1.6, True); camera(Vector((X+.10, -6.9, 1.35+.05*min(up, 8)))+sars(f, fc, .05, 3), (X+.30+.066*up, 0, 1.55+.10*up), 39.5, fst=5)
    elif sh in (6, 7):
        # --- havada
        zb = 13. if sh == 6 else k_(f, (399, 13.), (416, 8.0), (424, 7.2), (462, 1.1)); gir = ur(f, 316, 346); so = yum(f, 343, 352) if sh == 6 else 1.; cat = f-350; sal = sn(f*.16); O = Vector((0, 0, zb+.05*sal)); kP, kD = kucak(f, O); fren = soner(f, 420, 9) if f >= 420 else 0; mP = dict(ez=n); mD = {}
        if sh == 6:
            asg = yum(f, 374, 379); dP = Vector((-1.10, -.14, zb-1.05)).lerp(O+Vector((-.46, -.14, 0)), 1-(1-gir)**1.7); bP = kP['pos']+Vector((.14, 0, .10)); kP['pos'] = bP.lerp(kP['pos'], so); a_ = {k: kP[k] for k in ('yaw', 'sc')}
            kP['L'] = Vector((-.92, -.44, .55)).lerp(Vector(kP['L']), so); kP['R'] = Vector((.80, -.55, .20)).lerp(Vector(kP['R']), so); kP['dirL'] = Vector((-.02, -.05, .0)).lerp(Vector(kP['dirL']), so); kP['dirR'] = Vector((.10, -.1, -.05)).lerp(Vector(kP['dirR']), so)
            al = yum(f, 328, 337); kD['L'] = Vector((-.50, -.56, 1.02)).lerp(Vector((-.60, -.42, .42)), al).lerp(Vector(kD['L']), so); kD['R'] = Vector((.52, -.36, .70)).lerp(Vector((.60, -.30, .20)), al).lerp(Vector(kD['R']), so); kD['R'] += Vector((-.12, .42, -.05))*sn(pi*so); kD['dirL'] = Vector((-.20, -.1, -.12)).lerp(Vector(kD['dirL']), so); kD['dirR'] = Vector((.18, -.08, -.10)).lerp(Vector(kD['dirR']), so); sq = -.13*soner(f, 351, 7)*cs((f-351)*.55) if f >= 351 else 0
            mP = dict(ez=n+sq, lid=max(yum(f, 346, 351)*(1-yum(f, 371, 374)), kirp(f, 390)), mutlu=True, gx=k_(f, (327, -.8), (372, 0), (384, 0), (391, -.8)), gz=k_(f, (327, -.4), (360, 0), (377, -1), (386, -1), (391, .1)), pup=k_(f, (327, .62), (372, .55), (379, .28)), mo=k_(f, (327, .9), (345, .7), (355, 0), (374, 0), (380, .4), (398, .5)), mc=k_(f, (327, .9), (370, 1), (379, -.4)), mw=k_(f, (372, 1), (380, .75)), kas=k_(f, (327, .8), (350, .2), (372, .2), (380, 1.1)), kasy=k_(f, (327, .8), (372, .5), (380, 1.1)))
            mD = dict(ez=n+.08*(1-so)+.7*sq, lid=max(yum(f, 346, 351)*(1-yum(f, 371, 374)), kirp(f, 393)), mutlu=True, gx=k_(f, (327, .8), (372, .1), (384, .1), (391, .9)), gz=k_(f, (327, .4), (360, 0), (377, -1), (386, -1), (391, .1)), pup=k_(f, (327, .5), (372, .55), (379, .28)), mo=k_(f, (327, 1.0), (345, .8), (355, 0), (374, 0), (380, .4), (398, .55)), mc=k_(f, (327, .8), (370, 1), (379, -.4)), mw=k_(f, (372, 1), (380, .8)), dis=yum(f, 377, 380), kas=k_(f, (327, .3), (372, .3), (380, 1.3)), kasy=k_(f, (327, .8), (380, 1.2)), yan=.22*(1-so), dus=.10*sn(f*.7), cev=.1*sn(f*.3)); dpos = dP
        else:
            don_ = max(0, f-410); cv = .010*min(don_, 14)**2+.28*max(0, don_-14); hz = yum(f, 412, 422); mut = yum(f, 424, 432); dpos = O+Vector((-.46, -.14, 0)); ko = yum(f, 399, 403)*(1-yum(f, 418, 424))
            mP = dict(ez=n+.10*ko-.12*fren*cs((f-420)*.6), lid=max(kirp(f, 440), yum(f, 446, 452)), mutlu=True, gx=k_(f, (399, -.8), (404, 0), (420, -.5), (440, -.6)), gz=k_(f, (399, .1), (404, -1), (416, -.8), (424, .9), (446, .7)), pup=k_(f, (399, .28), (420, .30), (432, .64)), mo=k_(f, (399, .5), (404, 1.0), (417, .9), (424, .5), (434, .9), (462, .8)), mc=k_(f, (399, -.4), (418, -.3), (430, 1)), mw=k_(f, (399, .75), (430, 1.05)), kas=1.1-.9*mut, kasy=1.1-.5*mut)
            mD = dict(ez=n+.10*ko-.12*fren*cs((f-420)*.6), lid=kp, mutlu=True, gx=k_(f, (399, .9), (404, 0), (430, 0), (440, .7), (452, .2)), gz=k_(f, (399, .1), (404, -1), (415, -.8), (422, 1), (438, .9), (444, .1)), pup=k_(f, (399, .28), (420, .30), (432, .64)), mo=k_(f, (399, .55), (404, 1.1), (417, .95), (424, .55), (434, 1.0), (462, .85)), mc=k_(f, (399, -.4), (418, -.3), (430, 1)), mw=k_(f, (399, .8), (430, 1.05)), dis=1-yum(f, 399, 404), kas=1.3-.9*mut, kasy=1.2-.4*mut, cev=cv, titre=-.10*hz, tepe=.42, dus=.12*ko)
        P.pose(**{**kP, **mP}); ss = .05*sn(f*.55); D.pose(dpos, yaw=.10, sc=1., kay=.21, FL=(-.15, -.05+.7*ss, .02+ss), FR=(.15, -.05-.7*ss, .02-ss), kum=False, cic=1, **{**kD, **mD})
        if sh == 6: ES(f, (0, .2, zb+.8), 1., 1.4, 1.3, False); camera((.05, -6.0+.3*yum(f, 340, 398), zb+.55), (.02, 0, zb+.80), 31.5, fst=4)
        else: ES(f, (0, .2, zb+.8), .7*(1-.6*mut), 1.4, 1.3, False); kc = 1-yum(f, 399, 440); camera((-.35+.35*yum(f, 420, 462)+1.1*kc, -6.0+1.1*kc, zb+1.15+2.7*kc), (0, 0, zb+.86-.10*kc), 30.5+1.5*kc, fst=4)
    elif sh == 8:
        # --- kok salar
        r_ = Vector((-.10, 0, 0)); ine = ur(f, 463, 469); gom = yum(f, 480, 492); pz = .55*(1-ine)**1.3; ru = yum(f, 470, 477); bur = sn(f*1.5)*yum(f, 478, 481)*(1-yum(f, 491, 493)); oz = yum(f, 494, 502); H = Vector((.46+.03*sn(f*.6), -.40, .94+.03*sn(f*.5))); aD = dict(yaw=.04+.10*bur, egil=0., yan=.05*ru-.02*gom+.05*bur, sc=1., ez=n-.10*soner(f, 469, 4)*(f >= 469)-.05*abs(bur)+yay(f, 493, .07)); kay = .21*(1-gom)
        kP, kD = kucak(f, r_+Vector((.46, 0, pz))); q = ru; RR = Vector(kD['R']).lerp(yerel(H, r_, kay=kay, **aD), yum(f, 470, 477))-Vector((0, 0, .38*sn(pi*yum(f, 470, 477)))); LL = Vector(kD['L']).lerp(Vector((-.52, -.40, .52)), yum(f, 468, 476)); a1 = dict(yaw=-.10, egil=0., yan=.32+.09*sn(f*.62), sc=.80, ez=-.08+.05*sn(f*.83)); p1 = H+Vector((.30, .60, .28+.05*sn(f*.55))); p = Vector(kP['pos']).lerp(p1, q); m_ = {k: kP.get(k, 0.)*(1-q)+a1[k]*q for k in ('yaw', 'yan', 'sc', 'ez')}; LP = Vector(kP['L']).lerp(yerel(H+Vector((.09, -.02, .03)), p, **m_), q); LP += Vector((.55, .15, -.15))*sn(pi*q); RP = Vector(kP['R']).lerp(Vector((.86, -.20, .62+.16*sn(f*.9))), q)-Vector((0, 0, .32*sn(pi*q))); k2, k1 = back(ur(f, 498, 505), 1.2)*(f > 497), back(ur(f, 506, 513), 1.2)*(f > 505)
        P.pose(p, L=LP, R=RP, dirL=Vector(kP['dirL']).lerp(Vector((-.02, -.10, .03)), q), dirR=Vector(kP['dirR']).lerp(Vector((.12, 0, -.05)), q), gx=-.7, gz=k_(f, (463, -.5), (478, -.3)), lid=kirp(f, 497), pup=k_(f, (463, .6), (474, .32), (492, .36), (500, .64)), mo=k_(f, (463, .8), (474, .9), (492, .5), (500, 1.0)), mc=k_(f, (463, 1), (474, -.3), (492, -.2), (500, 1)), mw=1, kas=k_(f, (463, .2), (474, 1.1), (500, .2)), kasy=.8, **m_)
        ft = lambda s_: None if gom > .98 else (s_*.16, -.06, pz*0-.13*gom+.03*max(0, s_*bur))
        D.pose(r_+Vector((0, 0, pz)), kay=kay, L=LL, R=RR, dirL=Vector(kD['dirL']).lerp(Vector((-.20, -.05, -.15)), yum(f, 468, 476)), dirR=Vector((.001, 0, 0)).lerp(Vector((.10, -.05, -.10)), yum(f, 468, 475)), FL=ft(-1), FR=ft(1), don=(-.3*abs(bur), .3*abs(bur)), kum=gom > .35, cic=1, tepe=k_(f, (463, .42), (480, .60)), cev=cev8(f), dus=.15*ru, lid=max(kp, .20*(gom < .98)*yum(f, 478, 482)), mutlu=True, gx=k_(f, (463, .3), (472, .8), (478, 0), (490, 0), (496, .7), (500, -.6), (510, -.5), (516, 0)), gz=k_(f, (463, -.6), (472, .1), (479, -1), (490, -.9), (496, .2)), pup=k_(f, (463, .6), (473, .34), (482, .45), (496, .62)), mo=k_(f, (463, .85), (473, .7), (480, .34), (491, .36), (496, .6), (520, .85)), mc=k_(f, (463, 1), (473, -.3), (480, -.3), (491, -.2), (496, 1)), mw=k_(f, (463, 1), (480, 1.1), (496, 1.05)), dis=yum(f, 478, 481)*(1-yum(f, 491, 494)), kas=k_(f, (463, .3), (473, 1), (480, -.7), (491, -.7), (497, -.1)), kasy=k_(f, (463, .8), (480, 0), (497, .7)), **aD)
        cx = -2.3+(2.3-.80)*k2; ca = (cx+.80)/.32; C.k.pose(Vector((cx, -.12, .045+.32+.35*(1-min(1, k2))))-Vector((.32*sn(ca), 0, .32*cs(ca))), yan=ca, sc=.80, yaw=.10, ez=n-.14*soner(f, 505, 4)*(f >= 505)-.10*soner(f, 513, 4)*(f >= 513), lid=kirp(f, 516), gx=.4, gz=.5, pup=.55, mo=.8, mc=.9, kas=.2, kasy=.8)
        K.pose(Vector((-2.3, -.12, 1.9)).lerp(Vector((-.78, -.14, .70)), k1), sc=.62, ez=n-.12*soner(f, 513, 4)*(f >= 513), lid=0, mo=k_(f, (505, 1.1), (518, .8)), mc=k_(f, (507, -.2), (516, 1)), kas=.4, kasy=.9, pup=k_(f, (505, .3), (516, .6)), yan=.30*(1-k1)+.05*sn(f*.7), **{**oturus(f), 'kuyruk': f*.5}); (K.gizle() if f < 505 else None); (C.goster(False) if f < 497 else None)
        TZ(f, 469, (-.10, -.35, .02), .55, 12) if f < 484 else TZ(f, 487, (-.10, .10, .02), .6, 14); ES(f, (0, -.1, 1.0), .5+.5*ru, 1.4, 1.2); camera((.04, -6.4, .70), (.04, 0, 1.15), 35, fst=3.6)
    else:
        # --- gun batimi, dortlu
        q = yum(f, 521, 545); so = yum(f, 530, 546); bt = yum(f, 520, 560); r_ = Vector((-.10, 0, 0)); sal = sn(f*.10); fw = 1-q; H = Vector((.46+.03*sn(f*.6)*fw, -.40, .94+.03*sn(f*.5)*fw-.25*so)); kP, kD = kucak(f, r_+Vector((.46, 0, 0))); a1 = dict(yaw=-.10, egil=0., yan=.32*fw+.09*sn(f*.62)*fw, sc=.80, ez=-.08*fw+.05*sn(f*.83)*fw); p1 = H+Vector((.30, .60, .28+.05*sn(f*.55)*fw)); p = p1.lerp(Vector(kP['pos']), so); m_ = {k: kP.get(k, n*1.3)*so+a1[k]*(1-so) for k in ('yaw', 'yan', 'sc', 'ez')}; m_['ez'] += -.10*soner(f, 546, 7)*cs((f-546)*.55)*(f >= 546)
        LP = yerel(H+Vector((.09, -.02, .03)), p, **m_).lerp(Vector(kP['L']), so); LP += Vector((.55, .15, -.15))*sn(pi*so); RP = Vector((.86, -.20, .62+.16*sn(f*.9)*fw)).lerp(Vector(kP['R']), so); RP.z -= .30*sn(pi*so); ka = yum(f, 545, 551)
        P.pose(p, L=LP, R=RP, dirL=Vector((-.02, -.10, .03)).lerp(Vector(kP['dirL']), so), dirR=Vector((.12, 0, -.05)).lerp(Vector(kP['dirR']), so), gx=-.7, gz=-.2, lid=max(kp, ka), mutlu=True, pup=.64, mo=k_(f, (521, 1.0), (540, .6), (550, 0)), mc=1, kas=.2, kasy=.7, **m_)
        ta = yum(f, 556, 562); tw = ta*sn(f*.8); aD = dict(yaw=.04, egil=0., yan=.03*fw+.012*sal, sc=1., ez=n+yay(f, 546, -.05)); RR = yerel(H, r_, **aD).lerp(Vector(kD['R']), so); LL = Vector((-.52, -.40, .52)).lerp(Vector((-.44, -.46, .40)), so)
        D.pose(r_, L=LL, R=RR, dirL=(-.20, -.05, -.15), dirR=Vector((.10, -.05, -.10)).lerp(Vector((.001, 0, 0)), so), cic=1, tepe=.60, dus=.12*fw, cev=cev8(521)+(1-(1-ur(f, 521, 588))**2)*4.4, lid=max(kp, k_(f, (545, 0), (551, 1), (562, 1), (566, 0), (580, 0), (585, 1))), mutlu=True, gx=k_(f, (521, 0), (532, .7), (560, 0)), gz=k_(f, (521, .2), (545, 0), (562, -.5), (570, -.7), (575, 0)), pup=.66, mo=k_(f, (521, .85), (540, .6), (550, 0), (564, 0), (570, .75), (588, .55)), mc=1, mw=1.05, kas=.25, kasy=.7, FL=(-.13, -.50, -.02+.07*ta) if ta > .02 else None, FR=None, don=(-.25+.40*tw, 0), kalk=(-.55*ta, 0), **aD)
        el = yum(f, 562, 568); o_ = oturus(f); o_['L'] = Vector(o_['L']).lerp(Vector((-.52+.10*sn(f*.75), -.25, 1.10)), el); o_['gx'] = .5*(1-el); K.pose((-.78, -.14, .70), sc=.62, ez=n, yan=.05*sn(f*.7)*fw+.08*so, kuyruk=f*.15, lid=max(kirp(f, 533, 578), yum(f, 549, 554)*(1-yum(f, 560, 564))), mutlu=True, pup=.62, mo=k_(f, (521, .8), (550, 0), (560, 0), (567, .85)), mc=1, kas=.1, kasy=.7, **o_)
        C.k.pose((-.80, -.12, .045), yan=.03*sal, sc=.80, yaw=.10, ez=n, lid=max(kirp(f, 528), yum(f, 552, 557)), mutlu=True, gx=.4, gz=.5, pup=.6, mo=k_(f, (521, .8), (554, 0)), mc=1, kas=.1, kasy=.6)
        gokrenk(bt); GN(f, (1.1, 60, 8.5+24*(1-ur(f, 521, 588))**2.6), 3.6); L_ = lambda a, b: a+(b-a)*bt; col_isik(gr=renkara('#ffd9ab', '#ffcf94', bt), gunes=2.5, gyon=(L_(-.55, -.75), -.75, L_(.95, .80)), key=L_(70, 95), kr=renkara('#ffdcb8', '#ffc890', bt), fill=L_(45, 50), fr=renkara('#bfeaff', '#e6c8ff', bt), rim=L_(190, 240), rr=renkara('#ffc4a0', '#ffa070', bt), amb=L_(.62, .60), ar=renkara('#cfeaff', '#f3d8f0', bt)); ES(f, (0, -.1, 1.0), .9*(1-yum(f, 521, 535)), 1.4, 1.2); camera((.0, -5.9-1.0*yum(f, 548, 588), .85+.10*yum(f, 548, 588)), (.03, 0, 1.15+.08*yum(f, 548, 588)), 35, fst=3.6)
if __name__ == '__main__': calistir(pose)
