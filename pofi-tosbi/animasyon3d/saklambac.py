"""3D Shorts "Tosbi Saklanıyor" (≈27 sn, 9:16): zaman çizelgesi, pozlar, kamera, çizim.

Blender'ın Python modülüyle çalışır (bpy 4.5, Python 3.11):
    /opt/b3d/bin/python saklambac.py kare 12.6          # tek kare önizleme (scratchpad)
    /opt/b3d/bin/python saklambac.py tum [bas son]      # tüm kareler → shorts3d/saklambac/kareler/
Sesi, altyazıyı ve videoyu kurgu_saklambac.py birleştirir.
"""
import math
import os
import random
import sys

KOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KOK)
sys.path.insert(0, os.path.join(KOK, '..', 'animasyon'))
import bpy  # noqa: E402
import sahne3d as s3  # noqa: E402
import dudak  # noqa: E402

R = math.radians
FPS = 24
KLASOR = os.path.join(KOK, '..', 'shorts3d', 'saklambac')
KURGU = os.path.join(KLASOR, 'kurgu')

# (zaman, kim, dosya) — kurgu_saklambac.py aynı listeyi kullanır
REPLIKLER = [
    (0.5, 'pofi', 's1_pofi'),
    (7.5, 'pofi', 's2_pofi'),
    (14.2, 'pofi', 's3_pofi'),
    (18.8, 'tosbi', 's4_tosbi'),
    (21.1, 'tosbi', 's5_tosbi'),
    (23.9, 'pofi', 's5_pofi'),
]
CEKIM = [('A', 0.0), ('B', 7.4), ('C', 14.0), ('D', 17.2), ('E', 20.8)]
SON = 27.0
SAYI = [0.04, 1.52, 3.14, 4.56, 6.1]        # s1 içinde sayıların başlangıcı
GELIYORUM = 7.5 + 4.18
DONMA = 12.55                                # kamera Tosbi'ye "fırlar"
SAKLAN = 18.1                                # Tosbi kabuğa çekilir

_egri = {}


def agiz_egrisi(kim, t):
    for (bas, k, ad) in REPLIKLER:
        if k != kim:
            continue
        if ad not in _egri:
            _egri[ad] = dudak.egri(os.path.join(KURGU, ad + '.wav'), FPS)
        acik, gen = _egri[ad]
        i = int((t - bas) * FPS)
        if 0 <= i < len(acik):
            return float(acik[i]), float(gen[i]), ad
    return 0.0, 0.0, None


def cekim(t):
    ad, bas = CEKIM[0]
    for a, b in CEKIM:
        if t >= b:
            ad, bas = a, b
    return ad, t - bas


def yumusak(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ara(t, t0, t1, a, b):
    return a + (b - a) * yumusak((t - t0) / (t1 - t0))


def kirp(t, tohum, aralik=3.2):
    """Kendiliğinden göz kırpma: 0 açık .. 1 kapalı."""
    rnd = random.Random(tohum)
    z = rnd.uniform(0.5, 2.0)
    while z < SON + 5:
        if z <= t <= z + 0.16:
            return math.sin((t - z) / 0.16 * math.pi)
        z += rnd.uniform(aralik * 0.6, aralik * 1.4)
    return 0.0


def bos_poz():
    return dict(x=0, y=0, don=0, z=0, egil=0, yan=0, bas=[0, 0, 0], kol=[[0, 0, 0], [0, 0, 0]],
                kol_uzun=[1, 1], bacak=[0, 0], kuyruk=0, acik=0, gen=0, kirp=0, bakis=[0, 0],
                gulme=0, goz_buyu=1.0, nefes=0, bacak_z=[0, 0], omuz=0)


# ---------------------------------------------------------------- Pofi

def pofi_poz(t):
    p = bos_poz()
    c, tc = cekim(t)
    p['nefes'] = math.sin(t * 2.4) * 0.012
    p['kuyruk'] = 10 * math.sin(t * 2.0)
    p['kirp'] = kirp(t, 11)
    acik, gen, ad = agiz_egrisi('pofi', t)
    p['acik'], p['gen'] = acik, gen
    p['x'], p['y'] = -0.45, 0.05
    kapat = dict(bas=[16, 0, 0], kol=[[-122, 0, -18], [-122, 0, 18]], kol_uzun=[1.38, 1.38])

    if c == 'A':
        p['don'] = -72
        p.update(kapat)
        p['kirp'] = 1.0
        for z in SAYI:                       # her sayıda başını hafifçe sallar
            dt = t - 0.5 - z
            if 0 <= dt < 0.45:
                p['bas'][0] += 6 * math.sin(dt / 0.45 * math.pi)
                p['nefes'] += 0.015 * math.sin(dt / 0.45 * math.pi)
        p['kuyruk'] = 18 * math.sin(t * 3.0)
    elif c == 'B':
        g = GELIYORUM
        f = yumusak((t - (g - 0.25)) / 0.45)  # dönüş
        p['don'] = -72 + f * 112
        p['z'] = 0.07 * math.sin(min(1, max(0, (t - (g - 0.25)) / 0.45)) * math.pi)
        for i, sgn in ((0, -1), (1, 1)):
            kx = -122 + f * 102
            ky = f * (-sgn * 125)
            kz = sgn * 18 * (1 - f)
            p['kol'][i] = [kx, ky, kz]
            p['kol_uzun'][i] = 1.38 - 0.38 * f
        p['bas'] = [16 * (1 - f) - 8 * f, 0, 0]
        p['kirp'] = 1.0 if f < 0.5 else p['kirp']
        if t < g - 0.25:
            for z in (0.14, 1.22, 1.74, 2.32, 2.82, 3.42):
                dt = t - 7.5 - z
                if 0 <= dt < 0.35:
                    p['bas'][0] += 6 * math.sin(dt / 0.35 * math.pi)
        if t > DONMA - 0.15:                  # Tosbi'yi görür: donar
            k = yumusak((t - (DONMA - 0.15)) / 0.15)
            p['goz_buyu'] = 1 + 0.18 * k
            p['acik'] = max(p['acik'], 0.55 * k)
            p['kirp'] = 0
            p['bakis'] = [0.9 * k, 0]
            p['bas'][2] = 25 * k
            p['kuyruk'] = 0
    elif c == 'C':
        p['don'] = 28
        p['bas'] = [-4, -6, 14]
        p['kol'][1] = [-78, 0, 30]            # Tosbi'yi gösterir
        p['kol'][0] = [-30, 0, 30]
        p['bakis'] = [0.5, 0]
        if tc < 0.6:
            p['goz_buyu'] = 1.18
        gul = yumusak((tc - 1.9) / 0.3)
        p['gulme'] = gul
        p['bas'][0] += -8 * gul + 4 * gul * math.sin(t * 22)
        p['nefes'] += 0.02 * gul * abs(math.sin(t * 11))
        p['kol'][0] = [-30 - 40 * gul, 0, 30]
        p['kuyruk'] = 25 * math.sin(t * 6)
    elif c == 'D':
        p['don'] = 40
        p['bakis'] = [0.6, -0.2]
        if t > SAKLAN:
            p['goz_buyu'] = 1.15
            p['bas'][0] = -6
            p['kol'][0] = [-20, 0, 0]
            p['kol'][1] = [-20, 0, 0]
    elif c == 'E':
        p['x'], p['y'] = -0.3, -0.02
        dn = ara(t, 23.35, 23.75, 52, 8)
        p['don'] = dn
        p['egil'] = ara(t, 23.35, 23.75, 7, 0)
        p['bas'] = [ara(t, 23.35, 23.75, 5, 0), 0, ara(t, 23.35, 23.75, 18, 0)]
        p['kol'][1] = [ara(t, 23.35, 23.75, -62, -25), ara(t, 23.35, 23.75, -28, -60), 0]
        p['kol'][0] = [ara(t, 23.35, 23.75, -20, -25), ara(t, 23.35, 23.75, 0, 60), 0]
        if t < 23.4:
            p['bakis'] = [0.7, -0.35]
            gul = yumusak((t - 21.4) / 0.3) * (1 - yumusak((t - 23.2) / 0.2))
            p['gulme'] = 0.6 * gul
        omuz = math.sin(min(1, max(0, (t - 24.6) / 0.6)) * math.pi)
        p['omuz'] = omuz
        p['bas'][1] = 10 * omuz
    return p


# ---------------------------------------------------------------- Tosbi

def tosbi_poz(t):
    p = bos_poz()
    c, tc = cekim(t)
    p['nefes'] = math.sin(t * 2.1 + 1) * 0.01
    p['kirp'] = kirp(t, 23)
    acik, gen, ad = agiz_egrisi('tosbi', t)
    p['acik'], p['gen'] = acik, gen
    p['saklan'] = 0.0

    def sinsi(t, x0):
        """Ağır çekim parmak ucu yürüyüş: 2,4 sn'de bir adım, 4 cm."""
        adim = 2.4
        n = t / adim
        i, f = int(n), n - int(n)
        kalk = math.sin(f * math.pi) if f < 1 else 0
        bacak = [0, 0]
        bacak[i % 2] = -34 * kalk
        x = x0 + 0.04 * (i + yumusak(f))
        return x, bacak, kalk

    p['y'] = 0.05
    sinsi_kol = [[-72, 0, 0], [-72, 0, 0]]
    if c == 'A' or (c == 'B' and t < DONMA):
        x, bacak, kalk = sinsi(t, 0.02)
        p['x'], p['don'] = x, 68
        p['bacak'] = bacak
        p['bacak_z'] = [0.03 * kalk if bacak[0] else 0, 0.03 * kalk if bacak[1] else 0]
        p['egil'] = 10
        p['kol'] = [[-72 + 8 * math.sin(t * 1.3), 25, 0], [-72 + 8 * math.sin(t * 1.3 + 2), -25, 0]]
        p['kirp'] = 0.38 + 0.6 * p['kirp']
        p['bas'] = [4, 0, -28 if (t % 6.0) < 1.6 else 0]   # arada omzunun üstünden bakar
        p['z'] = 0.02 * kalk
        p['donmus'] = (p['x'], p['bacak'][:], p['bacak_z'][:], p['z'])
    elif c == 'B':
        x, bacak, kalk = sinsi(DONMA, 0.02)
        p['x'], p['don'] = x, ara(t, DONMA, DONMA + 0.2, 68, 30)
        p['bacak'] = [-34, 0] if not bacak[1] else bacak
        p['bacak_z'] = [0.03, 0]
        p['egil'] = 10
        p['kol'] = sinsi_kol
        p['bas'] = [4, 0, ara(t, DONMA, DONMA + 0.2, 0, -40)]
        p['goz_buyu'] = 1.2
        p['kirp'] = 0
        dt = t - DONMA
        p['bakis'] = [[0, -1, 1, -1, 1, 0][min(5, int(dt / 0.25))] * 0.8, 0]
    elif c == 'C':
        p['x'], p['don'] = 0.11, 20
        p['kol'] = sinsi_kol
        p['bacak'] = [-34, 0]
        p['bacak_z'] = [0.03, 0]
        p['goz_buyu'] = 1.15
        p['bas'] = [0, 0, -25]
        p['bakis'] = [-0.8, 0]
    else:
        p['x'], p['don'] = 0.11, -8
        if c == 'D':
            n = yumusak((t - 17.35) / 0.25) * (1 - yumusak((t - 17.75) / 0.2))
            p['bas'] = [12 * n - 10 * yumusak((t - 17.8) / 0.2), 0, 0]
            p['kirp'] = max(p['kirp'], 0.5 * yumusak((t - 17.8) / 0.15))
            p['kol'] = [[-10, 0, 0], [-10, 0, 0]]
        p['saklan'] = yumusak((t - SAKLAN) / 0.22) if c == 'D' else 1.0
    return p


# ---------------------------------------------------------------- uygulama

def uygula(K, p, tosbi=False):
    k = K['kok']
    olcek_kok = 1.0
    if tosbi:
        sk = p.get('saklan', 0)
        olcek_kok = 0.95
    k.location = (p['x'], p['y'], 0)
    k.rotation_euler = (0, 0, R(p['don']))
    k.scale = (olcek_kok,) * 3
    g = K['govde']
    g0 = 0.25 if tosbi else 0.28
    g.location = (0, 0, g0 + p['z'] + p['nefes'] * 0.3)
    g.rotation_euler = (R(p['egil']), R(p['yan']), 0)
    g.scale = (1 - p['nefes'] * 0.5, 1 - p['nefes'] * 0.5, 1 + p['nefes'])
    K['bas'].rotation_euler = tuple(R(a) for a in p['bas'])
    for i, s in ((0, -1), (1, 1)):
        kol = K['kol'][i]
        kol.rotation_euler = tuple(R(a) for a in p['kol'][i])
        kol.scale = (1, 1, p['kol_uzun'][i])
        kol.location.z = (0.32 if tosbi else 0.27) + 0.04 * p['omuz']
        b = K['bacak'][i]
        b.rotation_euler = (R(p['bacak'][i]), 0, 0)
        b.location.z = 0.2 + (0 if tosbi else 0.01) + p['bacak_z'][i] + (p['z'] if p['z'] < 0 else 0) * 0.5
    if 'kuyruk' in K:
        K['kuyruk'].rotation_euler = (R(-5), 0, R(p['kuyruk']))
    # göz: kırpma, gülme (^ ^), büyüme, bakış
    for i, pv in enumerate(K['goz']):
        kz = max(0.08, 1 - p['kirp'])
        kz = min(kz, 1 - 0.65 * p['gulme'])
        sz = p['goz_buyu']
        pv.scale = (sz, sz, sz * kz)
        K['bebek'][i].location = (p['bakis'][0] * 0.014, 0, p['bakis'][1] * 0.012)
    # ağız
    ac = p['acik']
    gen = p['gen']
    gulme = p['gulme']
    ic = K['agiz_ic']
    if ac > 0.04 or gulme > 0.05:
        a = max(ac, 0.6 * gulme)
        w = K['agiz_gen']
        ic.scale = (w * (0.7 + 0.25 * gen + 0.2 * gulme), 0.012, 0.004 + 0.03 * a)
        ic.location = (0, 0.002, -0.006 - 0.018 * a)
    else:
        ic.scale = (0.001, 0.001, 0.001)
    if tosbi:
        sk = p.get('saklan', 0)
        T = K
        kb = T['kabuk']
        kb.location = (p['x'], p['y'], 0)
        kb.rotation_euler = (0, 0, R(p['don']))
        if sk < 0.5:
            e = sk / 0.5
            k.scale = (0.95 * (1 + 0.35 * e), 0.95 * (1 + 0.35 * e), 0.95 * (1 - 0.55 * e))
            kb.scale = (0.001,) * 3
        else:
            e = (sk - 0.5) / 0.5
            k.scale = (0.001,) * 3
            pop = 1 + 0.22 * math.sin(e * math.pi) if e < 1 else 1
            kb.scale = (pop, pop, 2 - pop)
        return


def kabuk_hareket(T, t):
    """Saklanmış Tosbi: kabuktan konuşma ve kıkırdama → kabuk sallanır; gözler bakınır."""
    acik, gen, ad = agiz_egrisi('tosbi', t)
    sg = T['kabuk_govde']
    salla = acik * (1.0 if ad == 's5_tosbi' else 0.5)
    sg.rotation_euler = (0, R(7 * salla * math.sin(t * 30)), R(3 * salla * math.sin(t * 17)))
    sg.location = (0, 0, 0.02 * salla * abs(math.sin(t * 30)))
    c, tc = cekim(t)
    if c == 'D':
        bx = [0, -1, 1, 0][min(3, max(0, int((t - SAKLAN - 0.3) / 0.35)))]
    else:
        bx = -0.8 if t < 23.4 else 0.0
    kp = kirp(t, 31)
    if ad == 's5_tosbi':
        kp = max(kp, 0.6)
    for i, pv in enumerate(T['kabuk_goz']):
        pv.scale = (1, 1, max(0.08, 1 - kp))
        T['kabuk_bebek'][i].location = (bx * 0.007, 0, 0)


KAMERA = {
    'A': ((-0.2, -3.5, 1.05), (-0.2, 0.2, 0.72)),
    'C': ((-0.05, -1.25, 0.95), (-0.32, 0.05, 0.86)),
    'D': ((0.42, -1.75, 0.8), (0.1, 0.05, 0.55)),
    'E': ((0.0, -2.05, 0.72), (-0.06, 0.05, 0.52)),
}


def kamera_ayarla(cam, hedef, t):
    c, tc = cekim(t)
    if c == 'B':
        (k0, h0) = KAMERA['A']
        yak = ((0.1, -2.0, 0.85), (0.13, 0.05, 0.62))
        ic = ((-0.15, -3.1, 1.0), (-0.18, 0.15, 0.7))
        f = yumusak((t - 7.4) / (DONMA - 7.4))
        k = [k0[i] + (ic[0][i] - k0[i]) * f for i in range(3)]
        h = [h0[i] + (ic[1][i] - h0[i]) * f for i in range(3)]
        if t > DONMA:                       # hızlı yakınlaşma
            g = yumusak((t - DONMA) / 0.22)
            k = [k[i] + (yak[0][i] - k[i]) * g for i in range(3)]
            h = [h[i] + (yak[1][i] - h[i]) * g for i in range(3)]
        cam.location, hedef.location = k, h
    else:
        k, h = KAMERA[c]
        # yavaş, hafif kamera kayması (canlılık)
        cam.location = (k[0] + 0.03 * math.sin(t * 0.5), k[1] + 0.04 * tc / 6, k[2])
        hedef.location = h


def kur(olcek=67):
    P, T, (cam, hedef) = s3.kur('BLENDER_EEVEE_NEXT', olcek)
    sc = bpy.context.scene
    sc.eevee.taa_render_samples = 8
    sc.eevee.use_raytracing = False
    cam.data.lens = 28
    P['agiz_gen'], T['agiz_gen'] = 0.036, 0.045
    return P, T, cam, hedef


def ciz(P, T, cam, hedef, t, yol):
    uygula(P, pofi_poz(t))
    uygula(T, tosbi_poz(t), tosbi=True)
    kabuk_hareket(T, t)
    kamera_ayarla(cam, hedef, t)
    sc = bpy.context.scene
    sc.render.filepath = yol
    bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if arg[0] == 'kare':
        P, T, cam, hedef = kur(int(arg[2]) if len(arg) > 2 else 50)
        for z in arg[1].split(','):
            ciz(P, T, cam, hedef, float(z),
                f'/tmp/claude-0/s/748871960340/scratchpad/b3d/onizleme_{z}.png')
    else:
        P, T, cam, hedef = kur(67)
        n = int(SON * FPS)
        bas = int(arg[1]) if len(arg) > 1 else 0
        son = int(arg[2]) if len(arg) > 2 else n
        os.makedirs(os.path.join(KLASOR, 'kareler'), exist_ok=True)
        for f in range(bas, son):
            yol = os.path.join(KLASOR, 'kareler', f'{f:04d}.png')
            if os.path.exists(yol):
                continue
            ciz(P, T, cam, hedef, f / FPS, yol)
            print('kare', f, flush=True)
