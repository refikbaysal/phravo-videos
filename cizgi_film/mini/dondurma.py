"""DONDURMA: cilekli kulah dans eder, minik gunes onu eritir; gunes telasla semsiye uzatir, sonunda kendisi terler"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]; KAPAK = 91
fon('#0fb0d8', '#0fb0d8')
# --- dondurma topu (yuzu bunda)
def _top(P):
    d = ell(P, (0, 0, .47), (.53, .49, .48))
    for k in range(10): a = k*TAU/10+.2; d = smin(d, np.linalg.norm(P-np.array((.43*cs(a), .40*sn(a), .10+.02*sn(k*2.3))), axis=-1)-.125, .07)
    return d
m_pem = plastik('pem', '#ff6e96'); m_koyu = plastik('koyu', '#ff4a80')
A = Karakter('top', _top, (-.75, -.72, -.2), (.75, .72, 1.1), .03, m_pem, yuz=(0, .60), aral=.185, gr=.145, agz=.27, agw=.12, iris='kahve', kapak='#f56a9c', kol=(.47, .36), kolr=.045, elr=.085, kolm=m_koyu)
CK = A.tak(sphere('cilek', .13, plastik('ck', '#e8202f'), None, (-.24, .05, .93), 28, (.95, .95, 1.1))); CY = A.tak(sphere('yap', .10, plastik('yp', '#3fae3a'), None, (-.25, .05, 1.055), 20, (1, 1, .35)))
# --- kulah + bacaklar
def _gofret():
    m, n, o = newmat('gofret'); s = n('ShaderNodeSeparateXYZ', i0=n('ShaderNodeTexCoord').outputs[3]); a = n.math('MULTIPLY', n.math('ARCTAN2', s.outputs[1], s.outputs[0]), 9/TAU); z = n.math('MULTIPLY', s.outputs[2], 6.5)
    q = [n.math('LESS_THAN', n.math('FRACT', n.math(op, a, z)), .15) for op in ('ADD', 'SUBTRACT')]; c = n.ramp(n.math('MAXIMUM', *q), [(0, '#ff9e33'), (1, '#a84a10')]); n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=.7, i0=c, Emission_Color=c, Emission_Strength=.22).outputs[0]); return m
m_gof = _gofret(); m_bac = plastik('bac', '#c9772a'); TEP = .50      # kulah agzinin yuksekligi (kulah uzayinda)
KU = empty('kulah'); donel('kul', [(.10, -.02), (.145, 0), (.17, .03), (.40, .44), (.445, .45), (.46, .48), (.445, .515), (.36, .52)], m_gof, KU)
BC = {k: tube('bc', [(0, 0, 0)]*10, .042, m_bac) for k in (-1, 1)}; AY = {k: sphere('ay', .085, m_bac, None, seg=24, scale=(1.05, 1.4, .72)) for k in (-1, 1)}
def kr(z): return .17+.23*(z-.03)/.41
# --- erime: kulahtan akan izler, damlalar, birikinti
DA = [-62, -24, 14, 50]; DL = [.30, .40, .26, .36]; DT = [47, 53, 61, 67]
IZ = [tube('iz', [(0, 0, 0)]*8, .05, m_pem, KU) for _ in DA]; IU = [sphere('iu', .062, m_pem, KU, seg=20) for _ in DA]
DM = donel('dm0', [(r*1., z*1.) for r, z in ((.02, -1), (.5, -.87), (.87, -.5), (1, 0), (.82, .45), (.46, .95), (.16, 1.5), (.01, 1.85))], m_pem, None, 20); DS = [DM]+[kopya(DM) for _ in range(3)]
BI = sphere('biri', 1., m_pem, None, seg=48)
m_ter = pbr('ter', '#35b4ff', .15, Coat_Weight=1., Emission_Color='#35b4ff', Emission_Strength=.30)
_t = [(r, z) for r, z in ((.02, -1), (.5, -.87), (.87, -.5), (1, 0), (.82, .45), (.46, .95), (.16, 1.5), (.01, 1.85))]
TR = [donel('ter', _t, m_ter, A.f, 20) for _ in range(3)]
# --- gunes
G = Karakter('gun', lambda P: ell(P, (0, 0, .33), (.33, .28, .33)), (-.42, -.4, -.08), (.42, .4, .75), .025, plastik('gs', '#ffd21f'), yuz=(0, .38), aral=.118, gr=.092, agz=.17, agw=.085, kapak='#f5b81a', kol=(.29, .26), kolr=.028, elr=.058, kolm=plastik('gk', '#ff9a1a'))
IS = duzyuzey('isin', [((.47 if k % 2 == 0 else .31)*sn(k*pi/11), (.47 if k % 2 == 0 else .31)*cs(k*pi/11)) for k in range(22)], .06, plastik('isn', '#ff9416'), G.ic, .025); IS.location = (0, .10, .33)
GT = donel('gter', _t, pbr('gtr', '#1c74ff', .15, Coat_Weight=1., Emission_Color='#1c74ff', Emission_Strength=.25), G.f, 20)
SI = lamba('sicak', '#ffd08a', .25)
# --- semsiye (koken: sapin alt ucu, tepe z=.46)
SE = empty('sem'); SAP = tube('sap', [(0, 0, 0), (0, 0, .2), (0, 0, .44)], .016, pbr('sapm', '#fff2d8', .5), SE); ST = empty('semt', SE); ST.location = (0, 0, .46)
def _semm():
    m, n, o = newmat('semm'); s = n('ShaderNodeSeparateXYZ', i0=n('ShaderNodeTexCoord').outputs[3]); a = n.math('FRACT', n.math('MULTIPLY', n.math('ARCTAN2', s.outputs[1], s.outputs[0]), 5/TAU)); c = n.ramp(n.math('LESS_THAN', a, .5), [(0, '#7a35f0'), (1, '#ffffff')]); n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=.5, i0=c).outputs[0]); return m
donel('sempa', [(.30, -.135), (.47, -.175), (.485, -.165), (.40, -.105), (.27, -.05), (.13, -.012), (.02, 0)], _semm(), ST, 60); sphere('topuz', .032, plastik('tpz', '#ff9a1a'), ST, (0, 0, .015), 16)
def yerel(K, p): return (Matrix.LocRotScale(K.root.location, K.root.rotation_euler, K.root.scale) @ Matrix.LocRotScale(K.ic.location, K.ic.rotation_euler, K.ic.scale)).inverted() @ Vector(p)
def damlat(o, x, z, r, v, K):      # yuz yuzeyinde kayan ter
    show([o], v > .02)
    if v > .02: o.location = (x, K.yuzey(x, z)-r*.35, z); o.scale = (r*v, r*.6*v, r*v)
def pose(f):
    camera((0, -7.2, 1.35), (0, 0, 1.12), 27.4, fst=9)
    dans = 1-yum(f, 25, 35); son = yum(f, 165, 173); eri = k_(f, (41, 0), (75, .55), (109, 1), (139, 1), (157, .35), (165, 0)); pan = yum(f, 63, 73)*(1-yum(f, 111, 121)); tit = pan*(1 if f//2 % 2 else -1)
    # ---- kulah
    b = f*TAU/16; s = sn(b)*dans+.35*son*sn((f-165)*TAU/20); hop = abs(sn(b))*.09*dans; kx = .09*s+.012*tit; tl = .13*s
    KU.location = (kx, 0, .17+hop); KU.rotation_euler = (0, tl, 0); M = Matrix.LocRotScale(KU.location, KU.rotation_euler, None)
    for k in (-1, 1):
        kal = .10*max(0, k*s)*dans; ay = Vector((k*.15, -.06, .06+kal+hop*.4)); a = M @ Vector((k*.08, 0, .05)); m_ = (a+ay)/2+Vector((k*.05, -.06, .02)); settube(BC[k], bez([a, a.lerp(m_, .7), ay.lerp(m_, .7), ay], 10), .042); AY[k].location = ay
    # ---- top: erirken sola kayar, 159'da 'pit' diye yerine oturur
    geri = back(ur(f, 159, 167), 2.6) if f >= 159 else 0.
    ky = k_(f, (55, 0), (79, .45), (107, 1), (151, 1), (159, 1.08))*(1-geri); x = -.17*ky; yan = -.27*ky+tl+.02*tit
    ez = -.19*eri+.05*dans*cs(2*b)+yay(f, 163, .16, .85, .17)+.012*sn(f*.3)-.07*soner(f, 139, 3)
    p = M @ Vector((x, 0, TEP-.02*eri)); by_ = dict(egil=.05-.05*yum(f, 27, 37)*(1-yum(f, 55, 63)))
    mo = k_(f, (1, .75), (25, .75), (35, .35), (43, 0), (59, 0), (67, .75), (75, 1.05), (109, 1.05), (117, .4), (133, .4), (139, .55), (145, 0), (157, 0), (161, .5), (167, .85), (183, .7), (189, 0)); mc = k_(f, (35, 1), (49, -.2), (67, -.7), (111, -.6), (121, 0), (139, 0), (149, .8), (165, 1), (203, 1))
    if f < 26: gx, gz = .25*sn(b), 0
    else: gx = k_(f, (25, .2), (29, .75), (41, .75), (47, .2), (53, -.5), (61, -.5), (67, .7), (75, .7), (81, -.8), (89, -.8), (95, .6), (103, .5), (111, .5), (119, .3), (143, .3), (151, 0), (177, 0), (185, .8), (204, .8)); gz = k_(f, (25, 0), (29, .8), (41, .8), (47, 0), (53, -.8), (61, -.8), (67, .7), (75, .7), (81, -.6), (89, -.6), (95, .7), (143, .8), (151, 0), (177, 0), (185, .8), (204, .8))
    mut = 1. if 7 <= f <= 17 else 0.; lid = max(mut, kirp(f, 45, 93, 191), k_(f, (139, 0), (147, 1), (155, 1), (159, 0)), k_(f, (165, 0), (169, 1), (179, 1), (183, 0)))
    kas = k_(f, (41, 0), (57, .7), (69, 1.), (113, 1.), (143, .2), (159, 0)); kasy = .3*dans+.5*pan+.7*yay(f, 159, 1, 0, .1)*(f < 175)
    # eller
    Ld, Rd = Vector((-.74, -.2, .62+.26*sn(b)*dans)), Vector((.74, -.2, .62-.26*sn(b)*dans)); q = f*1.1
    Lb, Rb = Vector((-.60, -.36, .20)), Vector((.60, -.36, .20)); Lp, Rp = Vector((-.47, -.48, .32+.03*sn(q))), Vector((.47, -.48, .32-.03*sn(q))); Ls, Rs = Vector((-.76, -.2, .80+.05*sn(f*.5))), Vector((.76, -.2, .80-.05*sn(f*.5)))
    v = yum(f, 27, 37); u = yum(f, 63, 71)*(1-yum(f, 139, 149)); w = yum(f, 159, 165)*(1-.75*yum(f, 183, 191)); L = Ld.lerp(Lb, v).lerp(Lp, u).lerp(Ls, w); R = Rd.lerp(Rb, v).lerp(Rp, u).lerp(Rs, w)
    A.pose(p, yan=yan, ez=ez, gx=gx, gz=gz, pup=k_(f, (43, .6), (69, .36), (113, .36), (141, .62)), lid=lid, mutlu=True, kas=kas, kasy=kasy, mo=mo, mc=mc, mw=1+.15*pan, dis=.5*(mc > .3), L=L, R=R, **by_)
    tv = 1-yum(f, 143, 153)
    for o, (x0, f0, sr, z0) in zip(TR, ((.33, 37, 26, .78), (-.36, 49, 22, .74), (.02, 57, 24, .90))):
        t = ((f-f0) % sr)/sr; damlat(o, x0*(1+.12*t), z0-(.26 if x0 != .02 else .05)*t*t, .066, 0 if f < f0 else min(1, t*5)*min(1, (1-t)*5)*tv, A)
    # ---- akan izler + damlalar + birikinti
    for j, (a, l, t0) in enumerate(zip(DA, DL, DT)):
        g = l*k_(f, (t0, 0), (t0+34, 1), (141, 1), (163, 0)); a = math.radians(a); show([IZ[j], IU[j]], g > .02)
        if g > .02:
            z = np.linspace(.47, .47-g, 8); rr = np.array([kr(min(q_, .44))+.012 for q_ in z]); P = np.c_[rr*sn(a), -rr*cs(a), z]; settube(IZ[j], P, np.linspace(.058, .042, 8)); IU[j].location = P[-1]; IU[j].scale = (1, .8, 1.1)
        t = (f-t0-10-j*3) % 22; ok = t0+16 < f < 147 and t < 10; show([DS[j]], ok)
        if ok: e = M @ Vector((kr(.47-g)*sn(a)*1.15, -kr(.47-g)*cs(a)-.05, .42-g)); u = t/10; DS[j].location = (e.x, e.y, max(.03, e.z*(1-u*u))); DS[j].scale = (.036,)*3
    g = k_(f, (59, 0), (133, 1), (147, 1), (175, .72)); show([BI], g > .02); BI.location = (0, -.10, .0); BI.scale = (.52*max(g, .01), .36*max(g, .01), .035)
    # ---- gunes
    gir = back(ur(f, 5, 23), .6); tl_ = yum(f, 53, 63)*(1-yum(f, 107, 111)); uz = yum(f, 117, 129)*(1-yum(f, 143, 159)); hah = zipla(f, 113, 8, .10)
    gxp = .45-.21*uz+.05*tl_*sn(f*.55); gzp = 3.35-1.43*gir+.02*sn(f*.22)+.05*yum(f, 143, 159)+hah[0]+.02*tl_*abs(sn(f*.55)); gmo = k_(f, (1, .6), (45, .6), (53, .35), (61, .8), (95, .8), (99, 0), (109, 0), (113, 1.05), (121, .9), (131, .45), (157, .45), (163, .9), (179, .8), (185, 0), (204, 0)); gmc = k_(f, (45, 1), (57, -.6), (97, -.6), (107, .0), (113, 1), (177, 1), (187, -.15), (195, .5))
    ggx = k_(f, (1, -.7), (59, -.7), (65, .7), (71, .7), (77, -.8), (85, -.8), (91, .8), (97, .3), (109, .3), (113, 0), (117, 0), (123, -.8), (175, -.7), (183, .3), (197, .3), (203, 0)); ggz = k_(f, (1, -.6), (59, -.7), (65, .1), (71, .1), (77, -.7), (85, -.7), (91, .1), (97, .9), (109, .9), (113, .1), (117, .1), (123, -.7), (175, -.6), (183, .9), (187, .9), (197, -.3), (203, 0))
    glid = max(kirp(f, 33, 73, 125, 193), k_(f, (163, 0), (167, 1), (175, 1), (179, 0)))
    ga = dict(yaw=-.18*(1-yum(f, 183, 191)), yan=-.14+.10*sn(f*.2)*(1-uz)*(f < 183)+.10*tl_*sn(f*.55), ez=hah[1]*.8+.015*sn(f*.3)-.10*soner(f, 23, 4)*(f > 22), gx=ggx, gz=ggz, lid=glid, mutlu=True, kas=k_(f, (51, 0), (61, 1), (107, 1), (113, 0), (181, 0), (189, .7)), kasy=k_(f, (107, 0), (113, .8), (121, .1), (181, .1), (187, .6)), mo=gmo, mc=gmc, dis=.5*(gmc > .3))
    pos = (gxp, .22, gzp); G.pose(pos, **ga, L=(-.42, -.1, .2), R=(.42, -.1, .2))
    dal = .06*sn(f*.4); L0, R0 = Vector((-.44, -.12, .22+dal)), Vector((.40, -.12, .14-dal)); q = f*.9
    w1 = yum(f, 53, 61)*(1-yum(f, 95, 101)); w2 = yum(f, 95, 101)*(1-yum(f, 109, 113)); w3 = yum(f, 109, 113)*(1-yum(f, 121, 127))
    L = L0.lerp(Vector((-.27, -.32, .16+.03*sn(q))), w1).lerp(Vector((-.10, -.36, .06)), w2); R = R0.lerp(Vector((.27, -.32, .16-.03*sn(q))), w1).lerp(Vector((.34, -.16, .10)), w2).lerp(Vector((.38, -.20, .72)), w3)
    # ---- semsiye: gunesin arkasindan cikar, acilir, topun tepesine saplanir
    hedef = A.dunya((.05, 0, .84)); hy = yan+.10; var = f >= 117; show(SE, var); ac = back(ur(f, 127, 135), 1.5)
    if var:
        sak = G.root.location+Vector((-.10, .16, -.12)); yuk = Vector((-.27, -.18, 1.45)); t1 = yum(f, 117, 125); t2 = yum(f, 133, 139); SE.location = sak.lerp(yuk, t1).lerp(hedef, t2); SE.rotation_euler = (0, -.10*t1*(1-t2)+hy*t2, 0); SE.scale = (.35+.65*t1,)*3; ST.scale = (.20+.80*ac, .20+.80*ac, 1.5-.5*ac)
        tut = yum(f, 117, 121)*(1-yum(f, 141, 149)); bpy.context.view_layer.update(); L = L.lerp(yerel(G, SE.matrix_world @ Vector((0, -.05, .50))), tut)
    G.pose(pos, **ga, L=L, R=R, dirL=(-.06, -.05, -.05)); IS.rotation_euler = (pi/2, .02*f+.05*sn(f*.4), 0)
    q = 1+.05*sn(f*.45)+.05*yum(f, 29, 45)*(1-yum(f, 109, 121)); IS.scale = (q,)*3
    t = ur(f, 183, 201); damlat(GT, .15+.075*t, .565-.23*t*t, .070, back(ur(f, 181, 187), 2), G)
    studyo_isik(); SI.location = (gxp-.05, -.35, gzp-.02); SI.data.energy = 9*yum(f, 9, 45)
if __name__ == '__main__': calistir(pose)
