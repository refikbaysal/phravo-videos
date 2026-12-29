"""BIBER: marsmelov minik aci biberi yutar, kizarir, buhar fiskirtir, kizarmis altin tepeyle poz verir"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
fon('#0fb79c', '#0fb79c')
# ---- marsmelov malzemesi: yukselen kirmizi (lv) ve kizarmis tepe (ta)
BEYAZ, KIRMIZI = '#fff4ec', '#f0200f'
def _mat():
    m, n, o = newmat('mars'); tc = n('ShaderNodeTexCoord'); z = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]).outputs[2]
    ns = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=4., Detail=2.).outputs[0]
    lv, ta = n('ShaderNodeValue'), n('ShaderNodeValue'); lv.name, ta.name = 'lv', 'ta'
    zz = n.math('ADD', z, n.math('MULTIPLY', n.math('SUBTRACT', ns, .5), .22))
    def mix(t, a, b):
        q = n('ShaderNodeMixRGB'); n.set(q, 0, t); n.set(q, 1, a); n.set(q, 2, b); return q.outputs[0]
    bant = lambda v, a, b: n.math('MINIMUM', n.math('MAXIMUM', n.math('DIVIDE', n.math('SUBTRACT', v, a), b-a), 0.), 1.)
    c = mix(n.math('MULTIPLY', bant(zz, .97, 1.13), ta.outputs[0]), lin(BEYAZ), lin('#f0a545')); c = mix(n.math('MULTIPLY', bant(zz, 1.10, 1.30), ta.outputs[0]), c, lin('#a4541c'))
    c = mix(n.math('MINIMUM', n.math('MAXIMUM', n.math('ADD', n.math('DIVIDE', n.math('SUBTRACT', lv.outputs[0], z), .16), .5), 0.), 1.), c, lin(KIRMIZI))
    b = n('ShaderNodeBsdfPrincipled', Roughness=.55, i0=c); n.set(b, 'Sheen Weight', .25); n.set(b, 'Coat Weight', .12); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .15); n.set(o, 0, b.outputs[0]); return m
M = _mat(); MK = _mat(); m_el = pbr('mel', BEYAZ, .55, Sheen_Weight=.25); m_ay = pbr('may', BEYAZ, .55, Sheen_Weight=.25)
def govde(P):
    R = .56-.035*np.cos((P[..., 2]-.70)*5.2); p = np.stack([np.hypot(P[..., 0], P[..., 1])-(R-.20), np.abs(P[..., 2]-.70)-.40], -1)
    return np.linalg.norm(np.maximum(p, 0), axis=-1)-.20+np.minimum(p.max(-1), 0)
A = Karakter('mar', govde, (-.7, -.7, 0), (.7, .7, 1.42), .03, M, yuz=(0, .83), aral=.20, gr=.15, agz=.30, agw=.13, iris='kahve', kapak=BEYAZ, kol=(.50, .60), bacak=(.20, .18), kolr=.055, elr=.095, bacr=.065, ayr=.12, elm=m_el, aym=m_ay, kolm=MK, bacm=MK)
m_lid = bpy.data.materials['marl']
# ---- biber
BB = empty('biber'); _t = np.linspace(0, 1, 15)
tube('bb', [(.10*sn(t*2.4)-.05, 0, .19-.40*t) for t in _t], .092*np.sqrt(np.clip(1-_t**2.2, .02, 1))*np.minimum(1, .62+_t*2.5), plastik('bbm', '#f21c12'), BB)
_ys = plastik('bys', '#4fd13a'); sphere('bk', .075, _ys, BB, (-.05, 0, .195), 24, (1, 1, .55)); tube('bs', [(-.05, 0, .20), (-.055, 0, .26), (-.03, 0, .31), (.02, 0, .34)], .024, _ys, BB)
# ---- buhar, ter, duman halkasi, parilti
m_buh = pbr('buh', '#ffffff', 1., Emission_Color='#ffffff', Emission_Strength=.30)
_top = lambda v: v*(1+.09*np.sin(v@np.array([33, 41, 27.])))[:, None]
BU = [[sphere('bu', .15, m_buh, None, seg=20, noise=_top) for _ in range(5)] for _ in range(3)]
YON = [((0, -.1, 1.27), (0, 0, .75)), ((-.54, -.12, 1.05), (-.24, -.05, .42)), ((.54, -.12, 1.05), (.24, -.05, .42))]
m_ter = pbr('ter', '#a9e6ff', .1, Coat_Weight=1., Emission_Color='#a9e6ff', Emission_Strength=.25)
TER = [sphere('ter', .05, m_ter, None, seg=20, noise=lambda v: v*np.c_[1-.75*np.clip(v[:, 2]/.05, 0, 1)**1.3, 1-.75*np.clip(v[:, 2]/.05, 0, 1)**1.3, 1+.5*(v[:, 2] > 0)]) for _ in range(4)]
HA = tube('halka', [(.1*cs(a), 0, .1*sn(a)) for a in np.linspace(0, TAU, 28, False)], .03, m_buh, None, True)
m_yil = pbr('yil', '#ffe14a', .4, Emission_Color='#ffd21f', Emission_Strength=.5); YI = [duzyuzey('yi', [(x*.20, z*.20) for x, z in YILDIZ], .03, m_yil) for _ in range(3)]
YP = [(-.70, -.3, 1.60, 187), (.36, -.3, 1.74, 191), (.70, -.3, .28, 195)]
TZ = Toz(6, '#ffffff', .15)
ZIP = [(107, 12, .50), (125, 14, .60), (145, 12, .42)]
def J(f): q = [zipla(f, *j) for j in ZIP]; return sum(a for a, _ in q), sum(b for _, b in q)
def kirmizi(z, lv): return min(1, max(0, (lv-z)/.16+.5))
def renk(m, z, lv):
    c = np.array(lin(BEYAZ))*(1-kirmizi(z, lv))+np.array(lin(KIRMIZI))*kirmizi(z, lv)
    for b in m.node_tree.nodes:
        if b.type == 'BSDF_PRINCIPLED': b.inputs['Base Color'].default_value = b.inputs['Emission Color'].default_value = tuple(c); b.inputs['Emission Strength'].default_value = .30 if m is m_lid else .15
def pose(f):
    camera((0, -7.2, 1.15), (0, 0, .92), 26, fst=9); studyo_isik(key=240, fill=105, rim=200, amb=.62)
    s = 1 if (f//2) % 2 else -1; z, ej = J(f); hava = z > .02; tel = 107 <= f < 157
    lv = k_(f, (69, -.15), (79, .32), (83, .36), (93, .92), (96, .96), (103, 1.55)) if f < 150 else k_(f, (165, 1.55), (177, -.15))
    for q in (M, MK): q.node_tree.nodes['lv'].outputs[0].default_value = lv
    MK.node_tree.nodes['ta'].outputs[0].default_value = 0.; M.node_tree.nodes['ta'].outputs[0].default_value = float(f > 120)
    # el hedefleri
    tut, bel, bL = (.60, -.42, .74), (.66, -.16, .42), (-.66, -.16, .42)
    if f < 157: R = kv(f, (1, (.60, -.42, .66)), (7, tut), (19, (.60, -.42, .78)), (25, (.62, -.42, .52)), (29, (.60, -.42, 1.12)), (35, (.70, -.3, .80)), (47, bel), (69, bel), (79, (.70, -.3, .50)), (101, (.70, -.3, .72)), (105, (.68, -.3, .40)))
    else: R = kv(f, (157, (.70, -.3, .50)), (163, (.68, -.25, .42)), (177, (.68, -.25, .42)), (181, (.74, -.3, 1.02)), (186, (.70, -.3, 1.30)), (204, (.70, -.3, 1.30)))
    L = kv(f, (1, (-.70, -.2, .40)), (19, bL), (69, bL), (79, (-.70, -.3, .50)), (101, (-.70, -.3, .72)), (105, (-.68, -.3, .40))) if f < 157 else kv(f, (157, (-.70, -.3, .50)), (163, (-.68, -.25, .42)), (177, (-.68, -.25, .42)), (185, bL))
    if tel: L, R = Vector((-.72, -.3, .95+.24*s)), Vector((.72, -.3, .95-.24*s))
    if 179 < f: R.z += .05*sn((f-181)*.55)
    # yuz
    gx = k_(f, (1, .75), (13, .9), (15, 0), (23, 0), (25, .7), (35, .4), (43, 0)); gz = k_(f, (1, -.1), (25, 0), (31, .9), (39, .6), (45, 0), (165, 0), (175, 0), (178, 1.), (185, 1.))
    if 71 <= f < 101: gz = k_(f, (71, 0), (74, -1), (88, -.8), (97, 0))
    mo = k_(f, (1, .28), (13, .28), (15, 0), (31, 0), (36, 1.25), (43, 1.3), (45, 0), (69, 0), (73, .30), (91, .45), (99, .30), (102, 0), (105, 0), (107, 1.45), (155, 1.35), (158, 0), (163, 0), (165, .75), (172, .6), (176, .35), (185, .5), (188, .85))
    mw = k_(f, (1, .55), (13, .55), (15, 1.05), (31, 1), (45, 1), (69, 1.05), (73, .5), (99, .9), (107, 1.15), (155, 1.1), (158, .7), (163, .6), (165, .38), (174, .4), (180, .7), (188, 1.05))
    mc = k_(f, (1, .1), (13, .1), (16, 1), (69, 1), (73, -.3), (99, -.8), (107, -.35), (155, -.3), (158, -.4), (165, 0), (176, .3), (186, 1))
    if 47 <= f < 59: mw = 1.+.16*s; mc = .9
    lid = max(kirp(f, 7), k_(f, (15, 0), (18, .34), (24, .34), (27, 0)), k_(f, (45, 0), (49, .30), (68, .30), (70, 0)), kirp(f, 63), k_(f, (157, 0), (160, .42), (164, .42), (166, 0)), kirp(f, 175), float(f >= 187))
    pup = k_(f, (1, .62), (45, .55), (69, .55), (72, .26), (157, .26), (168, .5), (178, .68)); es = k_(f, (69, 1), (73, 1.14), (103, 1.26), (155, 1.24), (165, 1))
    tit = k_(f, (71, 0), (85, .010), (103, .024), (106, .024), (107, .008), (157, .012), (165, 0))
    ez = ej+.018*sn(f*.28)-.13*soner(f, 45, 3)*cs(.9*(f-45))+k_(f, (23, 0), (26, -.10), (30, .07), (36, 0))+k_(f, (71, 0), (73, .06), (80, 0), (97, 0), (105, -.10), (107, 0))+k_(f, (158, 0), (163, .09), (165, -.09), (171, .03), (177, 0))+(.03*s if 47 <= f < 59 else 0)+k_(f, (181, 0), (184, -.08), (189, .06), (193, 0))
    yan = k_(f, (1, .02), (9, .10), (15, -.05), (25, .0), (47, 0), (55, -.07), (69, -.07), (73, 0))+(.055*s if tel else 0)+k_(f, (181, 0), (187, -.09))+(.035*sn((f-187)*.5) if f > 187 else 0)
    if ez < 0: L.x *= (1+ez)**.9; R.x *= (1+ez)**.9      # ezilirken eller kadrajda kalsin
    A.pose((tit*s, 0, z), ez=ez, yan=yan, egil=k_(f, (1, .05), (15, 0), (27, 0), (35, -.12), (42, -.12), (46, .04), (52, 0)), gx=gx, gz=gz, pup=pup, lid=lid, mutlu=f >= 180, alt=k_(f, (157, 0), (160, .4), (164, .4), (167, 0)),
           kas=k_(f, (1, .35), (13, .35), (16, -.25), (25, .1), (45, -.15), (69, -.15), (73, .7), (103, 1.), (157, .9), (168, .3), (180, .1)), kasy=k_(f, (1, .5), (25, .2), (35, .8), (47, .15), (69, .15), (73, 1.15), (103, 1.2), (157, 1.), (165, .4), (178, .9), (188, .5)),
           mo=mo, mw=mw, mc=mc, dis=.8 if tel else 0., L=L, R=R, dirL=(-.12, .02, -.12), dirR=(.12, .02, -.12), FL=(-.30, -.05, -.02+.05*s) if hava else None, FR=(.30, -.05, -.02-.05*s) if hava else None)
    for k in (-1, 1): A.eye[k].scale = (es,)*3
    for q in A.yan: y = k_(f, (43, 1), (46, 1.45), (56, 1.3), (61, 1), (157, 1), (161, 1.7), (164, 1.8), (166, 1)); q.scale = (y, .22*y, .65*y)
    renk(m_el, (L.z+R.z)/2 if f < 157 else .42, lv); renk(m_ay, .05, lv); renk(m_lid, .83, lv)
    # biber: elde -> havada -> agizda
    show(BB, f < 45); EL = lambda q: A.dunya((q[0], q[1]-.03, q[2]+.20))
    if f <= 29: BB.location = EL(R); BB.rotation_euler = (0, .12+.10*sn(f*.6)*(f < 22), 0); BB.scale = (1,)*3
    else:
        t = ur(f, 29, 43); a, b = Vector((.62, -.46, 1.34)), A.dunya((0, -.62, .60)); BB.location = ark(a, b, t, .72); BB.rotation_euler = (0, .12-t*(TAU+.12), 0); BB.scale = (1-.45*yum(f, 38, 43),)*3
    # buhar: tepeden ve iki yandan
    for e, (o0, d) in enumerate(YON):
        for i, o in enumerate(BU[e]):
            per = 15.; b = 103+i*per/5+e; b += per*math.floor((f-b)/per); u = (f-b)/per; ok = 103 <= b <= 153 and u < .97; show([o], ok)
            if ok: zb = J(b)[0]; w = 1-(1-u)**1.8; y = .16*sn(i*2.4+b); o.location = (o0[0]+d[0]*w+y*(e == 0)*w, o0[1]+d[1]*w-.02*i, o0[2]+zb+d[2]*w+.06*(i % 2)*w); o.scale = ((.45+1.05*w)*min(1, (1-u)/.35)**.7*(1. if e == 0 else .82),)*3; o.rotation_euler = (i, 2.1*i, b)
    # ter: once alindan suzulur, sonra sicrar
    for i, o in enumerate(TER):
        k = -1 if i % 2 else 1; x = k*(.43 if i < 2 else .30)
        if 83+i*3 <= f < 107: u = ((f-83-i*3)/16) % 1.; zt = (1.12 if i > 1 else 1.05)-(.10 if i > 1 else .42)*u; o.location = A.dunya((x, A.yuzey(x, zt)-.02, zt)); o.scale = (min(1, u*5+.3)*1.05,)*3; o.rotation_euler = (0, 0, 0); show([o], True)
        elif 107 <= f < 157: b = 107+i*3; b += 12*math.floor((f-b)/12); u = (f-b)/12; show([o], b >= 107); o.location = (k*(.50+.30*u), -.5, 1.02+J(max(107, b))[0]+.10*(i > 1)+1.0*u*(1-u)-.45*u*u); o.scale = (1.25*min(1, (1-u)*3),)*3; o.rotation_euler = (0, k*(.6+1.6*u), 0)
        else: show([o], False)
    # puf: duman halkasi
    u = (f-165)/24; show([HA], 0 <= u < 1)
    if 0 <= u < 1: w = 1-(1-u)**1.7; r = .07+.17*w; settube(HA, [(r*cs(a)*(1+.05*sn(3*a+f*.4)), 0, r*sn(a)) for a in np.linspace(0, TAU, 28, False)], .012+.040*(1-u)**.8*min(1, u*4+.6)); HA.location = (.06+.40*w, -.72-.25*w, .52+.18*w+1.0*w*w); HA.rotation_euler = (.25, 0, .35)
    for o, (x, y, zz, f0) in zip(YI, YP): q = back(ur(f, f0-2, f0+4), 2.); show([o], f >= f0); o.location = (x, y, zz); o.scale = (max(.05, q)*(1+.10*sn(f*.6+x*5)),)*3; o.rotation_euler = (pi/2, .25*sn(f*.25+zz*3), 0)
    j = [q for q in (107, 119, 125, 139, 145, 157) if q <= f]; TZ(f, j[-1] if j else 999, (0, -.25, .05), .8, 12)
if __name__ == '__main__': calistir(pose)
