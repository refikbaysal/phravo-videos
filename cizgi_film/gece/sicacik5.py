"""SICACIK 5 - AY: serinin 5. bolumu (27 sn). Kullanim: python3 gece/sicacik5.py CIKTI KARELER [genislik] [ornek]
 1   1-54   ekip karanlik Ay'a agir cekimde duser; sapka en son gelir (saskin)
 2  55-108  Ay bakicisi robot gogsundeki ampule vurur: ampul VE yer birlikte zayifca yanar, soner (uzgun)
 3 109-140  "bunu biz yaptik": suclu yuzler; ayi arkada balon gibi suzulur; kardan adam karar verir
 4 141-192  deneme 1: ayi eski televizyon gibi tepesine vurur; robot top gibi agir agir sekiyor
 5 193-240  deneme 2: yavrular anteni ceker; yuz kanal degistirir, anten firlatir
 6 241-300  robot oturur, ekrani kisilir, usur; kardan adam gorur, burnundaki kusla bakisir
 7 301-376  atki + kucaklasma (robot, kardan adam, yavrular, ayi): ampul isinir
 8 377-424  isik yuzeye yayilir, Ay yeniden lamba
 9 425-500  ufuktan mavi bir "gezegen" dogar: dev! ; kardan adamin aklina fikir gelir
10 501-544  kus devin burnunu tuyle gidiklar: ha... haa...
11 545-592  HAPSU: bu kez eve ucuyorlar
12 593-648  robot el sallar; isik titrer; ayi gibi kendi kafasina vurur: yandi"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sicacik4
globals().update({k: v for k, v in vars(sicacik4).items() if not k.startswith('__')})
import sahne, corap
KARE = 648
KESME = (54, 108, 140, 192, 240, 300, 376, 424, 500, 544, 592)
POZ = [(1, 1.), (140, 1.), (141, 1.12), (192, 1.12), (193, 1.), (380, 1.), (390, .93), (397, .90), (410, .92), (424, 1.)]
KAPAK = 364
NYAV = 5
# ================================================================ kullanilmayan her sey silinir
kal = set()
for q in (sm_, sht, kus, ayi, tav, bas_, *[y[0] for y in YV[:NYAV]]): kal |= set(tree(q))
kal |= set(kbk) | set(hrt) | {o for o in col.objects if o.type in ('CAMERA', 'LIGHT')}
for g_ in GOZ: kal -= set(g_)
isikl = {o for o in corap.LGT if o.type == 'LIGHT'}; ust = {o.parent for o in kal if o.parent}
kal = {o for o in kal if o.type != 'LIGHT' or o in isikl} | {corap.LR}
for o in list(bpy.data.objects):
    if o not in kal and o not in ust: bpy.data.objects.remove(o)
for d_ in (bpy.data.meshes, bpy.data.curves, bpy.data.hair_curves, bpy.data.lights):
    for q in list(d_):
        if q.users == 0: d_.remove(q)
rng = np.random.default_rng(105); sahne.rng = rng

# ================================================================ AY
RM = 16.; OR_ = np.array([0, 0, -RM])
CR_ = [(np.array([x, y, math.sqrt(RM**2-x*x-y*y)])/RM, r/RM) for x, y, r in ((-3.6, 4.2, 1.7), (4.0, 3.4, 1.35), (-3.9, -2.2, .95), (3.3, -2.9, .75), (.6, 7.4, 1.9), (-7.2, .8, 1.5), (7.3, -.6, 1.6), (-1.9, -5.6, 1.1), (6.2, 7.6, 1.5), (-6.9, 8.3, 1.5))]
for _ in range(420):
    d = rng.normal(0, 1, 3); d /= np.linalg.norm(d); r = float(rng.choice([.05, .08, .12, .19, .27], p=[.3, .3, .2, .13, .07]))
    if d[2] < .72 and len(CR_) < 78 and all(np.arccos(np.clip(d@c, -1, 1)) > (r+q)*.95 for c, q in CR_): CR_.append((d, r))
def ydis(d):
    h = .10*pn(d*2.2, 1.)+.030*pn(d*11, 3.)+.012*pn(d*31, 5.)
    for c, r in CR_:
        a = np.arccos(np.clip(d@c, -1, 1))/r; h = h+np.where(a < 1.6, (.32*(np.minimum(a, 1)**2.6-1)+.15*np.exp(-((a-1.04)/.17)**2))*r*RM*.55, 0)
    return h
def zs(x, y): d = np.array([x, y, math.sqrt(max(.1, RM**2-x*x-y*y))]); r = RM+float(ydis((d/RM)[None])[0]); return math.sqrt(max(.1, r*r-x*x-y*y))-RM
def yp(x, y, z=0.): return Vector((x, y, zs(x, y)-.02+z))
th = np.r_[np.linspace(.0002, .52, 150), np.linspace(.52, pi-.01, 130)[1:]]; NS = 300; ph_ = np.linspace(0, TAU, NS, False); T_, P_ = np.meshgrid(th, ph_, indexing='ij'); D_ = np.stack([np.sin(T_)*np.cos(P_), np.sin(T_)*np.sin(P_), np.cos(T_)], -1).reshape(-1, 3)
m_ay, n, o = newmat('ayz'); g = n('ShaderNodeNewGeometry'); tc = n('ShaderNodeTexCoord'); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.32, Detail=4.); n2 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=9., Detail=3.); at = n('ShaderNodeAttribute', dict(attribute_name='cr', attribute_type='GEOMETRY')).outputs[2]
f_ = n.math('SUBTRACT', nz.outputs[0], n.math('MULTIPLY', at, .20)); ayW = n('ShaderNodeValue'); ayE_ = n('ShaderNodeValue'); dist = n('ShaderNodeVectorMath', dict(operation='DISTANCE'), i0=tc.outputs[3], i1=(0, -.6, RM)).outputs[1]
msk = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=dist, i1=ayW.outputs[0], i2=n.math('SUBTRACT', ayW.outputs[0], n.math('ADD', .6, n.math('MULTIPLY', ayW.outputs[0], .35)))).outputs[0]; gu = n.math('MULTIPLY', msk, ayE_.outputs[0]); gk = n.math('MINIMUM', gu, 1.)
c0 = n.ramp(f_, [(.22, '#5d569c'), (.45, '#8682c4'), (.65, '#aeb0e4')]); c1 = n.ramp(f_, [(.22, '#d9a55c'), (.45, '#efcf92'), (.65, '#fff0cc')]); ce = n.ramp(f_, [(.22, '#f09a3a'), (.45, '#ffc766'), (.65, '#ffe6a0')])
mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, gk); n.set(mx, 6, c0); n.set(mx, 7, c1); b = n('ShaderNodeBsdfPrincipled', Roughness=.9, i0=mx.outputs[2]); n.set(b, 'Emission Color', ce); n.set(b, 'Emission Strength', n.math('MULTIPLY', gu, .62)); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.35, Distance=.05, Height=n2.outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0])
AY = mesh('ay5', D_*(RM+ydis(D_))[:, None], [(i*NS+j, (i+1)*NS+j, (i+1)*NS+(j+1) % NS, i*NS+(j+1) % NS) for i in range(len(th)-1) for j in range(NS)], m_ay); AY.location = OR_; AY.visible_diffuse = True
AY.data.attributes.new('cr', 'FLOAT', 'POINT').data.foreach_set('value', np.max([1-sst(.75, 1.05, np.arccos(np.clip(D_@c, -1, 1))/r) for c, r in CR_], 0).astype(np.float32))
# uzay: mor-lacivert, yildizli
m_uz, n, o = newmat('uzay'); g = n('ShaderNodeNewGeometry'); nv = n('ShaderNodeVectorMath', dict(operation='NORMALIZE'), i0=g.outputs[0]).outputs[0]; nz = n('ShaderNodeTexNoise', Vector=nv, Scale=1.7, Detail=4., Distortion=.6); nb = n.ramp(nz.outputs[0], [(.30, '#0b0f3c'), (.47, '#1c1f6e'), (.60, '#46309a'), (.74, '#8a3fa6')])
e1 = n('ShaderNodeEmission', Color=nb, Strength=.62); ad = e1.outputs[0]
for sc_, r_, g_ in ((30., .070, 2.6), (62., .085, 1.1)): vo = n('ShaderNodeTexVoronoi', Vector=nv, Scale=sc_); st = n('ShaderNodeMapRange', i0=vo.outputs[0], i1=r_, i2=r_*.35); sb = n('ShaderNodeSeparateXYZ', i0=vo.outputs[1]); ad = n('ShaderNodeAddShader', i0=ad, i1=n('ShaderNodeEmission', Color=lin('#fff2d8'), Strength=n.math('MULTIPLY', n.math('MULTIPLY', st.outputs[0], n.math('POWER', sb.outputs[0], 1.6)), g_)).outputs[0]).outputs[0]
n.set(o, 0, ad); UZ = sphere('uz', 230, m_uz, None, (0, 0, 0), 64); UZ.visible_diffuse = False; UZ.visible_shadow = False
# dunya: karli mavi top
m_dn, n, o = newmat('dny'); tc = n('ShaderNodeTexCoord'); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.050, Detail=6., Distortion=.7); lw = n('ShaderNodeLayerWeight', Blend=.35); cb = n.ramp(nz.outputs[0], [(.36, '#1f6fd0'), (.46, '#3f9fe8'), (.52, '#f2f8ff'), (.75, '#ffffff')]); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, n.math('POWER', lw.outputs[1], 2.2)); n.set(mx, 6, cb); n.set(mx, 7, lin('#5fc8ff')); n.set(o, 0, n('ShaderNodeEmission', Color=mx.outputs[2], Strength=.62).outputs[0]); DNY = sphere('dny', 60, m_dn, None, seg=96); DNY.visible_diffuse = False
# tuy
t = np.linspace(0, 1, 15); w = .085*np.sin(pi*t**.7)**.8; V = []
for q in (-1, -.5, 0, .5, 1): V += [(q*b_+.10*a*a, .03*abs(q), .62*a+.05*abs(q)*(1-a)) for a, b_ in zip(t, w)]
TUY = mesh('tuy', V, [(i*15+j, i*15+j+1, (i+1)*15+j+1, (i+1)*15+j) for i in range(4) for j in range(14)], pbr('tuym', '#fff4dc', .8, Sheen_Weight=.5)); q = tube('tuyk', [(.10*a*a, -.008, -.12+.72*a) for a in t], np.linspace(.012, .004, 15), pbr('tuyk', '#ffb25a', .6), TUY); TUY.data.materials[0].use_backface_culling = False

# ================================================================ ROBOT (Son Isik)
RS = open(os.path.join(os.path.dirname(sicacik4.__file__), 'sonisik.py')).read(); R_ = dict(vars(sahne)); R_.update(sn=sn, cs=cs, ex=ex, show=show, tree=tree, a=np.linspace(0, TAU, 40, False), brass=pbr('brass', '#e0a94a', .25, Metallic=1.), bl_=None)
exec(RS[RS.index("# ---------------------------------------------------------------- ampuller"):RS.index("bstar = empty('bstar')")], R_)
def Mbot(p): return Matrix.Translation(Vector(p['at'])) @ Matrix.Rotation(p['yaw'], 4, 'Z') @ Matrix.Rotation(p.get('pit', 0), 4, 'X') @ Matrix.Rotation(p.get('rol', 0), 4, 'Y') @ Matrix.Scale(p.get('sc', RSC), 4)
R_['Mbot'] = Mbot; exec(RS[RS.index("def Mrb(p)"):RS.index("def moonlight(")], R_); RSC = 1.25
bot, rb, hd5, heart, put, chest, BOT5 = (R_[k] for k in ('bot', 'rb', 'hd', 'heart', 'put', 'chest', 'BOT')); bpy.data.objects.remove(R_['hL_'])
for q in [q for q in tree(R_['burn'])]+[q for q in BOT5 if q.name.startswith(('rscarf', 'rdome'))]: 
    if q in BOT5: BOT5.remove(q)
    bpy.data.objects.remove(q)
KSC = [q for q in BOT5 if q.name.startswith('scT')]
m_amp = pbr('amp', '#8d8a99', .12, Coat_Weight=1., Emission_Color='#ffb84a', Emission_Strength=0.); HG = [q for q in tree(heart) if q.type != 'EMPTY']
for q in HG:
    if q.name.startswith('heartg'): q.data.materials[0] = m_amp
ampB = [q for q in m_amp.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'][0]
ra_ = band('ratk', np.c_[.150*np.cos(RNG_), .140*np.sin(RNG_), .385+.012*np.sin(3*RNG_)], .062, rb); rs_ = np.linspace(0, 1, 20); rat = band('ratk2', np.c_[.10+.05*rs_, -.17-.06*np.sin(2.4*rs_), .37-.27*rs_], .055, rb, False, .35); ATK = [ra_, rat]
for o_ in ATK:
    if not len(o_.data.materials): [o_.data.materials.append(m) for m in scb.data.materials]
yas = sphere('yas', 1, R_['m_led'], hd5, seg=16, scale=(.012, .006, .02))
LEDC = '#6ff0ff'
def rob(f, at, isi=0., atk=0., kalp=True, yasf=None, **k):
    """isi: ampul sicakligi 0..1; atk: orgu atki 0..1"""
    p = {**dict(sc=RSC), **k}; W, H = R_['robot'](f, at=tuple(at), **p); bot.scale = (p['sc'],)*3; show(KSC, False); show(ATK, atk > .01)
    for q in ATK: q.scale = (max(.05, atk),)*3; q.location = (0, 0, .385*(1-max(.05, atk)))
    show(HG, True); c, q_ = chest(W); put(heart, c, q_, p['sc']); ampB.inputs['Emission Strength'].default_value = 3.6*isi; ampB.inputs['Base Color'].default_value = (*(rgb('#8d8a99')*(1-min(1, isi))+rgb('#ffcf80')*min(1, isi)), 1)
    yas.hide_render = yasf is None
    if yasf is not None: yas.location = (.098, -.200, .20-.13*yasf); yas.scale = (.014, .006, .024*min(1, yasf*4+.05))
    return W, H
SLP = dict(h=.095, lean=.12, roll=-.05, hp=.38, hr=.10, toe=1.15, L=(-.28, -.16, -.02), R=(.27, -.18, -.02), fL=(-.14, -.30, .05), fR=(.14, -.30, .05), upr=0)
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
scn.cycles_curves.subdivisions = 1      # hiz
for o in col.objects:
    if o.type == 'CURVES': o.visible_glossy = False
HEP = [o for o in col.objects if o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]; print('NESNE', len(HEP))

# ================================================================ ANIMASYON
def ur(f, a, b): return min(1., max(0., (f-a)/(b-a)))
def agir(f, f0, n, h): u = (f-f0)/n; return h*4*u*(1-u) if 0 < u < 1 else 0.        # dusuk yercekiminde sicrama
def nabiz(f, p, w): return min(1., max(0., (f-p+1)/6))*ex(-max(0, f-p-5)/w)      # yumusak baslayan isik nabzi
def dus(f, f0, h, p=1.6): return h*max(0., 1-f/f0)**p if f < f0 else 0.                # suzulerek inis
def isik5(lit=0., lr=(0, 0, 0), amp=0., ap=(0, -1, 1), e=1., kf=1., rim=1.):
    """lit 0: soguk karanlik (yuzler okunur), 1: sicak ay isigi; amp: gogus ampulunun isigi"""
    m = lambda a, b: a*(1-lit)+b*lit; mc = lambda a, b: tuple(np.array(a)*(1-lit)+np.array(b)*lit)
    env(m(.95, 1.45)*e, mc((.58, .68, 1), (1, .82, .62)), (-4.5, -6.5, 5.5), .06, '#5a52b8', m(.42, .50), m(200, 240)*kf, mc((.72, .74, 1), (1, .84, .62)), m(420, 330)*rim, mc((.50, .62, 1), (.75, .62, 1)), lr, p=amp, pc=(1, .62, .26), pp=ap)
    for l_, v in ((corap.plo, amp), (corap.pl2o, 0)): l_.hide_render = v <= 0
def ayisi(E, W=60.): ayE_.outputs[0].default_value = E; ayW.outputs[0].default_value = W
def pose(f):
    sh = 1+sum(f > c for c in KESME); k_ = lambda *k: float(K(f, *k)); bl = lambda *c, w=2.4: max(0, *(1-abs(f-q)/w for q in c), 0); fl = lambda p, w=3.: ex(-(f-p)/w) if f >= p else 0.
    show(HEP, False); show([AY, UZ], True); R_['ant'].scale = (1,)*3; pl.shadow_soft_size = .16; sgk.outputs[0].default_value = 0.; kasla(1.); sm_.scale = (1,)*3; ayisi(0.); nef = .018*sn(f*.16); UZ.rotation_euler = (0, 0, .2)
    if sh == 1:       # agir cekimde dusus
        isik5(0, (0, 0, 0)); L = 15; P = yp(-.35, 0, dus(f, L, 2.1, 1.15)+agir(f, L+3, 16, .30)); sp = 1-ur(f, 1, L); don = k_((34, 0), (44, 1))
        adamk(f, P, s=.80, yaw=.10+.30*sn(f*.13)*(f > 26)*(1-don), sq=-.20*fl(L, 3)+.05*fl(L+3, 6)+nef, hr=(-.30*sp-.28*k_((36, 0), (42, 1), (47, 1), (51, 0)), 0, .35*sn(f*.17)*(f > 24)*(1-don)), gx=sn(f*.17)*(f > 24)*(1-don), gz=.5*(f > 34), mc=-1.1, mo=.95*(f < L)+.35*(f > L)*(1-ur(f, 22, 28)), brow=1.6, bh=1., lid=max(bl(17, w=3), bl(33), bl(49)), L=(-1.05, -.35, 1.5+.75*sp+.2*sn(f*.9)*sp), R=(1.05, -.35, 1.5+.75*sp-.2*sn(f*.9)*sp), kk=dict(flap=abs(sn(f*1.5))*(f < L+6), beak=.8*(f < 20)*(sn(f*.9) > 0), lid=bl(24), yaw=0))
        hz = 1.9*(1-ur(f, 1, 46))**1.3; sht.location = sht.location+Vector((.30*sn(f*.16)*min(1, hz), 0, hz+.0)); sht.rotation_quaternion = (Matrix.Rotation(1.1*sn(f*.11)*min(1, hz*1.4), 3, 'Y') @ Matrix.Rotation(.5*sn(f*.09)*min(1, hz), 3, 'X')).to_quaternion() @ sht.rotation_quaternion
        for i, (x, y, l_, h) in enumerate(((-1.35, -.95, 10, 2.0), (.72, -1.15, 21, 3.0), (-.80, -1.75, 28, 3.7), (1.35, -.55, 33, 4.4), (1.05, -2.0, 39, 4.9))):
            z = dus(f, l_, h, 1.1)+agir(f, l_, 15, .42)+agir(f, l_+15, 9, .10); hv_ = z > .02 and f < l_; yavru(i, yp(x, y, z), yaw=.3*sn(i*2+1)+(.9*sn(f*.12+i) if hv_ else 0), roll=.55*sn(f*.14+i*2)*min(1, z*1.2)*(f < l_), sc=.60, kork=.9, lid=bl(l_+22+i), sq=-.25*fl(l_, 2.5)*(z < .1), pati=(.17, -.16, .33) if hv_ else None)
        z = dus(f, 34, 3.4, 1.1)+agir(f, 34, 18, .35); tavsan(yp(.30, -.62, z), yaw=.2, sc=1., kork=.8, lid=bl(45), pitch=.3*sn(f*.12)*min(1, z), bacak=.6*sn(f*.4)*min(1, z))
        zb = dus(f, 50, 4.6, 1.); ayii(f, yp(1.05, 2.4, zb), yaw=-.15+.02*(50-min(50, f)), roll=.35*sn(f*.09)*min(1, zb*.5), iglolu=False, goz=1.2, mut=-.6, kas=1.6, ag=.5*(f < 40), sc=(.92*(1-.08*fl(50, 4)),)*2+(.92*(1+.0-.14*fl(50, 4)),))
        toz(f, L, yp(-.35, -.1), 13, 24, 1.15, .42, .75); u = f/54; s_ = .07*fl(L, 4); camera((.25-.25*u+s_*sn(f*2.8), -7.9+.5*u, 1.25), (.05, .2, 1.80-.16*u), 43, 7.6, 5.)
    elif sh == 2:     # robot ampule vurur: ampul ve yer birlikte
        T1, T2 = 72, 86; g = max(.50*nabiz(f, T1, 2.4), .60*nabiz(f, T2, 3.4)); umut = k_((86, 0), (89, 1), (95, 1), (102, 0)); uz = k_((95, 0), (104, 1)); tap = max(bl(T1, w=4), bl(T2, w=4)); isik5(0, (0, 0, 0), 18*g, (0, 0, 0)); ayisi(.34*g, 5.)
        kv = k_((62, 0), (68, 1), (93, 1), (100, 0)); W, H = rob(f, yp(0, 0), isi=g*1.3, yaw=.12*(1-kv)-.05, h=.24-.045*uz+.4*nef, hp=.02+.30*kv*(1-umut)+.34*uz-.03*tap, hy=k_((55, -.55), (62, 0)), hr=.10*uz, eye='o', es=(1.05+.14*umut, (1.05+.22*umut-.3*uz)*(1-.9*bl(60, 81, 100))), tilt=.45*uz, gz=-.9*kv*(1-umut)-.5*uz, gx=k_((55, -.8), (63, 0)), mc=-.3+1.1*umut-1.0*uz, mw=.7, led=3.4-1.2*uz, ant=.1+.6*uz+.2*sn(f*1.2)*fl(T2, 5), L=(-.30, -.14, .02), R=(.30-.17*kv, -.16-.17*kv+.085*tap, .02+.17*kv), Rw=None)
        c, _ = chest(W); corap.plo.location = c+Vector((0, -.32, .12)); u = ur(f, 55, 108); camera((.35-.30*u, -5.0+.35*u, 1.35), (0, 0, .78), 34, 4.7, 3.)
    elif sh == 3:     # suclu yuzler
        isik5(0, (0, 0, 0)); uz = k_((112, 0), (120, 1), (126, 1), (131, 0)); kr = k_((126, 0), (133, 1))
        adamk(f, yp(-.40, .1, .0), s=.80, yaw=.28, sq=nef+.06*fl(131, 4)*cs((f-131)*.9), hr=(.24*uz-.10*kr, .06*uz, .15*(1-kr)), gx=.5-1.1*uz, gz=-.6*uz+.2*kr, mc=-1.0+1.9*kr, brow=1.7-2.4*kr, bh=.8, lid=max(bl(111, 124)*1., .30*uz), L=(-.80+.35*uz, -.55, 1.0), R=(.62+.35*kr, -.62, 1.05+1.0*kr), kk=dict(lid=max(bl(121), .4*uz), tilt=-.12+.25*uz))
        for i, (x, y) in enumerate(((-1.30, -.75), (.62, -1.15), (-.55, -1.45), (1.30, -.85), (.10, -1.75))): yavru(i, yp(x, y), yaw=.30+.12*sn(i*2), basyaw=(.35 if x < 0 else -.55)*uz, sc=.60, baseg=.30*uz-.1*kr, kork=1.05-.7*kr, lid=max(bl(113+i*3), .25*uz), sq=nef)
        tavsan(yp(.55, -.45), yaw=.2, sc=1., baseg=.25*uz, kork=.9-.6*kr, lid=max(bl(122), .3*uz)); u = f-108; ayii(f, yp(.95-.010*u, 1.9, 3.05+.16*sn(f*.08)), yaw=-.3+.012*u, roll=pi-.35+.022*u, iglolu=False, goz=1.15, mut=-.9, kas=1.6, ag=.35, sc=(.50,)*3); cevir_ay(1.0)
        v = ur(f, 109, 140); camera((.15, -6.7+.45*v, 1.25), (.02, 0, 1.62), 43, 6.3, 4.)
    elif sh == 4:     # deneme 1: eski televizyona vurur gibi
        V_ = 163; t_ = max(0, f-V_); g = .50*nabiz(f, V_, 3.); isik5(0, (0, 0, 0), 16*g, (0, 0, 0)); ayisi(.30*g, 5.); zr = agir(f, V_+5, 32, .80); ez_ = fl(V_, 2.6); uy = f > V_
        W, H = rob(f, yp(.010*max(0, t_-5), -.55, zr), isi=g*1.2, yaw=.05+.050*max(0, t_-5), rol=.18*sn(t_*.15)*(zr > .02), h=.24-.125*min(1, ez_*1.6)*(t_ > 0), hp=-.34*k_((143, 0), (149, 1), (160, 1), (163, 0))+.10*ez_, eye='o' if f < V_ or f > 186 else ('a' if (t_//3) % 2 else 'o'), es=(1.05+.25*uy, (1.05+.25*uy)*(1-.9*bl(146))*(1.+.25*k_((150, 0), (157, 1)) if f < V_ else (.35+.9*abs(sn(f*1.7)) if f < 188 else 1))), gz=.8*k_((143, 0), (149, 1), (160, 1), (163, 0)), mc=-.4, mw=.8+.5*uy, led=3.2*(1 if f < V_ or f > 188 else .55+.45*(sn(f*2.6) > 0)), ant=.15 if f < V_-2 else (1.15 if f < V_+5 else .15+.9*cs((t_-5)*.8)*ex(-(t_-5)/12)), L=(-.36, -.12, .06+.24*(zr > .02)), R=(.36, -.12, .06+.24*(zr > .02)), fL=(-.12, -.03, -.05*(zr > .02)), fR=(.12, .03, -.08*(zr > .02)))
        c, _ = chest(W); corap.plo.location = c+Vector((0, -.32, .12)); bz = 1.36-.155*min(1, ez_*1.6)*(t_ > 0); u = 1-ur(f, 139, V_); zb = bz+1.75*u**1.25 if f <= V_ else bz+agir(f, V_+3, 60, 1.25); ayii(f, yp(-.04-.012*max(0, t_-4), -.40, zb), yaw=.05-.014*max(0, t_-4), roll=.16*sn(f*.16)*min(1, u*2)-.012*max(0, t_-4), pitch=.10*min(1, u*3), iglolu=False, goz=1.1*(1-.9*bl(150)) if f < V_ else (.1 if f < V_+5 else 1.2), mut=1.0 if f < V_ else -.7, kas=.4+1.4*uy, ag=.55*uy*(1-ur(f, 184, 190)), sc=(.60*(1+.10*ez_*uy),)*2+(.60*(1-.16*ez_*uy),))
        for i, (x, y) in enumerate(((-1.15, -1.0), (1.05, -1.15), (-1.05, .5))): yavru(i, yp(x-.12*k_((156, 0), (161, 1))*(1 if x < 0 else -1), y), yaw=(.55 if x < 0 else -.6), sc=.60, baseg=-.50*k_((145, 0), (150, 1), (161, 1), (164, .2)), kork=.2+.6*(f > 154), lid=max(bl(150+i*4), 1.*(160 < f < 167)), sq=nef-.14*fl(V_, 3)*uy)
        toz(f, V_, yp(0, -.6), 9, 18, .9, .32, .5); s_ = .05*fl(V_, 4); camera((.25+s_*sn(f*2.7), -8.9, 1.9+s_*cs(f*3.1)), (0, -.3, 2.22), 38, 8.3, 4.)
    elif sh == 5:     # deneme 2: anten
        an = k_((193, .1), (200, -.80), (206, -.80), (211, .80), (219, .80)) if f <= 219 else 1.05*ex(-(f-219)/9)*cs((f-219)*.95); B0 = yp(0, -.5); isik5(0, (0, 0, 0), 18*(g := .5*k_((211, 0), (215, 1), (218, 1), (223, 0))), (0, 0, 0)); ayisi(.32*g, 5.); kn = 0 if f < 199 else 1 if f < 209 else 2 if f < 219 else 3
        W, H = rob(f, B0, isi=g*1.2, yaw=0., h=.24-.03*fl(195, 4)+.3*nef, hr=.13*an*(f < 220)+.05*sn(f*.95)*fl(219, 8), hp=.02, hy=0, eye=('o', 'a', 'h', 'o')[kn], es=(1.1, 1.15*(1-.9*bl(197, 224, 236))) if kn != 2 else (1.05, 1.05), gz=.7*(f < 199)+.6*(f > 222)*(f < 232), gx=an*.8*(f < 199), tilt=.35*(f > 230), mc=(-.2, .9, 1., -.7)[kn], mw=.8, gold=1.*(kn == 2), led=3.4*(.5+.5*(sn(f*2.6) > -.2) if f in (199, 200, 201, 209, 210, 211, 219, 220, 221) else 1)-.9*(f > 230), ant=an, L=(-.33, -.14, .04), R=(.33, -.14, .04))
        R_['ant'].scale = (1+.9*abs(an)*(f <= 219),)*3; Hm = W @ Matrix.Translation((0, 0, .40)) @ hd5.rotation_euler.to_matrix().to_4x4()
        fr = max(0, f-219)
        for i, k in ((0, -1), (1, 1)):       # tepede iki yavru; anten birakilinca agir agir ucarlar
            b0 = Hm @ Vector((k*.245, .03, .435)); akt = (k < 0 and 197 < f < 208) or (k > 0 and 208 <= f <= 219); P = b0+Vector((k*(.016*fr+.05*akt), -.004*fr, .070*fr-.0009*fr*fr)); yavru(i, P, yaw=(.95 if k < 0 else -.95)*(1-min(1, fr/6))+k*.09*fr, roll=(k*.16*akt)+k*.075*fr, sc=.52, kork=.15+.8*(fr > 0), lid=.9*akt*(bl(203, 214, w=4) > 0), pati=(.05, -.24, .42) if akt else ((.17, -.14, .34) if fr else (.09, -.20, .34)), sq=.06*akt*sn(f*1.4))
        for i, (x, y) in ((2, (-1.05, -1.05)), (3, (1.10, -.95))): z = agir(f, 200+i*3, 15, .45); yavru(i, yp(x, y, z), yaw=.5 if x < 0 else -.5, sc=.60, baseg=-.35, lid=bl(205+i*4), kork=.3*(fr > 0), pati=(.15, -.18, .33) if z > .02 else None)
        adamk(f, yp(-.92, 1.2), s=.80, yaw=.30, sq=nef, hr=(.02-.18*min(1, fr/8), .08*an*(f < 220), .15), gx=.3, gz=.2, mc=.9 if f < 219 else -.8, mo=.55*(fr > 0)*(1-ur(f, 232, 238)), brow=.2+1.2*(fr > 0), bh=.8, lid=bl(204, 227), L=(-.85, -.45, 1.35), R=(.85, -.45, 1.35), kk=dict(beak=.7*(sn(f*.8) > .2)))
        tavsan(yp(1.05, .55), yaw=-.35, sc=1.05, baseg=-.12, lid=bl(210)); c, _ = chest(W); corap.plo.location = c+Vector((0, -.32, .12)); camera((.15, -6.3, 1.45), (0, -.2, 1.38+.10*min(1, fr/12)), 38, 5.8, 4.)
    elif sh == 6:     # robot usur; kardan adam ile kus bakisir
        ot = k_((241, 0), (249, 1)); isik5(0, (0, 0, 0), kf=.9); ti = .016*sn(f*2.7)*(f > 250); led = 3.0-2.0*ot+.25*sn(f*.7)*(f > 262); sas = k_((272, 0), (275, 1), (283, 1), (286, 0)); kar_v = k_((287, 0), (292, 1)); p = {**SLP, **dict(h=.24-.145*ot, lean=.10*ot, hp=.08+.22*ot, toe=1.15*ot, fL=(-.10-.04*ot, -.30*ot, .05*ot), fR=(.10+.04*ot, -.30*ot, .05*ot), L=(-.33+.23*ot, -.10-.14*ot, .02+.10*ot), R=(.33-.23*ot, -.10-.14*ot, .02+.05*ot))}
        W, H = rob(f, yp(.42+ti, -1.35), yaw=-.22, eye='o', es=(1., .72*(1-.9*bl(256, 279))), tilt=.5, gz=-.8, mc=-1., mw=.7, led=led, ant=.3+.6*ot, yasf=ur(f, 257, 272) if 257 < f < 273 else None, **p)
        bak_ = k_((262, 0), (268, 1)); adamk(f, yp(-.42, .55), s=.80, yaw=.25, sq=nef+.05*fl(290, 4), hr=(.16*bak_*(1-sas)-.02, .05*bak_, .22*bak_*(1-sas)), gx=.75*bak_*(1-sas), gz=-.55*bak_*(1-sas)-.35*sas, mc=k_((241, -.6), (268, -1.), (286, -.4), (293, 1.)), brow=1.5-1.3*kar_v, bh=.6+.4*sas, lid=bl(251, 270, 288), L=(-.75, -.55, 1.1), R=(.70, -.65, 1.10+.25*kar_v), hap=True, kk=dict(lid=bl(259, 278), yaw=0, tilt=-.12-.55*sas, flap=.55*kar_v*abs(sn(f*1.3)), beak=.8*(276 < f < 284)*(sn(f*1.2) > 0)+.6*kar_v*(sn(f) > 0)))
        for k in (-1, 1): seye[k].location.x -= k*.030*sas       # sasi bakis
        for i, (x, y) in ((0, (-1.25, -.55)), (1, (1.25, -.35))): yavru(i, yp(x, y), yaw=.55 if x < 0 else -.35, sc=.60, baseg=.12, kork=1., lid=bl(262+i*7), sq=nef)
        u = ur(f, 241, 300); camera((.05, -6.1+.55*u, 1.32), (.02, -.3, 1.20), 38, 4.9+.9*k_((262, 0), (270, 1)), 3.2)
    elif sh == 7:     # atki ve kucaklasma
        atk = back((f-319)/7) if f >= 319 else 0.; kol = k_((322, 0), (334, 1)); yan_ = k_((326, 0), (340, 1)); ayi_ = k_((332, 0), (350, 1)); isi = k_((346, 0), (372, 1)); goz_ = 'o' if f < 347 else 'a'; ti = .016*sn(f*2.7)*(1-ur(f, 320, 334)); Rb = yp(0, -.95); soluk = .02*sn(f*.17)
        ayisi(.75*k_((354, 0), (376, 1)), k_((354, .8), (376, 4.2))); lit = .42*isi; isik5(lit, (0, 0, 0), 30*isi, (0, 0, 0))
        W, H = rob(f, Rb+Vector((ti, 0, 0)), isi=isi, atk=atk, yaw=0., **{**SLP, **dict(hp=k_((301, .44), (312, .40), (320, .05), (340, .0), (352, .10)), hr=.10*(1-kol)+.05*sn(f*.11)*kol, lean=.12-.10*kol, roll=-.05*(1-kol), L=(-.12-.10*kol, -.24, .12+.03*kol), R=(.12+.10*kol, -.24, .07+.08*kol))}, eye=goz_, es=(1+.2*ur(f, 320, 324), (.72+.45*ur(f, 318, 324))*(1-.9*bl(308, 336))), tilt=.5*(1-ur(f, 318, 326)), gz=-.8+1.5*ur(f, 318, 326)*(1-.6*kol), mc=k_((301, -1.), (324, -.2), (340, .9)), mw=.7+.25*kol, led=1.0+2.4*k_((318, 0), (350, 1)), gold=.75*isi, ant=.9-.75*k_((318, 0), (330, 1)))
        c, _ = chest(W); corap.plo.location = c+Vector((0, -.34, .10)); rh = W @ Vector((0, 0, 0))
        S0 = yp(-.25, .55); S1 = yp(.07, -.28); P = S0.lerp(S1, kol)+Vector((0, 0, agir(f, 321, 12, .16))); kardan7(f, P, kol, nef, bl, k_)
        a_ = ur(f, 303, 319); g_ = ur(f, 322, 333); g_ = g_*g_*(3-2*g_); an = -pi*.95+a_*TAU*1.02-.0; N0 = Rb+Vector((0, 0, .72)); bas0 = W @ Matrix.Translation((0, 0, .40)) @ hd5.rotation_euler.to_matrix().to_4x4() @ Vector((-.215, -.03, .432)); nz0 = Vector((-.16, -.02, 1.17)); yol = N0+Vector((.62*cs(an+pi/2+.2), .62*sn(an+pi/2+.2), .16+.05*sn(f*.7))); yol = nz0.lerp(yol, min(1, a_*3.2)); KP = yol.lerp(bas0, g_)+Vector((0, 0, .25*4*g_*(1-g_)))
        kuspose(KP, yaw=(an+pi+.3)*(1-g_)*(a_ > .1)+.25*g_, tilt=.15*(1-g_), sc=.46, sq=.03*sn(f*.25)*(g_ == 1)-.14*fl(333, 3), flap=abs(sn(f*1.5))*(f < 333), scarf=f < 319, lid=max(bl(338), k_((344, 0), (348, 1))), hap=True)
        for i, (x0, y0, x, y, yw) in enumerate(((-1.6, -1.3, -.64, -1.18, .95), (1.7, -1.2, .64, -1.20, -.95), (-1.5, -.2, -.98, -.72, .75), (1.7, -.1, 1.0, -.75, -.75), (1.3, -2.4, .46, -1.72, -2.4+1.6))): u = ur(f, 326+i*2, 341+i*2); u = u*u*(3-2*u); yavru(i, yp(x0*(1-u)+x*u, y0*(1-u)+y*u, agir(f, 326+i*2, 15, .28)), yaw=yw, sc=.58, baseg=-.18*u, lid=max(bl(330+i), k_((346+i*2, 0), (350+i*2, 1))), kork=.7*(1-u)+.12, sq=nef, pati=(.10, -.26, .26) if u > .8 else None)
        ayii(f, yp(.24, 2.9-1.98*ayi_, .10*abs(sn(f*.35))*(0 < ayi_ < 1)), yaw=0., pitch=.13*ayi_, iglolu=False, goz=1.-.95*k_((346, 0), (352, 1)), mut=1.2, kas=1.4, sc=(.84,)*3)
        kalpler(f); u = ur(f, 301, 376); camera((.06, -6.0-.45*k_((322, 0), (346, 1))+.6*k_((346, 0), (376, 1)), 1.30), (0, -.5, .98+.32*k_((322, 0), (346, 1))), 38, 5.2, 3.6)
    elif sh == 8:     # isik yayilir
        grup(f, 1., k_); u = k_((377, 0), (422, 1)); D = 6.0*(80/6.0)**u; w = 4.2*(46/4.2)**ur(f, 382, 420); ayisi(1.0*(.75+.25*u), w); lit = .42+.58*u; isik5(lit, (0, 0, 0), 30*(1-u), yp(0, -1.4, .55), e=1.); fv = 38+4*u; tz = max(-13., min(1.30, 4.4-.94*D*math.tan(math.radians(fv/2)))); camera((.06*(1-u), -D-.5, 1.30-9*u*u), (0, -.5*(1-u), tz), fv, D, 5+12*u)
    elif sh == 9:     # mavi gezegen: dev
        ayisi(1., 60.); isik5(1., (0, 0, 0)); don = k_((449, 0), (456, 1), (479, 1), (485, 0)); fk = k_((484, 0), (489, 1)); r_ = k_((434, 0), (464, .88), (472, 1)); z_ = lambda i, h=.55: agir(f, 420+i*3, 24, h)
        bk = lambda i: k_((449+i*2, 0), (455+i*2, 1)); devbas(Vector((0, 25, -11.+19.1*r_+.12*sn(f*.12))), 5.0, rot=(.10, .05*sn(f*.1), 0), goz=k_((464, .35), (470, 1.05))*(1-.9*bl(482)), hap=True, mut=k_((468, -.4), (476, 1.3)), kas=.9*(1-ur(f, 468, 476)), yan=k_((470, 0), (480, 1)), gz=-.7, ag=0.); sgk.outputs[0].default_value = 0.
        adamk(f, yp(-.62, .1, z_(1)), s=.80, yaw=.10+2.75*don, sq=nef+.08*fl(486, 4)*cs((f-486)*.9), hr=(-.25*don-.03, 0, 0), gz=.2, mc=1.3, mo=.7*(f < 446)*(1-don)+.5*bl(489, w=4), hap=True, lid=1.*(428 < f < 444)+bl(494), brow=.2-1.3*fk, bh=.8, L=(-.95, -.35, 1.25+.95*(f < 446)), R=(.95, -.35, 1.25+.95*max(1.*(f < 446), fk)), kk=dict(scarf=False, flap=.7*abs(sn(f*1.2))*max(1.*(f < 444), fk), beak=.7*(sn(f*.9) > 0)*(1-don)))
        W, H = rob(f, yp(.52, -.55, z_(3)), isi=1., atk=1., yaw=-.12-2.7*k_((452, 0), (458, 1), (481, 1), (487, 0)), h=.24+.3*nef, eye='a' if f < 447 or f > 490 else 'o', es=(1.1, 1.1), mc=1., mw=1., gold=.75, led=3.4, hp=-.12*don, ant=.1*sn(f*.5), L=(-.36, -.16, .30 if f < 446 else .05), R=(.36, -.16, .34 if f < 446 else .05), hy=-.4*fk, hr=.08*sn(f*.3)*(f < 446))
        for i, (x, y) in enumerate(((-1.35, -.95), (1.20, -1.15), (-.35, -1.25), (1.45, .15), (.15, -1.75))): yavru(i, yp(x, y, z_(i+4, .7)), yaw=(.2*sn(i*2))*(1-bk(i))+2.8*bk(i)*(1-fk*(i % 2)), sc=.60, baseg=-.45*bk(i), kork=.5*bk(i)*(f < 474), lid=1.*(430 < f < 442)*(i % 2)+bl(486+i), pati=(.16, -.16, .35) if z_(i+4) > .04 else None)
        ayii(f, yp(1.45, 2.5, z_(2, .4)), yaw=-.2+2.7*k_((453, 0), (460, 1)), iglolu=False, goz=1.1, mut=1.4, kas=1.3, sc=(.78,)*3); TY(True, sm_.matrix_basis @ Vector((1.0, -.42, 2.28)), (0, .25+.2*sn(f*.5), 0), .85*fk) if fk > .02 else None
        camera((0, -8.4, 1.55), (0, 3, 1.55+1.55*k_((432, 0), (468, 1))-.75*k_((480, 0), (488, 1))), 44, 8.2+12*k_((458, 0), (466, 1), (479, 1), (485, 0)), 5.)
    elif sh == 10:    # gidikla
        ayisi(1., 60.); al = k_((512, 0), (519, .42), (523, .36), (531, .75), (535, .66), (544, 1)); isik5(1., (0, 8, 3), kf=1.2); H_ = Vector((0, 17+.7*al, 5.6+.45*al)); devbas(H_, 5.0, rot=(-.26*al, .025*sn(f*1.7)*(f > 507), 0), goz=k_((503, 1.05), (512, .9), (520, .5), (531, .38), (540, .08)), mut=.6*(1-al), kas=1.4*al, ag=.62*al, agw=.8, yan=1., brn=1+.10*sn(f*1.4)*(f > 506)*(1-al)+.22*al, gz=-.8*(1-al), gx=.0)
        nz = H_+(bas_.matrix_basis.to_quaternion() @ Vector((.0, -1.30, -.06)))*5.0; kac = k_((532, 0), (542, 1)); hv_ = nz+Vector((1.62+1.8*kac, -1.5-3*kac, -1.55-1.2*kac+.07*sn(f*.6))); kuspose(hv_, yaw=-1.05+1.9*kac, tilt=.05, sc=1.05, flap=abs(sn(f*1.5)), scarf=False, beak=.25, lid=bl(515)); s_ = sn(f*1.25); TY(True, hv_+Vector((-.34, -.16, .50)), (0, -1.05+.26*s_, .2), 1.9) if f < 536 else None
        adamk(f, yp(-.70, -.3, .55), s=.80, yaw=pi+.15, hr=(-.25, .03*sn(f*.4), 0), mc=1, L=(-.85, -.35, 1.7+.15*sn(f*.6)), R=(.9, -.35, 1.7-.15*sn(f*.6)), kk={}); show(KUSV+[scb, scb2, icc], True); kuspose(hv_, yaw=-1.05+1.9*kac, tilt=.05, sc=1.05, flap=abs(sn(f*1.5)), scarf=False, beak=.25, lid=bl(515))
        for i, (x, y) in enumerate(((.15, -.9), (.95, -.6), (-1.35, -.7))): yavru(i, yp(x, y, .72+agir(f, 503+i*7, 20, .22)), yaw=pi-.2+.2*i, sc=.60, baseg=-.4)
        s_ = .02*al*sn(f*2.6); u = ur(f, 501, 544); camera((.25+s_, -6.6+.6*u, 2.5), (.05, 8, 4.0), 44-3*u, 18.6, 6.)
    elif sh == 11: ucus(f, k_, bl, fl)
    else:             # robot yalniz: isik titrer, kendi kafasina vurur
        T0, V_ = 612, 627; kis = 1. if f < T0 else k_((T0-2, 1), (T0+3, .55), (T0+5, .72), (T0+14, .18), (V_, .18), (V_+13, 1.)); ayisi(max(0, (kis-.18)/.82), 60.); isik5(max(0, (kis-.18)/.82), (0, 0, 0), 30*kis, (0, 0, 0)); sal = k_((593, 1), (610, 1), (614, 0)); sok = k_((T0, 0), (T0+4, 1), (V_, 1), (V_+4, 0)); vur = k_((618, 0), (623, 1), (627, -.25), (630, .2), (636, 0)); son = k_((V_+3, 0), (V_+8, 1)); ez_ = fl(V_, 3)
        el = Vector((.30, -.12, .10)).lerp(Vector((.40, -.12, .40+.0)), sal); el.x += .07*sn(f*.75)*sal; kaf = k_((615, 0), (621, 1), (631, 1), (638, 0)); el = el.lerp(Vector((.31, -.10, .80+.16*vur)), kaf)
        W, H = rob(f, yp(0, 0, agir(f, V_+6, 13, .10)), isi=max(0, kis-.18)/.82, atk=1., yaw=.05, h=.24-.05*ez_+.3*nef, hp=-.10*sal+.34*sok*(f < 619)+.16*ez_, hr=.05*sn(f*.3)*sal-.10*ez_+.07*son*sn(f*.25), hy=0, eye='a' if (sal > .5 or son > .3) and not 604 < f < 608 else 'o', es=(1.1+.12*sok, 1.15*(1-.9*bl(617))), gz=.5*sal-.9*sok*(f < 619)+.3*sok*(f >= 619), mc=1.-1.6*sok, mw=1.-.2*sok, gold=.75*kis, led=3.4, ant=.12*sn(f*.5)+.9*sn((f-V_)*.8)*ex(-max(0, f-V_)/7)*(f >= V_), L=(-.31, -.14, .06), R=tuple(el), scarf=.2)
        c, _ = chest(W); corap.plo.location = c+Vector((0, -.34, .10)); u = ur(f, 593, 648); DNY.hide_render = True; camera((.15-.1*u, -5.1+.5*u, 1.10), (0, 0, .92), 36, 4.8, 3.4)

def cevir_ay(h):      # bas asagi ayi: govde ortasindan
    e = Matrix.Translation(ayi.location) @ ayi.rotation_euler.to_matrix().to_4x4() @ Matrix.Translation((0, 0, -h)); ayi.location = e.to_translation()
def TY(v, loc=(0, 0, 0), rot=(0, 0, 0), sc=1.): show(tree(TUY), v); TUY.location = loc; TUY.rotation_euler = rot; TUY.scale = (sc,)*3
def kardan7(f, P, kol, nef, bl, k_, lid=None):
    m = lambda a, b: tuple(np.array(a)*(1-kol)+np.array(b)*kol); adam(f, P, s=.80+.10*kol, yaw=.10*(1-kol), burun=False, sq=nef-.05*kol, lean=(0, -.12*kol), hr=(.16+.08*kol, .14*kol+.03*sn(f*.11), 0), gx=.2*(1-kol), gz=-.6, mc=1.1, brow=.5, bh=.6, hap=True, lid=max(bl(305, 318), k_((338, 0), (342, 1))) if lid is None else lid, L=m((-.75, -.55, 1.1), (-.45, -1.17, .68)), R=m((.70, -.65, 1.3), (.45, -1.17, .62)))
def kalpler(f): hearts(f, 356, yp(0, -1.0, .95), 6, 4, 1.05, 1.5, .8); show([hrt[0], hrt[4]], False)
def grup(f, g, k_):      # kucaklasma tablosu (7. planin sonu)
    nef = .018*sn(f*.16); Rb = yp(0, -.95); W, H = rob(f, Rb, isi=1., atk=1., yaw=0., **{**SLP, **dict(hp=.10, hr=.05*sn(f*.11), lean=.02, roll=0., L=(-.22, -.24, .15), R=(.22, -.24, .15))}, eye='a', es=(1, 1), mc=.9, mw=.95, led=3.4, gold=.75, ant=.15); kardan7(f, yp(.07, -.28), 1., nef, lambda *c, w=2: 0., k_, 1.)
    kuspose(W @ Matrix.Translation((0, 0, .40)) @ hd5.rotation_euler.to_matrix().to_4x4() @ Vector((-.215, -.03, .432)), yaw=.25, sc=.46, lid=1., hap=True, scarf=False)
    for i, (x, y, yw) in enumerate(((-.64, -1.18, .95), (.64, -1.20, -.95), (-.98, -.72, .75), (1.0, -.75, -.75), (.46, -1.72, -.8))): yavru(i, yp(x, y), yaw=yw, sc=.58, baseg=-.18, lid=1., kork=.12, sq=nef, pati=(.10, -.26, .26))
    ayii(f, yp(.24, .92), pitch=.13, iglolu=False, goz=.05, mut=1.2, kas=1.4, sc=(.84,)*3); kalpler(f)
def ucus(f, k_, bl, fl):
    H0 = 548; t = f-H0; ayisi(1., 60.); C_ = Vector((0, -84, -16.)); isik5(1., (0, -78, -17), kf=1.15); DNY.hide_render = False; DNY.location = (6, -40, -90.); w = max(0, 1-max(0, t)/16)
    devbas(Vector((7.0, 13, 7.5-1.6*fl(H0, 6))), 7.5, rot=(.18*(t >= 0)-.25*(t < 0)-.1, 0, -.15), goz=.1, hap=t >= 0, mut=.8, kas=.3, ag=.9*w if t >= 0 else .62, agw=.6, yan=1., brn=1.2-.2*ur(f, 548, 556)); W, H = rob(f, yp(0, 0), isi=1., atk=1., sc=2.6, yaw=0., eye='a', mc=1., gold=.75, led=3.4, L=(-.33, -.12, .06), R=(.40+.08*sn(f*.8), -.12, .42))
    for i, q in enumerate(kbk[:16]): u = ur(f, H0+i*.35, H0+18+i*.35); q.hide_render = not 0 < u < 1; q.location = Vector((5.5, 4, 3.5)).lerp(Vector((-4+(i % 5-2)*4.2, -30, -8+(i % 4-1.5)*4.0)), u**.8); q.scale = (.4+6.0*u*(1-u)*2.2,)*3
    yol = lambda d, x, z, hz=1.: (lambda u, v: Vector((1.0, -2, 1.0)).lerp(C_+Vector((x, 8.2, z)), 1-(1-u)**2.6)+Vector((-.8*v*x*.2, .9*v*v*3, -7.6*v**2.2*hz)))(ur(f, H0+1+d, H0+20+d), ur(f, H0+17+d, H0+50+d)) 
    if t < 1: grp = [(0, 0)]; return kapa(f)
    P = yol(1, -.38, .15); don = (Matrix.Rotation(-.20+.008*t, 3, 'Y') @ Matrix.Rotation(-.25+.01*t, 3, 'X')); adamk(f, P, s=.80, yaw=.10, mc=1.4, mo=.8, brow=.1, bh=1., hap=True, lid=1.*(sn(f*.17) > .2), L=(-1.05, -.35, 2.0+.25*sn(f*.6)), R=(1.05, -.35, 2.0-.25*sn(f*.6)), kk=dict(scarf=False, flap=abs(sn(f*1.5)), beak=.8*(sn(f*.8) > 0))); cevir(P+Vector((0, 0, 1.)), don, [sm_, sht, kus])
    for i, (d, x, z) in enumerate(((0, -1.45, 2.35), (3, .15, -1.35), (2, 1.55, 2.1), (5, -1.55, -1.0), (6, .55, 2.75))): yavru(i, yol(d, x, z), yaw=.25*sn(i*3)+.02*t, roll=(-1)**i*(.35+.022*t), sc=.62, kork=.25, lid=1.*((f+i*9) % 40 < 22), pati=(.17, -.15, .36))
    tavsan(yol(4, .25, 1.55), yaw=-.3, sc=1., kork=.3, pitch=.25*sn(f*.1), bacak=.6*sn(f*.4), lid=1.*(sn(f*.13) > 0)); ayii(f, yol(3, 1.40, -.45)+Vector((0, 1.6, -.3)), yaw=-.2, roll=.30-.02*t, iglolu=False, goz=1.1, mut=1.5, kas=1.5, ag=.6, sc=(.66,)*3); kapa(f)
def kapa(f): u = ur(f, 545, 592); camera((0, -84, -16.+.6*u), (0, 0, -14.6), 41, 8.4+60*(1-ur(f, 549, 561)), 9.)

def calistir(pose):       # atolye.py ile ayni ayarlar ve kare kilidi
    out, fr = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 270; or_ = int(sys.argv[4]) if len(sys.argv) > 4 else 3; os.makedirs(out, exist_ok=True); fs = []
    for p in fr.split(','):
        st_ = 1
        if ':' in p: p, st_ = p.split(':'); st_ = int(st_)
        a, *b = p.split('-'); fs += range(int(a), int(b[0] if b else a)+1, st_)
    r = scn.render; r.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = or_; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transmission_bounces = 1; c.transparent_max_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_light_tree = False
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('IPLIK', '1')); r.use_persistent_data = True; r.resolution_x = W; r.resolution_y = W*16//9; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'
    import resource
    for f in fs:
        p = os.path.join(out, f'{f:04d}.exr')
        if os.path.exists(p): continue
        try: os.close(os.open(p+'.k', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        t = time.time(); pose(f); t1 = time.time()-t; r.filepath = os.path.join(out, f'gecici_{f:04d}.exr'); bpy.ops.render.render(write_still=True); os.replace(r.filepath, p); os.remove(p+'.k'); print('KARE', f, round(time.time()-t, 1), 'poz', round(t1, 2), 'MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, flush=True)
if __name__ == '__main__': cam.clip_end = 700; calistir(pose)
