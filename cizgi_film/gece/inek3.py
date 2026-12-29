"""INEK VE UCAN DAIRE 3: "Ehliyet" (final) - uzayli cayirda uyuklarken inek daireye oturur; bu kez kacirilan uzaylidir. Gezinti, uzay trafik kontrolu, ayni sakinlikte bir uzay inegi, yenen ehliyet; ve inegin tek goz kirpmasi.
Planlar: 1 uzayli uyur, inek daireye HOP oturur, kubbe basina migfer olur (1-52) | 2 toynak kola basar (-104) | 3 kalkis, isin uzayliyi aninda ceker (-168) | 4 ucus: inek sakin, uzayli kenarda korkar -> sever, kus kaptan (-228)
5 ayin onunde takla (-278) | 6 kocaman daire onlerini keser, kapagi acilir (-340) | 7 iki inek bakisir, ehliyet uzatilir, inek yer (-420) | 8 uzayli iki cigneme arasinda kameraya bakar (-466) | 9 cayirda hep birlikte; uzayli uyur, inek goz kirpar (-588)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inek1 as _i1
from inek2 import *
from inek1 import _z, _ag
from mathutils import Euler
from inek2 import _on, _gazm, _yy, _yk
KARE = 588
KESME = (52, 104, 168, 228, 278, 340, 420, 466)
POZ = [(1, 1.), (228, 1.), (229, .94), (278, .94), (279, 1.)]
KAPAK = 200
for _o in (CIM, CIM2): [bpy.data.objects.remove(q) for q in tree(_o)[::-1]]
CIM3 = cimen('cim3', 5200, (-3.4, 3.4), (-4.6, 3.6), yer, '#3a9a4c', '#a4e05a', .19, .0135, lambda x, y: (((x-KONUM.x)/.8)**2+((y-KONUM.y)/.95)**2 < 1) | (np.abs(x-.05) > 1.05+.32*(y+4.6)))

# ================================================================ uzay inegi (ayni model, baska renk) + kocaman gemi
def _renk(ad, h):
    for n in [n for m in bpy.data.materials if m.name.split('.')[0] == ad for n in m.node_tree.nodes]:
        if n.type == 'BSDF_PRINCIPLED': n.inputs['Base Color'].default_value = lin(h); n.inputs['Emission Color'].default_value = lin(h)
_es = (_i1.KREM, _i1.KARAMEL, _i1.PEMBE, IRIS['kahve']); _i1.KREM, _i1.KARAMEL, _i1.PEMBE = '#d3dcff', '#5b52d6', '#8fe6dc'; IRIS['kahve'] = IRIS['mor']; I2 = Inek('uzi'); _i1.KREM, _i1.KARAMEL, _i1.PEMBE, IRIS['kahve'] = _es
for a, h in (('uzikl', '#a9b4f2'), ('uzibz', '#5fe0d0'), ('uzipr', '#3f37a8'), ('uzitsm', '#ffc22e'), ('uzibur', '#2f8f98'), ('uzikkas', '#3f37a8')):
    _renk(a, h)
_c = I2.cen.data.attributes['col']; _c.data.foreach_set('color', np.tile(np.r_[rgb('#6fd2c8'), 1.], len(_c.data)).astype(np.float32))
for k in (-1, 1): sphere('uzamp', .062, glow('uzampm', '#fff07a', 1.4), I2.k.ic, (k*.235, 0, 1.15), 18)
S_G, S_I = 2.7, 1.32      # gemi ve uzay inegi olcekleri
AG = empty('anagemi'); _mor = pbr('agm', '#5a48d8', .28, Metallic=.15, Coat_Weight=.8, Emission_Color='#5a48d8', Emission_Strength=.07); AML = [glow('agl%d' % i, c, 1.5) for i, c in enumerate(('#ff8fb0', '#7fe8ff'))]; _n = 0
for q in list(D.govde.children):
    b = q.name.split('.')[0]
    if b in ('ust', 'alt', 'serit', 'taban', 'yaka', 'agz', 'ampul', 'mercek'):
        z = kopya(q, AG)
        if b in ('ust', 'alt'): z.material_slots[0].link = 'OBJECT'; z.material_slots[0].material = _mor
        if b == 'ampul': z.material_slots[0].link = 'OBJECT'; z.material_slots[0].material = AML[_n % 2]; _n += 1
AGK = empty('agkapak', AG); AGK.location = (0, .60, .16); _q = halfsphere('agkub', .62, pbr('agkm', '#fff0cf', .30, Coat_Weight=.6), AGK); _q.location = (0, -.60, 0); _q.scale = (1, 1, 1.62)
for k in (-1, 1): sphere('agpen', .085, pbr('agpm', '#2a2357', .15, Coat_Weight=1.), AGK, (k*.20, -.60-.515, .42), 24, (1, .30, 1)).rotation_euler = (-.42, 0, k*.36)
# migfer: dairenin kubbesi inegin basinda
MIG = empty('migfer', I.k.ic); MIG.location = (0, .03, .46); _q = kopya(D.cm, MIG); _q.location = (0, 0, 0); _q.scale = (1.06, 1.06, 1.80); donel('migh', [(.505, -.02), (.545, -.02), (.55, .0), (.545, .02), (.505, .02)], pbr('mighm', '#fff0cf', .35, Coat_Weight=.5), MIG, 48)
KUB3 = empty('kub3'); _q = kopya(D.cm, KUB3); _q.location = (0, 0, 0)      # havada ucan kubbe
KOL3 = empty('kol3', D.govde); KOL3.location = (.36, -.56, .10); tube('k3c', [(0, 0, 0), (0, 0, .12), (0, 0, .24)], .022, metal('k3m', '#dfe4f0', .25), KOL3); sphere('k3t', .066, pbr('k3k', '#ffcf30', .25, Coat_Weight=.8, Emission_Color='#ffcf30', Emission_Strength=.12), KOL3, (0, 0, .26), 20)
BAL = sphere('balon', .12, _gazm('balm', '#e4f6ff', .42), None, seg=24); BAL.visible_shadow = False
# ehliyet karti: inek resmi + toynak izi (yazi yok)
KART = empty('kart'); blok('krg', (0, 0, 0), (.25, .012, .16), pbr('krm', '#fff6dc', .5), KART, .03); blok('krc', (0, -.004, .115), (.235, .012, .028), pbr('krm2', '#ffb02e', .5), KART, .01); blok('krf', (-.115, -.006, -.025), (.095, .012, .10), pbr('krm3', '#8fd8ff', .5), KART, .015)
for m_, r_, p_, s_ in (('#fff1da', .062, (-.115, -.018, -.010), (1, .2, 1.05)), ('#ff9fa6', .045, (-.115, -.026, -.055), (1.35, .2, .75)), ('#b8622e', .024, (-.140, -.026, .012), (1, .2, 1.1)), ('#1a1220', .011, (-.140, -.032, .010), (1, .3, 1)), ('#1a1220', .011, (-.092, -.030, .010), (1, .3, 1)), ('#b8622e', .024, (-.190, -.018, .022), (1.4, .2, .7)), ('#fff1da', .024, (-.040, -.018, .022), (1.4, .2, .7))): sphere('krs', r_, pbr('krs'+m_, m_, .6), KART, p_, 14, s_)
for k in (-1, 1): sphere('kri', .040, pbr('krim', '#7a5cf0', .6), KART, (.105+k*.032, -.014, -.030), 16, (.62, .2, 1.25))

DIR3 = Vector((-.72, 1.15, 0))      # kus diregi solda: inegin arkasinda kalmasin
def mat_(p, r, s=1.): return Matrix.LocRotScale(Vector(p), Euler(r), Vector((s, s, s)))
def _oturt(K, eski, yeni): K.root.rotation_euler = yeni.to_euler(); K.root.location = yeni.to_translation(); K.root.scale = yeni.to_scale(); K.M = yeni @ eski.inverted() @ K.M
def inek_bin(yaw=0., migfer=True, **k):
    """inek dairenin ustunde oturur; dairenin yatisina uyar"""
    I.pose((0, 0, 0), yaw=yaw, **k); _oturt(I, mat_((0, 0, 0), (0, 0, yaw)), D.M @ mat_((0, .30, .125), (0, 0, yaw))); show(tree(MIG)[1:], migfer); show(tree(D.kub)[1:], False)
def ana_gemi(pos, kapak=0., yaw=0., f=0, **k):
    """kocaman gemi + uzerinde uzay inegi (kapak 0 kapali: inek gorunmez)"""
    show(tree(AG)[1:], True); AG.location = pos; AG.rotation_euler = (0, 0, yaw); AG.scale = (S_G,)*3; AGK.rotation_euler = (-1.75*kapak, 0, 0); [setglow(m, 1.35+.45*sn(f*.20+i*pi)) for i, m in enumerate(AML)]
    I2.pose((0, 0, 0), yaw=0, **k); _oturt(I2, mat_((0, 0, 0), (0, 0, 0)), mat_(pos, (0, 0, yaw)) @ mat_((0, -.10, .13*S_G), (0, 0, 0), S_I)); show(tree(I2.root)[1:], True) if kapak > .01 else show(tree(I2.root)[1:], False)
    if kapak > .01: show([I2.k.ag, I2.k.mo, I2.k.di, I2.k.ds, I2.k.du]+tree(I2.sap)[1:], False); show([I2.k.lid[-1], I2.k.lid[1]], True); show([I2.k.lidb[-1], I2.k.lidb[1]], True); show([I2.k.cg[-1], I2.k.cg[1]], k.get('lid', 0) > .9); show(I2.k.hl, k.get('lid', 0) < .45); show([I2.ici], k.get('ca', 0) > .15)
def toynak(p, w=1.):
    """sag on toynak dunya noktasina (w: 0 yerinde, 1 hedefte)"""
    t0 = Vector((.40, -1.0, .13)); t = t0.lerp(I.root.matrix_basis.inverted() @ Vector(p), w); a = Vector((.38, -.62, .40)); settube(I.bc[1], bez([a, a.lerp(t, .35)+Vector((0, -.05*w, .04+.10*w)), a.lerp(t, .75)+Vector((0, -.05*w, .10*w)), t], 10), np.linspace(.20, .125, 10)); I.tn[1].location = t+Vector((0, -.03, -.02)); I.tn[1].rotation_euler = (.9-.5*w, 0, 0)
def disari(ic=False):
    """uzayli dairenin disinda (dunya uzayi) ya da daire uzayinda"""
    U.root.parent = D.govde if ic else None; show([U.bt[-1], U.bt[1], U.ay[-1], U.ay[1]], True)
def kus_tepe(egy=0., **k):      # kus migferin tepesinde: kaptan
    M = I.root.matrix_basis.to_3x3().normalized(); p = I.M @ Vector((0, .03, .46+.495*1.80+.01)); KU.root.scale = (1.15,)*3; kus(p, sc=1.15, **k); KU.root.rotation_euler = (0, egy, k.get('yaw', 0))
def bulutlar(g, z, hiz=.09, y=(7., 11., 9.)):
    for i, (o, x0, dz, y_) in enumerate(zip(BUL, (-1.5, 3.2), (-1.0, 2.2), y)): o.location = (((x0-hiz*g*(1+.3*i)+5.5) % 11.)-5.5, y_, z+dz)
def ay_koy(x, z, s): AY.location = (x, 105, z); AY.scale = (s,)*3; setglow(AY.data.materials[0], .85)
def balon(p, r): show([BAL], r > .02); BAL.location = p; BAL.scale = (r/.12,)*3

def pose(f):
    goster_(); sh = 1+sum(f > c for c in KESME); g = f-((0,)+KESME)[sh-1]; goky = 4 <= sh <= 8; isik1(); show(YL, True); TZ(f, -99); IZ(f, -99); ter(f, 0); tutam((0, 0, -9), sc=0.); cicek((0, 0, -9), sc=0.); show(HAL+GTP, False); sisir(0.); I.ici.scale = (.95, .86, .30); I.ici.location = (0, -.25, .215); gozyasi(f, 0); show([_on], sh != 2); show(tree(KUSB)[1:], True); yakit(1.); show(tree(GOS)[1:], False); show(tree(KOS)[1:], False); show(BUL, goky); AY.location = (34, 105, 50); AY.scale = (1, 1, 1); setglow(AY.data.materials[0], 1.15)
    U.root.parent = D.govde; D.pose(INIS, f=f, mercek=0); Isin_.pose(f, (0, 0, 0), 0.); show(tree(MIG)[1:]+tree(KUB3)[1:]+tree(KART)[1:], False); show(tree(D.kub)[1:], True); show([D.kp.children[0], D.kp.children[1]], False); balon((0, 0, 0), 0); TS.location = (1.50, .55, .10); TS.rotation_euler = (0, 0, 0); KOL3.rotation_euler = (.55, .10, 0); show(tree(AG)[1:]+tree(I2.root)[1:], False)
    ne = .012*sn(f*.15); ik = dict(lid=max(.42, kirp(f, 40, 66, 128, 206, 326, 384, 484, 520, n=3.5)), kasy=.1, mutlu=False); G = gevis(f); KM = dict(yaw=-.1, lid=kirp(f, 30, 90, 150, 220, 300, 372, 500)); DK.location = DIR3; DK.rotation_euler = (0, 0, 0)
    if goky: gizle(CIM3, DK, TS, _z, *_ag)
    else: abocek(f)
    if sh == 1:      # uzayli uyur; inek hop diye daireye oturur; kubbe firlar, inegin basina migfer olur
        b0 = 13; t = ur(g, 1, b0); D.pose(INIS+Vector((0, 0, -.07*yum(g, b0, b0+3))), egy=yay(g, b0, .06, .7, .13), f=f, ez=yay(g, b0, -.16, .8, .15)-.05*(g >= b0), mercek=0); otur = g >= b0; kk = ur(g, b0, b0+17); mig = g >= b0+17; uc = .8*(1-t)+yay(g, b0, .35, .7, .15)*(g >= b0)
        if not otur: C = Vector((-1.02, .9, 0)).lerp(D.M @ Vector((0, .30, .125)), t); C.z = .35*(1-t)+D.M.to_translation().z*t+4*.42*t*(1-t)+.13*t; I.pose(C, yaw=.6*(1-t), kalk=.42*(1-t), ez=.08*sn(pi*t), hyaw=-.3*(1-t), uc=uc, sapt=f, **ik, **G)
        else: inek_bin(0., mig, ez=ne+yay(g, b0, -.12, .8, .14)+yay(g, b0+17, -.03, .9, .2), hyaw=-.12-.25*yum(g, 36, 46), uc=max(-.2, uc), sapt=f*.4, gx=-.8*yum(g, 38, 44), gz=-.4*yum(g, 38, 44), **ik, **G)
        show(tree(D.kub)[1:], g < b0); show(tree(KUB3)[1:], b0 <= g < b0+17)
        if otur and not mig: a = D.M @ Vector((0, 0, .5)); b = I.M @ Vector((0, .03, .46)); p = Vector(a).lerp(b, kk); p.z += 4*1.55*kk*(1-kk); KUB3.location = p; KUB3.rotation_euler = (0, TAU*kk, 0)
        u = yum(g, b0, b0+2); wk = yum(g, 40, 43); r = .10*(.55+.45*sn(g*.24-1.)); disari(); Up = Vector((-.37, -1.42, .06+.10*max(0, 1-((g-b0-4)/4)**2)*(g > b0))); uzayli(None, 0, pos=Up, icerde=False, yaw=.10, egil=-.20+.10*wk, yan=-.16*(1-wk), L=(-.27, -.12, .06+.02*sn(g*.24)), R=(.17, -.27, .20), FL=(-.13, -.34, .02), FR=(.15, -.36, .02), mo=.22+.10*sn(g*.24), mw=.7, mc=-.1, lid=1-.75*wk, mutlu=False, kasy=.2+.7*wk, gx=.9*yum(g, 44, 48), gz=.6*yum(g, 44, 48), gor=.70, at=.7*(1-wk), ab=.1*sn(g*.24), ez=.02*sn(g*.24)+yay(g, b0, -.10, .8, .2))
        if g < 40: balon(U.root.matrix_basis @ U.ic.matrix_basis @ Vector((.07, -.42-r*.55, .485)), max(.03, r))
        TZ(f, b0, (INIS.x, INIS.y-.1, 0), 1., 18); direk_kus(DIR3, gx=.4, gz=-.3, kasy=yum(g, b0, b0+3)*(1-yum(g, 30, 36)), kanat=.6*max(0, 1-abs(g-b0-3)/4), **KM); camera((.05, -8.0, 1.05), (.27, -.4, 1.36), 35.0, fst=5)
    elif sh == 2:    # inek yakin: kola bakar, toynagiyla basar; isiklar yanar
        bs = yum(g, 26, 33); ac = yum(g, 33, 37); D.pose(INIS+Vector((0, 0, -.07+.10*yum(g, 40, 52)))+Vector((.012*sn(g*2.4), 0, .012*sn(g*2.9)))*ac, egy=.02*sn(g*1.7)*ac, f=f, mercek=ac); sondur(.25+.75*ac); KOL3.rotation_euler = (.55-1.0*bs*0+.75*bs, .10, 0); show(tree(MIG)[1:], True)
        inek_bin(0., True, ez=ne+yay(g, 34, .03), hyaw=-.10+.22*yum(g, 8, 16)*(1-yum(g, 38, 46)), heg=.16*yum(g, 8, 16)*(1-yum(g, 38, 46)), hyan=.05*yum(g, 8, 16)*(1-yum(g, 38, 46)), gx=.55*yum(g, 7, 12)*(1-yum(g, 38, 44)), gz=-.8*yum(g, 7, 12)*(1-yum(g, 38, 44)), sapt=f*.4, **ik, **gevis(f, 1-.8*yum(g, 10, 16)+.8*yum(g, 40, 46))); a = KOL3.rotation_euler.x; top = D.M @ (Vector(KOL3.location)+Vector((.02, -.26*sn(a), .26*cs(a)+.13))); up = yum(g, 16, 25)
        toynak(Vector(top)+Vector((0, 0, .22*(1-yum(g, 26, 31)))), up); gizle(TS, U.root, DK, KU.root, *_ag); camera((.25, -6.6, 1.05), (INIS.x+.05, -.6, 1.10), 25.5-1.*yum(g, 1, 52), fst=4)
    elif sh == 3:    # kalkar; uzayli 'hey!'; isin: hop!
        z = 1.72*yum(g, 1, 26); P = Vector((INIS.x-.52*yum(g, 6, 30), INIS.y+.1, INIS.z+z))+Vector((.05*sn(g*.35), 0, .04*sn(g*.5))); D.pose(P, egy=.10*sn(g*.33)*(1-.5*yum(g, 24, 34)), f=f, mercek=1); inek_bin(0., True, ez=ne, hyaw=-.12, gx=-.2, gz=-.3, uc=.12+.1*sn(g*.6), sapt=f*.4, **ik, **G); toynak(D.M @ (Vector(KOL3.location)+Vector((.02, -.25, .24))), 1.); KOL3.rotation_euler = (1.3, .1, 0)
        b = yum(g, 26, 32); Y = Vector((.16, -.95, .0)); Isin_.pose(f, (Y.x, Y.y+.15, 0), .8*(1-yum(g, 54, 60)), b, r=.85); k = yum(g, 2, 22); c = ur(g, 36, 46); hh = c*c; hop = abs(sn(g*.42))*.16*(g < 32); U0 = Vector((-.85, -1.15, .02)).lerp(Y, yum(g, 6, 26)); alt_ = D.M @ Vector((0, -.12, -1.33)); p = U0+Vector((0, 0, hop)) if g < 36 else Y.lerp(alt_, hh)+Vector((0, 0, .10*sn((g-46)*.6)*math.exp(-(g-46)*.12) if g > 46 else 0)); s_ = yum(g, 32, 36)
        disari(); dn = max(0, g-36)*.10; uzayli(None, 0, pos=p, icerde=False, yaw=.55*(1-yum(g, 24, 32))*yum(g, 4, 9), yan=.10*sn(g*.42)*(1-s_)+.35*sn(dn*2.2)*s_, L=(-.36, -.16, .62+.10*sn(g*1.1)), R=(.36, -.16, .62-.10*sn(g*1.1)), FL=(-.12, -.05, .02) if g < 36 else (-.16, -.10+.08*sn(g*1.2), -.02), FR=(.12, -.05, .02) if g < 36 else (.16, -.10-.08*sn(g*1.2), -.02), mo=k_(g, (1, .9), (30, .7), (34, .35), (38, 1.2)), mc=-.5, dis=.6, kas=1.0*s_-.4*(1-s_), kasy=1., gx=.25*(1-s_), gz=k_(g, (1, .8), (32, .9), (40, .1)), gor=.76-.22*s_, pup=.5-.18*s_, ab=.5*sn(g*1.2), ez=.05*sn(g*.84)*(g < 32)+(.22*math.exp(-abs(g-39)*.25) if g > 33 else 0), lid=kirp(g, 13))
        if g < 27: ab_ = 1
        IZ(f, KESME[1]+2, (INIS.x, INIS.y-.05, .05), 1.1, 20); direk_kus(DIR3, gx=-.1, gz=k_(g, (1, 0), (20, .8), (38, .8)), kasy=.8, **KM); gizle(TS); camera((.0, -9.4, 1.35), (.10, 0, 2.05), 34.8, fst=5)
    elif sh == 4:    # ucus: inek sakin; uzayli kenara yapismis -> gozunu acar -> bayilir. kus kaptan
        s_ = yum(g, 26, 34); P = Vector((-.22+.05*sn(g*.13), 0, 12.+.08*sn(g*.21))); D.pose(P, egx=.05*sn(g*.17), egy=.10*sn(g*.15), f=f, mercek=1); uc = .50+.16*sn(g*.9); inek_bin(.06, True, ez=ne, hyaw=-.10, gx=.2, uc=uc, sapt=f*.9, kuy=sn(f*.7), **ik, **G); toynak(D.M @ (Vector(KOL3.location)+Vector((.02, -.25, .24))), 1.); KOL3.rotation_euler = (1.3, .1, 0)
        disari(True); w = yum(g, 36, 44); uzayli(None, 0, pos=(.80, -.62, .06), icerde=False, yaw=-.10, yan=.16+.10*sn(g*.6)*(1-w)+.06*sn(g*.4)*w, L=Vector((-.30, -.10, .16)).lerp(Vector((-.36, -.16, .74+.05*sn(g*.9))), w), R=Vector((-.12, -.30, .20)).lerp(Vector((.36, -.16, .74-.05*sn(g*.9))), w), FL=(-.12, .02, .0), FR=(.14, .02+.10*sn(g*.8), .03), mo=k_(g, (1, .9), (22, .5), (30, .2), (38, .3), (44, 1.15)), mw=1., mc=k_(g, (1, -.8), (28, -.4), (40, 1)), dis=.8, kas=1.2*(1-s_), kasy=.8, lid=max(k_(g, (1, 1), (16, 1), (20, .1)), kirp(g, 30)), mutlu=False, gx=k_(g, (20, .2), (26, -.8), (34, -.7), (40, 0)), gz=k_(g, (20, -.8), (26, .2), (40, .2)), gor=.62+.18*w, pup=.4+.18*w, ab=-.7+.25*sn(g*1.3), at=.1, ez=ne+yay(g, 38, .06)); ter(f, 0)
        kus_tepe(yan=0, yaw=.0, gx=.0, gz=.1, kas=-.5, kanat=.12+.12*sn(g*1.6), lid=kirp(g, 24, 50)); bulutlar(g, 12.4, .13); gizle(AY); camera((.12, -7.4, 12.75), (.22, -.3, 13.17), 31.5, fst=5)
    elif sh == 5:    # ayin onunde takla: inek hic bozmaz
        ay_koy(0, 26.5, 2.35); t = g/50; w = yum(g, 13, 37); ln = -2.05+4.2*t; th = TAU*w; P = Vector((ln+1.05*sn(th), 3., 13.0+1.05*(1-cs(th))+.05*sn(g*.4))); D.pose(P, egy=-th+.08*sn(g*.3), f=f, mercek=1); inek_bin(.25, True, ez=ne, hyaw=-.15, uc=.45+.15*sn(g*.9), sapt=f*.9, kuy=sn(f*.7), **ik, **G); toynak(D.M @ (Vector(KOL3.location)+Vector((.02, -.25, .24))), 1.); KOL3.rotation_euler = (1.3, .1, 0)
        disari(True); uzayli(None, 0, pos=(.80, -.62, .06), icerde=False, yan=.10*sn(g*.4), L=(-.36, -.16, .74+.05*sn(g*.9)), R=(.36, -.16, .74-.05*sn(g*.9)), mo=1.1, mc=1, dis=.9, kasy=1., gor=.8, pup=.58, ab=-.6+.3*sn(g*1.3), lid=kirp(g, 8)); kus_tepe(egy=-th, yaw=0, kas=-.5, kanat=.3+.3*sn(g*1.6)); bulutlar(g*.4, 11.2, .05); camera((0, -10.5, 12.3), (0, 3, 14.25), 26.5, fst=6)
    elif sh == 6:    # kocaman gemi onlerini keser; kapak acilir
        dr = yum(g, 6, 18); P = Vector((.46-1.6*(1-yum(g, 1, 14)), -.2, 11.95+.04*sn(g*.2))); D.pose(P, egy=.14*(1-dr)-.16*math.exp(-abs(g-15)*.2)+.02*sn(g*.2), f=f, mercek=1-.5*dr); kb = yum(g, 40, 54); Q = Vector((-.95, 5.0, k_(g, (4, 20.2), (26, 13.45))+.05*sn(g*.15))); bk = yum(g, 20, 30); inek_bin(.0, True, ez=ne, hyaw=-.05-.35*bk, gx=-.8*bk, gz=.4*bk, uc=.4*(1-dr)+.1*yay(g, 12, 1., .6, .12), sapt=f*.5, **ik, **G); toynak(D.M @ (Vector(KOL3.location)+Vector((.02, -.25, .24))), 1.); KOL3.rotation_euler = (1.3-.7*dr, .1, 0)
        disari(True); c = yum(g, 18, 26); uzayli(None, 0, pos=(.66, -.66, .04), icerde=False, yaw=-.55*bk*0-.2*c, L=Vector((-.36, -.16, .74)).lerp(Vector((-.12, -.32, .30)), yum(g, 10, 18)), R=Vector((.36, -.16, .74)).lerp(Vector((.12, -.32, .30)), yum(g, 10, 18)), mo=k_(g, (1, 1.), (12, .2), (24, .25), (30, .9), (40, .5)), mc=k_(g, (1, 1), (12, 0), (24, -.6)), kas=1.2*c, kasy=.4+.8*c, gx=-.85*c, gz=.75*c, gor=.80-.24*c, pup=.58-.2*c, ab=-.3*(1-dr)+.15*sn(g*.9)*c, yan=.04*sn(g*1.8)*c, ez=ne-.06*c, lid=kirp(g, 36)); ter(f, 0)
        ana_gemi(Q, kb, .10, f, ez=ne, hyaw=.12, gx=.3, gz=-.35, sapt=f*.4, lid=max(.42, kirp(g, 58, n=3)), kasy=.1, mutlu=False, **G); kus_tepe(yaw=.2*c, gx=-.7*c, gz=.6*c, kasy=.9*c, kanat=.2*(1-dr)); bulutlar(30, 11.4, .02); gizle(AY); camera((.1, -9.6, 12.2), (.02, 0, 13.62), 35.5, fst=6)
    elif sh == 7:    # iki inek burun buruna; kart uzar; inek yer
        ana_gemi((-1.72, .95, 11.62), 1., .72, f, ez=ne, hyaw=-.16, gx=.45, gz=-.15, sapt=f*.4, kasy=.1, mutlu=False, lid=max(.42, kirp(g, 16, 60, n=3.5)), heg=.05, **gevis(f, 1-.9*yum(g, 20, 26)+.9*yum(g, 52, 58))); D.pose((1.27, .25, 12.42), yaw=-.62, f=f, mercek=.4)
        ys = yum(g, 44, 49)*(1-yum(g, 54, 64)); ca = k_(g, (38, 0), (45, 1.15), (49, 1.15), (52, 0)); G2 = gevis(f, 1-yum(g, 36, 40)+yum(g, 56, 60)); G2['ca'] = max(ca, G2['ca']) if 36 < g < 54 else G2['ca']; inek_bin(-.10, True, ez=ne+yay(g, 51, .02), hyaw=.10, hp=(0, -.22*ys, .0), gx=-.45, gz=.10, sapt=f*.4, lid=max(.42, kirp(g, 16, 60, n=3.5)), kasy=.1, mutlu=False, **G2)
        cik = yum(g, 22, 34); a = I2.agiz((0, -.60, .19)); n_ = I2.agiz((0, -1.2, .19))-a; n_.normalize(); m_ = I.agiz((0, -.50, .19)); kp = a+n_*(.02+.30*cik); kp = kp.lerp(m_, yum(g, 46, 51)*.85); sc = (1.45 if g < 49 else max(0, 1.45*(1-(g-49)/4))) if g >= 20 else 0; show(tree(KART)[1:], sc > .03); KART.location = kp+Vector((0, -.06, 0)); KART.rotation_euler = (.0, .05*sn(g*.4), .18); KART.scale = (max(sc, .01)*max(.12, cik), max(sc, .01), max(sc, .01))
        disari(); e_ = yum(g, 53, 57); uzayli(None, 0, pos=(-.02, -1.42, 11.86), icerde=False, L=Vector((-.12, -.33, .30)).lerp(Vector((-.32, -.22, .66)), e_), R=Vector((.12, -.33, .30)).lerp(Vector((.32, -.22, .66)), e_), mo=k_(g, (20, .1), (26, .35), (36, .5), (50, .5), (54, 1.25)), mc=k_(g, (18, -.5), (28, .6), (46, .6), (52, -.5)), dis=.5, kas=.9*(1-yum(g, 24, 30))+1.1*e_, kasy=1., gx=k_(g, (1, -.9), (9, -.9), (12, .9), (18, .9), (22, -.8), (40, -.5), (47, .6), (56, .7)), gz=.6, gor=.72-.18*e_, pup=.5-.14*e_, lid=kirp(g, 10, 34), ez=ne+yay(g, 54, .10), ab=.25*sn(g*.8), at=.2*(1-e_))
        kus_tepe(yaw=.3, gx=-.6, gz=-.3, kasy=.7, lid=kirp(g, 28, 62)); bulutlar(10, 12.0, .02); gizle(AY); camera((.0, -9.2, 12.75), (-.06, -.6, 13.05), 35.5-1.*yum(g, 1, 60), fst=5)
    elif sh == 8:    # uzayli iki cigneme arasinda; kameraya bakar; pes eder, cigner
        G = gevis(f, 1.3); ana_gemi((-1.72, .95, 11.50), 1., .78, f, ez=ne, hyaw=.10, gx=.45, gz=-.3, sapt=f*.4, kasy=.1, mutlu=False, lid=.45, **G); D.pose((1.30, .25, 12.30), yaw=-.66, f=f, mercek=.4); inek_bin(-.12, True, ez=ne, hyaw=-.22, gx=-.45, gz=-.2, sapt=f*.4, **{**ik, 'lid': .45}, **G); c = yum(g, 32, 37); disari()
        uzayli(None, 0, pos=(-.02, -1.62, 12.16), icerde=False, yaw=.0, cx=G['cx']*c, L=(-.28, -.24, .20), R=(.28, -.24, .20), mo=k_(g, (1, .5), (10, .2), (26, .05), (32, .05))*(1-c)+c*(.13+.09*cs(f*CIG)), mw=.9, mc=k_(g, (1, -.5), (22, -.4), (34, .1), (44, .5)), kas=k_(g, (1, .8), (22, .5), (34, .2)), kasy=k_(g, (1, .9), (20, .5), (24, .2)), gx=k_(g, (1, -.9), (7, -.9), (10, .9), (16, .9), (20, 0)), gz=k_(g, (1, .3), (16, .3), (20, .0)), lid=max(k_(g, (18, 0), (24, .34), (34, .30)), kirp(g, 8.5, 26, 29)), gor=.76, at=.15+.45*yum(g, 18, 26)*(1-c), ab=.25*G['cx']*c, ez=ne-.05*yum(g, 21, 26)*(1-c)+.018*cs(f*CIG)*c, yan=.05*G['cx']*c)
        gizle(AY, KU.root); bulutlar(4, 13., .02); camera((.0, -7.6, 13.17), (.0, -1.5, 13.25), 18.9-1.1*yum(g, 14, 30), fst=2.6)
    else:            # cayir: hep birlikte. uzayli yaslanir, uyur; inek... goz kirpar
        G = gevis(f, 1.2); I.pose((-.92, .25, 0), yaw=.36, ez=ne+.008*cs(f*CIG), hyaw=-.36+.10*yum(g, 62, 74), gx=k_(g, (56, .1), (64, .7), (82, .7), (90, .0)), gz=k_(g, (56, 0), (64, -.6), (82, -.6), (90, 0)), sapt=f*.3, kuy=.7*sn(f*.15), hyan=.03*G['cx'], **{**ik, 'lid': max(.42, kirp(g, 14, 48, 78, n=3.5))}, **G); show(tree(MIG)[1:], False)
        w = max(0., min(1., yum(g, 97, 100)*(1-yum(g, 109, 113)))); k = I.k      # sag goz kirpma
        if w > .02: u = .42+.58*w; k.lid[1].rotation_euler = (-1.25+u*2.12, .10*(1-u), 0); k.lidb[1].rotation_euler = (pi+1.25-.75*u*.95, 0, 0); show([k.cg[1]], w > .85); [show([h], w < .3) for h in k.hl[2:]]; t = np.linspace(-1, 1, 13); r = k.gr; x = t*r*.86; z = (r*.42*(1-t*t)-r*.18); settube(k.cg[1], np.c_[x, -np.sqrt(np.maximum((r*1.08)**2-x*x-z*z, 1e-5)), z], r*.13*(1-.35*t*t))
        ana_gemi((0, 0, -30), 1., 0., f, ez=ne+.008*cs(f*CIG), hyaw=.34, hyan=.03*G['cx'], gx=0, sapt=f*.3, kuy=.7*sn(f*.15), kasy=.1, mutlu=False, lid=max(.42, kirp(g, 30, 78, n=3.5)), **G); M0 = mat_((0, 0, -30), (0, 0, 0)) @ mat_((0, -.10, .13*S_G), (0, 0, 0), S_I); _oturt(I2, M0, mat_((1.24, 1.40, 0), (0, 0, -.42), S_I)); AG.location = (-3.3, 15., float(yer(-3.3, 15.))+1.3); AG.rotation_euler = (0, 0, 0); AGK.rotation_euler = (0, 0, 0); D.pose((2.05, 4.6, float(yer(2.05, 4.6))+.33), f=f, kubbe=.78, mercek=0)
        c = yum(g, 6, 12)*(1-yum(g, 40, 46)); es = yum(g, 40, 45)*(1-yum(g, 54, 58)); uy = yum(g, 60, 72); r = .10*(.55+.45*sn((g-80)*.24-1.)); disari(); sol = yum(g, 58, 70); uzayli(None, 0, pos=(.10-.12*sol, -1.18, .05), icerde=False, yaw=.05, egil=-.14, yan=-.05-.20*sol+.03*G['cx']*c, cx=G['cx']*c, L=Vector((-.24, -.29, .24)).lerp(Vector((-.27, -.12, .08)), sol), R=Vector((.24, -.28, .22)).lerp(Vector((.12, -.26, .50)), es).lerp(Vector((.17, -.27, .20)), sol), FL=(-.13, -.34, .02), FR=(.15, -.36, .02), mo=c*(.13+.09*cs(f*CIG))+1.1*es+uy*(.20+.08*sn(g*.24)), mw=.9-.2*uy, mc=.6-.6*es-.5*uy, lid=max(k_(g, (1, .15), (38, .25), (44, .85), (54, .7), (60, .55), (70, 1.)), kirp(g, 18)), mutlu=False, kasy=.4+.6*es, kas=.2+.4*es, gx=k_(g, (10, -.6), (24, -.6), (30, .6), (38, .3)), gz=.3, gor=.82, pup=.56, at=.1+.6*uy, ab=.2*G['cx']*c, ez=ne+.018*cs(f*CIG)*c+.05*es+.02*sn(g*.24)*uy)
        if g > 78: balon(U.root.matrix_basis @ U.ic.matrix_basis @ Vector((.07, -.42-r*.55, .485)), max(.03, r)*yum(g, 78, 84))
        tutam(U.dunya(U.el[-1].location+Vector((0, -.05, 0))), (-.12, -.15, 1), .8*(1-yum(g, 50, 58))); gizle(TS, DK); p = I2.M @ Vector((0, .02, .985)); KU.root.scale = (1.15,)*3; kus(p, sc=1.15, yaw=-.1, yan=.07*G['cx'], gx=-.3, gz=-.5, lid=max(.3, kirp(g, 24), uy), ez=.04*cs(f*CIG)); camera((.05-.1*g/122, -8.6, 1.20), (.06, 0, 1.42-.06*yum(g, 60, 110)), 33.-2.4*yum(g, 58, 112), fst=5)
if __name__ == '__main__': calistir(pose)
