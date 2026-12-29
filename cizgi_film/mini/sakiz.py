"""SAKIZ: pembe ayicik jelibon balon sisirir, balon onu yerden kaldirir, POP, sakiz yuzune yapisir"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]; KAPAK = 121
fon('#14b8b4', '#14b8b4')
AR, GR, YZ, AG = .20, .135, 1.06, .32; ZM = YZ-AG
def beden(P):
    d = smin(ell(P, (0, 0, 1.0), (.52, .43, .45)), ell(P, (0, 0, .48), (.41, .35, .36)), .10)
    for k in (-1, 1): d = smin(d, ell(P, (k*.37, .02, 1.37), (.17, .12, .17)), .05)
    return smin(d, ell(P, (0, -.36, .80), (.23, .15, .16)), .07)
m_ayi = pbr('ayi', '#ff2a80', .20, Coat_Weight=1., Emission_Color='#ff2a80', Emission_Strength=.10); m_sk = pbr('sakiz', '#ff78bd', .22, Coat_Weight=1., Emission_Color='#ff78bd', Emission_Strength=.16)
A = Karakter('ayi', beden, (-.7, -.65, 0), (.7, .6, 1.7), .03, m_ayi, yuz=(0, YZ), aral=AR, gr=GR, agz=AG, agw=.12, iris='kahve', kapak='#f0206f', kol=(.36, .66), bacak=(.20, .24), kolr=.105, elr=.135, bacr=.12, ayr=.15)
YN = A.yuzey(0, .885); BUR = A.tak(sphere('burun', .062, m_kara, None, (0, YN-.012, .885), 28, (1.25, .8, .85)))
for k in (-1, 1): A.tak(sphere('kulak', .09, pbr('kul', '#ff86b8', .5), None, (k*.375, A.yuzey(k*.375, 1.40)+.012, 1.40), 24, (1, .35, 1)))
YM = A.yuzey(0, ZM)
# yuze yapisan sakiz: bedenin kabugu, goz delikli, asagi sarkik
def _yama(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; d2 = lambda a, b, r: np.hypot(x-a, z-b)-r
    def kap(a, z0, z1, r): return np.hypot(x-a, z-np.clip(z, z0, z1))-r
    q = d2(0, .95, .34)
    for c in (d2(-.36, .84, .12), d2(.37, .92, .12), d2(-.25, 1.24, .11), d2(.16, 1.30, .12), kap(-.20, .56, .75, .065), kap(.10, .48, .70, .06), kap(.27, .62, .75, .05)): q = smin(q, c, .10)
    ka = lambda a, b, k: -smin(-a, -b, k)
    s = smin(beden(P), np.linalg.norm(P-np.array((0, YN-.01, .885)), axis=-1)-.05, .08)-.05; s = ka(ka(s, q, .05), y+.06, .03)
    for k in (-1, 1): s = ka(s, GR*1.10-d2(k*AR, YZ, 0), .025)
    return s
SP = A.tak(sdf('yapis', _yama, (-.7, -.75, .3), (.7, .05, 1.6), .022, m_sk)); SV = np.empty(len(SP.data.vertices)*3); SP.data.vertices.foreach_get('co', SV); SV = SV.reshape(-1, 3).copy()
SW = np.exp(-(SV[:, 0]/.21)**2-((SV[:, 2]-ZM+.03)/.13)**2)
AGZ = A.tak(tube('agz2', [(0, 0, 0)]*15, .016, pbr('agzc', '#a8246a', .6)))
BAL = sphere('balon', 1., m_sk, None, seg=64); BOY = tube('boyun', [(0, 0, 0)]*14, .03, m_sk); PAR = [sphere('par', 1., m_hl, None, seg=20) for _ in range(2)]
SAC = Sacil(13, m_sk, .075); SAC.d = np.array([(cs(q), -.25+.2*(i % 2), sn(q)) for i, q in enumerate(np.radians(np.linspace(-28, 208, 13)))]); SAC.h = np.array([1.05, .85, 1.1, .8, 1., .9, 1.1, .85, 1., .8, 1.1, .9, 1.05]); TZ = Toz(8, '#b8f7f2', .075)
POPF, DUS, KON = 133, 139, 147
def pose(f):
    sak = f >= POPF; otur = f >= KON; uc = 81 <= f < KON
    d = k_(f, (29, 6.9), (99, 9.2), (137, 9.2), (177, 6.3)); tz = k_(f, (29, .94), (99, 1.50), (137, 1.50), (165, .84)); camera((0, -d, tz+.18), (0, 0, tz), 26, fst=11); studyo_isik((0, 0, 1.1))
    z = k_(f, (79, 0), (103, .30), (131, .38)); z += .025*sn((f-81)*.22)*yum(f, 85, 100) if f < DUS else 0.
    z = .38*(1-ur(f, DUS, KON)**2) if f >= DUS else .38 if sak else z
    sal = .11*sn((f-81)*.16)*yum(f, 81, 95)*(1-yum(f, 135, 145)); a = (f-81)*.62
    cig = f < 15 or f >= 171; cg = max(0, sn((f-1)*.75)) if f < 15 else abs(sn((f-171)*.35))*(1-yum(f, 185, 190)) if f >= 171 else 0.       # cigneme
    puf = sum(sn(pi*ur(f, p, p+10)) for p in (17, 31, 47, 61))
    ez = -.05*cg+.05*puf+.14*yum(f, 71, 81)*(1-yum(f, 85, 101))+.05*yum(f, 85, 101)*(not otur)+.015*sn(f*.2)
    if DUS <= f < KON: ez = .10
    if otur: ez = -.30*soner(f, KON, 5)*cs(.75*(f-KON))-.05*cg+.012*sn(f*.2)
    kay = -.125*(1+ez) if otur else -.125*ur(f, DUS, KON)
    if uc and f < DUS: FL, FR = [(k*(.24+.03*sn(a)), -.05-.17*cs(a+(k > 0)*pi), -.05+.13*max(0, sn(a+(k > 0)*pi))) for k in (-1, 1)]
    elif f >= POPF: u = ur(f, DUS, KON); FL, FR = [(k*(.24+.10*u), -.05-.46*u, .02*u+.10*sn(pi*u)) for k in (-1, 1)]
    else: FL, FR = None, None
    fl = yum(f, 75, 87)*(1-yum(f, 133, 137)); du = ur(f, DUS, DUS+4)*(1-ur(f, KON, KON+8))
    H = [Vector((k*(.55+.17*fl+.06*du), -.25, .46+.05*puf+fl*(.36+.20*sn(a*1.1+(k > 0)*2.2))+.62*du-(.10 if otur else 0))) for k in (-1, 1)]
    if otur and f >= KON+8: H = [Vector((k*.55, -.26, .36+.015*sn(f*.2))) for k in (-1, 1)]
    r = k_(f, (15, .02), (23, .15), (29, .16), (41, .28), (47, .29), (57, .52), (63, .53), (75, .70), (125, .74), (131, .80)); L_ = k_(f, (15, 0), (27, .02), (45, .50), (77, .60)); th = k_(f, (23, .05), (41, 1.15), (63, 1.42)); mini = f >= 191
    if mini: r = k_(f, (189, .03), (197, .125)); L_, th = .03, -.05
    if 121 <= f < POPF: r *= 1+.018*(1 if f % 4 == 1 else -1)
    kor = yum(f, 71, 79)*(1-yum(f, 155, 165)); sasi = (yum(f, 17, 23)*(1-yum(f, 37, 47))*.55+yum(f, 189, 195)*.55)
    gz = k_(f, (21, 0), (27, -.45), (43, .75), (71, .8), (77, -.5), (89, -.6), (95, .8), (107, .8), (113, -.1), (133, 0)) if f < POPF else k_(f, (187, 0), (193, -.55))
    gx = k_(f, (1, 0), (175, 0), (179, .5), (183, .5), (187, 0)); lid = max(kirp(f, 11, 53, n=2.6), kirp(f, 157, 163, 171, n=3.2), .22*yum(f, 173, 179)*(1-yum(f, 187, 191)), .9*(1-ur(f, KON, KON+4)) if otur else 0)
    fl15 = 15 <= f < POPF
    A.pose((-ZM*sal, 0, z), yan=sal, egil=-.06*fl, ez=ez, kay=kay, gx=gx, gz=gz, pup=.55-.27*kor, lid=lid, kas=.9*kor, kasy=1.0*kor+.5*sasi, mo=.30 if fl15 else .75*cg, mw=.45 if fl15 else 1-.25*cg, mc=.8 if not fl15 else 0, L=H[0], R=H[1], FL=FL, FR=FR)
    s = 1+.20*kor*(not sak)+.06*kor*sak
    for k in (-1, 1): A.eye[k].scale = (s,)*3; A.ker[k].rotation_euler = (-gz*.55, 0, gx*.55-k*sasi)
    show([BUR]+list(A.kas.values())+A.yan, not sak); show([SP], sak); show([AGZ], sak and f >= KON)
    if sak:
        show([A.ag, A.mo, A.du, A.di, A.ds], False); w = SV.copy(); yn = .05*sn((f-171)*.35)*(1-yum(f, 184, 190)) if f >= 171 else 0.; w[:, 2] -= SW*.07*cg; w[:, 1] -= SW*.035*cg; w[:, 0] += SW*yn
        tit = soner(f, POPF, 3)*.05+soner(f, KON, 4)*.05*cs((f-KON)*.8); alt_ = np.clip((.72-SV[:, 2])/.3, 0, 1); w[:, 2] -= alt_*(tit+.07*yum(f, 149, 169)); SP.data.vertices.foreach_set('co', w.astype(np.float32).ravel()); SP.data.update()
        t = np.linspace(-1, 1, 15); x = t*(.115-.03*cg); q = ZM-.01-.07*cg+(.022*(t*t)-.01)*(1 if f >= 171 else -.8); settube(AGZ, [(b+yn, A.yuzey(b, ZM)-.062-.035*cg*(1-b*b*20), c) for b, c in zip(x, q)], .016*(1-.35*t**4))
    gor = 15 <= f < POPF or mini; show([BAL], gor); show([BOY], gor and not mini); show(PAR, gor)
    M = A.dunya((0, YM-(.06 if mini else .01), ZM)); D = Vector((0, -cs(th), sn(th)))
    if gor:
        C = M+D*(L_+r*.97)+Vector((.05*sn(f*.09)*yum(f, 45, 75)*(not mini), 0, 0)); wb = .035*sn(f*.45)*min(1, r*2); BAL.location = C; BAL.scale = (r*(1+wb), r*(1+wb), r*(1-wb)); B = C-D*r*.93; mid = M+Vector((0, -.13-.10*(1-ur(L_, 0, .3)), 0)); u = np.linspace(0, 1, 14)
        settube(BOY, bez([M, M.lerp(mid, .8), mid.lerp(B, .5), B], 14), .034+.05*(1-u)**4+min(.16, r*.28)*u**5)
        for o, (dx, dy, dz), q in zip(PAR, ((-.42, -.72, .55), (-.60, -.72, .28)), (.10, .05)): v = Vector((dx, dy, dz)).normalized(); o.location = C+v*r*.985; o.scale = (q*r*1.5, q*r*.35, q*r); o.rotation_euler = (0, .6, 0)
    SAC(f if sak else 0, POPF-6, (0, -.65, 2.25), .115, .0085, 28); TZ(f, KON, (0, .30, .05), 1.3, 9)
if __name__ == '__main__': calistir(pose)
