"""Sahne eşyaları: hamur, simit, kum saati, telefon, saat, tezgah, masa..."""
import math
import random
from cizim import (boya, cizgi, dolgu, elips, yol, kirp, hex2rgb, KONTUR,
                   cokgen, lerp, kapsul)


def simit(ctx, x, y, r=60, tur='altin', aci=0.0, susam=True):
    """tur: 'altin' kabarık, 'yassi' sert ve koyu, 'cig' hamur halka."""
    renk = {'altin': '#D9913A', 'yassi': '#7A4A22', 'cig': '#F1E2C4',
            'pekmezli': '#A9592A'}[tur]
    kal = {'altin': 0.42, 'yassi': 0.30, 'cig': 0.36, 'pekmezli': 0.36}[tur]
    ry = 0.62 if tur != 'yassi' else 0.45
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(aci)

    def halka(c):
        elips(c, 0, 0, r, r * ry)
        c.new_sub_path()
        c.arc_negative(0, -r * ry * 0.05, 1, 0, -2 * math.pi)
    # dış halka + delik (çift yol, even-odd)
    ctx.new_path()
    elips(ctx, 0, 0, r, r * ry)
    elips(ctx, 0, -r * 0.04, r * (1 - kal), r * ry * (1 - kal) * 0.85)
    ctx.set_fill_rule(1)  # EVEN_ODD
    ctx.set_source_rgb(*hex2rgb(renk))
    ctx.fill_preserve()
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(4.5)
    ctx.stroke()
    ctx.set_fill_rule(0)
    if tur == 'altin':
        # parlak üst kenar
        ctx.new_path()
        ctx.arc(0, -r * 0.05, r * 0.78, math.pi * 1.1, math.pi * 1.9)
        ctx.set_source_rgba(1, 0.85, 0.5, 0.7)
        ctx.set_line_width(r * 0.12)
        ctx.stroke()
    if susam and tur != 'cig':
        rnd = random.Random(int(r * 7))
        for _ in range(int(r * 0.45)):
            a = rnd.uniform(0, 2 * math.pi)
            rr = rnd.uniform(r * (1 - kal) + 5, r - 5)
            sx, sy = math.cos(a) * rr, math.sin(a) * rr * ry
            elips(ctx, sx, sy, 3.2, 1.8, aci=a)
            ctx.set_source_rgb(*hex2rgb('#FFF3D0' if tur in ('altin', 'pekmezli')
                                        else '#C9A77A'))
            ctx.fill()
    ctx.restore()


def kase(ctx, x, y, r=110, hamur=0.0, ortu=False, renk='#5F8FC9'):
    """hamur: 0 yok, 0.5 normal, 1 iki katına kabarmış."""
    if hamur > 0:
        h = r * lerp(0.35, 1.05, hamur)
        boya(ctx, lambda c: elips(c, x, y - r * 0.05 - h * 0.35, r * 0.9,
                                  h), '#F6E9CF', boyut=r * 2)
    if ortu:
        ctx.new_path()
        h = r * lerp(0.4, 1.0, hamur)
        yol(ctx, [(x - r * 1.05, y - 4), (x - r * 0.7, y - h * 0.9),
                  (x, y - h * 1.15), (x + r * 0.7, y - h * 0.9),
                  (x + r * 1.05, y - 4), (x + r * 0.5, y + 6),
                  (x - r * 0.5, y + 6)])
        boya(ctx, lambda c: yol(c, [(x - r * 1.05, y - 4),
                                    (x - r * 0.7, y - h * 0.9),
                                    (x, y - h * 1.15),
                                    (x + r * 0.7, y - h * 0.9),
                                    (x + r * 1.05, y - 4)]),
             '#F2F2F2', boyut=r * 2)
        for i in range(-2, 3):
            cizgi(ctx, [(x + i * r * 0.35, y - 2),
                        (x + i * r * 0.3, y - h * (0.95 - abs(i) * 0.15))],
                  kalin=4, renk='#D9534F')

    def gov(c):
        c.new_sub_path()
        c.move_to(x - r, y - r * 0.15)
        c.curve_to(x - r, y + r * 0.6, x + r, y + r * 0.6, x + r, y - r * 0.15)
        c.close_path()
    boya(ctx, gov, renk, boyut=r * 2)
    boya(ctx, lambda c: elips(c, x, y - r * 0.15, r, r * 0.16), renk,
         golge=False, kalin=5)
    if hamur > 0 and not ortu:
        h = r * lerp(0.35, 1.05, hamur)
        ctx.save()
        ctx.new_path()
        ctx.rectangle(x - r * 1.1, y - r * 0.15 - h * 1.5, r * 2.2,
                      h * 1.5)
        ctx.clip()
        boya(ctx, lambda c: elips(c, x, y - r * 0.05 - h * 0.35, r * 0.9, h),
             '#F6E9CF', boyut=r * 2)
        ctx.restore()


def kum_saati(ctx, x, y, s=1.0, kum=1.0, aci=0.0, t=0.0):
    """kum: üst haznede kalan kum oranı (1 dolu → 0 bitti)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(aci)
    ctx.scale(s, s)
    for yy in (-118, 118):
        boya(ctx, lambda c, yy=yy: c.rectangle(-70, yy - 12, 140, 24),
             '#8A5A33', golge=False, kalin=5)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 58, -106), (sx * 58, 106)], kalin=12)
        cizgi(ctx, [(sx * 58, -106), (sx * 58, 106)], kalin=6, renk='#A8703F')

    def cam(c):
        c.new_sub_path()
        c.move_to(-48, -106)
        c.line_to(48, -106)
        c.curve_to(48, -40, 8, -20, 8, 0)
        c.curve_to(8, 20, 48, 40, 48, 106)
        c.line_to(-48, 106)
        c.curve_to(-48, 40, -8, 20, -8, 0)
        c.curve_to(-8, -20, -48, -40, -48, -106)
        c.close_path()
    ctx.save()
    kirp(ctx, cam)
    ctx.set_source_rgba(0.85, 0.95, 1.0, 0.5)
    ctx.paint()
    # üst kum
    if kum > 0.01:
        ust = lerp(-4, -100, kum)
        ctx.rectangle(-50, ust, 100, -4 - ust)
        ctx.set_source_rgb(*hex2rgb('#F0C25A'))
        ctx.fill()
    # alt kum yığını
    alt = (1 - kum)
    if alt > 0.01:
        h = 96 * alt
        ctx.new_path()
        ctx.move_to(-50, 106)
        ctx.line_to(-50, 106 - h * 0.7)
        ctx.curve_to(-20, 106 - h, 20, 106 - h, 50, 106 - h * 0.7)
        ctx.line_to(50, 106)
        ctx.close_path()
        ctx.set_source_rgb(*hex2rgb('#E3AE45'))
        ctx.fill()
    # akan ince kum
    if 0.01 < kum < 0.999:
        ctx.rectangle(-2.5, -4, 5, 106 - 96 * alt + 4)
        ctx.set_source_rgb(*hex2rgb('#F0C25A'))
        ctx.fill()
    ctx.restore()
    ctx.new_path()
    cam(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(5)
    ctx.stroke()
    cizgi(ctx, [(-34, -90), (-30, -50)], kalin=5, renk='#FFFFFF')
    ctx.restore()


def duvar_saati(ctx, x, y, r=80, dakika=0.0, saat=10.0):
    boya(ctx, lambda c: elips(c, x, y, r, r), '#C0392B', boyut=r * 2)
    boya(ctx, lambda c: elips(c, x, y, r * 0.84, r * 0.84), '#FFFDF5',
         golge=False, kalin=4)
    for i in range(12):
        a = i * math.pi / 6
        cizgi(ctx, [(x + math.sin(a) * r * 0.7, y - math.cos(a) * r * 0.7),
                    (x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78)],
              kalin=4 if i % 3 else 7)
    a = dakika / 60 * 2 * math.pi
    cizgi(ctx, [(x, y), (x + math.sin(a) * r * 0.66, y - math.cos(a) * r * 0.66)],
          kalin=6)
    a = (saat % 12 + dakika / 60) / 12 * 2 * math.pi
    cizgi(ctx, [(x, y), (x + math.sin(a) * r * 0.45, y - math.cos(a) * r * 0.45)],
          kalin=9)
    dolgu(ctx, lambda c: elips(c, x, y, 8, 8), '#33261A')


def telefon(ctx, x, y, s=1.0, cal=0.0, t=0.0):
    """Duvar telefonu; cal > 0 iken sallanır, titreşim çizgileri çıkar."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.sin(t * 60) * 0.08 * cal)
    ctx.scale(s, s)
    boya(ctx, lambda c: c.rectangle(-55, -70, 110, 140), '#E74C3C', boyut=150)
    boya(ctx, lambda c: elips(c, 0, 10, 36, 36), '#F6E3C8', golge=False,
         kalin=4)
    for i in range(10):
        a = i * 2 * math.pi / 10
        dolgu(ctx, lambda c, a=a: elips(c, math.cos(a) * 24,
                                        10 + math.sin(a) * 24, 5, 5), '#8C6E4E')
    boya(ctx, lambda c: kapsul(c, -60, -78, 60, -78, 20, 20), '#C0392B',
         boyut=120)
    ctx.restore()
    if cal > 0:
        for k in (1, 2):
            for sx in (-1, 1):
                ctx.new_path()
                ctx.arc(x, y - 30, 80 + k * 22, -math.pi / 2 + sx * 0.5 - 0.3,
                        -math.pi / 2 + sx * 0.5 + 0.3)
                ctx.set_source_rgba(0.2, 0.11, 0.06, cal)
                ctx.set_line_width(5)
                ctx.stroke()


def tezgah(ctx, x1, x2, y, renk='#C08850', un=True):
    """Ön planda ahşap tezgah: üst yüzeyi y'de, aşağı kadrajın dışına uzanır."""
    boya(ctx, lambda c: c.rectangle(x1, y + 26, x2 - x1, 600), '#A9713E',
         boyut=400, gx=0, gy=-0.02)
    for xx in range(int(x1) + 60, int(x2), 140):
        cizgi(ctx, [(xx, y + 40), (xx, y + 600)], kalin=3, renk='#8A5A33',
              yumusak=False)
    boya(ctx, lambda c: c.rectangle(x1 - 15, y - 4, x2 - x1 + 30, 32), renk,
         golge=False, kalin=5)
    if un:
        rnd = random.Random(5)
        for _ in range(9):
            ux = rnd.uniform(x1 + 60, x2 - 60)
            dolgu(ctx, lambda c, ux=ux: elips(c, ux, y + 6, rnd.uniform(30, 70),
                                              7), '#FFFFFF', 0.7)


def tepsi(ctx, x, y, w=300, simitler='altin', n=3, r=52):
    boya(ctx, lambda c: c.rectangle(x - w / 2, y - 10, w, 20), '#7F8C8D',
         golge=False, kalin=4.5)
    if simitler:
        for i in range(n):
            sx = x - w / 2 + w * (i + 0.5) / n
            simit(ctx, sx, y - r * 0.35, r, simitler)


def cay_bardagi(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    boya(ctx, lambda c: elips(c, 0, 8, 34, 8), '#E9ECEF', golge=False, kalin=3)

    def bardak(c):
        c.new_sub_path()
        c.move_to(-18, -60)
        c.curve_to(-22, -40, -8, -28, -10, -16)
        c.curve_to(-14, -4, -16, 2, -14, 6)
        c.line_to(14, 6)
        c.curve_to(16, 2, 14, -4, 10, -16)
        c.curve_to(8, -28, 22, -40, 18, -60)
        c.close_path()
    ctx.save()
    kirp(ctx, bardak)
    ctx.rectangle(-30, -50, 60, 60)
    ctx.set_source_rgb(*hex2rgb('#B4321C'))
    ctx.fill()
    ctx.rectangle(-30, -70, 60, 20)
    ctx.set_source_rgba(1, 1, 1, 0.35)
    ctx.fill()
    ctx.restore()
    ctx.new_path()
    bardak(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.restore()


def masa(ctx, x, y, w=560, ortu='#F4E1C1'):
    """Bahçe masası (ön planda): üst yüzeyi y'de."""
    for sx in (-1, 1):
        boya(ctx, lambda c, sx=sx: c.rectangle(x + sx * (w / 2 - 50) - 14, y,
                                               28, 230), '#8A5A33', boyut=60)
    boya(ctx, lambda c: cokgen(c, [(x - w / 2, y), (x + w / 2, y),
                                   (x + w / 2 + 10, y + 90),
                                   (x - w / 2 - 10, y + 90)]), ortu,
         boyut=w)
    for i in range(-3, 4):
        cizgi(ctx, [(x + i * w / 8, y + 2), (x + i * w / 7.5, y + 88)],
              kalin=3, renk='#D9534F', yumusak=False)
    boya(ctx, lambda c: c.rectangle(x - w / 2 - 6, y - 10, w + 12, 16), ortu,
         golge=False, kalin=4.5)


def un_bulutu(ctx, x, y, f, boyut=1.0, tohum=1):
    """f: 0..1 patlamanın ilerleyişi."""
    if f <= 0 or f >= 1:
        return
    rnd = random.Random(tohum)
    for _ in range(16):
        a = rnd.uniform(-math.pi, 0)
        hiz = rnd.uniform(80, 220) * boyut
        r = rnd.uniform(22, 50) * boyut * (0.6 + f)
        px = x + math.cos(a) * hiz * f
        py = y + math.sin(a) * hiz * f * 0.8 - 40 * f
        elips(ctx, px, py, r, r * 0.9)
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - f) ** 0.7)
        ctx.fill()


def buhar(ctx, x, y, t, n=3, boyut=1.0, alfa=0.55):
    for i in range(n):
        f = ((t * 0.5 + i / n) % 1.0)
        px = x + math.sin(t * 2 + i * 2) * 14 * boyut + (i - n / 2) * 18 * boyut
        py = y - f * 120 * boyut
        r = (10 + f * 26) * boyut
        elips(ctx, px, py, r, r)
        ctx.set_source_rgba(1, 1, 1, alfa * (1 - f))
        ctx.fill()


def duman(ctx, x, y, f, boyut=1.0):
    if f <= 0 or f >= 1:
        return
    rnd = random.Random(9)
    for _ in range(12):
        a = rnd.uniform(-math.pi * 0.9, -math.pi * 0.1)
        h = rnd.uniform(60, 200) * boyut
        r = rnd.uniform(30, 60) * boyut * (0.5 + f)
        elips(ctx, x + math.cos(a) * h * f, y + math.sin(a) * h * f, r, r)
        ctx.set_source_rgba(0.35, 0.35, 0.38, 0.7 * (1 - f))
        ctx.fill()


def yildizlar(ctx, x, y, t, r=120, n=6, renk='#FFD93B', s=1.0):
    for i in range(n):
        a = i * 2 * math.pi / n + t * 1.5
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * 0.6
        k = (0.6 + 0.4 * math.sin(t * 8 + i)) * 16 * s
        ctx.new_path()
        for j in range(8):
            rr = k if j % 2 == 0 else k * 0.4
            aa = j * math.pi / 4
            ctx.line_to(px + math.cos(aa) * rr, py + math.sin(aa) * rr)
        ctx.close_path()
        ctx.set_source_rgb(*hex2rgb(renk))
        ctx.fill_preserve()
        ctx.set_source_rgb(*KONTUR)
        ctx.set_line_width(2.5)
        ctx.stroke()


def hayal_balonu(ctx, x, y, f, ic=None):
    """f: 0..1 açılma. ic(ctx, x, y, olcek) balonun içini çizer."""
    if f <= 0:
        return
    for i, (dx, dy, r) in enumerate(((-150, 160, 14), (-110, 115, 22))):
        if f > 0.2 + i * 0.15:
            boya(ctx, lambda c, dx=dx, dy=dy, r=r: elips(c, x + dx, y + dy, r, r),
                 '#FFFFFF', golge=False, kalin=4)
    s = max(0.0, min(1.0, (f - 0.45) / 0.55))
    if s <= 0:
        return
    s = s * s * (3 - 2 * s)

    def bulut(c):
        for dx, dy, r in ((-90, 0, 80), (0, -35, 95), (95, 0, 80),
                          (50, 50, 70), (-50, 50, 70)):
            c.new_sub_path()
            c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    # kontur: önce kalın koyu, sonra beyaz dolgu (birleşik siluet)
    ctx.new_path()
    bulut(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.new_path()
    bulut(ctx)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    if ic:
        ic(ctx, x, y, s)


def ampuller(ctx, x1, x2, y, t, sarkma=60):
    """Akşam doğum günü süsleri: sarkan ip üzerinde renkli ampuller ve bayraklar."""
    renkler = ['#FFD93B', '#FF6B6B', '#6BCBFF', '#9BE36B', '#FFA94D']
    n = 14
    pts = []
    for i in range(n + 1):
        f = i / n
        pts.append((lerp(x1, x2, f), y + math.sin(f * math.pi) * sarkma))
    cizgi(ctx, pts, kalin=3, renk='#3B2A1A')
    for i, (px, py) in enumerate(pts[1:-1]):
        if i % 2 == 0:
            parla = 0.6 + 0.4 * math.sin(t * 5 + i * 1.7)
            elips(ctx, px, py + 18, 22, 22)
            ctx.set_source_rgba(*hex2rgb(renkler[i % 5]), 0.35 * parla)
            ctx.fill()
            boya(ctx, lambda c, px=px, py=py: elips(c, px, py + 16, 9, 12),
                 renkler[i % 5], golge=False, kalin=3)
        else:
            boya(ctx, lambda c, px=px, py=py: cokgen(c, [(px - 18, py),
                                                         (px + 18, py),
                                                         (px, py + 40)]),
                 renkler[(i + 2) % 5], golge=False, kalin=3)


def domates_dali(ctx, x, y, s=1.0, kirmizilik=(0.0, 0.5, 1.0)):
    """Dede'nin gösterdiği domatesler: yeşilden kırmızıya üç domates."""
    cizgi(ctx, [(x, y + 160 * s), (x, y - 120 * s)], kalin=7 * s,
          renk='#6B8E3A')
    for i, k in enumerate(kirmizilik):
        dx = (-1) ** i * 50 * s
        dy = (-60 + i * 70) * s
        renk = tuple(lerp(a, b, k) for a, b in zip(hex2rgb('#7DBA45'),
                                                   hex2rgb('#E2402F')))
        boya(ctx, lambda c, dx=dx, dy=dy: elips(c, x + dx, y + dy, 38 * s,
                                                34 * s), renk, boyut=70 * s,
             kalin=4)
        dolgu(ctx, lambda c, dx=dx, dy=dy: elips(c, x + dx, y + dy - 30 * s,
                                                 14 * s, 7 * s), '#3E7A2A')


def sulama_kabi(ctx, x, y, aci=0.0, t=0.0, akit=0.0):
    """El (x, y) sapı tutar. akit > 0 iken emzikten su damlar."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(aci)
    boya(ctx, lambda c: c.rectangle(10, 20, 110, 90), '#3FA86B', boyut=120)
    boya(ctx, lambda c: cokgen(c, [(115, 50), (200, 0), (210, 12), (120, 78)]),
         '#3FA86B', boyut=80)
    cizgi(ctx, [(20, 30), (0, -10), (60, -25), (110, 25)], kalin=14)
    cizgi(ctx, [(20, 30), (0, -10), (60, -25), (110, 25)], kalin=7,
          renk='#3FA86B')
    ux, uy = ctx.user_to_device(205, 6)
    ctx.restore()
    if akit > 0:
        ux, uy = ctx.device_to_user(ux, uy)
        for i in range(10):
            f = ((t * 1.8 + i / 10) % 1.0)
            px = ux + 40 * f + math.sin(i * 3) * 6
            py = uy + 160 * f * f + 10 * f
            elips(ctx, px, py, 5, 7)
            ctx.set_source_rgba(0.45, 0.75, 1.0, 0.9 * akit)
            ctx.fill()


def konfeti(ctx, t, bas, x1=0, x2=1920, n=70, tohum=4):
    if t < bas:
        return
    rnd = random.Random(tohum)
    renkler = ['#FF6B6B', '#FFD93B', '#6BCBFF', '#9BE36B', '#C77DFF', '#FFA94D']
    for i in range(n):
        x0 = rnd.uniform(x1, x2)
        hiz = rnd.uniform(180, 380)
        gec = rnd.uniform(0, 0.6)
        tt = t - bas - gec
        if tt < 0:
            continue
        y = -40 + hiz * tt
        if y > 1150:
            continue
        x = x0 + math.sin(tt * 3 + i) * 40
        a = tt * rnd.uniform(3, 8)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(a)
        ctx.rectangle(-8, -5, 16, 10)
        ctx.set_source_rgb(*hex2rgb(renkler[i % len(renkler)]))
        ctx.fill()
        ctx.restore()


def kuslar(ctx, t, x0, y0, hiz=160, n=3):
    for i in range(n):
        x = x0 + hiz * t + i * 70
        y = y0 + math.sin(t * 2 + i) * 12 + i * 25
        k = math.sin(t * 14 + i) * 14
        cizgi(ctx, [(x - 22, y - k), (x - 8, y - 4), (x, y + 2), (x + 8, y - 4),
                    (x + 22, y - k)], kalin=4)


def cakil(ctx, x, y, r=14):
    boya(ctx, lambda c: elips(c, x, y, r, r * 0.75), '#9AA0A6', golge=True,
         kalin=3.5, boyut=r * 2)


GOKKUSAGI = ['#FF4F6D', '#FFB627', '#3EC1F3', '#7BD94A', '#B66DFF', '#FF8A3D']


def buyuk_harf(m):
    """Türkçe büyük harf (i -> İ, ı -> I)."""
    return m.replace('i', 'İ').replace('ı', 'I').upper()


def yazi(ctx, metin, x, y, boyut=120, renk='#FFD93B', kontur='#3B2314',
         kalin=None, agirlik='Luckiest Guy', olcek=1.0, aci=0.0, hiza='orta',
         renkli=False, t=None, beyaz=None):
    """Çizgi film yazısı: koyu dış kenar, beyaz iç kenar, dolgu.

    renkli=True: her harf ayrı renk (gökkuşağı). t verilirse harfler hafifçe zıplar.
    Luckiest Guy yalnız büyük harf olduğundan metin Türkçe kurallarla büyütülür.
    """
    import cairo
    if agirlik == 'Luckiest Guy':
        metin = buyuk_harf(metin)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(aci)
    ctx.scale(olcek, olcek)
    ctx.select_font_face(agirlik, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(boyut)
    xb, yb, w, h, xa, ya = ctx.text_extents(metin)
    ox = {'orta': -w / 2 - xb, 'sol': -xb, 'sag': -w - xb}[hiza]
    taban = -yb - h / 2
    harfler, cx = [], ox
    for k, ch in enumerate(metin):
        dy = 0.0
        if t is not None and ch.strip():
            dy = -abs(math.sin(t * 5 + k * 0.55)) * boyut * 0.07
        harfler.append((ch, cx, taban + dy, k))
        cx += ctx.text_extents(ch)[4]
    if beyaz is None:
        beyaz = boyut >= 100          # küçük yazıda beyaz iç kenar okunmayı bozar
    kalin = kalin or boyut * (0.16 if beyaz else 0.22)

    def yol_(ch, hx, hy):
        ctx.new_path()
        ctx.move_to(hx, hy)
        ctx.text_path(ch)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # 1) koyu dış kenar  2) beyaz iç kenar  3) dolgu (üst üste binmesin diye ayrı geçişler)
    for ch, hx, hy, k in harfler:
        yol_(ch, hx, hy)
        ctx.set_source_rgb(*hex2rgb(kontur))
        ctx.set_line_width(kalin * (1.7 if beyaz else 1.0))
        ctx.stroke()
    if beyaz:
        for ch, hx, hy, k in harfler:
            yol_(ch, hx, hy)
            ctx.set_source_rgb(1, 1, 1)
            ctx.set_line_width(kalin * 0.75)
            ctx.stroke()
    n = 0
    for ch, hx, hy, k in harfler:
        yol_(ch, hx, hy)
        r = renk
        if renkli and ch.strip():
            r = GOKKUSAGI[n % len(GOKKUSAGI)]
            n += 1
        ctx.set_source_rgb(*hex2rgb(r))
        ctx.fill()
    ctx.restore()


def malzeme(ctx, ad, x, y, s=1.0, parla=0.0):
    """Simit malzemeleri: un çuvalı, su sürahisi, tuz kabı, maya kavanozu."""
    ctx.save()
    ctx.translate(x, y - parla * 30)
    ctx.scale(s * (1 + parla * 0.25), s * (1 + parla * 0.25))
    if parla > 0:
        elips(ctx, 0, -50, 90, 90)
        ctx.set_source_rgba(1, 0.95, 0.5, 0.45 * parla)
        ctx.fill()
    if ad == 'un':
        boya(ctx, lambda c: yol(c, [(-50, 0), (-55, -80), (-35, -110), (35, -110),
                                    (55, -80), (50, 0)]), '#EFE4CF', boyut=110)
        cizgi(ctx, [(-30, -100), (0, -88), (30, -100)], kalin=4)
        yazi(ctx, 'UN', 0, -50, 34, renk='#C0392B', kontur='#FFFFFF', kalin=4)
    elif ad == 'su':
        boya(ctx, lambda c: yol(c, [(-38, 0), (-42, -70), (-25, -100), (25, -100),
                                    (42, -70), (38, 0)]), '#BFE6F7', boyut=90)
        dolgu(ctx, lambda c: c.rectangle(-36, -55, 72, 52), '#6FC3EA', 0.8)
        cizgi(ctx, [(38, -80), (62, -70), (60, -30), (40, -25)], kalin=7)
    elif ad == 'tuz':
        boya(ctx, lambda c: c.rectangle(-28, -80, 56, 80), '#FFFFFF', boyut=80)
        boya(ctx, lambda c: c.rectangle(-30, -100, 60, 24), '#95A5A6',
             golge=False, kalin=4)
        for i in range(-1, 2):
            dolgu(ctx, lambda c, i=i: elips(c, i * 14, -88, 3.5, 3.5), '#333333')
        yazi(ctx, 'TUZ', 0, -40, 22, renk='#2C3E50', kontur='#FFFFFF', kalin=3)
    elif ad == 'maya':
        boya(ctx, lambda c: c.rectangle(-34, -80, 68, 80), '#F7DC6F', boyut=80)
        boya(ctx, lambda c: c.rectangle(-38, -98, 76, 22), '#D35400',
             golge=False, kalin=4)
        yazi(ctx, 'MAYA', 0, -40, 20, renk='#7E5109', kontur='#FFFFFF', kalin=3)
    ctx.restore()
