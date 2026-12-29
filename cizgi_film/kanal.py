"""Kanal gorselleri: butun serilerin karakterleri tek sahnede.  python3 kanal.py afis|profil CIKTI.exr GENISLIK ORNEK"""
import sys, os, math; D_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D_, D_+'/gece']; os.environ.setdefault('IPLIK', '4')
NE, OUT, W, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
from atolye import *
import koyun_kit as Q
once = set(col.objects)
if NE == 'afis': import inek1 as N_, kaktus1 as A_
def hepsini_gizle():
    for o in col.objects:
        if o.type not in ('EMPTY', 'CAMERA', 'LIGHT'): o.hide_render = True
        if o.type == 'LIGHT' and o not in (_K, _F, _R, _SUN): o.hide_render = True
import atolye as AT; _K, _F, _R, _SUN = AT._K, AT._F, AT._R, AT._SUN
hepsini_gizle(); T = Q.PITIR
if NE == 'profil':
    fon = sphere('fon', 60, glow('fonm', '#ff9e0c', 1.0), None, seg=48); fon.visible_diffuse = fon.visible_shadow = fon.visible_glossy = False
    T.pose((0, 0, 0), yaw=.0, byaw=.12, byan=-.07, kul=.35, can=.2, lid=0, pup=.50, gx=.0, gz=.05, mo=.75, mc=1., mw=1.15, kas=.1, kasy=.1)
    isik((0, 0, 1.0), key=300, kr='#fff0dc', fill=150, fr='#c9b8ff', rim=420, rr='#ffe2a8', amb=.75, ar='#d8c8ff', kp=(-3.2, -5.5, 4.5), olcek=1.1); r_ = 1.
    camera((.12, -6.4, 1.12), (.0, 0, .985), 11.6, fst=16)
else:
    h = lambda x, y: .35*sst(2.5, 9, np.asarray(y))+.05*np.sin(np.asarray(x)*1.1+.6)*sst(1., 3, np.asarray(y))
    zemin('zem', h, dokulu('zemm', '#2f9a52', '#5cc46a', .95, 1.3, .3, .05, 0), (-20, 20), (-15, 22), (200, 160)); cimen('cimk', 84000, (-6.4, 6.4), (-13.5, 8.), h, '#2f9a55', '#a8ea6a', .15, .0085)
    gok('gokk', [(0, '#ff8f9e'), (.010, '#f07fc0'), (.030, '#a45be6'), (.075, '#5237cc'), (.16, '#2b2390'), (1, '#1c1a66')], '#ffb0e0', .30, .85); show([N_.YL], True); [show([b], True) for b in Q.BLT]; Q.bulutlar(0); Q.BLT[0].location = (-9, 17, 7.2); Q.BLT[1].location = (8.6, 19, 6.0); Q.BLT[2].location = (1.8, 17, 8.0)
    AY = Q.AY; AY.pose((-.10, 9.5, 1.98), sc=.43, lid=1., mutlu=True, mc=1., mw=1., kasy=.4, L=None, R=None, bulut=False, torba=False, uc=.1)
    T.pose((-1.74, -.55, 0), yaw=.16, byaw=.05, byan=-.06, kul=.35, can=.2, pup=.5, gx=.2, gz=.05, mo=.75, mc=1., mw=1.15, kas=.1, kasy=.1, sc=1.0)
    Dk, P = A_.Diken(), A_.Pofuduk(); show([Dk.kum], False)
    Dk.pose((-2.72, -.10, 0), yaw=.12, sc=.95, L=(-.62, -.25, .50), R=(.60, -.18, .42), cic=1., pup=.62, mo=.85, mc=1, mw=1.05, kas=.3, kasy=.8, gx=.2)
    P.pose((-3.50, .15, .42), yaw=.16, sc=.74, L=(-.80, -.25, .95), R=(.80, -.30, .30), pup=.62, mo=.8, mc=1, mw=1.05, kasy=.7, gx=.2)
    U, D, I, KU = N_.U, N_.D, N_.I, N_.KU; show(tree(U.root)[1:]+tree(D.root)[1:]+tree(I.root)[1:]+tree(KU.root)[1:], True)
    D.pose((1.64, -.55, .22), egy=-.05, f=9, kubbe=0., kol=.2, mercek=0); N_.uzayli(None, .2, L=(-.27, -.27, .25), R=(.33, -.16, .46), mo=.8, mc=1., mw=1.1, kas=.1, kasy=.9, gx=-.15, gz=.05, pup=.62)
    I.pose((3.18, .55, 0), yaw=-.22, hyaw=.02, lid=.38, gx=-.2, gz=0., sap=.72, beyaz=True)
    KU.root.scale = (1.3,)*3; N_.kus(I.M @ Vector((0, -.05, .93)), sc=1.3, yaw=-.1, mc=1, gx=-.3)
    N_.isik1((0, 0, .8)); isik((0, 0, .8), gunes=1.7, gr='#ffd0a0', gyon=(-.55, -.85, .75), key=260, kr='#ffe0c4', fill=170, fr='#b8b0ff', rim=420, rr='#ff9ec8', amb=.75, ar='#b9b0f6', olcek=1.6)
    camera((0, -22., 1.35), (0, 0, .92), 2*math.degrees(math.atan(2.27/22)), fst=11)
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
r = scn.render; r.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = ORN; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = False
r.threads_mode = 'FIXED'; r.threads = int(os.environ['IPLIK']); r.resolution_x = W; r.resolution_y = W if NE == 'profil' else W*9//16; r.resolution_percentage = 100; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGB'; r.filepath = OUT
bpy.ops.render.render(write_still=True)
