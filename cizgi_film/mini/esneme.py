"""ESNEME: ust uste uc meyve. Domates esner, limona bulasir, yaban mersini direnir ama en buyuk esnemeyi o yapar. Hepsi uyur; mersinin horultusu digerlerini uyandirir"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
fon('#19b7a6', '#19b7a6')
def mey(ad, r, renk, kapak, iris, **k): return Karakter(ad, lambda P: ell(P, (0, 0, r[2]), r), (-.8, -.7, -.1), (.8, .7, 1.4), .03, plastik(ad+'m', renk), yuz=(0, r[2]*1.22), aral=.17, gr=.135, agz=.27, agw=.12, iris=iris, kapak=kapak, kol=(r[0]*.9, r[2]*.95), **k)
A = mey('dom', (.60, .52, .52), '#ff4636', '#dd3528', 'mavi', bacak=(.18, .12)); B = mey('lim', (.56, .50, .46), '#ffd62e', '#eab81a', 'yesil'); C = mey('mer', (.50, .46, .43), '#5b55e8', '#4540c4', 'amber')
A.tak(sphere('sap', .17, plastik('sp', '#2f9b3c'), None, (0, 0, 1.04), scale=(1, 1, .3)))
TAC = C.tak(donel('tac', [(.0, .0), (.10, .0), (.17, .09), (.13, .06), (.0, .03)], plastik('tc', '#3a35a8'), None)); TAC.location = (0, 0, .84)
def esne(f, a, b):      # 0..1 agiz acikligi: yavas acilir, tepede bekler, kapanir
    return yum(f, a, a+13)*(1-yum(f, b-8, b))
def pose(f):
    camera((0, -8.2, 1.35), (0, 0, 1.27), 26, fst=11); studyo_isik((0, 0, 1.3), olcek=1.45)
    ya, yb, yc = esne(f, 7, 42), esne(f, 37, 72), esne(f, 99, 140); uy = lambda a: yum(f, a, a+9)
    ho = max(0, sn((f-163)*TAU/22-.6)) if f > 163 else 0.; irk = back(ur(f, 175, 179)) if f >= 175 else 0.
    ua, ub, uc = uy(143)*(1-irk), uy(147)*(1-irk), uy(150); tit = (.016*sn(f*2.6) if 74 <= f < 99 else 0)
    ea, eb, ec = .12*ya-.04*ua+.05*irk*soner(f, 175, 8), .12*yb-.04*ub+.05*irk*soner(f, 175, 8), .20*yc+.09*ho*uc-.03*uc
    sal = .035*sn(f*.09)+.05*yc*sn((f-99)*.06)
    kol = lambda g, x=.62, z=.44: dict(L=(-x-.05*g, -.22, z+.75*g), R=(x+.05*g, -.22, z+.75*g))
    A.pose((0, 0, 0), sc=.98, ez=ea, yan=sal*.3, lid=max(.75*ya, ua, kirp(f, 3)), mutlu=False, mo=max(1.45*ya, .9*irk*(1 if f > 175 else 0)), mc=.0 if (ya > .1 or irk) else (.9 if ua < .5 else .4), mw=1+.15*ya, kas=-.3*ya, kasy=.8*ya+irk, pup=.55-.25*irk, gz=.55*max(yum(f, 44, 52)*(1-uy(143)), irk), **kol(ya))
    zb = .98*1.0*(1+ea); xb = sal*.9
    B.pose((xb, 0, zb-.07), sc=.98, ez=eb, yan=sal*.6, lid=max(.75*yb, ub, kirp(f, 12)), mutlu=False, mo=max(1.45*yb, .9*irk), mc=0. if (yb > .1 or irk) else (.9 if ub < .5 else .4), mw=1+.15*yb, kas=-.3*yb, kasy=.8*yb+irk+.6*yum(f, 20, 28)*(1-yum(f, 34, 38)), pup=.55-.25*irk, gz=-.55*yum(f, 14, 22)*(1-yum(f, 34, 40))+.55*max(yum(f, 74, 82)*(1-uy(147)), irk), **kol(yb, .60, .38))
    zc = zb-.07+.98*.90*(1+eb); di = yum(f, 70, 78)*(1-yum(f, 95, 100)); K = kol(yc, .56, .34); el = lambda k: tuple(Vector(K['L' if k < 0 else 'R']).lerp(Vector((k*.09, -.56, .30)), di))
    C.pose((xb+sal*1.2+tit, 0, zc-.06), sc=.98, ez=ec+.05*di*abs(sn(f*1.3)), yan=sal, lid=max(.85*yc, uc, kirp(f, 30, 60), .35*di), mutlu=False, mo=max(1.95*yc, .75*ho*uc), mc=0. if yc > .1 or ho*uc > .06 else (.9 if f < 62 else -.5*(1-uc)), mw=1+.30*yc-.25*uc, kas=.8*di-.4*yc, kasy=1.*yc-.2*di, pup=.55-.12*di, gz=-.55*yum(f, 48, 56)*(1-yum(f, 74, 80)), L=el(-1), R=el(1))
if __name__ == '__main__': calistir(pose)
