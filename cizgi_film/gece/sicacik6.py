"""SICACIK 6 - BAHAR: serinin 6. bolumu (60 sn). Kullanim: python3 gece/sicacik6.py CIKTI KARELER [genislik] [ornek]
 1    1-78    kardan adamin onunde kardan bir cicek patlar: ilk kez cicek gorur
 2   79-150   bahar dalgasi yayilir: kar cekilir, cimen ve cicekler
 3  151-216   ayinin iglo kazagi erir: puantiyeli don
 4  217-288   kardan adam gulerken kendi de damlamaya baslar
 5  289-366   deneme 1: kulak yelpazesi; ayi ufler ama nefesi sicak
 6  367-444   deneme 2: dev golge yapar; burnundan ter damlasi duser
 7  445-540   gun batimi: ufacik kalir, cicege bakip gulumser; kus aglar
 8  541-606   gece: kus fenerle Ay'a isaret verir, Ay goz kirpar
 9  607-678   Ay'daki robot yedek ampulu firlatir
10  679-756   ampul parasutle iner
11  757-846   herkes el birligiyle: son kar, devin ayaz nefesi, cam kapanir
12  847-948   kar kuresinin icinden bahari ilk kez gorur
13  949-1044  arabada cayir turu
14 1045-1146  yaz sicagi: bu kez digerleri pisiyor, cama yapisirlar
15 1147-1236  hepsi kurenin icinde
16 1237-1308  dev kureyi bulur; 17 1309-1368 sallar; 18 1369-1440 yanagina yaslar, kelebek burnuna konar: ha... haa..."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sicacik4
globals().update({k: v for k, v in vars(sicacik4).items() if not k.startswith('__')})
import sahne, corap
KARE = 1440
KESME = (78, 150, 216, 288, 366, 444, 540, 606, 678, 756, 846, 948, 1044, 1146, 1236, 1308, 1368)
POZ = [(1, 1.), (216, 1.), (217, .90), (250, 1.), (678, 1.), (679, .72), (735, 1.), (846, 1.), (847, .86), (890, 1.), (1044, 1.), (1045, .95), (1236, .95), (1237, 1.)]
KAPAK = 900
NYAV, NQB = 6, 8
# ================================================================ kullanilmayan her sey silinir
kal = set()
for q in (sm_, sht, kus, ayi, tav, bas_, avc, IGL, fnr, *[y[0] for y in YV[:NYAV]], *[q[0] for q in QB[:NQB]]): kal |= set(tree(q))
kal |= set(kbk) | set(hrt) | set(BHR) | set(PINE) | {NGT, DWN, AY2, wtr, KAR} | {o for o in col.objects if o.type == 'CAMERA'}
for g_ in GOZ: kal -= set(g_)
isikl = {o for o in corap.LGT if o.type == 'LIGHT'}; ust = {o.parent for o in kal if o.parent}
kal = {o for o in kal if o.type != 'LIGHT' or o in isikl} | isikl | {corap.LR, corap.kf, corap.kr_}
for o in list(bpy.data.objects):
    if o not in kal and o not in ust: bpy.data.objects.remove(o)
for d_ in (bpy.data.meshes, bpy.data.curves, bpy.data.hair_curves, bpy.data.lights):
    for q in list(d_):
        if q.users == 0: d_.remove(q)
rng = np.random.default_rng(105); sahne.rng = rng
# Ay ve robot: 5. bolumden aynen
S5 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sicacik5.py')).read()
exec(S5[S5.index("RM = 16.; OR_"):S5.index("for m in bpy.data.materials:", S5.index("SLP = dict("))])
exec(S5[S5.index("def ur(f, a, b)"):S5.index("def pose(f):")])
rng = np.random.default_rng(606); sahne.rng = rng

# ================================================================ BAHAR: zemin, cimen, cicekler
FX, FY = .50, -1.30
def grl(x, y): return (np.sin(x*1.3+y*.7+1)+np.sin(x*.62-y*1.5+2)+.7*np.sin(x*3.1+y*2.3)+.5*np.sin(x*5.3-y*4.1+1))/3.2
def esik(x, y): r = np.hypot(x-FX, (y-FY)*.85); return np.clip(.05+.78*(1-np.exp(-r/8.))+.085*grl(x, y), .03, .93)
m_yer, n, o = newmat('yer'); at = n('ShaderNodeAttribute', dict(attribute_name='es', attribute_type='GEOMETRY')).outputs[2]; g = n('ShaderNodeNewGeometry'); n1 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=38., Detail=4.); n2 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=3.2, Detail=3.); n3 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=.55, Detail=3.)
bhr6 = n('ShaderNodeValue'); fk_ = n.math('ADD', n.math('SUBTRACT', bhr6.outputs[0], at), n.math('MULTIPLY', n.math('SUBTRACT', n1.outputs[0], .5), .05))
yes = n.ramp(n.math('ADD', n.math('MULTIPLY', n2.outputs[0], .45), n.math('MULTIPLY', n3.outputs[0], .55)), [(.34, '#3f8a34'), (.50, '#62ad42'), (.66, '#97cf55')]); gc_ = n.ramp(fk_, [(0., '#eaf2ff'), (.022, '#eaf2ff'), (.040, '#8f7a55'), (.075, '#7c8a48')]); m1 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(m1, 0, n('ShaderNodeMapRange', i0=fk_, i1=.05, i2=.12).outputs[0]); n.set(m1, 6, gc_); n.set(m1, 7, yes)
b = n('ShaderNodeBsdfPrincipled', Roughness=.85, i0=m1.outputs[2]); n.set(b, 'Sheen Weight', .2); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.40, Distance=.07, Height=n.math('ADD', n.math('MULTIPLY', n1.outputs[0], .22), n2.outputs[0])).outputs[0]); n.set(o, 0, b.outputs[0])
xs = np.unique(np.r_[np.linspace(-34, 34, 170), np.linspace(-7, 7, 210)]); ys = np.unique(np.r_[np.linspace(-16, 47, 170), np.linspace(-9, 9, 250)]); gx6, gy6 = np.meshgrid(xs, ys, indexing='ij'); n1_, n2_ = len(xs), len(ys); ZG = gh(gx6, gy6).ravel(); EG = esik(gx6, gy6).ravel()
GV6 = np.stack([gx6.ravel(), gy6.ravel(), ZG], -1).astype(np.float32); GR6 = mesh('zem6', GV6, [(i*n2_+j, (i+1)*n2_+j, (i+1)*n2_+j+1, i*n2_+j+1) for i in range(n1_-1) for j in range(n2_-1)], m_yer); GR6.data.attributes.new('es', 'FLOAT', 'POINT').data.foreach_set('value', EG.astype(np.float32))
# cimen: tek mesh, bicak basina 5 kose
NT = 8200; r_ = rng.uniform(0, 1, NT); tx = rng.normal(0, 3.1, NT); ty = np.where(r_ < .62, rng.normal(-.6, 3.4, NT), rng.uniform(-10, 15, NT)); ok = (np.abs(tx) < 9) & (ty > -11); tx, ty = tx[ok], ty[ok]; NB_ = 6; bx = (tx[:, None]+rng.normal(0, .045, (len(tx), NB_))).ravel(); by = (ty[:, None]+rng.normal(0, .045, (len(tx), NB_))).ravel(); NBL = len(bx)
CB = dict(x=bx, y=by, z=gh(bx, by)-.02, a=rng.uniform(0, TAU, NBL), h=rng.uniform(.10, .24, NBL)*(.8+.35*grl(bx*.7, by*.7)), w=rng.uniform(.008, .016, NBL), l=rng.uniform(.15, .75, NBL), e=esik(bx, by), d=rng.uniform(0, TAU, NBL))
m_cim, n, o = newmat('cim'); n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=.6, i0=n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')).outputs[0]).outputs[0])
k = np.arange(NBL)*5; CIM = mesh('cim', np.zeros((NBL*5, 3)), [q for i in k for q in ((i, i+1, i+3, i+2), (i+2, i+3, i+4))], m_cim, smooth=False)
c0 = mixc(np.tile(rgb('#2f7a2c'), (NBL, 1)), rgb('#4c9a3a'), rng.uniform(0, 1, NBL)); c1 = mixc(np.tile(rgb('#7cc04a'), (NBL, 1)), rgb('#b9e26a'), rng.uniform(0, 1, NBL)); C = np.stack([c0, c0, (c0+c1)/2, (c0+c1)/2, c1], 1).reshape(-1, 3); CIM.data.attributes.new('col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[C, np.ones(len(C))].astype(np.float32).ravel()); CIM.visible_shadow = False
def cimen(f, B):
    g = np.clip((B-CB['e']-.03)/.14, 0, 1); g = g*g*(3-2*g)*CB['h']; b_ = CB['l']+.22*np.sin(f*.11+CB['x']*.9+CB['y']*.6)+.06*np.sin(f*.31+CB['d']); dx, dy = np.cos(CB['a']), np.sin(CB['a']); w = CB['w']*(g > 0)
    P = np.stack([CB['x'], CB['y'], CB['z']], -1); W_ = np.stack([-dy*w, dx*w, 0*w], -1); D_ = np.stack([dx*g*b_, dy*g*b_, g], -1); m_ = P+D_*np.array([.30, .30, .58]); t_ = P+D_*np.array([1, 1, .94]); CIM.data.vertices.foreach_set('co', np.stack([P-W_, P+W_, m_-W_*.8, m_+W_*.8, t_], 1).astype(np.float32).ravel()); CIM.data.update()
_zs = [None]
def zemin6(f, B):
    show([GR6, CIM], True); bhr6.outputs[0].default_value = B; cimen(f, B)
    if _zs[0] != B: v = GV6.copy(); v[:, 2] = ZG+.10*(1-np.clip((B-EG)/.07, 0, 1)); GR6.data.vertices.foreach_set('co', v.ravel()); GR6.data.update(); _zs[0] = B
def zk(x, y, B): return float(gh(x, y))+.10*(1-min(1, max(0, (B-float(esik(x, y)))/.07)))     # basilan yukseklik
# cicekler: tek mesh, cok malzeme
def elp(c, r, R=None, s=8, k=6):
    V = np.array([(math.sin(pi*i/k)*cs(TAU*j/s), math.sin(pi*i/k)*sn(TAU*j/s), cs(pi*i/k)) for i in range(k+1) for j in range(s)])*np.array(r); V = V if R is None else V @ np.array(R).T
    return V+np.array(c), [(i*s+j, (i+1)*s+j, (i+1)*s+(j+1) % s, i*s+(j+1) % s) for i in range(k) for j in range(s)]
def birles(name, L, mats):
    V, F, M_ = [], [], []; o_ = 0
    for (v, f_), mi in L: V.append(v); F += [tuple(q+o_ for q in t) for t in f_]; M_ += [mi]*len(f_); o_ += len(v)
    ob = mesh(name, np.concatenate(V), F, mats[0]); [ob.data.materials.append(m) for m in mats[1:]]; ob.data.polygons.foreach_set('material_index', np.array(M_, np.int32)); return ob
Rz = lambda a: np.array(Matrix.Rotation(a, 3, 'Z')); Rx = lambda a: np.array(Matrix.Rotation(a, 3, 'X'))
m_sap = pbr('sap', '#4f9a3a', .6); m_srm = pbr('srm', '#ffc531', .5, Emission_Color='#ffb020', Emission_Strength=.12)
def papatya(renk, k=9, L_=.105, w=.036, H=.30, r0=.045): return birles('pap', [(elp((0, 0, H/2), (.011, .011, H/2)), 1), (elp((0, -.01, H), (r0, r0, r0*.7)), 2)]+[(elp(np.array([0, 0, H])+Rz(a) @ np.array([0, r0*.7+L_*.55, .012]), (w, L_*.6, .010), Rz(a) @ Rx(.25)), 0) for a in np.linspace(0, TAU, k, False)]+[(elp((s_*.05, 0, .07), (.055, .018, .012), None), 1) for s_ in (-1, 1)], [renk, m_sap, m_srm])
def lale(renk, H=.32): return birles('lal', [(elp((0, 0, H/2), (.012, .012, H/2)), 1)]+[(elp(np.array([0, 0, H+.055])+Rz(a) @ np.array([0, .030, 0]), (.042, .026, .082), Rz(a) @ Rx(-.18)), 0) for a in np.linspace(0, TAU, 5, False)]+[(elp(Rz(a) @ np.array([0, .045, .11]), (.020, .010, .12), Rz(a) @ Rx(-.35)), 1) for a in (.4, 3.4)], [renk, m_sap])
PRT = [papatya(pbr('ptb', '#fffdf6', .6)), lale(pbr('ltk', '#f0384a', .5)), papatya(pbr('ptm', '#6aa3ff', .6), 5, .070, .044, .20, .030), lale(pbr('ltp', '#ff7fb4', .5)), lale(pbr('lts', '#ffb21f', .5), .27), papatya(pbr('ptl', '#b57bff', .6), 7, .085, .038, .25, .036)]
CIC = []
while len(CIC) < 150:
    x, y = rng.normal(0, 2.9), rng.uniform(-7.5, 11.); 
    if math.hypot(x-FX, y-FY) < .45 or (abs(x) < .75 and -1.0 < y < .9) or (abs(x-.35) < .95 and abs(y-.6) < .9) or abs(x) > 7 or any(math.hypot(x-c[1], y-c[2]) < .24 for c in CIC): continue
    q = PRT[rng.choice(6, p=[.36, .15, .17, .12, .10, .10])].copy(); col.objects.link(q); q.rotation_euler = (rng.normal(0, .12), rng.normal(0, .12), rng.uniform(0, TAU)); CIC.append((q, x, y, rng.uniform(.8, 1.25), float(esik(x, y)), rng.uniform(0, TAU), float(gh(x, y))))
for q in PRT: bpy.data.objects.remove(q)
def cicek(f, B, bos=()):
    for q, x, y, s_, e, ph, z in CIC:
        g = back((B-e-.06)/.16)*s_; ok = g > .03 and not any(math.hypot(x-a, y-b_) < r for a, b_, r in bos); q.hide_render = not ok
        if ok: q.location = (x, y, z-.01); q.scale = (g,)*3; q.rotation_euler[0] = .09*sn(f*.11+x*.9+y*.6)+.05*sn(ph); q.rotation_euler[1] = .07*sn(f*.09+ph)
# BAS CICEK: yapraklari acilan tek pembe cicek
hc = empty('hc'); hct = empty('hct', hc); m_pmb6 = pbr('pmb6', '#ff4f9a', .5, Sheen_Weight=.3, Emission_Color='#ff4f9a', Emission_Strength=.10); hst = tube('hst', [(0, 0, 0)]*12, .018, m_sap, hc); HPT = []
for i in range(9):
    e = empty('hpe', hct); e.rotation_mode = 'XYZ'; sphere('hpt', 1, m_pmb6, e, (0, .098, 0), 20, noise=lambda v: np.c_[v[:, 0]*.050*(1+.35*v[:, 1]), v[:, 1]*.092, v[:, 2]*.013+.030*v[:, 1]**2-.02*np.abs(v[:, 0])]); HPT.append((e, i*TAU/9))
sphere('hsr', .058, m_srm, hct, (0, 0, .010), 24, (1, 1, .62), lambda v: v*(1+.10*pn(v*60, 2.)[:, None])); HYP = [sphere('hyp', 1, m_sap, hc, (0, 0, 0), 20, noise=lambda v, k=k: np.c_[k*(.10+.10*v[:, 0]), v[:, 1]*.035*(1-v[:, 0]**2*.4), .04+.07*(v[:, 0]*.5+.5)**1.5*1.4+v[:, 2]*.008]) for k in (-1, 1)]; HCV = [q for q in tree(hc) if q.type != 'EMPTY']
def bascicek(f, boy=1., ac=1., egil=0., yat=0., sol=0., P=None, B=1.):
    """boy 0..1 uzama, ac 0..1 yaprak acilmasi, egil: yana, yat: kameraya donuk"""
    show(HCV, boy > .02); P = P or (FX, FY, zk(FX, FY, B)-.03); hc.location = P; hc.scale = (1.,)*3; t = np.linspace(0, 1, 12); sw = .03*sn(f*.12)+egil; H = .52*max(.02, boy); S_ = np.c_[sw*t**1.8, -.05*t**2-.10*yat*t**2, H*t*(1-.10*abs(sw))]; settube(hst, S_, np.linspace(.020, .014, 12)); hct.location = S_[-1]; hct.rotation_euler = (.55+.55*yat, sw*1.2, .10*sn(f*.09)); s_ = (.45+.55*min(1, boy))*1.12; hct.scale = (s_,)*3
    for e, a in HPT: e.rotation_euler = (1.38*(1-ac)+.12*ac, 0, a)
    for q in HYP: q.scale = (min(1, boy*1.2),)*3
# gokler
GUN = dome2('gun6', skymat('gun6', [(0, '#bfe6ff'), (.16, '#8fd0fb'), (.45, '#4fa5ec'), (1, '#2f7fd6')], -4, 90, '#ffffff', .03, .80, .52, .64)); AKS = dome2('aks6', skymat('aks6', [(0, '#ffb46a'), (.10, '#ff8f78'), (.26, '#c273a8'), (.55, '#6b5db4'), (1, '#36408f')], -4, 90, '#ffc9a8', .03, .72, .54, .68)); YAZ = dome2('yaz6', skymat('yaz6', [(0, '#ffe9b0'), (.14, '#ffd98a'), (.40, '#8fcbee'), (1, '#4b9fe2')], -4, 90, '#fff8e6', .03, .80, .60, .72))
m_gns, n, o = newmat('gns'); lw = n('ShaderNodeLayerWeight', Blend=.5); gnE = n('ShaderNodeEmission', Color=lin('#ffdc6a'), Strength=2.3); n.set(o, 0, n('ShaderNodeMixShader', i0=n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=lw.outputs[1], i1=.62, i2=.98).outputs[0], i1=gnE.outputs[0], i2=n('ShaderNodeBsdfTransparent').outputs[0]).outputs[0])
def gunes_rengi(h): gnE.inputs[0].default_value = lin(h)
GNS = sphere('gns', 1, m_gns, None, seg=48); GNS.visible_diffuse = GNS.visible_shadow = GNS.visible_glossy = False
nt_ = m_pine.node_tree; N_ = N(nt_); mx6 = [q for q in nt_.nodes if q.type == 'MIX'][0]; ln = [l for l in nt_.links if l.to_node == mx6 and l.to_socket == mx6.inputs[0]][0]; src = ln.from_socket; nt_.links.remove(ln); kcm = N_('ShaderNodeValue'); N_.set(mx6, 0, N_.math('MULTIPLY', src, kcm.outputs[0]))
N9 = N(m_ayy.node_tree); q9 = [q for q in m_ayy.node_tree.nodes if q.type == 'OUTPUT_MATERIAL'][0]; lw9 = N9('ShaderNodeLayerWeight', Blend=.5); N9.set(q9, 0, N9('ShaderNodeMixShader', i0=N9('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=lw9.outputs[1], i1=.80, i2=.97).outputs[0], i1=ayE.outputs[0], i2=N9('ShaderNodeBsdfTransparent').outputs[0]).outputs[0])
def cam_yesil(b): kcm.outputs[0].default_value = max(0., 1-b*1.15); mx6.inputs[6].default_value = (*(rgb('#1f5a4c')*(1-b)+rgb('#3f8f45')*b), 1)
# kelebekler
KLB = []
for i, r in enumerate(('#ffb02e', '#5fc0ff', '#ff6fae', '#fff27a')):
    e = empty('klb'); m = pbr('klm', r, .6, Emission_Color=r, Emission_Strength=.25); tube('klg', [(0, -.045, 0), (0, 0, .006), (0, .06, 0)], [.006, .010, .004], m_coal, e); W_ = []
    for s_ in (-1, 1):
        w = empty('klw', e); W_.append(w); a = np.linspace(0, TAU, 22); ub = np.c_[.052+.050*np.cos(a), -.030+.050*np.sin(a), 0*a]; lb = np.c_[.040+.036*np.cos(a), .034+.036*np.sin(a), 0*a]; V = np.r_[ub, lb]*np.array([s_, 1, 1]); mesh('klk', V, [tuple(range(21)), tuple(range(22, 43))], m, w, smooth=False)
    KLB.append((e, W_, [q for q in tree(e) if q.type != 'EMPTY']))
def kelebek(f, i, P, yaw=0., sc=1.6, kanat=None, pitch=0.):
    e, W_, V = KLB[i]; show(V, True); e.location = P; e.rotation_euler = (pitch, 0, yaw); e.scale = (sc,)*3; a = 1.05*abs(sn(f*.95+i*2)) if kanat is None else kanat
    for s_, w in zip((-1, 1), W_): w.rotation_euler = (0, -s_*a, 0)
def ucar(f, i, C, R=(1.2, .8, .3), hz=.05, **k): a = f*hz*(1 if i % 2 else -1)+i*2.1; kelebek(f, i, Vector(C)+Vector((R[0]*cs(a), R[1]*sn(a), R[2]*sn(a*2.3+i)+.05*sn(f*.6))), yaw=(a+pi if i % 2 else a), pitch=-.35, **k)

# ================================================================ KAR KURESI (yedek ampul)
kr6 = empty('kr6'); kcam = empty('kcam', kr6); KR, KZc = 1.35, 1.74
m_cam6, n, o = newmat('cam6'); lw = n('ShaderNodeLayerWeight', Blend=.5); fc = n.math('ADD', n.math('MULTIPLY', n.math('POWER', lw.outputs[1], 3.2), .55), .025); tr = n('ShaderNodeBsdfTransparent', Color=(.95, .98, 1, 1)); ad = n('ShaderNodeAddShader', i0=n('ShaderNodeBsdfGlossy', Roughness=.04, Color=(1, 1, 1, 1)).outputs[0], i1=n('ShaderNodeEmission', Color=lin('#dff2ff'), Strength=.32).outputs[0]); n.set(o, 0, n('ShaderNodeMixShader', i0=fc, i1=tr.outputs[0], i2=ad.outputs[0]).outputs[0])
a_ = np.linspace(0, 2.42, 44); prf = [(KR*sn(q)+1e-4, KZc+KR*cs(q)) for q in a_]; r1, z1 = prf[-1]; prf += [(r1+(.70-r1)*t**.8, z1+(.40-z1)*t) for t in np.linspace(.12, 1, 8)]; GLS = [lathe('gls', prf, m_cam6, kcam, 72)]; GLS[0].data.shade_smooth()
m_prl, n, o = newmat('prl'); n.set(o, 0, n('ShaderNodeMixShader', i0=.62, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=(1, 1, 1, 1), Strength=.95).outputs[0]).outputs[0])
def parla(az0, az1, e0, e1): A_, E_ = np.linspace(0, 1, 12), np.linspace(0, 1, 16); V = [((KR+.012)*cs(e0+(e1-e0)*v)*sn(az0+(az1-az0)*(.5+(u-.5)*sn(pi*(.12+.76*v))**.6)), -(KR+.012)*cs(e0+(e1-e0)*v)*cs(az0+(az1-az0)*(.5+(u-.5)*sn(pi*(.12+.76*v))**.6)), KZc+(KR+.012)*sn(e0+(e1-e0)*v)) for v in E_ for u in A_]; return mesh('prl', V, [(i*12+j, i*12+j+1, (i+1)*12+j+1, (i+1)*12+j) for i in range(15) for j in range(11)], m_prl, kcam)
GLS += [parla(-1.12, -.92, .15, .85), parla(-.82, -.74, .62, .92), parla(1.02, 1.10, -.45, -.12)]
for q in GLS: q.visible_shadow = q.visible_diffuse = q.visible_glossy = False
cmd_ = bpy.data.collections.new('camdisi'); cmd_.objects.link(GLS[0]); cmd_.collection_objects[0].light_linking.link_state = 'EXCLUDE'      # genis isiklarin camdaki bulanik yansimasi yuzleri lekeliyordu
for o_ in [q for q in bpy.data.objects if q.type == 'LIGHT']: o_.light_linking.receiver_collection = cmd_
m_prn = pbr('prn', '#e0a94a', .28, Metallic=.85, Emission_Color='#c98a2e', Emission_Strength=.10); a = np.linspace(0, TAU, 60, False); KTB = [tube('ktb', np.c_[.71*np.cos(a), .71*np.sin(a), np.full(60, z)], .070, m_prn, kr6, True) for z in (.09, .21, .33)]+[lathe('ktc', [(0, 0), (.60, 0), (.70, .03), (.70, .42), (.60, .46), (0, .46)], m_prn, kr6, 60)]
KKR = [lathe('kkr', [(0, .90), (.30, .885), (.60, .82), (.80, .72), (.875, .64), (.80, .52), (.60, .42), (0, .42)], m_snow, kr6, 60)]; KKR[0].data.shade_smooth()
def kure(P, rot=(0, 0, 0), sc=1., dz=0., kar_=1., camv=True, ydon=0.):
    kr6.location = P; kr6.rotation_euler = rot; kr6.scale = (sc,)*3 if not hasattr(sc, '__len__') else sc; kcam.location = (0, 0, dz); kcam.rotation_euler = (0, 0, ydon); show(KTB, True); show(GLS, camv); show(KKR, kar_ > .02); KKR[0].scale = (.55+.45*kar_, .55+.45*kar_, kar_); KKR[0].location = (0, 0, .42*(1-kar_)); return Matrix.Translation(P) @ kr6.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*kr6.scale, 1))
def ickar(f, M, oran=.6, hiz=1., gir=0., boy=1., sab=0.):     # kurenin icinde yagan kar; gir: girdap
    KAR.hide_render = False; B_ = np.array([2.5, 2.5, 2.4]); P = kr*B_+np.stack([.10*np.sin(f*.06+kp), .10*np.cos(f*.05+kp), -.016*hiz*f*(.6+.8*kr[:, 0])], 1); P = P % B_-B_/2; r = np.hypot(P[:, 0], P[:, 1]); a = gir*(1.6-.5*r)+0*P[:, 0]; P = np.stack([P[:, 0]*np.cos(a)-P[:, 1]*np.sin(a), P[:, 0]*np.sin(a)+P[:, 1]*np.cos(a), P[:, 2]], 1); d = np.linalg.norm(P, axis=1); s = ksz*boy*(np.arange(NK) < oran*NK)*np.clip((KR-.06-d)/.12, 0, 1)*(P[:, 2] > -.86); V = (P[:, None]+KV[None]*s[:, None, None]).reshape(-1, 3)+np.array([0, 0, KZc]); m = np.array(M); KAR.data.vertices.foreach_set('co', (V @ m[:3, :3].T+m[:3, 3]).astype(np.float32).ravel()); KAR.data.update()
# parasut (robotun atkisi gibi yesil-krem)
prs = empty('prs'); m_prs, n, o = newmat('prsm'); g = n('ShaderNodeSeparateXYZ', i0=n('ShaderNodeTexCoord').outputs[3]); an = n.math('MULTIPLY', n.math('ARCTAN2', g.outputs[1], g.outputs[0]), 5.); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, n('ShaderNodeMapRange', i0=n.math('SINE', an), i1=-.08, i2=.08).outputs[0]); n.set(mx, 6, lin('#1fa36b')); n.set(mx, 7, lin('#fff3dc')); b = n('ShaderNodeBsdfPrincipled', Roughness=.8, i0=mx.outputs[2]); n.set(b, 'Emission Color', mx.outputs[2]); n.set(b, 'Emission Strength', .12); n.set(o, 0, b.outputs[0])
U_, A_ = np.linspace(.02, 1, 18), np.linspace(0, TAU, 80, False); PRS = [mesh('prsg', [(2.1*sn(u*1.45)*cs(a)*(1+.03*cs(a*10)*u**3), 2.1*sn(u*1.45)*sn(a)*(1+.03*cs(a*10)*u**3), 1.55*cs(u*1.45)-.10*u**3*cs(a*10)) for u in U_ for a in A_], [(i*80+j, (i+1)*80+j, (i+1)*80+(j+1) % 80, i*80+(j+1) % 80) for i in range(17) for j in range(80)], m_prs, prs)]; m_ipl = pbr('ipl', '#f5e6c8', .8); PRS += [tube('ipl', [(2.02*cs(a), 2.02*sn(a), .10), (.30*cs(a), .30*sn(a), -2.55)], .014, m_ipl, prs) for a in np.linspace(.3, TAU+.3, 8, False)]
# araba
arb = empty('arb'); m_ahs = dokm = pbr('ahs', '#c4813f', .7); m_kir = pbr('kir', '#e8453c', .4, Coat_Weight=.5); q8 = lambda h: (lambda v: v/((np.abs(v)**9).sum(1, keepdims=True)**(1/9))*np.array(h)); ARB = [sphere('arg', 1, m_ahs, arb, (0, 0, .56), 40, noise=q8((1.12, 1.20, .075))), *[sphere('ark6', 1, m_kir, arb, (s_*1.10, 0, .68), 32, noise=q8((.06, 1.24, .13))) for s_ in (-1, 1)], *[sphere('ark6', 1, m_kir, arb, (0, s_*1.20, .68), 32, noise=q8((1.12, .06, .13))) for s_ in (-1, 1)]]; TKR = []
for x in (-1, 1):
    for y in (-1, 1):
        e = empty('tkr', arb); e.location = (x*1.24, y*.76, .44); TKR.append(e); ARB += [tube('tkl', np.c_[0*a_[:1].repeat(40), .40*np.cos(np.linspace(0, TAU, 40, False)), .40*np.sin(np.linspace(0, TAU, 40, False))], .065, m_kir, e, True), sphere('tkg', .09, m_prn, e, (x*.03, 0, 0), 20)]+[tube('tki', [(0, .37*cs(q), .37*sn(q)), (0, -.37*cs(q), -.37*sn(q))], .030, m_ahs, e) for q in (0, pi/3, 2*pi/3)]
def araba(P, yol, sars=0.): show(ARB, True); arb.location = P; arb.rotation_euler = (.02*sars, .02*sars, 0); [setattr(e, 'rotation_euler', (yol/.45, 0, 0)) for e in TKR]
# ayinin puantiyeli donu, dili; gunes gozlugu; ter ve su damlalari
m_don, n, o = newmat('don6'); tc = n('ShaderNodeTexCoord').outputs[3]; vo = n('ShaderNodeTexVoronoi', Vector=tc, Scale=2.7, Randomness=.35); s = n('ShaderNodeSeparateXYZ', i0=tc); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, n('ShaderNodeMapRange', i0=vo.outputs[0], i1=.31, i2=.29).outputs[0]); n.set(mx, 6, lin('#fff4e2')); n.set(mx, 7, lin('#f0384a')); m2 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(m2, 0, n.math('ADD', n('ShaderNodeMapRange', i0=s.outputs[2], i1=1.33, i2=1.35).outputs[0], n('ShaderNodeMapRange', i0=s.outputs[2], i1=.52, i2=.50).outputs[0])); n.set(m2, 6, mx.outputs[2]); n.set(m2, 7, lin('#f0384a')); b = n('ShaderNodeBsdfPrincipled', Roughness=.85, i0=m2.outputs[2]); n.set(b, 'Sheen Weight', .4); n.set(o, 0, b.outputs[0])
def donf(P): x = np.abs(P[..., 0]); Q = np.stack([x, P[..., 1], P[..., 2]], -1); d = smin(ell(P, (0, 0, 1.20), (1.17, 1.05, 1.30)), cone(Q, (.55, -.12, .75), (.60, -.18, .35), .62, .62), .15)-.10+.018*np.sin(np.arctan2(P[..., 1], P[..., 0])*22)*np.exp(-((P[..., 2]-1.38)/.10)**2); return smin(-smin(-d, -(np.abs(P[..., 2]-.92)-.52), .03), 9+0*d, .01)
DON = [sdf('don', donf, (-1.6, -1.5, .2), (1.6, 1.5, 1.65), .035, m_don, ayi)]; DIL = [sphere('dil', 1, pbr('dil', '#ff7f96', .35, Coat_Weight=.5), ayi, (0, -1.10, 2.42), 28, (.105, .045, .20))]
GZL = [q for k in (-1, 1) for q in [sphere('gzl', 1, m_eyeb, hd_, tuple(sdir(k*.36, .20+.22*k*.75, .425)), 32, (.125, .035, .095))]]; GZL.append(tube('gzk', [tuple(sdir(k*.36*t, .20+.22*k*.75*t, .435)) for k, t in ((-1, .7), (-1, .3), (1, .3), (1, .7))], .014, m_coal, hd_))
for q, k in zip(GZL, (-1, 1)): q.rotation_euler = (-.2, -.35, k*.36)
m_ter = pbr('ter', '#a8dcff', .06, Coat_Weight=1., Emission_Color='#7fc4ff', Emission_Strength=.22); TER = [sphere('ter', 1, m_ter, None, seg=20, noise=lambda v: np.c_[v[:, 0]*(1-.35*np.maximum(v[:, 2], 0)), v[:, 1]*(1-.35*np.maximum(v[:, 2], 0)), v[:, 2]*(1+.55*np.maximum(v[:, 2], 0))]) for _ in range(30)]
SCR = [sphere('scr6', 1, m_snow, None, seg=12) for _ in range(26)]
def damla(i, P, r, uz=1.): TER[i].hide_render = r < .003; TER[i].location = P; TER[i].scale = (r, r, r*uz)
def sicra(L, f, f0, P, n=14, v=.10, r=.05, g=.008, dur=22, i0=0):      # parcacik sicramasi
    for i in range(n):
        t = f-f0; a = i*2.4; h = .55+.45*sn(i*5.1); q = L[i0+i]; ok = 0 < t < dur; q.hide_render = not ok
        if ok: z = v*1.5*h*t-g*t*t*.5; q.location = Vector(P)+Vector((v*cs(a)*t*(.4+.6*h), v*sn(a)*t*(.4+.6*h), max(-.02, z))); s_ = r*(.6+.6*abs(sn(i*3.3)))*min(1, (dur-t)/6); q.scale = (s_,)*3
def nefes(f, f0, A, C, n=12, dur=22, sc=.7, renk='#ffd0b0', yay=.5, ara=1.6, son=999):    # yonlu nefes
    bhE.inputs[0].default_value = lin(renk)
    for i, q in enumerate(BHR[:n]):
        t = f-f0-i*ara; 
        if t > 0 and f0+i*ara+(t//dur)*dur > son: q.hide_render = True; continue
        u = (t/dur) % 1 if t > 0 else 0; q.hide_render = not 0 < u < 1; a = i*2.4; q.location = Vector(A).lerp(Vector(C), u**.8)+Vector((cs(a), .4*sn(a), sn(a)))*yay*u; s_ = sc*(.25+1.1*u)*min(1, u*6)*min(1, (1-u)*2.6); q.scale = (s_+.001,)*3
KTL = [sphere('ktl6', 1, m_snow, None, seg=24, noise=lambda v: v*(1+.07*pn(v*4, 6.))[:, None]) for _ in range(6)]
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
scn.cycles_curves.subdivisions = 1
for o in col.objects:
    if o.type == 'CURVES': o.visible_glossy = False
HEP = [o for o in col.objects if o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]; print('NESNE', len(HEP), 'cimen', NBL)

# ================================================================ KARDAN ADAM: erime orani u ile
SM6 = [((0, 0, .05), (1.02, .96, .13)), ((0, 0, .17), (.66, .62, .22)), ((0, -.04, .60), (.52, .50, .46))]
def Mb6(): return sm_.matrix_basis @ Matrix.LocRotScale(hd_.location, hd_.rotation_quaternion, hd_.scale)
def adam6(f, P, s=1., yaw=0., u=0., kusv=True, kk={}, sap=None, **k):
    S = [tuple(tuple(np.array(a)*(1-u)+np.array(b)*u) for a, b in zip(p, q)) for p, q in zip(SB, SM6)]; adam(f, P, s=s, yaw=yaw, burun=False, S=S, **{**dict(melt=.75*u), **k}); M = Mb6(); hs = hd_.scale[0]/1.68
    M_ = M @ Matrix.LocRotScale(Vector((-.216, .028, .299)), Matrix.Rotation(-.55, 3, 'Y').to_quaternion(), None); sht.location = M_.to_translation()+Vector(sap or (0, 0, 0)); sht.rotation_quaternion = M_.to_quaternion(); sht.scale = (.92*s**.75*hs**.7,)*3
    if kusv: q = M.to_quaternion(); Q = M @ Vector(sdir(.02, -.04, .385)); d = q @ Vector((0, -.055, -.155)); kd = dict(sc=.56*s*hs**.8, scarf=True, tilt=-.12); kd.update(kk); y2 = yaw+k.get('hr', (0, 0, 0))[2]; kuspose(Q+Vector((d.x*s, d.y*s, -.155*s*hs)), yaw=y2+kd.pop('yaw', 0.), **kd)
def gol(P, r, w=1.): wtr.hide_render = r < .05; wtr.location = Vector(P)+Vector((0, 0, .025)); wtr.scale = (r, r*.85*w, .022)
def isik6(m, lr=(0, 0, 0), e=1., kf=1., rim=1., p=0., pc=(1, .62, .26), pp=(0, 0, 0)):
    Z = dict(sabah=(1.95, (1, .80, .62), (6, -6, 6.), .05, '#b9b4ea', .36, 260, (1, .88, .80), 260, (1, .74, .55)), gun=(2.35, (1, .92, .78), (5.5, -6.5, 7.), .05, '#a9cdf5', .46, 230, (1, .95, .88), 260, (1, .92, .72)), aksam=(1.75, (1, .62, .40), (-6.5, -6, 3.6), .06, '#8f86c8', .40, 210, (1, .72, .60), 340, (1, .50, .42)), gece=(.80, (.62, .74, 1), (-6, -5, 8), .06, '#4663b8', .30, 170, (.66, .76, 1), 330, (.50, .85, 1)), yaz=(2.5, (1, .86, .58), (-5, -6.5, 7.), .05, '#d8dcc4', .46, 210, (1, .92, .74), 260, (1, .86, .55)))[m]
    env(Z[0]*e, *Z[1:5], Z[5], Z[6]*kf, Z[7], Z[8]*rim, Z[9], lr, p=p, pc=pc, pp=pp)
    for l_, v in ((corap.plo, p), (corap.pl2o, 0)): l_.hide_render = v <= 0
def dunya(f, B, gok_, cam6=None, bos=(), gizle=()):
    zemin6(f, B); cicek(f, B, bos); cam_yesil(min(1, max(0, B if cam6 is None else cam6))); show(PINE, True); gok_.hide_render = False; show([PINE[k] for k in gizle], False)
def avuc(P, sc=2.2, rot=(0, 0, 0)): show(AVC, True); avc.location = P; avc.rotation_euler = rot; avc.scale = (sc,)*3
def ayi6(f, P, don=True, dil=False, **k): W_ = ayii(f, P, **{**dict(iglolu=False), **k}); show(DON, don); show(DIL, dil); return W_

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sicacik6_plan.py')).read())
def calistir(pose):       # atolye.py ile ayni ayarlar ve kare kilidi
    out, fr = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 270; or_ = int(sys.argv[4]) if len(sys.argv) > 4 else 3; os.makedirs(out, exist_ok=True); fs = []
    for p in fr.split(','):
        st_ = 1
        if ':' in p: p, st_ = p.split(':'); st_ = int(st_)
        a, *b = p.split('-'); fs += range(int(a), int(b[0] if b else a)+1, st_)
    r = scn.render; r.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = or_; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transmission_bounces = 1; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_light_tree = False
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('IPLIK', '1')); r.use_persistent_data = True; r.resolution_x = W; r.resolution_y = W*16//9; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'
    import resource
    for f in fs:
        p = os.path.join(out, f'{f:04d}.exr')
        if os.path.exists(p): continue
        try: os.close(os.open(p+'.k', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        t = time.time(); pose(f); t1 = time.time()-t; r.filepath = os.path.join(out, f'gecici_{f:04d}.exr'); bpy.ops.render.render(write_still=True); os.replace(r.filepath, p); os.remove(p+'.k'); print('KARE', f, round(time.time()-t, 1), 'poz', round(t1, 2), 'MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, flush=True)
if __name__ == '__main__': cam.clip_end = 700; calistir(pose)
