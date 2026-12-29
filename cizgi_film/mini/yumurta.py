"""YUMURTA: ic ice yumurtalar acilir, en icten minik civciv cikar ve dev gibi kukrer"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]; KAPAK = 151
fon('#12b4dc', '#12b4dc')
P1, P2, P3 = 31, 69, 101          # catlama kareleri
UC = 12                           # ziplama suresi
KUK, KUS = 141, 173               # kukreme basi / sonu
def benek(ad, renk, nokta, olc):
    m, n, o = newmat(ad); tc = n('ShaderNodeTexCoord'); v = n('ShaderNodeTexVoronoi', Vector=tc.outputs[3], Scale=olc, Randomness=.55); c = n.ramp(v.outputs[0], [(.33, nokta), (.36, renk)])
    b = n('ShaderNodeBsdfPrincipled', Roughness=.35, i0=c); n.set(b, 'Coat Weight', .5); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .05); n.set(o, 0, b.outputs[0]); return m
def rz(z, R, H):
    c = .42*H; h = c if z < c else H-c; return R*math.sqrt(max(0, 1-((z-c)/h)**2))
def zig(a, zs, H): t = (a/TAU*11) % 1; return zs+.045*H*(abs(2*t-1)*2-1)
def kabuk(ad, R, H, zs, mat, ic, ust):
    """yarim kabuk: disi benekli, ici acik renk; ekseni pivotta"""
    e = empty(ad); na, nr = 88, 14; hh = (H-zs)/2 if ust else zs/2; pv = zs+hh if ust else hh
    def yuz(kal):
        V = []
        for i in range(nr+1):
            for j in range(na):
                a = TAU*j/na; z1 = zig(a, zs, H); q = cs(i/nr*pi/2); z = (H-(H-z1)*(1-q)) if ust else z1*(1-q)     # i=0 tepe, i=nr kenar
                r = rz(z, R, H); V.append((r*cs(a)*(1-kal/R), r*sn(a)*(1-kal/R), z+(-kal if ust else kal)*q))
        return V
    F = [(i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j) for i in range(nr) for j in range(na)]
    A, B = yuz(0), yuz(.035*H); d = mesh(ad+'d', A, F, mat, e); K = A[-na:]+B[-na:]; n0 = len(B); G = F+[(n0+j, n0+(j+1) % na, n0+na+(j+1) % na, n0+na+j) for j in range(na)]
    c = mesh(ad+'c', B+K, G, ic, e); d.location = c.location = (0, 0, -pv); return e, hh, pv
class Yumurta:
    def __init__(s, ad, R, H, renk, nokta, olc, ic, iris, kapak):
        s.R, s.H = R, H; q = H/1.5; s.zs = .655*H; mat = benek(ad+'m', renk, nokta, olc); g = donel(ad+'b', [(max(rz(z, R, H), .004), z) for z in (H*(1-cs(t))/2 for t in np.linspace(.03, pi-.03, 40))], mat)
        s.K = Karakter(ad, g, yuz=(0, .64*q), aral=.19*q, gr=.155*q, agz=.27*q, agw=.12*q, iris=iris, kapak=kapak)
        def cz(a0, a1, n): return [((rz(z, R, H)+.004)*cs(a), (rz(z, R, H)+.004)*sn(a), z) for a in np.linspace(a0, a1, n) for z in [zig(a, s.zs, H)]]
        s.cat = [s.K.tak(tube(ad+'c%d' % i, cz(-pi/2-w, -pi/2+w, 60), .013*q, m_kas, None), False) for i, w in enumerate((.42, 1.15))]
        im = pbr(ad+'ic', ic, .7, Emission_Color=ic, Emission_Strength=.08); s.U, s.uh, s.up = kabuk(ad+'u', R, H, s.zs, mat, im, True); s.A, s.ah, s.ap = kabuk(ad+'a', R, H, s.zs, mat, im, False)
Y = [Yumurta('y1', .60, 1.50, '#fff1d2', '#ff7a2e', 3.6, '#fffaf0', 'mavi', '#ffdca0'), Yumurta('y2', .42, 1.08, '#ff4f93', '#ffe14d', 5.0, '#ffe3ee', 'yesil', '#e23a7c'), Yumurta('y3', .29, .76, '#7d45f0', '#8dff9a', 7.2, '#e9deff', 'amber', '#6633d0')]
YER = [(1.12, 2.0), (.80, .94), (.43, .32)]       # acilan kabuklarin durdugu yer
C = Karakter('civ', lambda P: smin(ell(P, (0, 0, .27), (.25, .235, .25)), ell(P, (0, 0, .40), (.215, .205, .21)), .08), (-.32, -.32, -.02), (.32, .32, .68), .014, kece('cv', '#ffd21c', '#ffc400'), yuz=(0, .425), aral=.098, gr=.068, agz=.165, agw=.062, iris='kahve', kapak='#f2b705', kol=(.215, .30), bacak=(.09, .06), kolr=.035, elr=.052, bacr=.017, ayr=.045, bacm=plastik('by', '#ff7a1a'))
GAGA = C.tak(sphere('gaga', .05, plastik('gg', '#ff7a1a'), None, (0, 0, 0), scale=(1.15, 1.0, .62)))
for i, (x, z) in enumerate(((-.05, .70), (0, .74), (.055, .69))): C.tak(tube('pus%d' % i, [(0, 0, .58), (x*.4, 0, .64), (x*1.3, -.02, z)], .016, C.o.data.materials[0], None))
TZ = [Toz(7, '#ffffff', .11), Toz(7, '#ffffff', .07)]
BAS, CAT = [1, P1, P2, P3], [P1, P2, P3]
def it(f):      # kukreme ruzgari: kabuklar ayni miktarda geri kayar
    t = ur(f, KUK, KUS-3); return 1-(1-t)**2
def hop(f, f0, h):
    t = (f-f0)/UC; z = 4*h*t*(1-t) if 0 <= t < 1 else 0.; e = .16*(1-abs(2*t-1)) if 0 <= t < 1 else -.24*soner(f, f0+UC, 4)*cs(.8*(f-f0-UC)) if t >= 1 else 0.; return max(z, 0), e
def pose(f):
    kuk = KUK <= f < KUS; g = yum(f, KUK-2, KUK+4)*(1-yum(f, KUS-2, KUS+5))
    s = Vector((.030*g*sn(f*2.3), 0, .030*g*cs(f*2.9))); tz = k_(f, (33, .92), (58, .70), (71, .70), (92, .47), (101, .47), (107, .58), (124, .37))+.10*g; fv = k_(f, (33, 25), (58, 20.5), (71, 20.5), (92, 15.5), (107, 15.5), (126, 13.2))+2.2*g
    camera((0, -7.2, 1.15), Vector((0, 0, tz))+s*.6, fv, fst=9, roll=.018*g*sn(f*1.7)); studyo_isik((0, 0, .8))
    for i, y in enumerate(Y):
        a, b = BAS[i], CAT[i]; K = y.K; q = y.H/1.5
        if a <= f < b:
            K.goster(); z, e = hop(f, a, Y[i-1].zs+.12) if i else (0, 0); don = b-(18 if i == 0 else 12); tr = yum(f, don-4, b-2) if i else .35+.65*yum(f, 5, b-2)
            yer = f >= a+UC or i == 0; ti = tr if yer else 0
            gx = k_(f, (3, 0), (7, -.9), (12, -.9), (16, .9), (21, .9), (24, 0)) if i == 0 else k_(f, (a+UC+2, 0), (a+UC+5, -.9), (a+UC+9, -.9), (a+UC+12, .9), (b-4, .9))
            K.pose((.030*q*ti*sn(f*2.1), 0, z), yan=.05*ti*sn(f*2.1+.6), ez=e+.03*ti*sn(f*1.4), gx=gx, gz=.75*yum(f, don+4, don+8), pup=.34 if yer else .5, lid=kirp(f, a+UC+3 if i else 3), kas=.75, kasy=.35, mo=.42+.45*tr if yer else 1.0, mw=.62+.2*tr, mc=-.25)
            show([y.cat[0]], don <= f < don+6); show([y.cat[1]], f >= don+6)
        else: K.gizle()
        ac = f >= b; show([y.U, y.A], ac)
        if ac:
            X, Yy = YER[i]; r = it(f); dx, dy = .16*r, 1.5*r; tt_ = r*(1-r)*4
            u = min(1, max(0, (f-b+1.5)/17)); u2 = u**.8; p = ark((0, 0, y.up), (-X-dx, Yy+dy, y.uh*1.0), u2, .95*q+.15); y.U.location = p
            w = .30*soner(f, b+16, 7)*sn((f-b-16)*.8) if f > b+16 else 0; y.U.rotation_euler = (.42*u2+.16*tt_*sn(f*.9), -pi*u2+w+.18*tt_*sn(f*1.1), .3*u2)
            v = yum(f, b+2, b+11); w = .16*soner(f, b+10, 7)*sn((f-b-10)*.8) if f > b+10 else 0; y.A.location = ((X+dx)*v, Yy*v+dy, y.ah+.02*abs(w)); y.A.rotation_euler = (.10*v+.13*tt_*sn(f*.95+1), w+.13*tt_*sn(f*1.2), .5*v)
    if f >= P3:
        C.goster(); z, e = hop(f, P3, Y[2].zs+.06); yer = f >= P3+UC; ne = yum(f, 127, 137)*(1-yum(f, KUK-2, KUK+2)); son = f >= KUS+2
        sc = 1+.12*ne+.42*g; mo = 2.35*g+(.10*sn(f*2.6) if kuk else 0); mw = 1+1.45*g; cik = f in range(187, 193)
        if g > .02: mc = 0.
        elif ne > .05: mo, mw, mc = .28, .5, 0.
        elif not yer: mo, mw, mc = .7, .9, .6
        elif cik: mo, mw, mc = .85, .8, .7
        else: mo, mw, mc = 0., 1.25, 1.
        kan = .5+.5*sn(f*1.6); hz_ = .30 if yer else .46; L = Vector((-.31, -.10, hz_-.10)); L = L.lerp(Vector((-.36, .02, .30)), ne).lerp(Vector((-.40, .02, .46+.05*kan)), g)
        if cik: L = Vector((-.35, -.06, .34))
        lid = max(kirp(f, 118, 181), min(1, ne*1.3), 1. if g > .35 else 0); C.pose((.012*g*sn(f*2.7), -.10, z), egil=-.16*ne+.10*g, yan=.10*yum(f, KUS+4, KUS+10), sc=sc, ez=e+.10*ne+.02*sn(f*.25)+(.03*sn(f*2.2) if kuk else 0)-.10*soner(f, KUS+3, 3)*(f >= KUS+3)+(.07 if cik else 0), kay=.045, gx=k_(f, (113, -.6), (118, -.6), (122, .6), (126, 0)) if f < 130 else 0, gz=.15 if son else 0, pup=.66, lid=lid, mutlu=False, kas=-1.*max(g, ne*.4) if not son else .25, kasy=-.1*g+.2*(1-g), mo=mo, mw=mw, mc=mc, mz=-.55*g+(-.12 if g < .02 else 0), L=L, R=Vector((-L.x, L.y, L.z)))
        zg = .345+.055*g+(.012 if cik else 0); GAGA.location = (0, C.yuzey(0, zg)-.012, zg); GAGA.scale = (1.15+.5*g, 1.0, .62+.1*g)
    else: C.gizle()
    i = 0 if f < P2 else 1 if f < P3 else 2; q = Y[i].H/1.5
    TZ[0](f, CAT[i], (0, .55*q, Y[i].zs), 1.1*q); TZ[1](f, CAT[i]+UC if f < KUK-2 else KUK, (0, .30*q, 0), 1.*q)
if __name__ == '__main__': calistir(pose)
