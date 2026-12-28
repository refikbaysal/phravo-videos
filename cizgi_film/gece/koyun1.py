"""UYKUSUZ AY 1: ATLAMAYAN KOYUN - Uykusuz Ay koyun sayarak dalmak uzeredir; siradaki Pitir citten atlayamaz, butun gece ona takilir... ta ki kapiyi fark edene kadar.
1  1-64    genis: Topak havada (1 parmak), Sirik atlar (2 parmak), Ay'in kapaklari iner
2  65-98   Ay yakin: esner, dalar, ucuncu parmak kalkmaya baslar
3  99-142  Pitir kosar, citte zink diye durur, yutkunur
4  143-170 Ay: goz pat acilir, ucuncu parmak geri kapanir
5  171-222 ikinci deneme: geri gider, hirslanir, kosar, burnunun ustunde durur
6  223-304 yayla firlar, Ay'la goz goze asili kalir, mahcup gulumser, duser
7  305-372 Topak iter; Sirik ve Minik tren gibi yigilir
8  373-402 Ay ellerini kavusturup yalvarir
9  403-452 Pitir sikismis halde bakinir, kapiyi fark eder
10 453-494 yakin: kapiyi burnuyla iter, gozleri kapali kasila kasila gecer
11 495-530 genis: surunun ve Ay'in agzi acik kalir
12 531-590 suru sirayla kapidan yurur; Ay omuz silker, 'e olur', kapaklar iner  (kodda f-10)
13 591-662 Ay tepeye inmis uyur, Pitir yanaginda; tek gozunu acip goz kirpar"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koyun_kit import *
KARE = 662
KESME = (64, 98, 142, 170, 222, 304, 372, 402, 452, 494, 530, 590)
POZ = [(64, 1.), (65, .74), (98, .74), (99, 1.), (142, 1.), (143, .74), (170, .74), (171, 1.), (372, 1.), (373, .74), (402, .74), (403, 1.)]
KAPAK = 273
XL = .07                                    # atlama seridi
tz = Toz(15, '#e2fbf2', .065); _tm = sphere('tzm', .062, tz.o[0].data.materials[0], None, (0, 0, -9), 20); [setattr(o, 'data', _tm.data) for o in tz.o]
MND = yun('minder', [(-.42, .05, 0), (-.12, -.22, -.03), (.22, -.20, 0), (.42, .08, -.02), (.05, .18, .02), (-.25, .25, 0)], [.27, .25, .26, .24, .28, .25], AY.bul.data.materials[0], .035, .05)      # finalde Pitir'in altindaki bulut minder
def nefes(f, q=0.): return .018*sn(f*.17+q)
def ay(f, pos=(.1, 5.2, 1.55), **k):
    k.setdefault('ez', .010*sn(f*.11)); k.setdefault('sal', .35*sn(f*.09)); p = Vector(pos)+Vector((0, 0, .05*sn(f*.08))); AY.pose(p, **k)
SOL, SAG = (-1.72, -.8, 1.95), (1.62, -.7, .74)      # sayan el / duran el
def atla(K, f, f0, sure=15, yuk=1.0, v=.17, x=XL, **k):
    """kosup atlayan koyun: f0'da y=.95'ten kalkar, y=-1'de iner, kosup gider"""
    t = (f-f0)/sure; y = .95-v*(f-f0) if t < 0 else .95-1.95*t if t < 1 else -1.-v*(f-f0-sure)
    p = C(x, y); d = {}
    if 0 <= t <= 1: d = dict(ayak=havada(t), egil=-.38*cs(pi*t), ez=.10*sn(pi*t), kul=1.1*sn(pi*t)); p.z += 4*yuk*t*(1-t)
    else: d = kosu(f, 1.0); d['ez'] = -.20*soner(f, f0+sure, 3) if t > 1 else -.14*yum(f, f0-4, f0)
    d.update(k); K.pose(p, CY, **d)
def bekle(K, f, y, q=0., x=XL, **k):
    d = dict(ez=nefes(f, q), kuyr=.4*sn(f*.5+q), byan=.05*sn(f*.09+q), lid=kirp(f, 30+q*9, 128+q*13, 215+q*11, 350+q*7, 480+q*9)); d.update(k); K.pose(C(x, y), CY, **d)
def yuruKapi(K, f, f0, f1, y0, y1, x, faz=0., **k):
    y = y0+(y1-y0)*ur(f, f0, f1); d = yuruyus(f+faz, .52) if f0 < f < f1 else dict(ez=nefes(f)); d.update(k); K.pose(C(x, y), CY, **d); return y
KXM = KX+KW/2-.02                           # kapidan gecis seridi
def pose(f):
    sh = 1+sum(f > c for c in KESME); bulutlar(f); kapi(0); yayli((0, 0, 0), .5, False); [k.gizle() for k in SURU]; AY.gizle(); [setattr(e, 'scale', (1, 1, 1)) for e in AY.k.el.values()]; show(MND, sh == 13); tz(f, 9999); g = kirp
    P, T, S, M = PITIR, TOPAK, SIRIK, MINIK
    if sh == 1:
        gece(); u = yum(f, 1, 64); camera((.05, -10.6+.5*u, 2.3), (.0, 0, 2.62), 34)
        by = Vector((0, 0, -.16*(kirp(f, 9, n=5)+kirp(f, 49, n=5))))
        ay(f, L=Vector(SOL)+by, yonL=(-.1, 0, 1), R=SAG, parL=(back(ur(f, 2, 8)), back(ur(f, 38, 44)), 0), lid=max(k_(f, (1, .30), (20, .30), (34, .42), (64, .60)), kirp(f, 24)), alt=.2, gz=-.75, gx=k_(f, (1, -.05), (10, .35), (24, -.5), (34, -.35), (49, .4), (60, .1)), egil=.05*(kirp(f, 9, n=6)+kirp(f, 49, n=6)), mc=k_(f, (1, .3), (50, .9)), mw=.8, kas=.35, kasy=-.2)
        atla(T, f, -6, mc=1, byaw=-.25, mutlu=True, lid=1 if 1 <= f < 10 else 0)
        atla(S, f, 35, mc=1, byaw=-.2, **(dict(mo=.6) if 34 < f < 52 else {})) if f > 27 else bekle(S, f, .95+.17*8, .4, byaw=-.25)
        yP = k_(f, (1, 3.3), (44, 3.3), (62, 2.2)); a = yuruyus(f, .6) if 44 < f < 62 else {}; bekle(P, f, yP, 1.5, byaw=-.3, gz=.5, gx=.3, mc=.1, kas=.4, **a); bekle(M, f, yP+1.05, 2.4, byaw=-.3, **a)
    elif sh == 2:
        gece((0, 4, 3.2)); u = yum(f, 65, 98); camera((-.25, -4.4+.5*u, 3.3), (-.10, 5, 3.22), 34)
        e = sn(pi*ur(f, 66, 84))
        ay(f, L=(-1.16, -1.60, .98-.08*e), dirL=(-.45, -.25, -.45), yonL=(-.10, 0, 1), R=SAG, parL=(1, 1, .55*yum(f, 88, 98)), lid=max(k_(f, (65, .55), (72, .72), (84, .62), (97, .93)), .85*e), alt=.35, gz=-.5, mo=1.05*max(0, e)**.7 if 66 < f < 84 else 0, mw=.8-.15*e, mc=k_(f, (65, .4), (84, .2), (92, 1.)), egil=-.08*e+.05*yum(f, 86, 98), kas=.5, kasy=.5*e-.1, yan=.03*sn(f*.1), mutlu=False)
    elif sh == 3:
        gece((0, 0, .8), 1.2); D = 121; k = f >= D; y = .74+.185*max(0, D-f)
        camera(C(1.05, -3.7, 1.30)+sars(f, D, .05, 3), C(XL, .62+.62*max(0, y-.74), .90+.03*max(0, y-.74)), 27, fst=3)
        if not k: P.pose(C(XL, y), CY, **kosu(f, 1.1), mc=1, mo=.55, dis=.4, kas=-.3, kul=.5, byaw=.0, can=.5*sn(f*1.1))
        else:
            q = yay(f, D, .34, .55, .13); w = yum(f, D+9, D+15); P.pose(C(XL, y), CY, egil=.20*soner(f, D, 5)*cs((f-D)*.5), ez=-.22*soner(f, D, 4)+nefes(f), ayak={(a, b): (0, -.20*(1-yum(f, D+6, D+12)), 0) for a in (-1, 1) for b in (-1, 1)}, begil=q*.7+.22*w, byaw=.12*w, bile=(0, -.06*soner(f, D, 6), 0), pup=.30, gz=-.8*w, gx=.1, kas=1., kasy=.5, mo=.35*(1-yum(f, D+10, D+14))+.12*kirp(f, D+17, n=3), mw=.6, mc=-.4, kul=k_(f, (D, 1.3), (D+10, -.6)), can=.8*yay(f, D, 1., .9, .12), kuyr=.3*sn(f*2.)*soner(f, D, 8))
        tz(f, D-1, C(XL, y-.45, .02), 1., 14)
        bekle(T, f, 2.5, .5, byaw=.1, mc=.3, x=-1.02)
    elif sh == 4:
        gece((0, 4, 3.2)); O = 147; camera((-.25, -3.9+.5*back(ur(f, O, O+6)), 3.3), (-.10, 5, 3.22), 34)
        ac = back(ur(f, O, O+4)); u = yum(f, O+8, O+15)
        ay(f, L=(-1.16, -1.60, .98+.10*ac-.10*u), dirL=(-.45, -.25, -.45), yonL=(-.10, 0, 1), R=SAG, parL=(1-.0*u, 1, .55*(1-back(ur(f, O+7, O+12)))), lid=max(.94*(1-min(1, ac)), kirp(f, O+13)), pup=.5-.2*min(1, ac), gz=k_(f, (O+4, 0), (O+10, -.9)), gx=k_(f, (O+4, 0), (O+10, -.4)), kas=.2+.7*u, kasy=1.1*yay(f, O, .5, .3, .1)+.5*min(1, ac), ez=.07*yay(f, O, 1., .9, .2), mo=.45*min(1, ac)*(1-.5*u), mw=.55, mc=-.5, alt=.0, sal=.35+1.*yay(f, O, 1., .7, .12), uc=.8*yay(f, O, 1., .45, .14))
    elif sh == 5:
        gece((0, 0, 1.6), 1.6); camera(Vector((-.05, -8.3, 1.9))+sars(f, 204, .06, 3), (-.32, .2, 1.86), 33)
        D = 204; a = {}
        if f < 186: y = k_(f, (171, .74), (185, 1.95)); a = yuruyus(-f, .8); a.update(mc=-.2, kas=-.8, kul=.1, byaw=-.15, gz=.1, can=.3*sn(f))
        elif f < 193: y = 1.95; w = sn((f-186)*1.6); a = dict(egil=.12, ez=-.12*yum(f, 186, 192), ayak={(1, -1): (0, .16*w, .06*max(0, w))}, kas=-1.2, kasy=-.4, mc=-.3, byaw=-.15, kul=-.2, begil=.1)
        elif f < D: y = .72+(1.95-.72)*(1-ur(f, 192, D)**1.25); a = kosu(f, 1.25); a.update(kas=-1.2, mo=.5, dis=1, mc=.1, kul=-.5, can=.5*sn(f*1.1))
        else:
            y = .72; st = sn(pi*ur(f, D, D+9)); oy = {(s_, -1): (0, -.20*(1-yum(f, D+11, D+16)), 0) for s_ in (-1, 1)}; oy.update({(s_, 1): (0, -.02, .62*st) for s_ in (-1, 1)}); w = yum(f, D+10, D+15); a = dict(egil=.52*st-.05*w, kay=.17*st, ez=-.16*soner(f, D+9, 3) if f > D+9 else 0, ayak=oy, begil=-.30*st+.16*w, pup=.3, kas=1.1, kasy=.6, mo=.7*(1-w), mw=.6, mc=-.5, gz=-.7*w, kul=1.2*st-.7*w, byaw=-.1+.0*w, can=yay(f, D, .9, .9, .12))
        P.pose(C(XL, y), CY, **a); tz(f, D-1, C(XL, .4, .02), .9, 13)
        bekle(T, f, 3.1, .5, byaw=-.3, mc=.1); bekle(S, f, 4.25, 1.2, byaw=-.3, lid=.4)
        ay(f, (-.14, 5.2, 1.55), L=Vector(SOL)+Vector((.02, -.1, -.1)), yonL=(-.1, 0, 1), R=SAG, parL=(1, 1, .5*yum(f, 194, 203)*(1-back(ur(f, 206, 211)))), lid=max(k_(f, (171, .15), (194, .45), (204, .5), (207, 0)), kirp(f, 180)), pup=.42, gz=-.85, gx=k_(f, (171, -.2), (185, -.6), (204, -.2)), kas=.9, mc=k_(f, (204, .4), (209, -.9)), mw=.8, egil=.05*yum(f, 194, 203)-.03*yum(f, 205, 209))
    elif sh == 6:
        gece((0, 1, 2.2), 1.6); K0 = 242; px, py = -.70, .85; tp = 3.05
        # yukselis: 242-254, asili 254-282, dusus 282-292
        z = k_(f, (K0-1, 0), (K0, 0)); h = .62
        if f < K0: h = .62-.42*yum(f, 226, 240)+.03*sn(f*.9)*ur(f, 223, 228); z = h+.17
        elif f < 256: t = ur(f, K0, 256); z = .35+(tp-.35)*(1-(1-t)**2.2); h = min(.62+yay(f, K0, .34, 1.3, .12), z-.18)
        elif f < 283: z = tp+.05*sn((f-256)*.35); h = .62
        else: t = (f-283); z = tp+.05*sn(27*.35)-.030*t*t; h = .62
        cz = k_(f, (223, 1.35), (240, 1.35), (254, 3.45), (304, 3.45)); camera((-.05, k_(f, (223, -5.4), (240, -5.4), (254, -7.0)), cz+.2), (k_(f, (240, -.35), (254, .02)), 1, cz), 36)
        yayli((px, py, float(tepe_h(px, py))), max(.12, h)); yw = k_(f, (223, .7), (242, .7), (254, 1.15)); a = {}
        if f < K0: w = yum(f, 228, 240); a = dict(ez=-.16*w+nefes(f), kas=-.9, mc=.7, gz=.9, begil=-.25*w, kul=-.3, byaw=-.2, ayak={(s_, b): (0, .0, 0) for s_ in (-1, 1) for b in (-1, 1)})
        elif f < 256: a = dict(ez=.25*(1-ur(f, K0, 256)), egil=-.25, ayak={(s_, b): (0, .06*b, -.05) for s_ in (-1, 1) for b in (-1, 1)}, mo=.9, mc=.8, dis=.4, kul=-.9, gz=.8, byaw=-.3)
        elif f < 283:
            w = f*.8; a = dict(ayak={(s_, b): (0, .13*sn(w+b+s_*1.6), .05*cs(w+s_)) for s_ in (-1, 1) for b in (-1, 1)}, byaw=k_(f, (256, -.35), (262, -.15), (270, -.15), (276, -.75)), gx=k_(f, (258, 0), (262, .8), (270, .8), (275, -.2)), gz=k_(f, (270, 0), (275, -.9)), lid=kirp(f, 266), pup=.45, mc=k_(f, (258, 0), (264, 1.)), mw=1.1, kas=.9, kul=k_(f, (256, 0), (262, .3), (272, .3), (278, -.7)), can=.2*sn(f*.5)); a.update(mo=0) if f < 274 else a.update(mo=.4*yum(f, 274, 280), mc=-.4)
        else: a = dict(egil=.15, ayak={(s_, b): (0, .1*sn(f*2+s_+b), .05) for s_ in (-1, 1) for b in (-1, 1)}, kul=1.5, mo=1.1, mc=-.3, mw=.8, kas=1.2, kasy=.8, pup=.28, byaw=-.6, can=-1.2)
        if z > -1.5: P.pose((px, py, z+float(tepe_h(px, py))), yw, **a)
        else: P.gizle()
        ay(f, (1.45, 4.1, 1.75), yaw=k_(f, (223, -.35), (250, -.52)), L=(-1.55, -.9, .75), R=SAG, lid=max(k_(f, (223, .3), (246, .3), (254, 0), (276, .0), (298, .35)), kirp(f, 268, 291, n=2.6)), pup=k_(f, (246, .5), (256, .36)), gx=k_(f, (223, -.5), (254, -.75)), gz=k_(f, (223, -.9), (242, -.9), (254, -.12), (284, -.12), (289, -.95)), kas=k_(f, (246, .8), (256, .2), (284, .2), (292, 1.1)), kasy=k_(f, (250, 0), (256, .7), (300, .1)), mc=k_(f, (254, -.4), (266, 0), (290, -1)), mw=.6, mo=.3*yum(f, 252, 257)*(1-yum(f, 264, 268))+.25*kirp(f, 293, n=5))
        tz(f, 294, (px, .6, 2.15), 1.2, 16) if 0 else None
    elif sh == 7:
        gece((-.6, .8, .9), 1.35); V = (332, 341, 349); camera(C(2.35, -5.0, 1.75)+sum((sars(f, v, .07, 3) for v in V), Vector()), C(.10+.22*(1-yum(f, 330, 342)), 1.25, .95), 27)
        d1, d2 = yum(f, V[0], V[0]+1), 0; y = .70+1.55*(1-ur(f, 305, V[0])**1.15); s1, s2, s3 = (yay(f, v, 1., .8, .17) for v in V); it = f < V[0]; sq = lambda v, a: -a*soner(f, v, 4)*(f >= v)
        yp = y-.05*(s2+s3)*.5; oy = {(s_, b): (0, -.17+.03*sn(f*2.3+s_+b)*it, 0) for s_ in (-1, 1) for b in (-1, 1)}
        P.pose(C(XL, max(.60, yp)), CY, ayak=oy, egil=-.20*it+.22*(1-it)*(1-.4*yum(f, 350, 360))+.10*(s1+s2+s3), ez=-.05+.13*(s1+s2+s3)*.8, begil=.05+.15*(s1+s2+s3), byaw=.1, pup=.3, kas=1.1, kasy=.5, mo=.55*it+(.45*max(kirp(f, V[0]+2, V[1]+2, V[2]+2, n=6), 0) if not it else 0), mc=-.6, mw=.8, lid=0 if it else max(kirp(f, V[0]+1, V[1]+1, V[2]+1, n=4), .15), gx=.2, gz=-.3, kul=.6*it-.4*(1-it)+.8*(s2+s3), can=.4*sn(f*1.7)*it+s1+s2+s3)
        yt = y+1.06-.14*(1-it)*yum(f, V[1], V[1]+2)+.04*s3; w = kosu(f, .9, .7) if it else dict(ez=.10*(s1+s2+s3), egil=.08+.08*(s2+s3))
        T.pose(C(XL-.03, yt), CY, **w, begil=.22, bile=(0, -.02, -.04*it), kas=-.8 if f < V[1] else .8, mc=.2, mo=0 if f < V[1] else .5*kirp(f, V[1]+3, V[2]+3, n=6), dis=.8, byaw=.12, byan=.08, lid=.25 if it else kirp(f, V[1]+1, V[2]+1, n=3), kul=-.4+.7*(s2+s3))
        ys = yt+1.10-.10*yum(f, V[2], V[2]+2)+max(0, V[1]-f)*.15; S.pose(C(XL+.12, ys), CY, **(kosu(f, 1.05) if f < V[1] else dict(ez=.10*(s2+s3), egil=.10*s2)), begil=.15*(s2+s3), byaw=.2, byan=-.10*(1-0*s2), kas=.4, mc=.5 if f < V[1] else -.4, mo=.4 if f < V[1] else .6*kirp(f, V[1]+3, V[2]+3, n=6), pup=.4, lid=kirp(f, V[1]+1, V[2]+1, n=3), kul=.2+s2+s3)
        ym = ys+1.0+max(0, V[2]-f)*.16; M.pose(C(XL+.50, ym), CY, **(kosu(f, 1.15) if f < V[2] else dict(ez=.12*s3, egil=.12*s3)), byaw=.25, byan=.2, begil=.15*s3, mc=1 if f < V[2] else -.3, mo=.6*(f < V[2])+.5*kirp(f, V[2]+3, n=6), kas=.3, lid=kirp(f, V[2]+1, n=4), kul=s3)
        tz(f, V[0], C(XL, .35, .02), .8, 12)
    elif sh == 8:
        gece((0, 4, 3.2)); u = yum(f, 373, 402); camera((0, -3.9+.7*u, 3.0), (.1, 5, 3.2), 26); q = .03*sn(f*1.7)
        ay(f, (.1, 5.0, 1.55), egil=.10+.05*sn(f*.45), L=(-.175, -1.86, .55+.05*sn(f*.45)), R=(.175, -1.86, .55+.05*sn(f*.45)), yonL=(.16, 0, 1), yonR=(-.16, 0, 1), dirL=(-.55, -.2, -.25), dirR=(.55, -.2, -.25), parL=(.8, 1, .8), parR=(.8, 1, .8), lid=kirp(f, 386), pup=.68, gz=k_(f, (373, -.5), (384, -.35), (390, -.7)), gx=-.15, kas=1.5, kasy=.45, mc=-1, mw=.62+q, mo=0, alt=.25, sal=.2+.3*sn(f*.45), torba=True)
        for k in (-1, 1): e = AY.k.el[k]; e.rotation_quaternion = e.rotation_quaternion @ Matrix.Rotation(pi/2, 3, 'Z').to_quaternion(); e.scale = (1, .66, 1.05); [(setattr(o, 'scale', (.40, .66, .78)), setattr(o, 'location', (o.location.x, 0, .20))) for o in AY.par[k]]; show([AY.k.pr[k]], False)      # avuc avuca dua eli
    elif sh == 9:
        gece((.2, .3, .8), 1.2); N1 = 428; u = yum(f, 430, 444); camera(C(.55, -4.9, 1.25).lerp(C(.95, -5.0, 1.25), u), C(XL+.05, .5, .90).lerp(C(.47, .40, .95), u), k_(f, (430, 27), (446, 33)))
        w = back(ur(f, N1, N1+5)); gx = k_(f, (403, 0), (408, -.8), (415, -.8), (421, .2), (426, .9), (452, .9)); by = k_(f, (403, .1), (409, -.45), (415, -.45), (424, .55), (N1, .62), (446, .70), (452, .55))
        P.pose(C(XL, .66), CY, egil=.10*(1-w), ez=-.07*(1-min(1, w))+.12*yay(f, N1, 1., .8, .16)+nefes(f), byaw=by, gx=gx, gz=-.2, pup=k_(f, (N1-1, .38), (N1+5, .72)), kas=k_(f, (403, .9), (N1, .7), (N1+5, .1)), kasy=k_(f, (N1-1, .2), (N1+4, 1.0)), mc=k_(f, (N1, -.5), (N1+8, 1.)), mo=k_(f, (N1, 0), (N1+4, .45), (440, .5), (446, 0)), mw=k_(f, (N1, .7), (N1+8, 1.1)), dis=.3, lid=kirp(f, 412), kul=k_(f, (403, -.5), (N1-1, -.4), (N1+4, 1.1), (446, .5)), kuyr=.6*sn(f*1.3)*yum(f, N1+4, N1+8), can=yay(f, N1, .7, .9, .1), ayak={(s_, b): (0, -.10, 0) for s_ in (-1, 1) for b in (-1, 1)})
        T.pose(C(XL-.03, 1.58), CY, ez=nefes(f), begil=.1, byaw=.1, byan=.08+.05*sn(f*.12), lid=max(.35, kirp(f, 420)), kas=.6, mc=-.5, kul=-.4); S.pose(C(XL+.12, 2.60), CY, ez=nefes(f, 2), byan=-.12, byaw=.2, lid=.3, mc=-.3, kas=.5)
        kapi(.05*yay(f, N1+2, 1., .4, .06))
    elif sh in (10, 11):
        A = 470; y = 1.25-.030*(min(f, A)-453)-.041*max(0, f-A); kapi(1.75*yum(f, A-3, A+17)+.08*yay(f, A+17, 1., .5, .1)); sm = yum(f, A+6, A+11)
        a = yuruyus(f, .52); p, yw = C(KXM, y), CY
        if sh == 11: q = ur(f, 494, 530); p = Vector(bez([C(KXM, -.075), C(KXM, -.80), (1.0, -1.65, 0), (.28, -1.80, 0)], 101)[int(round(q*100))]); p.z = float(tepe_h(p.x, p.y)); yw = CY-1.15*yum(f, 500, 526)
        P.pose(p, yw, **a, begil=.18*kirp(f, A, n=8)-.14*sm, byaw=-.12*sm, lid=sm if sm > .9 else .5*sm, mutlu=True, mc=1., mw=1.05, kas=.0, kasy=.9*sm, kul=.4+.1*sn(f*.52*2), can=.35*sn(f*.52))
        if sh == 10:
            gece((.8, .6, .8), 1.2); u = yum(f, 453, 494); camera(C(.95, -4.5+.0*u, 1.25), C(KXM-.10, .3-.5*u, .88), 29)
            T.pose(C(XL-.03, .98), CY, ez=nefes(f), byaw=k_(f, (453, .9), (494, .6)), gx=.8, pup=.36, mc=-.2, kasy=.7*yum(f, A, A+6), kas=.4, kul=.3)
        else:
            gece((0, 0, 1.6), 1.65); u = yum(f, 495, 530); camera((.55, -8.9+.3*u, 1.9), (.40, .2, 1.95), 35); J = 499; cene = lambda d: .8*back(ur(f, J+d, J+6+d))
            T.pose(C(XL-.03, .98), CY, ez=nefes(f)+.10*yay(f, J, 1., .8, .16), byaw=k_(f, (495, .50), (530, .15)), gx=k_(f, (495, .7), (530, .4)), pup=.32, mo=cene(0), mc=-.2, mw=.8, kasy=.9*yum(f, J, J+5), kas=.4, lid=kirp(f, 517), kul=.6)
            S.pose(C(XL+.02, 2.10), CY, ez=nefes(f, 1)+.08*yay(f, J+3, 1., .8, .16), byaw=k_(f, (495, .45), (530, .15)), gx=.6, pup=.32, mo=cene(3), mc=-.2, mw=.8, kasy=.8, kas=.4, lid=kirp(f, 520), kul=.6); M.pose(C(XL-.05, 3.15), CY, ez=nefes(f, 2), byaw=.3, gx=.6, pup=.32, mo=cene(5), mc=-.2, mw=.8, kas=.4)
            ay(f, (.40, 5.2, 1.55), L=(-1.5, -.95, .7), R=(1.5, -.95, .7), lid=kirp(f, 515), pup=.36, gz=-.9, gx=k_(f, (495, .35), (530, -.05)), kasy=.9*yum(f, J+4, J+10), kas=.4, mo=.80*back(ur(f, J+5, J+11)), mw=.66, mc=-.1, egil=.06, ez=.04*yay(f, J+5, 1., .7, .15), sal=.3+.5*yay(f, J+5, 1., .6, .12))
    elif sh == 12:
        f -= 10
        gece((0, 0, 1.8), 1.65); u = yum(f, 521, 580); camera((1.75, -5.7+.3*u, 1.25), (.86, .4, 2.02), 41); kapi(1.75); O = 536
        for i, (K, y0) in enumerate(((T, .95), (S, 2.15), (M, 3.25))): yy = y0-.050*(f-521); a = yuruyus(f+i*3, .56, 1.1); K.pose(C(KXM, yy), CY, **a, byaw=-.22, lid=max(1. if K is T else 0, kirp(f, 545+7*i)), mutlu=True, mc=1, begil=-.10, kul=.3+.2*sn(f*.56), kas=0)
        P.pose(C(-1.45, -1.0), .25, ez=nefes(f), byaw=k_(f, (521, .5), (560, .75)), begil=-.1, gx=.5, gz=.4, mc=1., lid=kirp(f, 549), kuyr=.7*sn(f*.9), kul=.5, byan=.08*sn(f*.28))
        s_ = back(ur(f, O, O+7), 1.6)*(1-yum(f, O+17, O+25)); d = yum(f, O+18, O+34)
        ay(f, (.35, 5.2, 1.55+.10*s_), L=(-1.75, -.7, .75+.75*s_), R=(1.75, -.7, .75+.75*s_), parL=(.9*s_,)*3, parR=(.9*s_,)*3, ez=.035*s_-.02*d, yan=.09*s_+.05*d, lid=max(k_(f, (521, .15), (534, .15), (541, .45), (555, .45), (574, 1.)), kirp(f, 528)), gz=k_(f, (521, -.8), (532, -.8), (538, -.1), (552, -.1), (562, -.7)), gx=k_(f, (521, -.1), (532, .2), (538, 0)), kasy=.9*s_, kas=.35, mc=k_(f, (521, -.4), (534, -.2), (541, .1), (552, .9)), mw=.85, mo=.3*(1-yum(f, 526, 532)), mutlu=False, sal=.3*sn(f*.1)+.3*s_)
    else:
        f -= 10; gece((0, 6.1, 1.2), 1.45); u = yum(f, 581, 652); kapi(0); G0 = 4.6; gz_ = float(tepe_h(0, 5.3)); camera((-.10, -1.1+.6*u, 1.75), (-.06, 6.2, 1.72), 38); ho = sn((f-581)*.105)
        W = 622; ac = back(ur(f, W, W+4))*(1-ur(f, W+17, W+20)); sg = yum(f, W+20, W+26)
        ay(f, (.28, 7.45, .05+gz_), lid=1., mutlu=False, mo=.16+.10*ho, mw=.36, mc=0, mz=.0, yan=-.10, egil=.03+.02*ho, ez=.018*ho, kas=.25, kasy=.05*ho, L=None, R=(1.35, -1.25, .55), parR=(0, 0, 0), sal=-.2+.25*ho, uc=.12*ho, torba=False)
        MND.location = (-.80, 5.70, .05+gz_+.01+.012*ho)
        P.pose((-.74, 5.74, +.05+gz_+.10+.012*ho), .75, kay=-.20, ez=.03*ho, ayak={(-1, -1): (0, -.16, .03), (1, -1): (0, -.16, .03), (-1, 1): (0, .10, .03), (1, 1): (0, .10, .03)}, byan=.26+.05*sg, begil=.10-.10*ac, byaw=-.45-.12*ac, lid=1, goz=(1., 1-min(1, ac)), mutlu=False if not (ac or sg) else True, mc=.6+.4*max(sg, min(1, ac)), gx=.0, gz=.05, pup=.55, kasy=.6*min(1, ac), kul=-.4+.6*ac, kuyr=.5*sn(f*1.2)*(sg+min(1, ac)*.6))
        M.pose((1.02, 5.5, float(tepe_h(1.02, 5.5))), -.45, kay=-.22, ez=.03*sn((f-590)*.105), ayak={(a, b): (0, .12*b, .03) for a in (-1, 1) for b in (-1, 1)}, byan=-.15, begil=.14, byaw=.1, lid=1, mutlu=False, mc=.5, kul=-.4)
if __name__ == '__main__': calistir(pose)
