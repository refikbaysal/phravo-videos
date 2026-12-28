"""INEK VE UCAN DAIRE 1: "Cok agir" - minik hirsli bir uzayli, umursamaz tombul bir inegi isinla kacirmaya calisir; inek o kadar agirdir ki asagi inen daire olur.
Modeller (Inek, uzayli U, Daire, Isin, kus, cayir) bolum 2 ve 3 icin buradan alinir: from inek1 import *"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
from atolye import _R
KARE = 666
KESME = (66, 116, 200, 272, 330, 366, 430, 512, 578)
POZ = [(1, 1.)]
KAPAK = 640

# ================================================================ boyama (kose rengi)
def boyamat(name, rough=.6, sheen=.25, coat=.0, bump=.12, olc=26.):
    m, n, o = newmat(name); a = n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')); b = n('ShaderNodeBsdfPrincipled', Roughness=rough); n.set(b, 'Base Color', a.outputs[0]); n.set(b, 'Sheen Weight', sheen); n.set(b, 'Coat Weight', coat)
    n.set(b, 'Emission Color', a.outputs[0]); n.set(b, 'Emission Strength', .05)
    if bump: tc = n('ShaderNodeTexCoord'); t = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=olc, Detail=2.); n.set(b, 'Normal', n('ShaderNodeBump', Strength=bump, Distance=.02, Height=t.outputs[0]).outputs[0])
    n.set(o, 0, b.outputs[0]); return m
def boya(o, fn):
    me = o.data; V = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a = me.attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[fn(V), np.ones(len(V))].astype(np.float32).ravel()); return o
def yama_(V, c, r, k=.10, g=.16): d = np.linalg.norm((V-np.array(c))/np.array(r), axis=1)+g*pn(V*2.6, sum(c)); return 1-sst(1-k, 1+k, d)
KREM, KARAMEL, PEMBE = '#fff1da', '#b8622e', '#ff9fa6'

# ================================================================ INEK
class Inek:
    """Yatan (kalk=0) ya da ayakta (kalk~.55) tombul inek. Beden -Y'ye bakar; bas ayri doner."""
    BAS = (0, -1.0, .72)
    def __init__(s, ad='inek'):
        s.root = empty(ad); s.gv = empty(ad+'gv', s.root); mt = boyamat(ad+'bm')
        def b(P):
            d = smin(ell(P, (0, .12, .63), (.80, 1.02, .63)), ell(P, (0, -.55, .66), (.60, .48, .56)), .25)
            for k in (-1, 1): d = smin(d, ell(P, (k*.52, .62, .40), (.40, .56, .40)), .14)
            return d
        def rb(V):
            c = np.tile(rgb(KREM), (len(V), 1)); t = np.zeros(len(V))
            for q, r in (((.62, .35, 1.0), (.46, .50, .48)), ((-.62, -.10, .98), (.42, .42, .42)), ((-.55, .95, .75), (.42, .42, .42)), ((.72, -.45, .50), (.24, .22, .24)), ((-.1, .75, 1.2), (.30, .28, .3))): t = np.maximum(t, yama_(V, q, r))
            return mixc(c, rgb(KARAMEL), t)
        s.b = boya(sdf(ad+'b', b, (-1.1, -1.3, -.15), (1.1, 1.4, 1.5), .035, mt, s.gv), rb)
        # bas
        def h(P):
            d = smin(ell(P, (0, 0, .60), (.405, .36, .37)), ell(P, (0, -.17, .34), (.36, .32, .22)), .14)
            for k in (-1, 1): d = smin(d, ell(P, (k*.17, -.33, .315), (.235, .21, .165)), .07)
            return d
        ho = sdf(ad+'h', h, (-.6, -.7, 0), (.6, .5, 1.1), .022, boyamat(ad+'hm'))
        def rh(V):
            c = np.tile(rgb(KREM), (len(V), 1)); c = mixc(c, rgb(KARAMEL), np.maximum(yama_(V, (-.30, -.15, .74), (.235, .35, .235), .08, .10), yama_(V, (.36, .15, .92), (.20, .30, .20), .08, .1)))
            return mixc(c, rgb(PEMBE), 1-sst(-.03, .03, V[:, 2]-.475+.10*np.abs(V[:, 0])**1.2*2+.55*np.maximum(0, V[:, 1]+.12)))
        boya(ho, rh)
        s.k = Karakter(ad+'k', ho, yuz=(0, .665), aral=.185, gr=.118, agz=.40, iris='kahve', kapak='#e9b48a', yanak=False, kasr='#8a4526'); s.k.root.parent = s.root
        f = s.k.f; mb = pbr(ad+'bur', '#a8405a', .5)
        for k in (-1, 1): x, z = k*.145, .385; q = sphere(ad+'bur', .043, mb, f, (x, s.k.yuzey(x, z)+.006, z), 20, (1.15, .5, .8)); q.rotation_euler = (.35, k*.35, 0)
        mc = boyamat(ad+'cm'); s.cen = boya(sphere(ad+'cene', .3, mc, s.k.ic, (0, -.24, .17), 40, (.92, .86, .46)), lambda V: np.tile(rgb('#f58a94'), (len(V), 1)))
        s.ici = sphere(ad+'ici', .25, m_agiz, s.k.ic, (0, -.25, .215), 28, (.95, .86, .30))
        mk = boyamat(ad+'km'); s.kul = {}
        for k in (-1, 1):
            g = empty('kul', s.k.ic); g.location = (k*.34, .06, .80); s.kul[k] = g; e = lambda P, k=k: smin(ell(P, (k*.20, 0, 0), (.24, .07, .125)), ell(P, (k*.04, 0, 0), (.10, .07, .07)), .05)
            o = sdf('kulak', e, (-.5, -.15, -.2), (.5, .15, .2), .018, mk, g); boya(o, lambda V, k=k: mixc(np.tile(rgb(KARAMEL if k < 0 else KREM), (len(V), 1)), rgb(PEMBE), (1-sst(.75, 1.0, np.hypot((V[:, 0]-k*.21)/.17, V[:, 2]/.078)))*(V[:, 1] < -.01)))
            tube('boynuz', bez([(k*.20, .03, .88), (k*.27, .03, .97), (k*.31, .02, 1.04), (k*.24, .0, 1.12)], 14), np.linspace(.062, .020, 14), pbr(ad+'bz', '#ffd98a', .35, Coat_Weight=.4), s.k.ic)
        s.per = [tube('perc', [(0, 0, 0)]*10, .05, pbr(ad+'pr', '#9a4c22', .7, Sheen_Weight=.4), s.k.ic) for _ in range(5)]
        # agizdaki ot sapi (ucunda papatya)
        s.sap = empty('sap', s.k.ic); tube('sapc', bez([(0, 0, 0), (.10, -.10, .02), (.22, -.13, .06), (.30, -.12, -.02)], 10), .013, pbr('sapm', '#5fbf3f', .6), s.sap); s.spp = papatya_bas(s.sap, .085, _myp); s.spb = papatya_bas(s.sap, .085); s.spp.location = s.spb.location = (.31, -.12, -.03)
        # boyun, tasma, can, kuyruk, bacaklar
        s.boy = tube(ad+'by', [(0, 0, 0)]*12, .3, pbr(ad+'bym', KREM, .6, Sheen_Weight=.25, Emission_Color=KREM, Emission_Strength=.05), s.gv); s.tas = tube(ad+'ts', [(0, 0, 0)]*28, .045, pbr(ad+'tsm', '#2f6fe0', .5, Coat_Weight=.3), s.gv, True)
        s.can = empty('can', s.gv); mz = pbr('canm', '#ffc22e', .22, Metallic=.55, Coat_Weight=.6, Emission_Color='#ffb020', Emission_Strength=.10); donel('canb', [(.02, 0), (.06, -.01), (.085, -.05), (.10, -.12), (.125, -.17), (.12, -.185), (.02, -.17)], mz, s.can, 32); sphere('cand', .035, mz, s.can, (0, 0, -.19), 14)
        s.kuy = tube(ad+'ky', [(0, 0, 0)]*14, .045, pbr(ad+'kym', KREM, .6), s.gv); s.kup = boya(sdf(ad+'kp', lambda P: smin(ell(P, (0, 0, .06), (.075, .075, .11)), cone(P, (0, 0, .1), (0, 0, .24), .05, .015), .05), (-.2, -.2, -.15), (.2, .2, .35), .02, mk, s.gv), lambda V: np.tile(rgb(KARAMEL), (len(V), 1)))
        s.bc = [tube(ad+'bc', [(0, 0, 0)]*10, .16, s.boy.data.materials[0], s.root) for _ in range(4)]; mt_ = pbr(ad+'tn', '#5b3b52', .4, Coat_Weight=.3); s.tn = [sphere(ad+'tn', .18, mt_, s.root, seg=28, scale=(1, 1.1, .72)) for _ in range(4)]
    def pose(s, pos=(0, 0, 0), yaw=.45, kalk=0., ez=0., hp=(0, 0, 0), hyaw=-.33, heg=0., hyan=0., cx=0., ca=0., uc=0., sap=0., beyaz=False, sapt=0., kuy=0., ay=None, **m):
        """uc 0..1: isinda hafif parcalar (kulak, percem, can, kuyruk) havalanir. cx cene yana, ca cene asagi (0..1). ay: 4 ayak hedefi (on sol, on sag, arka sol, arka sag)"""
        s.root.scale = (1,)*3; s.root.location = pos; s.root.rotation_euler = (0, 0, yaw); s.gv.location = (0, 0, kalk); e = 1+ez; s.gv.scale = (e**-.5, e**-.5, e)
        H = Vector(s.BAS)+Vector((0, 0, kalk+.9*ez))+Vector(hp); s.k.pose(H, yaw=hyaw, egil=heg, yan=hyan, **m); k = s.k; show([k.ag, k.mo, k.di, k.ds, k.du], False)
        s.cen.location = (cx*.105, -.24, .175-.105*ca-.012*abs(cx)); s.cen.rotation_euler = (.22*ca, -.18*cx, 0); show([s.ici], ca > .15)
        for q in (-1, 1): s.kul[q].rotation_euler = (0, q*(.28-1.15*uc)+m.get('kulo', 0), -q*.15)
        for i, t in enumerate(s.per):
            x = (i-2)*.075; a = np.array((x*.6, .0, .945)); r = np.array((x*1.9, -.36, .845-.012*abs(i-2))); u = np.array((x*2.4+.05*sn(sapt*.8+i), -.05+.05*sn(sapt+i*2.), 1.27-.04*abs(i-2))); b = r*(1-uc)+u*uc; md = (a+b)/2+np.array((0, -.06*(1-uc), .11*(1-uc))); settube(t, bez([a, (a+md)/2+(0, 0, .05*(1-uc)), md, b], 10), np.linspace(.062, .014, 10))
        R = Matrix.LocRotScale(H, s.k.root.rotation_euler, None) @ Matrix.LocRotScale(None, s.k.ic.rotation_euler, None); G = lambda p: Vector((p.x*e**.5, p.y*e**.5, (p.z-kalk)/e)); a, b = Vector((0, -.42, .84)), G(R @ Vector((0, .10, .50))); P = bez([a, a+Vector((0, -.16, .10)), b+(G(R @ Vector((0, .3, .36)))-b), b], 12); settube(s.boy, P, np.linspace(.44, .30, 12))
        lo = min(1., max(0., -hp[2]/.46)); c = Vector((0, -.76-.14*lo, 1.0-.12*lo))+(H-Vector(s.BAS)-Vector((0, 0, kalk)))*.18; T = [c+Vector((.475*cs(t), -(.62-.30*lo)*.56*sn(t), -(.78-.06*lo)*(.56-.08*lo)*sn(t))) for t in np.linspace(0, TAU, 28, False)]; settube(s.tas, T, .040); s.can.location = T[7]+Vector((0, -.05, .0)); s.can.rotation_euler = (-.10-1.75*uc+.10*sn(sapt*1.7)*(uc > .02), .16*sn(sapt)*uc+.06*cx, 0)
        A = Vector((0, 1.10, .92)); B0 = Vector((-.55, 1.30, .45)); B1 = Vector((-.12, 1.35, 1.95)); q = kuy; T = B0.lerp(B1, uc)+Vector((.16*q, 0, .10*abs(q))); K = bez([A, A+Vector((0, .25, .15+.2*uc)), T+Vector((0, .05, .25*(1-2*uc))), T], 14); settube(s.kuy, K, np.linspace(.055, .032, 14)); d = Vector(K[-1])-Vector(K[-3]); s.kup.location = T; s.kup.rotation_mode = 'QUATERNION'; s.kup.rotation_quaternion = d.to_track_quat('Z', 'Y')
        y = min(1, kalk/.5); D = ay or [(-.40, -.55, .12), (.40, -.55, .12), (-.48, .72, .12), (.48, .72, .12)]; Y = [(-.36, -1.02, .13), (.40, -1.0, .13), (-.80, .22, .11), (.80, .22, .11)]; Ao = [(-.38, -.62, .40), (.38, -.62, .40), (-.45, .62, .42), (.45, .62, .42)]
        for i in range(4): t = Vector(Y[i]).lerp(Vector(D[i]), y); a = Vector(Ao[i])+Vector((0, 0, kalk)); settube(s.bc[i], bez([a, a.lerp(t, .35)+Vector((0, 0, .04)), a.lerp(t, .75), t], 10), np.linspace(.20, .125, 10)); s.tn[i].location = t+Vector((0, -.03*(1-y), -.02)); s.tn[i].rotation_euler = (.9*(1-y) if i < 2 else 0, 0, 0)
        show(tree(s.sap)[1:], sap > .03); show(tree(s.spp)[1:], sap > .03 and not beyaz); show(tree(s.spb)[1:], sap > .03 and beyaz); s.sap.scale = (max(.02, float(sap)),)*3; s.sap.location = (.20+cx*.05, -.47, .215-.03*ca); s.sap.rotation_euler = (0, .12*sn(sapt)+.25*cx, .1*cx)
        s.M = Matrix.LocRotScale(Vector(pos), s.root.rotation_euler, None) @ R      # bas uzayi -> dunya
    def agiz(s, p=(0, -.56, .22)): return s.M @ Vector(p)
CIG = .30      # geviş hizi (kare basina faz): ses de bunu kullanir, tur = 2*pi/.30 = 21 kare
def gevis(f, g=1.): a = f*CIG; return dict(cx=g*sn(a), ca=g*(.18+.16*cs(a*1.)+.05*cs(2*a)))

# ================================================================ CICEK
_mp, _my, _msp, _myp = pbr('petal', '#ffffff', .6, Emission_Color='#ffffff', Emission_Strength=.08), pbr('cgob', '#ffc21f', .6, Emission_Color='#ffb000', Emission_Strength=.1), pbr('csap', '#57b53c', .6), pbr('petal2', '#ff8fc0', .6, Emission_Color='#ff8fc0', Emission_Strength=.08)
def papatya_bas(parent, r=.1, mt=None):
    g = empty('pb', parent)
    for k in range(9): a = k*TAU/9; sphere('ptl', r*.62, mt or _mp, g, (cs(a)*r, -.1*r, sn(a)*r), 12, (1, .28, .48)).rotation_euler = (0, -a, 0)
    sphere('gbk', r*.52, _my, g, (0, -.25*r, 0), 16, (1, .7, 1)); return g
def papatya(boy=.42, r=.1, mt=None, kok=False):
    g = empty('papatya'); tube('sp', bez([(0, 0, -.03), (.03, 0, boy*.4), (-.03, 0, boy*.7), (0, 0, boy)], 8), .015, _msp, g); q = papatya_bas(g, r, mt); q.location = (0, -.02, boy); q.rotation_euler = (-.35, 0, 0)
    for k in (-1, 1): sphere('yp', .09, _msp, g, (k*.07, 0, boy*.32), 12, (1, .25, .42)).rotation_euler = (0, -k*.6, 0)
    if kok: [tube('kk', bez([(0, 0, 0), (x*.3, 0, -.05), (x*.8, y, -.08), (x, y, -.15-.03*abs(x))], 6), np.linspace(.011, .004, 6), pbr('kokm', '#c9a27a', .8), g) for x, y in ((-.06, 0), (.0, .02), (.07, .0))]
    return g

# ================================================================ UZAYLI + DAIRE
LIME, MOR = '#a9e832', '#6a3ad8'
def uz(P):
    d = smin(ell(P, (0, 0, .545), (.375, .30, .235)), ell(P, (0, .01, .70), (.22, .20, .20)), .12); d = smin(d, cone(P, (0, .02, .82), (0, .03, .95), .085, .035), .10); return smin(d, ell(P, (0, .02, .20), (.185, .155, .22)), .07)
_uo = boya(sdf('uzo', uz, (-.55, -.45, -.1), (.55, .45, 1.1), .018, boyamat('uzm', .45, .15, .25, .05)), lambda V: mixc(mixc(np.tile(rgb(LIME), (len(V), 1)), rgb('#6cc92a'), sst(.72, .98, V[:, 2])), rgb(MOR), 1-sst(.285, .305, V[:, 2])))
U = Karakter('uz', _uo, yuz=(0, .575), aral=.150, gr=.122, agz=.185, agw=.085, iris='mor', yanak=False, kapak='#8fd020', kasr='#3b6b12', kol=(.15, .26), bacak=(.09, .10), kolr=.034, elr=.062, bacr=.05, ayr=.085, kolm=pbr('uzk', MOR, .6), elm=pbr('uze', LIME, .45, Coat_Weight=.2), aym=pbr('uza', '#ff7a2e', .4))
for _k in (-1, 1): _q = sphere('uyan', .052, pbr('uyanm', '#ff8f6a', .8, Emission_Color='#ff8f6a', Emission_Strength=.1), U.f, (_k*.262, U.yuzey(_k*.262, .425)-.001, .425), 20, (1, .20, .62)); _q.rotation_mode = 'QUATERNION'; _q.rotation_quaternion = (-Vector(U.normal(_k*.262, .425))).to_track_quat('Y', 'Z')
_at = tube('anten', [(0, 0, 0)]*12, .02, pbr('antm', '#6cc92a', .5), U.ic); m_ant = glow('antg', '#ffd23f', 1.5); _ab = sphere('antb', .046, m_ant, U.ic, seg=20)
def anten(a=0., b=0., boy=.17):
    """a: 0 dik, 1 dusuk (uzgun); b: yana sallanma"""
    q = Vector((U._eg[0]*.8, -U._eg[1]*.8, 0)); p = Vector((0, .03, .93))+q; e = p+Vector((b*.2+a*.16, .02, boy*(1-1.1*a)+.0)); K = bez([p, p+Vector((0, 0, boy*.45)), p.lerp(e, .6)+Vector((0, 0, boy*(.25+.55*a))), e], 12); settube(_at, K, np.linspace(.026, .013, 12)); _ab.location = e
def cam_kubbe(name):
    """kumlanmayan cam: saydam + kenarda yumusak isiltili (parlak yansima yok)"""
    m, n, o = newmat(name); lw = n('ShaderNodeLayerWeight', Blend=.5); a = n.math('MULTIPLY_ADD', n.math('POWER', lw.outputs[1], 3.5), .55); a.node.inputs[2].default_value = .025; n.set(o, 0, n('ShaderNodeMixShader', i0=a, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=lin('#ffe4fb'), Strength=.95).outputs[0]).outputs[0]); return m
def cam_parlti(name, k=.55):
    m, n, o = newmat(name); n.set(o, 0, n('ShaderNodeMixShader', i0=k, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=(1, 1, 1, 1), Strength=1.).outputs[0]).outputs[0]); return m
class Daire:
    """kubbeli ucan daire; uzayli U icinde durur (ic uzayi: D.root). pose(pos, egx, egy, kubbe 0..1 acik, kol 0..1 kol cekisi, isikf kare)"""
    def __init__(s):
        s.root = empty('daire'); mg = pbr('dg', '#f2503c', .25, Metallic=.15, Coat_Weight=.8, Emission_Color='#f2503c', Emission_Strength=.06); mk = pbr('dk', '#fff0cf', .35, Coat_Weight=.5); mi = pbr('di', '#3a2a6a', .6); s.govde = empty('dgv', s.root); g = s.govde
        donel('ust', [(.60, .035), (.66, .05), (.655, .08), (.60, .125), (.52, .17), (.50, .19), (.475, .19), (.46, .15), (.45, .05)], mg, g, 72); donel('alt', [(.20, -.26), (.30, -.24), (.46, -.16), (.60, -.05), (.66, .0), (.67, .03), (.66, .05), (.60, .05)], mg, g, 72)
        donel('serit', [(.655, -.005), (.690, .005), (.700, .025), (.690, .045), (.655, .055)], mk, g, 72); donel('taban', [(.02, .11), (.47, .11), (.47, .12), (.02, .125)], mi, g, 48); donel('yaka', [(.485, .17), (.53, .175), (.535, .20), (.515, .215), (.485, .21)], mk, g, 64)
        s.mi = [glow('dl%d' % i, c, 1.6) for i, c in enumerate(('#ffd84a', '#6af0ff'))]; [sphere('ampul', .042, s.mi[k % 2], g, (.605*cs(a), .605*sn(a), .125), 16) for k, a in ((k, (k+.5)*TAU/12) for k in range(12))]
        donel('agz', [(.16, -.30), (.21, -.31), (.23, -.28), (.22, -.24), (.14, -.24)], mk, g, 40); s.mz = glow('dz', '#c8ffd8', 1.4); sphere('mercek', .15, s.mz, g, (0, 0, -.27), 24, (1, 1, .3))
        s.kub = empty('kub', g); s.kub.location = (0, .50, .20); q = halfsphere('kubbe', .495, cam_kubbe('dcam'), s.kub); q.location = (0, -.50, 0); q.scale = (1, 1, 1.95); q.visible_shadow = q.visible_glossy = False; s.cm = q; mp = cam_parlti('dpar')
        for a, e0, e1, w in ((-.62, .50, 1.05, .020), (-.44, .74, 1.02, .012)): e = np.linspace(e0, e1, 12); z = tube('parilti', np.c_[.497*np.cos(e)*sn(a), -.50-.497*np.cos(e)*cs(a), .497*1.95*np.sin(e)], w*np.sin(np.linspace(.25, pi-.25, 12)), mp, s.kub); z.visible_shadow = z.visible_glossy = False
        blok('pan', (0, -.33, .20), (.22, .06, .085), mk, g, .03); s.dug = [sphere('dug', .024, glow('dg%d' % i, c, 1.1), g, (-.12+.08*i, -.395, .235), 12) for i, c in enumerate(('#ff4f7a', '#4fe08a', '#ffc83a'))]
        s.kp = empty('kolp', g); s.kp.location = (.30, -.24, .16); tube('kolc', [(0, 0, 0), (0, 0, .13), (0, 0, .26)], .019, metal('kolm', '#dfe4f0', .25), s.kp); sphere('kolt', .058, pbr('kolk', '#ffcf30', .25, Coat_Weight=.8, Emission_Color='#ffcf30', Emission_Strength=.12), s.kp, (0, 0, .27), 20); sphere('kolb', .07, mi, g, (.30, -.24, .15), 16, (1, 1, .6))
        U.root.parent = g
    def pose(s, pos, egx=0., egy=0., yaw=0., kubbe=0., kol=0., f=0, ez=0., cam=True, mercek=1.):
        """egx one, egy saga yatma"""
        s.root.location = pos; s.root.rotation_euler = (egx, egy, yaw); e = 1+ez; s.govde.scale = (e**-.5, e**-.5, e); s.kub.rotation_euler = (-1.9*kubbe, 0, 0); s.kp.rotation_euler = (.55-1.35*kol, 0, 0); s.M = Matrix.LocRotScale(Vector(pos), s.root.rotation_euler, None) @ Matrix.LocRotScale(None, None, s.govde.scale)
        for i, m in enumerate(s.mi): setglow(m, 1.5+.7*sn(f*.22+i*pi))
        setglow(s.mz, .3+1.1*mercek)
    def topuz(s, kol): a = .55-1.35*kol; return Vector((.30, -.24-.27*sn(a), .16+.27*cs(a)))      # kol topuzu, daire uzayinda
UT = Vector((0, .02, -.03))      # uzaylinin daire icindeki yeri
D = Daire()
def uzayli(el='kol', kol=0., dl=None, dr=None, at=0., ab=0., gor=.76, pos=UT, icerde=True, cx=0., **m):
    """el='kol': iki el kolda; 'tek': sag el kolda; None: L/R verilir"""
    t = D.topuz(kol)-Vector(pos)
    if el == 'kol': m['R'] = t+Vector((.02, 0, .01)); m['L'] = t+Vector((-.075, -.02, .02))
    if el == 'tek': m['R'] = t
    U.yx = .055*cx; U.pose(pos, dirL=dl, dirR=dr, **m); anten(at, ab); U.em.node_tree.nodes['iris'].outputs[0].default_value = gor
    if icerde: show([U.bt[-1], U.bt[1], U.ay[-1], U.ay[1]], False)
_yz = U.yuzey; U.yuzey = lambda x, z, yok=None: min(_yz(x, z), -.15)      # kas uclari basin yanina kivrilmasin
def daire_dunya(p): return D.M @ Vector(p)

# ================================================================ ISIN (yari saydam koni) + yere dusen renk
class Isin:
    def __init__(s, renk='#86ffb4'):
        m, n, o = newmat('isinm'); tc = n('ShaderNodeTexCoord'); z = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]).outputs[2]; lw = n('ShaderNodeLayerWeight', Blend=.5); k = n.math('POWER', n.math('SUBTRACT', 1., lw.outputs[1]), 1.3); s.fz = n('ShaderNodeValue'); s.gc = n('ShaderNodeValue')
        dl = n.math('SINE', n.math('ADD', n.math('MULTIPLY', z, 30.), s.fz.outputs[0])); r = n.math('MULTIPLY_ADD', dl, .22); r.node.inputs[2].default_value = .78; a = n.math('MULTIPLY', n.math('MULTIPLY', k, r), s.gc.outputs[0], True); up = n.math('MULTIPLY_ADD', z, .5); up.node.inputs[2].default_value = .55; a = n.math('MULTIPLY', a, up)
        n.set(o, 0, n('ShaderNodeMixShader', i0=a, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=lin(renk), Strength=.95).outputs[0]).outputs[0])
        A = np.linspace(0, TAU, 72, False); v = [(r_*cs(a), r_*sn(a), z_) for z_, r_ in ((1, .17), (.75, .3775), (.5, .585), (.25, .7925), (0, 1.)) for a in A]; s.o = mesh('isin', v, [(i*72+j, i*72+(j+1) % 72, (i+1)*72+(j+1) % 72, (i+1)*72+j) for i in range(4) for j in range(72)], m); s.o.visible_shadow = s.o.visible_diffuse = s.o.visible_glossy = False
        l = bpy.data.lights.new('spot', 'SPOT'); l.color = lin(renk)[:3]; l.spot_blend = .35; l.shadow_soft_size = .12; s.l = link(bpy.data.objects.new('spot', l))
    def pose(s, f, hedef, guc=1., boy=1., r=1.25, hiz=.35, isik_=260.):
        """hedef: yerdeki orta nokta; boy 0..1 isinin ne kadar indigi; guc saydamlik"""
        a = daire_dunya((0, 0, -.27)); b = Vector(hedef); v = b-a; show([s.o, s.l], guc > .01 and boy > .02)
        q = (-v).to_track_quat('Z', 'Y'); s.o.rotation_mode = 'QUATERNION'; s.o.rotation_quaternion = q; s.o.location = a+v*boy; R = .17*r+(r-.17*r)*boy; s.o.scale = (R, R, v.length*boy); s.fz.outputs[0].default_value = f*hiz; s.gc.outputs[0].default_value = .36*guc
        s.l.location = a; s.l.rotation_mode = 'QUATERNION'; s.l.rotation_quaternion = v.to_track_quat('-Z', 'Y'); s.l.data.spot_size = min(2.6, 2*math.atan2(r, v.length)); s.l.data.energy = isik_*guc*sst(.6, 1., boy)*(v.length/3)**2

# ================================================================ KUS (direkteki seyirci)
_ko = boya(sdf('kuso', lambda P: smin(smin(ell(P, (0, 0, .15), (.135, .14, .145)), ell(P, (0, .10, .11), (.09, .16, .08)), .06), cone(P, (0, .2, .12), (0, .36, .17), .045, .03), .04), (-.25, -.25, -.05), (.25, .5, .4), .014, boyamat('kusm')), lambda V: mixc(np.tile(rgb('#3f9bf2'), (len(V), 1)), rgb('#fff3dc'), 1-sst(.9, 1.1, np.hypot(V[:, 0]/.095, (V[:, 2]-.09)/.085)+5*np.maximum(0, V[:, 1]+.02))))
KU = Karakter('kus', _ko, yuz=(0, .195), aral=.056, gr=.036, agz=.05, kapak='#2f82d8', yanak=False, kas=True); _gg = sdf('gaga', lambda P: cone(P, (0, 0, 0), (0, -.09, -.01), .032, .006), (-.06, -.13, -.06), (.06, .06, .06), .009, pbr('gagam', '#ff9a2e', .4)); _gg.parent = KU.f; _gg.location = (0, -.135, .155)
_kt = {k: sphere('kan', .10, pbr('kanm', '#2b7bd6', .7), KU.ic, (k*.125, .05, .14), 20, (.28, 1.05, .62)) for k in (-1, 1)}; [tube('ppl', [(k*.045, 0, .02), (k*.045, -.01, -.02), (k*.045, -.05, -.025)], .010, pbr('pplm', '#ff9a2e', .5), KU.ic) for k in (-1, 1)]; [tube('ibk', bez([(0, .0, .285), (0, .0, .33), (0, .02+.03*i, .36), (0, .05+.03*i, .35-.02*i)], 6), np.linspace(.014, .005, 6), pbr('ibm', '#2b7bd6', .7), KU.ic) for i in range(3)]
def kus(pos, yaw=0., kanat=0., **m):
    KU.pose(pos, yaw=yaw, **m); show([KU.ag, KU.mo, KU.di, KU.ds, KU.du], False)
    for k in (-1, 1): _kt[k].rotation_euler = (0, -k*1.2*kanat, 0)

# ================================================================ CAYIR
def yer(x, y): return .55*sst(3.5, 11, y)*(1+.35*np.sin(x*.45+1))+.10*np.sin(x*.8)*np.cos(y*.7)*sst(2.4, 5, np.hypot(x, y))+1.9*sst(11, 24, y)*(.8+.35*np.sin(x*.23+2))
_z = zemin('cayir', yer, dokulu('cym', '#3d9a55', '#79c95a', .95, .9, .4, .05), (-16, 16), (-7, 27), (150, 170))
BOY_D = 1.55; DIREK = Vector((.47, 1.15, 0)); KONUM = Vector((-.80, .25, 0)); INIS = Vector((.74, -.60, .31)); CICEK = Vector((.10, -1.35, 0)); TAS = Vector((.62, -1.0, .10))
CIM = cimen('cim', 10800, (-3.6, 3.8), (-3.5, 4.3), yer, '#3a9a4c', '#a4e05a', .17, .0085, lambda x, y: (((x-KONUM.x)/.85)**2+((y-KONUM.y)/1.0)**2 < 1) | (np.hypot(x-CICEK.x, y-CICEK.y) < .06) | (np.abs(x-.05) > 1.30+.32*(y+3.5)))
GOK = gok('gok', [(0, '#ffb27a'), (.07, '#ff8f8a'), (.18, '#c768b8'), (.38, '#6a4bc0'), (1, '#2b2a80')], '#ffb0b8', .32, .85); YL = yildizlar(140, 120, .30, '#fff3d0', 2.2, .28)
AY = sphere('ay', 5.2, glow('aym', '#fff0c8', 1.15), None, (34, 105, 50), 40); AY.visible_diffuse = False
_ag = [agac('agA', '#2f8f62', '#57b86a', '#6d4a3a', 1.5), agac('agBc', '#3a9a58', '#6cc46a', '#6d4a3a', 1.2)]
for a, (x, y) in zip(_ag, ((-3.6, 9.5), (4.2, 11.5))): a.location = (x, y, float(yer(x, y))-.05)
_mc = dokulu('citm', '#b98a63', '#d3a67a', .85, 7., .5, .02)
def direk(boy=1., mat=None):
    g = empty('direk'); o = donel('dr', [(.02, -.18), (.075, -.16), (.085, -.02), (.085, .02), (.08, boy-.04), (.055, boy), (.01, boy+.005)], mat or _mc, g, 20); return g
for x in (-3.1, -2.1, 1.5, 2.6): q = direk(1.15); q.location = (x, 2.6, float(yer(x, 2.6)))
for a, b in ((-3.6, -2.1), (1.5, 3.4)):
    for z in (.48, .86): blok('lata', ((a+b)/2, 2.52, z+.05), ((b-a)/2+.12, .03, .06), _mc, None, .02).rotation_euler = (0, .03*(-1)**int(z*10), 0)
DK = direk(BOY_D); CK = papatya(.36, .105, _myp, True); m_tas = dokulu('tasm', '#8d86a8', '#aaa3c4', .8, 6, .6, .03); TS = sphere('tas', .17, m_tas, None, seg=32, scale=(1.15, .95, .78), noise=lambda v: v*(1+.55*pn(v*3, 1.)*.10)[:, None])
_sr = np.random.default_rng(4)
for i, (x, y) in enumerate(((-1.75, -1.3), (1.75, .6), (-1.5, 1.9), (2.3, 1.6), (.9, 2.1), (-2.5, .4), (1.55, -1.6), (-.05, -3.3), (.74, -3.0))): q = papatya(_sr.uniform(.24, .34), .075, (None, _myp)[i % 2 if i < 7 else 0]); q.location = (x, y, float(yer(x, y))); q.rotation_euler = (0, 0, _sr.uniform(-.6, .6))
ABK = rng.uniform((-3, -.5, .3), (3, 6, 2.6), (26, 3)); _ab_ = serp('abocek', ABK, .02, glow('abm', '#ffe66a', 2.6)); _ab_.visible_shadow = False
def abocek(f): q = np.arange(26); yerlestir(_ab_, ABK+np.c_[.25*np.sin(f*.021+q), .2*np.cos(f*.017+q*2), .15*np.sin(f*.03+q*1.7)], .021*np.clip(.55+.6*np.sin(f*.09+q*2.3), 0, 1))
TZ = Toz(12, '#b4d98e', .095)
_td = pbr('ter', '#8fe0ff', .08, Coat_Weight=1., Emission_Color='#8fe0ff', Emission_Strength=.25); TER = [sphere('ter', .026, _td, D.govde, seg=14, scale=(.8, .8, 1.25)) for _ in range(6)]
def ter(f, guc=0.):
    show(TER, guc > .02)
    for i, o in enumerate(TER): k = (-1)**i; t = ((f*.055+i*.171) % 1.); o.location = (k*(.29+.10*t), -.14, .66+.04*(i % 3)+.12*t-.32*t*t); q = guc*min(1, t*6)*min(1, (1-t)*4); o.scale = (.8*q, .8*q, 1.25*q)
def ot_tutam(name='ot', n=13):
    g = empty(name); r = np.random.default_rng(3); [tube('otb', bez([(0, 0, -.08), (0, 0, .06), (x*.5, y*.5, .16), (x, y, .20+.1*r.uniform())], 7), np.linspace(.016, .004, 7), pbr('otm%d' % (i % 2), ('#57b53c', '#8fdc4a')[i % 2], .6), g) for i, (x, y) in enumerate(r.normal(0, .075, (n, 2)))]; c = papatya_bas(g, .05); c.location = (.04, -.04, .24); return g
OT = ot_tutam()
def isik1(c=(0, 0, 1)): _R.visible_glossy = False; isik(c, gunes=1.5, gr='#ffc490', gyon=(-.85, -.55, .62), key=140, kr='#ffd9b8', fill=85, fr='#a8a0ff', rim=330, rr='#ff9ec8', amb=.62, ar='#a9a4f0')

UST = Vector((-.42, -.35, 3.12))      # dairenin asili durdugu yer
def tutam(p, yon=(0, 0, 1), sc=1., tw=0.): show(tree(OT)[1:], sc > .02); OT.location = p; OT.scale = (sc,)*3; OT.rotation_mode = 'QUATERNION'; OT.rotation_quaternion = Vector(yon).to_track_quat('Z', 'Y') @ Matrix.Rotation(tw, 3, 'Z').to_quaternion()
def cicek(p, rot=0., sc=1.): show(tree(CK)[1:], sc > .02); CK.location = p; CK.rotation_euler = (0, rot, 0); CK.scale = (max(sc, .01),)*3
_gz = []
def gizle(*kok):      # bu karede gorunmeyen agaclari kapatir (pose basinda geri acilir)
    for k in kok:
        for q in tree(k):
            if q.type != 'EMPTY' and not q.hide_render: q.hide_render = True; _gz.append(q)
def goster_():
    for q in _gz: q.hide_render = False
    _gz.clear()
def direk_kus(p, egy=0., **m): DK.location = p; DK.rotation_euler = (0, egy, 0); q = Matrix.Rotation(egy, 3, 'Y') @ Vector((0, 0, BOY_D+m.pop('zip', 0))); KU.root.scale = (1.15,)*3; kus(Vector(p)+q, sc=1.15, **m)

def pose(f):
    goster_()
    sh = 1+sum(f > c for c in KESME); g = f-(0,)[0]-((0,)+KESME)[sh-1]; isik1(); abocek(f); show(YL, True); TZ(f, -99); ter(f, 0); tutam((0, 0, -9), sc=0.); cicek(CICEK, sc=1. if sh < 3 else 0.); TS.location = TAS; TS.rotation_euler = (0, 0, 0)
    ne = .012*sn(f*.15); ik = dict(lid=max(.40, kirp(f, 40, 150, 188, 300, 405, 470, 600, 655, n=3.5)), kasy=.1, mutlu=False); G = gevis(f); D.pose(UST, f=f, mercek=0); direk_kus(DIREK, yaw=-.2); Isin_.pose(f, (-.45, -.2, 0), 0.)
    if sh in (2, 4, 6): I.pose(KONUM, uc=1., **G); gizle(I.root)      # bu planlarda kadraj disi
    if sh == 1:      # genis: isin iner, inek kalkmaz
        P = UST+Vector((.05*sn(f*.13), 0, .06*sn(f*.17))); D.pose(P, egy=.04*sn(f*.13), kol=.12, f=f); b = yum(f, -3, 13); Isin_.pose(f, (-.45, -.2, 0), 1., b)
        uz_ = yum(f, 46, 54); uzayli('tek', .12, mo=k_(f, (1, .7), (44, .8), (52, .12)), mc=1-1.2*uz_, dis=.8, kas=-.6*(1-uz_), kasy=.8*uz_, gz=-1, L=(-.30, -.24, .30+.04*sn(f*.5)), lid=kirp(f, 50), at=.3*uz_, ab=.3*sn(f*.3))
        uc = k_(f, (12, 0), (26, 1.)); I.pose(KONUM, ez=ne+yay(f, 13, -.035), uc=uc*(.94+.06*sn(f*.5)), sapt=f*.45, gx=-.05, **ik, **G)
        direk_kus(DIREK, yaw=-.45, gx=-.8, gz=.8*yum(f, 8, 16)*(1-yum(f, 34, 42)), kasy=.8, lid=kirp(f, 30, 33)); camera((.04-.1*f/66, -8.9+.5*f/66, 1.45), (-.20, 0, 1.97), 32.5, fst=5)
    elif sh == 2:    # uzayli yakin: sinsi sevinc -> hm? -> kola yapisir
        P = UST+Vector((0, 0, .025*sn(f*.2))); kol = k_(g, (38, .0), (47, .55)); D.pose(P, kol=kol, f=f); s_ = yum(g, 20, 25); o = yum(g, 31, 36); e = .035*sn(g*1.1)*(1-s_)
        t = D.topuz(kol)-UT; Rr = Vector((.075+e, -.40, .37-e)).lerp(Vector((.27, -.27, .22)), s_).lerp(t, yum(g, 31, 37)); Ll = Vector((-.075+e, -.40, .37+e)).lerp(Vector((-.28, -.24, .24)), s_)
        uzayli(None, kol, L=Ll, R=Rr, mo=.75*(1-s_)+.55*o, mc=1-1.1*s_+1.0*o, dis=.9, kas=-.9*(1-s_)-1.1*o, kasy=1.1*s_*(1-o), gz=-.15-.85*s_*(1-o), gx=-.1, lid=max(kirp(g, 27, 30.5), .18*o), ab=.25*sn(g*.6)*(1-s_), at=.4*s_*(1-o), yan=-.10*yum(g, 38, 46), ez=.04*sn(g*1.1)*(1-s_)+yay(g, 47, .05), gor=.76-.12*s_*(1-o))
        Isin_.pose(f, (-.45, -.2, 0)); camera(UST+Vector((.40, -4.65, .75)), UST+Vector((0, 0, .46)), 21.5-.02*g, fst=3.5)
    elif sh == 3:    # cicek, tas, kazik+kus kalkar; inek cicegi yer
        D.pose(UST, kol=.55, f=f); uzayli('kol', .55); Isin_.pose(f, (-.15, 0, 0), .45, r=1.6)
        ca = k_(g, (32, 0), (37, 1.15), (40, 1.1), (43, 0)); G = gevis(f, 1-yum(g, 24, 32)+yum(g, 46, 52)); G['ca'] = max(G['ca'], ca) if g < 43 else G['ca']; bk = yum(g, 12, 24)*(1-yum(g, 46, 54))
        hp = kv(g, (30, (0, 0, 0)), (37, (.05, -.05, .02)), (41, (.05, -.13, .02)), (52, (0, 0, 0))); ik['lid'] = max(.38, kirp(g, 47, 72, n=3.5)); I.pose(KONUM, ez=ne+yay(g, 42, .02), uc=.94+.06*sn(f*.5), sapt=f*.45, hp=hp, hyaw=-.33+.10*bk, gx=.55*bk+.5*yum(g, 60, 66)*(1-yum(g, 76, 82)), gz=k_(g, (12, 0), (20, -.7), (34, -.5), (46, 0)), sap=g >= 42, **ik, **G)
        A = I.agiz((.05, -.55, .20)); q = A-Vector((0, .02, .37)); w = CICEK+Vector((.012*sn(g*2.2)*ur(g, 3, 10), 0, .05*yum(g, 8, 12))); c = Vector(w).lerp(q+Vector((.10, -.12, -.1)), yum(g, 11, 32)).lerp(q, yum(g, 32, 40)); sc_ = 1. if g < 41 else max(0, 1-(g-40)*.5); c = c+Vector((0, 0, .37*(1-sc_))); cicek(c, .35*sn(g*.25)*yum(g, 12, 18)*(1-yum(g, 30, 38)), 1. if g < 41 else max(0, 1-(g-40)*.5) if g < 42 else 0)
        TS.location = kv(g, (20, TAS), (28, TAS+Vector((0, 0, .06))), (84, (.70, -.80, 1.75)))+Vector((.01*sn(g*2)*ur(g, 14, 20)*(g < 28), 0, 0)); TS.rotation_euler = (g*.03*yum(g, 22, 40), .5*sn(g*.06)*yum(g, 22, 40), 0)
        z = k_(g, (46, 0), (51, .10), (84, .62)); s_ = ur(g, 38, 46)*(g < 50); direk_kus(DIREK+Vector((.014*sn(g*2.4)*s_, 0, z)), .07*sn((g-46)*.16)*yum(g, 46, 56), yaw=-.25, gx=k_(g, (10, -.5), (20, -.5), (46, 0)), gz=k_(g, (44, -.2), (52, -1), (64, -1), (72, .3)), pup=.5, kasy=1.2*yum(g, 46, 50), kas=yum(g, 46, 52), kanat=(.5+.5*sn(g*1.5))*yum(g, 47, 50)*(1-yum(g, 62, 68)), lid=kirp(g, 26, 70, 74), ez=.10*yum(g, 47, 50)*(1-yum(g, 62, 70)))
        camera((.10, -7.6, 1.2), (.03, 0, k_(g, (40, 1.0), (84, 1.12))), k_(g, (1, 24.5), (84, 26.)), fst=5)
        gizle(D.root)
    elif sh == 4:    # kus kazigiyla pencereye gelir; uzayli kolu sonuna kadar ceker
        kol = k_(g, (36, .55), (40, .42), (54, 1.)); zo = yum(g, 40, 52); q = zo*(.5+.5*yum(g, 50, 72)); P = UST+Vector((.020*sn(g*2.3)*q, 0, .016*sn(g*2.9)*q+.02*sn(g*.2))); D.pose(P, egy=.035*sn(g*1.9)*q-.05*zo, kol=kol, f=f, ez=.012*sn(g*2.6)*q)
        b = yum(g, 12, 17)*(1-yum(g, 31, 36)); a = yum(g, 32, 37)
        uzayli('kol' if g > 34 else 'tek', kol, L=None if g > 34 else (-.29, -.22, .22), mo=k_(g, (1, .25), (14, .25), (18, .45), (32, .4), (40, .55), (56, .85)), mw=1+.35*zo, mc=k_(g, (1, -.6), (18, 0), (32, 0), (40, -.7)), dis=k_(g, (34, 0), (40, 1.)), gx=k_(g, (11, -.1), (16, 1), (32, 1), (36, -.2)), gz=k_(g, (1, -1), (10, -1), (16, .1)), kasy=1.2*(1-a), kas=.5*(1-a)-1.5*a, lid=max(kirp(g, 24, 28), .30*zo+.05*sn(g*2)*zo), alt=.5*zo, gor=.76-.22*b, pup=.5-.12*b, yan=-.13*zo+.02*sn(g*2.4)*q, ez=yay(g, 14, .05)+.05*zo, at=.25*(1-a), ab=-.22*zo+.12*sn(g*2.2)*q, cx=.25*sn(g*2.7)*q)
        ter(g, zo); z = k_(g, (4, -1.15), (22, .0)); direk_kus(UST+Vector((.54, .59, .50-BOY_D+z+.02*sn(g*.2))), .05*sn(g*.15), yaw=-.35, gx=-.9, gz=0, kasy=.4+.6*zo, lid=kirp(g, 26, 30, 60), yan=.12*yum(g, 44, 50))
        TS.location = (0, 0, -9); Isin_.pose(f, (-.45, -.2, 0), 1.15); camera(UST+Vector((.42, -4.65, .72)), UST+Vector((.18, 0, .45)), 26.6-.6*zo, fst=4.5)
    elif sh == 5:    # genis: isin ters ceker, daire asagi iner
        q = 1-.5*yum(g, 20, 50); P = kv(g, (12, UST), (22, UST+Vector((.05, 0, -.22))), (28, UST+Vector((.06, 0, -.18))), (58, (.42, -.50, 1.85)))+Vector((.022*sn(g*2.3)*q, 0, .02*sn(g*2.9)*q)); in_ = yum(g, 14, 22)
        D.pose(P, egy=.30*yum(g, 20, 56)+.03*sn(g*1.9)*q, kol=1., f=f); uzayli('kol', 1., mo=.9, mw=1.2, mc=-.8, dis=1-in_, kas=-1.4+2.6*in_, kasy=in_, lid=.3*(1-in_), gz=-.9*in_, gor=.76-.2*in_, yan=-.12, ab=.5*sn(g*2)); ter(g, 1.)
        Isin_.pose(f, (-.45, -.35-.45*yum(g, 20, 56), 0), .9, r=1.25-.35*yum(g, 20, 56), hiz=-.55); ik['lid'] = max(.42, kirp(g, 34, n=3.5)); I.pose(KONUM, ez=ne+.012*sn(g*2.1)*q, uc=.95+.05*sn(f*.9), sapt=f*.6, sap=True, **ik, **G)
        direk_kus(kv(g, (1, (.20, .55, 1.25)), (58, (.36, 1.15, .85)))+Vector((0, 0, .02*sn(g*1.7))), .10*sn(g*.15), yaw=-.35, gx=-.7, gz=k_(g, (12, .6), (50, -.4)), kasy=1, lid=kirp(g, 22)); TS.location = Vector((1.05, -.55, 3.05+.05*sn(g*.2))); TS.rotation_euler = (g*.03, .3, 0)
        camera((.05, -8.6, 1.45), (-.12+.16*yum(g, 20, 58), 0, k_(g, (14, 1.95), (58, 1.74))), 32.5-1.5*yum(g, 14, 58), fst=5)
    elif sh == 6:    # uzayli panikte, dugmelere basar, ufuk yukselir
        P = Vector((.72, -.55, 2.1-.012*g-.0005*g*g))+Vector((.012*sn(g*2.4), 0, .012*sn(g*3.1))); kol = .5+.5*sn(g*.9); D.pose(P, egy=.10+.05*sn(g*.6), kol=kol, f=f); t = D.topuz(kol)-UT
        uzayli(None, kol, R=t, L=(-.10+.09*sn(g*1.25), -.36, .30+.045*abs(sn(g*1.25))), mo=1.05+.15*sn(g*.9), mw=1.15, mc=-.5, dis=.4, kas=1.3, kasy=1.1, gx=.7*sn(g*.42), gz=-.55, gor=.50, pup=.24, ab=.35*sn(g*1.1), yan=.06*sn(g*.9), ez=.05); ter(g, 1.); TS.location = (0, 0, -9); direk_kus((0, 9, -9), yaw=0)
        Isin_.pose(f, (-.55, -.1, 0), .8*(1-ur(g, 18, 36)*.6)); camera(P+Vector((.05, -5.0, .40)), P+Vector((0, 0, .47)), 21.5, fst=4)
    elif sh == 7:    # POF: daire cime oturur; can, kazik, tas sirayla duser; inek yavasca bakar
        t = min(1, g/10); P = Vector((.70, -.58, 1.15)).lerp(INIS, t**1.8) if g < 10 else INIS+Vector((0, 0, .16*max(0, 1-((g-13.5)/3.5)**2))); eg = .12*(1-t)+(.05+.07*math.exp(-(g-10)*.10)*cs((g-10)*.75)+.05*math.exp(-max(0, g-37)*.16)*sn(max(0, g-37)*.9) if g >= 10 else 0); D.pose(P, egy=eg, f=f, kol=1-.8*yum(g, 10, 14), ez=yay(g, 10, -.16, .8, .15)+yay(g, 37, -.10, .9, .2), mercek=0)
        Isin_.pose(f, (-.5, -.15, 0), .45*(1-ur(g, 1, 9))); b = yum(g, 9, 13); d = yum(g, 36, 39); uzayli(None, 0, mo=k_(g, (1, 1.1), (9, 1.1), (14, .1), (37, .1), (39, .5), (47, .1)), mc=-.8, kas=1.3, kasy=.7*(1-b), lid=max(.55*b*(1-d*(1-yum(g, 44, 52))), kirp(g, 22, 26)), gz=k_(g, (10, -.6), (24, 0), (30, .9), (38, .9), (48, -.3)), gor=.6, pup=.4, at=k_(g, (9, 0), (15, 1.), (28, .7), (37, .9)), ab=.4*sn(g*.8)*(1-b), ez=yay(g, 11, -.22, .7, .15)+yay(g, 37, -.14), yan=.05*b*sn(g*.25), L=(-.30, -.27, k_(g, (1, .5), (9, .5), (13, .22))), R=(.30, -.27, k_(g, (1, .5), (9, .5), (13, .22))))
        TZ(f, 376, (INIS.x, INIS.y-.1, 0), 1.05, 20); uc = k_(g, (6, 1), (12, 0))+yay(g, 12, -.12, .9, .2); hy = -.33+.60*yum(g, 44, 58); ik['lid'] = max(.42, kirp(g, 14, 40, n=3.)); I.pose(KONUM, ez=ne+yay(g, 10, .03), uc=uc, sapt=f*.45, sap=True, hyaw=hy, gx=k_(g, (38, 0), (44, .8), (60, .5)), kuy=.6*sn(g*.2)*yum(g, 14, 24), **ik, **gevis(f, 1-.9*yum(g, 40, 48)))
        z = .85*(1-ur(g, 10, 19)**2) if g < 19 else 0; direk_kus(DIREK+Vector((0, 0, z)), yay(g, 19, .05, .9, .2), yaw=-.2, zip=.12*max(0, 1-((g-22)/3)**2), kanat=(.5+.5*sn(g*1.6))*(1-yum(g, 24, 30)), gx=k_(g, (22, -.3), (34, 1), (50, .8)), gz=k_(g, (10, -.5), (24, 0), (30, .8), (38, -.4)), lid=kirp(g, 28, 46), kasy=.8*(1-yum(g, 24, 32)), ez=yay(g, 19, -.18))
        U0 = Vector((INIS.x+.02, INIS.y, INIS.z+.2+.965+.12)); Y0 = Vector((1.36, -1.12, .10)); TS.location = Vector((U0.x, U0.y, U0.z+2.6*(1-ur(g, 24, 37)**2))) if g < 37 else ark(U0-Vector((0, 0, .02)), Y0, (g-37)/13, .58) if g < 50 else Y0; TS.rotation_euler = (0, .28*max(0, min(g, 50)-39), 0)
        k = sars(g, 10, .05, 4); camera(Vector((.24, -7.6, 1.15))+k, Vector((.22, 0, 1.18))+k, 32., fst=5)
    elif sh == 8:    # inek ot koparir, uzatir
        ku = back(ur(g, 4, 14), 1.4) if g > 4 else 0; D.pose(INIS, egy=.05, f=f, kubbe=.78*ku, ez=yay(g, 5, .04), kol=.2, mercek=0); al = yum(g, 64, 71)
        hp = kv(g, (12, (0, 0, 0)), (26, (-.10, -.12, -.46)), (33, (-.10, -.12, -.46)), (48, (.14, -.02, .02)), (80, (.16, -.05, -.03))); he = k_(g, (12, 0), (26, .62), (33, .62), (46, 0), (54, .08)); hy = k_(g, (1, .27), (12, .27), (26, -.12), (33, -.12), (50, .40)); ca = k_(g, (22, 0), (26, .8), (30, 0)); ik['lid'] = max(.42, kirp(g, 8, 40, 60, n=3.)); G = gevis(f, .15+.85*(1-yum(g, 10, 16))); G['ca'] = max(ca, .10); I.pose(KONUM, ez=ne, uc=.08*sn(g*.3)*(g < 50), sapt=f*.45, hp=hp, heg=he, hyan=.10*sn((g-30)*.8)*(28 < g < 36), hyaw=hy, gx=k_(g, (12, .7), (22, 0), (36, .2), (48, .5)), gz=k_(g, (14, 0), (22, -.6), (34, -.5), (42, 0)), kuy=.5*sn(g*.2), sap=1-yum(g, 3, 12) if g < 20 else .72*(g >= 28), beyaz=g > 20, **ik, **G)
        A = I.agiz((.02, -.50, .215)); yn = (I.M.to_3x3() @ Vector((.25, -.75, .55))); w = yum(g, 42, 52)
        s_ = yum(g, 40, 50); uzayli(None, .2, mo=k_(g, (1, .05), (46, .05), (52, .35), (64, .2)), mc=k_(g, (1, -1), (44, -1), (54, .1)), kas=1.2*(1-.6*s_), kasy=.9*s_, gx=k_(g, (12, -.2), (30, -.4), (40, -.9)), gz=k_(g, (1, -.7), (30, -.6), (42, .1)), lid=max(.35*(1-s_), kirp(g, 10, 44, 58)), at=1-.8*s_, ab=0, yan=-.10*s_, ez=ne+yay(g, 48, .05), by=.05*(1-s_), L=Vector((-.28, -.27, .22)).lerp(Vector((-.38, -.30, .27)), yum(g, 52, 63)).lerp(Vector((-.18, -.36, .22)), yum(g, 68, 80)), R=Vector((.28, -.27, .22)).lerp(Vector((-.07, -.36, .22)), yum(g, 66, 78)))
        hL = D.M @ U.dunya((U.el[-1].location+Vector((0, -.05, .0)))); 
        if g >= 28: tutam(A.lerp(hL, al), Vector(yn).lerp(Vector((.1, -.35, 1)), al), .9*yum(g, 27, 30))
        direk_kus(DIREK, yaw=-.15, gx=k_(g, (10, .6), (24, -.6), (44, -.3), (54, .7)), gz=-.4, lid=kirp(g, 20, 62)); TS.location = (1.36, -1.12, .10); TS.rotation_euler = (0, .28*11, 0)
        camera((.28, -7.4, 1.15), (k_(g, (8, .17), (24, .10), (38, .10), (56, .20)), 0, 1.13), 31.5-.8*yum(g, 40, 80), fst=5)
    elif sh == 9:    # suphe -> bir isirik -> gozleri parlar
        D.pose(INIS, egy=.05, f=f, kubbe=.78, kol=.2, mercek=0); is_ = yum(g, 18, 23)*(1-yum(g, 27, 31)); c = yum(g, 29, 32); m_ = yum(g, 42, 47); G = gevis(f, c); el = Vector((-.16, -.38, .20)).lerp(Vector((-.03, -.35, .27)), is_).lerp(Vector((-.16, -.33, .24)), yum(g, 31, 38))
        uzayli(None, .2, yaw=-.24, L=el+Vector((-.055, 0, 0)), R=el.lerp(Vector((.24, -.28, .30)), yum(g, 31, 40))+Vector((.055, 0, 0)), mo=k_(g, (12, 0), (20, .85), (23, .85), (26, 0))+c*(.10+.10*cs(f*CIG))*(1-.4*m_), mc=k_(g, (1, -.35), (40, -.1), (47, .9)), mw=k_(g, (26, 1), (30, .8), (47, 1.)), cx=G['cx'], gx=k_(g, (1, -.1), (6, -.1), (9, -1), (14, -1), (17, -.05), (30, 0), (36, .3), (41, 0)), gz=k_(g, (1, -.8), (7, -.8), (9, .2), (14, .2), (18, -.7), (27, -.7), (34, .5), (42, .1)), kas=k_(g, (1, .2), (17, .5), (34, .2), (45, .3)), kasy=k_(g, (1, .2), (30, .3), (43, 1.2)), lid=max(k_(g, (1, .28), (16, .28), (21, .55), (27, .3), (42, 0)), kirp(g, 12, 36, 40, 58)), pup=k_(g, (40, .5), (46, .66)), gor=k_(g, (40, .72), (46, .86)), at=k_(g, (1, .5), (30, .5), (42, .1), (45, 0)), ab=.35*sn(g*.9)*math.exp(-max(0, g-44)*.08)*(g > 43), ez=ne+yay(g, 26, -.05)+yay(g, 44, .09), yan=.03*G['cx'])
        tutam(D.M @ U.dunya(U.el[-1].location+Vector((.055*(1-yum(g, 31, 38)), -.05, .0))), (.05, -.10-.25*is_, 1), .9-.22*yum(g, 24, 27)); I.pose(KONUM, ez=ne, hyaw=.35, **ik, **gevis(f)); direk_kus(DIREK, yaw=.1, gx=.7, gz=-.6); TS.location = (1.36, -1.12, .10); TS.rotation_euler = (0, .28*11, 0)
        camera((-.95, -5.45, 1.15), (INIS.x+.02, INIS.y, .90), 19.5-.8*m_, fst=4)
        gizle(I.root)
    else:            # yan yana ayni ritimle gevis; el kola gider... inek bakar... el doner
        G = gevis(f, 1.25); u = yum(g, 40, 50)*(1-yum(g, 66, 71)); w = yum(g, 54, 59)*(1-yum(g, 74, 80)); kol = .2+.12*u; D.pose(INIS, egy=.05, f=f, kubbe=.78, kol=kol, mercek=0); t = D.topuz(kol)-UT; ut = yum(g, 68, 73); dur = 1-.0*u
        uzayli(None, kol, L=(-.24, -.31, .24+.01*G['cx']), R=Vector((.27, -.28, .22)).lerp(t, u), cx=G['cx'], mo=(.12+.09*cs(f*CIG))*(1-ut)+.45*ut, mw=.85+.25*ut, mc=.6+.4*ut, dis=ut, gx=k_(g, (36, -.05), (41, .8), (52, .8), (57, -.9), (66, -.9), (74, -.5), (84, 0)), gz=k_(g, (36, .1), (41, -.4), (56, .1)), kas=k_(g, (36, .1), (42, -.8), (54, -.8), (60, 1.), (80, .3)), kasy=k_(g, (36, .4), (56, .2), (61, 1.1), (84, .5)), lid=max(k_(g, (1, .22), (54, .22), (58, 0), (84, .15)), kirp(g, 18, 62)), gor=.80, pup=.58, at=.12+.2*w, ab=.25*G['cx'], ez=ne+.018*cs(f*CIG)+yay(g, 58, .05), yan=.05*G['cx']+.09*u)
        tutam(D.M @ U.dunya(U.el[-1].location+Vector((0, -.05, 0))), (-.12, -.15, 1), .66); ik['lid'] = max(.42, kirp(g, 26, 63, n=3.)); I.pose(KONUM, ez=ne+.008*cs(f*CIG), hyaw=.10+.24*w, sap=.72, beyaz=True, sapt=f*.3, gx=k_(g, (1, .1), (50, .1), (56, .95), (74, .9), (82, .1)), kuy=.7*sn(f*.15), hyan=.035*G['cx'], **ik, **G)
        direk_kus(DIREK, yaw=.05, yan=.07*G['cx'], ez=.05*cs(f*CIG), gx=k_(g, (44, 0), (50, .8), (76, .8), (84, 0)), gz=-.35, lid=max(.3, kirp(g, 30, 66))); TS.location = (1.36, -1.12, .10); TS.rotation_euler = (0, .28*11, 0)
        camera((.28, -7.4, 1.15), (.20, 0, 1.13), 31.6-.8*yum(g, 1, 88), fst=5)
I = Inek(); Isin_ = Isin()
if __name__ == '__main__': calistir(pose)
