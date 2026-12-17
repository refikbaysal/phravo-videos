"""Pofi ve Tosbi · 2. Bölüm: Her Yer Köpük Oldu! — bütün çekimler.

Tek çekim önizleme:  python3 bolum02.py c09        (→ scratchpad mp4)
Tek kare:            python3 bolum02.py c09 2.5
Bütün bölüm:         POFI_BOLUM=bolum02 python3 kurgu.py
"""
import json
import math
import os
import random
import subprocess
import sys

os.environ['POFI_BOLUM'] = 'bolum02'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sahne import Cekim, Oyuncu, ak, zarf, BOLUM, W, H, FPS  # noqa: E402
from mekanlar import (bahce, banyo, banyo_on, koridor, golge, isik_ortusu,  # noqa: E402
                      KUVET_X1, KUVET_X2, KUVET_UST)
from esyalar import (simit, masa, cay_bardagi, tepsi, buhar, duman, yildizlar,  # noqa: E402
                     hayal_balonu, konfeti, kuslar, yazi, kopuk_sisesi, ordek,
                     havlu_yigini, havlu_sarili, fon, kova, paspas, gazete, koltuk,
                     semsiye, birikinti, camur_sicrama, camur_lekesi, gokkusagi,
                     yagmur, damla, sepet, saksi, domates, corap, simit_poseti,
                     simge, kopuk_kardan_adam, bes_cak)
from cizim import lerp, elips, dolgu, cizgi, boya, hex2rgb, KONTUR  # noqa: E402
from karakterler import KARAKTER  # noqa: E402
import kopuk  # noqa: E402
from bolum01 import (sabit, kameralar, kaydir, birlestir, golgeler,  # noqa: E402
                     POFI_BAK, TOSBI_BAK, ZEMIN, son)

KELIME = json.load(open(os.path.join(BOLUM, 'kelimeler.json')))
MUZIK_DIR = os.path.join(BOLUM, 'muzik')
SCRATCH = '/tmp/claude-0/s/748871960340/scratchpad'


def kz(dosya, i, son_=False):
    w = KELIME[dosya][i]
    return w[2] if son_ else w[1]


def kara(dosya, parca):
    for w in KELIME[dosya]:
        if parca.lower() in w[0].lower():
            return w[1]
    raise KeyError(parca)


# ------------------------------------------------------------------ ortak

BANYO_Y = 1010      # banyoda yerde duranların ayak hizası
KUVET_Y = 845       # küvetin içindekilerin ayak hizası
KOR_Y = 1000        # koridor
BIRIK_X, BIRIK_Y = 960, 935   # bahçedeki dev su birikintisi
MASA_X, MASA_Y = 960, 840


def bahce_m(isik='yagmur', birikinti_=True, gokkusagi_=1.0, halka=None):
    def f(ctx, t):
        bahce(ctx, t, isik)
        g = gokkusagi_(t) if callable(gokkusagi_) else gokkusagi_
        if isik == 'yagmur' and g > 0:
            gokkusagi(ctx, 1250, 760, 640, g)
        if birikinti_:
            birikinti(ctx, BIRIK_X, BIRIK_Y, 620, 110, t, 1.0, halka=halka)
    return f


def banyo_m(sise=True, kuvet_on=False):
    """kuvet_on=True: küvetin önü de dekora çizilir (karakterler küvetin önünde, yerde)."""
    def f(ctx, t):
        banyo(ctx, t, sise=sise)
        if kuvet_on:
            banyo_on(ctx, t)
    return f


def koridor_m(aralik=0.0):
    def f(ctx, t):
        koridor(ctx, t, aralik)
    return f


def ust_isik(isik):
    return lambda ctx, t: isik_ortusu(ctx, isik)


def kos(t, hiz=15, egim=0.12, kuvvet=1.0):
    return dict(yuru=kuvvet, adim=t * hiz, egim=egim * kuvvet,
                bob_ek=-abs(math.sin(t * hiz / 2)) * 22 * kuvvet)


def ziplama(t, t0, t1, h=160):
    if t0 <= t <= t1:
        f = (t - t0) / (t1 - t0)
        return -4 * h * f * (1 - f)
    return 0.0


def yerel(dunya, ox, oy, s):
    return ((dunya[0] - ox) / s, (dunya[1] - oy) / s)


def kuvet_kopugu(h, w=None, tohum=1, r=48):
    """Küvetin içinden yükselen köpük (küvet önünden sonra çizilir)."""
    def f(ctx, t, *a):
        ww = w(t) if callable(w) else (w or (KUVET_X2 - KUVET_X1 + 40))
        hh = h(t) if callable(h) else h
        if hh > 2:
            kopuk.tepe_ciz(ctx, 960, KUVET_UST + 30, ww, hh + 40, t, tohum=tohum, r=r)
    return f


def kuvet_on(ctx, t, *a):
    banyo_on(ctx, t)


def camur_gozluk(ctx, el, ad, s, alfa=1.0):
    """Tosbi'nin gözlüklerine sıçrayan çamur."""
    bx, by = el[ad]['bas']
    for k, sx in enumerate((-1, 1)):
        camur_lekesi(ctx, bx + sx * 62 * s, by + 12 * s, 34 * s, tohum=k + 3, alfa=alfa)
    if alfa > 0.5:
        for sx in (-1, 1):
            dolgu(ctx, lambda c, sx=sx: elips(c, bx + sx * 55 * s, by + 55 * s, 7 * s, 12 * s),
                  '#6B4220', alfa)


def tas(ctx, x, y, s=1.0):
    boya(ctx, lambda c: elips(c, x, y - 55 * s, 110 * s, 65 * s), '#9AA3AE', boyut=200 * s)
    dolgu(ctx, lambda c: elips(c, x - 35 * s, y - 85 * s, 30 * s, 14 * s), '#C9D0D8')


def nota(ctx, t, yerler, boyut=80):
    for i, (nx, ny) in enumerate(yerler):
        yazi(ctx, '♪' if i % 2 else '♫', nx + 15 * math.sin(t * 2 + i),
             ny + 20 * math.sin(t * 3 + i), boyut,
             renk=['#FF5FA2', '#3EC1F3', '#B66DFF', '#7BD94A'][i % 4], agirlik='DejaVu Sans')


def ekran_yazisi(metin, t0, t1, x, y, boyut=170, renk='#FFD93B', aci=-0.06):
    def f(ctx, t):
        if t0 <= t <= t1:
            f_ = max(0.02, min(1, (t - t0) / 0.18))
            s = 1 + 0.35 * math.sin(f_ * math.pi) if f_ < 1 else 1 + 0.04 * math.sin(t * 9)
            yazi(ctx, metin, x, y, boyut, renk=renk, olcek=s * f_, aci=aci,
                 kontur='#3B2314')
    return f


# ================================================================== JENERİK

def e01():
    def ust(ctx, t):
        if t > 0.6:
            f = min(1, (t - 0.6) / 0.6)
            s = 1 + 0.25 * math.sin(f * math.pi) if f < 1 else 1 + 0.03 * math.sin(t * 3)
            yazi(ctx, 'Pofi ve Tosbi', 960, 340, 190, olcek=s * f, aci=-0.03,
                 renkli=True, t=t)
        if t > 2.0:
            f = min(1, (t - 2.0) / 0.5)
            yazi(ctx, 'Her Yer Köpük Oldu!', 960, 525, 96, renk='#FFFFFF',
                 olcek=f, kontur='#E8432E', kalin=17)

    def arka(ctx, t):
        kopuk.baloncuklar(ctx, t, 100, 1820, 1100, n=16, hiz=110, rmin=14, rmax=40, yukseklik=1000)
        kuslar(ctx, t, -200, 200)
    c = Cekim('e01', 7.0, bahce_m(), kaydir(0, 7, (820, 560, 1.12), (1100, 560, 1.12)),
              arka=arka, ust=ust, solma=(0.6, 0.0))
    c.efekt('kuslar', 0.0, 0.5)
    return c


# ================================================================== SAHNE 1

def c01():
    """Son damlalar, güneş, gökkuşağı."""
    def arka(ctx, t):
        yagmur(ctx, t, max(0.0, 1 - t / 3.0))
        if t > 3.0:
            kuslar(ctx, t - 3.0, -200, 220)
    c = Cekim('c01', 5.0, bahce_m(gokkusagi_=lambda t: min(1, max(0, (t - 1.8) / 2.2))),
              kaydir(0, 5, (1000, 520, 1.15), (1050, 500, 1.2)), arka=arka,
              ust=lambda ctx, t: (ctx.set_source_rgba(0.2, 0.25, 0.4, 0.25 * max(0, 1 - t / 2.5)),
                                  ctx.paint()))
    c.efekt('yagmur_dinme', 0.0, 0.6)
    c.efekt('kuslar', 3.0, 0.45)
    return c


def c02():
    """Pofi kapıdan fırlar: "Yağmur bitti! Su birikintisi zamanı!" Çizmeler ters."""
    varis = 1.6
    px = lambda t: ak(t, [(0, 140), (varis, 640)])

    def ppoz(t):
        k = 1.0 if t < varis else max(0, 1 - (t - varis) * 3)
        d = dict(kos(t, 15, 0.14, k), cizme=-1, yuz=0.3, bak=(0.6, -0.1), gulum=0.95, kas=0.5)
        if t > varis:
            d['kol_sol'] = (2.6 + 0.2 * math.sin(t * 9), 0.3)
            d['kol_sag'] = (2.6 + 0.2 * math.sin(t * 9 + 1), 0.3)
            d['bob_ek'] = -abs(math.sin(t * 6)) * 30
        return d
    c = Cekim('c02', 5.6, bahce_m(),
              kameralar([(0, (700, 560, 1.15)), (3.7, (640, 905, 2.6))]),
              oyuncular=[Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz)],
              arka=golgeler(px))
    c.efekt('kosma', 0.0, 0.7)
    c.efekt('kahkaha', 3.75, 0.5)
    c.replik('pofi', 'c02_pofi.mp3', 0.7)
    return c


def c03():
    """Tosbi şemsiyesini kapatır: "Pofi, çizmelerin ters." Pofi: "Böylesi daha hızlı!" """
    c = Cekim('c03', 6.4, bahce_m(), sabit(930, 560, 1.12))
    b1 = 0.9
    c.replik('tosbi', 'c03_tosbi.mp3', b1)
    b2 = 3.2
    c.replik('pofi', 'c03_pofi.mp3', b2)
    geri = b2 + 1.3
    px = lambda t: ak(t, [(geri, 640), (6.4, 130)])

    def ppoz(t):
        omuz = zarf(t, b2 - 0.4, b2 + 1.2, 0.2, 0.2)
        k = 1.0 if t > geri else 0.0
        d = dict(POFI_BAK, cizme=-1, gulum=0.9, kas=0.4 + 0.4 * omuz,
                 bas_egim_ek=0.12 * omuz)
        if omuz > 0.2:
            d['sol_hedef'] = (-150, -330 - 40 * omuz)
            d['sag_hedef'] = (150, -330 - 40 * omuz)
        if k:
            d.update(kos(t, 17, -0.1, 1.0))
        return d

    def tpoz(t):
        bak = zarf(t, 0.6, 3.0, 0.3, 0.3)
        return dict(TOSBI_BAK, bak=(-0.6, 0.9 * bak), bas_egim_ek=0.1 * bak, kas=0.3,
                    gulum=0.25, sag_hedef=(120, -230))

    def on(ctx, t, el):
        x, y = el['tosbi']['sag']
        semsiye(ctx, x, y + 10, 0.85, aci=0.15, acik=ak(t, [(0.0, 1.0), (0.8, 0.0)]))
    c.oyuncular = [Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz),
                   Oyuncu('tosbi', 1260, ZEMIN, 0.95, poz=tpoz)]
    c.arka = golgeler(px, 1260)
    c.on = on
    return c


def c04():
    """Pofi dev birikintiye zıplar — ŞLAP! Çamur Tosbi'nin gözlüğüne."""
    sl = 1.9
    px = lambda t: ak(t, [(0, 150), (1.0, 640), (sl, BIRIK_X - 20)])
    py = lambda t: (ZEMIN if t < 1.0 else BIRIK_Y + 5) + ziplama(t, 1.0, sl, 230)

    def ppoz(t):
        if t < 1.0:
            return dict(kos(t, 15, 0.14), cizme=-1, gulum=0.95, kas=0.6, yuz=0.3, bak=(0.7, 0))
        d = dict(cizme=-1, gulum=0.95, kas=0.7, mutlu=1.0 if t > sl + 0.2 else 0.0,
                 camur=0.0 if t < sl else min(0.55, (t - sl) * 3),
                 kol_sol=(2.7, 0.3), kol_sag=(2.7, 0.3))
        if t > sl:
            d['bob_ek'] = -abs(math.sin((t - sl) * 7)) * 25 * max(0, 1 - (t - sl) / 2.5)
        return d

    def tpoz(t):
        don = zarf(t, sl + 0.3, 9, 0.05, 0.1)
        return dict(TOSBI_BAK, gulum=lerp(0.5, 0.0, don), kas=-0.2 * don,
                    egim_ek=-0.05 * don, camur=0.18 * don)

    def on(ctx, t, el):
        camur_sicrama(ctx, BIRIK_X, BIRIK_Y - 20, (t - sl) / 1.1, 1.3, tohum=4)
        if t > sl + 0.3:
            camur_gozluk(ctx, el, 'tosbi', 0.95)
    c = Cekim('c04', 5.4, bahce_m(halka=sl), sabit(1000, 560, 1.08),
              oyuncular=[Oyuncu('tosbi', 1380, ZEMIN, 0.95, poz=tpoz),
                         Oyuncu('pofi', px, py, 0.95, poz=ppoz, katman=1)],
              arka=golgeler(1380), on=on,
              ust=ekran_yazisi('ŞLAP!', sl, sl + 1.4, 960, 300, 220))
    c.efekt('zipla', 1.0, 0.6)
    c.efekt('slap', sl, 1.0)
    return c


def c05():
    """Yakın plan: Tosbi gözlüğünü yavaşça siler. "Teşekkürler Pofi." """
    c = Cekim('c05', 4.9, bahce_m(), sabit(1380, 470, 2.0))
    c.replik('tosbi', 'c05_tosbi.mp3', 3.3)

    def tpoz(t):
        return dict(yuz=-0.05, bak=(0, 0.05), gulum=0.0, kas=-0.1, kirp=0.42,
                    el_gozluk=zarf(t, 0.4, 3.1, 0.5, 0.4), camur=0.18, kirp_yok=False)

    def on(ctx, t, el):
        camur_gozluk(ctx, el, 'tosbi', 0.95, alfa=ak(t, [(0.8, 1.0), (2.9, 0.0)]))
    c.oyuncular = [Oyuncu('tosbi', 1380, ZEMIN, 0.95, poz=tpoz)]
    c.on = on
    return c


def c06():
    """Tosbi kabuğunun üstünde kızak gibi kayar; Pofi karnının üstüne çamura dalar."""
    S = 0.95
    kay0, kay1 = 0.6, 2.6
    dal0, dal1 = 4.9, 5.5
    c = Cekim('c06', 8.0, bahce_m(halka=dal1), sabit(960, 560, 1.05))
    c.replik('tosbi', 'c06_tosbi.mp3', 0.9)
    c.replik('pofi', 'c06_pofi.mp3', 3.0)
    tx = lambda t: ak(t, [(kay0, 1450), (kay1 + 0.6, -500)])
    ty = lambda t: ZEMIN if t < kay0 - 0.25 else ZEMIN - 165 * S

    def tpoz(t):
        if t < kay0 - 0.25:
            return dict(TOSBI_BAK, gulum=0.9, mutlu=1.0, camur=0.25)
        return dict(egim=-1.57, yuz=0.0, gulum=1.0, kas=0.7, camur=lerp(0.25, 0.9, min(1, t / kay1)),
                    kol_sol=(2.9, 0.2), kol_sag=(2.9, 0.2), bob=-6 * math.sin(t * 20))

    px = lambda t: ak(t, [(dal0, 1150), (dal1, BIRIK_X)])
    py = lambda t: ZEMIN + ziplama(t, dal0, dal1, 200)

    def ppoz(t):
        if t > dal1:
            return dict(gizli=True)
        d = dict(cizme=-1, yuz=-0.3, bak=(-0.7, 0), gulum=0.95, kas=0.7, camur=0.55,
                 kol_sol=(2.5, 0.3), kol_sag=(2.5, 0.3))
        if t > dal0:
            d['egim'] = -math.pi * (t - dal0) / (dal1 - dal0)
        else:
            d['bob_ek'] = -abs(math.sin(t * 7)) * 18
        return d

    def on(ctx, t, el):
        camur_sicrama(ctx, 900, BIRIK_Y - 10, (t - 1.2) / 1.0, 1.0, tohum=7)
        if t > dal1:
            ctx.save()
            ctx.rectangle(-500, -500, 3000, BIRIK_Y - 20 + 500)
            ctx.clip()
            KARAKTER['pofi'](ctx, BIRIK_X, BIRIK_Y - 185 * S, S,
                             dict(egim=math.pi + 0.18 * math.sin(t * 9), cizme=-1, camur=1.0,
                                  yuru=1.0, adim=t * 12))
            ctx.restore()
            birikinti(ctx, BIRIK_X, BIRIK_Y, 620, 110, t, 1.0)
            dolgu(ctx, lambda cc: elips(cc, BIRIK_X, BIRIK_Y - 22, 150, 26), '#6B4220')
        camur_sicrama(ctx, BIRIK_X, BIRIK_Y - 20, (t - dal1) / 1.1, 1.4, tohum=11)
    c.oyuncular = [Oyuncu('tosbi', tx, ty, S, poz=tpoz),
                   Oyuncu('pofi', px, py, S, poz=ppoz, katman=1)]
    c.on = on
    c.efekt('kayma', kay0, 0.8)
    c.efekt('slap', dal1, 0.9)
    return c


def c07():
    """Şarkı 1: Çamur Dansı — çamurda zıplama, ayak izleri, kuyruk fırçası."""
    b = 1.3
    c = Cekim('c07', 12.6, bahce_m(), kaydir(0, 12.6, (960, 600, 1.08), (960, 580, 1.14)))
    c.replik(('pofi', 'tosbi'), 'c07_ikisi.mp3', b)
    vurus = 0.48

    def p(faz, tosbi_=False):
        def f(t):
            v = (t + faz) / vurus
            zip_ = abs(math.sin(v * math.pi))
            el = 2.2 + 0.45 * math.sin(v * math.pi)
            d = dict(gulum=0.95, kas=0.6, camur=1.0, bob_ek=-55 * zip_,
                     egim=0.12 * math.sin(v * math.pi / 2),
                     kol_sol=(el, 0.4), kol_sag=(4.4 - el, 0.4),
                     mutlu=1.0 if int(v) % 6 in (4, 5) else 0.0,
                     yuz=0.35 * math.sin(v * math.pi / 4), cizme=0 if tosbi_ else -1)
            d['bak'] = (d['yuz'] * 2, -0.1)
            return d
        return f
    px = lambda t: 720 + 110 * math.sin(t * 0.9)
    tx = lambda t: 1210 - 110 * math.sin(t * 0.9 + 0.5)

    def arka(ctx, t):
        # ayak izleri
        rnd = random.Random(3)
        for i in range(int(t / vurus)):
            for x0 in (px(i * vurus), tx(i * vurus)):
                xx = x0 + rnd.uniform(-60, 60)
                yy = ZEMIN + rnd.uniform(-10, 40)
                dolgu(ctx, lambda cc, xx=xx, yy=yy: elips(cc, xx, yy, 22, 9), '#6B4220', 0.8)
        golgeler(px, tx)(ctx, t)

    def on(ctx, t, el):
        k = int(t / vurus)
        for i in range(max(0, k - 2), k + 1):
            f = (t - i * vurus) / 0.9
            camur_sicrama(ctx, px(i * vurus) - 140, ZEMIN - 120, f, 0.55, tohum=i)
            if i % 2:
                camur_sicrama(ctx, tx(i * vurus), ZEMIN - 10, f, 0.5, tohum=i + 50)
        nota(ctx, t, ((260, 260), (1650, 230), (1500, 480), (380, 520)))
    c.oyuncular = [Oyuncu('pofi', px, ZEMIN, 0.92, poz=p(0)),
                   Oyuncu('tosbi', tx, ZEMIN, 0.92, poz=p(vurus / 2, True))]
    c.arka = arka
    c.on = on
    return c


def camur_yigini(ctx, x, y, s, t, goz=1.0, agiz=0.0, kirp=0.0):
    """Gözleri kırpan çamur yığını (çamura bulanmış Tosbi)."""
    def sek(c):
        from cizim import yol
        yol(c, [(x - 220 * s, y), (x - 190 * s, y - 160 * s), (x - 90 * s, y - 300 * s),
                (x + 10 * s, y - 330 * s), (x + 130 * s, y - 260 * s), (x + 210 * s, y - 120 * s),
                (x + 230 * s, y)])
    boya(ctx, sek, '#7A4A26', boyut=400 * s)
    for k in range(5):
        dolgu(ctx, lambda c, k=k: elips(c, x - 150 * s + k * 70 * s, y - 60 * s - (k % 2) * 90 * s,
                                        28 * s, 18 * s), '#5E3818')
    if goz > 0:
        for sx in (-1, 1):
            gx, gy = x + sx * 58 * s, y - 215 * s
            elips(ctx, gx, gy, 30 * s, 30 * s * (1 - 0.92 * kirp))
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
            if kirp < 0.6:
                dolgu(ctx, lambda c, gx=gx, gy=gy: elips(c, gx + 4 * s, gy + 3 * s, 14 * s, 15 * s),
                      '#2A1A14')
            ctx.new_path()
            ctx.arc(gx, gy, 46 * s, 0, 2 * math.pi)
            ctx.set_source_rgb(*hex2rgb('#A87336'))
            ctx.set_line_width(7 * s)
            ctx.stroke()
        if agiz > 0.05:
            dolgu(ctx, lambda c: elips(c, x, y - 130 * s, 26 * s, 26 * s * agiz), '#3A1A0E')


def c08():
    """Pofi taşa konuşur; arkasındaki çamur yığını göz kırpar: Tosbi!"""
    c = Cekim('c08', 6.0, bahce_m(), sabit(820, 600, 1.25))
    c.replik('pofi', 'c08_pofi_1.mp3', 0.4)
    c.replik('tosbi', 'c08_tosbi.mp3', 2.4)
    don = 3.4
    c.replik('pofi', 'c08_pofi_2.mp3', don + 0.05)

    def ppoz(t):
        d = dict(camur=1.0, cizme=-1, yon=-1 if t < don else 1, yuz=0.3, bak=(0.6, 0),
                 kas=0.4, gulum=0.3, sag_hedef=(140, -420) if t < 2.2 else None)
        if t > don:
            d.update(kas=1.0, gulum=0.2, agiz=0.8, kol_sol=(2.8, 0.2), kol_sag=(2.8, 0.2),
                     bob_ek=ziplama(t, don, don + 0.8, 170))
        return {k: v for k, v in d.items() if v is not None}

    def arka(ctx, t):
        tas(ctx, 470, ZEMIN + 5, 1.0)

    def on(ctx, t, el):
        a, _ = c.agiz('tosbi', t)
        kirp = 1.0 if (1.6 < t < 1.75 or 4.6 < t < 4.75) else 0.0
        camur_yigini(ctx, 1060, ZEMIN + 10, 0.9, t, agiz=a, kirp=kirp)
    c.oyuncular = [Oyuncu('pofi', 760, ZEMIN, 0.95, poz=ppoz)]
    c.arka = arka
    c.on = on
    return c


def masa_ciz(ctx, t, x=MASA_X + 380, w=520, cay=True, simitler=False):
    masa(ctx, x, MASA_Y, w)
    if cay:
        cay_bardagi(ctx, x + 140, MASA_Y - 6, 1.1)
        buhar(ctx, x + 140, MASA_Y - 80, t, 2, 0.5, 0.5)
    if simitler:
        tepsi(ctx, x - 90, MASA_Y - 8, 220, 'altin', 3, 34)


def c09():
    """İki çamur canavarı Dede'ye yaklaşır; Dede korkmuş gibi yapar."""
    c = Cekim('c09', 9.6, bahce_m(birikinti_=False), sabit(1000, 540, 1.05))
    c.replik(('pofi', 'tosbi'), 'c09_ikisi.mp3', 0.9)
    b = 4.9
    c.replik('dede', 'c09_dede.mp3', b)
    px = lambda t: ak(t, [(0, 300), (2.6, 880)])
    tx = lambda t: ak(t, [(0, -60), (2.6, 470)])

    def canavar(t, tosbi_=False):
        yur = 1.0 if t < 2.6 else 0.0
        d = dict(camur=1.0, yuru=yur, adim=t * 6, kas=-0.8, gulum=-0.2,
                 kol_sol=(2.6 + 0.15 * math.sin(t * 5), 0.9), kol_sag=(2.6 + 0.15 * math.sin(t * 5 + 1), 0.9),
                 yuz=0.4, bak=(0.8, 0), egim=0.06 * math.sin(t * 3))
        if not tosbi_:
            d['cizme'] = -1
        return d

    def dpoz(t):
        kork = zarf(t, b - 0.1, 9.6, 0.2, 0.1)
        return dict(yuz=-0.35, bak=(-0.8, 0), kas=0.9 * kork, gulum=lerp(0.5, -0.2, kork),
                    sol_hedef=(-60, -440) if kork > 0.3 else None,
                    sag_hedef=(60, -440) if kork > 0.3 else (90, -330),
                    egim_ek=0.08 * kork, bob_ek=-4 * math.sin(t * 25) * kork)

    def on(ctx, t, el):
        masa_ciz(ctx, t, x=1450, cay=True)

    def dp(t):
        return {k: v for k, v in dpoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.92, poz=lambda t: canavar(t, True)),
                   Oyuncu('pofi', px, ZEMIN, 0.92, poz=canavar, katman=1),
                   Oyuncu('dede', 1450, 1010, 0.9, poz=dp)]
    c.arka = golgeler(px, tx)
    c.on = on
    return c


def c10():
    """Pofi kahkaha atar; Dede kuyruğa bakar."""
    c = Cekim('c10', 6.3, bahce_m(birikinti_=False), sabit(1130, 520, 1.3))
    c.replik('pofi', 'c10_pofi.mp3', 0.3)
    b = 2.2
    c.replik('dede', 'c10_dede.mp3', b)

    def ppoz(t):
        don = t > b + 1.4
        return dict(camur=1.0, cizme=-1, gulum=1.0, kas=0.6, mutlu=1.0 if t < 1.9 else 0.0,
                    yuz=0.4, bak=(0.8, -0.1), bob_ek=-abs(math.sin(t * 8)) * 12,
                    yon=-1 if don else 1, egim_ek=0.08 * math.sin(t * 10) if don else 0)

    def dpoz(t):
        bak = zarf(t, b, 9, 0.3, 0.1)
        return dict(yuz=-0.4, bak=(-0.8, 0.6 * bak), gulum=0.8, kas=0.4 * bak,
                    sag_hedef=(80, -470) if 1.4 < t < b + 0.6 else (90, -330),
                    bas_egim_ek=-0.1 * bak)

    def on(ctx, t, el):
        masa_ciz(ctx, t, x=1450)
    c.oyuncular = [Oyuncu('pofi', 900, ZEMIN, 0.92, poz=ppoz),
                   Oyuncu('dede', 1450, 1010, 0.9, poz=dpoz)]
    c.arka = golgeler(900)
    c.on = on
    return c


# ================================================================== SAHNE 2

def anne_havlu(ctx, el, t, dus=None, ad='anne'):
    if dus is None or t < dus:
        x, y = el[ad]['sol']
        x2, y2 = el[ad]['sag']
        havlu_yigini(ctx, (x + x2) / 2, (y + y2) / 2 + 30, 0.8)
    else:
        f = min(1.0, (t - dus) / 0.45)
        havlu_yigini(ctx, 420 + 40 * f, lerp(780, 1010, f * f), 0.8, aci=0.6 * f)


def c11():
    """Anne kapıda, kucağında havlular; çamur canavarlarını görünce havlular düşer."""
    c = Cekim('c11', 6.4, bahce_m(), sabit(760, 560, 1.12))
    c.replik('anne', 'c11_anne_1.mp3', 0.3)
    dus = 3.3
    c.replik('anne', 'c11_anne_2.mp3', dus + 0.3)

    def apoz(t):
        sok = zarf(t, dus - 0.1, 9, 0.15, 0.1)
        d = dict(yuz=0.3 if t < dus else 0.5, bak=(0.6 - 0.4 * (t < dus), 0), kas=0.9 * sok,
                 gulum=lerp(0.7, 0.0, sok), bas_egim_ek=-0.06 * sok)
        if t < dus:
            d['sol_hedef'], d['sag_hedef'] = (-70, -250), (70, -250)
        else:
            d['sol_hedef'], d['sag_hedef'] = (-60, -430), (60, -430)
        return d

    def on(ctx, t, el):
        anne_havlu(ctx, el, t, dus)
    c.oyuncular = [Oyuncu('anne', 380, 1000, 0.85, poz=apoz),
                   Oyuncu('pofi', 960, ZEMIN, 0.92, poz=lambda t: dict(camur=1.0, cizme=-1, yuz=-0.4, bak=(-0.8, 0), gulum=0.9)),
                   Oyuncu('tosbi', 1260, ZEMIN, 0.92, poz=lambda t: dict(camur=1.0, yuz=-0.4, bak=(-0.8, 0), gulum=0.8))]
    c.arka = golgeler(380, 960, 1260)
    c.on = on
    return c


def c12():
    """Pofi kollarını açar, çamur damlar: "Biziz Anne! Çamur canavarları!" """
    c = Cekim('c12', 4.0, bahce_m(), sabit(960, 470, 1.6))
    c.replik('pofi', 'c12_pofi.mp3', 0.3)

    def ppoz(t):
        ac = zarf(t, 0.2, 9, 0.3, 0.1)
        return dict(camur=1.0, cizme=-1, yuz=-0.35, bak=(-0.7, -0.1), gulum=0.95, kas=0.6,
                    kol_sol=(lerp(0.3, 2.0, ac), 0.3), kol_sag=(lerp(0.3, 2.0, ac), 0.3),
                    bob_ek=-abs(math.sin(t * 5)) * 10)

    def on(ctx, t, el):
        for k, ad in enumerate(('sol', 'sag')):
            x, y = el['pofi'][ad]
            for i in range(3):
                f = ((t * 1.3 + i * 0.33 + k * 0.17) % 1)
                dolgu(ctx, lambda cc, f=f: elips(cc, x, y + 30 + f * 300, 9, 13), '#6B4220', 1 - f)
    c.oyuncular = [Oyuncu('pofi', 960, ZEMIN, 0.95, poz=ppoz)]
    c.on = on
    return c


def c13():
    """Anne gülümser, ellerini beline koyar: "Canavarlar da banyo yapar…" """
    c = Cekim('c13', 4.4, bahce_m(), sabit(540, 520, 1.32))
    c.replik('anne', 'c13_anne.mp3', 0.4)

    def apoz(t):
        return dict(yuz=0.35, bak=(0.7, 0), gulum=0.9, kas=0.3,
                    sol_hedef=(-125, -150), sag_hedef=(125, -150),
                    bas_egim_ek=0.05 * math.sin(t * 3))

    def on(ctx, t, el):
        havlu_yigini(ctx, 460, 1010, 0.8, aci=0.6)
    c.oyuncular = [Oyuncu('anne', 520, 1000, 0.85, poz=apoz)]
    c.on = on
    return c


def c14():
    """Pofi sevinçle zıplar; Tosbi donakalır: "Ba… banyo mu?" """
    c = Cekim('c14', 4.6, bahce_m(), sabit(1110, 540, 1.25))
    c.replik('pofi', 'c14_pofi.mp3', 0.2)
    b = 2.2
    c.replik('tosbi', 'c14_tosbi.mp3', b)

    def ppoz(t):
        return dict(camur=1.0, cizme=-1, gulum=1.0, kas=0.7, mutlu=1.0,
                    kol_sol=(2.8, 0.3), kol_sag=(2.8, 0.3),
                    bob_ek=-abs(math.sin(t * 6.5)) * 60)

    def tpoz(t):
        don = zarf(t, 0.9, 9, 0.1, 0.1)
        return dict(camur=1.0, yuz=-0.1, bak=(0, 0), kas=1.0 * don, gulum=lerp(0.6, -0.4, don),
                    agiz=0.35 * don if not (b < t < b + 1.7) else None,
                    egim=-0.04 * don + 0.02 * math.sin(t * 40) * don,
                    sol_hedef=(-60, -210), sag_hedef=(60, -210))

    def on(ctx, t, el):
        if t > 1.2:
            bx, by = el['tosbi']['bas']
            f = ((t - 1.2) * 0.8) % 1
            damla(ctx, bx + 140, by - 80 + f * 90, 14, 1 - f * 0.6)

    def tp(t):
        return {k: v for k, v in tpoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 880, ZEMIN, 0.92, poz=ppoz),
                   Oyuncu('tosbi', 1300, ZEMIN, 0.92, poz=tp)]
    c.arka = golgeler(880, 1300)
    c.on = on
    return c


def c15():
    """Tosbi kabuğuna çekilir — fıt! "Tosbi şu an evde değil…" """
    c = Cekim('c15', 5.6, bahce_m(), sabit(1300, 690, 1.55))
    b = 1.6
    c.replik('tosbi', 'c15_tosbi.mp3', b)

    def tpoz(t):
        return dict(camur=1.0, saklan=ak(t, [(0.3, 0.0), (0.55, 0.5), (0.85, 1.0)]),
                    kas=0.6, gulum=-0.2, delik_goz=0.0)
    c.oyuncular = [Oyuncu('tosbi', 1300, ZEMIN, 0.92, poz=tpoz)]
    c.arka = golgeler(1300)
    c.efekt('fit', 0.3, 0.9)
    return c


def c16():
    """Pofi kabuğa tıklar; delikten iki göz: "Kabuk kendi kendini temizler." """
    c = Cekim('c16', 9.4, bahce_m(), sabit(1110, 690, 1.45))
    c.efekt('tok_tok', 0.5, 0.8)
    b1 = 1.3
    c.replik('pofi', 'c16_pofi.mp3', b1)
    b2 = b1 + 2.4
    c.replik('tosbi', 'c16_tosbi.mp3', b2)

    def ppoz(t):
        tik = zarf(t, 0.3, 1.1, 0.15, 0.2)
        d = dict(camur=1.0, cizme=-1, yuz=0.35, bak=(0.6, 0.5), kas=0.3, gulum=0.4,
                 egim_ek=0.12 * tik + 0.08 * zarf(t, b1, b2, 0.3, 0.3),
                 bas_egim_ek=0.1 * zarf(t, b1, 99, 0.4, 0.1))
        if tik > 0.1:
            d['sag_hedef'] = (250, -200 + 25 * math.sin(t * 25))
        return d

    def tpoz(t):
        return dict(camur=1.0, saklan=1.0, delik_goz=zarf(t, 0.9, 99, 0.3, 0.1),
                    bak=(-0.8 if t < b2 + 2.5 else 0.6 * math.sin(t * 2), 0))
    c.oyuncular = [Oyuncu('pofi', 860, ZEMIN, 0.92, poz=ppoz),
                   Oyuncu('tosbi', 1300, ZEMIN, 0.92, poz=tpoz)]
    c.arka = golgeler(860, 1300)
    return c


def c17():
    """Dede Anne'ye göz kırpar; kabuktan bir çamur parçası "şap" diye düşer."""
    c = Cekim('c17', 4.6, bahce_m(), sabit(960, 540, 1.05))
    c.replik('dede', 'c17_dede.mp3', 0.5)
    sap = 2.7
    c.efekt('camur_topu', sap + 0.35, 0.8)

    def dpoz(t):
        kirp = 1.0 if 2.2 < t < 2.6 else 0.0
        return dict(yuz=0.3, bak=(0.7, 0), gulum=0.85, kas=0.5, kirp=kirp, kirp_yok=False,
                    bas_egim_ek=0.12 * zarf(t, 2.0, 2.9, 0.2, 0.2), sag_hedef=(90, -330))

    def apoz(t):
        return dict(yuz=-0.35, bak=(-0.7, 0), gulum=0.9, kas=0.3, sol_hedef=(-125, -150),
                    sag_hedef=(125, -150))

    def on(ctx, t, el):
        f = min(1.0, max(0.0, (t - sap) / 0.35))
        if t > sap:
            camur_lekesi(ctx, 1210 + 40 * f, lerp(800, ZEMIN, f * f), 26, tohum=9)
    c.oyuncular = [Oyuncu('dede', 380, 1010, 0.88, poz=dpoz),
                   Oyuncu('anne', 650, 1000, 0.85, poz=apoz),
                   Oyuncu('pofi', 1530, ZEMIN, 0.85, poz=lambda t: dict(camur=1.0, cizme=-1, yuz=-0.3, bak=(-0.7, 0.3), gulum=0.4)),
                   Oyuncu('tosbi', 1200, ZEMIN, 0.85, poz=lambda t: dict(camur=1.0, saklan=1.0, delik_goz=1.0, bak=(-0.6, 0)))]
    c.arka = golgeler(1200, 1530)
    c.on = on
    return c


# ================================================================== SAHNE 3

def c18():
    """Anne kabuğu almaya eğilir; kabuktan bacaklar çıkar, Tosbi şimşek gibi kaçar."""
    c = Cekim('c18', 4.6, bahce_m(), sabit(1000, 560, 1.12))
    cik = 1.6
    kac = 2.0
    tx = lambda t: ak(t, [(kac, 1060), (kac + 0.75, -400)])

    def apoz(t):
        eg = zarf(t, 0.3, cik + 0.3, 0.6, 0.2)
        sok = zarf(t, cik + 0.2, 9, 0.1, 0.1)
        return dict(yuz=-0.4, bak=(-0.7, 0.6 * eg), egim=-0.28 * eg, gulum=lerp(0.8, 0.0, sok),
                    kas=1.0 * sok, sol_hedef=(-150, -60) if eg > 0.4 else None,
                    sag_hedef=(-60, -60) if eg > 0.4 else None, agiz=0.5 * sok)

    def tpoz(t):
        ay = zarf(t, cik, 99, 0.25, 0.1)
        return dict(camur=1.0, saklan=1.0, kabuk_ayak=ay, yuru=ay, adim=t * 30,
                    delik_goz=ay, bak=(-0.8, 0), egim=-0.1 * (t > kac))

    def on(ctx, t, el):
        for i in range(5):
            f = (t - kac - i * 0.1) / 0.9
            if 0 < f < 1:
                duman(ctx, 1060 - i * 280, ZEMIN - 30, f, 0.9)

    def ap(t):
        return {k: v for k, v in apoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('anne', 1400, 1000, 0.85, poz=ap),
                   Oyuncu('tosbi', tx, ZEMIN, 0.85, poz=tpoz, katman=1)]
    c.arka = golgeler(1400)
    c.on = on
    c.efekt('kahkaha', cik, 0.6)
    c.efekt('kosma_hizli', kac - 0.1, 0.9)
    return c


def c19():
    """Pofi'nin ağzı açık kalır: "Tosbi koşuyor! Tosbi hiç koşmaz ki!" """
    c = Cekim('c19', 4.1, bahce_m(), sabit(800, 460, 1.7))
    c.replik('pofi', 'c19_pofi.mp3', 0.9)

    def ppoz(t):
        return dict(camur=1.0, cizme=-1, yuz=-0.25, bak=(-0.8, 0), kas=1.0, gulum=0.2,
                    agiz=0.7 if t < 0.9 else None, sol_hedef=(-110, -420), sag_hedef=(110, -420),
                    bas_egim_ek=0.05 * math.sin(t * 2))

    def pp(t):
        return {k: v for k, v in ppoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 800, ZEMIN, 0.95, poz=pp)]
    return c


def c20():
    """Kovalamaca: Tosbi domatesler arasında fide kılığına girer; domates kayar."""
    c = Cekim('c20', 10.0, bahce_m(birikinti_=False), sabit(1340, 600, 1.18))
    TX = 1560
    dur = 1.4
    kayma = 6.0
    kac = 8.3
    tx = lambda t: ak(t, [(0, 600), (dur, TX)]) if t < kac else ak(t, [(kac, TX), (kac + 0.7, 2300)])
    px = lambda t: ak(t, [(2.6, 600), (5.2, 2350)])

    def tpoz(t):
        ay = 1.0 if t < dur else (zarf(t, kac - 0.2, 99, 0.2, 0.1) if t > dur + 0.3 else 1 - (t - dur) / 0.3)
        return dict(camur=1.0, saklan=1.0, kabuk_ayak=max(0, ay), yuru=max(0, ay), adim=t * 30,
                    delik_goz=zarf(t, kayma + 1.3, 99, 0.2, 0.1),
                    bak=(0.0 if t < kayma + 1.6 else 0.8, 0.5))

    def ppoz(t):
        return dict(kos(t, 16, 0.12), camur=1.0, cizme=-1, yuz=0.3,
                    bak=(0.4 * math.sin(t * 4), -0.2), kas=0.5, gulum=0.4)

    def on(ctx, t, el):
        if dur + 0.2 < t:
            f = min(1, max(0, (t - kayma) / 1.4))
            yy = ZEMIN - 0.85 * 290 - 30
            if t < kayma + 1.4:
                domates(ctx, TX + 120 * f * f, yy + 260 * f ** 3, 52, aci=2.0 * f)
            else:
                domates(ctx, TX + 120, yy + 260, 52, aci=2.0)
        if dur - 0.05 < t < dur + 0.3:
            yildizlar(ctx, TX, ZEMIN - 300, t, 140, 6, s=0.7)
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.85, poz=tpoz),
                   Oyuncu('pofi', px, ZEMIN, 0.92, poz=ppoz, katman=1)]
    c.on = on
    c.efekt('kosma_hizli', 0.0, 0.8)
    c.efekt('pop', dur + 0.1, 0.7)
    c.efekt('kosma', 2.6, 0.6)
    c.efekt('pop', kayma + 1.4, 0.6)
    c.efekt('kosma_hizli', kac, 0.8)
    return c


SAKSI_X = (1080, 1300, 1520)
SAKLI_X = 1740


def saksilar(ctx, t, haric=None):
    for x in SAKSI_X:
        saksi(ctx, x, ZEMIN + 10, 1.0)


def c21():
    """Tosbi saksı kılığında; Pofi parmağıyla sayar: "Bir, iki, üç… dört?" """
    c = Cekim('c21', 8.0, bahce_m(birikinti_=False), sabit(1280, 610, 1.2))
    b = 0.4
    c.replik('pofi', 'c21_pofi.mp3', b)
    sayi = [b + kz('c21_pofi', i) for i in range(4)]
    hedefler = list(SAKSI_X) + [SAKLI_X]

    def ppoz(t):
        i = sum(1 for s in sayi if t >= s) - 1
        d = dict(camur=1.0, cizme=-1, yuz=0.4, bak=(0.8, 0.3), gulum=0.5, kas=0.3 + 0.5 * (i == 3))
        if i >= 0:
            hx = hedefler[i]
            d['sag_hedef'] = ((hx - 700) / 0.92 * 0.22 + 120, -300)
            d['bas_egim_ek'] = 0.1 * (i == 3)
        return d

    def tpoz(t):
        return dict(camur=1.0, saklan=1.0, delik_goz=0.0)

    def on(ctx, t, el):
        saksilar(ctx, t)
        saksi(ctx, SAKLI_X, ZEMIN - 0.62 * 280, 1.0)
        for i, s in enumerate(sayi):
            if t > s:
                f = min(1, (t - s) / 0.25)
                yazi(ctx, ['1', '2', '3', '4?'][i], hedefler[i], ZEMIN - 330, 90,
                     renk=['#FFD93B', '#7BD94A', '#3EC1F3', '#FF4F6D'][i], olcek=f)
    c.oyuncular = [Oyuncu('pofi', 700, ZEMIN, 0.92, poz=ppoz),
                   Oyuncu('tosbi', SAKLI_X, ZEMIN, 0.62, poz=tpoz)]
    c.on = on
    c.efekt('pop', sayi[3], 0.6)
    return c


def c22():
    """"Dördüncü saksı" hapşırır, sardunya havaya uçar. "Buldum seni!" """
    c = Cekim('c22', 4.0, bahce_m(birikinti_=False), sabit(1450, 600, 1.25))
    hap = 0.5
    c.replik('tosbi', 'c22_tosbi.mp3', hap)
    uc = hap + 0.6
    c.replik('pofi', 'c22_pofi.mp3', 2.5)

    def ppoz(t):
        return dict(camur=1.0, cizme=-1, yuz=0.4, bak=(0.8, 0), gulum=0.95, kas=0.7,
                    sag_hedef=(220, -330) if t > 2.3 else None,
                    bob_ek=ziplama(t, 2.3, 2.8, 60))

    def tpoz(t):
        return dict(camur=1.0, saklan=1.0, delik_goz=zarf(t, uc + 0.3, 99, 0.2, 0.1),
                    bak=(-0.7, 0), bob=-25 * zarf(t, uc - 0.1, uc + 0.25, 0.05, 0.2))

    def on(ctx, t, el):
        saksilar(ctx, t)
        f = min(1.0, max(0.0, (t - uc) / 1.2))
        saksi(ctx, SAKLI_X, ZEMIN - 0.62 * 280, 1.0, cicek_dy=-900 * f + 1200 * f * f if f > 0 else 0,
              cicek_aci=3.5 * f)

    def pp(t):
        return {k: v for k, v in ppoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 1150, ZEMIN, 0.92, poz=pp),
                   Oyuncu('tosbi', SAKLI_X, ZEMIN, 0.62, poz=tpoz)]
    c.on = on
    c.ust = ekran_yazisi('HAPŞU!', uc, uc + 1.2, 1500, 260, 170, renk='#7BD94A')
    return c


def c23():
    """Tosbi kaçar, çamaşır sepetine dalar; sepet küçük adımlarla yürür."""
    c = Cekim('c23', 7.0, bahce_m(birikinti_=False), sabit(960, 560, 1.05))
    gir = 1.3
    tx = lambda t: ak(t, [(0, 1700), (gir, 1150)])
    sx = lambda t: 1150 if t < 2.0 else ak(t, [(2.0, 1150), (7.0, 350)])

    def tpoz(t):
        if t > gir:
            return dict(gizli=True)
        return dict(camur=1.0, saklan=1.0, kabuk_ayak=1.0, yuru=1.0, adim=t * 30,
                    delik_goz=1.0, bak=(-0.8, 0), yon=-1)

    def on(ctx, t, el):
        zip_ = ziplama(t, gir, gir + 0.35, 50)
        sepet(ctx, sx(t), ZEMIN + zip_, 0.9, t=t, yuru=1.0 if t > 2.0 else 0.0,
              aci=0.05 * math.sin(t * 18) * (t > 2.0))
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.8, poz=tpoz)]
    c.on = on
    c.efekt('kosma_hizli', 0.0, 0.8)
    c.efekt('pop', gir, 0.6)
    c.efekt('kosma_hizli', 2.0, 0.5)
    c.efekt('kosma_hizli', 4.4, 0.5)
    return c


def c24():
    """Baba simit poşetiyle gelir; sepet ayağına çarpar; altından çoraplı Tosbi."""
    c = Cekim('c24', 8.0, bahce_m(birikinti_=False), sabit(1040, 540, 1.15))
    carp = 2.2
    b1 = 2.8
    c.replik('baba', 'c24_baba.mp3', b1)
    kaldir0, kaldir1 = 4.2, 4.8
    b2 = 5.8
    c.replik('tosbi', 'c24_tosbi.mp3', b2)
    BX = 1420
    bx = lambda t: ak(t, [(0, 2150), (1.9, BX)])
    sx = lambda t: ak(t, [(0, 380), (carp, 1150)])
    sy = lambda t: ZEMIN - ak(t, [(kaldir0, 0.0), (kaldir1, 640.0)])

    def bpoz(t):
        d = dict(yuz=-0.35, bak=(-0.7, 0.6 if t < kaldir0 else -0.6), gulum=0.6,
                 kas=0.6 * zarf(t, carp, 9, 0.2, 0.1), yon=1)
        if t < 1.9:
            d.update(yuru=1.0, adim=t * 9)
        if t >= kaldir0 - 0.3:
            d['sol_hedef'] = (-150, -470 if t > kaldir1 else -200)
            d['sag_hedef'] = (-20, -470 if t > kaldir1 else -200)
            d['egim'] = -0.1
        return d

    def tpoz(t):
        if t < kaldir0 + 0.1:
            return dict(gizli=True)
        uta = zarf(t, b2 - 0.3, 99, 0.3, 0.1)
        return dict(camur=1.0, yuz=0.35, bak=(0.6, -0.6), gulum=0.3 + 0.3 * uta, kas=-0.4,
                    bas_egim_ek=-0.12 * uta, kol_sag=(1.9 + 0.3 * math.sin(t * 9), 1.0) if uta > 0.3 else (0.25, 0.3),
                    sol_hedef=(-30, -200))

    def on(ctx, t, el):
        if t < kaldir0:
            simit_poseti(ctx, *el['baba']['sol'], 0.8) if t < kaldir0 - 0.4 else None
            sepet(ctx, sx(t), ZEMIN, 0.9, t=t, yuru=1.0 if t < carp else 0.0)
        else:
            simit_poseti(ctx, BX - 230, 1010, 0.8, aci=-0.2)
            x1, y1 = el['baba']['sol']
            x2, y2 = el['baba']['sag']
            sepet(ctx, (x1 + x2) / 2, min(sy(t), (y1 + y2) / 2 + 290), 0.9, t=t)
            if 'tosbi' in el:
                bx_, by_ = el['tosbi']['bas']
                corap(ctx, bx_ - 50, by_ - 125, 0.85, aci=0.2)
    c.oyuncular = [Oyuncu('tosbi', 960, ZEMIN, 0.9, poz=tpoz),
                   Oyuncu('baba', bx, 1010, 0.82, poz=bpoz, katman=1)]
    c.on = on
    c.efekt('kosma_hizli', 0.0, 0.5)
    c.efekt('pop', carp, 0.8)
    c.efekt('vay', kaldir0 + 0.4, 0.6)
    return c


def c25():
    """Herkes kahkaha atar; Tosbi de kıkırdar."""
    c = Cekim('c25', 5.8, bahce_m(birikinti_=False), sabit(960, 560, 1.0))
    c.replik(('pofi', 'tosbi', 'anne', 'dede', 'baba'), 'c25_hepsi.mp3', 0.5)

    def gul(faz, extra=None):
        def f(t):
            d = dict(mutlu=1.0, gulum=1.0, kas=0.5, bob_ek=-abs(math.sin(t * 7 + faz)) * 14,
                     egim=0.06 * math.sin(t * 7 + faz), sol_hedef=(-60, -180))
            d.update(extra or {})
            return d
        return f
    cor = {}

    def on(ctx, t, el):
        bx_, by_ = el['tosbi']['bas']
        corap(ctx, bx_ - 44, by_ - 108, 0.74, aci=0.2)
    c.oyuncular = [Oyuncu('dede', 190, 1010, 0.74, poz=gul(0.0, dict(sag_hedef=(90, -330)))),
                   Oyuncu('anne', 540, 1000, 0.74, poz=gul(1.0)),
                   Oyuncu('pofi', 900, ZEMIN, 0.78, poz=gul(2.0, dict(camur=1.0, cizme=-1))),
                   Oyuncu('tosbi', 1260, ZEMIN, 0.78, poz=gul(3.0, dict(camur=1.0))),
                   Oyuncu('baba', 1680, 1010, 0.74, poz=gul(4.0))]
    c.arka = golgeler(900, 1260)
    c.on = on
    return c


def c26():
    """Tosbi parmağını kaldırır: "Ama kepimi çıkarmam!" Anne: "…duş bonesi giyersin." """
    c = Cekim('c26', 8.4, bahce_m(birikinti_=False), sabit(1000, 520, 1.3))
    c.replik('tosbi', 'c26_tosbi.mp3', 0.3)
    parmak = 0.3 + kz('c26_tosbi', 3)
    b2 = 3.9
    c.replik('anne', 'c26_anne.mp3', b2)
    bone_t = b2 + kz('c26_anne', 3)

    def tpoz(t):
        p = zarf(t, parmak - 0.2, b2 + 0.5, 0.2, 0.3)
        d = dict(camur=1.0, yuz=-0.3, bak=(-0.7, 0), kas=0.7 * p, gulum=0.3 + 0.5 * (t > bone_t),
                 nefes=1.5 * math.sin(t * 2.4) if t < 0.6 else 0.0)
        if p > 0.2:
            d['sag_hedef'] = (110, -450)
        return d

    def apoz(t):
        return dict(yuz=0.35, bak=(0.7, 0), gulum=0.9, kas=0.3,
                    bas_egim_ek=0.1 * math.sin((t - b2) * 6) * zarf(t, b2, b2 + 1.2, 0.1, 0.2),
                    sol_hedef=(-125, -150), sag_hedef=(125, -150))

    def ic(ctx, x, y, s):
        KARAKTER['tosbi'](ctx, x, y + 230 * s, 0.42 * s, dict(bone=1.0, gulum=0.9, t=c._t))

    def on(ctx, t, el):
        c._t = t
        f = zarf(t, bone_t - 0.2, 99, 0.5, 0.1)
        hayal_balonu(ctx, 1320, 230, f, ic)
    c._t = 0
    c.oyuncular = [Oyuncu('anne', 640, 1000, 0.85, poz=apoz),
                   Oyuncu('tosbi', 1150, ZEMIN, 0.92, poz=tpoz)]
    c.arka = golgeler(1150)
    c.on = on
    c.efekt('hayal', bone_t - 0.2, 0.6)
    return c


# ================================================================== SAHNE 4

def e02():
    """Banyo kapısı: aralıktan buhar."""
    def on(ctx, t, el):
        buhar(ctx, 360, 600, t, 4, 1.6, 0.6)
        buhar(ctx, 370, 400, t + 0.5, 3, 1.3, 0.5)
    c = Cekim('e02', 4.0, koridor_m(0.5), kaydir(0, 4, (400, 560, 1.5), (380, 560, 1.65)),
              on=on, solma=(0.3, 0))
    c.efekt('su_akan', 0.0, 0.7)
    c.efekt('gecis', 0.0, 0.5)
    return c


def dus_suyu(ctx, t, x=1215, y=295, hedef_y=700, genis=90, yogun=1.0):
    if yogun <= 0:
        return
    rnd = random.Random(1)
    for i in range(int(14 * yogun)):
        xx = x + rnd.uniform(-genis / 2, genis / 2)
        f = (t * 2.2 + rnd.uniform(0, 1)) % 1
        yy = y + f * (hedef_y - y)
        cizgi(ctx, [(xx, yy), (xx - 4 + (xx - x) * 0.1, yy + 40)], kalin=5, renk='#8FD8FF')


def c27():
    """Anne suyu açar, köpük şişesini gösterir: "Bir pompa köpük yeter." Çıkar."""
    c = Cekim('c27', 7.2, banyo_m(), sabit(1150, 540, 1.12))
    b = 1.2
    c.replik('anne', 'c27_anne.mp3', b)
    pompa_t = b + kz('c27_anne', 1)
    cik = b + 3.1
    ax = lambda t: ak(t, [(cik, 1560), (cik + 2.0, 2300)])

    def apoz(t):
        g = zarf(t, pompa_t - 0.3, b + 1.9, 0.3, 0.3)
        d = dict(yuz=-0.3, bak=(0.6 * g - 0.6 * (1 - g), -0.4 * g), gulum=0.9, kas=0.3)
        if t < 0.9:
            d['sol_hedef'] = (-230, -380)
        elif g > 0.2:
            d['sag_hedef'] = (140, -620)
            d['sol_hedef'] = (-60, -430)
        if t > cik:
            d.update(yuru=1.0, adim=t * 8, yon=1)
        return d

    def ppoz(t):
        return dict(camur=0.7, cizme=0, yuz=0.3, bak=(0.6, -0.5), gulum=0.95, kas=0.5,
                    kol_sol=(2.4 + 0.3 * math.sin(t * 8), 0.3), kol_sag=(2.4 + 0.3 * math.sin(t * 8 + 2), 0.3))

    def on(ctx, t, el):
        dus_suyu(ctx, t, yogun=1.0 if t < 3.0 else 0.0)
        banyo_on(ctx, t)
        kopuk.baloncuklar(ctx, t, 700, 1300, 700, n=6, hiz=60)
    c.oyuncular = [Oyuncu('pofi', 900, KUVET_Y, 0.8, poz=ppoz),
                   Oyuncu('anne', ax, BANYO_Y, 0.85, poz=apoz, katman=1)]
    c.on = on
    c.efekt('su_akan', 0.0, 0.6)
    return c


def c28():
    """Tosbi küvetin kenarında, bonesi kepinin üstünde: "Sıcakmış… güzelmiş." """
    c = Cekim('c28', 4.6, banyo_m(), sabit(560, 600, 1.55))
    b = 1.0
    c.replik('tosbi', 'c28_tosbi.mp3', b)

    def tpoz(t):
        d = dict(camur=0.7, bone=1.0, yuz=0.3, bak=(0.5, 0.7), gulum=lerp(0.0, 0.9, min(1, max(0, (t - 1.6) / 0.8))),
                 kas=0.3, mutlu=1.0 if t > 3.2 else 0.0,
                 egim=0.1 * zarf(t, 0.2, 9, 0.4, 0.1))
        d['sag_hedef'] = (200, -260 + 20 * math.sin(t * 3) * (t < 1.0))
        return d

    def on(ctx, t, el):
        banyo_on(ctx, t)
        if 0.6 < t < 1.6:
            x, y = el['tosbi']['sag']
            for k in range(3):
                f = ((t - 0.6) * 1.5 + k / 3) % 1
                ctx.new_path()
                elips(ctx, x, y + 10, 30 + 60 * f, 8 + 15 * f)
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - f))
                ctx.set_line_width(4)
                ctx.stroke()
    c.oyuncular = [Oyuncu('tosbi', 400, BANYO_Y, 0.85, poz=tpoz)]
    c.on = on
    c.efekt('su_akan', 0.0, 0.3)
    return c


def c29():
    """Pofi şişeye bakar; şişe parıldar. "Daha çok köpük, daha çok eğlence!" """
    c = Cekim('c29', 6.0, banyo_m(sise=False), sabit(1380, 470, 1.5))
    c.efekt('parilti', 0.3, 0.8)
    b = 1.4
    c.replik('pofi', 'c29_pofi.mp3', b)

    def ppoz(t):
        hayal = zarf(t, 0.2, b + 1.4, 0.3, 0.3)
        return dict(camur=0.6, yuz=0.4, bak=(0.8, -0.8), gulum=0.95, kas=0.6 + 0.3 * hayal,
                    kirp=0.3 * hayal, kirp_yok=False,
                    sol_hedef=(-30, -340) if hayal > 0.3 else None,
                    sag_hedef=(30, -340) if hayal > 0.3 else None,
                    bob_ek=-abs(math.sin(t * 6)) * 20 * (t > b + 1.6))

    def on(ctx, t, el):
        kopuk_sisesi(ctx, 1715, 430, 1.0 + 0.1 * zarf(t, 0.3, 9, 0.4, 0.1),
                     parla=zarf(t, 0.3, 9, 0.4, 0.1) * (0.8 + 0.2 * math.sin(t * 8)))
        banyo_on(ctx, t)

    def pp(t):
        return {k: v for k, v in ppoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 1250, KUVET_Y, 0.8, poz=pp)]
    c.on = on
    return c


def c30():
    """Pofi pompalar: pıs pıs pıs; Tosbi uyarır; Pofi bütün şişeyi döker."""
    c = Cekim('c30', 8.2, banyo_m(sise=False), sabit(1060, 520, 1.25))
    c.efekt('pompa', 0.3, 0.9)
    b1 = 1.9
    c.replik('tosbi', 'c30_tosbi.mp3', b1)
    b2 = 4.1
    c.replik('pofi', 'c30_pofi.mp3', b2)
    ac = b2 + 0.4
    dok = ac + 0.6
    c.efekt('likir', dok, 0.9)

    def ppoz(t):
        d = dict(camur=0.4, yuz=-0.2 if b1 < t < b2 else 0.3, bak=(-0.6 if b1 < t < b2 else 0.4, 0.2),
                 gulum=1.0, kas=0.6, mutlu=1.0 if t > dok + 0.3 else 0.0)
        bas = max(0.0, math.sin((t - 0.3) * 2 * math.pi * 1.6)) if 0.3 < t < 1.9 else 0.0
        if t < dok:
            d['sag_hedef'] = (120, -330)
            d['sol_hedef'] = (40, -380 + 40 * bas)
        else:
            d['sag_hedef'] = (170, -460)
            d['sol_hedef'] = (110, -430)
        return d

    def tpoz(t):
        u = zarf(t, b1 - 0.2, b2, 0.2, 0.3)
        return dict(camur=0.5, bone=1.0, yuz=0.4, bak=(0.8, 0), kas=-0.6 * u + 0.8 * (t > dok),
                    gulum=0.1, sag_hedef=(140, -420) if u > 0.3 else None, el_gozluk=0.0)

    def on(ctx, t, el):
        x, y = el['pofi']['sag']
        bas = max(0.0, math.sin((t - 0.3) * 2 * math.pi * 1.6)) if 0.3 < t < 1.9 else 0.0
        aci = 0.0 if t < dok else -ak(t, [(dok, 0.0), (dok + 0.4, 2.5)])
        dol = 1.0 if t < dok else ak(t, [(dok + 0.4, 1.0), (dok + 2.4, 0.0)])
        kopuk_sisesi(ctx, x + 10, y + 70, 0.8, aci=aci, kapak=ak(t, [(ac, 0.0), (ac + 0.4, 1.0)]),
                     bas=bas, doluluk=dol)
        if t > dok + 0.4 and dol > 0.02:
            ax_, ay_ = x + 10 - math.sin(2.5) * 0.8 * 160, y + 70 - math.cos(2.5) * 0.8 * 160
            cizgi(ctx, [(ax_, ay_), (ax_ - 6, KUVET_UST)], kalin=16, renk='#FF4FA0')
        if 0.3 < t < 1.9 and bas > 0.8:
            yildizlar(ctx, x + 40, y - 120, t, 50, 4, renk='#FFFFFF', s=0.5)
        banyo_on(ctx, t)
        h = ak(t, [(0.3, -40), (1.9, 0), (dok, 0), (8.2, 160)])
        kopuk.tepe_ciz(ctx, 960, KUVET_UST + 30, KUVET_X2 - KUVET_X1 + 40, h, t, r=44)

    def tp(t):
        return {k: v for k, v in tpoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('tosbi', 780, KUVET_Y, 0.8, poz=tp),
                   Oyuncu('pofi', 1180, KUVET_Y, 0.8, poz=ppoz)]
    c.on = on
    c.ust = ekran_yazisi('PIS! PIS! PIS!', 0.4, 1.9, 1450, 230, 110, renk='#FF7BB8')
    return c


def c31():
    """Köpük kabarır, kabarır. Tosbi kameraya bakar: "Pofi… yine bir şey kabarıyor." """
    c = Cekim('c31', 6.3, banyo_m(sise=False), sabit(960, 520, 1.12))
    c.efekt('kopuk_kabarma', 0.2, 0.9)
    b = 3.0
    c.replik('tosbi', 'c31_tosbi.mp3', b)

    def tpoz(t):
        bak = zarf(t, b - 0.6, 99, 0.3, 0.1)
        return dict(bone=1.0, camur=0.3, yuz=lerp(0.3, 0.0, bak), bob_ek=-ak(t, [(1.0, 0), (5.8, 90)]), bak=(lerp(0.6, 0.0, bak), lerp(-0.6, 0, bak)),
                    kas=0.6, gulum=lerp(0.6, -0.2, bak), kirp=0.25 * bak, kirp_yok=False)

    def ppoz(t):
        return dict(camur=0.3, yuz=0.0, bak=(0, -0.8), gulum=1.0, kas=0.8, mutlu=1.0,
                    kol_sol=(2.7, 0.3), kol_sag=(2.7, 0.3),
                    bob_ek=-abs(math.sin(t * 5)) * 15 - ak(t, [(1.0, 0), (5.8, 90)]))
    h = lambda t: ak(t, [(0, 60), (3.0, 150), (5.8, 300)])
    c.oyuncular = [Oyuncu('tosbi', 760, KUVET_Y, 0.8, poz=tpoz),
                   Oyuncu('pofi', 1180, KUVET_Y, 0.8, poz=ppoz)]
    c.on = birlestir(kuvet_on, kuvet_kopugu(h, w=lambda t: ak(t, [(0, 920), (5.8, 1300)])),
                     lambda ctx, t, el: kopuk.baloncuklar(ctx, t, 400, 1500, 700, n=10))
    return c


def c32():
    """Köpük taşar, ikisini yutar: yalnız bone ve kulak uçları."""
    c = Cekim('c32', 5.0, banyo_m(sise=False), sabit(960, 540, 1.0))
    c.efekt('blop', 1.8, 1.0)

    def ust_y(t):
        return ak(t, [(0, 640), (1.8, 410)])

    def on(ctx, t, el):
        banyo_on(ctx, t)
        y = ust_y(t)
        w = ak(t, [(0, 1300), (1.8, 2400)])
        kopuk.daireler(ctx, kopuk.serit(960 - w / 2, 960 + w / 2, 1200, 1200 - y, t, r=72))
        kopuk.baloncuklar(ctx, t, 100, 1800, 500, n=14, hiz=80, rmax=40, yukseklik=500)
    c.oyuncular = [Oyuncu('tosbi', 760, KUVET_Y, 0.8, poz=lambda t: dict(bone=1.0, bob=-8 * math.sin(t * 3))),
                   Oyuncu('pofi', 1180, KUVET_Y, 0.8, poz=lambda t: dict(kulak=0.0, bob=-8 * math.sin(t * 3 + 1)))]
    c.on = on
    return c


def c33():
    """Koridor: köpük kapının altından süzülür; Dede gazetesini indirir."""
    c = Cekim('c33', 7.0, koridor_m(), sabit(960, 560, 1.03))
    c.efekt('kopuk_dalgasi', 0.8, 0.9)
    deg = 5.0
    DX = 1180
    x2 = lambda t: ak(t, [(0.8, 300), (deg, DX - 60)])

    def dpoz(t):
        ind = zarf(t, deg + 0.2, 99, 0.4, 0.1)
        return dict(yuz=-0.35 * ind, bak=(-0.8 * ind, 0.6 * ind), kas=0.9 * ind, gulum=0.5,
                    sol_hedef=(-90, -300 + 160 * ind), sag_hedef=(90, -300 + 160 * ind))

    def arka(ctx, t, *a):
        koltuk(ctx, DX, 1020, 1.0, arka=True, on=False)

    def on(ctx, t, el):
        koltuk(ctx, DX, 1020, 1.0, arka=False, on=True)
        x1, y1 = el['dede']['sol']
        x2_, y2 = el['dede']['sag']
        gazete(ctx, (x1 + x2_) / 2, (y1 + y2) / 2 - 40, 0.7)
        if t > 0.8:
            kopuk.daireler(ctx, kopuk.serit(150, x2(t), 1060, ak(t, [(0.8, 40), (deg, 120)]), t, r=46))
    c.oyuncular = [Oyuncu('dede', DX, 960, 0.8, poz=dpoz)]
    c.arka = arka
    c.on = on
    return c


def c34():
    """Köpük Dede'yi koltuğuyla kaldırır; sakalı bembeyaz köpük olur."""
    c = Cekim('c34', 8.4, koridor_m(), kaydir(0.4, 3.6, (1160, 560, 1.15), (1160, 420, 1.2)))
    b = 4.7
    c.replik('dede', 'c34_dede.mp3', b)
    c.efekt('kopuk_kabarma', 0.3, 0.8)
    DX = 1180
    kalk = lambda t: ak(t, [(0.4, 0.0), (3.5, 320.0)])

    def dpoz(t):
        return dict(yuz=0.0, bak=(0, 0.3), kas=0.6, gulum=1.0, mutlu=1.0 if b < t < b + 0.6 else 0.0,
                    kopuk_sakal=ak(t, [(2.8, 0.0), (4.3, 1.0)]),
                    egim=0.05 * math.sin(t * 2),
                    sol_hedef=(-60, -330) if t > b + 0.9 else (-120, -230),
                    sag_hedef=(60, -440 + 30 * math.sin(t * 6)) if t > b + 0.9 else (120, -230))

    def arka(ctx, t, *a):
        koltuk(ctx, DX, 1020 - kalk(t), 1.0, arka=True, on=False)

    def on(ctx, t, el):
        koltuk(ctx, DX, 1020 - kalk(t), 1.0, arka=False, on=True)
        kopuk.daireler(ctx, kopuk.serit(-100, 2020, 1150, 120 + kalk(t) * 0.55, t, r=60))
        kopuk.daireler(ctx, kopuk.tepe(DX, 1150, 760, 160 + kalk(t), t, tohum=5, r=62))
        for i in range(3):
            f = ((t * 0.6 + i / 3) % 1)
            if 2.6 < t < 4.6:
                kopuk.daireler(ctx, [(DX + (i - 1) * 60, lerp(1000 - kalk(t), 470 - kalk(t) * 0.0, f), 20)])
    c.oyuncular = [Oyuncu('dede', DX, lambda t: 960 - kalk(t), 0.8, poz=dpoz)]
    c.arka = arka
    c.on = on
    return c


def c35():
    """Baba köpükte kayar, simitler uçar, hepsini yakalar; sonuncusu taç olur."""
    c = Cekim('c35', 6.8, koridor_m(), sabit(1260, 500, 1.12))
    kay = 1.4
    c.replik('baba', 'c35_baba_1.mp3', kay)
    c.efekt('kayip_dusme', kay, 0.9)
    tut = 4.2
    c.replik('baba', 'c35_baba_2.mp3', tut + 0.1)
    bx = lambda t: ak(t, [(0, 1950), (kay, 1450), (kay + 1.2, 1180)])
    simitler = [(-0.9, 'sol', 2.6), (0.4, 'sag', 2.9), (-0.3, 'sol', 3.2), (0.8, 'sag', 3.5), (0.0, 'bas', 3.9)]

    def bpoz(t):
        d = dict(yuz=-0.3, bak=(-0.6, -0.8 if kay < t < tut else 0.0), gulum=0.9 if t > tut else 0.2,
                 kas=1.0 if kay < t < tut else 0.4, mutlu=1.0 if t > tut + 0.3 else 0.0)
        if t < kay:
            d.update(yuru=1.0, adim=t * 9)
        elif t < tut:
            d['egim'] = 0.25 * math.sin((t - kay) * 9)
            d['agiz'] = 0.6 if t > kay + 1.2 else None
            d['sol_hedef'] = (-200, -440 + 60 * math.sin(t * 7))
            d['sag_hedef'] = (200, -440 + 60 * math.sin(t * 7 + 2))
        else:
            d['sol_hedef'] = (-190, -380)
            d['sag_hedef'] = (190, -380)
        return {k: v for k, v in d.items() if v is not None}

    def on(ctx, t, el):
        kopuk.daireler(ctx, kopuk.serit(-100, 2020, 1100, 110, t, r=50))
        if t < kay:
            simit_poseti(ctx, *el['baba']['sol'], 0.75)
        else:
            simit_poseti(ctx, 1550 + 80 * min(1, (t - kay)), 1040, 0.75, aci=1.5)
        hx, hy = el['baba']['bas']
        for i, (vx, hedef, inis) in enumerate(simitler):
            t0 = kay + 0.15
            if t < t0:
                continue
            if t < inis:
                f = (t - t0) / (inis - t0)
                if hedef == 'bas':
                    tx_, ty_ = hx, hy - 180
                else:
                    tx_, ty_ = el['baba'][hedef]
                x = lerp(1450, tx_, f)
                y = lerp(700, ty_, f) - 700 * math.sin(f * math.pi)
                simit(ctx, x, y, 38, 'altin', aci=t * 8 + i)
            else:
                if hedef == 'bas':
                    simit(ctx, hx, hy - 175, 42, 'altin', aci=0.1)
                else:
                    x, y = el['baba'][hedef]
                    n = sum(1 for s in simitler[:i + 1] if s[1] == hedef)
                    simit(ctx, x, y + 10 - n * 8, 38, 'altin', aci=0.3 * n)
    c.oyuncular = [Oyuncu('baba', bx, 1010, 0.82, poz=bpoz)]
    c.on = on
    c.efekt('pop', 3.9, 0.7)
    return c


def c36():
    """Anne havlularla döner, önünde köpük dağı: "Pofiii!" """
    c = Cekim('c36', 4.6, koridor_m(), kaydir(0, 1.4, (1300, 500, 1.5), (1000, 520, 1.12)))
    dus = 1.3
    c.replik('anne', 'c36_anne.mp3', dus + 0.3)

    def apoz(t):
        sok = zarf(t, dus - 0.1, 99, 0.15, 0.1)
        d = dict(yuz=-0.3, bak=(-0.7, 0), kas=1.0 * sok, gulum=lerp(0.8, -0.1, sok), kulak=0.0)
        if t < dus:
            d['sol_hedef'], d['sag_hedef'] = (-70, -250), (70, -250)
        else:
            d['sol_hedef'], d['sag_hedef'] = (-80, -470), (80, -470)
        return d

    def on(ctx, t, el):
        if t < dus:
            anne_havlu(ctx, el, t)
        else:
            f = min(1.0, (t - dus) / 0.45)
            havlu_yigini(ctx, 1400 + 40 * f, lerp(780, 1010, f * f), 0.8, aci=0.6 * f)
        kopuk.daireler(ctx, kopuk.tepe(700, 1100, 1100, 620, t, tohum=8, r=70))
    c.oyuncular = [Oyuncu('anne', 1430, 1000, 0.85, poz=apoz)]
    c.on = on
    return c


# ================================================================== SAHNE 5

def kopuk_banyo(ctx, t, *a):
    """Köpüğe boğulmuş banyo: zeminde köpük şeridi, köşelerde yığınlar."""
    kopuk.daireler(ctx, kopuk.tepe(120, 1120, 520, 330, t, tohum=31, r=60))
    kopuk.daireler(ctx, kopuk.tepe(1820, 1120, 560, 380, t, tohum=32, r=60))


def kopuk_zemin(ctx, t, *a):
    kopuk.daireler(ctx, kopuk.serit(-100, 2020, 1130, 120, t, tohum=33, r=50))


def c37():
    """Köpük dağından Tosbi çıkar: köpük şapka, köpük sakal. "Bu çok eğlenceli!" """
    c = Cekim('c37', 5.6, banyo_m(sise=False, kuvet_on=True), sabit(960, 470, 1.2))
    b = 1.2
    c.replik('tosbi', 'c37_tosbi.mp3', b)
    ty = lambda t: ak(t, [(0.2, BANYO_Y + 420), (1.0, BANYO_Y - 110)])

    def tpoz(t):
        return dict(bone=1.0, kopuk_sapka=1.0, kopuk_sakal=1.0, gulum=1.0, kas=0.6,
                    mutlu=1.0 if t < b + 0.8 else 0.0, bob_ek=-abs(math.sin(t * 6)) * 12,
                    kol_sol=(2.6, 0.4), kol_sag=(2.6, 0.4))

    def on(ctx, t, el):
        kopuk.daireler(ctx, kopuk.tepe(960, 1150, 1300, 400, t, tohum=41, r=70))
        kopuk.baloncuklar(ctx, t, 500, 1400, 800, n=12, hiz=120)
        if t < 1.3:
            yildizlar(ctx, 960, 400, t, 260, 8, renk='#FFFFFF')
    c.oyuncular = [Oyuncu('tosbi', 960, ty, 0.85, poz=tpoz)]
    c.on = on
    c.efekt('pop', 0.6, 0.8)
    return c


def c38():
    """Pofi köpük sakalla Dede'yi taklit eder; Tosbi gülmekten sırtüstü düşer."""
    c = Cekim('c38', 6.6, banyo_m(sise=False, kuvet_on=True), sabit(960, 520, 1.12))
    c.replik('pofi', 'c38_pofi.mp3', 0.4)
    dus = 3.9

    def ppoz(t):
        return dict(kopuk_sakal=1.0, yuz=0.3, bak=(0.6, 0), kas=0.8, gulum=0.6,
                    kirp=0.35, kirp_yok=False, egim=-0.08, bas_egim_ek=-0.06,
                    sol_hedef=(-30, -200), sag_hedef=(40, -230 - 30 * abs(math.sin(t * 3))))

    def tpoz(t):
        g = zarf(t, dus, 99, 0.35, 0.1)
        return dict(bone=1.0, yuz=-0.3, bak=(-0.6, 0), gulum=1.0, mutlu=1.0, kas=0.5,
                    egim=1.45 * g, bob=-50 * g, yuru=g, adim=t * 18,
                    kol_sol=(2.4, 0.4), kol_sag=(2.4 + 0.3 * math.sin(t * 15), 0.4))
    c.oyuncular = [Oyuncu('pofi', 760, BANYO_Y, 0.88, poz=ppoz),
                   Oyuncu('tosbi', 1250, BANYO_Y, 0.88, poz=tpoz)]
    c.on = birlestir(kopuk_banyo, kopuk_zemin)
    c.efekt('kahkaha', dus, 0.6)
    return c


def c39():
    """Tosbi kabuğuyla köpükte kayar, baloncuklar uçuşur. "Kabuğum hiç bu kadar parlamamıştı!" """
    c = Cekim('c39', 5.0, banyo_m(sise=False, kuvet_on=True), sabit(960, 560, 1.05))
    c.efekt('kayma', 0.2, 0.8)
    c.replik('tosbi', 'c39_tosbi.mp3', 1.4)
    tx = lambda t: ak(t, [(0.2, 1700), (4.5, 300)])

    def tpoz(t):
        return dict(bone=1.0, egim=-1.57, gulum=1.0, kas=0.7, parlak=1.0, mutlu=0.0,
                    kol_sol=(2.9, 0.2), kol_sag=(2.9, 0.2), bob=-6 * math.sin(t * 18))

    def on(ctx, t, el):
        kopuk_banyo(ctx, t)
        kopuk_zemin(ctx, t)
        kopuk.baloncuklar(ctx, t, tx(t) - 300, tx(t) + 400, 1000, n=14, hiz=160, rmax=44)
    c.oyuncular = [Oyuncu('tosbi', tx, BANYO_Y - 160, 0.85, poz=tpoz)]
    c.on = on
    return c


def c40():
    """Anne kollarını kavuşturmuş ama gülümsüyor."""
    c = Cekim('c40', 4.9, banyo_m(sise=False, kuvet_on=True), sabit(1300, 480, 1.45))
    c.replik('anne', 'c40_anne.mp3', 0.5)

    def apoz(t):
        return dict(yuz=-0.25, bak=(-0.6, 0.1), gulum=0.75, kas=0.4,
                    sol_hedef=(70, -255), sag_hedef=(-70, -240),
                    bas_egim_ek=0.08 * zarf(t, 2.0, 3.8, 0.3, 0.3))
    c.oyuncular = [Oyuncu('anne', 1350, BANYO_Y, 0.88, poz=apoz)]
    c.on = birlestir(kopuk_banyo, kopuk_zemin)
    return c


def c41():
    """Pofi'nin kulakları düşer: "Evet Anne. Bir pompa yeterdi. Özür dilerim." """
    c = Cekim('c41', 4.2, banyo_m(sise=False, kuvet_on=True), sabit(760, 470, 1.6))
    c.replik('pofi', 'c41_pofi.mp3', 0.5)

    def ppoz(t):
        u = zarf(t, 0.1, 99, 0.5, 0.1)
        return dict(kulak=0.9 * u, gulum=-0.3 * u, kas=-0.6 * u, yuz=0.25, bak=(0.4, 0.6),
                    bas_egim_ek=0.08 * u, sol_hedef=(-30, -180), sag_hedef=(30, -180))
    c.oyuncular = [Oyuncu('pofi', 760, BANYO_Y, 0.9, poz=ppoz)]
    c.on = kopuk_zemin
    return c


def c42():
    """Anne Pofi'ye sarılır, göz kırpar: "Tabii ki şarkıyla!" """
    c = Cekim('c42', 7.0, banyo_m(sise=False, kuvet_on=True), sabit(1000, 500, 1.3))
    c.replik('anne', 'c42_anne_1.mp3', 0.3)
    b2 = 3.9
    c.replik('pofi', 'c42_pofi.mp3', b2)
    b3 = 5.0
    c.replik('anne', 'c42_anne_2.mp3', b3)

    def apoz(t):
        sar = zarf(t, 0.2, b2 - 0.2, 0.5, 0.4)
        return dict(yuz=-0.3, bak=(-0.6, 0.2), gulum=0.9, kas=0.3, egim=-0.15 * sar,
                    sol_hedef=(-210, -230) if sar > 0.3 else None,
                    sag_hedef=(-140, -170) if sar > 0.3 else None,
                    kirp=1.0 if b3 + 0.4 < t < b3 + 0.8 else 0.0, kirp_yok=False)

    def ppoz(t):
        u = zarf(t, b2 - 0.2, 99, 0.3, 0.1)
        return dict(kulak=0.9 * (1 - u), yuz=0.3, bak=(0.6, -0.4), gulum=lerp(0.4, 1.0, u),
                    kas=0.6 * u, mutlu=1.0 if t > b3 + 0.4 else 0.0,
                    bob_ek=-abs(math.sin(t * 6)) * 25 * (t > b3 + 0.4))

    def ap(t):
        return {k: v for k, v in apoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 820, BANYO_Y, 0.88, poz=ppoz),
                   Oyuncu('anne', 1130, BANYO_Y, 0.88, poz=ap, katman=1)]
    c.on = kopuk_zemin
    return c


# ================================================================== SAHNE 6: ŞARKI

SARKI_PARCA = [('c43', 0.0, 16.0), ('c44', 16.0, 32.4), ('c45', 32.4, 45.6),
               ('c46', 45.6, 61.6), ('c47', 61.6, 78.1)]
SARKI_SOZ = [(0.0, 'Köpük köpük, pof pof pof!'), (4.2, 'Banyo zamanı, hop hop hop!'),
             (8.4, 'Kirler gitsin, şıp şıp şıp,'), (12.5, 'Tertemiz olduk, pırıl pırıl!'),
             (16.3, 'Önce eller, ovala ovala,'), (20.3, 'Sonra kulaklar, arkası da!'),
             (24.9, 'Kuyruk, kabuk, ayak parmakları,'), (28.7, 'Köpük köpük, hepsi sırayla!'),
             (32.9, 'Köpük köpük, pof pof pof!'), (37.0, 'Kirler gitsin, şıp şıp şıp,'),
             (41.8, 'Tertemiz olduk, pırıl pırıl!'),
             (45.9, 'Bir pompa köpük yeter bize,'), (49.6, 'Fazlası taşar, gelir dizimize!'),
             (53.8, 'Şırıl şırıl durulayalım,'), (58.5, 'Havluya sarılıp ısınalım!'),
             (62.1, 'Köpük köpük, pof pof pof!'), (66.3, 'Banyo zamanı, hop hop hop!'),
             (70.4, 'Kirler gitsin, şıp şıp şıp!')]
SARKI_BITIS = {11: 45.4, 15: 61.8, 18: 74.2, 4: 16.0, 8: 32.4}


def _sarki_satirlari():
    out = []
    for i, (s, m) in enumerate(SARKI_SOZ):
        e = SARKI_SOZ[i + 1][0] - 0.15 if i + 1 < len(SARKI_SOZ) else 74.2
        e = min(e, SARKI_BITIS.get(i + 1, e))
        out.append((s, e, m))
    return out


def sarki_dosyasi(i):
    """Şarkının i. çekimlik parçası (kesilip bolum02/muzik altına yazılır)."""
    ad, s, e = SARKI_PARCA[i]
    yol = os.path.join(MUZIK_DIR, f'kopuk_{i + 1}.mp3')
    if not os.path.exists(yol):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s:.3f}', '-t', f'{e - s:.3f}',
                        '-i', os.path.join(MUZIK_DIR, 'kopuk_sarkisi.mp3'), '-ar', '44100', yol],
                       check=True)
    return yol


# kurgu.py için: şarkı parçası dosya adı → (baş, son, söz) çekime göre
SARKILAR = {}
for _i, (_ad, _s, _e) in enumerate(SARKI_PARCA):
    SARKILAR[f'kopuk_{_i + 1}'] = [(max(0.0, a - _s), min(_e, b) - _s, m)
                                   for a, b, m in _sarki_satirlari() if _s - 0.1 <= a < _e]

VURUS = 60 / 115


def dans(faz, ek=None, siddet=1.0):
    def f(t):
        b = (t + faz) / VURUS
        zip_ = abs(math.sin(b * math.pi))
        el = 2.0 + 0.5 * math.sin(b * math.pi + faz)
        d = dict(gulum=0.95, kas=0.6, mutlu=1.0 if (int(b) % 8) in (6, 7) else 0.0,
                 bob_ek=-22 * zip_ * siddet, egim=0.1 * math.sin(b * math.pi / 2 + faz) * siddet,
                 kol_sol=(el, 0.4), kol_sag=(3.9 - el, 0.4),
                 bas_egim_ek=0.1 * math.sin(b * math.pi / 2 + faz))
        d['yuz'] = 0.3 * math.sin(b * math.pi / 4 + faz)
        d['bak'] = (d['yuz'] * 2, -0.2)
        if ek:
            d.update(ek(t) if callable(ek) else ek)
        return d
    return f


def sarki_cekimi(i, kamera=None):
    ad, s, e = SARKI_PARCA[i]
    c = Cekim(ad, e - s, banyo_m(sise=False), kamera or sabit(960, 540, 1.0))
    c._s = s
    return c


def banyo_sarki_on(h=150, ordek_=True, ekstra=None):
    def on(ctx, t, el):
        banyo_on(ctx, t)
        kopuk.tepe_ciz(ctx, 960, KUVET_UST + 30, KUVET_X2 - KUVET_X1 + 40, h(t) if callable(h) else h,
                       t, r=44)
        # ritimle patlayan baloncuklar
        rnd = random.Random(int(t / VURUS))
        for k in range(4):
            x = rnd.uniform(200, 1700)
            y = rnd.uniform(150, 600)
            f = (t % VURUS) / VURUS
            kopuk.baloncuk(ctx, x, y, 30 + 10 * k, 1 - f)
        if ordek_:
            ordek(ctx, 620 + 30 * math.sin(t * 2), KUVET_UST + 10 - abs(math.sin(t / VURUS * math.pi)) * 25,
                  0.55, aci=0.2 * math.sin(t / VURUS * math.pi))
        nota(ctx, t, ((150, 160), (1780, 150), (1700, 560)), 80)
        if ekstra:
            ekstra(ctx, t, el)
    return on


def c43():
    """Nakarat 1: küvette dans, Anne kenarda, baloncuklar ritimle patlar."""
    c = sarki_cekimi(0, sabit(960, 520, 1.05))
    c.replik(('pofi', 'tosbi', 'anne'), sarki_dosyasi(0), 0.0)
    c.oyuncular = [Oyuncu('pofi', lambda t: 800 + 40 * math.sin(t * 1.5), KUVET_Y, 0.8, poz=dans(0, dict(camur=0.0))),
                   Oyuncu('tosbi', lambda t: 1140 - 40 * math.sin(t * 1.5), KUVET_Y, 0.8,
                          poz=dans(VURUS / 2, dict(bone=1.0))),
                   Oyuncu('anne', 1620, BANYO_Y, 0.85, poz=dans(0.3, lambda t: dict(
                       sol_hedef=(-40, -380 + 40 * abs(math.sin(t / VURUS * math.pi))),
                       sag_hedef=(40, -380 + 40 * abs(math.sin(t / VURUS * math.pi)))), 0.5), katman=1)]
    c.on = banyo_sarki_on()
    return c


SIMGE_ANLAR = [('el', 16.8), ('kulak', 20.9), ('kuyruk', 25.1), ('kabuk', 25.9), ('ayak', 26.7)]


def c44():
    """Kıta 1: her dizede simge parlar; o parça köpüklenir."""
    c = sarki_cekimi(1, sabit(960, 520, 1.05))
    c.replik(('pofi', 'tosbi', 'anne'), sarki_dosyasi(1), 0.0)
    s0 = c._s

    def parla(ad, t):
        for a, tt in SIMGE_ANLAR:
            if a == ad:
                return zarf(t + s0, tt - 0.1, tt + 1.6, 0.1, 0.4)
        return 0.0

    def ekstra(ctx, t, el):
        for k, (a, tt) in enumerate(SIMGE_ANLAR):
            vis = min(1.0, max(0.0, (t + s0 - tt + 0.3) / 0.3))
            if vis > 0:
                simge(ctx, a, 520 + k * 220, 150, 0.85 * vis, parla(a, t))
        # köpüklenen parçalar
        if t + s0 > 16.8:
            for ad in ('sol', 'sag'):
                x, y = el['pofi'][ad]
                kopuk.daireler(ctx, [(x - 14, y - 8, 22), (x + 14, y + 2, 20), (x, y - 26, 18)], kalin=5)
        if t + s0 > 25.9:
            tx_, ty_ = el['tosbi']['bas']
            kopuk.daireler(ctx, [(tx_ + 150, ty_ + 260, 30), (tx_ + 175, ty_ + 300, 26),
                                 (tx_ - 150, ty_ + 270, 28)], kalin=5)
    c.oyuncular = [Oyuncu('pofi', 800, KUVET_Y, 0.8, poz=dans(0, lambda t: dict(
                       kopuk_sapka=0.5 * zarf(t + s0, 20.9, 99, 0.4, 0.1)))),
                   Oyuncu('tosbi', 1140, KUVET_Y, 0.8, poz=dans(VURUS / 2, dict(bone=1.0))),
                   Oyuncu('anne', 1620, BANYO_Y, 0.85, poz=dans(0.3, None, 0.5), katman=1)]
    c.on = banyo_sarki_on(ekstra=ekstra)
    return c


def c45():
    """Nakarat 2: Dede ve Baba kapıdan başını uzatıp eşlik eder; Baba'nın başında simit."""
    c = sarki_cekimi(2, sabit(900, 520, 1.05))
    c.replik(('pofi', 'tosbi', 'anne', 'dede', 'baba'), sarki_dosyasi(2), 0.0)

    def ekstra(ctx, t, el):
        hx, hy = el['baba']['bas']
        simit(ctx, hx, hy - 160, 40, 'altin', aci=0.1)
    c.oyuncular = [Oyuncu('dede', 90, BANYO_Y, 0.82, poz=dans(0.1, dict(egim=0.18, sag_hedef=(90, -330)), 0.4)),
                   Oyuncu('baba', 330, BANYO_Y, 0.8, poz=dans(0.4, dict(egim=0.12), 0.5)),
                   Oyuncu('pofi', 860, KUVET_Y, 0.8, poz=dans(0)),
                   Oyuncu('tosbi', 1180, KUVET_Y, 0.8, poz=dans(VURUS / 2, dict(bone=1.0))),
                   Oyuncu('anne', 1620, BANYO_Y, 0.85, poz=dans(0.3, None, 0.5), katman=1)]
    c.on = banyo_sarki_on(ekstra=ekstra)
    return c


def c46():
    """Kıta 2: büyük "1" ve tek pompa; duş başlığından durulanma; havluya sarılma."""
    c = sarki_cekimi(3, sabit(960, 520, 1.05))
    c.replik(('pofi', 'tosbi', 'anne'), sarki_dosyasi(3), 0.0)
    s0 = c._s
    dus0, havlu0 = 53.6 - s0, 58.3 - s0

    def ekstra(ctx, t, el):
        bir = zarf(t, 0.2, dus0 - 0.2, 0.3, 0.3)
        if bir > 0:
            yazi(ctx, '1', 300, 260, 300, renk='#FFD93B', olcek=bir * (1 + 0.05 * math.sin(t * 6)))
            bas = max(0.0, math.sin(t * 2 * math.pi / (VURUS * 2)))
            kopuk_sisesi(ctx, 520, 420, 1.1 * bir, bas=bas)
        dus_suyu(ctx, t, x=1215, hedef_y=KUVET_UST + 30, genis=260,
                 yogun=zarf(t, dus0, havlu0, 0.2, 0.3))
        if t > havlu0:
            f = min(1.0, (t - havlu0) / 0.4)
            for ad, renk in (('pofi', '#FF9AC8'), ('tosbi', '#3EC1F3')):
                bx, by = el[ad]['bas']
                havlu_sarili(ctx, bx, by + 300, 290, 200 * f, renk)

    h = lambda t: ak(t, [(dus0, 150), (havlu0, 10)])
    c.oyuncular = [Oyuncu('pofi', 820, KUVET_Y, 0.8, poz=dans(0, lambda t: dict(
                       mutlu=1.0 if t > dus0 else 0.0))),
                   Oyuncu('tosbi', 1160, KUVET_Y, 0.8, poz=dans(VURUS / 2, lambda t: dict(
                       bone=1.0, kirp=0.8 if dus0 < t < havlu0 else 0.0, kirp_yok=False))),
                   Oyuncu('anne', 1620, BANYO_Y, 0.85, poz=dans(0.3, None, 0.5), katman=1)]
    c.on = banyo_sarki_on(h=h, ordek_=False, ekstra=ekstra)
    return c


def c47():
    """Son nakarat: herkes birlikte, köpük konfetisi."""
    c = sarki_cekimi(4, sabit(960, 540, 1.0))
    c.replik(('pofi', 'tosbi', 'anne', 'dede', 'baba'), sarki_dosyasi(4), 0.0)

    def ekstra(ctx, t, el):
        for ad, renk in (('pofi', '#FF9AC8'), ('tosbi', '#3EC1F3')):
            bx, by = el[ad]['bas']
            havlu_sarili(ctx, bx, by + 300, 290, 200, renk)
        hx, hy = el['baba']['bas']
        simit(ctx, hx, hy - 160, 40, 'altin', aci=0.1)
        konfeti(ctx, t, 0.5, n=60)
        rnd = random.Random(5)
        for i in range(18):
            x = rnd.uniform(0, 1920)
            y = (t * rnd.uniform(90, 160) + rnd.uniform(0, 1100)) % 1200 - 80
            kopuk.daireler(ctx, [(x + 20 * math.sin(t * 2 + i), y, rnd.uniform(14, 26))], kalin=4)
    c.oyuncular = [Oyuncu('dede', 150, BANYO_Y, 0.8, poz=dans(0.1, dict(sag_hedef=(90, -330)), 0.5)),
                   Oyuncu('baba', 380, BANYO_Y, 0.8, poz=dans(0.4, None, 0.6)),
                   Oyuncu('pofi', 820, KUVET_Y, 0.8, poz=dans(0)),
                   Oyuncu('tosbi', 1160, KUVET_Y, 0.8, poz=dans(VURUS / 2, dict(bone=1.0))),
                   Oyuncu('anne', 1640, BANYO_Y, 0.85, poz=dans(0.3, None, 0.7), katman=1)]
    c.on = banyo_sarki_on(h=10, ordek_=True, ekstra=ekstra)
    c.solma = (0.0, 0.4)
    return c


# ================================================================== SAHNE 7

def anne_fon(ctx, el, t, acik):
    x, y = el['anne']['sag']
    fon(ctx, x, y + 30, 0.9, aci=0.0, acik=acik, t=t)


def c48():
    """Anne fönü açar; Pofi kabarır, kabarır: dev turuncu pamuk topu."""
    c = Cekim('c48', 8.0, banyo_m(kuvet_on=True), sabit(980, 450, 1.08))
    ac = 1.0
    c.efekt('fon', ac, 0.8)
    c.efekt('fon', ac + 3.6, 0.6)
    kab = lambda t: ak(t, [(ac + 0.5, 0.0), (ac + 1.2, 0.35), (ac + 3.0, 0.6), (ac + 5.5, 1.0)])

    def ppoz(t):
        return dict(kabarik=kab(t), yuz=0.3, bak=(0.5, 0), kas=0.4 + 0.6 * kab(t),
                    gulum=0.8, kirp=0.6 if ac < t < ac + 1 else 0.0, kirp_yok=False,
                    bob_ek=-4 * math.sin(t * 20) * (t > ac))

    def apoz(t):
        return dict(yuz=-0.35, bak=(-0.6, 0), gulum=0.8, kas=0.5 * (t > ac + 3),
                    sag_hedef=(-160, -280), sol_hedef=(-60, -200), yon=-1)

    def on(ctx, t, el):
        anne_fon(ctx, el, t, 1.0 if t > ac else 0.0)
    c.oyuncular = [Oyuncu('tosbi', 330, BANYO_Y, 0.82, poz=lambda t: dict(bone=0.0, yuz=0.4, bak=(0.7, 0), kas=0.5 + 0.4 * (t > 4), gulum=0.7)),
                   Oyuncu('pofi', 900, BANYO_Y, 0.85, poz=ppoz),
                   Oyuncu('anne', 1460, BANYO_Y, 0.85, poz=apoz, katman=1)]
    c.on = on
    return c


def c49():
    """"Pofi? Sen bulut musun?" "Ben Pofi bulutu!" Tüyler "pıt" diye iner."""
    c = Cekim('c49', 6.6, banyo_m(kuvet_on=True), sabit(760, 460, 1.25))
    c.replik('tosbi', 'c49_tosbi.mp3', 0.6)
    b2 = 3.4
    c.replik('pofi', 'c49_pofi.mp3', b2)
    pit = 5.2
    c.efekt('pop', pit, 0.9)

    def ppoz(t):
        k = 1.0 if t < pit else max(0.0, 1 - (t - pit) / 0.15)
        return dict(kabarik=k, yuz=0.0, bak=(-0.4, 0), gulum=0.95, kas=0.5,
                    mutlu=1.0 if b2 + 1.4 < t < pit else 0.0,
                    bob_ek=-abs(math.sin(t * 6)) * 15 * (b2 < t < pit),
                    kulak=0.0)

    def tpoz(t):
        return dict(yuz=0.4, bak=(0.7, -0.4), kas=0.7, gulum=0.6 if t < pit else 1.0,
                    mutlu=1.0 if t > pit + 0.3 else 0.0, bas_egim_ek=0.15 * zarf(t, 0.4, 3.0, 0.3, 0.3))
    c.oyuncular = [Oyuncu('tosbi', 430, BANYO_Y, 0.82, poz=tpoz),
                   Oyuncu('pofi', 960, BANYO_Y, 0.85, poz=ppoz)]
    return c


def c50():
    """Tosbi'nin kabuğu pırıl pırıl; yansıma Baba'nın gözünü kamaştırır."""
    c = Cekim('c50', 4.8, banyo_m(kuvet_on=True), sabit(960, 520, 1.05))
    c.efekt('parilti', 0.3, 0.9)
    c.replik('baba', 'c50_baba.mp3', 1.6)

    def tpoz(t):
        return dict(parlak=1.0, yuz=0.2, bak=(0.4, -0.3), gulum=1.0, kas=0.5,
                    sol_hedef=(-60, -380), sag_hedef=(60, -380), yon=-1)

    def bpoz(t):
        g = zarf(t, 0.6, 99, 0.2, 0.1)
        return dict(yuz=0.35, bak=(0.6, 0), kirp=0.75 * g, kirp_yok=False, gulum=0.8, kas=0.6 * g,
                    sag_hedef=(60, -560) if g > 0.3 else None, egim=-0.05 * g)

    def on(ctx, t, el):
        g = zarf(t, 0.5, 99, 0.3, 0.1)
        if g > 0:
            tx_, ty_ = el['tosbi']['bas']
            bx, by = el['baba']['bas']
            sx_, sy_ = tx_ - 40, ty_ + 300
            ctx.new_path()
            ctx.move_to(sx_, sy_ - 30)
            ctx.line_to(bx + 30, by - 70)
            ctx.line_to(bx + 30, by + 70)
            ctx.line_to(sx_, sy_ + 30)
            ctx.close_path()
            ctx.set_source_rgba(1, 0.97, 0.6, 0.45 * g * (0.85 + 0.15 * math.sin(t * 9)))
            ctx.fill()
            yildizlar(ctx, sx_, sy_, t, 90, 6, renk='#FFFFFF', s=0.8)

    def bp(t):
        return {k: v for k, v in bpoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('baba', 330, BANYO_Y, 0.82, poz=bp),
                   Oyuncu('tosbi', 1250, BANYO_Y, 0.85, poz=tpoz)]
    c.on = on
    return c


def c51():
    """Toplama montajı: kovayla köpük, paspas, ayna, köpükten kardan adam."""
    c = Cekim('c51', 13.0, banyo_m(kuvet_on=True), kameralar([
        (0, (800, 520, 1.45)), (3.6, (1640, 520, 1.6)), (6.3, (380, 470, 1.6)),
        (9.4, (1180, 540, 1.6))]))
    c.replik('pofi', 'c51_pofi.mp3', 0.5)
    c.replik('anne', 'c51_anne.mp3', 6.7)
    burun = 11.4
    c.efekt('pop', burun, 0.7)
    yur = lambda t: 760 + 170 * math.sin(t * 1.4)
    yon_ = lambda t: 1 if math.cos(t * 1.4) > 0 else -1

    def tasici(ad, faz):
        def f(t):
            if t > 3.6:
                return dict(gizli=True)
            d = dict(yuru=1.0, adim=t * 10, yon=yon_(t + faz), sol_hedef=(-60, -170), sag_hedef=(60, -170),
                     gulum=0.5, kas=-0.2, bob_ek=-3 * math.sin(t * 20))
            if ad == 'pofi':
                d.update(agiz_gen=0.8, nefes=math.sin(t * 9) * 1.5)
            return d
        return f

    def bpoz(t):
        return dict(yuz=-0.2, bak=(-0.3, 0.8), gulum=0.8, egim=0.12,
                    sol_hedef=(-60 + 110 * math.sin(t * 5), -260), sag_hedef=(10 + 110 * math.sin(t * 5), -330))

    def apoz(t):
        return dict(yuz=-0.4, bak=(-0.8, -0.3), gulum=0.9, yon=1,
                    sol_hedef=(-160 + 40 * math.cos(t * 6), -500 + 40 * math.sin(t * 6)))

    def dpoz(t):
        return dict(yuz=-0.3, bak=(-0.6, 0.4), gulum=0.9, kas=0.3,
                    sol_hedef=(-160, -260 + (60 if t > burun - 0.4 else 20 * math.sin(t * 4))),
                    sag_hedef=(90, -330), mutlu=1.0 if t > burun + 0.2 else 0.0)

    def on(ctx, t, el):
        for ad in ('pofi', 'tosbi'):
            if ad not in el:
                continue
            x1, y1 = el[ad]['sol']
            x2, y2 = el[ad]['sag']
            kova(ctx, (x1 + x2) / 2, (y1 + y2) / 2 + 100, 0.6, kopuk_=1.0, t=t)
        x, y = el['baba']['sol']
        x2, y2 = el['baba']['sag']
        paspas(ctx, (x + x2) / 2, (y + y2) / 2 + 30, 0.8, aci=-0.25 + 0.3 * math.sin(t * 5))
        kopuk_kardan_adam(ctx, 1020, BANYO_Y, 0.8, t, burun=t > burun)
        if t < burun:
            dx, dy = el['dede']['sol']
            domates(ctx, dx, dy, 18)
    c.oyuncular = [Oyuncu('anne', 400, BANYO_Y, 0.85, poz=apoz),
                   Oyuncu('dede', 1250, BANYO_Y, 0.82, poz=dpoz),
                   Oyuncu('baba', 1650, BANYO_Y, 0.82, poz=bpoz),
                   Oyuncu('pofi', yur, BANYO_Y, 0.8, poz=tasici('pofi', 0), katman=2),
                   Oyuncu('tosbi', lambda t: yur(t - 0.6) + 60, BANYO_Y, 0.78, poz=tasici('tosbi', -0.6), katman=1)]
    c.on = on
    return c


def c52():
    """Tertemiz banyo parlar; hepsi çak beşlik yapar."""
    c = Cekim('c52', 5.0, banyo_m(kuvet_on=True), sabit(960, 520, 1.03))
    c.efekt('parilti', 0.2, 0.9)
    cak = 1.8
    c.efekt('alkis', cak, 0.8)
    c.efekt('pop', cak, 0.7)

    def p(ad, yon):
        def f(t):
            u = zarf(t, cak - 0.5, 99, 0.3, 0.1)
            d = dict(gulum=1.0, kas=0.5, mutlu=1.0 if t > cak else 0.0, bob_ek=-abs(math.sin(t * 6)) * 14)
            if ad in ('pofi', 'tosbi'):
                d['sag_hedef' if yon > 0 else 'sol_hedef'] = (yon * lerp(90, 170, u), lerp(-330, -470, u))
            else:
                d['kol_sol'] = (2.4 + 0.3 * math.sin(t * 9), 0.4)
                d['kol_sag'] = (2.4 + 0.3 * math.sin(t * 9 + 1), 0.4)
            return d
        return f

    def on(ctx, t, el):
        bes_cak(ctx, 960, 470, (t - cak) / 0.6)
        yildizlar(ctx, 250, 330, t, 120, 6, renk='#FFFFFF')
        yildizlar(ctx, 960, 650, t, 300, 8, renk='#FFFFFF')
        yildizlar(ctx, 1715, 350, t, 90, 5, renk='#FFFFFF')
    c.oyuncular = [Oyuncu('dede', 200, BANYO_Y, 0.8, poz=p('dede', 1)),
                   Oyuncu('anne', 480, BANYO_Y, 0.8, poz=p('anne', 1)),
                   Oyuncu('pofi', 830, BANYO_Y, 0.82, poz=p('pofi', 1)),
                   Oyuncu('tosbi', 1090, BANYO_Y, 0.82, poz=p('tosbi', -1)),
                   Oyuncu('baba', 1600, BANYO_Y, 0.8, poz=p('baba', 1))]
    c.on = on
    return c


# ================================================================== SAHNE 8

def aksam_m(isik='aksam'):
    def f(ctx, t):
        bahce(ctx, t, isik)
    return f


def masa_on(cay=True, simitler=True):
    def f(ctx, t, *a):
        masa(ctx, MASA_X, MASA_Y, 1400)
        if cay:
            for dx in (-480, 280):
                cay_bardagi(ctx, MASA_X + dx, MASA_Y - 6, 1.1)
            buhar(ctx, MASA_X + 280, MASA_Y - 80, t, 2, 0.5, 0.5)
        if simitler:
            tepsi(ctx, MASA_X - 30, MASA_Y - 8, 260, 'altin', 4, 34)
    return f


MASA_KISI = dict(dede=(300, 1010, 0.74), anne=(640, 1010, 0.74), pofi=(970, 1010, 0.74),
                 tosbi=(1290, 1010, 0.74), baba=(1630, 1010, 0.74))


def masa_ekibi(pozlar):
    out = []
    for ad, (x, y, s) in MASA_KISI.items():
        out.append(Oyuncu(ad, x, y, s, poz=pozlar.get(ad, lambda t: dict(gulum=0.8))))
    return out


def e03():
    """Akşam bahçesi: masa, Baba'nın simitleri, çay."""
    c = Cekim('e03', 4.0, aksam_m(), kaydir(0, 4, (960, 520, 1.12), (960, 540, 1.0)),
              ust=ust_isik('aksam'), solma=(0.4, 0))
    c.oyuncular = masa_ekibi({})
    c.on = masa_on()
    c.efekt('aksam_ortam', 0.0, 0.6)
    return c


def c53():
    """Tosbi tertemiz: "Bir dahaki sefere ilk ben girerim!" Anne: "İşte bunu duymak istiyordum." """
    c = Cekim('c53', 6.6, aksam_m(), sabit(1000, 480, 1.3), ust=ust_isik('aksam'))
    c.replik('tosbi', 'c53_tosbi.mp3', 0.4)
    b2 = 4.7
    c.replik('anne', 'c53_anne.mp3', b2)
    c.oyuncular = masa_ekibi({
        'tosbi': lambda t: dict(yuz=-0.3, bak=(-0.6, 0), gulum=1.0, kas=0.5, parlak=0.6,
                                sag_hedef=(80, -420) if 2.5 < t < 4.3 else None),
        'anne': lambda t: dict(yuz=0.35, bak=(0.7, 0), gulum=0.95, mutlu=1.0 if t > b2 + 1.2 else 0.0),
        'pofi': lambda t: dict(yuz=0.3, bak=(0.7, 0), gulum=0.8)})
    for o in c.oyuncular:
        if o.ad == 'tosbi':
            g = o.poz
            o.poz = lambda t, g=g: {k: v for k, v in g(t).items() if v is not None}
    c.on = masa_on()
    return c


def c54():
    """Pofi elini kaldırıp söz verir; Dede göz kırpar: "Bakalım, bakalım…" """
    c = Cekim('c54', 6.0, aksam_m(), sabit(640, 480, 1.3), ust=ust_isik('aksam'))
    c.replik('pofi', 'c54_pofi.mp3', 0.4)
    b2 = 4.2
    c.replik('dede', 'c54_dede.mp3', b2)
    c.oyuncular = masa_ekibi({
        'pofi': lambda t: dict(yuz=-0.2, bak=(-0.4, -0.2), gulum=0.8, kas=0.6,
                               sag_hedef=(60, -480), sol_hedef=(-30, -240)),
        'dede': lambda t: dict(yuz=0.4, bak=(0.8, 0), gulum=0.9, kas=0.6,
                               kirp=1.0 if b2 + 0.3 < t < b2 + 0.7 else 0.0, kirp_yok=False,
                               bas_egim_ek=0.12 * zarf(t, b2, 9, 0.3, 0.1), sag_hedef=(90, -330))})
    c.on = masa_on()
    return c


def c55():
    """Masaya bir damla düşer: şıp… şıp. Yağmur başlar; gözler parlar."""
    c = Cekim('c55', 5.6, aksam_m(), kaydir(0, 5.6, (1130, 560, 1.5), (1130, 520, 1.35)),
              ust=ust_isik('aksam'))
    d1, d2 = 0.6, 1.6
    c.efekt('pop', d1 + 0.5, 0.4)
    c.efekt('pop', d2 + 0.5, 0.4)
    c.efekt('yagmur', 2.4, 0.7)
    parla = 3.6

    def bak(faz, ad):
        def f(t):
            b = zarf(t, d1 + 0.3, parla - 0.3, 0.3, 0.2)
            e = zarf(t, parla - 0.4, 99, 0.3, 0.1)
            yon_ = 1 if ad == 'pofi' else -1
            return dict(yuz=0.3 * yon_ * e, bak=(0.8 * yon_ * e, 0.9 * b), kas=0.8 * e, gulum=lerp(0.6, 1.0, e),
                        bas_egim_ek=0.1 * b)
        return f

    def on(ctx, t, el):
        masa_on()(ctx, t)
        for d in (d1, d2):
            f = (t - d) / 0.5
            if 0 < f < 1:
                damla(ctx, 1130, lerp(150, MASA_Y - 10, f * f), 16)
            elif 1 <= f < 2:
                ctx.new_path()
                elips(ctx, 1130, MASA_Y - 4, 20 + 30 * (f - 1), 6 + 6 * (f - 1))
                ctx.set_source_rgba(0.45, 0.75, 1.0, 1 - (f - 1))
                ctx.set_line_width(4)
                ctx.stroke()
        yagmur(ctx, t, ak(t, [(2.3, 0.0), (4.0, 0.8)]))
        if t > parla:
            for ad in ('pofi', 'tosbi'):
                bx, by = el[ad]['bas']
                yildizlar(ctx, bx, by - 20, t, 150, 6, s=0.7)
    c.oyuncular = masa_ekibi({'pofi': bak(0, 'pofi'), 'tosbi': bak(0, 'tosbi')})
    c.on = on
    c.efekt('fikir', parla, 0.6)
    return c


def c56():
    """İkisi masadan fırlar: "Su birikintisi!" """
    c = Cekim('c56', 3.6, aksam_m(), sabit(1200, 540, 1.1), ust=ust_isik('aksam'))
    c.replik(('pofi', 'tosbi'), 'c56_ikisi.mp3', 0.3)
    kalk = 1.5
    c.efekt('kosma', kalk, 0.7)

    def kosan(ad, x0):
        def f(t):
            d = dict(gulum=1.0, kas=0.8, yuz=0.4, bak=(0.8, 0), kol_sol=(2.6, 0.3), kol_sag=(2.6, 0.3))
            if t > kalk:
                d.update(kos(t, 17, 0.16))
            return d
        return f
    px = lambda t: ak(t, [(kalk, 970), (kalk + 1.6, 2300)])
    tx = lambda t: ak(t, [(kalk, 1290), (kalk + 1.8, 2350)])

    def on(ctx, t, el):
        masa_on()(ctx, t)
        yagmur(ctx, t, 0.8)
    c.oyuncular = masa_ekibi({})
    c.oyuncular = [o for o in c.oyuncular if o.ad not in ('pofi', 'tosbi')]
    c.oyuncular += [Oyuncu('pofi', px, lambda t: 1010 + ziplama(t, kalk, kalk + 0.4, 80), 0.74,
                           poz=kosan('pofi', 1080), katman=2),
                    Oyuncu('tosbi', tx, 1010, 0.74, poz=kosan('tosbi', 1330), katman=2)]
    c.on = on
    return c


def c57():
    """Anne ellerini başına götürür; Dede kahkaha atar."""
    c = Cekim('c57', 5.6, aksam_m(), sabit(480, 480, 1.4), ust=ust_isik('aksam'))
    c.replik('anne', 'c57_anne.mp3', 0.3)
    b2 = 2.9
    c.replik('dede', 'c57_dede.mp3', b2)
    c.oyuncular = masa_ekibi({
        'anne': lambda t: dict(yuz=0.4, bak=(0.8, 0), kas=-0.8, gulum=0.2,
                               sol_hedef=(-110, -520), sag_hedef=(110, -520), bas_egim_ek=0.08 * math.sin(t * 3)),
        'dede': lambda t: dict(yuz=0.2, gulum=1.0, kas=0.5, mutlu=1.0 if t > b2 else 0.0,
                               bob_ek=-abs(math.sin(t * 8)) * 8 * (t > b2), sag_hedef=(90, -330))})
    c.oyuncular = [o for o in c.oyuncular if o.ad not in ('pofi', 'tosbi')]

    def on(ctx, t, el):
        masa_on()(ctx, t)
        yagmur(ctx, t, 0.8)
    c.on = on
    return c


def c58():
    """Bahçede ŞLAP! Kare donar: çamurlu Pofi ve Tosbi kameraya göz kırpar."""
    sl = 1.0
    don = 1.55
    px = lambda t: ak(t, [(0, 400), (sl, BIRIK_X - 170)])
    tx = lambda t: ak(t, [(0, 200), (sl, BIRIK_X + 170)])

    def ppoz(ad):
        def f(t):
            tt = min(t, don)
            d = dict(camur=0.0 if tt < sl else 1.0, gulum=1.0, kas=0.8, kol_sol=(2.7, 0.3), kol_sag=(2.7, 0.3),
                     yuz=0.0, bak=(0, 0), bob_ek=ziplama(tt, 0.2, sl, 200))
            if t > don:
                d.update(kirp=1.0 if (ad == 'pofi') else 0.0, kirp_yok=False, mutlu=1.0 if ad == 'tosbi' else 0.0,
                         t=don, nefes=0.0, bob=0.0, bas_egim=0.08 * (1 if ad == 'pofi' else -1))
            return d
        return f

    def on(ctx, t, el):
        tt = min(t, don)
        camur_sicrama(ctx, BIRIK_X, BIRIK_Y - 20, (tt - sl) / 1.0, 1.5, tohum=13)
        yagmur(ctx, tt, 0.7)

    def ust(ctx, t):
        isik_ortusu(ctx, 'aksam')
        ekran_yazisi('ŞLAP!', sl, 99, 960, 230, 240)(ctx, min(t, don + 0.3))
        if t > don:
            f = min(1.0, (t - don) / 0.12)
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - f))
            ctx.paint()
            ctx.set_source_rgba(1, 1, 1, 1)
            ctx.set_line_width(40)
            ctx.rectangle(20, 20, 1880, 1040)
            ctx.stroke()
    c = Cekim('c58', 4.5, lambda ctx, t: (bahce(ctx, min(t, don), 'aksam'),
                                          birikinti(ctx, BIRIK_X, BIRIK_Y, 620, 110, min(t, don), 1.0, halka=sl)),
              sabit(960, 560, 1.12), ust=ust)
    c.oyuncular = [Oyuncu('pofi', px, lambda t: ZEMIN if t < sl else BIRIK_Y + 5, 0.92, poz=ppoz('pofi')),
                   Oyuncu('tosbi', tx, lambda t: ZEMIN if t < sl else BIRIK_Y + 5, 0.92, poz=ppoz('tosbi'))]
    for o in c.oyuncular:
        o.kirpmalar = []
    c.on = on
    c.efekt('slap', sl, 1.0)
    c.efekt('donma', don, 0.9)
    return c


def c59():
    """Pofi kameraya döner: "Siz de banyo yapmayı seviyor musunuz?…" """
    c = Cekim('c59', 6.2, lambda ctx, t: (bahce(ctx, t, 'aksam'),
                                          birikinti(ctx, BIRIK_X, BIRIK_Y, 620, 110, t, 1.0)),
              sabit(960, 470, 1.55), ust=ust_isik('aksam'))
    c.replik('pofi', 'c59_pofi.mp3', 0.4)
    gor = 0.4 + kz('c59_pofi', 6)

    def ppoz(t):
        el = zarf(t, gor - 0.2, 99, 0.3, 0.1)
        return dict(camur=1.0, yuz=0.0, bak=(0, 0), gulum=0.95, kas=0.5,
                    sag_hedef=(170, -430 + 30 * math.sin(t * 10)) if el > 0.3 else None,
                    sol_hedef=(-90, -330) if t < gor - 0.3 and t > 1.0 else None,
                    bob_ek=-abs(math.sin(t * 3)) * 8)

    def on(ctx, t, el):
        yagmur(ctx, t, 0.6)

    def pp(t):
        return {k: v for k, v in ppoz(t).items() if v is not None}
    c.oyuncular = [Oyuncu('pofi', 960, BIRIK_Y + 5, 0.95, poz=pp)]
    c.on = on
    return c


SIRA = [e01, c01, c02, c03, c04, c05, c06, c07, c08, c09, c10,
        c11, c12, c13, c14, c15, c16, c17,
        c18, c19, c20, c21, c22, c23, c24, c25, c26,
        e02, c27, c28, c29, c30, c31, c32, c33, c34, c35, c36,
        c37, c38, c39, c40, c41, c42,
        c43, c44, c45, c46, c47,
        c48, c49, c50, c51, c52,
        e03, c53, c54, c55, c56, c57, c58, c59, son]

MUZIK = [('e01', 'jenerik', 0.55), ('c01', 'yagmur_sonrasi', 0.22),
         ('c07', 'yagmur_sonrasi', 0.42), ('c08', 'yagmur_sonrasi', 0.2),
         ('c18', 'kovalamaca', 0.3), ('c25', None, 0),
         ('c26', 'yagmur_sonrasi', 0.16), ('e02', 'banyo', 0.2),
         ('c33', 'kovalamaca', 0.26), ('c37', 'banyo', 0.22), ('c43', None, 0),
         ('c48', 'toplama', 0.24), ('e03', 'dogumgunu', 0.2), ('c56', 'kovalamaca', 0.25),
         ('c58', None, 0), ('son', 'kapanis', 0.5)]

# Altyazı metinleri bu seslendirme listesinden alınır
SATIR_DOSYASI = 'ses_b02.py'
ALTYAZISIZ = {'c22_tosbi'}


if __name__ == '__main__':
    ad = sys.argv[1]
    c = {f.__name__: f for f in SIRA}[ad]()
    if len(sys.argv) > 2:
        c.kare(float(sys.argv[2]), f'{SCRATCH}/{ad}.png')
        print(f'{SCRATCH}/{ad}.png')
    else:
        d = f'{SCRATCH}/onizleme'
        os.makedirs(d, exist_ok=True)
        c.video_cikti(f'{d}/{ad}_v.mp4')
        c.ses_cikti(f'{d}/{ad}.wav')
        os.system(f'ffmpeg -v error -y -i {d}/{ad}_v.mp4 -i {d}/{ad}.wav -c:v copy -c:a aac {d}/{ad}.mp4')
        print(f'{d}/{ad}.mp4')
