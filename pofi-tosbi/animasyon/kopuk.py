"""Köpük: üst üste binen beyaz dairelerden oluşan, dış hattı konturlu kümeler.

Bütün daireler önce kalın konturla, sonra açık mavi gölgeyle, en son biraz
sola-yukarı kaydırılmış beyazla boyanır; böylece iç çizgiler kaybolur,
yalnız kümenin dış hattı çizgili kalır.
"""
import math
import random
from cizim import KONTUR, hex2rgb

BEYAZ = (1.0, 1.0, 1.0)
GOLGE = (0.80, 0.90, 0.98)


def daireler(ctx, liste, kalin=7.0, golge=GOLGE, renk=BEYAZ, alfa=1.0):
    """liste: [(x, y, r), ...]"""
    if not liste:
        return
    if alfa < 1:
        ctx.push_group()
    ctx.new_path()
    for x, y, r in liste:
        if r <= 0:
            continue
        ctx.new_sub_path()
        ctx.arc(x, y, r + kalin / 2, 0, 2 * math.pi)
    ctx.set_source_rgb(*KONTUR)
    ctx.fill()
    ctx.new_path()
    for x, y, r in liste:
        if r <= 0:
            continue
        ctx.new_sub_path()
        ctx.arc(x, y, r - kalin / 2, 0, 2 * math.pi)
    ctx.set_source_rgb(*golge)
    ctx.fill()
    ctx.new_path()
    for x, y, r in liste:
        if r <= 4:
            continue
        ctx.new_sub_path()
        ctx.arc(x - r * 0.12, y - r * 0.14, r * 0.78, 0, 2 * math.pi)
    ctx.set_source_rgb(*renk)
    ctx.fill()
    # parlak benekler
    for x, y, r in liste[::3]:
        if r < 18:
            continue
        ctx.new_path()
        ctx.arc(x - r * 0.38, y - r * 0.40, r * 0.13, 0, 2 * math.pi)
        ctx.set_source_rgba(0.72, 0.88, 1.0, 0.9)
        ctx.fill()
    if alfa < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alfa)


def tepe(x, y, w, h, t=0.0, tohum=1, r=55, dalga=1.0):
    """Tabanı (x±w/2, y), yüksekliği h olan köpük tepesi için daire listesi.
    Arkadan öne doğru sıralı."""
    if w <= 0 or h <= 0:
        return []
    rnd = random.Random(tohum)
    liste = []
    satir = max(1, int(h / (r * 0.75)))
    for j in range(satir + 1):
        f = j / max(1, satir)
        yy = y - h + f * h            # üstten aşağı
        # tepe biçimi: üstte dar, altta geniş
        gen = w / 2 * math.sqrt(max(0.05, min(1.0, 0.15 + f * 1.1)))
        n = max(1, int(2 * gen / (r * 0.9)))
        for i in range(n + 1):
            xx = x - gen + i * 2 * gen / max(1, n) + rnd.uniform(-r * 0.25, r * 0.25)
            rr = r * rnd.uniform(0.75, 1.15) * (1 + 0.05 * dalga * math.sin(t * 3 + i + j * 1.7))
            liste.append((xx, yy + rnd.uniform(-r * 0.2, r * 0.2), rr))
    return liste


def tepe_ciz(ctx, x, y, w, h, t=0.0, tohum=1, r=55, kalin=7.0, alfa=1.0):
    daireler(ctx, tepe(x, y, w, h, t, tohum, r), kalin=kalin, alfa=alfa)


def serit(x1, x2, y, h, t=0.0, tohum=2, r=50):
    """Yatay köpük şeridi (taşan köpük, dalga)."""
    rnd = random.Random(tohum)
    liste = []
    satir = max(1, int(h / (r * 0.8)))
    for j in range(satir + 1):
        yy = y - h + j * h / max(1, satir)
        n = max(1, int((x2 - x1) / (r * 0.95)))
        for i in range(n + 1):
            xx = x1 + i * (x2 - x1) / n + rnd.uniform(-r * 0.3, r * 0.3)
            rr = r * rnd.uniform(0.75, 1.15) * (1 + 0.06 * math.sin(t * 3.3 + i * 0.9 + j))
            liste.append((xx, yy + rnd.uniform(-r * 0.25, r * 0.25), rr))
    return liste


def sakal(cx, cy, w, h, tohum=3, r=24):
    """Çene altına sarkan sakal (yerel kafa koordinatı)."""
    rnd = random.Random(tohum)
    liste = []
    for j in range(4):
        f = j / 3
        gen = w / 2 * (1 - f * 0.65)
        n = max(1, int(2 * gen / (r * 1.1)))
        for i in range(n + 1):
            xx = cx - gen + i * 2 * gen / n
            liste.append((xx + rnd.uniform(-4, 4), cy + f * h, r * rnd.uniform(0.85, 1.2)))
    return liste


def sapka(cx, cy, w, h, tohum=4, r=30):
    """Kafanın üstüne konan köpük şapka."""
    rnd = random.Random(tohum)
    liste = []
    for j in range(4):
        f = j / 3
        gen = w / 2 * (1 - f * 0.7)
        n = max(1, int(2 * gen / (r * 1.1)))
        for i in range(n + 1):
            xx = cx - gen + i * 2 * gen / n
            liste.append((xx + rnd.uniform(-5, 5), cy - f * h, r * rnd.uniform(0.85, 1.2)))
    return liste


def baloncuk(ctx, x, y, r, alfa=1.0):
    """Yarı saydam sabun baloncuğu."""
    if r <= 1 or alfa <= 0:
        return
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgba(0.75, 0.9, 1.0, 0.25 * alfa)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.35, 0.6, 0.85, 0.85 * alfa)
    ctx.set_line_width(max(2.0, r * 0.08))
    ctx.stroke()
    ctx.new_path()
    ctx.arc(x, y, r * 0.72, math.pi * 1.1, math.pi * 1.45)
    ctx.set_source_rgba(1, 1, 1, 0.95 * alfa)
    ctx.set_line_width(max(2.0, r * 0.12))
    ctx.stroke()
    ctx.new_path()
    ctx.arc(x + r * 0.35, y + r * 0.35, r * 0.18, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.75, 0.95, 0.45 * alfa)
    ctx.fill()


def baloncuklar(ctx, t, x1, x2, y0, n=12, tohum=5, hiz=90, rmin=10, rmax=34,
                yukseklik=700, alfa=1.0):
    """Aşağıdan yukarı süzülen baloncuklar."""
    rnd = random.Random(tohum)
    for i in range(n):
        x = rnd.uniform(x1, x2)
        faz = rnd.uniform(0, yukseklik)
        r = rnd.uniform(rmin, rmax)
        h = hiz * rnd.uniform(0.7, 1.3)
        d = (t * h + faz) % yukseklik
        yy = y0 - d
        xx = x + 25 * math.sin(t * 2 + i)
        a = min(1.0, d / 60) * min(1.0, (yukseklik - d) / 80)
        baloncuk(ctx, xx, yy, r, a * alfa)
