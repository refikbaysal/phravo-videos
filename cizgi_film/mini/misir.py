"""MISIR: altin tane kizgin tavada tutunamaz, PAT! kabarik sacli patlamis misir olur, saciyla poz verir"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
zemin('yer_', lambda x, y: .4*np.maximum(0, y-8)**2, pbr('yerm', '#5630d6', .9, Emission_Color='#5630d6', Emission_Strength=.40), (-14, 14), (-9, 17), (4, 70))     # dikissiz fon
Z0 = .30                                   # tava tabani
# ---- malzemeler
def _mis():
    m, n, o = newmat('mis'); s = n('ShaderNodeSeparateXYZ', i0=n('ShaderNodeTexCoord').outputs[3]); c = n.ramp(s.outputs[2], [(.24, '#fff0b8'), (.42, '#ffc21a'), (1., '#ffb40e')])
    b = n('ShaderNodeBsdfPrincipled', Roughness=.28, i0=c); n.set(b, 'Coat Weight', .7); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .05); n.set(o, 0, b.outputs[0]); return m, c.node.color_ramp.elements
M_MIS, _el = _mis(); _taban = [np.array(lin(q)) for q in ('#fff0b8', '#ffc21a', '#ffb40e')]; _kiz = [np.array(lin(q)) for q in ('#ffb27a', '#ff4a1e', '#f5281a')]
m_yan = pbr('mpuf', '#ffc21a', .35, Coat_Weight=.5); _yb = [q for q in m_yan.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'][0]
m_pop = dokulu('pop', '#ffe9b4', '#fffaf0', .8, 5., .3, .02, .2, 0, .03, .40)
# ---- misir tanesi
def tane(P): return smin(ell(P, (0, 0, .92), (.55, .46, .47)), ell(P, (0, 0, .50), (.37, .33, .34)), .18)
A = Karakter('mis', tane, (-.7, -.6, .05), (.7, .6, 1.5), .03, M_MIS, yuz=(0, .94), aral=.185, gr=.165, agz=.30, agw=.13, iris='kahve', kapak='#f0a010', kol=(.46, .66), bacak=(.17, .30), kolr=.045, elr=.09, ayr=.115, boy=1.4)
PUF = [A.tak(sphere('puf', .2, m_yan, None, (k*.37, -.27, .70), seg=32)) for k in (-1, 1)]
# ---- patlamis misir kabarigi: yaka (alt+yan) ve sac (ust)
def kabar(L):
    def fn(P):
        d = None
        for x, y, z, r in L: e = np.linalg.norm(P-np.array((x, y, z)), axis=-1)-r; d = e if d is None else smin(d, e, .05)
        return d+.010*np.sin(P[..., 0]*19)*np.sin(P[..., 1]*17+1)*np.sin(P[..., 2]*18+2)
    return fn
YAKA = A.tak(sdf('yaka', kabar([(-.52, .06, .98, .22), (.52, .06, .98, .22), (-.50, .0, .64, .24), (.50, .0, .64, .24), (-.32, -.10, .36, .22), (.32, -.10, .36, .22), (0, -.16, .30, .20), (0, .2, .6, .4)]), (-.85, -.5, .02), (.85, .7, 1.3), .03, m_pop), False)
SC = (0, .02, 1.22)
SAC = A.tak(sdf('sac', kabar([(-.40, .02, .06, .25), (.42, .02, .08, .24), (-.22, .0, .34, .28), (.24, .0, .36, .27), (.02, -.04, .45, .24), (0, -.14, .16, .24), (-.20, -.14, .12, .20), (.21, -.14, .13, .20), (0, .15, .1, .4)]), (-.75, -.5, -.4), (.75, .65, .9), .03, m_pop), False); SAC.location = SC
# ---- tava, ocak, alev
m_kir = pbr('tkir', '#e8202c', .25, Coat_Weight=.8); m_ic, _n, _o = newmat('tic'); _tb = _n('ShaderNodeBsdfPrincipled', Roughness=.5); _n.set(_o, 0, _tb.outputs[0])
donel('tava', [(.62, Z0-.10), (.76, Z0-.09), (.86, Z0+.05), (.87, Z0+.08), (.84, Z0+.09), (.80, Z0+.06), (.76, Z0-.005), (.70, Z0-.01)], m_kir); donel('tic', [(.775, Z0-.02), (.775, Z0-.001), (.70, Z0)], m_ic)
tube('sap', [(.40, .74, Z0+.04), (.52, 1.0, Z0+.12), (.62, 1.3, Z0+.18), (.70, 1.6, Z0+.22)], .075, pbr('tsap', '#2b2030', .5))
donel('ocak', [(.50, 0), (.50, .07), (.44, .10), (.3, .10)], pbr('oc', '#2b2440', .5))
ALEV = []; _ma = glow('alev', '#ff8a1c', 2.2)
for k in range(9):
    a = -pi/2+(k-4)*.36; ALEV.append((donel('al', [(.02, 0), (.062, .04), (.07, .08), (.045, .15), (.004, .24)], _ma, n=16), a)); ALEV[-1][0].location = (.64*cs(a), .64*sn(a), .06)
# ---- patlama
PATLA = duzyuzey('patla', [((1.0 if k % 2 == 0 else .62)*sn(k*pi/11), (1.0 if k % 2 == 0 else .62)*cs(k*pi/11)) for k in range(22)], .04, pbr('ptl', '#ff9d1a', .8, Emission_Color='#ff9d1a', Emission_Strength=.25))
_mini = sdf('mini', kabar([(0, 0, 0, .07), (.07, 0, .03, .055), (-.06, .01, .04, .06), (.01, -.02, .08, .06), (0, -.05, -.03, .05)]), (-.2, -.2, -.2), (.2, .2, .2), .02, m_pop)
PAR = [kopya(_mini) for _ in range(12)]; show([_mini], False); PA = [(math.radians(a), h, q) for a, h, q in zip((-18, 2, 20, 38, 56, 72, 108, 124, 142, 160, 178, 198), (.9, 1.2, .8, 1.15, .9, 1.2, 1.1, .85, 1.2, .8, 1.15, .95), (1., .8, 1.15, .9, 1.1, .8, 1., 1.15, .85, 1.1, .9, 1.))]
TZ = Toz(6, '#ffffff', .10); B1 = Toz(4, '#ffffff', .075); B2 = Toz(4, '#ffffff', .075)
P0 = 119                                   # PAT!
def goz(k, ac):                            # tek goz kirpma
    s = A; r = s.gr; s.lid[k].rotation_euler = (.87, 0, 0); s.lidb[k].rotation_euler = (pi+.54, 0, 0); show([s.lid[k], s.lidb[k], s.cg[k]], True); show(s.hl[:2] if k < 0 else s.hl[2:], False)
    t = np.linspace(-1, 1, 13); x = t*r*.86; z = r*.42*(1-t*t)-r*.18; settube(s.cg[k], np.c_[x, -np.sqrt(np.maximum((r*1.08)**2-x*x-z*z, 1e-5)), z], r*.15*(1-.35*t*t))
def pose(f):
    camera((0, -7.3, 2.55), (0, 0, 1.22), 26, fst=9); studyo_isik(key=290)
    isi = k_(f, (1, .15), (64, .55), (117, 1), (P0+2, .45), (P0+40, .2)); _tb.inputs['Base Color'].default_value = lin('#3a2a34'); _tb.inputs['Emission Color'].default_value = lin('#ff4a10'); _tb.inputs['Emission Strength'].default_value = .75*isi
    for k, (o, a) in enumerate(ALEV): h = (.32+.14*isi)*(1+.18*sn(f*1.3+k*2.1)); o.scale = (.9, .9, h); o.rotation_euler = (0, .12*sn(f*.9+k*1.7), 0)
    kiz = k_(f, (12, 0), (64, .22), (81, .45), (117, 1)) if f < P0 else 0.
    for e, a, b in zip(_el, _taban, _kiz): e.color = tuple(a*(1-kiz)+b*kiz)
    _yb.inputs['Base Color'].default_value = tuple(_taban[1]*(1-kiz)+np.array(lin('#ff3a2a'))*kiz)
    tane_ = f < P0; show([YAKA, SAC], not tane_); show(PUF, tane_ and f >= 65)
    show([PATLA], P0 <= f < P0+8); TZ(f, P0+20, (0, -.2, Z0+.03), 1.); B1(f, 81 if f < 97 else 97 if f < 109 else 109, (-.62, -.1, 1.45), .9, 12); B2(f, 81 if f < 97 else 97 if f < 109 else 109, (.62, -.1, 1.45), .9, 12); tp = f-P0; show([_mini], False); show(PAR, 0 <= tp < 24)
    for k, (o, (a, h, q)) in enumerate(zip(PAR, PA)): r = .62+.62*h*(1-math.exp(-max(0, tp)/5)); o.location = (r*cs(a), .12, 1.30+r*sn(a)*1.1+.03*tp-.0052*tp*tp); o.scale = (q*max(.01, min(1, (24-tp)/6)),)*3; o.rotation_euler = (0, .22*tp*h, k*1.1)
    if f < 65:                             # ayaklar yaniyor: bir o ayak, bir bu ayak
        t0 = 7; q = max(0., f-t0)/8; n = int(q); u = q-n; bas_ = f >= t0; s = 1 if n % 2 else -1; h = sn(pi*u) if bas_ else 0; g = 1+.5*ur(f, 7, 45)
        kal = (s*.27, -.20*h, .30*h*g); yer = (-s*.10, 0, 0); FL, FR = (kal, yer) if s < 0 else (yer, kal)
        if not bas_: FL = FR = None
        c = .10*sn(f*2.2)
        A.pose((-s*.06*h, 0, Z0+.13*h*g), yan=-s*.13*h, ez=.10*h-.06*(1-h)*bas_, FL=FL, FR=FR, gx=0 if f < 7 else s*.35, gz=k_(f, (1, -.2), (5, -.9), (24, -.8), (33, .1)), pup=.55 if f < 5 else .36, kas=.2+.8*yum(f, 3, 9), kasy=.6*yum(f, 3, 9), mo=k_(f, (3, 0), (9, .75))+.35*h*bas_, mw=.95, mc=k_(f, (3, .7), (8, -.35)), dis=.6 if f > 7 else 0,
               L=(-.67, -.20, .80+.32*h+c) if bas_ else (-.62, -.15, .45), R=(.67, -.20, .80+.32*h-c) if bas_ else (.62, -.15, .45))
    elif tane_:                            # tutuyor: sis sis sis
        a = (back(ur(f, 65, 71))+back(ur(f, 81, 87))+back(ur(f, 97, 103)))/3; tit = .005+.022*ur(f, 73, 117); s = 1 if (f//2) % 2 else -1; son_ = yum(f, 111, 117)
        pf = .35+.85*a; [setattr(o, 'scale', (pf, pf*.8, pf*.95)) for o in PUF]
        el = yum(f, 93, 99)
        A.pose((s*tit, 0, Z0), yan=s*tit*1.1, sc=1+.15*a-.05*son_, ez=-.03-.07*a-.10*son_, lid=1. if f in (81, 82, 83, 84, 97, 98, 99, 100) else .16*yum(f, 69, 75)*(1-yum(f, 109, 113)), mutlu=False, alt=.55*yum(f, 69, 75)*(1-yum(f, 109, 113)), pup=k_(f, (65, .4), (109, .45), (115, .22)), gx=k_(f, (71, 0), (75, -.9), (85, -.9), (89, .9), (101, .9), (105, 0)), gz=-.35*yum(f, 71, 75)*(1-yum(f, 101, 105)), kas=k_(f, (65, .6), (73, -.45), (107, -.45), (113, 1.)), kasy=k_(f, (65, .4), (73, -.35), (107, -.3), (113, .9)),
               mo=0, mw=.55-.15*a, mc=-.7, L=(-.60+.05*el, -.22-.24*el, .46+.24*el+s*tit), R=(.60-.05*el, -.22-.24*el, .46+.24*el-s*tit), FL=(-.20, 0, 0), FR=(.20, 0, 0))
    else:
        t = f-P0; b = .62+.38*back(ur(f, P0-2, P0+6), 1.8); h = 4*.20*ur(f, P0, P0+20)*(1-ur(f, P0, P0+20)); kon = P0+20
        do1, do2 = 159, 167; dk = -.30*(soner(f, do1, 3.5)*cs(.8*(f-do1)))-.30*(soner(f, do2, 4)*cs(.8*(f-do2))); poz1, poz2 = yum(f, 175, 179), yum(f, 189, 193)
        sal = .16*soner(f, 177, 5)*sn(.8*(f-177))-.18*soner(f, 191, 5)*sn(.8*(f-191)) if f > 176 else 0
        zs = b*(1+dk-.24*soner(f, kon, 4)*cs(.8*(f-kon))+.10*(h > 0)); xs = b*(1-.45*dk); YAKA.scale = (b, b, b); YAKA.location = (0, 0, .75*(1-b)); SAC.scale = (min(1.07, xs), xs, zs); SAC.rotation_euler = (0, sal+.05*sn(f*.35), 0)
        el = k_(f, (kon+12, 0), (do1-2, 1)); up = .10*max(0, 1-abs(f-163)/3); acik = f < kon
        L = kv(f, (P0, (-.76, -.2, 1.05)), (kon, (-.70, -.25, .85)), (kon+6, (-.72, -.25, .45)), (153, (-.72, -.30, .8)), (do1, (-.50, -.42, 1.46)), (163, (-.56, -.42, 1.62)), (do2, (-.50, -.42, 1.46)), (173, (-.56, -.40, 1.55)), (179, (-.70, -.30, .50)), (188, (-.70, -.30, .50)), (194, (-.60, -.38, 1.55)))
        R = kv(f, (P0, (.76, -.2, 1.05)), (kon, (.70, -.25, .85)), (kon+6, (.72, -.25, .45)), (153, (.72, -.30, .8)), (do1, (.50, -.42, 1.46)), (163, (.56, -.42, 1.62)), (do2, (.50, -.42, 1.46)), (173, (.56, -.40, 1.55)), (179, (.60, -.38, 1.55)), (188, (.60, -.38, 1.55)), (194, (.70, -.30, .50)))
        yan = -.11*poz1+.22*poz2; e = .10*sn(pi*ur(f, P0, kon))-.18*soner(f, kon, 4)*cs(.8*(f-kon))+.015*sn(f*.3)-.05*soner(f, 177, 3)-.05*soner(f, 191, 3)
        A.pose((0, 0, Z0+h), yan=yan, ez=e, pup=k_(f, (P0, .25), (kon+8, .30), (167, .45), (173, .68)), lid=max(kirp(f, 145, 149) if f < 153 else 0, 0), gx=k_(f, (150, 0), (155, -.5), (163, .5), (171, 0)), gz=k_(f, (kon, 0), (149, 0), (155, .95), (167, .95), (173, 0)), kas=k_(f, (P0, .5), (165, .4), (173, 0)), kasy=k_(f, (P0, .5), (kon, .5), (165, .5), (173, .35)),
               mo=k_(f, (P0, 1.35), (kon, 1.1), (kon+6, .30), (155, .30), (161, .75), (167, .6), (173, 1.15), (204, 1.15)), mw=k_(f, (P0, 1), (kon+6, .55), (161, .7), (173, 1.3)), mc=k_(f, (P0, -.2), (161, 0), (173, 1)), dis=k_(f, (161, 0), (173, .8)),
               L=L, R=R, dirL=(-.20, .02, -.06), dirR=(.20, .02, -.06), FL=(-.20, 0, -.08*acik*(h > .1)), FR=(.20, 0, -.08*acik*(h > .1)))
        if 181 <= f < 189: goz(1, 1)
        if f >= 195: goz(-1, 1)
        q = ur(f, P0-2, P0+4); PATLA.scale = ((1.0+.35*q)*(1-.75*ur(f, P0+4, P0+8)),)*3; PATLA.location = (0, .75, 1.25); PATLA.rotation_euler = (pi/2, .06*t, 0)
if __name__ == '__main__': calistir(pose)
