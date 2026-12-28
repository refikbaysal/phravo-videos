"""YouTube kapaklari: her film icin ozel poz. Kullanim: python3 kapak.py FILM CIKTI_KLASORU YUKSEKLIK ORNEK [y|d]
   y = yatay 16:9, d = dikey 9:16 (Shorts). Ham EXR yazar; renk ve yazi kapak_yazi.py'de."""
import sys, os, importlib, math
import numpy as np
FILM, OUT, H, SMP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); YON = sys.argv[5] if len(sys.argv) > 5 else 'yd'
MOD = dict(yem='sahne', hapsu='hapsu', son_isik='sonisik', kahvalti='kahvalti', tek_corap='corap').get(FILM, FILM)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); m = importlib.import_module(MOD); sn, cs, pi = math.sin, math.cos, math.pi
from mathutils import Vector, Matrix, Quaternion
import bpy
def yakala(ad, **deg):      # filmin kendi poz fonksiyonuna girip degerleri degistir
    o = getattr(m, ad)
    def g(f, d, *a): d.update(deg); return o(f, d, *a)
    setattr(m, ad, g)
KORKU = dict(hL=(-.36, -.18, .80), hR=(.36, -.18, .80), rodv=False)

def yem(Y):
    if Y == 'ilk': yakala('apply', yaw=0., hr=.07, hy=0., hp=-.05, gx=0., gz=.02, pup=.22, mo=1.5, mw=1.35, ear=.45, lidu=0., bounce=0., star=(.80, -.6, 2.12), fishp=(0, 7.0, .9), op=.95, fl=1., flid=.45, inG=.62, light=1., amb=1.1, **KORKU); return
    m.pose(158); m.camera(*(((.45, -2.95, 1.55), (.62, 0, 1.93), 50, 2.7, 5.) if Y else ((.0, -3.1, 1.55), (0, 0, 2.30), 70, 2.85, 5.)))
def hapsu(Y):
    if Y == 'ilk':
        o = m.apply2
        def g(f, d, x):
            d.update(yaw=.25, mo=1.55, mw=1.35, pup=.20, gx=-.1, gz=0., ear=.45, light=1., fishp=(1.6 if YD[0] else .2, 9.0, 1.7), flid=1.03, op=1.); x.update(catp=(-.95, -2.9, .60) if YD[0] else (.0, -2.9, .35), rest=(4.6, 5.5, -1.5) if YD[0] else (3.0, 5.0, -1.9)); o(f, d, x)
        m.apply2 = g; return
    YD[0] = Y; m.pose(258); m.cat.rotation_euler = (-.12, .30, .25); m.camera(*(((0, -5.5, 1.5), (0, 3, 1.75), 44, 2.6, 6.) if Y else ((.1, -5.6, 1.5), (.1, 3, 2.3), 62, 2.7, 6.)))
YD = [True]
def son_isik(Y):
    if Y == 'ilk':
        r0, g0 = m.robot, m.gcatpose
        m.robot = lambda f, **k: r0(f, **{**k, **dict(led=4., eye='o', es=(1.35, 1.45), mc=-1.2, mw=.8, yaw=.12, lean=0., roll=0., hp=-.05, hr=.08, hy=0., ant=0., door=0., L=(-.36, -.18, .30), R=(.36, -.18, .30))})
        m.gcatpose = lambda loc, **k: g0((.45, 15.0, -1.2), hrot=(.10, .06, 0), gx=-.08, gz=-.18, pup=.70, lidv=.02, earf=-.15, mo=.0, mw=1.2, em=.25); return
    m.pose(556); W, _ = m.robot(556, at=(-.14, -.62), h=.095, fL=(-.14, -.30, .05), fR=(.14, -.30, .05), toe=1.15); q = m.chest(W); m.put(m.heart, *q); m.hL_.location = Vector(q[0])+q[1] @ Vector((0, 0, .17))+Vector((0, -.16, -.05)); m.setglow(m.m_heart, 11.)
    m.camera(*(((-.20, -3.9, 4.0), (.26, 0, 4.16), 38, 3.4, 5.) if Y else ((-.25, -4.5, 4.05), (-.02, 0, 4.42), 52, 4.0, 5.)))
def kahvalti(Y):
    if Y == 'ilk':
        e0, c0 = m.eggpose, m.cat_
        m.eggpose = lambda f, **k: e0(f, **{**k, **dict(mo=1.6, mc=-1.2, mw=1.35, pup=.20, gx=0., gz=.05, lid=0., brow=1.5, bh=1.1, L=(-.50, -.12, .72), R=(.50, -.12, .72), roll=.06, tilt=0., crack=0.)})
        m.cat_ = lambda loc, **k: c0(loc, **{**k, **dict(gx=0., gz=-.20, pup=.62, lidv=.03, earf=0., mw=1.5, mo=0.)}); return
    m.pose(436); m.show([o for o in m.KT if o.name.startswith('mk')], False); m.camera(*(((0, -5.2, 4.0), (0, -.6, 3.80), 29, 4.2, 4.) if Y else ((0, -5.9, 4.0), (0, -.6, 3.95), 40, 4.9, 4.)))
def tek_corap(Y):
    if Y == 'ilk': return
    m.pose(170); k = dict(pup=.22, brow=1.6, bh=1., lid=0., mc=-1.); m.por.scale = (3.5,)*3; m.pl.energy = 420; m.pl2.energy = 900
    if Y: A, B = dict(pos=(-1.30, .6, -.15), roll=.75, tilt=-.35, yaw=.30), dict(pos=(1.05, -2.6, -1.62), yaw=-.18, roll=-.10)
    else: A, B = dict(pos=(.35, .9, .95), roll=.50, tilt=-.35, yaw=-.1), dict(pos=(-.12, -2.6, -1.75), yaw=.05, roll=.05)
    m.A.pose(sc=1.35, st=1.15, mo=1.3, mw=1.2, gx=.3 if Y else 0, gz=-.2, wob=.10, wp=2., **A, **k); m.B.pose(sc=1.6, st=1., mo=1.35, mw=1.3, gx=0., gz=.05, **B, **k)
    m.camera(*(((0, -6.6, .55), (0, 0, .28), 34, 4.0, 6.) if Y else ((0, -6.9, .7), (0, 0, .35), 50, 4.3, 6.)))
def sicacik(Y):
    if Y == 'ilk': return
    f = 330; m.pose(f); S0 = (-1.25, -.1, 0); m.snowman(f, S0, yaw=.40, melt=.06, hr=(-.04, .10, 0), gx=.10, gz=.0, mc=-1.2, mo=0., mw=.9, brow=1.8, bh=1.2, L=(-.95, -.3, 1.9), R=(.95, -.25, 1.55), scarf=True)
    for k in (-1, 1): m.seye[k].location.x -= k*.022; m.seye[k].scale = tuple(1.2*v for v in m.seye[k].scale)
    m.show(m.hrt+m.tree(m.tnt)[1:], False); p = m.yeri(m.hd_.location+Vector((0, -.70, 0))); m.kuspose(p, yaw=-.05, sc=.46, frost=.75, ice=True, lid=.05, beak=.9, sq=-.03); m.camera(*(((-.45, -4.6, 1.85), (-.62, 0, 1.86), 23, 4.0, 5.) if Y else ((-.75, -5.0, 1.9), (-.86, 0, 1.68), 33, 4.4, 5.)))
def sicacik2(Y):
    if Y == 'ilk': return
    f = 562; m.pose(f); X = -26.; W_ = Matrix.Translation((X, 0, float(m.gh(X, 0))-.03)); m.ayipoz((X, 0, float(m.gh(X, 0))-.03), yaw=0., goz=1.3, mut=1.5, kas=1.1, ag=.85, roll=.0)
    m.pl2.energy *= 3.; m.pl2o.location = (X+.6, -4.2, 4.0); m.adam(f, W_ @ Vector((-.12, -.10, 3.72)), s=.62, yaw=.05, hr=(-.08, .08, .05), hap=True, mc=1.4, mo=1., brow=0, bh=1., L=(-.95, -.25, 2.1), R=(1.0, -.25, 2.25)); m.kuspose(W_ @ Vector((.62, -.40, 3.62)), yaw=-.15, sc=.72, scarf=True, flap=.8, beak=.9)
    m.camera(*(((X+.5, -7.0, 2.5), (X-.35, 0, 3.25), 34, 6.0, 7.) if Y else ((X+.4, -7.6, 2.4), (X+.0, 0, 3.45), 47, 6.6, 7.)))
def sicacik3(Y):
    if Y == 'ilk': return
    f = 14; m.pose(f); yb = 9.6-.112*(f-1); X = m.X0; q = (X+(-.15 if Y else -.10), yb-4.6, float(m.gh(X, yb-4.6))+.30); m.tavsan(q, yaw=.42 if Y else .12, basyaw=.0, kork=.25, lid=.0, sq=.05, pitch=-.05, bacak=.7)
    m.havuc(m.tav.matrix_basis @ m.tvh.matrix_basis @ Matrix.Translation((-.20, -.225, -.10)) @ Matrix.Rotation(pi/2-.08, 4, 'Z'), .95)
    m.camera(*(((X+.95, yb-6.55, .95), (X+.42, yb-2, 1.98), 50, 2.3, 9.) if Y else ((X+.25, yb-7.0, .95), (X+.10, yb-1, 2.75), 64, 2.5, 9.)))
def sicacik4(Y):
    if Y == 'ilk': return
    f = 206; m.pose(f); X = m.X0; O = Vector((X, 0, m.Z3)); m.devbas((X-.3, 14.5, 5.9), 5.6, rot=(.12, .05, 0), goz=1.12, mut=1.2, kas=.9, gz=-.6, ag=.0, yan=1., hap=False)
    m.ayii(f, O+Vector((3.0 if Y else 2.0, 1.6, -.03)), yaw=-.25, goz=1.3, mut=-1.1, kas=2.2, ag=.95)
    m.adamk(f, O+Vector((-1.9 if Y else -.75, -.6, 0)), yaw=.10, hr=(-.05, .05, 0), gz=0., gx=0., mc=-1.3, mo=1.15, brow=1.8, bh=1.2, L=(-.95, -.35, 1.95), R=(1.0, -.35, 2.05), kk=dict(beak=.9, flap=.5, tilt=-.1)); m.takim(3, O+Vector((.35 if Y else .20, -1.0, 0)), 0., bak=-.05, yaw=0., kork=1., ana=(.35, .15))
    m.camera(*(((X, -8.6, m.Z3+1.35), (X, 3, m.Z3+2.8), 38, 7.8, 8.) if Y else ((X, -9.8, m.Z3+1.4), (X, 3, m.Z3+3.0), 54, 9., 8.)))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); fn = globals()[FILM]; fn('ilk'); s = m.scn; r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = SMP; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; m.cam.clip_end = 900
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 12; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 20; r.use_persistent_data = True; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'
    for y in YON:
        fn(y == 'y'); 
        if hasattr(m, 'KARG') and m.KARG: m.karyap(*m.KARG['a'][0], **m.KARG['a'][1])
        r.resolution_x, r.resolution_y = (H*16//9, H) if y == 'y' else (H*9//16, H); r.filepath = os.path.join(OUT, f'{FILM}_{y}.exr'); bpy.ops.render.render(write_still=True); print('KAPAK', FILM, y, flush=True)
