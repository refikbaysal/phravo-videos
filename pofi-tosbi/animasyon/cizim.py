"""Ortak çizim yardımcıları (pycairo).

Tarz: düz canlı renkler, kalın koyu kahve kontur, tek kademe gölge.
Gölge tekniği: şekil kendi içine kırpılır, önce gölge rengiyle doldurulur,
sonra ışık yönüne (sol üst) kaydırılmış aynı şekil ana renkle boyanır.
Geriye sağ altta hilal biçiminde bir gölge kalır.
"""
import colorsys
import functools
import math
import cairo

KONTUR = (0.20, 0.11, 0.06)
KALIN = 7.0


# Renk ayarı: çocuk kanallarındaki gibi canlı, doygun renkler.
# Tüm '#RRGGBB' renkleri buradan geçer; gri/beyaz/koyu tonlara dokunulmaz.
DOYGUNLUK = 1.35
PARLAKLIK = 1.04


@functools.lru_cache(maxsize=4096)
def hex2rgb(h):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
    if ss > 0.08 and vv > 0.18:
        ss = min(1.0, ss * DOYGUNLUK + 0.04)
        vv = min(1.0, vv * PARLAKLIK)
    return colorsys.hsv_to_rgb(hh, ss, vv)


def koyu(c, k=0.78):
    return tuple(max(0, x * k) for x in c)


def acik(c, k=0.25):
    return tuple(x + (1 - x) * k for x in c)


def elips(ctx, cx, cy, rx, ry, aci=0.0):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(aci)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.close_path()


def kapsul(ctx, x1, y1, x2, y2, r1, r2=None):
    """İki ucu yuvarlak, uçları farklı kalınlıkta olabilen kol/bacak şekli."""
    if r2 is None:
        r2 = r1
    a = math.atan2(y2 - y1, x2 - x1)
    n = a + math.pi / 2
    ctx.new_sub_path()
    ctx.arc(x1, y1, r1, n, n + math.pi)
    ctx.arc(x2, y2, r2, n + math.pi, n + 2 * math.pi)
    ctx.close_path()


def yol(ctx, noktalar, kapali=True):
    """Noktalardan yumuşak (Catmull-Rom) kapalı eğri."""
    p = noktalar
    n = len(p)
    ctx.new_sub_path()
    ctx.move_to(*p[0])
    rng = range(n) if kapali else range(n - 1)
    for i in rng:
        p0 = p[(i - 1) % n] if (kapali or i > 0) else p[i]
        p1 = p[i]
        p2 = p[(i + 1) % n]
        p3 = p[(i + 2) % n] if (kapali or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)
    if kapali:
        ctx.close_path()


def boya(ctx, sekil, renk, golge=True, kontur=True, kalin=KALIN,
         gx=-0.07, gy=-0.06, gk=0.80, boyut=None):
    """sekil(ctx) yolu çizer. Renkle doldurur, gölgeler, konturlar.

    boyut: gölge kaydırması için şeklin ölçüsü (px). gx/gy bu ölçünün oranı.
    """
    renk = hex2rgb(renk) if isinstance(renk, str) else renk
    ctx.new_path()
    sekil(ctx)
    yol_kopya = ctx.copy_path()
    if golge:
        x1, y1, x2, y2 = ctx.fill_extents()
        b = boyut or max(x2 - x1, y2 - y1)
        ctx.save()
        ctx.clip()
        ctx.set_source_rgb(*koyu(renk, gk))
        ctx.paint()
        ctx.translate(gx * b, gy * b)
        ctx.new_path()
        ctx.append_path(yol_kopya)
        ctx.set_source_rgb(*renk)
        ctx.fill()
        ctx.restore()
    else:
        ctx.set_source_rgb(*renk)
        ctx.fill_preserve()
        ctx.new_path()
    if kontur:
        ctx.new_path()
        ctx.append_path(yol_kopya)
        ctx.set_source_rgb(*KONTUR)
        ctx.set_line_width(kalin)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.new_path()


def cizgi(ctx, noktalar, kalin=KALIN, renk=KONTUR, yumusak=True):
    renk = hex2rgb(renk) if isinstance(renk, str) else renk
    ctx.new_path()
    if yumusak and len(noktalar) > 2:
        yol(ctx, noktalar, kapali=False)
    else:
        ctx.move_to(*noktalar[0])
        for p in noktalar[1:]:
            ctx.line_to(*p)
    ctx.set_source_rgb(*renk)
    ctx.set_line_width(kalin)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def dolgu(ctx, sekil, renk, alfa=1.0):
    renk = hex2rgb(renk) if isinstance(renk, str) else renk
    ctx.new_path()
    sekil(ctx)
    ctx.set_source_rgba(*renk, alfa)
    ctx.fill()


def kirp(ctx, sekil):
    ctx.new_path()
    sekil(ctx)
    ctx.clip()


def lerp(a, b, t):
    return a + (b - a) * t


def yumusat(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def cokgen(ctx, noktalar):
    """Düz kenarlı kapalı çokgen."""
    ctx.new_sub_path()
    ctx.move_to(*noktalar[0])
    for p in noktalar[1:]:
        ctx.line_to(*p)
    ctx.close_path()
