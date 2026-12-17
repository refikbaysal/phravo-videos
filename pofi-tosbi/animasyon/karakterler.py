"""Pofi, Tosbi ve aile: kodla çizilen 2B kukla karakterler.

Her karakter ayaklarının ortası (0, 0) olacak şekilde çizilir; y yukarı
doğru eksidir. Poz bir sözlükle verilir; eksik anahtarlar varsayılan alır.
Fonksiyonlar ellerin cihaz koordinatlarını döndürür: {'sol': (x, y), 'sag': (x, y)}.
"sol" ve "sag" ekrana göredir (yon=1 iken).

Poz anahtarları:
  bob, nefes, egim, bas_egim, yuz (-1..1), bak (x, y), kirp, kas (-1..1),
  agiz, agiz_gen, gulum (-1..1, eksi = somurtma), mutlu (0..1 kapalı mutlu göz),
  yas (0..1 gözyaşı), un (0..1 una bulanma), kulak (0..1 kulak düşmesi),
  kol_sol, kol_sag: (omuz açısı, dirsek açısı) radyan, 0 = aşağı sarkık
  sol_hedef, sag_hedef: el hedefi (yerel koordinat) verilirse açıların yerine geçer
  yuru (0..1), adim (faz, radyan): yürüme/koşma bacak hareketi
  yon: 1 normal, -1 aynalanır
  el_gozluk (Tosbi): 0..1 gözlüğünü düzeltme
  t: zaman (titreşimler için)
  camur (0..1): çamura bulanma; 1'de yalnız gözler seçilir
  kopuk_sakal, kopuk_sapka (0..1): kafada köpük sakal / şapka
  cizme (Pofi): 1 kurbağa yüzlü çizme, -1 ters giyilmiş çizme
  kabarik (Pofi, 0..1): fönle kabarıp dev pamuk topuna dönüşme
  saklan (Tosbi, 0..1): kabuğa çekilme; delik_goz (0..1) delikten bakan gözler,
      kabuk_ayak (0..1) kabuktan çıkan koşan ayaklar
  bone (Tosbi, 0..1): kepin üstüne pembe duş bonesi
  parlak (Tosbi, 0..1): pırıl pırıl kabuk
"""
import math
import random
from cizim import (boya, cizgi, dolgu, elips, kapsul, yol, kirp, hex2rgb,
                   koyu, lerp, KONTUR)
import kopuk

VARSAYILAN = dict(bob=0.0, nefes=0.0, egim=0.0, bas_egim=0.0, yuz=0.0,
                  bak=(0.0, 0.0), kirp=0.0, kas=0.0, agiz=0.0, agiz_gen=0.5,
                  gulum=0.6, mutlu=0.0, yas=0.0, un=0.0, kulak=0.0,
                  kol_sol=(0.25, 0.3), kol_sag=(0.25, 0.3), sol_hedef=None,
                  sag_hedef=None, yuru=0.0, adim=0.0, yon=1, el_gozluk=0.0,
                  t=0.0, kirpik=False, camur=0.0, kopuk_sakal=0.0,
                  kopuk_sapka=0.0, cizme=0, kabarik=0.0, saklan=0.0,
                  delik_goz=0.0, kabuk_ayak=0.0, bone=0.0, parlak=0.0)

CAMUR = '#7A4A26'
CAMUR_RGB = (0.42, 0.26, 0.13)


def _karis(renk, f, hedef=CAMUR_RGB):
    c = hex2rgb(renk) if isinstance(renk, str) else renk
    return tuple(lerp(a, b, f) for a, b in zip(c, hedef))


def _poz(p):
    q = dict(VARSAYILAN)
    q.update(p or {})
    return q


def _cihaz(ctx, x, y):
    return ctx.user_to_device(x, y)


# ---------------------------------------------------------------- ortak yüz

def goz(ctx, cx, cy, r, p, iris, tavan_renk, kapak_taban=0.0):
    bx, by = p['bak']
    kap = max(0.0, min(1.0, max(p['kirp'], kapak_taban)))
    if p['mutlu'] > 0.5:
        cizgi(ctx, [(cx - r * 0.8, cy + r * 0.2), (cx, cy - r * 0.35),
                    (cx + r * 0.8, cy + r * 0.2)], kalin=6.5)
        return
    if kap > 0.92:
        cizgi(ctx, [(cx - r * 0.85, cy + r * 0.05), (cx, cy + r * 0.32),
                    (cx + r * 0.85, cy + r * 0.05)], kalin=6)
        return
    sek = lambda c: elips(c, cx, cy, r, r * 1.04)
    ctx.save()
    boya(ctx, sek, '#FFFFFF', golge=False, kalin=6)
    kirp(ctx, sek)
    ix, iy = cx + bx * r * 0.28, cy + by * r * 0.22 + r * 0.05
    elips(ctx, ix, iy, r * 0.80, r * 0.84)
    ctx.set_source_rgb(*hex2rgb(iris))
    ctx.fill()
    elips(ctx, ix, iy + r * 0.18, r * 0.62, r * 0.48)
    ctx.set_source_rgb(*koyu(hex2rgb(iris), 0.75))
    ctx.fill()
    elips(ctx, ix, iy, r * 0.56, r * 0.60)
    ctx.set_source_rgb(0.08, 0.05, 0.04)
    ctx.fill()
    elips(ctx, ix - r * 0.26, iy - r * 0.30, r * 0.22, r * 0.22)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    elips(ctx, ix + r * 0.24, iy + r * 0.24, r * 0.10, r * 0.10)
    ctx.fill()
    if p['yas'] > 0:
        elips(ctx, cx, cy + r * 0.85, r * 0.95, r * 0.32 * p['yas'])
        ctx.set_source_rgba(0.55, 0.8, 1.0, 0.85)
        ctx.fill()
        elips(ctx, cx + r * 0.3, cy - r * 0.05, r * 0.14, r * 0.14)
        ctx.set_source_rgba(1, 1, 1, p['yas'])
        ctx.fill()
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
        ctx.fill()
        ctx.new_path()
        ctx.move_to(cx + r * 1.2, alt - r * 0.15)
        ctx.curve_to(cx + r * 0.5, alt + r * 0.1, cx - r * 0.5, alt + r * 0.1,
                     cx - r * 1.2, alt - r * 0.15)
        ctx.set_source_rgb(*KONTUR)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.restore()
    ctx.new_path()
    sek(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(6)
    ctx.stroke()
    if p['kirpik'] and kap < 0.5:
        for sx in (-1, 1):
            for k in (0, 1):
                a = -math.pi / 2 + sx * (0.9 + k * 0.4)
                x0, y0 = cx + math.cos(a) * r, cy + math.sin(a) * r * 1.04
                cizgi(ctx, [(x0, y0), (x0 + math.cos(a) * 15,
                                       y0 + math.sin(a) * 15)], kalin=5)
                if sx < 0:
                    break


def gozyasi(ctx, cx, cy, r, p):
    if p['yas'] < 0.6:
        return
    t = p['t']
    for ofs in (0.0, 0.55):
        f = ((t + ofs) % 1.1) / 1.1
        x = cx + r * 0.5
        y = cy + r * 0.9 + f * 70
        a = 1 - f
        ctx.new_path()
        ctx.move_to(x, y - 12)
        ctx.curve_to(x + 9, y, x + 9, y + 10, x, y + 10)
        ctx.curve_to(x - 9, y + 10, x - 9, y, x, y - 12)
        ctx.set_source_rgba(0.5, 0.78, 1.0, 0.9 * a)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.2, 0.35, 0.55, 0.8 * a)
        ctx.set_line_width(2.5)
        ctx.stroke()


def agiz(ctx, cx, cy, en, p, ic='#7A1F1F', dil='#E9707A'):
    a = max(0.0, min(1.0, p['agiz']))
    g = p['gulum']
    gen = lerp(0.55, 1.0, p['agiz_gen'])
    if a < 0.06:
        w = en * lerp(0.55, 0.8, abs(g))
        d = en * 0.28 * g
        cizgi(ctx, [(cx - w / 2, cy - d * 0.3), (cx, cy + d),
                    (cx + w / 2, cy - d * 0.3)], kalin=6)
        return
    w = en * gen * lerp(0.55, 0.95, min(1, a * 1.3))
    h = en * lerp(0.18, 0.95, a) * lerp(1.25, 0.8, p['agiz_gen'])
    ust = cy - h * 0.18
    gg = max(g, -0.2)

    def sek(c):
        c.new_sub_path()
        c.move_to(cx - w / 2, ust)
        c.curve_to(cx - w / 4, ust + h * 0.12 * gg, cx + w / 4,
                   ust + h * 0.12 * gg, cx + w / 2, ust)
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
        hedef=None, bukum=1, el_ciz=True):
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
    if el_ciz:
        boya(ctx, lambda c: elips(c, hx, hy + 4, el_r, el_r * 0.92), el_renk,
             boyut=el_r * 3)
    return hx, hy


def _un_lekeleri(ctx, sekil, miktar, tohum, alan, renk=(1, 1, 1)):
    if miktar <= 0:
        return
    rnd = random.Random(tohum)
    x1, y1, x2, y2 = alan
    ctx.save()
    kirp(ctx, sekil)
    for _ in range(int(6 + 18 * miktar)):
        x, y = rnd.uniform(x1, x2), rnd.uniform(y1, y2)
        r = rnd.uniform(25, 60)
        elips(ctx, x, y, r, r * 0.8)
        ctx.set_source_rgba(*renk, 0.9 * min(1, miktar * 1.5))
        ctx.fill()
    ctx.restore()


def _camur(ctx, sekil, miktar, tohum, alan):
    """Çamur: önce hafif kahve örtü, üstüne koyu lekeler ve damlalar."""
    if miktar <= 0:
        return
    rnd = random.Random(tohum + 40)
    x1, y1, x2, y2 = alan
    ctx.save()
    kirp(ctx, sekil)
    ctx.set_source_rgba(*CAMUR_RGB, 0.55 * miktar)
    ctx.paint()
    for _ in range(int(8 + 26 * miktar)):
        x, y = rnd.uniform(x1, x2), rnd.uniform(y1, y2)
        r = rnd.uniform(22, 58)
        elips(ctx, x, y, r, r * 0.8, aci=rnd.uniform(-1, 1))
        ctx.set_source_rgba(0.36, 0.21, 0.10, 0.85 * min(1, miktar * 1.3))
        ctx.fill()
    for _ in range(int(3 + 6 * miktar)):
        x, y = rnd.uniform(x1, x2), rnd.uniform(y1, y2)
        elips(ctx, x - 6, y - 6, 7, 5)
        ctx.set_source_rgba(0.75, 0.6, 0.45, 0.7 * miktar)
        ctx.fill()
    ctx.restore()


def _cizme(ctx, x, y, ayak, r, yon_x, ters):
    """Sarı kurbağa yüzlü yağmur çizmesi. Normalde burun dışa bakar;
    ters giyilince burunlar içe, birbirine döner."""
    ser = '#FFC928'
    d = -yon_x if ters else yon_x
    boya(ctx, lambda c: kapsul(c, x, y - 78, x, y - 18, r + 7, r + 7), ser,
         boyut=120)
    boya(ctx, lambda c: yol(c, [(x - d * (ayak - 6), y + 6), (x - d * (ayak - 2), y - 26),
                                (x + d * 10, y - 34), (x + d * (ayak + 26), y - 18),
                                (x + d * (ayak + 30), y + 4)]), ser, boyut=90)
    cizgi(ctx, [(x - r - 6, y - 70), (x + r + 6, y - 70)], kalin=5, renk='#E89A10')
    fx = x + d * (ayak + 4)
    for dx in (-10, 10):
        boya(ctx, lambda c, dx=dx: elips(c, fx + dx, y - 30, 10, 10), '#FFFFFF',
             golge=False, kalin=3.5)
        dolgu(ctx, lambda c, dx=dx: elips(c, fx + dx + d * 3, y - 29, 4.5, 5.5), '#2A1A14')
    cizgi(ctx, [(fx - 10, y - 6), (fx + d * 4, y), (fx + 14, y - 8)], kalin=3.5)


def _bacaklar(ctx, p, L, renk, gen=48, r=34, ayak=44, tirnak=None):
    yuru, ph = p['yuru'], p['adim']
    for i, sx in enumerate((-gen, gen)):
        kalk = max(0.0, math.sin(ph + i * math.pi)) * 22 * yuru
        ileri = math.cos(ph + i * math.pi) * 14 * yuru
        boya(ctx, lambda c, sx=sx, k=kalk, f=ileri:
             kapsul(c, sx, -L - 33, sx + f, -28 - k, r, r), renk, boyut=120)
        boya(ctx, lambda c, sx=sx, k=kalk, f=ileri:
             elips(c, sx + f + 4 * (1 if sx > 0 else -1), -16 - k, ayak, 24),
             renk, boyut=90)
        cz = p.get('cizme', 0)
        if cz:
            _cizme(ctx, sx + ileri, -kalk, ayak, r, 1 if sx > 0 else -1, cz < 0)
            continue
        if tirnak:
            for tx in (-22, 0, 22):
                dolgu(ctx, lambda c, sx=sx, tx=tx, k=kalk, f=ileri:
                      elips(c, sx + f + tx + (5 if sx > 0 else -5), -4 - k,
                            7, 5), tirnak)


def _yuru_kollar(p):
    if p['yuru'] <= 0:
        return p['kol_sol'], p['kol_sag']
    s = math.sin(p['adim']) * 0.55 * p['yuru']
    a, b = p['kol_sol']
    c, d = p['kol_sag']
    return (a + s, b + abs(s) * 0.5), (c - s, d + abs(s) * 0.5)


# ---------------------------------------------------------------- pandalar

PANDA = {
    'pofi': dict(L=62, T=238, W=112, bas=1.0, goz_r=52, kurk='#EC7A2C',
                 krem='#F7E6C4', kahve='#7A3317', iz='#C9561D',
                 giysi='tulum'),
    'baba': dict(L=118, T=330, W=150, bas=0.92, goz_r=40, kurk='#E2702A',
                 krem='#F7E6C4', kahve='#6E2C14', iz='#C04F1B',
                 giysi='onluk'),
    'anne': dict(L=110, T=300, W=128, bas=0.88, goz_r=42, kurk='#EE7E32',
                 krem='#F8E8C8', kahve='#7A3317', iz='#CD5A21',
                 giysi='hirka', kirpik=True),
    'dede': dict(L=100, T=280, W=132, bas=0.88, goz_r=36, kurk='#C68560',
                 krem='#EEE6DA', kahve='#6A4A3A', iz='#A86A4C',
                 giysi='yelek', dede=True),
}


def panda(ctx, x, y, olcek, poz=None, tip='pofi'):
    k = PANDA[tip]
    p = _poz(poz)
    if k.get('kirpik'):
        p['kirpik'] = True
    L, T, W = k['L'], k['T'], k['W']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(olcek * p['yon'], olcek)
    yuru_bob = -abs(math.sin(p['adim'])) * 10 * p['yuru']
    ctx.translate(0, p['bob'] + yuru_bob)
    ctx.rotate(p['egim'])
    gs = 1 + 0.035 * p['nefes']
    ust = -(L + T)
    kurk, kahve = k['kurk'], k['kahve']
    s = W / 112

    def kuyruk(c):
        yol(c, [(-60 * s, -L - 33), (-150 * s, -L - 58), (-205 * s, -L - 8),
                (-200 * s, -L + 52), (-150 * s, -L + 72), (-95 * s, -L + 32)])
    boya(ctx, kuyruk, kurk, boyut=200)
    ctx.save()
    kirp(ctx, kuyruk)
    for kx in (-115 * s, -165 * s):
        ctx.new_path()
        ctx.move_to(kx - 20, -L - 80)
        ctx.line_to(kx + 10, -L - 80)
        ctx.line_to(kx - 5, -L + 90)
        ctx.line_to(kx - 35, -L + 90)
        ctx.close_path()
        ctx.set_source_rgb(*hex2rgb(kahve))
        ctx.fill()
    _camur(ctx, kuyruk, p['camur'], 21, (-210 * s, -L - 80, -50 * s, -L + 80))
    ctx.restore()
    ctx.new_path()
    kuyruk(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(7)
    ctx.stroke()

    _bacaklar(ctx, p, L, kahve, gen=48 * s, r=34 * (1 + (W - 112) / 300))

    def Y(yp):
        return -L - (-62 - yp) * T / 238

    def X(xp):
        return xp * s

    def govde(c):
        yol(c, [(0, ust * gs), (X(82), Y(-285) * gs), (X(110), Y(-200)),
                (X(112), Y(-110)), (X(80), Y(-70)), (0, Y(-62)),
                (X(-80), Y(-70)), (X(-112), Y(-110)), (X(-110), Y(-200)),
                (X(-82), Y(-285) * gs)])
    boya(ctx, govde, kahve, boyut=260)

    giysi = k['giysi']
    kol_renk = kahve
    if giysi == 'tulum':
        def tulum(c):
            yol(c, [(X(-92), Y(-215)), (X(92), Y(-215)), (X(106), Y(-130)),
                    (X(100), Y(-78)), (0, Y(-70)), (X(-100), Y(-78)),
                    (X(-106), Y(-130))])
        boya(ctx, tulum, '#F5B82E', boyut=240)
        for sx in (-1, 1):
            boya(ctx, lambda c, sx=sx: yol(c, [(X(sx * 62), Y(-212)),
                                               (X(sx * 86), Y(-290) * gs),
                                               (X(sx * 66), Y(-294) * gs),
                                               (X(sx * 44), Y(-212))]),
                 '#F5B82E', golge=False, kalin=6)
            boya(ctx, lambda c, sx=sx: elips(c, X(sx * 54), Y(-205), 11, 11),
                 '#8A5A33', golge=False, kalin=4)
        boya(ctx, lambda c: yol(c, [(-44, Y(-182)), (44, Y(-182)),
                                    (40, Y(-128)), (-40, Y(-128))]),
             '#F5B82E', golge=False, kalin=4.5)

        def yaprak(c):
            c.new_sub_path()
            c.move_to(-8, Y(-192))
            c.curve_to(0, Y(-222), 34, Y(-222), 44, Y(-204))
            c.curve_to(30, Y(-190), 6, Y(-186), -8, Y(-192))
            c.close_path()
        boya(ctx, yaprak, '#4F9E3B', golge=False, kalin=4)
        cizgi(ctx, [(-4, Y(-193)), (40, Y(-205))], kalin=2.5, renk='#2F6B22')
        _un_lekeleri(ctx, tulum, p['un'], 3, (-120, Y(-230), 120, Y(-60)))
        _camur(ctx, tulum, p['camur'], 3, (-120, Y(-230), 120, Y(-60)))
    elif giysi == 'onluk':
        def onluk(c):
            yol(c, [(X(-62), Y(-252)), (X(62), Y(-252)), (X(70), Y(-178)),
                    (X(112), Y(-150)), (X(106), -L + 40), (0, -L + 55),
                    (X(-106), -L + 40), (X(-112), Y(-150)), (X(-70), Y(-178))])
        cizgi(ctx, [(X(-55), Y(-250)), (X(-35), ust * gs + 14)], kalin=12,
              yumusak=False)
        cizgi(ctx, [(X(55), Y(-250)), (X(35), ust * gs + 14)], kalin=12,
              yumusak=False)
        cizgi(ctx, [(X(-55), Y(-250)), (X(-35), ust * gs + 14)], kalin=6,
              renk='#F1EBDD', yumusak=False)
        cizgi(ctx, [(X(55), Y(-250)), (X(35), ust * gs + 14)], kalin=6,
              renk='#F1EBDD', yumusak=False)
        boya(ctx, onluk, '#FBF7EE', boyut=300)
        cizgi(ctx, [(X(-110), Y(-150)), (X(110), Y(-150))], kalin=4,
              renk='#C9BFA8')
        ctx.save()
        kirp(ctx, onluk)
        for fx, fy, r in ((-40, -140, 30), (50, -100, 22), (-10, -80, 18),
                          (70, -190, 16)):
            elips(ctx, X(fx), Y(fy), r * 1.4, r)
            ctx.set_source_rgba(0.86, 0.82, 0.72, 0.6)
            ctx.fill()
        ctx.restore()
    elif giysi == 'hirka':
        kol_renk = '#B99AD8'
        for sx in (-1, 1):
            def panel(c, sx=sx):
                yol(c, [(X(sx * 12), Y(-262) * gs), (X(sx * 84), Y(-282) * gs),
                        (X(sx * 112), Y(-200)), (X(sx * 114), Y(-100)),
                        (X(sx * 80), Y(-56)), (X(sx * 18), Y(-56)),
                        (X(sx * 30), Y(-150))])
            boya(ctx, panel, '#B99AD8', boyut=260)
            for yy in range(-250, -60, 26):
                cizgi(ctx, [(X(sx * 55), Y(yy)), (X(sx * 95), Y(yy + 4))],
                      kalin=2, renk='#9A7DBA')
            for by in (-200, -160, -120):
                boya(ctx, lambda c, sx=sx, by=by: elips(c, X(sx * 34), Y(by),
                                                        9, 9),
                     '#F3E9FA', golge=False, kalin=3.5)
    elif giysi == 'yelek':
        for sx in (-1, 1):
            def panel(c, sx=sx):
                yol(c, [(X(sx * 18), Y(-200)), (X(sx * 70), Y(-275) * gs),
                        (X(sx * 106), Y(-220)), (X(sx * 112), Y(-110)),
                        (X(sx * 85), Y(-50)), (X(sx * 8), Y(-62))])
            boya(ctx, panel, '#9C6B3E', boyut=260)
            for yy in range(-250, -60, 22):
                cizgi(ctx, [(X(sx * 40), Y(yy)), (X(sx * 90), Y(yy + 6))],
                      kalin=2.2, renk='#7A5230')
            for by in (-170, -125, -85):
                boya(ctx, lambda c, sx=sx, by=by: elips(c, X(sx * 22), Y(by),
                                                        8, 8),
                     '#5A3A22', golge=False, kalin=3)

    omuz_y = Y(-262) * gs
    uz = (T / 238) ** 0.7
    ks, kg = _yuru_kollar(p)
    el = {}
    hx, hy = kol(ctx, (X(-90), omuz_y), ks, 80 * uz, 72 * uz, 30, 25, -1,
                 kol_renk, kahve, 27, hedef=p['sol_hedef'], bukum=1)
    if k.get('dede'):
        cizgi(ctx, [(hx, hy), (hx - 6, -4)], kalin=18)
        cizgi(ctx, [(hx, hy), (hx - 6, -4)], kalin=10, renk='#8A5A33')
        boya(ctx, lambda c: elips(c, hx, hy + 4, 27, 25), kahve, boyut=80)
    el['sol'] = _cihaz(ctx, hx, hy)
    hx, hy = kol(ctx, (X(90), omuz_y), kg, 80 * uz, 72 * uz, 30, 25, 1,
                 kol_renk, kahve, 27, hedef=p['sag_hedef'], bukum=-1)
    el['sag'] = _cihaz(ctx, hx, hy)

    ctx.save()
    ctx.translate(0, ust * gs)
    ctx.rotate(p['bas_egim'])
    ctx.scale(k['bas'], k['bas'])
    ctx.translate(0, -150)
    _panda_bas(ctx, p, k)
    el['bas'] = _cihaz(ctx, 0, 0)
    el['cene'] = _cihaz(ctx, 0, 150)
    ctx.restore()

    if p['kabarik'] > 0.02:
        el.update(_kabarik(ctx, p, k))
    ctx.restore()
    if p['yon'] < 0:
        el = dict(el, sol=el['sag'], sag=el['sol'])
    return el


def _kabarik(ctx, p, k):
    """Fönle kabaran Pofi: dev turuncu pamuk topu, yalnız gözler ve burun."""
    f = p['kabarik']
    R = lerp(250, 400, f)
    cy = -30 - R
    t = p['t']
    if f < 0.3:
        ctx.push_group()

    def top(c):
        n = 40
        pts = []
        for i in range(n):
            a = i * 2 * math.pi / n
            rr = R * (1.0 if i % 2 == 0 else 0.92) * (1 + 0.015 * math.sin(t * 9 + i))
            pts.append((math.cos(a) * rr, cy + math.sin(a) * rr * 0.97))
        yol(c, pts)
    for sx in (-1, 1):   # kulak uçları
        boya(ctx, lambda c, sx=sx: yol(c, [(sx * R * 0.45, cy - R * 0.80),
                                           (sx * R * 0.62, cy - R * 1.12),
                                           (sx * R * 0.80, cy - R * 0.62)]),
             k['krem'], boyut=120)
    boya(ctx, top, k['kurk'], boyut=2 * R)
    ctx.save()
    kirp(ctx, top)
    rnd = random.Random(8)
    for _ in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0.2, 0.9) * R
        x, y = math.cos(a) * d, cy + math.sin(a) * d
        cizgi(ctx, [(x - 18, y + 6), (x, y - 8), (x + 18, y + 6)], kalin=4,
              renk=koyu(hex2rgb(k['kurk']), 0.8))
    elips(ctx, 0, cy + R * 0.05, R * 0.55, R * 0.42)
    ctx.set_source_rgba(*hex2rgb(k['krem']), 0.9)
    ctx.fill()
    ctx.restore()
    gy = cy - R * 0.08
    for sx in (-1, 1):
        goz(ctx, sx * R * 0.2, gy, 44, p, '#7B4321', k['kurk'])
    boya(ctx, lambda c: yol(c, [(-22, gy + 62), (22, gy + 62), (13, gy + 82),
                                (0, gy + 87), (-13, gy + 82)]), '#2A1A14',
         golge=False, kalin=4)
    agiz(ctx, 0, gy + 118, 56, p)
    if f < 0.3:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(f / 0.3)
    return {'bas': _cihaz(ctx, 0, gy), 'cene': _cihaz(ctx, 0, cy + R)}


def pofi(ctx, x, y, olcek, poz=None):
    return panda(ctx, x, y, olcek, poz, 'pofi')


def baba(ctx, x, y, olcek, poz=None):
    return panda(ctx, x, y, olcek, poz, 'baba')


def anne(ctx, x, y, olcek, poz=None):
    return panda(ctx, x, y, olcek, poz, 'anne')


def dede(ctx, x, y, olcek, poz=None):
    return panda(ctx, x, y, olcek, poz, 'dede')


def _panda_bas(ctx, p, k):
    yz = p['yuz'] * 26
    kurk, krem, iz = k['kurk'], k['krem'], k['iz']
    dus = p['kulak']

    for sx in (-1, 1):
        ctx.save()
        ctx.translate(sx * 130, -90)
        ctx.rotate(sx * dus * 0.95)
        ctx.translate(-sx * 130, 90)

        def kulak(c, sx=sx):
            yol(c, [(sx * 88, -105), (sx * 125, -196), (sx * 172, -200),
                    (sx * 190, -140), (sx * 175, -70)])
        boya(ctx, kulak, krem, boyut=160)
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 115, -110), (sx * 140, -172),
                                            (sx * 168, -165), (sx * 170, -115),
                                            (sx * 152, -85)]), '#8E3A18')
        ctx.restore()

    def kafa(c):
        yol(c, [(0, -150), (110, -138), (178, -70), (205, -10), (222, 30),
                (192, 40), (170, 95), (90, 140), (0, 150), (-90, 140),
                (-170, 95), (-192, 40), (-222, 30), (-205, -10), (-178, -70),
                (-110, -138)])
    boya(ctx, kafa, kurk, boyut=380, gx=-0.05, gy=-0.05, gk=0.84)

    ctx.save()
    kirp(ctx, kafa)
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 120 + yz * 0.6, -10),
                                            (sx * 230, -20), (sx * 230, 60),
                                            (sx * 160, 120),
                                            (sx * 105 + yz * 0.6, 70)]), krem)
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: yol(c, [(sx * 48 + yz, 0), (sx * 92 + yz, 10),
                                            (sx * 84 + yz, 95),
                                            (sx * 52 + yz, 110),
                                            (sx * 38 + yz, 60)]), iz)
    dolgu(ctx, lambda c: elips(c, yz * 1.1, 72, 72, 58), krem)
    kas = p['kas']
    if not k.get('dede'):
        for sx in (-1, 1):
            aci = sx * (0.25 - kas * 0.25) if kas >= 0 else sx * (0.25 - kas * 0.6)
            dolgu(ctx, lambda c, sx=sx, aci=aci: elips(c, sx * 62 + yz * 0.9,
                                                       -62 - max(kas, 0) * 12,
                                                       32, 17, aci=aci), krem)
    _un_lekeleri(ctx, kafa, p['un'], 11, (-220, -150, 220, 150))
    _camur(ctx, kafa, p['camur'], 11, (-220, -150, 220, 150))
    ctx.restore()
    ctx.new_path()
    kafa(ctx)
    ctx.set_source_rgb(*KONTUR)
    ctx.set_line_width(7)
    ctx.stroke()

    r = k['goz_r']
    kapak = 0.28 if k.get('dede') else 0.0
    for sx in (-1, 1):
        goz(ctx, sx * 72 + yz, -6, r, p, '#7B4321', kurk, kapak_taban=kapak)
    if k.get('dede'):
        for sx in (-1, 1):
            aci = sx * (0.15 - kas * 0.2)
            boya(ctx, lambda c, sx=sx, aci=aci: elips(c, sx * 70 + yz,
                                                      -58 - max(kas, 0) * 10,
                                                      40, 16, aci=aci),
                 '#E8E4DE', golge=False, kalin=4)
    for sx in (-1, 1):
        gozyasi(ctx, sx * 72 + yz, -6, r, p)

    def burun(c):
        yol(c, [(-20 + yz * 1.2, 32), (20 + yz * 1.2, 32), (12 + yz * 1.2, 50),
                (0 + yz * 1.2, 55), (-12 + yz * 1.2, 50)])
    boya(ctx, burun, '#2A1A14', golge=False, kalin=4)
    dolgu(ctx, lambda c: elips(c, -6 + yz * 1.2, 37, 6, 3.5), '#8A7A72')
    cizgi(ctx, [(yz * 1.2, 55), (yz * 1.2, 66)], kalin=4.5)
    agiz(ctx, yz * 1.2, 80, 64, p)
    for sx in (-1, 1):
        for dy in (-6, 8):
            cizgi(ctx, [(sx * 55 + yz, 58 + dy),
                        (sx * 112 + yz * 0.5, 50 + dy * 1.6)],
                  kalin=2, renk='#FFF8EC')
    _kopuk_bas(ctx, p, 128, -140, 250, 300)


def _kopuk_bas(ctx, p, cene_y, tepe_y, sakal_w, sapka_w):
    f = p['kopuk_sakal']
    if f > 0:
        kopuk.daireler(ctx, kopuk.sakal(p['yuz'] * 26, cene_y, sakal_w * (0.4 + 0.6 * f),
                                        130 * f, r=22 + 6 * f), kalin=5)
    f = p['kopuk_sapka']
    if f > 0:
        kopuk.daireler(ctx, kopuk.sapka(0, tepe_y, sapka_w * (0.4 + 0.6 * f),
                                        150 * f, r=26 + 8 * f), kalin=5)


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
    ctx.scale(olcek * p['yon'], olcek)
    yuru_bob = -abs(math.sin(p['adim'])) * 8 * p['yuru']
    ctx.translate(0, p['bob'] + yuru_bob)
    ctx.rotate(p['egim'])
    sk = p['saklan']
    if sk >= 0.5:
        # kabuğa çekildi: kapalı kabuk (kısa bir "fıt" büyümesiyle)
        f = (sk - 0.5) / 0.5
        b = 1 + 0.18 * math.sin(f * math.pi) if f < 1 else 1.0
        ctx.scale(b, 2 - b)
        el = _tosbi_kabuk(ctx, p)
        ctx.restore()
        return el
    if sk > 0:
        # içeri çekilirken basıklaşır
        ctx.scale(1 + sk * 0.5, 1 - sk * 1.2)
    gs = 1 + 0.03 * p['nefes']
    cm = p['camur']
    yesil = _karis(T_YESIL, cm * 0.55) if cm > 0 else T_YESIL

    def kabuk(c):
        yol(c, [(0, -330), (120, -300), (152, -200), (140, -100), (90, -55),
                (0, -45), (-90, -55), (-140, -100), (-152, -200), (-120, -300)])
    boya(ctx, kabuk, T_KABUK, boyut=300)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 118, -290), (sx * 145, -220), (sx * 140, -140)],
              kalin=4, renk='#5E3A1A')
    _camur(ctx, kabuk, cm, 15, (-160, -330, 160, -45))
    if p['parlak'] > 0:
        _parilti(ctx, p['parlak'], p['t'], [(-138, -250), (132, -180), (-120, -120)])

    _bacaklar(ctx, p, 47, yesil, gen=50, r=37, ayak=46, tirnak=T_KARIN)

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
    _un_lekeleri(ctx, karin, p['un'], 5, (-110, -310, 110, -50))
    _camur(ctx, karin, cm, 5, (-110, -310, 110, -50))

    omuz_y = -268 * gs
    g = p['el_gozluk']
    yz = p['yuz'] * 24
    bas_y = -320 * gs - 150
    sol_hedef = p['sol_hedef']
    if g > 0:
        dx = -118 + yz + 6 * math.sin(p['t'] * 10) * (g > 0.95)
        dy = bas_y + 18
        bx, by = sol_hedef if sol_hedef else (-150, -150)
        sol_hedef = (lerp(bx, dx, g), lerp(by, dy, g))
    ks, kg = _yuru_kollar(p)
    el = {}
    hs = kol(ctx, (-98, omuz_y), ks, 78, 70, 31, 27, -1, yesil, yesil,
             26, hedef=sol_hedef, bukum=-1 if g > 0 else 1)
    hg = kol(ctx, (98, omuz_y), kg, 78, 70, 31, 27, 1, yesil, yesil, 26,
             hedef=p['sag_hedef'], bukum=-1)

    boya(ctx, lambda c: kapsul(c, 0, -300 * gs, 0, -340 * gs, 48, 48),
         yesil, boyut=120)
    ctx.save()
    ctx.translate(0, -320 * gs)
    ctx.rotate(p['bas_egim'])
    ctx.translate(0, -150)
    _tosbi_bas(ctx, p)
    el['bas'] = _cihaz(ctx, 0, 0)
    el['cene'] = _cihaz(ctx, 0, 148)
    ctx.restore()

    if g > 0.35:
        hx, hy = hs
        boya(ctx, lambda c: elips(c, hx, hy + 4, 26, 24), yesil, boyut=78)
        cizgi(ctx, [(hx + 6, hy - 14), (hx + 18, hy - 30)], kalin=12)
        cizgi(ctx, [(hx + 6, hy - 14), (hx + 18, hy - 30)], kalin=5,
              renk=yesil)
    el['sol'] = _cihaz(ctx, *hs)
    el['sag'] = _cihaz(ctx, *hg)
    ctx.restore()
    if p['yon'] < 0:
        el = dict(el, sol=el['sag'], sag=el['sol'])
    return el


def _tosbi_bas(ctx, p):
    yz = p['yuz'] * 24

    def kafa(c):
        yol(c, [(0, -150), (112, -128), (168, -50), (172, 30), (140, 105),
                (70, 140), (0, 148), (-70, 140), (-140, 105), (-172, 30),
                (-168, -50), (-112, -128)])
    boya(ctx, kafa, T_YESIL, boyut=360, gx=-0.05, gy=-0.05, gk=0.84)
    _un_lekeleri(ctx, kafa, p['un'], 9, (-170, -60, 170, 150))
    _camur(ctx, kafa, p['camur'], 9, (-170, -60, 170, 150))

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
    if p['bone'] > 0:
        _bone(ctx, p['bone'], p['t'])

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
        cizgi(ctx, [(sx * 64 + yz + 22, -30), (sx * 64 + yz + 40, -12)],
              kalin=5, renk='#FFFFFF')
    cizgi(ctx, [(-4 + yz, 4), (4 + yz, 4)], kalin=8, renk=KONTUR)
    cizgi(ctx, [(-4 + yz, 4), (4 + yz, 4)], kalin=4, renk=T_GOZLUK)
    for sx in (-1, 1):
        cizgi(ctx, [(sx * 130 + yz, 2), (sx * 168, -6)], kalin=8, renk=KONTUR)
        cizgi(ctx, [(sx * 130 + yz, 2), (sx * 168, -6)], kalin=4,
              renk=T_GOZLUK)
    kas = p['kas']
    for sx in (-1, 1):
        ic_y = -42 - kas * 10 - max(-kas, 0) * 12
        dis_y = -46 - kas * 10 + max(-kas, 0) * 8
        cizgi(ctx, [(sx * 40 + yz, ic_y), (sx * 84 + yz, dis_y)], kalin=5)
    for sx in (-1, 1):
        dolgu(ctx, lambda c, sx=sx: elips(c, sx * 9 + yz * 1.15, 72, 3.5, 4.5),
              '#3D5E22')
    agiz(ctx, yz * 1.15, 102, 70, p, ic='#5E1A1A')
    _kopuk_bas(ctx, p, 136, -215, 230, 280)


def _bone(ctx, f, t):
    """Kepin üstüne giyilen pembe, büzgülü duş bonesi."""
    s = lerp(0.3, 1.0, f)
    ctx.save()
    ctx.translate(0, -150)
    ctx.scale(s, s)
    ctx.translate(0, 150)

    def kubbe(c):
        yol(c, [(-150, -100), (-150, -185), (-90, -255), (0, -272),
                (90, -255), (150, -185), (150, -100), (0, -118)])
    boya(ctx, kubbe, '#FF8CC6', boyut=300)
    ctx.save()
    kirp(ctx, kubbe)
    for i, (bx, by) in enumerate(((-80, -200), (10, -235), (85, -175),
                                  (-30, -150), (60, -130))):
        dolgu(ctx, lambda c, bx=bx, by=by: elips(c, bx, by, 14, 14), '#FFFFFF', 0.85)
    ctx.restore()
    # büzgülü kenar
    pts = []
    for i in range(15):
        x = -158 + i * 316 / 14
        pts.append((x, -100 + (9 if i % 2 else -5) + 2 * math.sin(t * 6 + i)))
    for i, (x, y) in enumerate(pts):
        boya(ctx, lambda c, x=x, y=y: elips(c, x, y, 17, 14), '#FF6FB4',
             golge=False, kalin=4)
    ctx.restore()


def _parilti(ctx, f, t, yerler):
    for i, (x, y) in enumerate(yerler):
        k = f * (0.6 + 0.4 * math.sin(t * 7 + i * 2))
        r = 26 * k
        ctx.new_path()
        ctx.move_to(x, y - r)
        ctx.curve_to(x + r * 0.15, y - r * 0.15, x + r * 0.15, y - r * 0.15, x + r, y)
        ctx.curve_to(x + r * 0.15, y + r * 0.15, x + r * 0.15, y + r * 0.15, x, y + r)
        ctx.curve_to(x - r * 0.15, y + r * 0.15, x - r * 0.15, y + r * 0.15, x - r, y)
        ctx.curve_to(x - r * 0.15, y - r * 0.15, x - r * 0.15, y - r * 0.15, x, y - r)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, min(1, f * 1.2))
        ctx.fill()
    cizgi(ctx, [(-128, -280), (-146, -210), (-142, -150)], kalin=9 * f,
          renk='#FFF3D6')


def _tosbi_kabuk(ctx, p):
    """Kabuğuna çekilmiş Tosbi: kapalı kabuk, önde karanlık delik."""
    t = p['t']
    ay = p['kabuk_ayak']
    if ay > 0:
        ctx.save()
        ctx.translate(0, 30 * (1 - ay))
        _bacaklar(ctx, dict(p, cizme=0), 4, T_YESIL, gen=105, r=24, ayak=30,
                  tirnak=T_KARIN)
        ctx.restore()
        ctx.translate(0, -34 * ay)

    def kabuk(c):
        yol(c, [(-185, -40), (-175, -150), (-120, -250), (0, -290),
                (120, -250), (175, -150), (185, -40), (0, -28)])
    boya(ctx, kabuk, T_KABUK, boyut=360)
    ctx.save()
    kirp(ctx, kabuk)
    for cx, cy in ((0, -200), (-105, -150), (105, -150), (-60, -250),
                   (60, -250), (-150, -70), (150, -70)):
        boya(ctx, lambda c, cx=cx, cy=cy: yol(c, [(cx - 40, cy), (cx - 20, cy - 34),
                                                  (cx + 20, cy - 34), (cx + 40, cy),
                                                  (cx + 20, cy + 34), (cx - 20, cy + 34)]),
             '#A26C38', golge=False, kalin=4)
    ctx.restore()
    _camur(ctx, kabuk, p['camur'], 31, (-190, -300, 190, -30))
    if p['parlak'] > 0:
        _parilti(ctx, p['parlak'], t, [(-130, -220), (120, -160)])
    boya(ctx, lambda c: yol(c, [(-188, -55), (0, -70), (188, -55), (186, -25),
                                (0, -18), (-186, -25)]), '#C9955C', golge=False,
         kalin=5)
    # delik
    boya(ctx, lambda c: elips(c, 0, -112, 82, 46), '#2B1A10', golge=False, kalin=5)
    el = {'bas': _cihaz(ctx, 0, -112), 'cene': _cihaz(ctx, 0, -40)}
    g = p['delik_goz']
    if g > 0:
        ctx.save()
        kirp(ctx, lambda c: elips(c, 0, -112, 80, 44))
        yy = -112 + 30 * (1 - g)
        bx = p['bak'][0]
        for sx in (-1, 1):
            elips(ctx, sx * 26, yy, 17, 17 * (1 - p['kirp'] * 0.9))
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
            elips(ctx, sx * 26 + bx * 6, yy + 2, 8, 8 * (1 - p['kirp'] * 0.9))
            ctx.set_source_rgb(0.1, 0.06, 0.04)
            ctx.fill()
            ctx.new_path()
            ctx.arc(sx * 26, yy, 24, 0, 2 * math.pi)
            ctx.set_source_rgb(*hex2rgb(T_GOZLUK))
            ctx.set_line_width(4)
            ctx.stroke()
        ctx.restore()
    el['sol'] = _cihaz(ctx, -150, -60)
    el['sag'] = _cihaz(ctx, 150, -60)
    return el


KARAKTER = {'pofi': pofi, 'tosbi': tosbi, 'baba': baba, 'anne': anne,
            'dede': dede}
