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


def bahce(ctx, t=0.0):
    rnd = random.Random(7)
    # gökyüzü
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgb(0, *hex2rgb('#9ED4F0'))
    g.add_color_stop_rgb(1, *hex2rgb('#E8F4E4'))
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
    _b(ctx, _dikdortgen(-20, 760, 1960, 340), '#86BD55', golge=False)
    _b(ctx, lambda c: yol(c, [(-20, 860), (500, 800), (1400, 790), (1940, 830),
                              (1940, 1100), (-20, 1100)]), '#E4CFA4',
       golge=False)
    for _ in range(46):
        x, y = rnd.uniform(0, 1920), rnd.uniform(830, 1080)
        rx, ry = rnd.uniform(40, 80), rnd.uniform(16, 28)
        dolgu(ctx, lambda c, x=x, y=y, rx=rx, ry=ry: elips(c, x, y, rx, ry),
              '#D6BE8E')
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
