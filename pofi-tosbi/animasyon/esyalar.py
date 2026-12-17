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
    if abs(olcek) < 1e-3:
        return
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


# ================================================================ 2. bölüm eşyaları

def _don(ctx, x, y, s, aci):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(aci)
    ctx.scale(s, s)


def kopuk_sisesi(ctx, x, y, s=1.0, aci=0.0, kapak=0.0, bas=0.0, parla=0.0, doluluk=1.0):
    """Pembe 'KÖPÜK' şişesi (taban ortası x, y). kapak: 0..1 kapak açılır,
    bas: pompa basılması 0..1, doluluk: içindeki sıvı."""
    _don(ctx, x, y, s, aci)
    if parla > 0:
        for i in range(10):
            a = i * math.pi / 5
            cizgi(ctx, [(math.cos(a) * 90, -80 + math.sin(a) * 90),
                        (math.cos(a) * (120 + 20 * parla), -80 + math.sin(a) * (120 + 20 * parla))],
                  kalin=8, renk='#FFE94D')
        elips(ctx, 0, -80, 95, 95)
        ctx.set_source_rgba(1, 0.97, 0.6, 0.5 * parla)
        ctx.fill()

    def govde(c):
        yol(c, [(-48, 0), (-54, -90), (-40, -140), (40, -140), (54, -90), (48, 0)])
    boya(ctx, govde, '#FF7BB8', boyut=150)
    ctx.save()
    kirp(ctx, govde)
    h = 140 * max(0.0, min(1.0, doluluk))
    ctx.rectangle(-60, -h, 120, h)
    ctx.set_source_rgba(*hex2rgb('#FF4FA0'), 0.55)
    ctx.fill()
    ctx.restore()
    boya(ctx, lambda c: yol(c, [(-38, -45), (38, -45), (40, -100), (-40, -100)]),
         '#FFFFFF', golge=False, kalin=4)
    yazi(ctx, 'KÖPÜK', 0, -72, 21, renk='#FF3D8F', kontur='#FFFFFF', kalin=4, beyaz=False)
    for bx, by, r in ((-22, -120, 8), (15, -128, 6), (28, -112, 5)):
        boya(ctx, lambda c, bx=bx, by=by, r=r: elips(c, bx, by, r, r), '#FFFFFF',
             golge=False, kalin=3)
    # boyun + pompa (kapak açılınca yana yatar)
    boya(ctx, lambda c: c.rectangle(-18, -162, 36, 24), '#FFFFFF', golge=False, kalin=5)
    ctx.save()
    ctx.translate(20, -162)
    ctx.rotate(-1.9 * kapak)
    ctx.translate(-20, 162 + 50 * kapak)
    d = -14 * bas
    boya(ctx, lambda c: c.rectangle(-8, -205 - d, 16, 45), '#FFFFFF', golge=False, kalin=4.5)
    boya(ctx, lambda c: yol(c, [(-14, -212 - d), (52, -212 - d), (56, -198 - d),
                                (-14, -196 - d)]), '#FFFFFF', golge=False, kalin=4.5)
    ctx.restore()
    ctx.restore()


def ordek(ctx, x, y, s=1.0, aci=0.0, t=0.0):
    """Sarı plastik ördek (taban ortası)."""
    _don(ctx, x, y, s, aci)
    boya(ctx, lambda c: yol(c, [(-70, -20), (-80, -60), (-40, -85), (40, -80),
                                (80, -55), (70, -15), (0, 0)]), '#FFD23F', boyut=160)
    boya(ctx, lambda c: elips(c, 30, -110, 42, 40), '#FFD23F', boyut=90)
    boya(ctx, lambda c: yol(c, [(62, -112), (100, -108), (102, -96), (64, -92)]),
         '#FF8A3D', golge=False, kalin=4)
    boya(ctx, lambda c: elips(c, 38, -122, 9, 11), '#FFFFFF', golge=False, kalin=3)
    dolgu(ctx, lambda c: elips(c, 41, -121, 5, 6), '#2A1A14')
    cizgi(ctx, [(-40, -55), (0, -40), (30, -58)], kalin=5, renk='#E8A400')
    ctx.restore()


def havlu_yigini(ctx, x, y, s=1.0, aci=0.0):
    _don(ctx, x, y, s, aci)
    for i, r in enumerate(('#3EC1F3', '#FF9AC8', '#FFD23F')):
        yy = -i * 42
        boya(ctx, lambda c, yy=yy: yol(c, [(-95, yy), (95, yy), (100, yy - 40),
                                           (-100, yy - 40)]), r, boyut=200)
        cizgi(ctx, [(-90, yy - 12), (90, yy - 12)], kalin=3, renk='#FFFFFF')
    ctx.restore()


def havlu_sarili(ctx, x, y, w, h, renk='#FF9AC8'):
    """Karakterin üstüne sarılan havlu (alt orta x, y)."""
    boya(ctx, lambda c: yol(c, [(x - w / 2, y), (x - w / 2 - 10, y - h * 0.6),
                                (x - w * 0.35, y - h), (x + w * 0.35, y - h),
                                (x + w / 2 + 10, y - h * 0.6), (x + w / 2, y)]),
         renk, boyut=w)
    for k in (0.3, 0.55):
        cizgi(ctx, [(x - w / 2 + 10, y - h * k), (x + w / 2 - 10, y - h * k)],
              kalin=4, renk='#FFFFFF')
    cizgi(ctx, [(x + w * 0.1, y - h + 10), (x - w * 0.15, y - 10)], kalin=5,
          renk=KONTUR)


def fon(ctx, x, y, s=1.0, aci=0.0, acik=0.0, t=0.0):
    """Fön makinesi (tutma yeri x, y); ağzı sağa bakar."""
    _don(ctx, x, y, s, aci)
    if acik > 0:
        for i in range(4):
            f = (t * 2.5 + i / 4) % 1
            yy = -75 + (i - 1.5) * 22
            ctx.save()
            ctx.translate(150 + f * 240, yy)
            cizgi(ctx, [(0, 0), (40, -10 * math.sin(t * 12 + i)), (80, 0)],
                  kalin=6, renk='#FFFFFF')
            ctx.restore()
    boya(ctx, lambda c: kapsul(c, -10, 0, 0, -60, 22, 24), '#B66DFF', boyut=80)
    boya(ctx, lambda c: yol(c, [(-60, -40), (110, -45), (150, -60), (150, -100),
                                (110, -110), (-60, -115), (-75, -78)]),
         '#B66DFF', boyut=200)
    boya(ctx, lambda c: elips(c, 150, -80, 14, 28), '#7A3FBF', golge=False, kalin=4)
    boya(ctx, lambda c: c.rectangle(-8, -48, 18, 18), '#FFD23F', golge=False, kalin=3)
    ctx.restore()


def kova(ctx, x, y, s=1.0, kopuk_=0.0, aci=0.0, t=0.0):
    _don(ctx, x, y, s, aci)
    cizgi(ctx, [(-62, -110), (0, -175), (62, -110)], kalin=8)
    boya(ctx, lambda c: yol(c, [(-50, 0), (50, 0), (68, -115), (-68, -115)]),
         '#3EC1F3', boyut=140)
    cizgi(ctx, [(-60, -80), (60, -80)], kalin=4, renk='#1E8FC6', yumusak=False)
    if kopuk_ > 0:
        import kopuk as _k
        _k.tepe_ciz(ctx, 0, -110, 150, 70 * kopuk_, t, tohum=9, r=22, kalin=5)
    ctx.restore()


def paspas(ctx, x, y, s=1.0, aci=0.0):
    """Paspas (sap ortası x, y)."""
    _don(ctx, x, y, s, aci)
    cizgi(ctx, [(0, -260), (0, 140)], kalin=16)
    cizgi(ctx, [(0, -260), (0, 140)], kalin=9, renk='#C98B4B')
    for i in range(-5, 6):
        cizgi(ctx, [(i * 8, 140), (i * 13, 215)], kalin=14)
        cizgi(ctx, [(i * 8, 140), (i * 13, 215)], kalin=7, renk='#E6EEF5')
    boya(ctx, lambda c: c.rectangle(-30, 125, 60, 24), '#FF8A3D', golge=False, kalin=4)
    ctx.restore()


def gazete(ctx, x, y, s=1.0, aci=0.0, kat=1.0):
    """Açık gazete (orta x, y)."""
    _don(ctx, x, y, s, aci)
    boya(ctx, lambda c: c.rectangle(-170, -120, 340, 240), '#F4F1E8', boyut=300)
    cizgi(ctx, [(0, -120), (0, 120)], kalin=4, renk='#B9B3A3', yumusak=False)
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: c.rectangle(sx * 95 - 65, -100, 130, 26), '#6A6A6A')
        for k in range(6):
            dolgu(ctx, lambda c, sx=sx, k=k: c.rectangle(sx * 95 - 65, -55 + k * 26,
                                                          130 - (k % 3) * 18, 8), '#A5A5A5')
    ctx.restore()


def koltuk(ctx, x, y, s=1.0, aci=0.0, arka=True, on=True):
    """Dede'nin berjer koltuğu (taban ortası). arka/on: karakterin arkası ve önü
    ayrı çizilebilsin diye."""
    _don(ctx, x, y, s, aci)
    if arka:
        boya(ctx, lambda c: yol(c, [(-150, -170), (-155, -380), (-100, -440),
                                    (100, -440), (155, -380), (150, -170)]),
             '#2FA89C', boyut=320)
        for bx in (-60, 0, 60):
            dolgu(ctx, lambda c, bx=bx: elips(c, bx, -360, 8, 8), '#1E7A70')
    if on:
        for fx in (-125, 125):
            boya(ctx, lambda c, fx=fx: c.rectangle(fx - 12, -40, 24, 40), '#8A5A33',
                 golge=False, kalin=4)
        boya(ctx, lambda c: yol(c, [(-170, -40), (170, -40), (175, -150), (-175, -150)]),
             '#2FA89C', boyut=340)
        for sx in (-1, 1):
            boya(ctx, lambda c, sx=sx: yol(c, [(sx * 145, -40), (sx * 200, -45),
                                               (sx * 215, -230), (sx * 170, -250),
                                               (sx * 140, -200)]), '#38BBAE', boyut=200)
    ctx.restore()


def semsiye(ctx, x, y, s=1.0, aci=0.0, acik=1.0):
    """Kırmızı şemsiye; (x, y) sapın tutulan yeri. acik: 1 açık, 0 kapalı."""
    _don(ctx, x, y, s, aci)
    cizgi(ctx, [(0, 30), (0, -260)], kalin=12)
    cizgi(ctx, [(0, 30), (0, -260)], kalin=6, renk='#8A5A33')
    cizgi(ctx, [(0, 30), (0, 55), (-22, 60), (-28, 40)], kalin=10)
    w = lerp(38, 230, acik)
    h = lerp(220, 120, acik)
    boya(ctx, lambda c: yol(c, [(-w, -260 + h * 0.25), (-w * 0.6, -260 - h * 0.6),
                                (0, -260 - h), (w * 0.6, -260 - h * 0.6),
                                (w, -260 + h * 0.25), (0, -260 + h * 0.05 * acik)]),
         '#E8343A', boyut=2 * w)
    for k in (-0.5, 0.5):
        cizgi(ctx, [(0, -260 - h), (w * k, -260 + h * 0.15)], kalin=4, renk='#B0202A')
    for xx in (-w * 0.75, 0, w * 0.75):
        dolgu(ctx, lambda c, xx=xx: elips(c, xx, -260 - h * 0.45, 14 * acik + 4, 14 * acik + 4),
              '#FFFFFF', 0.9)
    ctx.restore()


def birikinti(ctx, x, y, w=520, h=90, t=0.0, camur=1.0, halka=None):
    """Su birikintisi / çamur gölü (orta x, y). halka: (t0) zıplama dalgaları."""
    renk = '#8A5A33' if camur > 0.5 else '#6FB7E0'
    boya(ctx, lambda c: yol(c, [(x - w / 2, y), (x - w * 0.42, y - h * 0.5),
                                (x - w * 0.1, y - h * 0.58), (x + w * 0.3, y - h * 0.5),
                                (x + w / 2, y - h * 0.1), (x + w * 0.4, y + h * 0.45),
                                (x, y + h * 0.5), (x - w * 0.38, y + h * 0.42)]),
         renk, golge=False, kalin=6)
    dolgu(ctx, lambda c: elips(c, x - w * 0.12, y - h * 0.12, w * 0.3, h * 0.18),
          '#B07A47' if camur > 0.5 else '#BFE6FA', 0.9)
    for k in range(3):
        xx = x - w * 0.25 + k * w * 0.22
        cizgi(ctx, [(xx, y - h * 0.15), (xx + 40, y - h * 0.18)], kalin=4,
              renk='#E8D2B0' if camur > 0.5 else '#FFFFFF')
    if halka is not None:
        d = t - halka
        for k in range(3):
            f = d * 1.2 - k * 0.25
            if 0 < f < 1:
                ctx.new_path()
                elips(ctx, x, y, w * 0.15 + f * w * 0.35, h * 0.12 + f * h * 0.35)
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - f))
                ctx.set_line_width(5)
                ctx.stroke()


def camur_sicrama(ctx, x, y, f, boyut=1.0, tohum=3, renk='#7A4A26'):
    """Patlayıp düşen çamur damlaları. f: 0..1."""
    if f <= 0 or f >= 1:
        return
    rnd = random.Random(tohum)
    for _ in range(16):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = rnd.uniform(250, 520) * boyut
        r = rnd.uniform(10, 24) * boyut
        dx = math.cos(a) * v * f
        dy = math.sin(a) * v * f + 700 * f * f * boyut
        boya(ctx, lambda c, dx=dx, dy=dy, r=r: elips(c, x + dx, y + dy, r, r * 0.85),
             renk, golge=False, kalin=4)


def camur_lekesi(ctx, x, y, r=40, tohum=1, alfa=1.0):
    rnd = random.Random(tohum)
    ctx.new_path()
    for i in range(7):
        a = i * 2 * math.pi / 7
        rr = r * rnd.uniform(0.35, 0.6)
        elips(ctx, x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, rr, rr)
    elips(ctx, x, y, r * 0.7, r * 0.7)
    ctx.set_source_rgba(0.42, 0.26, 0.13, alfa)
    ctx.fill()


def gokkusagi(ctx, cx, cy, r, f=1.0):
    """Gökkuşağı yayı (f: 0..1 soldan sağa belirir)."""
    if f <= 0:
        return
    renkler = ['#FF4F6D', '#FF8A3D', '#FFD23F', '#7BD94A', '#3EC1F3', '#B66DFF']
    for i, rk in enumerate(renkler):
        ctx.new_path()
        ctx.arc(cx, cy, r - i * 28, math.pi, math.pi + math.pi * f)
        ctx.set_source_rgba(*hex2rgb(rk), 0.85)
        ctx.set_line_width(28)
        ctx.stroke()


def yagmur(ctx, t, yogun=1.0, tohum=2, x1=-100, x2=2020, y1=-60, y2=1100):
    if yogun <= 0:
        return
    rnd = random.Random(tohum)
    n = int(80 * yogun)
    for i in range(n):
        x = rnd.uniform(x1, x2)
        faz = rnd.uniform(0, 1)
        hiz = rnd.uniform(0.9, 1.3)
        y = y1 + ((t * hiz * 1.6 + faz) % 1) * (y2 - y1)
        cizgi(ctx, [(x, y), (x - 8, y + 40)], kalin=4, renk='#9FD3F5')


def damla(ctx, x, y, r=14, alfa=1.0):
    ctx.new_path()
    ctx.move_to(x, y - r * 1.8)
    ctx.curve_to(x + r, y - r * 0.4, x + r, y + r, x, y + r)
    ctx.curve_to(x - r, y + r, x - r, y - r * 0.4, x, y - r * 1.8)
    ctx.set_source_rgba(0.45, 0.75, 1.0, 0.95 * alfa)
    ctx.fill_preserve()
    ctx.set_source_rgba(*KONTUR, alfa)
    ctx.set_line_width(3.5)
    ctx.stroke()


def sepet(ctx, x, y, s=1.0, t=0.0, yuru=0.0, aci=0.0):
    """Ters çevrilmiş hasır çamaşır sepeti; altından iki yeşil ayak."""
    _don(ctx, x, y, s, aci)
    if yuru > 0:
        for i, sx in enumerate((-60, 60)):
            kalk = max(0.0, math.sin(t * 18 + i * math.pi)) * 18 * yuru
            boya(ctx, lambda c, sx=sx, k=kalk: elips(c, sx, -12 - k, 38, 20),
                 '#8BC34F', boyut=70)
    sx_ = 1 + 0.03 * math.sin(t * 18) * yuru
    ctx.translate(0, -30 * min(1.0, yuru * 3))

    def govde(c):
        yol(c, [(-150 * sx_, -20), (-125, -300), (125, -300), (150 * sx_, -20)])
    boya(ctx, govde, '#E2B46B', boyut=300)
    ctx.save()
    kirp(ctx, govde)
    for yy in range(-290, -10, 32):
        for xx in range(-160, 160, 40):
            o = 20 if (yy // 32) % 2 else 0
            boya(ctx, lambda c, xx=xx, yy=yy, o=o: elips(c, xx + o, yy, 18, 10),
                 '#C99448', golge=False, kalin=2.5)
    ctx.restore()
    boya(ctx, lambda c: c.rectangle(-158, -38, 316, 26), '#B98039', golge=False, kalin=5)
    for sx in (-1, 1):
        boya(ctx, lambda c, sx=sx: elips(c, sx * 100, -250, 28, 14), '#2A1A14',
             golge=False, kalin=4)
    ctx.restore()


def saksi(ctx, x, y, s=1.0, aci=0.0, cicek=True, renk='#C4683E', cicek_dy=0.0,
          cicek_aci=0.0):
    """Sardunyalı saksı (taban ortası)."""
    _don(ctx, x, y, s, aci)
    if cicek:
        ctx.save()
        ctx.translate(0, -110 + cicek_dy)
        ctx.rotate(cicek_aci)
        for cx, cy in ((-45, -10), (0, -40), (45, -10), (-20, 10), (25, 10)):
            boya(ctx, lambda c, cx=cx, cy=cy: elips(c, cx, cy, 40, 32), '#4F9A3A',
                 boyut=70, kalin=3.5)
        for cx, cy in ((-35, -40), (10, -70), (45, -35), (-5, -15)):
            for k in range(5):
                a = k * 2 * math.pi / 5
                dolgu(ctx, lambda c, cx=cx, cy=cy, a=a: elips(c, cx + 10 * math.cos(a),
                                                              cy + 10 * math.sin(a), 10, 10),
                      '#E23A4A')
        ctx.restore()
    boya(ctx, lambda c: yol(c, [(-60, -120), (60, -120), (45, 0), (-45, 0)]),
         renk, boyut=130)
    boya(ctx, lambda c: c.rectangle(-68, -132, 136, 26), renk, golge=False, kalin=5)
    ctx.restore()


def domates(ctx, x, y, r=40, aci=0.0):
    _don(ctx, x, y, 1.0, aci)
    boya(ctx, lambda c: elips(c, 0, 0, r, r * 0.88), '#E2402F', boyut=2 * r)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.5
        cizgi(ctx, [(0, -r * 0.8), (math.cos(a) * r * 0.5, -r * 0.8 + math.sin(a) * r * 0.25 + 6)],
              kalin=6, renk='#3E8A2A')
    dolgu(ctx, lambda c: elips(c, -r * 0.35, -r * 0.3, r * 0.2, r * 0.13), '#FFFFFF', 0.7)
    ctx.restore()


def corap(ctx, x, y, s=1.0, aci=0.0):
    """Çizgili çorap (bilek ortası x, y), aşağı ve yana sarkar."""
    _don(ctx, x, y, s, aci)

    def sek(c):
        yol(c, [(-50, -20), (60, -30), (70, 60), (140, 110), (150, 160),
                (80, 170), (10, 110), (-40, 60)])
    boya(ctx, sek, '#FFFFFF', boyut=200)
    ctx.save()
    kirp(ctx, sek)
    for k in range(6):
        cizgi(ctx, [(-80, -10 + k * 32), (180, 20 + k * 32)], kalin=14,
              renk=['#FF4F6D', '#3EC1F3'][k % 2])
    ctx.restore()
    ctx.new_path()
    sek(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.restore()


def simit_poseti(ctx, x, y, s=1.0, aci=0.0):
    """Kağıt simit poşeti (alt orta), üstünden simitler görünür."""
    _don(ctx, x, y, s, aci)
    simit(ctx, -25, -150, 42, 'altin', aci=0.3)
    simit(ctx, 25, -160, 42, 'altin', aci=-0.2)
    boya(ctx, lambda c: yol(c, [(-75, 0), (75, 0), (80, -150), (-80, -150)]),
         '#E8C48A', boyut=160)
    cizgi(ctx, [(-80, -150), (-60, -140), (-40, -150), (-20, -140), (0, -150),
                (20, -140), (40, -150), (60, -140), (80, -150)], kalin=4)
    yazi(ctx, 'FIRIN', 0, -70, 26, renk='#C0392B', kontur='#FFFFFF', kalin=4, beyaz=False)
    ctx.restore()


def simge(ctx, ad, x, y, s=1.0, parla=0.0):
    """Şarkıdaki yıkanma simgeleri: el, kulak, kuyruk, kabuk, ayak (rozet içinde)."""
    _don(ctx, x, y, s * (1 + 0.25 * parla), 0)
    renk = {'el': '#FF8A3D', 'kulak': '#FF4F6D', 'kuyruk': '#B66DFF',
            'kabuk': '#7BD94A', 'ayak': '#3EC1F3'}[ad]
    if parla > 0:
        for i in range(12):
            a = i * math.pi / 6
            cizgi(ctx, [(math.cos(a) * 95, math.sin(a) * 95),
                        (math.cos(a) * 125, math.sin(a) * 125)], kalin=8, renk='#FFE94D')
    boya(ctx, lambda c: elips(c, 0, 0, 82, 82), renk, boyut=170)
    boya(ctx, lambda c: elips(c, 0, 0, 64, 64), '#FFFFFF', golge=False, kalin=4)
    if ad == 'el':
        boya(ctx, lambda c: yol(c, [(-30, 40), (-34, -5), (-30, -38), (-18, -40),
                                    (-12, -12), (-8, -48), (6, -48), (8, -12),
                                    (14, -42), (26, -40), (26, -5), (44, -22),
                                    (52, -10), (28, 40)]), '#EC7A2C', boyut=90, kalin=4.5)
    elif ad == 'kulak':
        boya(ctx, lambda c: yol(c, [(-34, 38), (-30, -30), (0, -50), (34, -30), (30, 38)]),
             '#F7E6C4', boyut=90, kalin=4.5)
        dolgu(ctx, lambda c: yol(c, [(-16, 25), (-14, -18), (0, -30), (14, -18), (14, 25)]),
              '#8E3A18')
    elif ad == 'kuyruk':
        def kk(c):
            yol(c, [(-40, 30), (-30, -20), (0, -45), (35, -30), (40, 0), (5, 35)])
        boya(ctx, kk, '#EC7A2C', boyut=90, kalin=4.5)
        ctx.save()
        kirp(ctx, kk)
        for k in (-12, 14):
            cizgi(ctx, [(k - 30, -50), (k + 20, 45)], kalin=12, renk='#7A3317')
        ctx.restore()
    elif ad == 'kabuk':
        boya(ctx, lambda c: yol(c, [(-48, 25), (-38, -20), (0, -42), (38, -20), (48, 25)]),
             '#8C5A2E', boyut=90, kalin=4.5)
        for cx in (-20, 20):
            cizgi(ctx, [(cx - 12, 0), (cx, -16), (cx + 12, 0), (cx, 14), (cx - 12, 0)],
                  kalin=3, renk='#C9955C', yumusak=False)
    elif ad == 'ayak':
        boya(ctx, lambda c: elips(c, 0, 12, 30, 34), '#8BC34F', boyut=70, kalin=4.5)
        for k, (dx, dy) in enumerate(((-26, -30), (-8, -40), (12, -40), (28, -30))):
            boya(ctx, lambda c, dx=dx, dy=dy: elips(c, dx, dy, 10, 11), '#8BC34F',
                 golge=False, kalin=4)
    ctx.restore()


def kopuk_kardan_adam(ctx, x, y, s=1.0, t=0.0, burun=True):
    import kopuk as _k
    _don(ctx, x, y, s, 0)
    _k.daireler(ctx, _k.tepe(0, 0, 230, 170, t, tohum=21, r=40), kalin=6)
    _k.daireler(ctx, _k.tepe(0, -150, 160, 140, t, tohum=22, r=34), kalin=6)
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: elips(c, sx * 24, -230, 9, 11), '#2A1A14')
    cizgi(ctx, [(-22, -188), (0, -180), (22, -188)], kalin=5)
    if burun:
        domates(ctx, 0, -205, 18)
    ctx.restore()


def bes_cak(ctx, x, y, f):
    """Çak beşlik patlaması: yıldız ve çizgiler."""
    if f <= 0 or f >= 1:
        return
    for i in range(10):
        a = i * math.pi / 5
        r1, r2 = 30 + 80 * f, 60 + 130 * f
        cizgi(ctx, [(x + math.cos(a) * r1, y + math.sin(a) * r1),
                    (x + math.cos(a) * r2, y + math.sin(a) * r2)],
              kalin=10 * (1 - f) + 2, renk='#FFE94D')
