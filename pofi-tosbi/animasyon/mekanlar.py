"""Mekanlar: 1920x1080 arka planlar. Bir kez çizilip PNG olarak saklanır."""
import math
import random
import cairo
from cizim import (boya, cizgi, dolgu, elips, yol, kirp, hex2rgb, KONTUR,
                   cokgen)

W, H = 1920, 1080
INCE = 4.5


def _b(ctx, sekil, renk, **k):
    k.setdefault('kalin', INCE)
    boya(ctx, sekil, renk, **k)


def _dikdortgen(x, y, w, h):
    return lambda c: c.rectangle(x, y, w, h)


ISIK = {
    'sabah': ('#5CC6F5', '#D9F3FF', None),
    'ogle': ('#4FBDF2', '#E6F7FF', (1.0, 0.85, 0.5, 0.05)),
    'aksam': ('#F5A26B', '#FCE3B0', (1.0, 0.55, 0.3, 0.16)),
    'yagmur': ('#7FB6DD', '#DDEFF8', (0.25, 0.35, 0.5, 0.06)),
}


def bahce(ctx, t=0.0, isik='sabah', sus=False):
    rnd = random.Random(7)
    ust, alt, _ = ISIK[isik]
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgb(0, *hex2rgb(ust))
    g.add_color_stop_rgb(1, *hex2rgb(alt))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # bulutlar (t ile yavaşça kayar)
    for bx, by, s in ((700, 150, 1.0), (1350, 110, 0.8), (1750, 210, 0.7)):
        x = (bx + t * 8) % (W + 300) - 150
        def bulut(c, x=x, by=by, s=s):
            for dx, dy, r in ((-60, 10, 45), (0, -10, 60), (65, 8, 48),
                              (20, 25, 50), (-30, 28, 40)):
                c.new_sub_path()
                c.arc(x + dx * s, by + dy * s, r * s, 0, 2 * math.pi)
        dolgu(ctx, bulut, '#FFFFFF', 0.95)
    # uzak tepeler
    _b(ctx, lambda c: yol(c, [(-50, 600), (300, 470), (700, 520), (1100, 440),
                              (1500, 500), (1980, 430), (1980, 700),
                              (-50, 700)]), '#A8CF7E', golge=False)
    _b(ctx, lambda c: yol(c, [(-50, 640), (500, 560), (950, 600), (1400, 545),
                              (1980, 590), (1980, 800), (-50, 800)]),
       '#8DBF62', golge=False)
    # uzak ağaçlar
    for x, y, r in ((1180, 520, 55), (1260, 540, 40), (1700, 500, 60),
                    (1800, 520, 45), (620, 560, 45)):
        _b(ctx, lambda c, x=x, y=y, r=r: elips(c, x, y, r, r * 0.9),
           '#6FA84B', boyut=r * 2)

    # ev (solda)
    _b(ctx, _dikdortgen(-20, 300, 600, 480), '#F2E2C4', boyut=500, gx=-0.03,
       gy=0, gk=0.9)
    # kiremit çatı
    _b(ctx, lambda c: cokgen(c, [(-40, 318), (625, 318), (595, 250),
                                 (-40, 250)]), '#C8613A', golge=False)
    for x in range(-20, 600, 38):
        cizgi(ctx, [(x, 254), (x + 4, 314)], kalin=2.5,
              renk='#8E3F22', yumusak=False)
    # mavi kapı
    _b(ctx, _dikdortgen(60, 480, 150, 300), '#2F6FA6', boyut=200)
    for x in (95, 135, 175):
        cizgi(ctx, [(x, 495), (x, 770)], kalin=2.5, renk='#1F4E78',
              yumusak=False)
    dolgu(ctx, lambda c: elips(c, 190, 640, 7, 7), '#E2B23C')
    # pencere + kepenk
    _b(ctx, _dikdortgen(300, 380, 130, 120), '#BFE3F2', golge=False)
    cizgi(ctx, [(365, 380), (365, 500)], kalin=4, yumusak=False)
    cizgi(ctx, [(300, 440), (430, 440)], kalin=4, yumusak=False)
    for x in (250, 430):
        _b(ctx, _dikdortgen(x, 375, 50, 130), '#4E8C5A', golge=False)
    # pencere önü saksı + kurutulmuş biber
    _b(ctx, _dikdortgen(295, 500, 140, 22), '#B5643A', golge=False)
    for i in range(6):
        dolgu(ctx, lambda c, i=i: elips(c, 312 + i * 22, 490, 14, 14), '#5DA544')
        dolgu(ctx, lambda c, i=i: elips(c, 316 + i * 22, 484, 6, 6), '#E5483A')
    # duvar dibi saksılar
    for x, r in ((260, 1.0), (330, 0.8), (520, 0.9)):
        _b(ctx, lambda c, x=x, r=r: yol(c, [(x - 28 * r, 715), (x + 28 * r, 715),
                                            (x + 20 * r, 770), (x - 20 * r, 770)]),
           '#C4683E', boyut=60)
        _b(ctx, lambda c, x=x, r=r: elips(c, x, 700, 34 * r, 26 * r), '#5FA845',
           boyut=60)

    # ahşap kulübe (ortada, arkada)
    _b(ctx, _dikdortgen(860, 430, 230, 300), '#B07A47', boyut=260, gx=-0.04,
       gy=0)
    for x in range(880, 1090, 30):
        cizgi(ctx, [(x, 440), (x, 728)], kalin=2.5, renk='#7E5230',
              yumusak=False)
    _b(ctx, lambda c: cokgen(c, [(838, 445), (975, 372), (1112, 445)]),
       '#8A5A33', golge=False)

    # taş duvar (sağda)
    _b(ctx, _dikdortgen(1090, 560, 860, 180), '#D9C6A2', boyut=300, gx=0,
       gy=-0.05)
    ctx.save()
    ctx.rectangle(1090, 560, 860, 180)
    ctx.clip()
    for row, y in enumerate(range(565, 735, 42)):
        off = 0 if row % 2 == 0 else 45
        for x in range(1090 - off, 1950, 90):
            w = 80 + rnd.randint(-8, 8)
            ctx.new_path()
            ctx.rectangle(x + 4, y + 3, w, 36)
            ctx.set_source_rgb(*hex2rgb('#CDB892'))
            ctx.fill_preserve()
            ctx.set_source_rgb(*hex2rgb('#9F8A66'))
            ctx.set_line_width(2.5)
            ctx.stroke()
    ctx.restore()
    ctx.new_path()
    ctx.rectangle(1090, 560, 860, 180)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(INCE)
    ctx.stroke()

    # ağaç (solda)
    _b(ctx, lambda c: yol(c, [(370, 830), (420, 830), (410, 600), (440, 420),
                              (500, 300), (470, 290), (400, 400), (360, 300),
                              (330, 310), (380, 450), (385, 600)]),
       '#8A5A36', boyut=200)
    for cx, cy, r in ((250, 170, 150), (430, 110, 160), (600, 180, 130),
                      (330, 290, 120), (520, 300, 110)):
        _b(ctx, lambda c, cx=cx, cy=cy, r=r: elips(c, cx, cy, r, r * 0.85),
           '#5E9E3E', boyut=r * 2)
    for _ in range(18):
        x, y = rnd.uniform(160, 680), rnd.uniform(80, 360)
        _b(ctx, lambda c, x=x, y=y: elips(c, x, y, 13, 15), '#6A3E7A',
           golge=False, kalin=3)

    # domatesler (sağda, duvarın önü)
    for x in range(1380, 1960, 110):
        cizgi(ctx, [(x, 560), (x, 840)], kalin=6, renk='#8A6A44',
              yumusak=False)
        for dy in (590, 660, 730):
            r = rnd.uniform(48, 60)
            _b(ctx, lambda c, x=x, dy=dy, r=r: elips(c, x + rnd.uniform(-10, 10),
                                                    dy, r, r * 0.8),
               '#4E9136', boyut=r * 2, kalin=3.5)
        for _ in range(5):
            tx, ty = x + rnd.uniform(-45, 45), rnd.uniform(580, 780)
            _b(ctx, lambda c, tx=tx, ty=ty: elips(c, tx, ty, 15, 14), '#E2402F',
               kalin=3, boyut=30)

    # zemin: çim şeridi + taş yol
    islak = isik == 'yagmur'
    _b(ctx, _dikdortgen(-20, 760, 1960, 340), '#52B331' if islak else '#6CCB3C',
       golge=False)
    _b(ctx, lambda c: yol(c, [(-20, 860), (500, 800), (1400, 790), (1940, 830),
                              (1940, 1100), (-20, 1100)]),
       '#C4A57A' if islak else '#E4CFA4', golge=False)
    for _ in range(46):
        x, y = rnd.uniform(0, 1920), rnd.uniform(830, 1080)
        rx, ry = rnd.uniform(40, 80), rnd.uniform(16, 28)
        dolgu(ctx, lambda c, x=x, y=y, rx=rx, ry=ry: elips(c, x, y, rx, ry),
              '#AD8D60' if islak else '#D6BE8E')
    if islak:   # ıslak zeminde parlak çizgiler
        for _ in range(22):
            x, y = rnd.uniform(0, 1920), rnd.uniform(840, 1070)
            cizgi(ctx, [(x, y), (x + 50, y - 3)], kalin=4, renk='#E8F4FF')
    # ön plan sardunyalar (sol alt)
    _b(ctx, lambda c: yol(c, [(40, 960), (210, 960), (190, 1090), (60, 1090)]),
       '#C4683E', boyut=150)
    for cx, cy in ((80, 930), (130, 900), (180, 935), (110, 950), (160, 960)):
        _b(ctx, lambda c, cx=cx, cy=cy: elips(c, cx, cy, 40, 32), '#4F9A3A',
           boyut=70, kalin=3.5)
    for cx, cy in ((90, 905), (145, 880), (185, 915), (120, 930)):
        for k in range(5):
            a = k * 2 * math.pi / 5
            dolgu(ctx, lambda c, cx=cx, cy=cy, a=a: elips(c, cx + 9 * math.cos(a),
                                                          cy + 9 * math.sin(a), 9, 9),
                  '#E23A4A')
    # pergola kirişleri (üstte)
    _b(ctx, _dikdortgen(-20, 0, 1960, 42), '#9A6536', golge=False)
    for x in range(-100, 2000, 260):
        _b(ctx, lambda c, x=x: yol(c, [(x, 0), (x + 40, 0), (x + 120, 90),
                                       (x + 95, 98)]), '#87562C', golge=False)
    for _ in range(26):
        x = rnd.uniform(600, 1920)
        y = rnd.uniform(10, 70)
        _b(ctx, lambda c, x=x, y=y: elips(c, x, y, 34, 24, aci=rnd.uniform(-0.5, 0.5)),
           '#6DAA48', boyut=50, kalin=3)
    if isik == 'aksam':
        # batan güneş tepelerin arkasında
        dolgu(ctx, lambda c: elips(c, 1500, 470, 90, 90), '#FFD27A', 0.9)
    if sus:
        from esyalar import ampuller
        ampuller(ctx, 560, 1960, 70, t, sarkma=70)
        ampuller(ctx, -20, 720, 120, t + 1, sarkma=50)


def isik_ortusu(ctx, isik):
    o = ISIK[isik][2]
    if o:
        ctx.set_source_rgba(*o)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        ctx.fill()


def firin(ctx, t=0.0, kapak=0.0, ates=1.0):
    """Baba'nın fırını. kapak: taş fırının demir kapağı (0 kapalı, 1 açık)."""
    from esyalar import simit, duvar_saati, telefon
    rnd = random.Random(3)
    # duvar
    _b(ctx, _dikdortgen(-20, -20, W + 40, 860), '#BDEFF0', golge=False)
    # alt fayans kuşağı
    for x in range(0, W + 60, 60):
        for y in (560, 620, 680, 740):
            ctx.rectangle(x + (30 if (y // 60) % 2 else 0) - 30, y, 58, 58)
            ctx.set_source_rgb(*hex2rgb('#86DEDF' if (x // 60 + y // 60) % 2
                                        else '#D6F6F6'))
            ctx.fill()
    cizgi(ctx, [(-20, 558), (W + 20, 558)], kalin=6, yumusak=False)
    # zemin
    _b(ctx, _dikdortgen(-20, 800, W + 40, 300), '#B9875A', golge=False)
    for x in range(-60, W + 100, 120):
        cizgi(ctx, [(x, 800), (x - 80, 1100)], kalin=3, renk='#946640',
              yumusak=False)
    # kapı (solda)
    _b(ctx, _dikdortgen(70, 300, 230, 500), '#7A4E2C', boyut=260)
    _b(ctx, _dikdortgen(105, 340, 160, 150), '#CFEAF5', golge=False)
    cizgi(ctx, [(185, 340), (185, 490)], kalin=4, yumusak=False)
    dolgu(ctx, lambda c: elips(c, 270, 560, 9, 9), '#E2B23C')
    # raflar ve simitler
    for ry in (300, 430, 560):
        _b(ctx, _dikdortgen(380, ry, 480, 22), '#9A6536', golge=False)
        for i in range(5):
            sx = 425 + i * 95
            if ry < 560:
                simit(ctx, sx, ry - 22, 40, 'altin')
            else:
                # ekmek somunları
                _b(ctx, lambda c, sx=sx, ry=ry: elips(c, sx, ry - 26, 44, 26),
                   '#C98A45', boyut=90)
                for k in (-1, 0, 1):
                    cizgi(ctx, [(sx + k * 16 - 8, ry - 40), (sx + k * 16 + 8, ry - 18)],
                          kalin=3, renk='#8A5A2A')
    # saat ve telefon
    duvar_saati(ctx, 1000, 200, 78, dakika=0, saat=10)
    telefon(ctx, 1060, 440, 0.8)
    # taş fırın (sağda)
    _b(ctx, lambda c: yol(c, [(1150, 800), (1150, 330), (1240, 190), (1400, 140),
                              (1560, 190), (1650, 330), (1650, 800)]),
       '#B8A390', boyut=500, gx=-0.04, gy=-0.02)
    for _ in range(26):
        x, y = rnd.uniform(1180, 1620), rnd.uniform(200, 780)
        _b(ctx, lambda c, x=x, y=y: elips(c, x, y, rnd.uniform(26, 40),
                                          rnd.uniform(16, 24)), '#A8927E',
           golge=False, kalin=2.5)
    # ağız ve ateş
    def agiz_s(c):
        c.new_sub_path()
        c.move_to(1260, 700)
        c.line_to(1260, 520)
        c.curve_to(1260, 420, 1540, 420, 1540, 520)
        c.line_to(1540, 700)
        c.close_path()
    _b(ctx, agiz_s, '#2B1A12', golge=False, kalin=6)
    if ates > 0:
        ctx.save()
        kirp(ctx, agiz_s)
        g = cairo.RadialGradient(1400, 700, 20, 1400, 650, 260)
        g.add_color_stop_rgba(0, 1.0, 0.85, 0.3, 0.95 * ates)
        g.add_color_stop_rgba(1, 1.0, 0.35, 0.05, 0.0)
        ctx.set_source(g)
        ctx.paint()
        for i in range(7):
            fx = 1300 + i * 33
            h = 70 + 35 * math.sin(t * 9 + i * 1.3)
            ctx.new_path()
            ctx.move_to(fx - 22, 700)
            ctx.curve_to(fx - 18, 700 - h * 0.6, fx + 4, 700 - h * 0.8, fx, 700 - h)
            ctx.curve_to(fx + 10, 700 - h * 0.6, fx + 22, 700 - h * 0.4, fx + 22, 700)
            ctx.set_source_rgba(1.0, 0.62 + 0.2 * (i % 2), 0.15, 0.9 * ates)
            ctx.fill()
        ctx.restore()
    # demir kapak: kapalıyken ağzı örter, açılırken aşağı yatar
    if kapak < 0.98:
        h = 280 * (1 - kapak)
        _b(ctx, lambda c: c.rectangle(1250, 700 - h, 300, h), '#4A4E54',
           boyut=300)
        if h > 60:
            boya(ctx, lambda c: c.rectangle(1330, 700 - h * 0.75, 140, h * 0.4),
                 '#F5A33A' if ates > 0 else '#3A2A20', golge=False, kalin=4)
            boya(ctx, lambda c: c.rectangle(1360, 700 - h + 18, 80, 16),
                 '#9AA0A6', golge=False, kalin=4)
    _b(ctx, _dikdortgen(1230, 700, 340, 30), '#8C7A6A', golge=False)


def golge(ctx, x, y, w):
    dolgu(ctx, lambda c: elips(c, x, y, w, w * 0.16), '#4A3A20', 0.25)


def kelebek(ctx, x, y, t, olcek=1.0, renk='#F2C230'):
    k = abs(math.sin(t * 18)) * 0.8 + 0.2
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(olcek, olcek)
    for sx in (-1, 1):
        boya(ctx, lambda c, sx=sx: elips(c, sx * 16 * k, -6, 16 * k, 14),
             renk, golge=False, kalin=3)
        boya(ctx, lambda c, sx=sx: elips(c, sx * 11 * k, 10, 10 * k, 9),
             renk, golge=False, kalin=3)
    cizgi(ctx, [(0, -14), (0, 16)], kalin=5)
    ctx.restore()


# ---------------------------------------------------------------- banyo

KUVET_X1, KUVET_X2 = 520, 1400
KUVET_UST, KUVET_ALT = 660, 910


def banyo(ctx, t=0.0, sise=True, su=1.0):
    """Banyo: turkuaz-beyaz fayans, ayna, raf, duş başlığı, küvetin arkası."""
    _b(ctx, _dikdortgen(-20, -20, 1960, 480), '#C6EEFF', golge=False)
    for x in range(40, 1920, 120):   # baloncuk desenli duvar kağıdı
        for y in range(40, 430, 120):
            ox = 60 if (y // 120) % 2 else 0
            dolgu(ctx, lambda c, x=x, y=y, ox=ox: elips(c, x + ox, y, 18, 18), '#E6F8FF')
    ctx.save()
    ctx.rectangle(-20, 450, 1960, 380)
    ctx.clip()
    for i, x in enumerate(range(-20, 1960, 80)):
        for j, y in enumerate(range(450, 830, 80)):
            renk = '#72D6D9' if (i + j) % 2 else '#EFFFFF'
            ctx.rectangle(x, y, 80, 80)
            ctx.set_source_rgb(*hex2rgb(renk))
            ctx.fill()
    for x in range(-20, 1960, 80):
        cizgi(ctx, [(x, 450), (x, 830)], kalin=2.5, renk='#A9E3E6', yumusak=False)
    for y in range(450, 830, 80):
        cizgi(ctx, [(-20, y), (1960, y)], kalin=2.5, renk='#A9E3E6', yumusak=False)
    ctx.restore()
    _b(ctx, _dikdortgen(-20, 438, 1960, 24), '#2FB3C4', golge=False)
    # zemin
    _b(ctx, _dikdortgen(-20, 820, 1960, 300), '#FFE1EC', golge=False)
    for i, x in enumerate(range(-20, 1960, 120)):
        for j, y in enumerate(range(830, 1100, 90)):
            if (i + j) % 2:
                dolgu(ctx, lambda c, x=x, y=y: c.rectangle(x, y, 120, 90), '#FFC5D9')
    _b(ctx, _dikdortgen(-20, 816, 1960, 16), '#E7A0BC', golge=False)
    # yuvarlak pencere
    _b(ctx, lambda c: elips(c, 960, 190, 100, 100), '#F7C35B', boyut=200)
    g = cairo.LinearGradient(0, 100, 0, 280)
    g.add_color_stop_rgb(0, *hex2rgb('#5CC6F5'))
    g.add_color_stop_rgb(1, *hex2rgb('#D9F3FF'))
    elips(ctx, 960, 190, 78, 78)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(INCE)
    ctx.stroke()
    dolgu(ctx, lambda c: elips(c, 930, 175, 30, 18), '#FFFFFF', 0.9)
    cizgi(ctx, [(882, 190), (1038, 190)], kalin=5, yumusak=False)
    cizgi(ctx, [(960, 112), (960, 268)], kalin=5, yumusak=False)
    # ayna (solda)
    _b(ctx, lambda c: elips(c, 250, 330, 150, 185), '#F3B33D', boyut=330)
    elips(ctx, 250, 330, 122, 156)
    g = cairo.LinearGradient(130, 180, 370, 480)
    g.add_color_stop_rgb(0, *hex2rgb('#E9FBFF'))
    g.add_color_stop_rgb(1, *hex2rgb('#9FDCEB'))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(INCE)
    ctx.stroke()
    for dx in (0, 40):
        cizgi(ctx, [(170 + dx, 330), (250 + dx, 230)], kalin=12, renk='#FFFFFF')
    # lavabo
    _b(ctx, lambda c: yol(c, [(110, 560), (390, 560), (360, 640), (140, 640)]),
       '#FFFFFF', boyut=200)
    _b(ctx, _dikdortgen(225, 640, 50, 180), '#F4F4F4', boyut=60)
    _b(ctx, _dikdortgen(240, 525, 20, 40), '#C7CCD6', golge=False)
    # diş fırçası bardağı
    _b(ctx, _dikdortgen(330, 515, 40, 48), '#FF8A3D', golge=False)
    for dx, r in ((338, '#3EC1F3'), (360, '#7BD94A')):
        cizgi(ctx, [(dx, 515), (dx - 4, 478)], kalin=6, renk=r)
    # havlu askısı
    cizgi(ctx, [(60, 700), (420, 700)], kalin=10, renk='#C7CCD6', yumusak=False)
    _b(ctx, lambda c: yol(c, [(90, 698), (200, 698), (205, 790), (85, 790)]),
       '#FF9AC8', boyut=130)
    for y in (760, 772):
        cizgi(ctx, [(88, y), (203, y)], kalin=3, renk='#FFFFFF', yumusak=False)
    # raf (sağda)
    _b(ctx, _dikdortgen(1560, 430, 300, 22), '#C98B4B', boyut=300)
    for x, h, r in ((1590, 70, '#3EC1F3'), (1640, 55, '#7BD94A'), (1800, 62, '#FFB627')):
        _b(ctx, lambda c, x=x, h=h: yol(c, [(x - 18, 430), (x + 18, 430),
                                            (x + 16, 430 - h), (x - 16, 430 - h)]),
           r, boyut=60)
        _b(ctx, _dikdortgen(x - 8, 430 - h - 14, 16, 14), '#FFFFFF', golge=False)
    if sise:
        from esyalar import kopuk_sisesi
        kopuk_sisesi(ctx, 1715, 430, 1.0)
    # duş borusu ve başlığı
    cizgi(ctx, [(1330, -20), (1330, 200), (1300, 250), (1250, 262)], kalin=24)
    cizgi(ctx, [(1330, -20), (1330, 200), (1300, 250), (1250, 262)], kalin=14,
          renk='#C7CCD6')
    _b(ctx, lambda c: yol(c, [(1180, 250), (1270, 240), (1280, 285), (1170, 295)]),
       '#C7CCD6', boyut=110)
    for i in range(5):
        dolgu(ctx, lambda c, i=i: elips(c, 1185 + i * 20, 287 - i * 2, 4, 4), '#7A8090')
    # küvetin arkası: iç kenar ve su
    _b(ctx, lambda c: elips(c, 960, KUVET_UST, (KUVET_X2 - KUVET_X1) / 2, 62),
       '#F4FBFF', golge=False)
    dolgu(ctx, lambda c: elips(c, 960, KUVET_UST + 8, (KUVET_X2 - KUVET_X1) / 2 - 22, 46),
          '#D7EEF8')
    if su > 0:
        dolgu(ctx, lambda c: elips(c, 960, KUVET_UST + 14, (KUVET_X2 - KUVET_X1) / 2 - 30,
                                   36), '#7FD2F2')
        for i in range(4):
            x = 700 + i * 170 + 20 * math.sin(t * 1.3 + i)
            cizgi(ctx, [(x, KUVET_UST + 14), (x + 60, KUVET_UST + 12)], kalin=4,
                  renk='#E6FAFF')


def banyo_on(ctx, t=0.0):
    """Küvetin ön yüzü: karakterlerin önüne çizilir."""
    x1, x2, u, a = KUVET_X1, KUVET_X2, KUVET_UST, KUVET_ALT

    def govde(c):
        c.new_sub_path()
        c.move_to(x1 - 10, u)
        c.line_to(x2 + 10, u)
        c.curve_to(x2 + 10, u + 160, x2 - 40, a, x2 - 160, a)
        c.line_to(x1 + 160, a)
        c.curve_to(x1 + 40, a, x1 - 10, u + 160, x1 - 10, u)
        c.close_path()
    for fx in (x1 + 130, x2 - 130):   # altın pençe ayaklar
        _b(ctx, lambda c, fx=fx: yol(c, [(fx - 40, a - 20), (fx + 40, a - 20),
                                         (fx + 30, a + 40), (fx + 48, a + 62),
                                         (fx - 48, a + 62), (fx - 30, a + 40)]),
           '#F3B33D', boyut=90)
    boya(ctx, govde, '#FFFFFF', boyut=500, gx=-0.03, gy=-0.06, gk=0.86)
    _b(ctx, lambda c: c.rectangle(x1 - 24, u - 22, x2 - x1 + 48, 40), '#FFFFFF',
       golge=False, kalin=6)
    cizgi(ctx, [(x1 + 60, u + 70), (x2 - 60, u + 70)], kalin=6, renk='#FF9AC8',
          yumusak=False)
    for i in range(7):
        x = x1 + 130 + i * (x2 - x1 - 260) / 6
        dolgu(ctx, lambda c, x=x: elips(c, x, u + 130, 16, 16), '#9EE3F5')
    elips(ctx, x1 + 150, u + 60, 70, 18)
    ctx.set_source_rgba(1, 1, 1, 0.7)
    ctx.fill()


# ---------------------------------------------------------------- koridor

def koridor(ctx, t=0.0, kapi_aralik=0.0):
    """Koridor: solda banyo kapısı, sağda bahçe kapısı, ortada halı."""
    _b(ctx, _dikdortgen(-20, -20, 1960, 860), '#FFE3A3', golge=False)
    for x in range(0, 1960, 90):
        dolgu(ctx, lambda c, x=x: c.rectangle(x, -20, 36, 860), '#FFD98A')
    _b(ctx, _dikdortgen(-20, 800, 1960, 40), '#C98B4B', golge=False)
    _b(ctx, _dikdortgen(-20, 836, 1960, 260), '#D9A066', golge=False)
    for y in range(870, 1100, 55):
        cizgi(ctx, [(-20, y), (1960, y)], kalin=3, renk='#B5803F', yumusak=False)
    rnd = random.Random(3)
    for y in range(836, 1100, 55):
        for _ in range(4):
            x = rnd.uniform(0, 1900)
            cizgi(ctx, [(x, y), (x, y + 55)], kalin=3, renk='#B5803F', yumusak=False)
    # banyo kapısı
    _b(ctx, _dikdortgen(110, 260, 330, 580), '#F7F1E6', boyut=300)
    if kapi_aralik > 0:
        dolgu(ctx, lambda c: c.rectangle(130, 280, 290, 560), '#7FD8D8')
    w = 290 * (1 - 0.35 * kapi_aralik)
    _b(ctx, _dikdortgen(130, 280, w, 560), '#7FD3E6', boyut=300)
    for yy in (320, 580):
        cizgi(ctx, [(160, yy), (130 + w - 30, yy), (130 + w - 30, yy + 210),
                    (160, yy + 210), (160, yy)], kalin=4, renk='#4DB4CC',
              yumusak=False)
    dolgu(ctx, lambda c: elips(c, 130 + w - 35, 570, 12, 12), '#F3B33D')
    # kapıdaki ördek tabelası
    _b(ctx, lambda c: elips(c, 130 + w / 2, 420, 62, 62), '#FFFFFF', golge=False)
    from esyalar import ordek
    ordek(ctx, 130 + w / 2, 440, 0.55)
    # duvarda resim: Pofi'nin çizdiği güneş
    _b(ctx, _dikdortgen(820, 220, 240, 180), '#FF8A3D', boyut=240)
    _b(ctx, _dikdortgen(838, 238, 204, 144), '#FFFFFF', golge=False)
    dolgu(ctx, lambda c: elips(c, 900, 290, 30, 30), '#FFD23F')
    for k in range(8):
        a = k * math.pi / 4
        cizgi(ctx, [(900 + 38 * math.cos(a), 290 + 38 * math.sin(a)),
                    (900 + 52 * math.cos(a), 290 + 52 * math.sin(a))], kalin=4,
              renk='#FFB627')
    cizgi(ctx, [(850, 370), (930, 340), (1030, 370)], kalin=5, renk='#52B331')
    dolgu(ctx, lambda c: elips(c, 990, 340, 16, 22), '#EC7A2C')
    dolgu(ctx, lambda c: elips(c, 1020, 352, 14, 12), '#8BC34F')
    # askılık
    cizgi(ctx, [(600, 260), (760, 260)], kalin=12, renk='#8A5A33', yumusak=False)
    for x in (630, 690, 740):
        dolgu(ctx, lambda c, x=x: elips(c, x, 272, 7, 7), '#5A3A22')
    _b(ctx, lambda c: yol(c, [(615, 270), (660, 270), (675, 470), (600, 470)]),
       '#E5483A', boyut=120)    # kırmızı yağmurluk
    # bahçe kapısı (sağda)
    _b(ctx, _dikdortgen(1500, 240, 320, 600), '#FFFFFF', boyut=300)
    g = cairo.LinearGradient(0, 270, 0, 810)
    g.add_color_stop_rgb(0, *hex2rgb('#8FD3F5'))
    g.add_color_stop_rgb(0.6, *hex2rgb('#CFEFFF'))
    g.add_color_stop_rgb(0.61, *hex2rgb('#6CCB3C'))
    g.add_color_stop_rgb(1, *hex2rgb('#52B331'))
    ctx.rectangle(1530, 270, 260, 540)
    ctx.set_source(g)
    ctx.fill()
    cizgi(ctx, [(1660, 270), (1660, 810)], kalin=10, renk='#FFFFFF', yumusak=False)
    cizgi(ctx, [(1530, 540), (1790, 540)], kalin=10, renk='#FFFFFF', yumusak=False)
    ctx.rectangle(1530, 270, 260, 540)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(INCE)
    ctx.stroke()
    # halı
    _b(ctx, lambda c: elips(c, 960, 960, 430, 80), '#E5483A', golge=False)
    _b(ctx, lambda c: elips(c, 960, 960, 360, 58), '#FFB627', golge=False)
    _b(ctx, lambda c: elips(c, 960, 960, 280, 38), '#E5483A', golge=False)
