"""KOPUK: ordek yavrusu kopuge gomulur, hapsirir, ibikli kalir"""
import sys; _p = sys.path.pop(0); import dis, inspect; sys.path.insert(0, _p)      # klasordeki ayni adli film dosyalari standart modulleri golgelemesin
from studyo import *
KARE = 204; POZ = [(1, 1.)]; S = 127
fon('#ff549d', '#ff549d')
for q in bpy.data.materials['yerm'].node_tree.nodes:
    if q.type == 'BSDF_PRINCIPLED': q.inputs['Base Color'].default_value = q.inputs['Emission Color'].default_value = lin('#ff4a98')      # ufuk cizgisi kaybolsun
R_ = np.random.default_rng(7); SARI = '#ffc814'; TUR = pbr('gaga', '#ff7a12', .35, Coat_Weight=.5, Emission_Color='#ff7a12', Emission_Strength=.05)
A = Karakter('ord', lambda P: smin(ell(P, (0, 0, 1.0), (.50, .46, .46)), ell(P, (0, .03, .46), (.50, .44, .32)), .08), (-.7, -.65, .05), (.7, .65, 1.6), .03, plastik('om', SARI), yuz=(0, 1.10), aral=.19, gr=.145, agz=.2, agw=.1, iris='mavi', kapak='#f5b400', kasr='#8a4310', kol=(.46, .60), kolr=.065, elr=.12)
for k in (-1, 1): A.el[k].scale = (.75, .85, 1.35)
# gaga
yf = A.yuzey(0, .92); GU, GA = empty('gu', A.f), empty('ga', A.f); GU.location = (0, yf+.03, .935); GA.location = (0, yf+.03, .915)
sphere('gu_', 1, TUR, GU, (0, -.12, .02), 36, (.185, .19, .062)); sphere('ga_', 1, TUR, GA, (0, -.10, -.022), 32, (.150, .16, .045)); sphere('dl_', 1, m_dil, GA, (0, -.10, .012), 24, (.10, .125, .028))
IC = sphere('ic_', 1, m_agiz, A.f, (0, yf+.02, .92), 28, (.13, .05, .05))
# kuvet
MK = pbr('kuv', '#0a86f5', .22, Coat_Weight=.8, Emission_Color='#0098ff', Emission_Strength=.14); AL = pbr('altin', '#ffc93a', .3, Coat_Weight=.5)
KV = donel('kuvet', [(.40, .07), (.55, .09), (.66, .18), (.735, .34), (.775, .56), (.80, .60), (.845, .605), (.868, .64), (.845, .675), (.80, .68), (.755, .655), (.735, .56), (.70, .36), (.60, .20), (.3, .16)], MK); KV.scale = (1, .82, 1)
SU = donel('su', [(.1, .50), (.735, .53), (.738, .535), (.1, .54)], pbr('sum', '#8fe3ff', .12, Emission_Color='#8fe3ff', Emission_Strength=.1)); SU.scale = (1, .82, 1)
for x, y in ((-.42, -.34), (.42, -.34), (-.42, .34), (.42, .34)): sphere('ayak', .095, AL, None, (x, y, .085), 24, (1, 1, .9))
# sampuan
YS = pbr('samp', '#57d93a', .15, Coat_Weight=1., Emission_Color='#57d93a', Emission_Strength=.08)
DM = sdf('damla', lambda P: smin(np.linalg.norm(P, axis=-1)-.10, cone(P, (0, 0, .02), (0, 0, .24), .075, .008), .04), (-.14, -.14, -.14), (.14, .14, .30), .012, YS); BL = sphere('blob', .15, YS, A.f, (0, -.06, 1.445), 32)
# kopuk: hepsi tek mesh (yerel konum, yaricap, dogum, buyume suresi, tur)
B_ = np.array([(sn(pi*i/9)*cs(TAU*j/16), sn(pi*i/9)*sn(TAU*j/16), cs(pi*i/9)) for i in range(10) for j in range(16)]); _q = [(i*16+j, (i+1)*16+j, (i+1)*16+(j+1) % 16, i*16+(j+1) % 16) for i in range(9) for j in range(16)]
P, R, D, U, TIP = [], [], [], [], []
def ek(p, r, d, u, t): P.append(p); R.append(r); D.append(d); U.append(u); TIP.append(t)
for z, q, n, r in ((1.42, .40, 9, .195), (1.60, .31, 8, .185), (1.77, .20, 6, .17), (1.92, .10, 3, .145), (2.05, 0, 1, .115), (2.15, .02, 1, .07)):      # dag (28)
    for j in range(n): a = TAU*(j+.5*(n % 2))/n; ek((q*cs(a), q*sn(a)*.9, z+R_.uniform(-.02, .02)), r*R_.uniform(.92, 1.08), 25+R_.uniform(0, 8), 10, 0)
for j in range(16): a = pi/2+(j+.5)/16*TAU; s_ = abs(j-7.5)/8; ek((.49*cs(a), -.27, 1.04+.42*sn(a)), .155*R_.uniform(.9, 1.1), 56+22*(1-s_)+R_.uniform(-2, 2), 10, 1)      # yuz cevresi: ustten alta
for j in range(13): a = -.55+j/12*(pi+1.1); ek((.60*cs(a), -.02, 1.05+.46*sn(a)), .19*R_.uniform(.9, 1.1), 50+22*(1-max(0, sn(a)))+R_.uniform(-2, 2), 10, 1)
for k, d in ((-1, 91), (1, 97)):                                                                                                                                        # gozler tek tek
    for p, r, g in (((k*.20, -.46, 1.10), .20, 0), ((k*.15, -.42, 1.27), .15, 0), ((k*.35, -.38, 1.0), .16, 1), ((k*.36, -.36, 1.22), .14, 1)): ek(p, r, d+g, 5, 2)
for p, r, g in (((0, -.66, .93), .20, 0), ((.17, -.56, .90), .17, 1), ((-.17, -.56, .90), .17, 1), ((0, -.50, .76), .16, 1), ((0, -.50, 1.12), .15, 1)): ek(p, r, 103+g, 5, 2)
P, R, D, U, TIP = np.array(P), np.array(R), np.array(D), np.array(U), np.array(TIP); NB = len(P); FZ = R_.uniform(0, TAU, NB)
IB = {}; sira = list(R_.permutation(28)[:20])                 # dagin 20 topu ibik olur
for li, (a, L) in enumerate(zip((-.72, -.36, 0, .36, .72), (.27, .40, .50, .40, .27))):
    for m in range(4): h = L*(0, .36, .70, 1)[m]; x0 = .30*(li-2)/2; IB[sira[li*4+m]] = ((x0+sn(a)*h*.9+.05*(m/3)**2, -.06, 1+.455*math.sqrt(1-(x0/.5)**2)+.03+cs(a)*h), (.150, .145, .125, .092)[m]*(1.08 if li == 2 else 1), h)
YER = {}; kalan = [i for i in range(NB) if i not in IB]; R_.shuffle(kalan); _on = sorted(kalan, key=lambda i: P[i, 2]+.4*(P[i, 1] > -.2))[:9]; kalan = _on+[i for i in kalan if i not in _on]
RIM = [(-.62, -.45), (.52, -.55), (.10, -.695), (-.28, -.655), (.80, -.12)]; ON = [(-.55, -1.05), (.62, -1.15), (.2, -1.35), (-.2, -1.0)]
for j, i in enumerate(kalan):
    sx = np.sign(P[i, 0]) or 1
    if j < 5: q = min(RIM, key=lambda q: abs(q[0]-P[i, 0])); RIM.remove(q); r = R_.uniform(.07, .10); L_ = (*q, .68+r*.55); t, h = 9+j, .10
    elif j < 9: q = min(ON, key=lambda q: abs(q[0]-P[i, 0])); ON.remove(q); r = R_.uniform(.09, .14); L_ = (*q, r*.6); t, h = 8+j, .30
    else: r = R[i]*R_.uniform(.65, .85); L_ = (sx*R_.uniform(1.15, 2.0), R_.uniform(-.3, 2.2), r*.6); t, h = R_.uniform(11, 19), R_.uniform(.45, 1.05)
    YER[i] = (np.array(L_), t, h, r)
KP = mesh('kopuk', np.zeros((160*NB, 3)), [tuple(v+160*k for v in q) for k in range(NB) for q in _q], pbr('kopm', '#f7fbff', .6, Emission_Color='#dcf0ff', Emission_Strength=.13))
def par(f):
    hap = soner(f, S, 9) if f >= S else 0; nef = k_(f, (109, 0), (114, .35), (117, .2), (125, 1), (127, 0))
    return dict(pos=(0, .10*(k_(f, (S+8, 1), (S+18, 0)) if f >= S else 0)-.05*nef, .06+(.13*k_(f, (S+8, 1), (S+18, 0)) if f >= S else 0)), egil=k_(f, (S+6, .22), (S+18, -.02), (S+26, 0)) if f >= S else -.13*nef, yan=.03*sn(f*.42)*yum(f, 25, 30)*(1-yum(f, 80, 88))+k_(f, (170, 0), (178, .07)), yaw=k_(f, (170, 0), (179, .20)), ez=.012*sn(f*.2)+yay(f, 13, -.07, .8, .2)*(f < 40)+.06*nef-.10*hap*cs(.7*(f-S))+yay(f, 184, .03, .8, .2))
def Mt(p): e = 1+p['ez']; return Matrix.LocRotScale(Vector(p['pos']), Euler((0, 0, p['yaw'])), Vector((1, 1, 1))) @ Matrix.LocRotScale(Vector((0, 0, 0)), Euler((p['egil'], p['yan'], 0)), Vector((e**-.5, e**-.5, e)))
from mathutils import Euler
def don(M, X): M = np.array(M); return X@M[:3, :3].T+M[:3, 3]
def pose(f):
    camera((0, -7.2, 1.15), (0, 0, .94), 26, fst=9); studyo_isik(key=280, fill=110)
    p = par(f); M = Mt(p); IM = M.inverted(); yerel = lambda *a: tuple(IM @ Vector(a)); G = k_(f, (25, 0), (45, .30), (66, .68), (88, 1)); ov = f*.62
    # kanatlar: kenar -> ov -> kenar -> hapsu acilis -> kenar -> saci tara
    def kanat(k):
        ken = Vector(yerel(k*.66, -.44, .75)); o_ = Vector((k*(.33+.30*G), -.22-.20*G, 1.50+.04*G+k*.08*sn(ov))); a = yum(f, 16, 24)*(1-yum(f, 80, 88)); T_ = ken.lerp(o_, a)
        if S <= f < S+26: T_ = ken.lerp(Vector((k*.80, -.22, 1.12)), k_(f, (S+10, 1), (S+22, 0)))
        if k > 0 and f >= 160: T_ = Vector(kv(f, (166, ken), (174, (.50, -.36, 1.42)), (180, (.43, -.26, 1.72)), (186, (.60, -.24, 1.56)), (195, ken)))
        return tuple(T_)
    ov_mut = 29 <= f < 57; hap = S <= f < S+10
    lid = 1. if ov_mut or hap else max(kirp(f, 15, 87, 147, 153, n=2.5), .44*yum(f, 170, 177), k_(f, (S+9, 1), (S+13, 0)) if f >= S else 0)
    if f < 27: gz, gx = k_(f, (13, 1), (19, .3)), 0
    else: gz = k_(f, (57, 0), (61, .9), (68, .9), (72, 0), (90, .1), (92, .2), (S, 0), (152, 0), (156, 1), (166, 1), (171, 0)); gx = k_(f, (66, 0), (70, -.9), (76, -.9), (80, .9), (87, .9), (91, -.9), (94, -.9), (97, .7), (S, 0), (178, 0), (188, .15))
    bu = k_(f, (57, 0), (62, 1), (S, 1), (168, 1), (174, 0)); hav = k_(f, (168, 0), (176, 1))
    A.pose(**p, lid=lid, mutlu=ov_mut, gx=gx, gz=gz, pup=k_(f, (57, .55), (62, .34), (S, .30), (166, .34), (174, .60)), kas=.75*bu-.55*hav, kasy=.6*bu+.15*hav, L=kanat(-1), R=kanat(1)); show([A.ag, A.mo, A.du, A.di, A.ds, A.pr[-1], A.pr[1]], False)
    ac = max(k_(f, (1, .25), (11, .5), (15, .8), (22, .15), (28, .25)), 0) if f < 29 else .28+.14*sn(f*.62) if f < 57 else k_(f, (57, .2), (62, .75), (72, .45), (86, .5), (92, .9), (102, .35), (S-1, .2)) if f < S else k_(f, (S+5, 1.35), (S+12, .5), (152, .35), (157, .75), (167, .65), (175, .10))
    GU.rotation_euler = (-.26*ac, .10*hav, 0); GA.rotation_euler = (.62*ac, .10*hav, 0); IC.scale = (.135, .05, .03+.075*ac); IC.location.z = .92-.03*ac
    # sampuan
    show([DM], f < 13); t = ur(f, 1, 13); DM.location = (0, -.06, 2.22-.62*t**1.6); show([BL], 13 <= f < 60); q = 1+yay(f, 13, .5, 1., .22)*(f >= 13); w = 1+.25*yum(f, 13, 24); BL.scale = (w*q, w*q*.9, .42/q)
    # kopuk
    X, r = np.zeros((NB, 3)), np.zeros(NB); sus = 1-yum(f, 104, 110)
    b = np.array([back((min(f, S)-d)/u, 1.6) if min(f, S) > d else 0 for d, u in zip(D, U)]); Xl = P.copy(); dg = TIP == 0
    Gd = G+.02*sn(f*.62)*(1-yum(f, 80, 90))*yum(f, 30, 40); Xl[dg] = np.c_[P[dg, 0]*(.42+.58*Gd), P[dg, 1]*(.42+.58*Gd)-.04, 1.40+(P[dg, 2]-1.40)*(.18+.82*Gd)]; rl = R*b*np.where(dg, .42+.58*Gd, 1)*(1+(.015+.035*sus)*np.sin(f*.45+FZ))
    nef = k_(f, (109, 0), (114, .35), (117, .2), (125, 1)) if f < S else 1.; Xl = Xl*(1, 1, 1)+(Xl-np.array((0, 0, 1.05)))*.06*nef
    if f < S: X, r = don(M, Xl), rl
    else:
        X0 = don(Mt(par(S-2)), Xl); t = f-S+2
        for i, (L_, T_, h, r1) in YER.items(): u = min(1, t/T_); X[i] = X0[i]*(1-u)+L_*u; X[i, 1] = X0[i, 1]*(1-u*u)+L_[1]*u*u; X[i, 2] += 4*h*u*(1-u); r[i] = R[i]*(1-u)+r1*u
        ib = np.array(list(IB)); u = back(ur(f, S-2, S+9), 1.8); H_ = np.array([IB[i][2] for i in ib]); C_ = np.array([IB[i][0] for i in ib]); s_ = .55*yay(f, S+7, 1, .75, .10)+.35*yay(f, 184, 1, .8, .13)-.35*k_(f, (174, 0), (181, 1), (185, 0)); C_ = C_+np.c_[s_*H_*.8, 0*H_, -abs(s_)*H_*.25]
        Xi = Xl[ib]*(1-u)+C_*u; X[ib] = don(M, Xi); r[ib] = R[ib]*(1-min(u, 1))+np.array([IB[i][1] for i in ib])*min(u, 1)
    KP.data.vertices.foreach_set('co', (X[:, None]+B_[None]*r[:, None, None]).astype(np.float32).ravel()); KP.data.update()
if __name__ == '__main__': calistir(pose)
