"""HALTER: kasli patates halteri kaldiramaz, minicik bezelye tek elle kaldirir"""
from studyo import *
from mathutils import Euler
KARE = 204; POZ = [(1, 1.)]
GK, YR = '#3b7af0', '#1a7cec'; gok('fon_', [(0, GK), (1, GK)], GK, 0., 1.05); zemin('yer_', lambda x, y: 0*x, pbr('yerm', YR, .9, Emission_Color=YR, Emission_Strength=.38), (-30, 30), (-9, 60), (4, 4))
RK, RP = lin('#d69a4c'), lin('#ec4a34')
def patates(P): return smin(ell(P, (0, 0, .98), (.57, .48, .72)), ell(P, (.03, 0, 1.42), (.45, .41, .42)), .16)-.012*np.sin(P[..., 0]*7+1)*np.sin(P[..., 2]*6)
mp = pbr('ptm', '#d69a4c', .6, Coat_Weight=.15)
KR = np.interp(np.linspace(0, 1, 16), [0, .16, .32, .50, .56, .70, .88, 1], [.11, .15, .16, .10, .09, .115, .07, .065])     # pazulu kol
A = Karakter('pat', patates, (-.75, -.65, .1), (.75, .65, 2.), .035, mp, yuz=(0, 1.27), aral=.18, gr=.15, agz=.32, agw=.15, iris='mavi', kapak='#c98a3e', kol=(.46, 1.02), kolr=KR, elr=.115, bacak=(.22, .42), bacr=.095, ayr=.15)
ML = A.lid[1].data.materials[0]
for x, z, r in ((-.34, .72, .035), (.30, .62, .045), (.40, .88, .028), (-.16, .56, .028)): q = A.tak(sphere('ben', r, pbr('benm', '#a8702e', .8), None, (x, A.yuzey(x, z)+r*.1, z), 16, (1.2, .3, .8)), False)
# --- sac bandi: beden yuzeyine her kare oturur
MB = pbr('bant', '#f0182e', .7, Emission_Color='#f0182e', Emission_Strength=.08); NA = 72; PZ = [(-.062, .0), (-.055, .040), (0, .050), (.055, .040), (.062, .0)]
BA = mesh('bant', np.zeros((NA*5, 3)), [(i*NA+j, i*NA+(j+1) % NA, (i+1)*NA+(j+1) % NA, (i+1)*NA+j) for i in range(4) for j in range(NA)], MB, A.f)
DG = sphere('dugum', .062, MB, A.f, seg=20); KY = [tube('kuy', [(0, 0, 0)]*6, .03, MB, A.f) for _ in (0, 1)]
def bn(a, z, off):
    d = Vector((cs(a), sn(a), 0)); h = A.bvh.ray_cast(d*3+Vector((0, 0, z)), -d)[0]; p = (h if h is not None else Vector((0, 0, z)))+d*off
    if sn(a) < 0:
        for k in (-1, 1):
            c = A.c[k]; q = .182**2-(p.x-c[0])**2-(p.z-c[2])**2
            if q > 0: p.y = min(p.y, c[1]-math.sqrt(q)-off*.3)
    return p
def bant(zc, eg, sal=0.):
    za = lambda a: zc+eg*cs(a); BA.data.vertices.foreach_set('co', np.array([bn(j*TAU/NA, za(j*TAU/NA)+dz, o) for dz, o in PZ for j in range(NA)], np.float32).ravel()); BA.data.update()
    a = -.42; p = bn(a, za(a), .06); DG.location = p
    for i, t in enumerate(KY): settube(t, [p+Vector((.035*u+(.03+.07*i)*u*u+sal*u*u, -.02*u, (.02-.05*i)*u-(.13+.05*i)*u*u)) for u in np.linspace(0, 1, 6)], np.linspace(.022, .042, 6))
# --- halter (ekseni x)
H = empty('halter'); HI = empty('hi', H); HI.rotation_euler = (0, pi/2, 0); mk, ms, mm = pbr('disk', '#231d2a', .4, Coat_Weight=.2), pbr('sari', '#ffc928', .4, Coat_Weight=.5), metal('cubuk', '#dfe5f2', .28)
def disk(ad, r, h, x, m, b=.025): o = donel(ad, [(r-b*2.4, -h), (r-b, -h), (r-b*.3, -h+b*.3), (r, -h+b), (r, h-b), (r-b*.3, h-b*.3), (r-b, h), (r-b*2.4, h)], m, HI, 48); o.location = (0, 0, x); return o
donel('cub', [(.030, -.71), (.034, -.70), (.034, .70), (.030, .71)], mm, HI, 20)
for s in (-1, 1): disk('bd', .30, .062, s*.515, mk); disk('sd', .21, .040, s*.620, ms, .02); disk('kl', .065, .020, s*.682, mk, .01)
# --- bezelye
B = Karakter('bez', lambda P: ell(P, (0, 0, .205), (.165, .155, .155)), (-.2, -.2, 0), (.2, .2, .42), .012, plastik('bzm', '#7be02c'), yuz=(0, .235), aral=.066, gr=.050, agz=.090, agw=.050, kapak='#66c81f', kol=(.145, .19), kolr=.024, elr=.042, bacak=(.065, .09), bacr=.022, ayr=.050)
B.tak(sphere('yap', .06, plastik('yapm', '#2f9e2a'), None, (.045, 0, .375), 16, (1, .45, .35)), False)
TZ, TR = Toz(8, '#ffffff', .10), Sacil(9, plastik('term', '#a8e6ff'), .040)
def ters(p, pos, egil, yan, ez, kay): e = 1+ez; M = Matrix.Translation(Vector(pos)) @ Matrix.LocRotScale(Vector((0, 0, kay)), Euler((egil, yan, 0)), Vector((e**-.5, e**-.5, e))); return M.inverted() @ Vector(p)

def pose(f):
    camera((0, -7.2, 1.25), (0, 0, .84), 26, fst=11); studyo_isik((0, 0, .9))
    s = 1 if (f//2) % 2 else -1; zor = k_(f, (31, 0), (37, .7), (51, .8), (55, .3), (59, 1.), (73, 1.), (77, 0)); kiz = k_(f, (31, 0), (51, .5), (71, 1), (83, .9), (121, .25), (150, 0))
    # halter
    kal = back(ur(f, 135, 145), 1.6); hz_ = .30+.43*kal+(.05*sn((f-165)*.45)*yum(f, 165, 169)*(1-yum(f, 191, 197)) if f > 165 else 0); hy = -.80-.24*yum(f, 135, 143); H.location = (0, hy, hz_); H.rotation_euler = (0, .035*sn(f*.35)*yum(f, 143, 151), 0)
    # patates
    ur_ = f < 21; sok = yum(f, 137, 143); solu = yum(f, 77, 85)*(1-yum(f, 121, 129))
    kay = k_(f, (19, 0), (29, -.17), (33, -.17), (37, -.08), (51, -.08), (55, -.17), (60, -.05), (74, -.05), (78, -.10), (84, -.07), (121, -.07), (129, 0))
    egil = k_(f, (1, .03), (19, .03), (29, .13), (33, .13), (37, -.10), (51, -.11), (55, .10), (60, -.15), (74, -.16), (78, .02), (84, .13), (121, .13), (135, .06), (141, -.09), (151, -.02), (204, .03))
    yan = .03*s*zor*(f > 57)+.03*sn(f*.45)*(1-yum(f, 17, 25)); ez = .02*sn(f*.2)*(1-zor)+.045*sn(f*.62)*solu+yay(f, 139, .12, .7, .16)+.03*zor
    pos = (.014*s*zor, 0, 0); g = {}
    for k in (-1, 1):
        ov = Vector((k*(.10+.0*f), -.66, .93))+Vector((0, .0, k*.055*sn(f*.95))); tut = ters((k*.25, -.80, .33), pos, egil, yan, ez, kay)
        diz = Vector((k*.33, -.42, .46)); sark = Vector((k*.70, -.10, .50)); hava = Vector((k*.74, -.25, 1.22+.03*s*(f < 151)))
        p = ov.lerp(tut, yum(f, 21, 29)); p = p.lerp(diz, yum(f, 75, 83)); p = p.lerp(sark, yum(f, 123, 131)); p = p.lerp(hava, yum(f, 137, 143)); p = p.lerp(sark+Vector((k*.012*sn(f*.3), 0, 0)), yum(f, 151, 161)); g[k] = p
    dk = k_(f, (21, 0), (29, 1), (75, 1), (83, 0)); dd = lambda k: (k*(.30-.10*dk), .02-.02*dk, -.20+.24*dk)
    mo = k_(f, (31, 0), (35, .55), (51, .65), (55, .4), (59, .8), (73, .85), (77, .5)); mo = mo if f < 79 else (.62+.28*sn(f*.62))*(1-yum(f, 119, 127))+1.35*back(ur(f, 141, 151), 1.5)+(.06*sn(f*.4) if f > 151 else 0)
    ka = k_(f, (1, -.35), (21, -.7), (35, -1.1), (74, -1.2), (80, .8), (119, .7), (127, .2), (137, .2), (143, .7)); ky = k_(f, (1, .15), (31, -.1), (59, -.35), (75, -.2), (81, .1), (137, .1), (143, .3), (161, .3), (167, 1.15))
    gx = k_(f, (1, 0), (99, 0), (103, .75), (111, .6), (121, 0)); gz = k_(f, (1, .1), (11, .1), (15, -.7), (31, -.6), (37, .1), (75, 0), (99, 0), (103, -.6), (121, -.95), (135, -.95), (145, -.75), (181, -.75), (185, .05))
    ld = max(kirp(f, 13, 107, 127), k_(f, (1, .30), (21, .22), (33, .30), (37, .42), (55, .3), (59, .50), (74, .5), (79, .38), (97, .38), (103, .1), (137, .08), (141, 0)), kirp(f, 183, n=2.6))
    A.pose(pos, egil=egil, yan=yan, ez=ez, kay=kay, L=g[-1], R=g[1], dirL=dd(-1), dirR=dd(1), FL=(-.27, 0, 0), FR=(.27, 0, 0), gx=gx, gz=gz, pup=k_(f, (99, .52), (137, .5), (143, .36)), lid=ld, alt=.35*zor, kas=ka, kasy=ky, mo=mo, mw=k_(f, (31, 1.), (37, 1.25), (74, 1.3), (79, .85), (121, 1), (143, .95)), mc=k_(f, (1, .9), (21, .5), (35, -.25), (75, -.2), (121, -.3), (145, 0)), dis=1. if 32 < f < 78 else 0.)
    r = [a*(1-kiz)+b*kiz for a, b in zip(RK, RP)]
    for m, c in ((mp, r), (ML, [x*.88 for x in r[:3]]+[1])): [setattr(n.inputs['Base Color'], 'default_value', c) for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED']
    kd = back(ur(f, 161, 171), 1.2); bant(1.595-.150*kd, .10*kd, .02*sn(f*.5)+.02*s*zor)
    # bezelye: ziplaya ziplaya gelir, halteri kaldirir
    HP = [(89, (1.12, -1.36)), (101, (.76, -1.38)), (111, (.50, -1.38)), (121, (.0, -1.05))]; x, y = HP[0][1]; z = 0; e = 0
    for (a, p), (b, q) in zip(HP, HP[1:]):
        if f >= a: t = ur(f, a+1.5, b); x, y = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t; z = .30*4*t*(1-t); e = .16*sn(pi*t) if 0 < t < 1 else -.22
    if f >= 121: e = yay(f, 121, -.22, .8, .3)-.20*yum(f, 129, 134)*(1-yum(f, 135, 139))+yay(f, 145, -.10, .7, .2)+.10*sok*(1-yum(f, 143, 149))
    B.goster() if f >= 91 else B.gizle()
    if f >= 91:
        bp = (x, y, z); el = Vector((.115, hy-.01, hz_-.005)); up = yum(f, 125, 131); hv = Vector((.24, -.04, .30 if z > .03 else .17)); R = hv.lerp(ters(el, bp, 0, 0, e, 0), up)
        L = Vector((-.24, -.04, .30 if z > .03 else .16)).lerp(Vector((-.20, -.10, .13)), up); mut = f >= 187
        B.pose(bp, yaw=-.5*(1-yum(f, 113, 121)), ez=e, L=L, R=R, dirL=(-.06, 0, .03), dirR=(.05, -.02, -.02) if f > 134 else (.03, -.05, .03), gx=k_(f, (111, -.5), (121, 0)), gz=k_(f, (119, 0), (123, .9), (129, .9), (135, .1)), lid=1. if mut else kirp(f, 117, 155), kas=.0, kasy=.1+.4*sok, mo=k_(f, (91, .5), (119, .4), (123, .0), (133, .0), (137, 1.), (147, .8)), mc=1., mutlu=True)
    TZ(f, 137, (0, .05, .02), 1.0, 12); TR(f, 61, (0, -.05, 1.74), .055, .004, 18)
if __name__ == '__main__': calistir(pose)
