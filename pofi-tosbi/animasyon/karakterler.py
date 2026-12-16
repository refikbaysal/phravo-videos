"""Pofi ve Tosbi: kodla çizilen 2B kukla karakterler.

Her karakter ayaklarının ortası (0, 0) olacak şekilde çizilir; y yukarı
doğru eksidir. Poz bir sözlükle verilir; eksik anahtarlar varsayılan alır.

Poz anahtarları:
  bob        gövdenin dikey sıçraması (px, eksi = yukarı)
  nefes      0..1 nefes döngüsü genliği (göğüs şişmesi)
  egim       gövde eğimi (radyan)
  bas_egim   baş eğimi (radyan)
  yuz        -1..1 yüzün sola/sağa dönüklüğü (3/4 hilesi)
  bak        (x, y) -1..1 göz bebeği yönü
  kirp       0..1 göz kapağı kapanması
  kas        -1..1 kaş (eksi = çatık/endişeli, artı = kalkık)
  agiz       0..1 ağız açıklığı
  agiz_gen   0..1 ağız genişliği (0 = yuvarlak "o", 1 = geniş "e")
  gulum      0..1 gülümseme
  kol_sol, kol_sag  (omuz açısı, dirsek açısı) radyan; 0 = aşağı sarkık,
                    artı = dışarı/yukarı açılır
"""
import math
from cizim import (boya, cizgi, dolgu, elips, kapsul, yol, kirp, hex2rgb,
                   koyu, lerp, KONTUR)

VARSAYILAN = dict(bob=0.0, nefes=0.0, egim=0.0, bas_egim=0.0, yuz=0.0,
                  bak=(0.0, 0.0), kirp=0.0, kas=0.0, agiz=0.0, agiz_gen=0.5,
                  gulum=0.6, kol_sol=(0.25, 0.3), kol_sag=(0.25, 0.3),
                  el_gozluk=0.0)


def _poz(p):
    q = dict(VARSAYILAN)
    q.update(p or {})
    return q


# ---------------------------------------------------------------- ortak yüz

def goz(ctx, cx, cy, r, p, iris, tavan_renk, yon=1):
    """Kocaman yuvarlak çizgi film gözü."""
    bx, by = p['bak']
    kap = max(0.0, min(1.0, p['kirp']))
    if kap > 0.92:
        # kapalı göz: aşağı bakan yay
        cizgi(ctx, [(cx - r * 0.85, cy + r * 0.05), (cx, cy + r * 0.32),
                    (cx + r * 0.85, cy + r * 0.05)], kalin=6)
        return
    sek = lambda c: elips(c, cx, cy, r, r * 1.04)
    ctx.save()
    # beyaz
    boya(ctx, sek, '#FFFFFF', golge=False, kalin=6)
    kirp(ctx, sek)
    # iris + göz bebeği
    ix, iy = cx + bx * r * 0.28, cy + by * r * 0.22 + r * 0.05
    elips(ctx, ix, iy, r * 0.80, r * 0.84)
    ctx.set_source_rgb(*hex2rgb(iris))
    ctx.fill()
    elips(ctx, ix, iy + r * 0.18, r * 0.62, r * 0.48)
    ctx.set_source_rgb(*koyu(hex2rgb(iris), 1.25 if False else 0.75))
    ctx.fill()
    elips(ctx, ix, iy, r * 0.56, r * 0.60)
    ctx.set_source_rgb(0.08, 0.05, 0.04)
    ctx.fill()
    # parıltılar
    elips(ctx, ix - r * 0.26, iy - r * 0.30, r * 0.22, r * 0.22)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    elips(ctx, ix + r * 0.24, iy + r * 0.24, r * 0.10, r * 0.10)
    ctx.fill()
    # göz kapağı
    if kap > 0.02:
        ust = cy - r * 1.1
        alt = lerp(ust, cy + r * 1.1, kap)
        ctx.new_path()
        ctx.move_to(cx - r * 1.2, ust)
        ctx.line_to(cx + r * 1.2, ust)
        ctx.line_to(cx + r * 1.2, alt - r * 0.15)
        ctx.curve_to(cx + r * 0.5, alt + r * 0.1, cx - r * 0.5, alt + r * 0.1,
                     cx - r * 1.2, alt - r * 0.15)
        ctx.close_path()
        ctx.set_source_rgb(*hex2rgb(tavan_renk))
        ctx.fill_preserve()
        ctx.new_path()
        ctx.move_to(cx + r * 1.2, alt - r * 0.15)
        ctx.curve_to(cx + r * 0.5, alt + r * 0.1, cx - r * 0.5, alt + r * 0.1,
                     cx - r * 1.2, alt - r * 0.15)
        ctx.set_source_rgb(*KONTUR)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.restore()
    # dış kontur tekrar (kırpmadan sonra)
    ctx.new_path()
    sek(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(6)
    ctx.stroke()


def agiz(ctx, cx, cy, en, p, ic='#7A1F1F', dil='#E9707A'):
    """Ağız: kapalıyken gülümseme çizgisi, açıkken koyu iç + dil."""
    a = max(0.0, min(1.0, p['agiz']))
    g = p['gulum']
    gen = lerp(0.55, 1.0, p['agiz_gen'])
    if a < 0.06:
        w = en * lerp(0.55, 0.8, g)
        d = en * 0.28 * g
        cizgi(ctx, [(cx - w / 2, cy - d * 0.3), (cx, cy + d),
                    (cx + w / 2, cy - d * 0.3)], kalin=6)
        return
    w = en * gen * lerp(0.55, 0.95, min(1, a * 1.3))
    h = en * lerp(0.18, 0.95, a) * lerp(1.25, 0.8, p['agiz_gen'])
    ust = cy - h * 0.18

    def sek(c):
        c.new_sub_path()
        c.move_to(cx - w / 2, ust)
        c.curve_to(cx - w / 4, ust + h * 0.12 * g, cx + w / 4,
                   ust + h * 0.12 * g, cx + w / 2, ust)
        c.curve_to(cx + w / 2, ust + h * 0.9, cx + w * 0.2, ust + h,
                   cx, ust + h)
        c.curve_to(cx - w * 0.2, ust + h, cx - w / 2, ust + h * 0.9,
                   cx - w / 2, ust)
        c.close_path()

    ctx.save()
    boya(ctx, sek, ic, golge=False, kalin=5.5)
    kirp(ctx, sek)
    elips(ctx, cx, ust + h * 0.95, w * 0.34, h * 0.34)
    ctx.set_source_rgb(*hex2rgb(dil))
    ctx.fill()
    ctx.restore()
    ctx.new_path()
    sek(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(5.5)
    ctx.stroke()


def kol(ctx, omuz, aci, uz1, uz2, r1, r2, yon, renk, el_renk, el_r,
        hedef=None, bukum=1):
    """İki parçalı kol. yon: -1 sol kol, +1 sağ kol (ekranda).

    hedef verilirse (x, y) el oraya uzanır (iki kemikli ters kinematik);
    bukum dirseğin hangi yana kırılacağını seçer.
    """
    ox, oy = omuz
    if hedef is not None:
        tx, ty = hedef
        d = max(1e-3, min(math.hypot(tx - ox, ty - oy), uz1 + uz2 - 1))
        phi = math.atan2(ty - oy, tx - ox)
        a = math.acos(max(-1, min(1, (uz1 ** 2 + d ** 2 - uz2 ** 2) /
                                  (2 * uz1 * d))))
        e = phi + a * bukum
        ex, ey = ox + math.cos(e) * uz1, oy + math.sin(e) * uz1
        f = math.atan2(ty - ey, tx - ex)
        hx, hy = ex + math.cos(f) * uz2, ey + math.sin(f) * uz2
    else:
        a1, a2 = aci
        t1 = a1 * yon
        ex, ey = ox + math.sin(t1) * uz1, oy + math.cos(t1) * uz1
        t2 = (a1 + a2) * yon
        hx, hy = ex + math.sin(t2) * uz2, ey + math.cos(t2) * uz2
    boya(ctx, lambda c: kapsul(c, ox, oy, ex, ey, r1, r2 * 1.05), renk,
         boyut=r1 * 6)
    boya(ctx, lambda c: kapsul(c, ex, ey, hx, hy, r2 * 1.05, r2), renk,
         boyut=r1 * 6)
    boya(ctx, lambda c: elips(c, hx, hy + 4, el_r, el_r * 0.92), el_renk,
         boyut=el_r * 3)
    return hx, hy


# ---------------------------------------------------------------- Pofi

P_TURUNCU = '#EC7A2C'
P_KREM = '#F7E6C4'
P_KAHVE = '#7A3317'
P_IZ = '#C9561D'
P_TULUM = '#F5B82E'
P_YAPRAK = '#4F9E3B'


def pofi(ctx, x, y, olcek, poz=None):
    p = _poz(poz)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(olcek, olcek)

    nefes = p['nefes']
    ctx.translate(0, p['bob'])
    ctx.rotate(p['egim'])

    # kuyruk (arkada, sol tarafta)
    def kuyruk(c):
        yol(c, [(-60, -95), (-150, -120), (-205, -70), (-200, -10),
                (-150, 10), (-95, -30)])
    boya(ctx, kuyruk, P_TURUNCU, boyut=200)
    ctx.save()
    kirp(ctx, kuyruk)
    for kx in (-115, -165):
        ctx.new_path()
        ctx.move_to(kx - 20, -140)
        ctx.line_to(kx + 10, -140)
        ctx.line_to(kx - 5, 20)
        ctx.line_to(kx - 35, 20)
        ctx.close_path()
        ctx.set_source_rgb(*hex2rgb(P_KAHVE))
        ctx.fill()
    ctx.restore()
    ctx.new_path()
    kuyruk(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(7)
    ctx.stroke()

    # bacaklar
    for sx in (-48, 48):
        boya(ctx, lambda c, sx=sx: kapsul(c, sx, -95, sx, -28, 34, 34),
             P_KAHVE, boyut=120)
        boya(ctx, lambda c, sx=sx: elips(c, sx + 4 * (1 if sx > 0 else -1),
                                         -16, 44, 24), P_KAHVE, boyut=90)

    # gövde (tüy) + tulum
    gs = 1 + 0.035 * nefes

    def govde(c):
        yol(c, [(0, -300 * gs), (82, -285 * gs), (110, -200), (112, -110),
                (80, -70), (0, -62), (-80, -70), (-112, -110), (-110, -200),
                (-82, -285 * gs)])
    boya(ctx, govde, P_KAHVE, boyut=260)

    def tulum(c):
        yol(c, [(-92, -215), (92, -215), (106, -130), (100, -78),
                (0, -70), (-100, -78), (-106, -130)])
    boya(ctx, tulum, P_TULUM, boyut=240)
    # askılar
    for sx in (-1, 1):
        boya(ctx, lambda c, sx=sx: yol(c, [(sx * 62, -212), (sx * 86, -290 * gs),
                                           (sx * 66, -294 * gs), (sx * 44, -212)]),
             P_TULUM, golge=False, kalin=6)
        boya(ctx, lambda c, sx=sx: elips(c, sx * 54, -205, 11, 11), '#8A5A33',
             golge=False, kalin=4)
    # cep + yaprak
    boya(ctx, lambda c: yol(c, [(-44, -182), (44, -182), (40, -128),
                                (-40, -128)]), P_TULUM, golge=False, kalin=4.5)
    def yaprak(c):
        c.new_sub_path()
        c.move_to(-8, -192)
        c.curve_to(0, -222, 34, -222, 44, -204)
        c.curve_to(30, -190, 6, -186, -8, -192)
        c.close_path()
    boya(ctx, yaprak, P_YAPRAK, golge=False, kalin=4)
    cizgi(ctx, [(-4, -193), (40, -205)], kalin=2.5, renk='#2F6B22')

    # kollar
    omuz_y = -262 * gs
    kol(ctx, (-90, omuz_y), p['kol_sol'], 80, 72, 30, 25, -1, P_KAHVE,
        P_KAHVE, 27)
    kol(ctx, (90, omuz_y), p['kol_sag'], 80, 72, 30, 25, 1, P_KAHVE,
        P_KAHVE, 27)

    # baş
    ctx.save()
    ctx.translate(0, -300 * gs)
    ctx.rotate(p['bas_egim'])
    ctx.translate(0, -150)
    _pofi_bas(ctx, p)
    ctx.restore()

    ctx.restore()


def _pofi_bas(ctx, p):
    yz = p['yuz'] * 26  # yüz organlarının kayması

    # kulaklar
    for sx in (-1, 1):
        def kulak(c, sx=sx):
            yol(c, [(sx * 88, -105), (sx * 125, -196), (sx * 172, -200),
                    (sx * 190, -140), (sx * 175, -70)])
        boya(ctx, kulak, P_KREM, boyut=160)
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 115, -110), (sx * 140, -172),
                                            (sx * 168, -165), (sx * 170, -115), (sx * 152, -85)]),
              '#8E3A18')
    # yan tüy püskülleri + kafa (tek siluet: önce kontur, sonra dolgu)
    def kafa(c):
        yol(c, [(0, -150), (110, -138), (178, -70), (205, -10), (222, 30),
                (192, 40), (170, 95), (90, 140), (0, 150), (-90, 140),
                (-170, 95), (-192, 40), (-222, 30), (-205, -10), (-178, -70),
                (-110, -138)])
    boya(ctx, kafa, P_TURUNCU, boyut=380, gx=-0.05, gy=-0.05, gk=0.84)

    ctx.save()
    kirp(ctx, kafa)
    # yanak krem lekeleri
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 120 + yz * 0.6, -10),
                                            (sx * 230, -20), (sx * 230, 60),
                                            (sx * 160, 120), (sx * 105 + yz * 0.6, 70)]),
              P_KREM)
    # göz altı koyu izleri
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 48 + yz, 0), (sx * 92 + yz, 10),
                                            (sx * 84 + yz, 95), (sx * 52 + yz, 110),
                                            (sx * 38 + yz, 60)]), P_IZ)
    # ağız çevresi (muzzle)
    dolgu(ctx, lambda c: elips(c, yz * 1.1, 72, 72, 58), P_KREM)
    # kaş lekeleri
    kas = p['kas']
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: elips(c, sx * 62 + yz * 0.9,
                                          -62 - kas * 12, 32, 17,
                                          aci=sx * (0.25 - kas * 0.25)),
              P_KREM)
    ctx.restore()
    ctx.new_path()
    kafa(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(7)
    ctx.stroke()

    # gözler
    for sx in (-1, 1):
        goz(ctx, sx * 72 + yz, -6, 52, p, '#7B4321', P_TURUNCU)
    # burun
    def burun(c):
        yol(c, [(-20 + yz * 1.2, 32), (20 + yz * 1.2, 32), (12 + yz * 1.2, 50),
                (0 + yz * 1.2, 55), (-12 + yz * 1.2, 50)])
    boya(ctx, burun, '#2A1A14', golge=False, kalin=4)
    dolgu(ctx, lambda c: elips(c, -6 + yz * 1.2, 37, 6, 3.5), '#8A7A72')
    # ağız
    cizgi(ctx, [(yz * 1.2, 55), (yz * 1.2, 66)], kalin=4.5)
    agiz(ctx, yz * 1.2, 80, 64, p)
    # bıyıklar
    for sx in (-1, 1):
        for dy in (-6, 8):
            cizgi(ctx, [(sx * 55 + yz, 58 + dy), (sx * 112 + yz * 0.5, 50 + dy * 1.6)],
                  kalin=2, renk='#FFF8EC')


# ---------------------------------------------------------------- Tosbi

T_YESIL = '#8BC34F'
T_KABUK = '#8C5A2E'
T_KARIN = '#F1DCA4'
T_SAPKA = '#2D3F70'
T_GOZLUK = '#A87336'


def tosbi(ctx, x, y, olcek, poz=None):
    p = _poz(poz)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(olcek, olcek)
    nefes = p['nefes']
    ctx.translate(0, p['bob'])
    ctx.rotate(p['egim'])
    gs = 1 + 0.03 * nefes

    # kabuk (arkada, yanlardan taşar)
    def kabuk(c):
        yol(c, [(0, -330), (120, -300), (152, -200), (140, -100), (90, -55),
                (0, -45), (-90, -55), (-140, -100), (-152, -200), (-120, -300)])
    boya(ctx, kabuk, T_KABUK, boyut=300)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 118, -290), (sx * 145, -220), (sx * 140, -140)],
              kalin=4, renk='#5E3A1A')

    # bacaklar
    for sx in (-50, 50):
        boya(ctx, lambda c, sx=sx: kapsul(c, sx, -80, sx, -24, 38, 36),
             T_YESIL, boyut=130)
        boya(ctx, lambda c, sx=sx: elips(c, sx + (5 if sx > 0 else -5), -16,
                                         46, 22), T_YESIL, boyut=90)
        for tx in (-22, 0, 22):
            dolgu(ctx, lambda c, sx=sx, tx=tx: elips(c, sx + tx + (5 if sx > 0 else -5),
                                                     -4, 7, 5), T_KARIN)

    # karın kabuğu
    def karin(c):
        yol(c, [(0, -305 * gs), (82, -290 * gs), (108, -200), (98, -110),
                (55, -62), (0, -52), (-55, -62), (-98, -110), (-108, -200),
                (-82, -290 * gs)])
    boya(ctx, karin, T_KARIN, boyut=260)
    ctx.save()
    kirp(ctx, karin)
    for yy in (-240, -180, -120):
        cizgi(ctx, [(-110, yy + 8), (0, yy), (110, yy + 8)], kalin=3.5,
              renk='#B99A5C')
    cizgi(ctx, [(0, -310), (0, -50)], kalin=3.5, renk='#B99A5C')
    ctx.restore()

    # kollar. el_gozluk > 0: Tosbi sağ eliyle (ekranda solda) gözlüğünü düzeltir
    omuz_y = -268 * gs
    g = p['el_gozluk']
    yz = p['yuz'] * 24
    bas_x, bas_y = 0, -320 * gs - 150   # baş merkezi (gövde uzayında)
    hedef = None
    if g > 0:
        # hedef: sol camın dış kenarı; dinlenme konumundan oraya kayar
        dx = -118 + yz + 6 * math.sin(p.get('t', 0) * 10) * (g > 0.95)
        dy = bas_y + 18
        dur_x, dur_y = -150, -150
        hedef = (lerp(dur_x, dx, g), lerp(dur_y, dy, g))
    el = kol(ctx, (-98, omuz_y), p['kol_sag'], 78, 70, 31, 27, -1, T_YESIL,
             T_YESIL, 26, hedef=hedef, bukum=-1)
    kol(ctx, (98, omuz_y), p['kol_sol'], 78, 70, 31, 27, 1, T_YESIL,
        T_YESIL, 26)

    # boyun + baş
    boya(ctx, lambda c: kapsul(c, 0, -300 * gs, 0, -340 * gs, 48, 48),
         T_YESIL, boyut=120)
    ctx.save()
    ctx.translate(0, -320 * gs)
    ctx.rotate(p['bas_egim'])
    ctx.translate(0, -150)
    _tosbi_bas(ctx, p)
    ctx.restore()

    # gözlüğü tutan el başın önünde kalır
    if g > 0.35:
        hx, hy = el
        boya(ctx, lambda c: elips(c, hx, hy + 4, 26, 24), T_YESIL, boyut=78)
        cizgi(ctx, [(hx + 6, hy - 14), (hx + 18, hy - 30)], kalin=12)
        cizgi(ctx, [(hx + 6, hy - 14), (hx + 18, hy - 30)], kalin=5,
              renk=T_YESIL)
    ctx.restore()


def _tosbi_bas(ctx, p):
    yz = p['yuz'] * 24

    def kafa(c):
        yol(c, [(0, -150), (112, -128), (168, -50), (172, 30), (140, 105),
                (70, 140), (0, 148), (-70, 140), (-140, 105), (-172, 30),
                (-168, -50), (-112, -128)])
    boya(ctx, kafa, T_YESIL, boyut=360, gx=-0.05, gy=-0.05, gk=0.84)

    # şapka: başın üstüne oturan tepe + öne uzanan siper
    def tepe(c):
        yol(c, [(-132, -92), (-122, -168), (-62, -222), (0, -232),
                (62, -222), (122, -168), (132, -92), (0, -104)])
    boya(ctx, tepe, T_SAPKA, boyut=280)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 4, -228), (sx * 52, -170), (sx * 70, -100)],
              kalin=3, renk='#1C2850')
    boya(ctx, lambda c: elips(c, 0, -228, 20, 9), '#8D97A8', golge=False,
         kalin=4.5)

    def siper(c):
        c.new_sub_path()
        c.move_to(-138 + yz * 0.6, -94)
        c.curve_to(-70 + yz, -112, 70 + yz, -112, 138 + yz * 0.6, -94)
        c.curve_to(120 + yz, -22, -120 + yz, -22, -138 + yz * 0.6, -94)
        c.close_path()
    boya(ctx, siper, '#3E5694', boyut=160, gx=0, gy=-0.2, gk=0.70)
    cizgi(ctx, [(-100 + yz, -80), (0 + yz, -92), (100 + yz, -80)], kalin=2.5,
          renk='#22305A')

    # gözler + gözlük
    for sx in (-1, 1):
        goz(ctx, sx * 62 + yz, 8, 40, p, '#8A5524', T_YESIL)
    for sx in (-1, 1):
        ctx.new_path()
        elips(ctx, sx * 64 + yz, 10, 66, 66)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.fill_preserve()
        ctx.set_source_rgb(*KONTUR)
        ctx.set_line_width(10)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*hex2rgb(T_GOZLUK))
        ctx.set_line_width(5)
        ctx.stroke()
        # cam parıltısı
        cizgi(ctx, [(sx * 64 + yz + 22, -30), (sx * 64 + yz + 40, -12)],
              kalin=5, renk='#FFFFFF')
    cizgi(ctx, [(-4 + yz, 4), (4 + yz, 4)], kalin=8, renk=KONTUR)
    cizgi(ctx, [(-4 + yz, 4), (4 + yz, 4)], kalin=4, renk=T_GOZLUK)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 130 + yz, 2), (sx * 168, -6)], kalin=8, renk=KONTUR)
        cizgi(ctx, [(sx * 130 + yz, 2), (sx * 168, -6)], kalin=4,
              renk=T_GOZLUK)
    # kaşlar (gözlüğün üstünde kısa çizgiler)
    kas = p['kas']
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 40 + yz, -40 - kas * 10 + (kas < 0) * sx * 0),
                    (sx * 84 + yz, -44 - kas * 10 - (-kas if kas < 0 else 0) * 10)],
              kalin=5)
    # burun delikleri
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: elips(c, sx * 9 + yz * 1.15, 72, 3.5, 4.5),
              '#3D5E22')
    agiz(ctx, yz * 1.15, 102, 70, p, ic='#5E1A1A')
