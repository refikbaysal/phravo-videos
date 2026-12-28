"""DIKEN ILE POFUDUK 1 - "Sarilmak": kimsenin sarilamadigi minik kaktus, dikenlerin islemedigi bir bulutla tanisir.
PLANLAR (24 fps, 640 kare)
 1   1-76   Diken kollari acik; kirmizi balon suzulur, sarilir: PAT. Kucaginda hicbir sey, kafasina bir balon parcasi konar. (onden, yakin)
 2  77-160  Kertenkele kosup gelir, sarilirlar... donar, gozleri firlar, AY! ziplayip toz olur. (iki kisilik)
 3 161-214  Cali yuvarlanarak gelir, acik kollari gorur, fren; zoraki siritip geri geri kacar. (soldan 3/4)
 4 215-292  Diken dikenli eline bakar, kollar iner, kuculur, tomurcugu sarkar. Ustune yumusak bir golge duser; yukari bakar. (yakin, yavas itis)
 5 293-350  Pofuduk tepeden iner, el sallar, kollarini acar. Diken "yok yok!" der, geri ziplar. (alttan, dikey ikili)
 6 351-412  Pofuduk aldirmadan sarilir. Diken gozlerini sikar, PAT bekler... hicbir sey. Tek gozunu aralar. (orta)
 7 413-470  Dikenler buluta islemez; bulut gidiklanir, tutamaz, kikirdar. Diken inanamaz, guler. (cok yakin)
 8 471-556  Kahkahayla yukselir, gulerken yagmur yagar; tomurcuk titrer, kocaman pembe cicek acar. (dikey ikili)
 9 557-640  Siki sarilma, cicek, gokkusagi, kumda filizler; Diken tek gozunu acip bize gulumser. (yavas uzaklasma)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
KARE = 640
KESME = (76, 160, 214, 292, 350, 412, 470, 556)
POZ = [(1, 1.)]
KAPAK = 616

# ================================================================ MODELLER (sonraki bolumler: from kaktus1 import *)
def boyali(name, rough=.6, sheen=.3, coat=0., em=.05, bump=0., olc=30.):
    """rengi mesh uzerindeki 'col' ozniteliginden alan malzeme"""
    m, n, o = newmat(name); a = n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')); b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=a.outputs[0]); n.set(b, 'Sheen Weight', sheen); n.set(b, 'Coat Weight', coat); n.set(b, 'Coat Roughness', .25); n.set(b, 'Emission Color', a.outputs[0]); n.set(b, 'Emission Strength', em); b.name = 'B'
    if bump: tc = n('ShaderNodeTexCoord'); t = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=olc, Detail=2.); n.set(b, 'Normal', n('ShaderNodeBump', Strength=bump, Distance=.02, Height=t.outputs[0]).outputs[0])
    n.set(o, 0, b.outputs[0]); return m
def boya(o, C): a = o.data.attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[C, np.ones(len(C))].astype(np.float32).ravel()); return o
def noktalar(o): V = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', V); return V.reshape(-1, 3)
def cokboru(name, egriler, r, mat, parent=None, k=5):
    """cok sayida ince boru tek mesh'te; egriler: [(n,3), ...]"""
    v, F = [], []; a = np.linspace(0, TAU, k, False)
    for E in egriler:
        E = np.asarray(E, float); T = np.gradient(E, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; u = np.cross(T, (.31, .52, .79)); u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(T, u); b = len(v); n = len(E); q = r*np.sin(np.linspace(.35, pi-.35, n))**.5
        v += list((E[:, None]+q[:, None, None]*(np.cos(a)[None, :, None]*u[:, None]+np.sin(a)[None, :, None]*w[:, None])).reshape(-1, 3)); F += [(b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+(j+1) % k, b+(i+1)*k+j) for i in range(n-1) for j in range(k)]
    return mesh(name, v, F, mat, parent)
class Dikenler:
    """n adet ince koni tek mesh'te; her kare (taban, yon, boy) ile yerlesir"""
    def __init__(s, n, mat, parent, r=.0105): s.n, s.r = n, r; s.o = mesh('dikenler', np.zeros((n*5, 3)), [q for i in range(n) for q in ((i*5, i*5+1, i*5+4), (i*5+1, i*5+2, i*5+4), (i*5+2, i*5+3, i*5+4), (i*5+3, i*5, i*5+4))], mat, parent)
    def __call__(s, P, D, L):
        u = np.cross(D, (.3, .2, .93)); u /= np.linalg.norm(u, axis=1)[:, None]+1e-9; w = np.cross(D, u); r = s.r; s.o.data.vertices.foreach_set('co', np.stack([P+u*r, P+w*r, P-u*r, P-w*r, P+D*np.reshape(L, (-1, 1))], 1).astype(np.float32).ravel()); s.o.data.update()
def yaprak(name, boy, en, mat, parent, cukur=.18):
    """cicek yapragi: +z yonunde uzar, ic yuzu -y"""
    u, v = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 9), indexing='ij'); g = en*np.sin(np.clip(u*.93+.07, 0, 1)**.8*pi)**.75; X = np.stack([v*g, cukur*boy*(u**2*.8)-.10*boy*(1-v*v)*np.sin(u*pi)*.9-.0*u, u*boy*(1-.10*(1-np.abs(v))**3*(u > .99))], -1).reshape(-1, 3)
    o = mesh(name, X, [(i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j) for i in range(11) for j in range(8)], mat, parent); t = np.clip(X[:, 2]/boy, 0, 1); return boya(o, mixc(mixc(np.tile(rgb('#ffd23e'), (len(X), 1)), rgb('#ff2f86'), t/.28), rgb('#ff86bd'), (t-.45)/.55))
class Cicek:
    """tepedeki cicek: cicek(ac) ac 0 tomurcuk .. 1 kocaman acik; kok: s.g (konum/aci disaridan)"""
    def __init__(s, parent, boy=.34):
        s.g = empty('cicek', parent); m = boyali('yaprm', .55, .5, 0, .12); s.y = []; s.boy = boy
        for h, (n, b, w) in enumerate(((8, 1., .125), (6, .74, .105))):
            for k in range(n): e = empty('ye', s.g); e.rotation_euler = (0, 0, k*TAU/n+h*.4); s.y.append((yaprak('yp', boy*b, w, m, e), h))
        s.or_ = sphere('orta', .075, dokulu('ortam_', '#ffc21e', '#ffe15a', .8, 40, .8, .02, 0, 0, .1), s.g, (0, 0, .035), 24); s.ca = sphere('canak', .062, dokulu('canm', '#2f9e4a', '#58c94f', .7), s.g, (0, 0, .0), 24, (1, 1, .8)); s(0)
    def __call__(s, ac, titre=0.):
        q = .30+.70*ac
        for o, h in s.y: a = (.02+(1.12-.42*h)*ac)+titre; o.rotation_euler = (-a, 0, pi); o.location = (0, .0+.028*ac, .02); o.scale = (q*(.55+.45*ac),)*2+(q,); 
        s.or_.scale = (max(.01, min(1, ac*1.4-.3)),)*3
class Diken(Karakter):
    """minik kaktus. L/R: dal uclari (el hedefi). Rahat durus: Diken.RL, Diken.RR ; indirilmis: AL, AR. tek=1/-1: lid=1 iken o gozu aralar; cic: cicek acikligi; dus: tomurcuk sarkmasi"""
    N_ = 14; RL, RR = (-.66, -.06, .86), (.66, -.06, .74); AL, AR = (-.56, -.14, .20), (.56, -.14, .20)
    def __init__(s, ad='diken'):
        nf, nt = 56, 224; ph = np.linspace(-pi/2+.02, pi/2-.004, nf); th = np.linspace(0, TAU, nt, False); P, T = np.meshgrid(ph, th, indexing='ij'); s.N = s.N_; V, crest = s.sekil(P, T); F = [(i*nt+j, i*nt+(j+1) % nt, (i+1)*nt+(j+1) % nt, (i+1)*nt+j) for i in range(nf-1) for j in range(nt)]+[tuple(range((nf-1)*nt, nf*nt))]
        s.mat = boyali('kaktusm', .52, .25, .22, .05, .22, 26.); b = mesh(ad+'g', V.reshape(-1, 3), F, s.mat); t = crest.ravel(); C = mixc(np.tile(rgb('#0b7a43'), (len(t), 1)), rgb('#27b957'), t**.8); C = mixc(C, rgb('#6fe06a'), np.clip((V[..., 2].ravel()-.75)/.6, 0, 1)*.55); boya(b, C)
        dm = boyali('dalm', .52, .25, .22, .05, .22, 26.)
        super().__init__(ad, b, yuz=(0, .77), aral=.158, gr=.122, agz=.225, agw=.10, iris='kahve', kapak='#1fa352', kasr='#0a4a2c', kol=(.36, .52), kolr=.105, elr=.108, kolm=pbr('dalm2', '#1fae51', .52, Sheen_Weight=.25, Coat_Weight=.2, Emission_Color='#1fae51', Emission_Strength=.05))
        P, D = [], []
        for k in range(s.N):
            a = (k)*TAU/s.N+.0; 
            for i, p in enumerate(np.linspace(-.85, 1.28, 9)+(k % 2)*.12):
                q, _ = s.sekil(np.array([[p]]), np.array([[a]])); q = q[0, 0]; d = np.array([cs(a)*cs(p)/.43, sn(a)*cs(p)/.43, sn(p)/.62]); d /= np.linalg.norm(d)
                if q[1] < -.12 and .42 < q[2] < 1.06 and abs(q[0]) < .37: continue
                for e in (-1, 0, 1) if p > -.6 else (0,): v = d+np.array([-sn(a), cs(a), 0])*.42*e+np.array([0, 0, .22*(1 if e == 0 else -.6)]); P.append(q-d*.008); D.append(v/np.linalg.norm(v))
        s.dP, s.dD = np.array(P), np.array(D); m = pbr('dikenm', '#fff3cf', .5, Emission_Color='#fff3cf', Emission_Strength=.22); s.dg = Dikenler(len(P), m, s.ic); s.uz = rng.uniform(.8, 1.15, len(P)); s.nk = 5*6+7; s.dk = {k: Dikenler(s.nk, m, s.ic) for k in (-1, 1)}
        s.cicek = Cicek(s.ic); s.kum = sphere('kumt', 1, m_kum, s.root, (0, 0, -.02), 40, (.50, .47, .115), lambda v: v*(1+.05*np.sin(np.arctan2(v[:, 1], v[:, 0])*7+1))[:, None])
    def sekil(s, P, T):
        c, z = np.cos(P), np.sin(P); R = .43*np.maximum(c, 1e-4)**.80*(1-.10*z); w = np.abs(np.cos(s.N*T/2)); on = np.exp(-((((T+pi/2+pi) % TAU)-pi)/.78)**4)*sst(.0, .30, z+.35)*(1-sst(.72, .95, z)); a = .15*(1-.80*on); r = R*(1-a*(1-w**.8)); return np.stack([r*np.cos(T), r*np.sin(T), .60+.62*z], -1), np.clip(w+.25*on, 0, 1)
    def pose(s, pos=(0, 0, 0), L=RL, R=RR, cic=0., dus=0., tek=0, tekac=.35, dirL=None, dirR=None, dik=1., bx=0., by=0., tepe=None, titre=0., **k):
        dirL = dirL or (-.20, 0, -.20); dirR = dirR or (.20, 0, -.20); k['egil'] = k.get('egil', 0)+by*1.1; by = 0.; super().pose(pos, L=L, R=R, dirL=dirL, dirR=dirR, bx=bx, by=by, **k); H = s.H; s.kum.location.z = -.02-pos[2]/k.get('sc', 1.); t = (np.clip(s.dP[:, 2], 0, None)/H)**2; P = s.dP.copy(); P[:, 0] += bx*H*t; P[:, 1] -= by*H*t; s.dg(P, s.dD, .098*dik*s.uz)
        for q, T, d in ((-1, L, dirL), (1, R, dirR)):
            show([s.pr[q]], False); kx, kz = s.kol; a = Vector((q*kx+bx*H*(kz/H)**2, -by*H*(kz/H)**2, kz)); b = Vector(T); m = (a+b)/2+Vector(d); E = bez([a, a.lerp(m, .75), b.lerp(m, .6), b], 16); Tn = np.gradient(E, axis=0); Tn /= np.linalg.norm(Tn, axis=1)[:, None]; u = np.cross(Tn, (0, 1, .05)); u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(Tn, u); X, D = [], []
            for i, j in enumerate((5, 7, 9, 11, 13)):
                for g in range(6): an = g*TAU/6+i*.52; dd = u[j]*cs(an)+w[j]*sn(an); X.append(E[j]+dd*s.kolr*.96); D.append(dd+.25*Tn[j])
            for g in range(7): an = g*TAU/6; r = 0 if g == 6 else .85; dd = u[-1]*cs(an)*r+w[-1]*sn(an)*r+Tn[-1]*(1 if g == 6 else .65); dd /= np.linalg.norm(dd); X.append(np.array(b)+dd*s.elr*.97); D.append(dd)
            D = np.array(D); s.dk[q](np.array(X), D/np.linalg.norm(D, axis=1)[:, None], .085*dik*s.uz[:s.nk])
        s.cicek.g.location = (bx*H, -by*H, H-.015); s.cicek.g.rotation_euler = ((tepe if tepe is not None else .05+.62*cic)+by*1.1+.25*dus, bx*1.1+1.25*dus, 0); s.cicek(cic, titre); s.cicek.g.scale = (1+.5*cic,)*3
        if tek and k.get('lid', 0) > .9: q = tek; u = 1-tekac; s.lid[q].rotation_euler = (-1.25+u*2.12, 0, 0); s.lidb[q].rotation_euler = (pi+1.25-.75*u*.8, 0, 0); show([s.cg[q]], False); show(s.hl[:2] if q < 0 else s.hl[2:], tekac > .55)
def bulutgov(P):
    L = [((0, 0, .56), (.50, .44, .43)), ((-.50, .06, .42), (.31, .30, .29)), ((.50, .06, .40), (.33, .30, .28)), ((-.30, .10, .82), (.30, .30, .29)), ((.27, .08, .88), (.33, .31, .31)), ((-.24, .0, .20), (.27, .30, .20)), ((.26, .0, .20), (.28, .30, .20)), ((0, .25, .60), (.45, .32, .40)), ((-.02, .12, 1.03), (.25, .26, .24))]; d = 9.
    for i, (c, r) in enumerate(L): e = ell(P, c, r); d = e if i == 0 else smin(d, e, .055)
    return d
class Pofuduk(Karakter):
    """yumusacik bulut. taban z=0 bulutun alti: havada durmasi icin pos.z ver. cukur=[(dunya merkezi, yaricap), ...]: bastirilan yerler icine goker"""
    RL, RR = (-.80, -.22, .34), (.80, -.22, .34)
    def __init__(s, ad='pofuduk'):
        s.mat = boyali('bulutm', .95, .4, 0, .03, .10, 9.); b = sdf(ad+'g', bulutgov, (-1., -.6, -.15), (1., .75, 1.45), .034, s.mat); V = noktalar(b); t = np.clip((V[:, 2]-.02)/.95, 0, 1); C = mixc(np.tile(rgb('#ff86b6'), (len(V), 1)), rgb('#ffcadf'), t/.32); C = mixc(C, rgb('#f8f3f6'), (t-.28)/.40); boya(b, C); hm = pbr('bulkol', '#ffdbe7', .95, Sheen_Weight=.5, Emission_Color='#ffe3ec', Emission_Strength=.03)
        super().__init__(ad, b, yuz=(0, .60), aral=.185, gr=.122, agz=.235, agw=.115, iris='mavi', kapak='#ffb9d2', kasr='#c9658e', kol=(.56, .40), kolr=.075, elr=.125, kolm=hm, elm=hm); s.don = False
    def pose(s, pos=(0, 0, 0), L=RL, R=RR, cukur=(), dalga=0., **k):
        super().pose(pos, L=L, R=R, **k); show([s.pr[-1], s.pr[1]], False)
        if cukur or s.don:
            H = s.H; bx, by = k.get('bx', 0.), k.get('by', 0.); t = np.clip(s.V0[:, 2]/H, 0, None)**2; P = s.V0.copy(); P[:, 0] += bx*H*t; P[:, 1] -= by*H*t; M = Matrix.LocRotScale(s.root.location, s.root.rotation_euler, s.root.scale) @ Matrix.LocRotScale(s.ic.location, s.ic.rotation_euler, s.ic.scale); I = M.inverted()
            for c, r in cukur:      # elipsoid (dunya merkezi, yaricaplar): icine giren noktalar bulut merkezine dogru itilir, kenari hafif kabarir
                r = np.array(r)/s.root.scale[0]; d = (P-np.array(I @ Vector(c)))/r; e = np.array(I @ (s.root.matrix_basis @ Vector((0, .05, .55)))) if False else np.array((0, .05, .55)); e = (e-np.array(I @ Vector(c)))/r; e[2] = 0; e /= np.linalg.norm(e); ax = d@e; pr = d-ax[:, None]*e; ro = np.linalg.norm(pr, axis=1); hd = np.sqrt(np.clip(1-ro**2, 0, None)); it = np.where((ro < 1) & (ax < hd), hd-ax, 0); it = np.where(ax < -1.4, 0, it); kb = .16*np.exp(-((np.linalg.norm(d, axis=1)-1.12)/.16)**2)*(it == 0); pn_ = pr/np.maximum(ro, 1e-3)[:, None]; P = P+(it[:, None]*e+kb[:, None]*pn_)*r
            s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update(); s.don = bool(cukur); s._eg = (bx, by) if not cukur else (9, 9)
class Kertenkele(Karakter):
    """mor, sari benekli, iki ayak uzerinde yuruyen sempatik kertenkele. kuyruk: sallanma"""
    def __init__(s, ad='kertik'):
        gv = lambda P: smin(smin(smin(ell(P, (0, .02, .46), (.235, .225, .36)), ell(P, (0, -.02, .90), (.33, .28, .22)), .14), ell(P, (0, -.20, .83), (.27, .22, .145)), .10), np.minimum(ell(P, (-.17, -.05, 1.05), (.14, .15, .14)), ell(P, (.17, -.05, 1.05), (.14, .15, .14))), .05)
        s.mat = boyali('kertm', .5, .2, .25, .05, .2, 30.); b = sdf(ad+'g', gv, (-.5, -.55, 0), (.5, .45, 1.35), .028, s.mat); V = noktalar(b); C = np.tile(rgb('#7a3ff0'), (len(V), 1)); r_ = np.random.default_rng(3); bel = ell(V, (0, -.25, .42), (.17, .16, .27)); C = mixc(C, rgb('#ffd76a'), 1-sst(-.004, .02, bel)); S = V[r_.integers(0, len(V), 60)]; S = S[(S[:, 1] > -.05) | (S[:, 2] > 1.1)][:22]
        for q in S: C = mixc(C, rgb('#ffb52e'), 1-sst(.028, .042, np.linalg.norm(V-q, axis=1)))
        boya(b, C); mor = pbr('kertk', '#7a3ff0', .5, Coat_Weight=.25, Emission_Color='#7a3ff0', Emission_Strength=.05); super().__init__(ad, b, yuz=(0, 1.05), aral=.17, gr=.128, agz=.24, agw=.17, iris='amber', kapak='#6a30dd', kasr='#3a1580', kol=(.19, .60), bacak=(.12, .20), kolr=.042, elr=.068, bacr=.055, ayr=.10, kolm=mor, bacm=mor, aym=pbr('kertay', '#ffb52e', .6)); s.ky = tube('kuyruk', [(0, 0, 0)]*18, .1, mor, s.root)
    def pose(s, *a, kuyruk=0., kalk=0., **k):
        super().pose(*a, **k); r = s.gr; t = np.linspace(-1, 1, 9)
        for q in (-1, 1):      # kaslar goz kubbesinin ustune oturur
            c = s.c[q]; dx = q*r*.04+t*r*.72; dz = np.minimum(r*(.93+.14*min(1.2, k.get('kasy', 0.)))+r*.10*(1-t*t)-q*t*r*.30*k.get('kas', 0.)-r*.12*t*t, np.sqrt((1.16*r)**2-dx**2)*.995); settube(s.kas[q], np.c_[c[0]+dx, c[1]-np.sqrt(np.maximum((1.16*r)**2-dx**2-dz**2, 0)), c[2]+dz], r*.15*(1-.45*t*t))
        z = k.get('kay', 0.); u = np.linspace(0, 1, 18); q = 1.15*u; settube(s.ky, np.c_[.55*np.sin(u*2.2)*(1+.0*kuyruk)+.22*np.sin(u*4+kuyruk)*u, .12+.55*u*(1-.3*u), z+.26-.16*np.sin(u*pi*.9)+.42*u**2.2+kalk*u*.5], .125*(1-u)**.75+.012)
class Cali:
    """yuvarlanan cali (yuzu de birlikte doner). cali.pose(merkez, aci, ...)"""
    r = .40
    def __init__(s):
        s.k = Karakter('cali', lambda P: ell(P, (0, 0, .40), (.37, .37, .37)), (-.5, -.5, -.1), (.5, .5, .9), .03, dokulu('calim', '#a5682f', '#d0914a', .95, 14, .9, .04), yuz=(0, .46), aral=.135, gr=.108, agz=.21, agw=.085, iris='yesil', kapak='#a56a32', kasr='#4a2a10', yanak=False); r_ = np.random.default_rng(5); E = []
        while len(E) < 110:
            d = r_.normal(0, 1, 3); d /= np.linalg.norm(d); a = np.cross(d, r_.normal(0, 1, 3)); a /= np.linalg.norm(a); u = np.linspace(-1, 1, 9)[:, None]*r_.uniform(.5, .95); R = r_.uniform(.385, .47); q = (d*np.cos(u)+a*np.sin(u))*(R+.05*np.sin(u*5+d[0]*9)); m = q[(q[:, 1] < -.05)]
            if len(m) and (np.hypot(m[:, 0], m[:, 2]-.02) < .33).any(): continue
            E.append(q+(0, 0, .40))
        s.k.tak(cokboru('dallar', E[:60], .017, pbr('d1', '#d79a55', .9)), False); s.k.tak(cokboru('dallar', E[60:], .014, pbr('d2', '#9a5f2c', .9)), False)
    def pose(s, c, aci=0., **k): c = Vector(c); s.k.pose(c-Vector((s.r*sn(aci), 0, s.r*cs(aci))), yan=aci, **k)
    def goster(s, v=True): show(s.k.root, v) if not v else s.k.goster()
class Balon:
    """ipli balon: balon(konum, sc, egim, faz); konum balonun merkezi"""
    def __init__(s, renk='#ff2f3f', r=.32): s.g = empty('balon'); m = pbr('balonm', renk, .18, Coat_Weight=1., Emission_Color=renk, Emission_Strength=.10); s.b = sphere('bal', r, m, s.g, seg=48, noise=lambda v: v*np.c_[1-.10*(-v[:, 2]/r).clip(0), 1-.10*(-v[:, 2]/r).clip(0), np.full(len(v), 1.12)]); donel('dugum', [(.045, -1.24*r), (.014, -1.13*r), (.03, -1.08*r)], m, s.g, 16); s.ip = tube('ip', [(0, 0, 0)]*20, .008, pbr('ipm', '#fff6e8', .8), s.g); s.r = r; s.bas = [sphere('hl', r*.13, m_hl, s.g, (-.42*r, -.80*r, .52*r), 14, (1, .35, 1.4))]
    def __call__(s, p, sc=(1, 1, 1), egim=0., faz=0., gor=True): show(s.g, gor); s.g.location = p; s.g.rotation_euler = (0, egim, 0); s.g.scale = sc; u = np.linspace(0, 1, 20); z = -1.2*s.r-.26*u; a = np.maximum(z, -(p[2]-.012)/sc[2]); settube(s.ip, np.c_[.05*np.sin(u*7+faz)*u+(a-z)*.9, 0*u, a], .008)

# ---------------------------------------------------------------- col
def kumh(x, y): d = np.hypot(x, (y-0)*.9); return sst(3., 14, d)*(.75*np.sin(x*.21+1.1+y*.07)*np.cos(y*.17)+.35*np.sin(x*.47-y*.23))+.9*sst(10, 45, y)*(1+np.sin(x*.12+.6))
def kummat():
    m, n, o = newmat('kum'); g = n('ShaderNodeNewGeometry'); t = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=.55, Detail=3.); c = n.ramp(t.outputs[0], [(.35, '#ffab72'), (.65, '#ffc591')]); w = n('ShaderNodeTexWave', dict(bands_direction='Y'), Vector=g.outputs[0], Scale=.95, Distortion=3.2, Detail=1.5); n.set(w, 'Detail Scale', .7); k = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=60., Detail=1.); h = n.math('ADD', w.outputs[1], n.math('MULTIPLY', k.outputs[0], .25))
    b = n('ShaderNodeBsdfPrincipled', Roughness=.95, i0=c, Normal=n('ShaderNodeBump', Strength=.45, Distance=.05, Height=h).outputs[0]); n.set(o, 0, b.outputs[0]); return m
m_kum = kummat()
def col_kur():
    """col sahnesi: kum, gok, masa dagi, uzak kaktusler, cakil"""
    zemin('kumz', kumh, m_kum, (-46, 46), (-12, 75), (230, 230)); gok('gokk', [(0, '#ffcf9a'), (.045, '#ffc898'), (.13, '#8fdccf'), (.24, '#35bcc6'), (.6, '#1597b4'), (1, '#0f7fa6')], '#ffe9dc', .30, .90)
    kaya = cizgili('kaya', ['#e88a62', '#ee9a6e', '#e07f5b', '#f0a578', '#e69068'], 2, .32, .95, .1, .03)
    for x, y, r, h in ((-11, 42, 5.2, 7.5), (-3.8, 50, 2.6, 5.2), (9.5, 46, 4.6, 9.), (17, 52, 5, 6), (-20, 50, 6, 9)):
        o = donel('masa', [(r*1.55, -1), (r*1.32, h*.18), (r*1.05, h*.34), (r*.94, h*.60), (r*.97, h*.80), (r*.92, h*.97), (r*.80, h*1.0), (.01, h*1.01)], kaya, None, 40); v = noktalar(o); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1+.07*np.sin(a*5+x)+.04*np.sin(a*11+y))[:, None]; o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); o.data.update(); o.location = (x, y, kumh(x, y)-.5)
    u = pbr('uzakk', '#79b48d', .9); r_ = np.random.default_rng(11)
    for x, y, b in ((-3.6, 13, 1.5), (4.3, 17, 1.9), (-6.5, 24, 2.1), (1.7, 27, 1.7)):
        g = empty('uk'); g.location = (x, y, kumh(x, y)-.1); g.scale = (b,)*3; tube('uk', [(0, 0, z) for z in (0, .5, 1, 1.35, 1.46, 1.5)], [.17, .19, .18, .15, .10, .02], u, g); [tube('uk', bez([(0, 0, z), (k*.5, 0, z-.08), (k*.42, 0, z+.1), (k*.42, 0, z+.5)], 12), .10, u, g) for k, z in ((-1, .55), (1, .75))]; [sphere('uk', .10, u, g, (k*.42, 0, z+.5), 16) for k, z in ((-1, .55), (1, .75))]
    tas = dokulu('tasm', '#c97f58', '#e3a67c', .9, 5, .5, .04); [sphere('tas', q, tas, None, (x, y, kumh(x, y)+q*.25), 24, (1.15, .9, .62), lambda v: v*(1+.10*np.sin(v[:, 0]*31+2)*np.cos(v[:, 2]*27))[:, None]) for x, y, q in ((.66, -1.95, .085), (.80, -1.85, .05), (-.62, -2.2, .06), (-1.5, -.2, .10), (1.75, .9, .13), (-1.7, 2.4, .16))]
    n = 90; x, y = r_.uniform(-6, 6, n), r_.uniform(-2, 12, n); k = np.hypot(x, y) > 1.6; x, y = x[k], y[k]; serp('cakil', np.c_[x, y, kumh(x, y)+.005], r_.uniform(.02, .07, len(x)), dokulu('cakm', '#d98a5e', '#f2b98c', .9))
def col_isik(c=(0, 0, .8), **k): isik(c, **{**dict(gunes=2.5, gr='#ffd9ab', gyon=(-.55, -.75, .95), key=70, kr='#ffdcb8', fill=45, fr='#bfeaff', rim=190, rr='#ffc4a0', amb=.62, ar='#cfeaff'), **k})
class Gokkusagi:
    """gokkusagi(guc 0..1): arkada yumusak yay"""
    def __init__(s, R=6.2, y=24, z=-.6, en=1.5, x=0.):
        a = np.linspace(0, pi, 80); v = [(x+(R+en*q)*cs(t), y, z+(R+en*q)*sn(t)) for t in a for q in (0, 1)]; m, n, o = newmat('gkm'); g = n('ShaderNodeNewGeometry'); p = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); dx = n.math('SUBTRACT', p.outputs[0], x); dz = n.math('SUBTRACT', p.outputs[2], z); r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', dx, dx), n.math('MULTIPLY', dz, dz))); t = n.math('DIVIDE', n.math('SUBTRACT', r, R), en); c = n.ramp(t, [(.05, '#a56bff'), (.25, '#3f9dff'), (.42, '#3fe08a'), (.60, '#ffe64a'), (.78, '#ff9d3a'), (.95, '#ff4f6a')]); al = n.math('MULTIPLY', n.math('SMOOTH_MIN', n.math('MULTIPLY', t, 6.), n.math('MULTIPLY', n.math('SUBTRACT', 1., t), 6.)), 1., True); s.v = n('ShaderNodeValue'); e = n('ShaderNodeEmission', Color=c, Strength=.85); n.set(o, 0, n('ShaderNodeMixShader', i0=n.math('MULTIPLY', al, s.v.outputs[0]), i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=e.outputs[0]).outputs[0]); s.o = mesh('gk', v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(79)], m); s.o.visible_diffuse = s.o.visible_shadow = False
    def __call__(s, g): show([s.o], g > .01); s.v.outputs[0].default_value = g*.62
class Filizler:
    """yagmurdan sonra kumdan cikan minik cicekler: filiz(f, f0)"""
    def __init__(s, yer):
        s.g = []; ye = pbr('filsap', '#3fb95a', .7); R = [pbr('fy%d' % i, c, .6, Emission_Color=c, Emission_Strength=.08) for i, c in enumerate(('#ff5fa2', '#fff2d8', '#ffd23e', '#b98cff'))]; o_ = pbr('filorta', '#ffb52e', .7)
        for i, (x, y, b) in enumerate(yer):
            g = empty('filiz'); g.location = (x, y, kumh(x, y)-.01); g.rotation_euler = (.10, .12*(-1)**i, .5*sn(i*1.7)); tube('sap', bez([(0, 0, 0), (.02, 0, .08), (-.02, 0, .16), (0, -.02, .24)], 8), .012, ye, g); m = R[i % 4]; [sphere('fyp', .045, m, g, (.062*cs(a), -.045, .25+.062*sn(a)), 14, (1, .45, 1)) for a in np.linspace(0, TAU, 5, False)+.3]; sphere('fo', .036, o_, g, (0, -.065, .25), 14, (1, .6, 1)); q = sphere('fyy', .06, ye, g, (.05, 0, .05), 14, (1, .4, .35)); q.rotation_euler = (0, -.5, 0); s.g.append((g, b, i*2.3 % 11))
    def __call__(s, f, f0):
        for i, (g, b, d) in enumerate(s.g): q = back((f-f0-d*1.6)/11., 1.8) if f > f0+d*1.6 else 0; show(g, q > .02); g.scale = (max(q, .01)*b,)*3; g.rotation_euler[1] = .12*(-1)**i+.05*sn(f*.09+i)
class Yagmur:
    """bulutun altindan dusen iri damlalar: y(f, (x, y, z_ust), oran, engel=(x, y, r, z)): engelin ustune gelen orada biter"""
    def __init__(s, n=46): r_ = np.random.default_rng(4); s.k = r_.uniform(0, 1, (n, 3)); s.o = serp('damla', s.k*0, .02, pbr('damlam', '#8fdcff', .12, Coat_Weight=1., Emission_Color='#5cc4ff', Emission_Strength=.45)); s.o.scale = (1, 1, 2.1)
    def __call__(s, f, f0, c=(0, 0, 1.6), oran=1., engel=None, gen=.62):
        n = len(s.k); show([s.o], oran > 0 and f > f0); a = s.k[:, 0]*TAU; q = np.sqrt(s.k[:, 1])*gen; x, y = c[0]+q*np.cos(a), c[1]+q*np.sin(a)*.65; per = 17.; t = (f-f0)-s.k[:, 2]*per; u = np.where(t < 0, -1, t % per); z = c[2]-.012*u**2-.03*u; alt = np.zeros(n)
        if engel: alt = np.where(np.hypot(x-engel[0], y-engel[1]) < engel[2], engel[3], 0)
        r = .026*(.8+.5*s.k[:, 1])*((u >= 0) & (z > alt) & (np.arange(n) < oran*n))*np.clip(u/3, 0, 1); yerlestir(s.o, np.c_[x, y, np.maximum(z, .02)/2.1], r)

# ==== FILM
if __name__ == '__main__':
    col_kur(); D = Diken(); P = Pofuduk(); K = Kertenkele(); C = Cali(); B = Balon(); G = Gokkusagi(); Y = Yagmur(); TZ = Toz(9, '#ffd0a0'); PS = Sacil(12, pbr('parcam', '#ff2f3f', .3, Coat_Weight=.6), .035)
    FZ = Filizler([(-.95, -.55, 1.), (.98, -.62, .95), (.62, -1.15, 1.05), (-.55, -1.25, .85), (-1.25, .5, 1.1), (1.35, .55, 1.1), (.24, -1.55, .7), (-1.0, 1.6, 1.2), (.75, 1.9, 1.2)])
    PR = sphere('lastik', .13, pbr('lastikm', '#ff2f3f', .25, Coat_Weight=.8), None, seg=24, scale=(1, .85, .42), noise=lambda v: v*(1+.22*np.sin(np.arctan2(v[:, 1], v[:, 0])*4+.6)*(v[:, 2] < .04))[:, None])
def nefes(f, h=1.): return .012*sn(f*.17*h)
def pose(f):
    sh = 1+sum(f > c for c in KESME); n = nefes(f); kp = kirp(f, 16, 74, 152, 166, 211, 226, 306, 322, 356, 431, 477, 498, 545)
    vk, vc, vb, vp = sh == 2, sh == 3, sh == 1 and f < 46, (sh == 4 and f > 246) or sh >= 5; P.goster() if vp else P.gizle(); K.goster() if vk else K.gizle(); C.goster(vc); D.goster()
    B((0, 0, 1), gor=vb); G(yum(f, 566, 596) if sh == 9 else 0); Y(f, 482, (0, 0, 1.6), 0); FZ(f, 522 if sh >= 8 else 9999); TZ(f, -99); PS(f, -99); show([PR], sh == 1 and f >= 47); col_isik()
    if sh == 1:
        # --- balon
        c = kv(f, (1, (.80, -.55, 1.66)), (14, (.62, -.62, 1.10)), (30, (.40, -.70, .60)), (40, (.36, -.70, .56))); c.x += .04*sn(f*.35)*(f < 28); sik = yum(f, 36, 45); q = yum(f, 26, 37)
        B(c, (1+.10*sik, 1, 1-.10*sik+.02*sn(f*2)*sik), .12*sn(f*.3)*(1-q), f*.4, vb)
        L = kv(f, (1, (-.70, -.20, .95)), (22, (-.66, -.25, .85)), (36, (.12, -1.0, .34)), (45, (.20, -.98, .34)), (47, (.04, -.74, .30)), (60, (.0, -.70, .28)), (70, (-.45, -.45, .42))); R = kv(f, (1, (.70, -.25, 1.05)), (22, (.86, -.40, .72)), (36, (.96, -.92, .50)), (45, (.88, -.95, .48)), (47, (.36, -.84, .36)), (60, (.34, -.78, .33)), (70, (.52, -.45, .38)))
        zp, ez = zipla(f, 8, 9, .10); au = k_(f, (26, 0), (35, 1), (48, 1), (52, 0)); y = yay(f, 46, .10)
        D.pose((-.24, 0, zp), yaw=.12, L=L, R=R, dirL=(-.30, -.30+.2*(1-q), -.10-.16*q), dirR=(.32, -.15, -.12), ez=ez+n-.06*sik*(f < 46)+y, bx=.05*q*(f < 46)+.03*sn(f*.5)*(1-q), by=.05*q*(f < 46)-.05*soner(f, 46, 5), lid=max(au, kp), mutlu=True, gx=k_(f, (1, .7), (20, .6), (46, .6), (54, .7), (60, .2), (66, 0), (72, 0)), gz=k_(f, (1, .8), (24, -.4), (50, -.6), (58, 1), (64, 1), (70, 0)), mo=k_(f, (1, .8), (24, .7), (34, 0), (49, 0), (53, .35), (70, .25), (74, 0)), mc=k_(f, (1, 1), (49, 1), (53, -.1), (70, -.4)), mw=k_(f, (49, 1), (53, .55)), kas=k_(f, (1, .2), (48, .2), (54, .6), (72, 1)), kasy=k_(f, (1, .7), (30, .3), (49, .3), (53, 1), (72, .4)), pup=k_(f, (1, .62), (48, .62), (53, .36), (70, .5)))
        PS(f, 46, (c.x, c.y, .58), .085, .006, 20)
        t = ur(f, 47, 63); zt = 1.29; PR.location = (-.24+(.55*(1-t)**1.2)*cs(t*7)*.8+.02, -.10-.45*(1-t), 1.0+1.25*sn(pi*min(1, t*1.08+.08))*.62*(1-t)**.5+t*(zt-1.0)); PR.rotation_euler = (.35+3*(1-t), .15+5*(1-t)+.10*yay(f, 63, 1), .5*(1-t)); PR.scale = (1, .85, .42*(1+yay(f, 63, .5)))
        camera(Vector((.02, -6.2, 1.0))+sars(f, 46, .035, 3), Vector((.05, 0, .84))+Vector((0, 0, .06*(1-yum(f, 1, 30)))), 28, fst=3.2)
    elif sh == 2:
        # --- kertenkele
        gir = ur(f, 77, 100); x = 1.62-1.24*(1-(1-gir)**1.5); w = f*.9; t = ur(f, 118, 130); kc = ur(f, 131, 150); a = 1-yum(f, 97, 102); FL, FR, zz, sl = yuru(f, .9, .20, .12); sar = yum(f, 99, 108); don = 1. if 108 <= f < 118 else 0; hv = 0 < t < 1
        z = 4*.94*t*(1-t); kx = x+.16*t+3.0*kc**1.35; FL, FR = ayaklar(FL, FR, .13); FL = Vector(FL)*1.; FR = Vector(FR)*1.
        if a <= .02 and not kc: FL, FR = Vector((-.13, 0, 0)), Vector((.13, 0, 0))
        elif not kc: FL.y *= a; FL.z *= a; FR.y *= a; FR.z *= a
        if hv: s_ = sn(pi*t)**.5; FL = Vector((-.13-.24*s_, -.05, .10*s_+.06*s_*sn(f*2.2))); FR = Vector((.13+.24*s_, -.05, .10*s_-.06*s_*sn(f*2.2)))
        L = kv(f, (77, (-.52, -.30, .82)), (99, (-.55, -.30, .74)), (108, (-.48, -.42, .56)), (117, (-.48, -.42, .56)), (120, (-.55, -.15, 1.15)), (130, (-.50, -.2, 1.05))); R = kv(f, (77, (.52, -.30, .82)), (99, (.50, -.32, .74)), (108, (-.12, -.52, .56)), (117, (-.12, -.52, .56)), (120, (.55, -.15, 1.15)), (130, (.50, -.2, 1.05)))
        if hv or kc: L.z += .10*sn(f*2.1); R.z += .10*cs(f*2.1)
        tt_ = .012*sn(f*2.6)*(110 <= f < 118); bg = yum(f, 109, 114)
        K.pose((kx+tt_, -.22, z), yaw=k_(f, (77, -.55), (100, -.30), (117, -.15), (121, 0), (130, 0), (133, 1.15)), yan=sl*a*(kc == 0)+.12*sn(f*1.8)*(kc > 0)-.10*sar*(f < 118), sc=.93, L=L, R=R, FL=FL, FR=FR, kay=(zz*a if not kc else abs(sn(f*.9))*.08), egil=.22*(kc > 0), ez=n+(-.14*yum(f, 114, 117) if f < 118 else .16*(1-t) if t < 1 else -.18*soner(f, 130, 3)), kuyruk=f*.35, kalk=.5*bg,
            lid=max(kirp(f, 90), yum(f, 101, 105)*(f < 109)), mutlu=True, gx=k_(f, (77, -.5), (108, -.4), (114, 0)), gz=k_(f, (108, -.1), (118, 0)), pup=k_(f, (77, .56), (109, .56), (112, .26)), mo=k_(f, (77, .8), (98, .8), (103, 0), (111, 0), (114, .20), (117, .22), (119, 1.0), (150, .9)), mz=.40*yum(f, 116, 119), mc=k_(f, (77, 1), (109, 1), (113, -.4), (119, -.1)), mw=k_(f, (109, 1), (113, .5), (117, .5), (119, 1.12)), kasy=k_(f, (77, .3), (109, .3), (113, 1.2)), kas=k_(f, (109, 0), (113, .7)))
        TZ(f, 131, (.75, -.25, .02), .85, 18)
        L = kv(f, (77, (-.52, -.3, .45)), (84, (-.50, -.3, .40)), (92, (-.72, -.22, .92)), (100, (-.66, -.4, .82)), (108, (.12, -.70, .30)), (120, (.12, -.70, .30)), (126, (-.35, -.60, .62)), (146, (-.38, -.55, .55)), (158, (-.52, -.3, .35))); R = kv(f, (77, (.52, -.3, .45)), (84, (.50, -.3, .40)), (92, (.72, -.28, .98)), (100, (.72, -.5, .80)), (107, (.74, -.66, .50)), (118, (.74, -.66, .50)), (124, (.80, -.35, .75)), (146, (.72, -.35, .62)), (158, (.52, -.3, .35)))
        zp, ez = zipla(f, 90, 8, .10); D.pose((-.44, 0, zp), yaw=k_(f, (77, .10), (92, .22), (118, .2), (132, .30), (146, .30), (154, .04)), L=L, R=R, dirL=(-.28, -.18*yum(f, 100, 107)*(f < 126), -.14-.12*yum(f, 100, 107)*(1-yum(f, 118, 126))), dirR=(.22, -.12, -.16), ez=ez+n+yay(f, 118, .08), bx=.07*sar*(f < 119)-.07*soner(f, 119, 7)*(f >= 119), lid=max(kp, yum(f, 102, 106)*(1-yum(f, 116, 118))), mutlu=True, gx=k_(f, (77, .8), (117, .8), (132, 1), (148, 1), (154, 0)), gz=k_(f, (77, 0), (118, 0), (123, 1), (130, .1), (150, 0)), pup=k_(f, (77, .5), (88, .62), (117, .62), (120, .34), (145, .45)), mo=k_(f, (77, 0), (86, .2), (91, .85), (101, .7), (105, 0), (117, 0), (120, .7), (136, .4), (144, 0)), mc=k_(f, (77, .1), (90, 1), (117, 1), (120, -.2), (146, -.3), (156, -.8)), mw=k_(f, (117, 1), (120, .6), (146, .6), (150, 1)), kas=k_(f, (77, .6), (90, .1), (117, .1), (121, .5), (156, 1.1)), kasy=k_(f, (77, .2), (90, .9), (117, .5), (120, 1.1), (150, .3)))
        camera((.05, -6.4, 1.05), (.10, 0, .86), 31, fst=3.4)
    elif sh == 3:
        # --- cali
        sd = 184; u = ur(f, 161, sd); xs = .62; x = xs+2.0*(1-u)**1.6 if f <= sd else xs+k_(f, (sd, 0), (188, -.05), (192, 0), (195, .03), (203, .22)) + (3.4*ur(f, 203, 214)**1.7); ac = (x-xs)/C.r; kr = 1. if 193 <= f else 0
        C.pose((x, -.20, C.r+.045+.05*abs(sn(f*.8))*(u < .8)), ac*(1 if f < 195 or f > 201 else .8), yaw=-.22, ez=n-.10*yay(f, sd, 1.), gx=k_(f, (178, -.6), (188, -.8), (196, -.8), (203, 0)), pup=k_(f, (182, .52), (188, .24)), mo=k_(f, (161, .7), (180, .6), (185, .2), (189, .55), (194, .5), (200, .6), (205, 1.2)), mc=k_(f, (161, 1), (182, 1), (187, -.4), (192, -.2), (195, 1), (202, 1), (205, -.3)), mw=k_(f, (182, 1), (187, .6), (192, .7), (195, 1.35)), dis=k_(f, (193, 0), (195, 1), (202, 1), (204, 0)), kas=k_(f, (182, 0), (188, 1)), kasy=k_(f, (182, .1), (187, .9)), lid=kirp(f, 186))
        TZ(f, 181, (.10, -.30, .02), .42, 13) if f < 200 else TZ(f, 204, (.85, -.3, .02), .8, 14)
        um = yum(f, 163, 174); du = yum(f, 200, 211); L = kv(f, (161, (-.54, -.3, .50)), (174, (-.72, -.22, .90)), (199, (-.70, -.25, .86)), (212, (-.54, -.30, .40))); R = kv(f, (161, (.54, -.3, .50)), (174, (.62, -.22, .96)), (186, (.60, -.22, .98)), (199, (.60, -.22, .94)), (212, (.56, -.30, .40)))
        D.pose((-.52, 0, 0), yaw=.06, L=L, R=R, ez=n+.05*um*(1-du)-.04*du, bx=.05*um*(1-du), gx=.8, gz=-.05, lid=max(kp, .25*du), pup=k_(f, (161, .5), (174, .62), (200, .62), (206, .45)), mo=k_(f, (165, 0), (174, .6), (190, .55), (201, .2), (204, 0)), mc=k_(f, (161, .2), (172, 1), (194, 1), (208, -.9)), mw=k_(f, (161, .8), (174, 1)), kas=k_(f, (161, .8), (172, .5), (196, .5), (208, 1.2)), kasy=k_(f, (161, .3), (172, .8), (198, .8), (210, .2)))
        camera((-1.35, -6.2, .95), (.06, 0, .80), 32, fst=3.4)
    elif sh == 4:
        # --- uzuntu ve golge
        ku = yum(f, 238, 254); du = yum(f, 236, 250)+yay(f, 250, .12, .5, .10)*(f > 250); fr = yum(f, 262, 270)
        g = kv(f, (247, (-4.3, -2.25, 2.55)), (276, (-1.62, -2.25, 2.62)), (292, (-1.60, -2.25, 2.60))); P.pose(g, lid=1)
        L = kv(f, (215, (-.58, -.30, .46)), (236, (-.56, -.30, .40)), (252, D.AL), (264, D.AL), (274, (-.55, -.22, .30))); R = kv(f, (215, (.60, -.30, .46)), (220, (.62, -.35, .44)), (229, (.54, -.62, .62)), (238, (.54, -.62, .60)), (252, D.AR), (264, D.AR), (274, (.55, -.22, .30)))
        D.pose((0, 0, 0), yaw=.04, sc=1-.09*ku, L=L, R=R, dirR=(.24, -.05, -.18), dus=du*(1-.5*fr), ez=n*1.3-.06*ku+.05*sn(pi*ur(f, 240, 252))+.07*fr, by=.05*ku*(1-fr), bx=.03*yum(f, 221, 229)*(1-ku), lid=max(kp, k_(f, (215, .1), (236, .15), (252, .42), (262, .42), (267, 0)), kirp(f, 263)), gx=k_(f, (215, .8), (221, .8), (228, .75), (238, .7), (250, .0), (264, 0), (272, -.15)), gz=k_(f, (215, 0), (222, -.2), (229, -.7), (238, -.8), (252, -1), (263, -1), (270, 1)), pup=k_(f, (262, .5), (270, .62)), mo=k_(f, (239, 0), (244, .22), (250, .12), (253, 0), (266, 0), (272, .25)), mc=k_(f, (215, -.6), (238, -.7), (252, -1), (264, -1), (272, 0)), mw=k_(f, (215, .9), (264, .9), (271, .55)), kas=k_(f, (215, .9), (252, 1.4), (264, 1.4), (272, .5)), kasy=k_(f, (215, .2), (252, 0), (264, 0), (271, 1)))
        camera((.02, -5.3+.35*yum(f, 215, 292), .98), (.03, 0, .74+.03*fr), 24, fst=3)
    elif sh == 5:
        # --- tanisma
        z = k_(f, (293, 2.7), (308, 1.26), (314, 1.36), (322, 1.44), (334, 1.52), (350, 1.46)); se = k_(f, (308, 0), (312, 1), (321, 1), (327, 0)); ko = yum(f, 326, 334); hy = yum(f, 319, 325); zp, ez = zipla(f, 334, 7, .13); zp2, ez2 = zipla(f, 344, 7, .10); x = -.30-.07*ur(f, 334, 341)-.05*ur(f, 344, 351); sl = hy*sn(f*1.15)
        R = kv(f, (293, P.RR), (308, (.80, -.35, .60)), (312, (.78, -.35, .92)), (321, (.78, -.35, .92)), (330, (.86, -.42, .52))); R.x += .13*se*sn(f*.95); L = kv(f, (293, P.RL), (324, P.RL), (332, (-.84, -.45, .42)))
        P.pose((.24+.02*sn(f*.12), .08, z+.03*sn(f*.2)), yaw=-.18, sc=.92, egil=.10, yan=-.10*yum(f, 300, 310)+.16*yum(f, 338, 344)*0, L=L, R=R, ez=n*1.5+yay(f, 308, -.12, .6), gx=-.55, gz=-.75, pup=.62, lid=max(kirp(f, 318, 344), yum(f, 332, 335)*0), mo=k_(f, (300, .3), (309, 1), (320, .8), (326, .5), (333, .95), (350, .9)), mc=1, kasy=k_(f, (300, .4), (309, .9), (330, .6)))
        L = kv(f, (293, (-.55, -.25, .30)), (306, (-.58, -.3, .45)), (319, (-.58, -.3, .45)), (326, (-.60, -.50, .80)), (350, (-.60, -.50, .80))); R = kv(f, (293, (.55, -.25, .30)), (306, (.58, -.3, .45)), (319, (.58, -.3, .45)), (326, (.62, -.50, .80)), (350, (.62, -.50, .80))); L.x += .10*sl; R.x += .10*sl
        D.pose((x, 0, zp+zp2), yaw=.08+.13*hy*sn(f*.75), sc=.91+.06*yum(f, 300, 325), L=L, R=R, dus=.5*(1-yum(f, 303, 312)), ez=n+.05*yum(f, 294, 304)+(ez if f < 343 else ez2)+yay(f, 304, .07), by=-.05, bx=-.08*yum(f, 334, 345), lid=kp, gx=k_(f, (293, .3), (306, .55), (350, .6)), gz=k_(f, (293, 1), (322, .9), (350, .8)), pup=k_(f, (293, .55), (300, .55), (306, .66), (319, .60), (326, .40)), mo=k_(f, (293, .2), (305, .6), (318, .4), (326, .5), (350, .55)), mc=k_(f, (293, 0), (308, .4), (318, .3), (326, -.5)), mw=k_(f, (293, .55), (308, .7), (326, .8)), kas=k_(f, (293, .4), (308, .2), (319, .3), (327, 1.2)), kasy=k_(f, (293, 1), (320, .9), (328, .6)))
        camera((.05, -6.7, .85), (.01, 0, 1.12), 31.5, fst=3.6)
    elif sh in (6, 7, 9):
        # --- sarilma (ortak yerlesim: Diken solda, Pofuduk sagda)
        sr = yum(f, 370, 380) if sh == 6 else 1 if sh == 7 else yum(f, 562, 574); dx = -.46; gul = yum(f, 436, 441)*(sh == 7); hz_ = f*1.5
        if sh == 6:
            pp = kv(f, (351, (1.05, -.05, .62)), (366, (.86, -.10, .34)), (371, (.92, .0, .42)), (379, (.43, .10, .13)), (412, (.43, .10, .13))); pe = -.13*soner(f, 379, 7)*cs((f-379)*.55) if f >= 379 else 0
            pk = dict(lid=max(yum(f, 366, 371), 0), mo=k_(f, (351, .8), (370, .9), (381, .0)), mc=1, gx=-.6, gz=-.1, pup=.62, kasy=.6)
            siki = yum(f, 368, 375)*(1-yum(f, 398, 406)); ac = yum(f, 402, 407)
            dk = dict(lid=max(kp, yum(f, 367, 371)), mutlu=False, tek=1 if f >= 392 else 0, tekac=k_(f, (392, 0), (397, .62), (412, .85)), gx=k_(f, (351, .9), (388, .7), (412, .9)), gz=k_(f, (351, .3), (390, 0)), pup=k_(f, (351, .36), (390, .45)), mo=k_(f, (351, .5), (366, .5), (370, .30), (394, .30), (400, 0)), mc=k_(f, (351, -.6), (394, -.5), (404, -.1)), mw=k_(f, (351, .8), (368, .8), (372, 1.25), (394, 1.25), (402, .55)), dis=k_(f, (366, 0), (371, 1), (394, 1), (398, 0)), kas=1.2, kasy=k_(f, (351, .5), (368, .5), (372, -.2), (396, -.2), (406, .7)))
            D_ = dict(L=kv(f, (351, (-.46, -.60, .74)), (366, (-.42, -.62, .74)), (373, (-.20, -.54, .34)), (412, (-.22, -.54, .33))), R=kv(f, (351, (.52, -.62, .74)), (366, (.44, -.64, .74)), (373, (.12, -.55, .33)), (412, (.12, -.55, .32))), ez=n-.07*siki, bx=-.09*yum(f, 351, 368)*(1-sr)-.03*sr, dirL=(-.24, -.2, -.12), dirR=(.24, -.2, -.12)); dx += .008*sn(f*2.7)*siki
            camera((.10, -6.3+.25*yum(f, 380, 412), 1.0), (.16-.13*yum(f, 366, 382), 0, .84), 31, fst=3.4)
        elif sh == 7:
            pp = Vector((.43, .10, .13+.05*gul*abs(sn(hz_*.5)))); pe = .05*gul*sn(hz_); t0 = yum(f, 422, 430)*(1-gul); pp.x += .010*sn(f*2.9)*t0
            pk = dict(lid=max(k_(f, (413, 1), (418, 1), (421, 0), (434, 0), (438, 1)), 0), gx=k_(f, (418, -.4), (426, -.9), (434, .2)), gz=-.35, pup=k_(f, (418, .55), (426, .42)), mo=k_(f, (413, 0), (434, 0), (439, 1.05), (470, 1.15))*(1-.22*gul*abs(sn(hz_*.5))), mc=k_(f, (413, 1), (420, .5), (426, -.2), (434, .1), (438, 1)), mw=k_(f, (418, 1), (426, .55), (434, .7), (439, 1.1)), kasy=k_(f, (418, .3), (426, 1.1)), kas=k_(f, (420, 0), (427, .6), (438, 0)))
            am = yum(f, 446, 458)
            dk = dict(lid=max(kp, kirp(f, 415), am*0), gx=k_(f, (413, .7), (424, .95), (450, .95), (470, .9)), gz=k_(f, (413, .1), (416, -.4), (428, .1), (470, .1)), pup=k_(f, (413, .4), (424, .58), (438, .40), (450, .66)), mo=k_(f, (413, 0), (420, .25), (436, .2), (440, .55), (450, .45), (460, .9)), mc=k_(f, (413, -.1), (440, 0), (454, 1)), mw=k_(f, (413, .55), (440, .6), (456, 1.05)), kas=k_(f, (413, .8), (440, .6), (456, .5)), kasy=k_(f, (413, .6), (424, .9), (470, .8)))
            D_ = dict(L=kv(f, (413, (-.22, -.54, .33)), (470, (-.26, -.54, .33))), R=kv(f, (413, (.12, -.55, .32)), (470, (.12, -.55, .32))), ez=n+.02*gul*sn(hz_+1), bx=-.03+.05*am, dirL=(-.24, -.2, -.12), dirR=(.24, -.2, -.12)); camera((.08, -5.6+.2*yum(f, 413, 470), 1.05), (-.03, 0, .90), 31, fst=2.8)
        else:
            pp = kv(f, (557, (.62, .0, 1.25)), (563, (.66, -.05, 1.15)), (574, (.43, .10, .13)), (640, (.43, .10, .13))); pe = -.14*soner(f, 574, 7)*cs((f-574)*.55) if f >= 574 else .05; sal = sn((f-574)*.10)*yum(f, 574, 590); pp.z += .012*sn(f*.17)*sr
            pk = dict(lid=max(yum(f, 566, 571), 0), mo=k_(f, (557, 1), (572, .8), (580, 0)), mc=1, mw=1.05, gx=-.6, gz=-.7, pup=.64, kasy=.6)
            dk = dict(lid=max(kp, yum(f, 569, 574)), mutlu=True, tek=0, gx=.7, gz=k_(f, (557, .8), (570, .2)), pup=.66, mo=k_(f, (557, .95), (572, .7), (580, 0)), mc=1, mw=1.05, kas=.35, kasy=.7, cic=1, titre=.03*sn(f*.13), by=.02, yan=.03*sal)
            if f >= 604: q = 1-yum(f, 604, 609)*(1-yum(f, 628, 633)); dk.update(tek=-1 if q < .99 else 0, tekac=1-q, gx=0, gz=0)
            D_ = dict(L=kv(f, (557, (-.62, -.3, .95)), (565, (-.62, -.62, .50)), (575, (.16, -.56, .32)), (640, (.18, -.56, .32))), R=kv(f, (557, (.72, -.35, 1.02)), (566, (.80, .05, .45)), (575, (.85, .02, .50)), (640, (.85, .02, .50))), ez=n+yay(f, 574, -.07), bx=.05*sr, dirL=(-.28, -.22, -.08-.05*sr), dirR=(.10*(1-sr)+.001, -.10*(1-sr), -.05*(1-sr))); Y(f, 470, (.45, 0, 1.3), .30*(1-yum(f, 557, 568)))
            camera((.06, -6.0-.7*yum(f, 575, 640), 1.0+.10*yum(f, 575, 640)), (.04, 0, .92+.12*yum(f, 575, 640)), 30.5, fst=3.8)
        D.pose((dx, -.14, 0), yaw=.10, **{**D_, **dk}); so = yum(f, 368, 379) if sh == 6 else sr; se = .92
        PL = Vector(P.RL).lerp(Vector((-.62, -.44, .62)), 1-so).lerp(Vector((-1.36, -.16, .34)), so); PR_ = Vector((.84, -.44, .62)).lerp(Vector((-.60, -1.06, .19)), so); PL.z += .0; PR_.z -= .22*sn(pi*so)
        P.pose(pp, yaw=-.16, yan=-.07*so, sc=.92, L=PL, R=PR_, dirL=(.05, .55*so, -.05), dirR=(.26*so+.1*(1-so), -.24*so, -.12-.17*so), ez=n+pe, **pk)
        FZ(f, 522 if sh == 9 else 9999)
    elif sh == 8:
        # --- kahkaha, yagmur, cicek
        zp = k_(f, (471, .30), (481, 1.60), (490, 1.55), (515, 1.60), (522, 1.88), (530, 1.80), (556, 1.82)); x = k_(f, (471, .78), (475, .76), (486, .04), (556, .05)); gl = 1-yum(f, 524, 529); h = f*1.5; ac = back((f-513)/13., 2.0) if f > 513 else 0; tr = yum(f, 501, 507)*(f < 516); si = .16*yum(f, 501, 512)
        P.pose((x+.02*sn(f*.2), k_(f, (471, .32), (486, .10)), zp+.05*gl*abs(sn(h*.5))), yaw=-.05, sc=.92, egil=.06, yan=.07*sn(f*.42)*gl, ez=n+.05*gl*sn(h), L=kv(f, (471, (-.80, -.35, .55)), (484, (-.42, -.62, .24)), (523, (-.42, -.62, .24)), (531, (-.62, -.55, .52))), R=kv(f, (471, (.80, -.35, .55)), (484, (.38, -.64, .22)), (523, (.38, -.64, .22)), (531, (.62, -.55, .52))), dirL=(-.12, -.1, -.1), dirR=(.12, -.1, -.1), lid=k_(f, (522, 1), (527, 0)) if f < 540 else kirp(f, 544), mutlu=True, gx=-.05, gz=-1, pup=.66, mo=(1.15-.28*abs(sn(h*.5)))*gl+k_(f, (524, 0), (530, .6), (556, .9))*(1-gl), mc=1, mw=1.1, kasy=k_(f, (522, .4), (529, 1.2)))
        Y(f, 480, (x, .05, zp+.14), k_(f, (480, .5), (490, 1), (538, 1), (556, .35)), (0, 0, .46, 1.22))
        se = yum(f, 526, 534); hp = max(0, sn((f-528)*.42))*.10*(f > 528)*(f < 552); L = kv(f, (471, (-.55, -.35, .50)), (486, (-.62, -.35, .72)), (500, (-.60, -.35, .66)), (513, (-.52, -.45, .50)), (522, (-.72, -.2, 1.02)), (556, (-.70, -.2, 1.0))); R = kv(f, (471, (.55, -.35, .50)), (486, (.62, -.35, .72)), (500, (.60, -.35, .66)), (513, (.52, -.45, .50)), (522, (.74, -.2, 1.06)), (556, (.72, -.2, 1.0)))
        D.pose((0, 0, hp), yaw=.03*sn(f*.2), L=L, R=R, cic=max(0, si+(1-si)*ac if f > 513 else si), titre=.10*tr*sn(f*2.4)+.03*sn(f*.13), ez=n-.09*yum(f, 505, 513)*(f <= 513)+(.10*soner(f, 514, 7)*cs((f-514)*.5) if f > 513 else 0), lid=max(kp, kirp(f, 489, 494)), gx=0, gz=k_(f, (471, .9), (556, 1)), pup=k_(f, (471, .58), (503, .55), (508, .40), (514, .36), (524, .66)), mo=k_(f, (471, .6), (486, .5), (500, .5), (506, .25), (513, .25), (518, 1.1), (556, .95)), mc=k_(f, (471, 1), (500, .9), (507, -.1), (513, -.1), (518, .8), (524, 1)), mw=k_(f, (500, 1), (507, .55), (513, .55), (520, 1.05)), kas=k_(f, (471, .3), (500, .3), (508, .7), (520, .3)), kasy=k_(f, (471, .8), (508, 1.1)), dirR=(.2, 0, -.2))
        camera((.03, -6.9, 1.15), (.03, 0, 1.38), 32, fst=3.8)
if __name__ == '__main__': calistir(pose)
