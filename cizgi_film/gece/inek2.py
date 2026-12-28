"""INEK VE UCAN DAIRE 2: "Yakit bitti" - uzayli bu kez inek kiligina girer, sonra iple ceker; inek kiligi yer, daireyi balon gibi pesinden surukler. Yakit biter; inegin gegirtisi yakit olur.
Planlar: 1 kilikli daire iner (1-56) | 2 'moo?' inek karton boynuzu yer (-112) | 3 inek cigner, tepeden kement iner (-160) | 4 ip gerilir, inek kalkar ve yurur, daire balon gibi pesinde (-240) | 5 gosterge biter, isiklar soner (-286)
6 pof, kol cit cit, aglar (-338) | 7 inek egilir, kucuk gegirti, gosterge kipirdar, fikir! (-402) | 8 ot yedirir, gobek siser (-456) | 9 DEV gegirti, daire firlar (-512) | 10 ayin onunde el sallar (-556) | 11 sessizlik... daire doner, onlugunu takmis ot yer (-618)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inek1 import *
from inek1 import _my, _myp, _R
KARE = 618
KESME = (56, 112, 160, 240, 286, 338, 402, 456, 512, 556)
POZ = [(1, 1.)]
KAPAK = 90

# ================================================================ inek kiligi (karton)
m_krt = dokulu('karton', '#e0ad6a', '#cf9a58', .9, 14., .3, .01); m_krt2 = dokulu('karton2', '#a65a2c', '#8f4a22', .9, 14., .3, .01); m_kpm = dokulu('kartonp', '#ff9fb0', '#f78ea2', .9, 14., .3, .01); m_bnt = pbr('bant', '#fff6d8', .5)
BOYNUZ = [(.0, .0), (.10, .0), (.155, .10), (.15, .22), (.09, .33), (.075, .22), (.04, .13), (-.01, .06)]
KOS = empty('kostum', D.govde)
def _kb(k, parent=KOS): o = duzyuzey('kboy', [(k*x, z) for x, z in BOYNUZ], .02, m_krt, parent, .006); return o
KBOY = {}
for k in (-1, 1):
    g = empty('kbg', KOS); g.location = (k*.20, -.16, 1.03); g.rotation_euler = (0, k*.25, 0); _kb(k, g); blok('bnt', (k*.05, -.02, .02), (.06, .006, .02), m_bnt, g, .005).rotation_euler = (0, .5*k, 0); KBOY[k] = g
    q = duzyuzey('kkul', [(k*(.13+.15*cs(a)), .075*sn(a)) for a in np.linspace(0, TAU, 24, False)], .02, m_krt2, KOS, .006); q.location = (k*.29, -.17, .86); q.rotation_euler = (pi/2, k*.35, 0)
KBUR = empty('kbur', KOS); KBUR.location = (0, -.545, .335); duzyuzey('kbr', [(.235*cs(a)*(1+.10*abs(sn(a))), .115*sn(a)) for a in np.linspace(0, TAU, 32, False)], .02, m_kpm, KBUR, .008)
for k in (-1, 1): sphere('kbd', .030, m_krt2, KBUR, (k*.09, -.018, .035), 16, (1.1, .3, .8))
_t = np.linspace(-1, 1, 13); tube('kgul', np.c_[_t*.10, _t*0-.02, -.055+.03*_t**2], .008, m_krt2, KBUR)
KCAN = empty('kcan', KOS); KCAN.location = (0, -.72, -.02); duzyuzey('kcn', [(-.03, 0), (.03, 0), (.06, -.10), (.10, -.15), (-.10, -.15), (-.06, -.10)], .02, pbr('kcnm', '#ffd23f', .6), KCAN, .008); sphere('kcd', .025, m_krt2, KCAN, (0, 0, -.17), 12)
_kk = duzyuzey('kkuy', [(0, 0), (.05, 0), (.13, .25), (.24, .40), (.30, .56), (.16, .50), (.09, .28)], .02, m_krt, KOS, .006); _kk.location = (.62, .12, .05)
for (a, e, r) in ((.75, .62, .10), (-.95, .45, .085)): p = Vector((.505*cs(e)*sn(a), -.505*cs(e)*cs(a), .20+.505*1.95*sn(e))); q = duzyuzey('kyam', [(r*(1+.22*sn(3*t+a))*cs(t), r*1.2*(1+.2*cs(2*t))*sn(t)) for t in np.linspace(0, TAU, 20, False)], .008, m_krt2, KOS, .004); q.location = p; q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Vector((p.x, p.y, (p.z-.2)/3.8)).to_track_quat('Z', 'Y')
KSER = empty('kser'); _s1 = _kb(1, KSER); _s1.location = (-.08, 0, -.14)      # agizda / havada ucan serbest karton boynuz

# ================================================================ yakit gostergesi, ip, gegirti, onluk
GOS = empty('gos', D.govde); GOS.location = (-.335, -.24, .155); blok('gosz', (0, 0, .17), (.052, .03, .185), pbr('gosm', '#2c2350', .5), GOS, .02); blok('gosk', (0, .012, .17), (.066, .03, .20), pbr('goskm', '#fff0cf', .35, Coat_Weight=.5), GOS, .025)
def _cub(ad, m): return donel(ad, [(.004, 0), (.030, .004), (.032, .02), (.032, .28), (.030, .296), (.004, .30)], m, GOS, 20)
_yy, _yk = _cub('yakY', glow('yakyM', '#6cf06a', 1.3)), _cub('yakK', glow('yakkM', '#ff4a3a', 1.5))
for q in (_yy, _yk): q.location = (0, -.022, .02); q.scale = (1, .8, 1)
def yakit(v, yan=True): show([_yy], v > .27); show([_yk], v <= .27 and yan and v > .015); _yy.scale = (1, .8, max(.02, v)*1.02); _yk.scale = (1, .8, max(.42, v)*1.02)
def sondur(k):      # daire isiklari: k 1 acik, 0 sonuk
    for m in D.mi: setglow(m, [n.inputs['Strength'].default_value for n in m.node_tree.nodes if n.type == 'EMISSION'][0]*k+.12*(1-k))
m_ip = cizgili('ipm', ['#f3dca6', '#d9b06a'], 2, 9., .9, .3, 1.); IP = tube('ip', [(0, 0, 0)]*26, .026, m_ip); ILM = tube('ilmek', [(0, 0, 0)]*30, .030, m_ip, None, True)
def ip(a, b, sark=0., tit=0., f=0): a, b = Vector(a), Vector(b); t = np.linspace(0, 1, 26); P = [a.lerp(b, u)+Vector((tit*sn(u*pi*3+f*2.3)*sn(u*pi), 0, -sark*4*u*(1-u))) for u in t]; settube(IP, P, .026); show([IP], True)
def ilmek(c, R, n=(0, 0, 1), oran=1.): n = Vector(n).normalized(); u = n.cross(Vector((0, 1, 0))).normalized(); v = n.cross(u); settube(ILM, [Vector(c)+u*R*cs(t)+v*R*oran*sn(t) for t in np.linspace(0, TAU, 30, False)], .030); show([ILM], True)
def boyun_halka(k=1.16):      # tasmanin hemen ustunden gecen ilmek (dunya)
    p = np.empty(28*4); I.tas.data.splines[0].points.foreach_get('co', p); P = p.reshape(-1, 4)[:, :3]; c = P.mean(0); M = Matrix.LocRotScale(I.root.location, I.root.rotation_euler, None) @ Matrix.LocRotScale(I.gv.location, None, I.gv.scale); Q = [M @ Vector(c+(q-c)*k+np.array((0, -.05, .10))) for q in P]; return Q
def ilmek_boyun(k=1.16): Q = boyun_halka(k); t = np.linspace(0, 28, 30, False); settube(ILM, [Q[int(x)].lerp(Q[(int(x)+1) % 28], x % 1) for x in t], .030); show([ILM], True); return max(Q, key=lambda v: v.z)
def makarna(boy, g):      # inek ipi eriste gibi hopurdetir: agizdan sarkan uc
    if boy > .03: a = I.agiz((.07, -.53, .19)); s_ = .06*sn(g*.6); ip(a, a+Vector((s_, -.02, -boy)), 0, .03, g)
def _gazm(name, renk, k):
    m, n, o = newmat(name); lw = n('ShaderNodeLayerWeight', Blend=.5); a = n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1., lw.outputs[1]), .8), k); n.set(o, 0, n('ShaderNodeMixShader', i0=a, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=lin(renk), Strength=.95).outputs[0]).outputs[0]); return m
_gz_m = _gazm('gazm', '#c9f58a', .46); HAL = [tube('gazh', [(0, 0, 0)]*30, .1, _gz_m, None, True) for _ in range(4)]; GTP = [sphere('gazt', .13, _gz_m, None, seg=18) for _ in range(16)]
for q in HAL+GTP: q.visible_shadow = q.visible_diffuse = False
def gegir(f, f0, a, b, guc=1., sure=16, ara=4):
    """a agiz, b hedef: genisleyen duman halkalari + topaklar"""
    a, b = Vector(a), Vector(b); d = b-a; n = (d.normalized()+Vector((0, -.95, .25))).normalized(); u = n.cross(Vector((0, 0, 1))).normalized(); v = n.cross(u)
    for i, h in enumerate(HAL):
        t = (f-f0-i*ara)/sure; ok = 0 < t < 1; show([h], ok)
        if ok: c = a.lerp(b, t**.75); R = guc*(.07+.42*t); settube(h, [c+(u*cs(w)+v*sn(w))*R*(1+.04*sn(3*w+f*.4+i)) for w in np.linspace(0, TAU, 30, False)], guc*(.045+.075*t)*min(1, (1-t)*2.6))
    for i, o in enumerate(GTP):
        t = ((f-f0)/sure-i*.055); ok = 0 < t < 1; show([o], ok)
        if ok: w = i*2.4; c = a.lerp(b, t**.8)+(u*cs(w)+v*sn(w))*guc*.26*t; o.location = c; o.scale = (guc*(.35+1.2*t)*min(1, (1-t)*3),)*3
_on = duzyuzey('onluk', [(-.17, .0), (.17, .0), (.19, -.10), (.12, -.20), (0, -.23), (-.12, -.20), (-.19, -.10)], .016, cizgili('onm', ['#ffffff', '#ff6b7a'], 0, 9., .8), U.ic, .006); _on.location = (0, -.275, .355); _on.rotation_euler = (pi/2-.10, 0, 0)
GOZY = [sphere('gozy', .032, glow('gym', '#9fe4ff', .9), U.f, seg=14) for _ in range(4)]
def gozyasi(f, k):
    show(GOZY, k > .02)
    for i, o in enumerate(GOZY): t = (f*.05+i*.25) % 1.; s_ = (-1)**i; x, z = s_*(.185+.03*t), .47-.19*t; o.location = (x, U.yuzey(x, max(z, .32))-.012, z); q = k*min(1, t*5)*min(1, (1-t)*5); o.scale = (.8*q, .7*q, 1.2*q)
KUSB = empty('kusb', KU.ic); _kb1 = _kb(1, KUSB); _kb1.scale = (.62, .62, .62); KUSB.location = (.0, -.03, .27); KUSB.rotation_euler = (0, .2, 0)
IZ = Toz(14, '#e6f5b8', .16); _izm = _gazm('izm', '#f4ffe0', .5); [q.data.materials.clear() or q.data.materials.append(_izm) or setattr(q, 'visible_shadow', False) for q in IZ.o]; BUL = [bulut('blA', 1.6, tohum=3, n=7, res=.12), bulut('blB', 1.1, dokulu('blt2', '#ffc6d6', None, 1., 3., 0, 0, .4, 0, .25), 5, 7, .12)]
C2 = Vector((-.95, .35, 0)); S2 = Vector((.72, -.70, .31))      # 6-9. planlar: inek ayakta, daire yerde

def uzan(hedef, hyaw, heg=0., kalk=0., pos=KONUM, yaw=.45, p=(0, -.56, .22)):
    """agiz hedefe degsin diye gereken hp"""
    L_ = Matrix.Rotation(-yaw, 3, 'Z') @ (Vector(hedef)-Vector(pos)); R = Matrix.Rotation(hyaw, 3, 'Z') @ Matrix.Rotation(heg, 3, 'X'); return L_-(R @ Vector(p))-Vector(I.BAS)-Vector((0, 0, kalk))
def adimlar(s, a=.17, dolu=.62):
    """s: yurunen yol / devir (adim fazi); 4 ayak hedefi"""
    B = [(-.40, -.55), (.40, -.55), (-.48, .72), (.48, .72)]; r = []
    for i, (x, y) in enumerate(B):
        p = (s+(0, .5, .5, 0)[i]) % 1.; r.append((x, y-a+2*a*p/dolu, .12) if p < dolu else (x, y+a-2*a*(p-dolu)/(1-dolu), .12+.13*sn(pi*(p-dolu)/(1-dolu))))
    return r
_V0 = np.empty(len(I.b.data.vertices)*3); I.b.data.vertices.foreach_get('co', _V0); _V0 = _V0.reshape(-1, 3); _sk = [0.]
def sisir(k):      # gobek sismesi: yalniz orta govde genisler (tasma ve boyun yerinde kalir)
    if abs(k-_sk[0]) < 1e-4: return
    _sk[0] = k; w = 1+2.5*k*np.exp(-((_V0[:, 1]-.42)/.62)**2)*sst(-1.0, -.3, _V0[:, 1]); P = _V0.copy(); P[:, 0] *= w; P[:, 2] = .63+(P[:, 2]-.63)*(1+(w-1)*.62); I.b.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); I.b.data.update()
CIM2 = cimen('cim2', 2300, (-2.3, 2.5), (-5.0, -3.4), yer, '#3a9a4c', '#a4e05a', .17, .0085)

def pose(f):
    goster_(); sh = 1+sum(f > c for c in KESME); g = f-((0,)+KESME)[sh-1]; isik1(); abocek(f); show(YL, True); TZ(f, -99); IZ(f, -99); ter(f, 0); tutam((0, 0, -9), sc=0.); cicek((0, 0, -9), sc=0.); TS.location = (1.36, -1.12, .10); TS.rotation_euler = (0, .28*11, 0); show([IP, ILM]+HAL+GTP, False); sisir(0.); I.ici.scale = (.95, .86, .30); I.ici.location = (0, -.25, .215); gozyasi(f, 0); show([_on], sh == 11); show(tree(KUSB)[1:], sh == 11); show(tree(KSER)[1:], False); KSER.scale = (1, 1, 1); yakit(1.); D.pose(INIS, f=f, mercek=0); Isin_.pose(f, (0, 0, 0), 0.); show(BUL, sh == 10); AY.location = (34, 105, 50); AY.scale = (1, 1, 1); setglow(AY.data.materials[0], 1.15)
    show(tree(KOS)[1:], sh <= 2); KBUR.rotation_euler = (0, 0, 0); KBUR.location = (0, -.545, .335); KBOY[-1].scale = KBOY[1].scale = (1, 1, 1); KCAN.rotation_euler = (0, 0, 0); I.sap.scale = (.02,)*3; sondur(1)
    ne = .012*sn(f*.15); ik = dict(lid=max(.42, kirp(f, 34, 104, 150, 226, 330, 372, 432, 505, 588, n=3.5)), kasy=.1, mutlu=False); G = gevis(f); KM = dict(yaw=-.1, lid=kirp(f, 22, 70, 146, 210, 318, 360, 440, 580)); direk_kus(DIREK, **KM); D.pose(INIS, f=f, mercek=0)
    if sh == 1:      # kilikli daire tepeden iner, inegin yanina kurulur
        t = ur(g, 1, 15); P = INIS+Vector((.25*(1-t), 0, 1.75*(1-t)**1.6)); z = yay(g, 15, -.13, .8, .16); D.pose(P, egy=.16*(1-t)*sn(g*.5)+.05*t+yay(g, 15, .05, .7, .12), f=f, ez=z, kol=.2, mercek=0); KCAN.rotation_euler = (0, .5*math.exp(-max(0, g-15)*.08)*sn(g*.6), 0)
        s_ = yum(g, 26, 32); uzayli(None, .2, L=(-.28, -.26, .22), R=(.28, -.26, .22), mo=0, mc=.8, gx=-.9*s_, gz=.1*s_, kasy=.9*s_, lid=kirp(g, 24, 42), ab=.4*sn(g*.7)*(1-t), ez=ne+yay(g, 15, -.14), yan=.05*sn(max(0, g-34)*.5)*(g > 34)); TZ(f, 15, (INIS.x, INIS.y-.1, 0), 1., 18)
        b = yum(g, 34, 46); I.pose(KONUM, ez=ne+yay(g, 15, .02), hyaw=-.33+.62*b, gx=k_(g, (22, 0), (27, .9), (46, .4)), sapt=f*.4, kuy=.6*sn(f*.15), **ik, **G); KM['yaw'] = .2; KM['gz'] = -.4*yum(g, 14, 20); direk_kus(DIREK, gx=.4, **KM); camera((1.35-.15*t, -7.5, .75), (.24, -.2, 1.32), 35.-1.*yum(g, 10, 56), fst=5)
    elif sh == 2:    # yakin: 'moo?'  inek boynuzu yer, burun duser
        hy = k_(g, (4, .35), (18, .62)); H1 = INIS+Vector((-.30, -.24, 1.24)); a = uzan(H1+Vector((-.42, -.05, .02)), hy); b = uzan(H1+Vector((-.03, .0, .0)), hy); w = yum(g, 4, 18); hp = Vector((0, 0, 0)).lerp(a, w).lerp(b, yum(g, 22, 29)).lerp(a+Vector((.14, 0, -.12)), yum(g, 32, 40)); ca = k_(g, (18, 0), (25, 1.2), (28, 1.2), (31, 0)); G = gevis(f, w*0+yum(g, 40, 46)); G['ca'] = max(G['ca'], ca) if g > 17 else .1
        I.pose(KONUM, ez=ne, hyaw=hy, hp=hp, gx=k_(g, (2, .4), (12, .9), (36, .8), (44, .2)), heg=-.06*w, sapt=f*.4, **ik, **G); D.pose(INIS, egy=.05-.07*yum(g, 29, 32)*(1-yum(g, 32, 38))+yay(g, 32, .05, .9, .15), f=f, kol=.2, mercek=0)
        if g >= 30: show(tree(KBOY[-1])[1:], False); show(tree(KSER)[1:], True); q = I.agiz((.02, -.60, .215)); KSER.location = q; KSER.rotation_euler = (0, 1.2+.2*G['cx'], I.k.root.rotation_euler.z+.45)
        dus = max(0, g-36); KBUR.location = (.02*dus, -.545-.06*min(dus, 5), .335-.0085*dus**2); KBUR.rotation_euler = (0, .07*dus, 0); 
        if dus > 11: show(tree(KBUR)[1:], False)
        k1 = yum(g, 30, 33); uzayli(None, .2, L=(-.28, -.26, k_(g, (30, .22), (34, .34))), R=(.28, -.26, k_(g, (30, .22), (34, .34))), mo=k_(g, (3, .1), (6, .7), (13, .7), (16, .05), (30, .05), (34, .75), (44, .6)), mc=1-1.7*k1, dis=.8, gx=k_(g, (12, 0), (16, -.8), (29, -1), (38, -.9), (44, 0)), gz=k_(g, (12, .1), (28, .5), (38, .3)), kasy=k_(g, (1, .6), (28, .9), (33, 1.3)), kas=.4*k1, lid=kirp(g, 9, 40, 43), gor=.76-.22*k1, pup=.5-.15*k1, ez=ne+yay(g, 31, .08), yan=.04*sn(g*.5)*(g < 16))
        camera((.55, -6.4, 1.35), (.41, -.6, 1.10), 28.2, fst=4)
    elif sh == 3:    # inek yakin, kartonu cigner; tepeden kement iner
        z = k_(g, (6, 2.9), (30, 1.55), (36, 1.18)); D.pose((-.35, -.3, 4.2), f=f, mercek=0); I.pose(KONUM, ez=ne+yay(g, 38, .015), hyaw=-.36, gz=.5*yum(g, 20, 24)*(1-yum(g, 28, 32)), sapt=f*.4, kuy=.6*sn(f*.15), **ik, **gevis(f, 1.2)); show(tree(KSER)[1:], True); KSER.location = I.agiz((.12+.05*G['cx'], -.55, .20)); KSER.rotation_euler = (0, 1.0+.25*G['cx'], .3); yut = yum(g, 41, 46); KSER.location = Vector(KSER.location).lerp(I.agiz((.02, -.38, .20)), yut); KSER.scale = (max(.01, 1-yut),)*3; show(tree(KSER)[1:], yut < .97)
        hc = I.M @ Vector((0, .02, .5)); s_ = yum(g, 32, 40)
        if s_ < .98: c = Vector((hc.x, hc.y, z+.75*(1-0)))-Vector((0, 0, .55*s_)); ilmek(c+Vector((.03*sn(g*.3), 0, 0)), .76-.12*s_, (0, -.18*s_, 1)); top = c+Vector((0, .6, .0))
        else: top = ilmek_boyun(1.16-.06*yum(g, 40, 44))
        ip(top, (top.x+.1, top.y+.05, 4.4), 0, .02*yum(g, 41, 44), g); gizle(D.root); direk_kus(DIREK, gz=k_(g, (8, 0), (14, .9), (34, .2)), gx=-.5, kasy=.8*yum(g, 8, 14), **KM); camera((-1.0, -6.3, 1.45), (-.36, -.6, 1.38), 25.5, fst=4)
    elif sh == 4:    # ip gerilir; inek kalkar (umut!), sonra sakin sakin yurur: daire balon
        ka = .5*back(yum(g, 20, 34), 1.1) if g > 20 else 0; yol = max(0, g-38)*.030*ur(g, 38, 44) if g < 44 else .09+(g-44)*.030; s_ = yol/(.34/.62); yw = .45+.55*yum(g, 34, 46); dy = Vector((sn(.95), -cs(.95)*.35, 0)); C = KONUM+Vector((-.25, .15, 0))+dy*yol; bob = .025*abs(sn(s_*TAU))*(g > 40)
        I.pose(C, yaw=yw, kalk=ka+bob, ez=ne, hyaw=-.45+.10*sn(s_*TAU)*(g > 40), hp=(0, 0, .02*sn(s_*2*TAU)*(g > 40)), gx=.2, ay=adimlar(s_) if g > 38 else None, sapt=f*.4, kuy=.6*sn(f*.3), **ik, **G); top = ilmek_boyun(1.12)
        cek = yum(g, 40, 50); P = Vector((-.55, .1, 3.15)).lerp(C+Vector((-.42, .25, 3.0)), cek)+Vector((.05*sn(g*.4)*(1+cek), 0, .05*sn(g*.55)+.10*math.exp(-abs(g-24)*.2))); P.x += -.20*math.exp(-max(0, g-44)*.06)*sn(max(0, g-44)*.28)*(g > 44)
        eg = -.10*(1-cek)+.05*sn(g*1.9)*(1-yum(g, 18, 24))+cek*(.26*sn((g-44)*.28+.6)); D.pose(P, egy=eg, f=f, kol=1., mercek=0); u = yum(g, 25, 31)*(1-cek); sk = yum(g, 46, 52)
        uzayli(None if u > .02 else 'kol', 1., **(dict(L=(-.36, -.22, .30+.30*u+.05*sn(g*.9)), R=(.36, -.22, .30+.30*u-.05*sn(g*.9))) if u > .02 else {}), mo=.8+.15*sn(g*.5), mc=-.6+1.6*u-.2*sk, dis=1-.6*sk, kas=-1.3*(1-u)*(1-sk)+1.2*sk, kasy=.8*u+.9*sk, lid=.28*(1-u)*(1-sk), gz=-.8*u-.4*sk, gx=.5*sk*sn(g*.3), gor=.76-.2*sk, ab=.3*sn(g*.8)); yakit(k_(g, (1, .7), (80, .30))); ter(f, 1-u); ip(top, D.M @ Vector((0, 0, -.27)), .0, .035*(1-u)*(1-cek)+.01, g)
        direk_kus(DIREK, gx=k_(g, (1, -.7), (80, .3)), gz=.5, kasy=.7, **KM); cx_ = -.50+.68*yum(g, 46, 82); camera((cx_*.8+.25, -9.3, 1.5), (cx_, 0, 1.98), 33.5, fst=5)
    elif sh == 5:    # gosterge kirmizi, isiklar soner, 'eyvah'
        P = Vector((0, 0, 3.1))+Vector((.03*sn(g*.4), 0, .03*sn(g*.6)-.05*yum(g, 26, 32)-.10*max(0, g-39)**1.7*.3)); v = max(0, k_(g, (1, .32), (24, .03), (27, 0))); so = 1-yum(g, 26, 29)*(.4+.6*ur(g, 28, 33)); D.pose(P, egy=.05*sn(g*.35), kol=k_(g, (26, 1), (30, .3), (33, .9), (36, .3), (39, .9)), f=f, mercek=.1); sondur(so if g < 26 or g > 33 else (.2 if g % 4 < 2 else .8)); yakit(v, (f//4) % 2 == 0)
        a = yum(g, 6, 11); b = yum(g, 27, 31); d = yum(g, 37, 41); kl = k_(g, (26, 1), (30, .3), (33, .9), (36, .3), (39, .9)); uzayli('kol' if g < 7 else 'tek', kl, L=None if g < 7 else (-.27, -.30, .20+.04*sn(g*.8)*b), mo=k_(g, (1, .6), (7, .15), (24, .3), (30, .6), (37, .2), (41, 1.1)), mc=-.5, gx=-.9*a*(1-b)+.1*b, gz=k_(g, (6, -.2), (11, -.5), (27, -.5), (31, -.8), (37, 0)), kas=-1*(1-a)+1.2*a, kasy=1.1*a, lid=kirp(g, 17, 20), gor=.76-.22*max(a*(1-b)*.6, d), pup=.5-.2*d, at=.5*b, ab=.15*sn(g*.7), ez=ne+.06*d); ter(f, 1-b)
        kp = .022*max(0, g-29)**2; ip((P.x+.05, P.y, 3.1-.28-kp), (P.x+.5-.2*kp, P.y, .6-kp), 0, .01, g); gizle(I.root, DK, KU.root, TS); camera((-.75, -4.7, 3.75), (0, 0, 3.55), 21.5, fst=3.5)
    elif sh == 6:    # duser: pof. kol cit cit, olmuyor; aglar. arkada inek otluyor
        t = min(1, g/7); P = S2+Vector((0, 0, 1.9*(1-t**2))) if g < 7 else S2+Vector((0, 0, .15*max(0, 1-((g-10)/3)**2))); D.pose(P, egy=.10*(1-t)-.06*(g >= 7)+yay(g, 7, .06, .8, .13), f=f, ez=yay(g, 7, -.16, .8, .16), kol=k_(g, (16, .3), (18, 1), (20, .3), (22, 1), (24, .3), (27, .3)), mercek=0); sondur(0); yakit(0); TZ(f, 7, (S2.x, S2.y-.1, 0), 1.05, 18)
        kl = k_(g, (16, .3), (18, 1), (20, .3), (22, 1), (24, .3), (27, .3)); c = yum(g, 28, 34); hic = .5+.5*sn((g-30)*.75); uzayli(None if c > .02 or g < 13 else 'tek', kl, L=Vector((-.28, -.27, .22)).lerp(Vector((-.21, -.36, .33)), c), **({} if 0 < g-12 and c <= .02 else dict(R=Vector((.28, -.27, .22)).lerp(Vector((.21, -.36, .33)), c))), mo=k_(g, (6, 1.), (9, .1), (26, .15), (32, .5+.25*hic)), mc=-.9, mw=1+.1*c, kas=.4+.9*c, kasy=.3+.3*c, lid=max(.96*(6 < g < 12), .45*c+.12*hic*c), gz=-.4+.2*c, gx=0, gor=.76, at=.3+.7*c, ez=ne+yay(g, 7, -.2)-.03*hic*c, by=.05*c); gozyasi(f, c)
        q = uzan((C2.x+.70, C2.y-1.6, .16), -.15, .75, .5, C2, .55); I.pose(C2, yaw=.55, kalk=.5, ez=ne, hyaw=-.15+.45*yum(g, 38, 50), heg=.75-.55*yum(g, 36, 48), hp=q.lerp(Vector((0, 0, -.1)), yum(g, 36, 48)), gx=.7*yum(g, 42, 48), gz=-.3, sapt=f*.4, kuy=.6*sn(f*.15), **ik, **G); makarna(.95 if g > 30 else 0, g)
        direk_kus(DIREK, gx=.3, gz=-.6, **KM); camera((1.7, -6.9, 1.15), (.17, -.3, 1.08), 30.5, fst=4)
    elif sh == 7:    # inek egilir bakar, kucuk gegirti: gosterge kipirdar -> fikir!
        A0 = S2+Vector((-.62, -.10, .92)); hy = .55; hp = uzan(A0, hy, .16, .5, C2, .55); b0 = 24; ca = k_(g, (b0-7, .1), (b0-3, .35), (b0, 1.1), (b0+8, .9), (b0+12, 0)); sis = .04*yum(g, 8, b0-2)*(1-yum(g, b0, b0+5)); hq = uzan(A0+Vector((-.25, 0, .25)), hy-.1, .1, .5, C2, .55).lerp(hp, yum(g, 1, 12)); G = gevis(f, 1-yum(g, 8, 12)+yum(g, 44, 50)); G['ca'] = max(G['ca'], ca) if 14 < g < 38 else G['ca']; I.pose(C2, yaw=.55, kalk=.5, ez=ne, hyaw=hy, heg=.16-.10*yum(g, b0-7, b0-2)*(1-yum(g, b0, b0+4)), hp=hq, gx=.3, gz=-.1, sapt=f*.4, kuy=.6*sn(f*.15), **ik, **G); sisir(sis)
        ruz = yum(g, b0+2, b0+6)*(1-yum(g, b0+14, b0+20)); v = .46*back(yum(g, b0+8, b0+16), 1.5) if g > b0+8 else 0; D.pose(S2, egy=-.05+.05*ruz*sn(g*1.5), egx=0, f=f, kol=.3, mercek=0, kubbe=.78); sondur(yum(g, b0+10, b0+16)*.8); yakit(v)
        c = 1-yum(g, 10, 15); m1 = yum(g, 40, 44); fk = yum(g, 54, 57); uzayli(None, .3, yaw=-.12, L=Vector((-.21, -.36, .33)).lerp(Vector((-.28, -.28, .24)), 1-c), R=Vector((.21, -.36, .33)).lerp(Vector((.28, -.28, .24)), 1-c).lerp(Vector((.36, -.24, .72)), fk), mo=k_(g, (1, .5), (12, .08), (b0+2, .1), (b0+5, .5), (b0+14, .3), (44, .25), (54, .2), (57, .9)), mc=k_(g, (1, -.9), (40, -.3), (54, 0), (57, 1)), dis=fk, mw=1, kas=1.2*(1-m1), kasy=.4+.5*m1+.4*fk, lid=max(.45*c, .97*ruz, kirp(g, 47, 50)), gx=k_(g, (10, 0), (15, -.7), (36, -.6), (40, -.95), (45, -.95), (48, -.7), (53, -.5), (57, 0)), gz=k_(g, (10, -.2), (15, .5), (36, .4), (40, -.6), (45, -.6), (48, .6), (54, .5)), gor=.76+.08*fk, pup=.5+.1*fk, at=k_(g, (10, 1), (18, .5), (50, .3), (56, 0)), ab=.9*ruz+.3*sn(g*.9)*(1-yum(g, 57, 64))*fk, yan=.12*ruz, ez=ne+yay(g, 56, .10)); gozyasi(f, c); makarna(k_(g, (1, .95), (12, 0)), g)
        gegir(f, KESME[5]+b0+1, I.agiz((0, -.62, .15)), S2+Vector((.25, -.05, .75)), .62, 13, 4); direk_kus(DIREK, gx=.5, gz=-.7, **KM); gizle(TS); camera((-.35, -6.4, 1.35), (.26, -.6, 1.18), 29.5, fst=4)
    elif sh == 8:    # ot yedirir: tutam tutam; gobek siser
        A0 = S2+Vector((-.60, -.16, .98)); hy = .62; hp = uzan(A0, hy, .12, .5, C2, .55); n_ = min(2, (g-1)//13); q = (g-1)-13*n_ if g <= 39 else 99; al = yum(q, 1, 7); ye_ = 7 < q < 12; ca = k_(q, (2, 0), (6, .9), (8, .9), (11, 0)) if q < 99 else 0; sis = .10*yum(g, 8, 12)+.12*yum(g, 21, 25)+.16*yum(g, 34, 40)+.02*sn(g*.9)*yum(g, 38, 42); G = gevis(f*2.0, .8*(q > 10)); G['ca'] = max(ca, G['ca'] if q > 10 else .05)*(1 if g < 44 else 0); I.pose(C2, yaw=.55, kalk=.5+.04*sis, ez=ne, hyaw=hy, heg=.12-.14*yum(g, 44, 50), hp=hp.lerp(hp+Vector((-.02, .16, .10)), yum(g, 42, 50)), gx=.5, gz=-.1, sapt=f*.4, kuy=.6*sn(f*.3), **ik, **G); sisir(sis)
        ka = yum(g, 44, 52); D.pose(S2, egy=-.05, f=f, kol=.3, mercek=0, kubbe=.78*(1-ka)); sondur(.7); yakit(.46); h = D.M.inverted() @ I.agiz((0, -.62, .19))-UT; el = Vector((-.10, -.38, .24)).lerp(h+Vector((.05, -.02, -.10)), al*(1-yum(q, 9, 12))) if q < 99 else Vector((-.24, -.30, .24)); son = yum(g, 41, 46)
        uzayli(None, .3, yaw=-.15*(1-son), L=el.lerp(Vector((-.24, -.30, .24)), son), R=Vector((.02, -.40, .25+.03*sn(g*1.2))).lerp(D.topuz(.3)-UT, son), mo=.45+.25*abs(sn(g*.4)), mc=1, dis=.9, kasy=.8, kas=-.3*son, gx=k_(g, (1, -.7), (42, -.8), (50, -.5)), gz=.45, lid=kirp(g, 20), gor=.82, pup=.56, ab=.3*sn(g*.8), ez=ne+.03*sn(g*.9), yan=-.10*al*(q < 12), at=0)
        hL = D.M @ U.dunya(U.el[-1].location+Vector((0, -.05, 0))); tutam(hL, (-.35, -.25, 1) if q > 2 else (0, -.2, 1), (0 if q >= 10 or q == 99 else 1.) if q < 99 else 0.); direk_kus(DIREK, gx=-.3, gz=-.5, kasy=yum(g, 34, 40), **KM); camera((1.15, -7.6, .95), (.05, -.2, 1.38), 32.5-.6*yum(g, 1, 54), fst=5); gizle(TS)
    elif sh == 9:    # DEV gegirti: daire firlar
        A0 = S2+Vector((-.62, -.10, .98)); k0 = 1-yum(g, 0, 10); hy = .60+.02*k0; hp = uzan(A0, .60, .02, .5, C2, .55); hp = hp.lerp(uzan(S2+Vector((-.60, -.16, .98)), .62, .12, .5, C2, .55)+Vector((-.02, .16, .10)), k0); b0 = 15; gr = yum(g, 3, b0-2)*(1-yum(g, b0, b0+4)); ca = k_(g, (b0-4, .1), (b0, 2.5), (b0+20, 2.1), (b0+26, 0)); sis = .40*(1-yum(g, b0, b0+18))+.03*sn(g*1.9)*(g < b0+16); acik = yum(g, b0-1, b0+2)*(1-yum(g, b0+20, b0+25)); G = gevis(f, yum(g, 42, 48)); G['ca'] = max(ca, G['ca'] if g > 41 else 0); I.pose(C2, yaw=.55, kalk=.5+.03*acik*sn(g*2.6), ez=ne, hyaw=hy, heg=-.22*gr+.10*acik-.02*k0, hp=hp+Vector((0, .20*gr-.05*acik, .12*gr)), uc=.55*acik+.1*acik*sn(g*2.1), gx=.4, gz=.2*yum(g, 34, 40)*0, sapt=f*.4, kuy=.9*sn(f*.9)*acik, **ik, **G); sisir(sis)
        if ca > 1: I.ici.scale = (1.0, .84, .30+.36*(ca-1)); I.ici.location = (0, -.235, .215-.045*(ca-1))
        fr = max(0, g-(b0+7)); P = S2+Vector((.020*sn(g*2.7)*(g > b0)*(fr < 1)+.003*fr**1.6, 0, .012*fr**2.25)); D.pose(P, egy=-.05+.06*sn(g*1.7)*(b0 < g)*(fr < 6)+.10*yum(fr, 2, 10), f=f*2, kol=.3+.7*yum(g, b0+4, b0+8), ez=-.12*yum(g, b0+2, b0+7)*(fr < 1)+.12*(fr >= 1)*math.exp(-fr*.1), mercek=yum(g, b0+5, b0+8)); sondur(.7+.3*yum(g, b0, b0+6)); yakit(.46+.54*yum(g, b0+2, b0+8))
        uzayli('tek', .3+.7*yum(g, b0+4, b0+8), L=(-.27, -.30, .24), mo=k_(g, (1, .3), (b0, .4), (b0+4, 1.), (b0+20, 1.)), mc=k_(g, (1, .8), (b0+1, -.2), (b0+8, .9)), dis=.9, lid=max(kirp(g, 8), .5*yum(g, b0, b0+3)*(1-yum(g, b0+6, b0+9))), kasy=1.1, gx=-.6*(1-yum(g, b0+4, b0+8)), gz=.3, gor=.68, ab=.6*acik+.3*sn(g*1.5)*acik); gegir(f, KESME[7]+b0, I.agiz((0, -.64, .12)), S2+Vector((.60, -.05, .72)), 1.15, 15, 5)
        if 0 <= g-b0 < 24: t = (g-b0)/24; show(tree(KSER)[1:], True); KSER.location = Vector(A0)+Vector((1.35*t, .35*t, 2.5*t-1.0*t*t)); KSER.rotation_euler = (0, t*9, .3)
        IZ(f, KESME[7]+b0+7, (S2.x, S2.y-.05, .05), 1.35, 24); direk_kus(DIREK, gx=k_(g, (b0, -.3), (b0+16, .4)), gz=k_(g, (b0, -.5), (b0+16, 1), (54, 1)), kasy=acik, yan=.10*acik*sn(g*1.3), **KM); gizle(TS); k = .03*acik*sn(g*2.9); kk = yum(g, 0, 12); camera((1.15-.20*kk, -7.6-.3*kk, .95-.10*kk+k), (.05+.12*kk, -.2, k_(g, (0, 1.38), (12, 1.42), (b0+7, 1.42), (b0+22, 1.68))+k), 31.9+2.6*kk, fst=5)
    elif sh == 10:   # ayin onunde el sallar, elinde ot
        P = Vector((.10+.002*g, .075*g, 12.+.016*g+.03*sn(g*.25))); D.pose(P, egy=.10*sn(g*.16), f=f, kol=.6, mercek=1); w = .16*sn(g*.75); uzayli(None, .6, L=(-.22, -.33, .30), R=(.29+w*.45, -.24, .74-abs(w)*.25), dr=(.10, 0, -.10), mo=.55+.2*sn(g*.4), mc=1, dis=.9, kasy=.9, kas=.2, gz=-.5, gx=-.1, lid=kirp(g, 14, 32), gor=.84, pup=.6, ab=.3*sn(g*.4), yan=.07*sn(g*.375), ez=ne+.02*sn(g*.75)); tutam(D.M @ U.dunya(U.el[-1].location+Vector((0, -.05, 0))), (-.15, -.2, 1), .95); yakit(1.)
        BUL[0].location = (-2.3-.01*g, 11., 10.3); BUL[1].location = (1.9-.02*g, 13., 11.6); AY.location = (-5.2, 105, 27.); AY.scale = (1.6,)*3; setglow(AY.data.materials[0], .85); gizle(I.root, KU.root, DK, CIM, TS); camera((.55, -5.6, 11.6), (.05, 1, 12.62), 24.5, fst=5)
    else:            # sessizlik... pof: geri dondu, onlukle ot yemeye
        b0 = 21; t = ur(g, 11, b0); P = INIS+Vector((.10*(1-t), 0, 4.6*(1-t)**1.5)); D.pose(P if g < b0 else INIS, egy=.05+.08*(1-t)*sn(g*.6)+yay(g, b0, .05, .8, .14), f=f, kol=.2, ez=yay(g, b0, -.13, .8, .16), kubbe=.78*back(yum(g, 25, 31), 1.2) if g > 25 else 0, mercek=0); TZ(f, KESME[9]+b0, (INIS.x, INIS.y-.1, 0), 1., 18); G = gevis(f, 1.25); c = yum(g, 36, 40)
        is_ = yum(g, 29, 32)*(1-yum(g, 35, 38)); el = Vector((-.12, -.36, .22)).lerp(Vector((-.05, -.36, .28)), is_); uzayli(None, .2, L=el, R=(.26, -.29, .22), cx=G['cx']*c, mo=max(k_(g, (22, .4), (27, .4), (31, .95), (34, .95), (37, 0)), 0)*(1-c)+c*(.12+.09*cs(f*CIG)), mc=.9, mw=1-.12*c, dis=.6*(1-c), kasy=.8, gx=k_(g, (24, -.1), (27, -.6), (44, -.5), (50, 0)), gz=k_(g, (28, -.5), (38, .2)), lid=max(kirp(g, 26, 47), .25*c), gor=.82, pup=.58, ab=.25*G['cx']*c+yay(g, b0, .3), ez=ne+yay(g, b0, -.14)+.018*cs(f*CIG)*c, yan=.05*G['cx']*c); yakit(.9)
        tutam(D.M @ U.dunya(U.el[-1].location+Vector((0, -.05, 0))), (-.12, -.20-.3*is_, 1), .95-.25*yum(g, 34, 36)); I.pose(KONUM, ez=ne+yay(g, b0, .02), hyaw=-.30+.42*yum(g, 24, 36), gx=k_(g, (20, 0), (25, .9), (40, .3)), sapt=f*.4, kuy=.7*sn(f*.15), hyan=.035*G['cx'], **ik, **G)
        direk_kus(DIREK, yan=.07*G['cx'], gx=k_(g, (12, 0), (18, .4)), gz=k_(g, (8, 0), (13, .9), (21, -.4)), **KM); camera((-.75, -8.1, .95), (.21, 0, 1.46), 32.5, fst=5)
if __name__ == '__main__': calistir(pose)
