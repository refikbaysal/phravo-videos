"""UYKUSUZ AY 3: SABAH - Minik, erkenci Gunes dogmak ister ama Ay hala uyuyor ve gokte yer dar. Koyunlar Ay'i uyandirmaya kiyamaz; Ay ile Gunes ilk kez karsilasir.
1  1-58    Gunes ufuktan firlar, isinir, yukselir: tok! Ay'in yanagina carpar
2  59-120  Ay'i iter; uyuyan Ay kolunu atip onu oyuncak ayi gibi sarar
3  121-168 Gunes koyunlarin tepesinde tepinir; Pitir 'sss' der
4  169-228 koyunlar Ay'i sirtlayip parmak ucunda tasir; tokezleme
5  229-280 Ay gozunu acar: burun buruna. Ikisi de donakalir
6  281-346 Ay kollarini acar, Gunes sarilir; sevgiden buyumeye baslar
7  347-414 tutulma: Ay'in cevresinde Gunes'in isinlari, yildizlar; koyunlar alkislar
8  415-488 cak! Ay ufkun ardina iner (takkesi gorunur kalir), kocaman Gunes yukselir; gok sabaha doner
9  489-592 ilk bolumun ilk karesi, gunduz: Gunes kapidan gecen koyunlari sayar... ve onun da uykusu gelir. Pitir kameraya bakar"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koyun_kit import *
KARE = 592
KESME = (58, 120, 168, 228, 280, 346, 414, 488)
POZ = [(58, 1.), (59, .89), (120, .89), (121, 1.03), (168, 1.03), (169, .93), (228, .93), (229, .84), (280, .84), (281, .86), (346, .86), (347, .95), (372, 1.12), (414, 1.10), (415, 1.05), (440, .95), (488, .95), (489, .95), (592, 1.)]
KAPAK = 384
P, T, S, M = PITIR, TOPAK, SIRIK, MINIK; H = lambda x, y: float(tepe_h(x, y)); g_ = kirp
def yer(x, y, z=0.): return Vector((x, y, H(x, y)+z))
nef = lambda f, q=0.: .018*sn(f*.17+q)
# ---------------------------------------------------------------- Gunes: tabani z=0, yaricap .5
m_gun, _n, _o = newmat('gunm'); _tc = _n('ShaderNodeTexCoord'); _t = _n('ShaderNodeTexNoise', Vector=_tc.outputs[3], Scale=3.2, Detail=3.); _c = _n.ramp(_t.outputs[0], [(.35, '#ff9d1a'), (.65, '#ffc02e')]); _t2 = _n('ShaderNodeTexNoise', Vector=_tc.outputs[3], Scale=16., Detail=2.); GB = _n('ShaderNodeBsdfPrincipled', Roughness=.6, i0=_c); _n.set(GB, 'Emission Color', _c); _n.set(GB, 'Emission Strength', .3); _n.set(GB, 'Sheen Weight', .2); _n.set(GB, 'Normal', _n('ShaderNodeBump', Strength=.3, Distance=.015, Height=_t2.outputs[0]).outputs[0]); _n.set(_o, 0, GB.outputs[0])
m_el = dokulu('gunel', '#ff7a1c', '#ff9432', .6, 5, .2, .01, .1, .1, .18); m_is = [dokulu('gis%d' % i, a, b, .55, 5, .2, .01, .1, .15, .30) for i, (a, b) in enumerate((('#ff6f1c', '#ff8d2a'), ('#ffc62e', '#ffdd55')))]
class Gunes:
    def __init__(s):
        s.k = K = Karakter('gun', lambda Q: ell(Q, (0, 0, .5), (.5, .45, .49)), (-.6, -.55, -.08), (.6, .55, 1.08), .022, m_gun, yuz=(0, .56), aral=.158, gr=.118, agz=.245, agw=.13, iris=[(0, '#7a2410'), (.5, '#c2501a'), (1, '#ffb04a')], kapak='#ff8f1e', kasr='#b8400f', kol=(.45, .42), kolr=.042, elr=.095, kolm=m_el)
        s.is_ = []; pr = [(.0, 0), (.095, .015), (.118, .08), (.10, .16), (.055, .23), (.02, .258), (0., .262)]
        for i in range(12): e = empty('isn', K.ic); e.location = (0, .07, .5); o = donel('is', pr, m_is[i % 2], e, 24); o.location = (0, 0, .47); o.scale = (1, .62, 1); s.is_.append((e, i))
        s.band = empty('bnd', K.ic); s.band.location = (0, 0, .80); A = np.linspace(0, TAU, 36, False); bm = kece('bndm', '#19c3bd', '#3fdcd2'); s.bt = tube('bn', [(.395*cs(a), .357*sn(a), 0) for a in A], .042, bm, s.band, True); s.bb = tube('bn2', [(.400*cs(a), .362*sn(a), 0) for a in A], .014, pbr('bndb', '#ffffff', .8), s.band, True); s.bb.scale = (1.085, 1.085, 1)
        for o in (K.ag, K.du): o.data.materials.clear(); o.data.materials.append(pbr('gka', '#7a2410', .6))
        for o in K.yan: o.scale = (1., .2, .62)
        s.par = {k: [sphere('gpr', .095, m_el, K.el[k], (0, 0, 0), 18) for _ in range(3)] for k in (-1, 1)}; s.hep = tree(K.root)[1:]
    def gizle(s): show(s.hep, False)
    def pose(s, pos, don=0., nab=0., uz=1., isi=.3, band=0., parL=None, parR=None, yonL=None, yonR=None, goz=None, **k):
        """don: isin halkasinin donusu, nab: isinlarin nabzi, uz: isin boyu, isi: parlaklik; band: kaymasi (+ asagi)"""
        K = s.k; show(s.hep, True); K.pose(pos, **k); GB.inputs['Emission Strength'].default_value = isi
        for e, i in s.is_: e.rotation_euler = (0, i*TAU/12+don, 0); q = max(.05, uz*(1+.12*sn(nab+i*pi)+.05*sn(nab*.7+i*2.1))); e.children[0].scale = (.9+.1*uz, .62, q)
        s.band.location = (0, -.02*band, .80-.10*band); s.band.scale = (1+.12*band, 1+.12*band, 1); s.band.rotation_euler = (.10*band-.06, .22*band, 0)
        for h, tq, q, yn in ((-1, k.get('L'), parL, yonL), (1, k.get('R'), parR, yonR)):
            show(s.par[h], tq is not None and q is not None)
            if tq is None or q is None: continue
            e = K.el[h]; z = (Vector(yn) if yn else e.rotation_quaternion @ Vector((0, 0, 1))).normalized(); y = Vector((0, 1, 0)); y = (y-z*y.dot(z)).normalized() if abs(y.dot(z)) < .95 else Vector((0, 0, 1)); x = y.cross(z).normalized(); y = z.cross(x); e.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
            for i, (o, v) in enumerate(zip(s.par[h], q)): v = max(0, v); t = (i-1)*-h; o.location = (t*.058, -.007, .045+.072*v); o.scale = (.34, .34, .30+.72*v); o.rotation_euler = (0, t*.22*v, 0)
        if goz: tekgoz(K, goz, k.get('mutlu', False))
GN = Gunes()
# ---------------------------------------------------------------- gok, isik: m 0 gece .. 1 sabah, e tutulma
my, _n, _o = newmat('yil3'); YG = _n('ShaderNodeMixShader', i0=1., i1=_n('ShaderNodeBsdfTransparent').outputs[0], i2=_n('ShaderNodeEmission', Color=lin('#fff1c4'), Strength=2.4).outputs[0]); _n.set(_o, 0, YG.outputs[0]); YIL.data.materials.clear(); YIL.data.materials.append(my)      # yildizlar saydamlasarak soner
def _ramp(o): return [n for n in o.data.materials[0].node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp.elements
def _yrd(renkler): return [np.array(lin(x)) for x in renkler]
GR = _ramp(GOK); G0 = _yrd(('#a06be0', '#7a55dc', '#4438b8', '#20206e')); G1 = _yrd(('#ff9fb0', '#c987e6', '#7f6ee8', '#4a50c8')); G2 = _yrd(('#ffd29a', '#ffd0c4', '#7fbcff', '#3f86e8')); GE = _yrd(('#e07a8c', '#7a48b8', '#33298c', '#17164f'))
BR = [_ramp(o) for o in BLT]; B0 = [[np.array(e.color) for e in b] for b in BR]; B2 = _yrd(('#ffd9d2', '#fff3ea')); UR = [_ramp(o) for o in UZAK]; U0 = [[np.array(e.color) for e in b] for b in UR]; U2 = _yrd(('#5f9ad8', '#86b8e8')); TR = _ramp(TEPE); T0 = [np.array(e.color) for e in TR]; T2 = _yrd(('#4fb46a', '#8ad672'))
def _lr(a, b, t): return a*(1-t)+b*t
def hava(m, e=0., c=(0, 0, 1.6), olcek=1.6, k=1.):
    a, b = min(1, m*2), max(0, m*2-1)
    for x, p, q, r_, s_ in zip(GR, G0, G1, G2, GE): x.color = _lr(_lr(_lr(p, q, a), r_, b), s_, e)
    for br, b0 in zip(BR, B0): [setattr(x, 'color', _lr(p, q, m*(1-.7*e))) for x, p, q in zip(br, b0, B2)]
    for br, b0 in zip(UR, U0): [setattr(x, 'color', _lr(p, q, m**1.5*(1-.6*e))) for x, p, q in zip(br, b0, U2)]
    [setattr(x, 'color', _lr(p, q, m)) for x, p, q in zip(TR, T0, T2)]
    yg = max(max(0, 1-m*1.9)**1.2, e); YG.inputs[0].default_value = yg; h = lambda u, v, w=m: '#%02x%02x%02x' % tuple(int(round(int(u[i:i+2], 16)*(1-w)+int(v[i:i+2], 16)*w)) for i in (1, 3, 5)); d = (1-.52*e)*k
    isik(c, key=(250-25*m)*d, kr=h('#fff0dc', '#ffe6c0'), fill=110*d, fr=h('#a9b4ff', '#d3dcff'), rim=(260-40*m)*(1+.5*e), rr=h('#ffe2a8', '#ffc98a'), amb=(.55-.05*m)*(1-.35*e), ar=h('#8f8cf5', '#c4c8f0'), kp=(-3.2, -5.5, 4.5), olcek=olcek); show([GOK, TEPE, CIM], True); show([YIL], yg > .02)
# tutulma halesi: yumusak halka (kameraya bakan disk)
mh, _n, _o = newmat('hale'); _tc = _n('ShaderNodeTexCoord'); _l = _n('ShaderNodeVectorMath', dict(operation='LENGTH'), i0=_tc.outputs[3]); _r = _n.ramp(_n.math('DIVIDE', _l.outputs['Value'], 4.2), [(.0, '#ffffff'), (.36, '#ffffff'), (.55, '#5a5a5a'), (.78, '#141414'), (1, '#000000')]); _e = _n('ShaderNodeEmission', Color=lin('#ffb45a'), Strength=1.); _g = _n('ShaderNodeValue'); _g.outputs[0].default_value = 0.; _n.set(_o, 0, _n('ShaderNodeMixShader', i0=_n.math('MULTIPLY', _r, _g.outputs[0]), i1=_n('ShaderNodeBsdfTransparent').outputs[0], i2=_e.outputs[0]).outputs[0])
HL = mesh('hale', [(0, 0, 0)]+[(4.2*cs(a), 0, 4.2*sn(a)) for a in np.linspace(0, TAU, 64, False)], [(0, 1+i, 1+(i+1) % 64) for i in range(64)], mh); HL.visible_shadow = HL.visible_diffuse = HL.visible_glossy = False
def hale(pos, g, sc=1.): show([HL], g > .01); HL.location = pos; HL.scale = (sc,)*3; _g.outputs[0].default_value = g
KL = Sacil(12, pbr('kalpm', '#ff6f8f', .4, Coat_Weight=.4, Emission_Color='#ff6f8f', Emission_Strength=.3), ornek=duzyuzey('kalp', [(.062*8*.22*sn(t)**3, .062*.5*.22*(13*cs(t)-5*cs(2*t)-2*cs(3*t)-cs(4*t))) for t in (np.arange(26)+.5)*TAU/26], .05, pbr('kalpm2', '#ff6f8f', .4, Coat_Weight=.4, Emission_Color='#ff6f8f', Emission_Strength=.3), None, .012))
TZ = Toz(12, '#fff0d8', .08)
# ---------------------------------------------------------------- yardimcilar
def uay(f, pos, **k):      # uyuyan ay
    ho = sn(f*.105); d = dict(lid=1., mutlu=False, mo=.13+.09*ho, mw=.36, mc=0, egil=.03+.02*ho, ez=.018*ho, kas=.25, kasy=.05*ho, torba=False, sal=-.1+.2*ho, uc=.12*ho); d.update(k); AY.pose(pos, **d)
YAT = {(a, b): (0, -.15 if b < 0 else .10, .03) for a in (-1, 1) for b in (-1, 1)}
def uyku(K, f, x, y, yaw, q=0., z=0., **k): d = dict(kay=-.22-(.26 if K is S else 0), ez=.03*sn(f*.105+q), ayak=YAT, begil=.14, lid=1, mutlu=False, mc=.5, kul=-.4); d.update(k); K.pose(yer(x, y, z), yaw, **d)
def yerel(W, pos, sc=1.): return (Vector(W)-Vector(pos))/sc
KXM = KX+KW/2-.02
def pose(f):
    sh = 1+sum(f > c for c in KESME); bulutlar(f); kapi(0); yayli((0, 0, 0), .5, False); [k.gizle() for k in SURU]; AY.gizle(); GN.gizle(); hale((0, 0, -50), 0); KL(f, 9999); TZ(f, 9999); g = kirp
    m = k_(f, (1, .10), (168, .24), (346, .42), (414, .46), (470, .80), (592, .96)); A0 = Vector((.15, 7.3, -.28))
    if sh == 1:
        hava(m, 0, (0, 5.6, 1.2), 1.45); camera((-.05, -.9, 1.7), (.40, 6, 1.62), 43); C1 = 40; vur = yay(f, C1, 1., .8, .14)
        # firla 1-8, isinma hareketleri 9-26, comel 27-32, yuksel 33-40 tok, geri kay 41-58
        z = k_(f, (1, -.25), (3, .15), (9, .78), (13, .60), (27, .60)) if f < 28 else .60-.16*yum(f, 27, 32) if f < 33 else k_(f, (33, .44), (C1, 1.62)) if f < C1 else k_(f, (C1, 1.62), (C1+5, 1.50), (C1+12, .55), (58, .52)); x = 1.36 if f < 33 else k_(f, (33, 1.36), (C1, 1.14)) if f < C1 else k_(f, (C1, 1.14), (C1+10, 1.36)); js = sn(f*.95); isn = 1 if 9 < f < 27 else 0
        ez = .22*soner(f, 6, 4)*(f >= 6)+(-.24*yum(f, 27, 32) if f < 33 else .22 if f < C1 else -.34*soner(f, C1, 4)*cs((f-C1)*.9))+.07*js*isn
        L, R = ((-.62, -.10, .62+.38*js), (.62, -.10, .62-.38*js)) if f < 27 else ((-.55, .05, .15), (.55, .05, .15)) if f < 33 else ((-.30, -.12, 1.18), (.30, -.12, 1.18)) if f < C1 else ((-.62, -.15, .50+.2*vur), (.62, -.15, .50+.2*vur))
        hm = f < 33; GN.pose((x, 5.45, z+H(1.2, 5.7)+.03*js*isn), don=f*.03, nab=f*.5, uz=.9+.2*isn*js*.3-.35*soner(f, C1, 6)*(f >= C1), yaw=-.18, yan=.10*js*isn-.5*yum(f, C1, C1+3)*(1-yum(f, C1+6, C1+14)), ez=ez, mo=.55 if f < 27 else .1 if f < 33 else .5 if f < C1 else .5*(1-yum(f, C1+8, C1+14)), dis=.8, mc=1. if f < C1 else -.5, kas=-.5 if f < C1 else .6, kasy=.4 if hm else -.3 if f < C1 else .5, pup=.5 if f < C1 else .32, gz=0 if f < 27 else .9 if f < C1+4 else .5, gx=0 if f < 27 else -.5, lid=max(g(f, 15), .9*soner(f, C1, 4)*(f >= C1)), mutlu=False, L=L, R=R)
        uay(f, A0, ez=.018*sn(f*.105)+.035*vur, yan=-.10*yum(f, C1, C1+3)*(1-yum(f, C1+5, C1+16))-.02, sal=-.1+.8*vur, mo=.15+.25*kirp(f, C1+5, n=6), kasy=.6*kirp(f, C1+4, n=8), mw=.38)
        P_k = dict(begil=.10, byan=.24, byaw=-.3); uyku(P, f, -.62, 5.10, .5, 0., .0, **P_k, kul=-.4+.9*kirp(f, C1+2, n=6)); uyku(M, f, .18, 4.75, -.15, 1.)
        TZ(f, C1-1, (1.05, 5.4, 2.55+H(1.2, 5.7)), .8, 12)
    elif sh == 2:
        hava(m, 0, (0, 5.6, 1.2), 1.4); u = yum(f, 59, 120); camera((-.75, 1.0, 1.45), (-.80, 6, 1.12), 39-1.5*u); S0 = 92; it = sn(f*1.1); kol = back(ur(f, S0, S0+7), 1.3); sik = yum(f, S0+5, S0+9); sk2 = yay(f, S0+7, 1., .7, .15)
        px = -1.40+.10*yum(f, 60, 68)+.03*it*(f < S0)+.10*kol*(kol < 2); gp = Vector((A0.x+px, A0.y-1.62-.10*sik, A0.z+.62)); it_ = f < S0
        GN.pose(gp, don=.02*f, nab=f*(.8 if it_ else .3), uz=.8+.15*(it if it_ else 0)-.25*sik, isi=.3+.10*yum(f, 62, 90)*(1-sik), sc=1.12, yaw=(.50*(1-sik)+.12*sik), yan=(.24+.04*it)*(1-sik)-.10*sik, ez=(-.10-.05*it if it_ else -.16*sik+.10*sk2), kas=-1.2 if it_ else .9, kasy=-.5 if it_ else .8, lid=.55*yum(f, 62, 66) if it_ else max(0, g(f, 104, 114)), alt=.4 if it_ else 0, pup=.4 if it_ else .28, mo=.42 if it_ else .30*(1-sik)+.0, dis=1. if it_ else 0, mc=-.1 if it_ else -.35, mw=.9 if it_ else .5, gx=.6 if it_ else k_(f, (S0, 0), (104, 0), (108, -.8), (113, .8), (118, 0)), gz=.1, L=(.18, -.52, .26+.03*it) if it_ else (-.42, -.30, .75+.03*sn(f*.9)), R=(.60, -.30, .36-.03*it) if it_ else (.40, -.34, .78+.03*sn(f*.9)), dirL=(-.1, -.18, -.1))
        el = Vector((-1.95, -.6, 1.9)).lerp(Vector((-.98, -2.32, .92)), min(1.05, kol)); el.z += .5*sn(pi*min(1, max(0, kol))); vis = f >= S0-6
        uay(f, A0, L=el if vis else (-1.95, -.7, .50+1.4*yum(f, 84, S0-6)), dirL=(-.55, -.55, .0), yonL=(1, -.1, -.15) if f > S0+2 else None, parL=(.5, .5, .5), yan=.05*(it*.4+1)*(f < S0)*yum(f, 60, 66)-.05*sik, mc=0 if f < S0+4 else 1., mo=.2+.08*it if f < S0+2 else 0, mw=.40 if f < S0+4 else .7, kas=.25, kasy=.2*sik, mz=.0)
    elif sh == 3:
        hava(m, 0, (0, 4.8, 1.2), 1.3); camera((.05, .05, 1.35), (.02, 4.8, 1.32), 36); tp = abs(sn((f-121)*.42)); SS = 142; sus = back(ur(f, SS, SS+6)); q = ur(f, SS+4, SS+16); gz_ = 1.36+.30*tp*(1-yum(f, SS, SS+5))-.16*q
        GN.pose((.05, 5.55, gz_+H(0, 5.5)), don=.03*f, nab=f*.9, uz=1.0-.3*q, sc=1.05, ez=.10*(tp-.5)*(1-q)-.06*q, kas=-1.1+2.1*q, kasy=.1+.4*q, mo=(.65+.25*sn(f*.85))*(1-yum(f, SS+2, SS+6)), dis=.8, mc=-.2-.5*q, mw=1.-.35*q, pup=.42+.1*q, gz=-.55, gx=k_(f, (121, -.3), (130, .4), (140, -.1), (SS+3, 0)), lid=max(g(f, 157), .0), L=(-.60, -.25, .45+.45*abs(sn(f*.42+.8)))if f < SS+3 else (-.12, -.46, .34), R=(.66, -.10, .95+.10*sn(f*1.3)) if f < SS+3 else (.12, -.46, .34), yan=.08*sn(f*.42)*(1-q))
        bk = k_(f, (121, 0), (124, 1), (SS-4, 1), (SS, 0)); yk = .0
        for K, x, y, yw, q_, s_ in ((M, -.50, 4.95, .14, 1, 1), (T, .55, 5.05, -.16, 2, -1)): K.pose(yer(x, y), yw, ez=nef(f, q_), byaw=.55*s_*bk*sn((f-121)*.16+.5)**2, begil=-.22*bk, gz=.8*bk, gx=.35*s_*bk+.7*s_*(1-bk)*yum(f, SS, SS+5), pup=.38, kas=.9, kasy=.4, mc=-.35, mw=.7, lid=g(f, 128+q_*5, 160), kul=.2*tp*bk-.1)
        P.pose(yer(.0, 4.15), .0, ez=nef(f)+.05*yay(f, SS, 1., .8, .2), begil=-.24*bk+.05*(1-bk), gz=.8*bk+.35*(1-bk), byaw=.10*(1-bk), byan=.10*(1-bk), kas=.9-.5*min(1, sus), kasy=.4, pup=.42, mc=-.2, mo=.24*yum(f, SS+3, SS+6), mw=.42 if f > SS else .8, lid=max(g(f, 133), .25*yum(f, SS, SS+5)), kul=.2*tp*bk, ayak={(1, -1): (-.10*min(1.04, sus), -.44*min(1.04, sus), .71*min(1.04, sus)+.02*sn(f*.9)*sus)})
    elif sh == 4:
        hava(m, 0, (0, 5.9, 1.9), 1.65); TK = 206; n_ = f-169; yy = 7.30-.013*min(n_, TK-169); a = (f if f < TK else TK)*.62; dal = yay(f, TK, 1., .42, .07); camera((-.12, -.75, 1.35), (.03, 6.9, 1.98), 44); kd = yum(f, TK, TK+7)
        ap = Vector((.06, yy+.25, 1.66+.05*abs(sn(a))+H(0, yy)-.10*kd)); eg = .06*sn(a*.5)*(1-kd)-.20*kd+.05*dal
        uay(f, ap, yan=eg, sal=-.1+.7*sn(a*.5)*(1-kd)+1.2*dal, uc=.1+.5*abs(dal), L=(-1.70, -.7, .55-.1*sn(a*.5)), R=(1.70, -.7, .55+.1*sn(a*.5)), kasy=.8*yum(f, TK+3, TK+9), mo=.16+.2*kd*kirp(f, TK+8, n=8))
        yp = dict(kasy=.2, pup=.36)
        for K, x, y, q_ in ((S, -1.12, yy-.55, 1.), (T, 1.16, yy-.65, 2.), (M, .42, yy-1.10, 3.), (P, -.40, yy-1.20, 0.)):
            w = yuruyus(f+q_*5, .62, .8) if f < TK else {}; titre = .035*sn(f*2.4+q_); duz = {S: -.24, T: -.03}.get(K, .02); d = dict(w); d['kay'] = d.get('kay', 0)+duz-.05*abs(sn(a)); th = K is P
            if f >= TK: d.update(ayak={(s_, b): (0, -.12*b*kd, 0) for s_ in (-1, 1) for b in (-1, 1)})
            if th: d['egil'] = .30*kd*(1-.4*yum(f, TK+10, TK+18)); d['kay'] -= .06*kd
            K.pose(yer(x, y), .0, ez=-.10+titre-.05*kd, **d, begil=.10-.0*kd, byan=titre, lid=(.35 if f < TK else 0)+.65*(.0 if f < TK else g(f, TK+3, n=3)), kas=.9, mc=-.3, mo=0 if f < TK else (.75 if th else .55)*yum(f, TK+1, TK+5), mw=.6 if f < TK else .8, gz=.3 if f < TK else .9*yum(f, TK+5, TK+9), alt=.2, can=.3*sn(a)+1.0*yay(f, TK, 1., .9, .1), kul=-.3+1.*kd)
        gy = sn(f*.31); GN.pose((.95 if f < 0 else 1.02, yy-1.0, 2.45+.10*gy+H(0, yy)+(.25*kd)), sc=.72, yaw=-.35, don=.03*f, nab=f*.6, uz=.95, kas=-.3+1.4*kd, kasy=.2+.6*kd, mo=.30+.2*sn(f*.62) if f < TK else .8*yum(f, TK, TK+4), dis=.6, mc=.8-1.2*kd, pup=.5-.2*kd, gx=-.7, gz=-.1+.5*kd, L=(-.62, -.2, .55+.25*sn(a)) if f < TK else (-.36, -.40, .80), R=(.60, -.15, .55-.25*sn(a)) if f < TK else (.36, -.40, .80), lid=g(f, 184))
    elif sh == 5:
        hava(m, 0, (0, 5.6, 1.4), 1.4); u = yum(f, 229, 280); camera((-2.55+.15*u, 1.35+.2*u, 1.05), (.62, 5.75, 1.42), 49); AC = 238; ac = k_(f, (AC, 0), (AC+8, .45), (AC+13, .35), (AC+20, 1.)); GD = 246; x = k_(f, (229, 1.3), (GD, 1.12)); don_ = f >= GD
        uay(f, A0, lid=max(1-.92*ac, g(f, 265, 270, n=2.6)), pup=k_(f, (252, .4), (262, .62)), gx=k_(f, (AC, 0), (AC+14, .1), (AC+20, .62)), gz=k_(f, (AC, 0), (AC+20, -.55)), kas=.4, kasy=.9*yum(f, 255, 261), mo=.13*(1-ac)+.30*yum(f, 257, 261)*(1-yum(f, 268, 273)), mw=.45, mc=k_(f, (262, -.1), (275, .7)), yan=-.05*(1-yum(f, 240, 254))+.03*yum(f, 262, 275), egil=.05*yum(f, 250, 258), sal=.1+.4*yay(f, 257, 1., .6, .12), uc=.4*yay(f, 257, 1., .6, .12))
        gp = Vector((x, 5.05, A0.z+.50+.05*sn(f*.4)*(1-yum(f, 252, 256)))); er = yum(f, 262, 276)
        GN.pose(gp, sc=1.05, yaw=-.55, yan=-.12*yum(f, 250, 256)+.05*er, don=.03*min(f, 252)+.01*f, nab=f*.5 if f < 256 else 128+(f-256)*.12, uz=.95-.30*yum(f, 254, 258)+.35*er, ez=.08*yay(f, 255, 1., .8, .15)*(f >= 255), kas=-.9 if f < 254 else .5, kasy=-.3 if f < 254 else .7, pup=k_(f, (254, .42), (258, .30), (264, .32), (276, .70)), gx=-.6, gz=.45, lid=g(f, 266, 271, n=2.6), mo=(.5+.2*sn(f*.9))*(f < 252)+.35*yum(f, 256, 259)*(1-yum(f, 264, 270)), dis=.7*(f < 252), mc=-.2 if f < 262 else k_(f, (262, -.2), (276, .8)), mw=.9 if f < 252 else .55, isi=.3+.12*er, L=(-.45, -.35, .55+.15*sn(f*.9)) if f < 252 else (-.14, -.47, .30), R=(.60, -.10, .85+.12*sn(f*.9)) if f < 252 else (.14, -.47, .30))
    elif sh == 6:
        hava(m, 0, (0, 5.6, 1.4), 1.4); u = yum(f, 281, 346); camera((-.05, .35+.6*u, 1.75), (.36-.22*yum(f, 300, 320), 6, 1.42), 51-7*yum(f, 281, 312)); AT = 304; SR = 313; w = yum(f, 283, 294); s_ = yum(f, SR-3, SR+4); t = ur(f, AT, SR); bu = yum(f, 322, 346); sl = sn((f-SR)*.16)*s_
        hp = Vector((A0.x-.02, A0.y-2.02, A0.z+.36)); g0 = Vector((1.12, 5.05, A0.z+.50)); gp = g0.lerp(hp, yum(f, AT, SR)); gp.z += .55*4*t*(1-t)*(0 < t < 1)-.10*yum(f, AT-6, AT)*(f < AT); sc = 1.05+.28*back(bu, 1.)
        op = w*(1-s_); Ay_L = kv(f, (281, (-1.75, -.7, .7)), (294, (-1.45, -1.75, 1.05)), (SR-2, (-1.45, -1.75, 1.05)), (SR+4, (-.42, -2.62, .62))); Ay_R = kv(f, (281, (1.75, -.7, .7)), (294, (1.50, -1.75, 1.05)), (SR-2, (1.50, -1.75, 1.05)), (SR+4, (.40, -2.64, .50))); gen = .16*bu; Ay_L.x -= gen; Ay_R.x += gen; Ay_L.y -= .12*bu; Ay_R.y -= .12*bu
        uay(f, A0, lid=max(k_(f, (281, .08), (SR, .10), (SR+8, 1.)), g(f, 298)), mutlu=False, pup=.68, gx=k_(f, (281, .62), (AT, .62), (SR, .05)), gz=k_(f, (281, -.55), (SR, -.8)), kas=.55, kasy=.4, mo=.30*yum(f, 284, 290)*(1-s_), mc=1., mw=.75, yan=.035*sl, egil=.02+.05*s_, ez=.03*yay(f, SR, 1., .7, .15), sal=.1+.4*sl, uc=.3*yay(f, SR, 1., .6, .12), L=Ay_L, R=Ay_R, dirL=(-.65, -.35, -.15), dirR=(.65, -.35, -.15), yonL=(-.3, -.35, .8) if f < SR else (1, -.15, .25), yonR=(.3, -.35, .8) if f < SR else (-1, -.15, .25), parL=(.8,)*3, parR=(.8,)*3)
        GN.pose(gp, sc=sc, yaw=k_(f, (AT, -.55), (SR, .0)), yan=.05*sl+.08*s_, don=.02*f, nab=f*(.25 if f < SR else .35), uz=1.0-.15*s_+.35*bu, isi=.42+.16*bu, ez=-.10*yum(f, AT-7, AT)*(f < AT)+.14*(0 < t < 1)-.12*yay(f, SR, 1., .8, .15), pup=.72, kas=.8, kasy=.5, gx=-.6*(1-s_), gz=.5, lid=max(k_(f, (SR, 0), (SR+8, 1.)), g(f, 292)), mutlu=True, mo=.0 if f < AT-4 else .45*(1-yum(f, SR, SR+6)), mc=1. if f > 296 else .6, mw=1.0, band=.0, L=(-.16, -.46, .30) if f < AT-2 else (-.60, -.1, .95) if f < SR else (-.50, -.32, .62), R=(.16, -.46, .30) if f < AT-2 else (.60, -.1, .95) if f < SR else (.50, -.32, .62))
        KL(f, SR+5, hp+Vector((0, -.45, .9)), .05, .0004, 34, .0)
    elif sh == 7:
        e = yum(f, 347, 372)*(1-.35*yum(f, 398, 414)); hava(m, e, (0, 2.6, 1.8), 1.7); u = yum(f, 347, 414); camera((-.05, -8.4+.7*u, 1.55), (.05, 2, 2.22), 38); mp = Vector((.05, 6.4, 1.50+.12*sn(f*.07))); sl = sn(f*.12); by = 3.25+.25*back(ur(f, 347, 366), 1.)
        gp = mp+Vector((0, 1.75, 1.6-.5*by+.05)); GN.pose(gp, sc=by, don=.012*f, nab=f*.25, uz=1.0+.25*e, isi=.5+.25*e, L=yerel(mp+Vector((-1.38, -1.05, 1.0)), gp, by), R=yerel(mp+Vector((1.38, -1.05, 1.0)), gp, by), dirL=(-.24, .0, .0), dirR=(.24, .0, .0), yan=.03*sl)
        hale(mp+Vector((0, 2.6, 1.65)), (.45+.55*e), 1.15+.03*sn(f*.2))
        uay(f, mp, lid=1, mutlu=True, mc=1., mo=0, mw=.85, kas=.4, kasy=.3, yan=.035*sl, sal=.3*sl, uc=.15, bulut=True, L=(-.62, -1.62, .98), R=(.62, -1.62, .98), dirL=(-.75, -.2, -.3), dirR=(.75, -.2, -.3), yonL=(-.9, 0, .5), yonR=(.9, 0, .5), parL=(.6,)*3, parR=(.6,)*3)
        al = yum(f, 368, 376); c_ = abs(sn(f*.55))*al
        for K, x, y, yw, q_ in ((S, -1.20, .75, .5, 1), (T, 1.12, .55, -.5, 2), (M, .42, -.75, -.35, 3)): zz, ez = (0, 0) if f < 368 else (.20*abs(sn(f*.28+q_)), .10*sn(f*.56+2*q_)); K.pose(yer(x*.9, y-.9, zz), yw, ez=ez*al+nef(f, q_), byaw=-yw*.3, begil=-.32, gz=.95, gx=-.4*np.sign(x), pup=.6, kas=.4, kasy=.6, mo=.45*yum(f, 352, 358), mc=k_(f, (356, 0), (368, 1.)), mw=.8, lid=g(f, 364+q_*3, 392+q_*3), kul=.5, kuyr=.8*sn(f*1.1)*al)
        P.pose(yer(-.38, -1.75, .10*abs(sn(f*.28))*al), .18, egil=-.62*al, kay=.10*al, ez=nef(f)+.05*sn(f*.56)*al, begil=-.22+.25*al, byaw=.05, gz=.95, gx=.15, pup=.66, kas=.4, kasy=.6, mo=.5*yum(f, 352, 358), mc=k_(f, (356, 0), (366, 1.)), mw=.95, lid=g(f, 361, 389), kul=.6, kuyr=.9*sn(f*1.2)*al, can=.6*sn(f*.55)*al, ayak={(s_, -1): (-s_*(.16-.13*c_)*al*0-s_*.13*c_, -.30*al, .62*al) for s_ in (-1, 1)})
    elif sh == 8:
        e = .65*(1-yum(f, 415, 440)); hava(m, e, (0, 2, 1.8), 1.7); camera((2.5, -7.3, 1.15), (-.12, 2.6, 2.42), 42); CK = 436; ck = kirp(f, CK, n=5); ZA = k_(f, (415, .95), (426, .85), (CK, .30), (446, -.35), (478, -3.42), (488, -3.42)); ZG = k_(f, (415, -.9), (426, -.75), (CK, .15), (446, .55), (474, 1.55), (488, 1.50)); mp = Vector((-1.55, 7.0, ZA)); by = 3.1; gp = Vector((k_(f, (415, .95), (446, .85), (474, .20))-1.10, 8.6, ZG)); W = Vector((-.76, 5.35, 3.15)); aw = yum(f, 422, 431); av = yum(f, CK+2, CK+12); av2 = yum(f, CK+6, CK+16)
        mR = Vector((1.72, -.7, .8)).lerp(yerel(W+Vector((-.24, 0, 0)), mp), aw).lerp(Vector((1.30, -1.3, 2.35)), av); mR.x += .16*sn(f*.55)*av
        uay(f, mp, lid=k_(f, (415, .25), (446, .35), (462, .95), (470, 1.)), pup=.6, gx=.5, gz=.1, mutlu=True, mc=1., mw=.85, mo=.35*aw*(1-yum(f, CK+6, CK+14)), kas=.4, kasy=.4, L=(-1.72, -.7, .8), R=mR, yonR=(-.05, 0, 1), parR=(1,)*3, yan=-.05*aw*(1-av), sal=.1+.4*sn(f*.12), uc=.2+.4*yum(f, 446, 470), bulut=f < 999)
        gL = Vector((-.62, -.15, .35)).lerp(yerel(W+Vector((.24, .1, 0)), gp, by), aw).lerp(Vector((-.62, -.25, .80)), av)
        GN.pose(gp, sc=by, don=.012*f, nab=f*.3, uz=1.1+.15*ck, isi=.42, ez=.03*yay(f, CK, 1., .7, .15)*(f >= CK)-.03*yum(f, 446, 452)*(1-yum(f, 452, 474)), kas=.1, kasy=.5, pup=.6, gx=k_(f, (415, -.6), (450, -.5), (474, 0)), gz=k_(f, (415, .1), (446, -.4), (474, -.6)), mo=.5*aw, dis=.7, mc=1., mw=1.1, lid=g(f, 428, 466), L=gL, R=(.62, -.15, .50+.35*yum(f, 446, 460)), parL=(1,)*3, parR=(1,)*3, yonL=(.05, 0, 1), yonR=(.2, 0, 1))
        KL(f, CK, W+Vector((0, -.35, .15)), .085, .003, 20, .0)
        for K, x, y, yw, q_ in ((S, -1.26, .15, .20, 1), (T, 1.08, .10, -.4, 2), (M, .46, -1.0, -.2, 3), (P, -.27, -1.35, .10, 0)): sl = sn(f*.20+q_*.4); K.pose(yer(x+.50, y), yw+.22, ez=nef(f, q_), yan=.05*sl, byaw=-yw*.4-.25*yum(f, 446, 460), byan=.10*sl, begil=-.26+.16*yum(f, 455, 472), gz=k_(f, (440, .8), (470, .2)), gx=-.4, pup=.6, kas=.5, kasy=.4, mc=.9, mo=.35*kirp(f, CK+2, n=8), mw=.85, lid=max(g(f, 424+q_*4, 480-q_*3), 0), kul=.4+.2*sl, kuyr=.7*sn(f*.8), can=.2*sl, ayak={(1, -1): (.05, -.28, .52+.12*sn(f*.6))} if K is P and f > 446 else None)
    else:
        SN = 552; dal = yum(f, 520, 548); m2 = m-.10*dal; hava(m2, 0, (0, 0, 1.8), 1.65); u = yum(f, 489, 592); zm = yum(f, 560, 582); camera((.05+.35*zm, -9.7+.35*u+1.2*zm, 2.1-.3*zm), (.12+.36*zm, 0, 2.42-.62*zm), 35-5.2*zm); kapi(1.75); by = 3.1; gp = Vector((.1, 5.4, 1.42+.05*sn(f*.08)-.10*dal)); f1, f2 = 496, 520
        bs = kirp(f, f1+3, n=6)+kirp(f, f2+3, n=6); es = sn(pi*ur(f, 526, 544)); dus = yum(f, 556, 566); snk = kirp(f, 572, n=0+5)
        GN.pose(gp, sc=by, don=.012*f*(1)-.1*dal, nab=f*(.3), uz=1.15-.45*dal, isi=.42-.14*dal, band=.9*dal, ez=.012*sn(f*.12)+.03*es, egil=.04*bs+.07*dus, yan=.05*dus, lid=max(k_(f, (505, .0), (522, .35), (532, .5), (550, .72), (562, 1.)), g(f, 500), .85*max(0, es)), alt=.2*dal, pup=.5, gx=k_(f, (489, -.3), (f1, .1), (510, .5), (f2, .1), (532, .4)), gz=-.75, kas=.1+.5*dal, kasy=.35-.3*dal+.4*es, mc=k_(f, (520, 1.), (550, .5)), mo=.35*(1-yum(f, 505, 515)) if f < 526 else 1.*max(0, es)**.7 if f < 545 else .20*dus+.06*sn(f*.4)*dus, dis=.7*(f < 520), mw=.95-.35*yum(f, 526, 532), mutlu=False, L=Vector((-.575, -.26, .80))+Vector((0, 0, -.05*bs-.28*dus)), yonL=(-.1, 0, 1), parL=(back(ur(f, f1, f1+5)), back(ur(f, f2, f2+5)), 0), R=(.60, -.2, .34))
        uay(f, (-2.05, 9.5, -3.72+.05*sn(f*.105)), sal=-.5+.3*sn(f*.105), uc=.25+.15*sn(f*.105))
        for K, y0, t0, q_ in ((T, .15, 489, 0), (S, 1.75, 489, 2)):
            yv = y0-.066*(f-t0)+(.0 if K is T else .0); 
            if yv > -4.: K.pose(C(KXM, yv), CY, **yuruyus(f+q_*3, .62, 1.1), byaw=-.25, begil=-.05, mc=1, mutlu=True, lid=g(f, 500+q_*8), kul=.3+.2*sn(f*.62), kas=0)
        # Pitir: kapidan gecer, durur, Gunes'e bakar, sonra kameraya
        DR = 552; yv = 3.65-.066*(min(f, DR)-489); yv = max(yv, .05); w = yuruyus(f, .62, 1.05) if yv > .05 else {}; bak = yum(f, DR+1, DR+7)*(1-yum(f, DR+14, DR+18)); kam = back(ur(f, DR+15, DR+20))
        P.pose(C(KXM-.02, yv), CY, **w, ez=nef(f)+.12*yay(f, DR+15, 1., .8, .16), byaw=-.20*(1-bak)*(1-kam)+.62*bak-.62*min(1, kam), begil=-.46*bak, gz=.9*bak, gx=.3*bak, pup=.5-.2*yum(f, DR+4, DR+9), mc=.9 if f < DR else -.3, mw=.8, mo=.4*yum(f, DR+4, DR+9)*(1-yum(f, DR+14, DR+18)), kas=.8*yum(f, DR, DR+5), kasy=.8*yum(f, DR+3, DR+7), lid=max(g(f, 530, DR+24), 0), kul=.3+.9*yum(f, DR+3, DR+8)-.8*yum(f, DR+15, DR+20), can=.35*sn(f*.62)*(yv > .05)+.4*yay(f, DR+15, 1., .9, .12), kuyr=0 if not w else 0) if 'kuyr' not in w else P.pose(C(KXM-.02, yv), CY, **w, byaw=-.20, mc=.9, mw=.9, lid=g(f, 530), kul=.3+.15*sn(f*1.2), can=.35*sn(f*.62), pup=.5)
        M.pose(C(KXM-.05, max(4.75-.066*(f-489), 1.30)), CY, **(yuruyus(f+4, .62, 1.05) if 4.75-.066*(f-489) > 1.30 else dict(ez=nef(f, 2))), byaw=-.2, mc=.7, lid=g(f, 512, 566), kul=.2)
if __name__ == '__main__': calistir(pose)
