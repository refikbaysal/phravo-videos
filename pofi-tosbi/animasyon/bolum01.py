"""Pofi ve Tosbi · 1. Bölüm: Pofi'nin Aceleci Simidi — bütün çekimler.

Her çekim bir fonksiyon; SIRA listesi bölümdeki sırayı verir.
Tek çekim önizleme:  python3 bolum01.py c09        (→ /tmp önizleme mp4)
Bütün bölüm:         python3 kurgu.py
"""
import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sahne import Cekim, Oyuncu, ak, zarf, BOLUM, W, H
from mekanlar import bahce, firin, golge, kelebek, isik_ortusu
from esyalar import (simit, kase, kum_saati, duvar_saati, telefon, tezgah,
                     tepsi, cay_bardagi, masa, un_bulutu, buhar, duman,
                     yildizlar, hayal_balonu, domates_dali, sulama_kabi,
                     konfeti, kuslar, cakil, yazi, malzeme)
from cizim import lerp, elips, dolgu, cizgi, boya, hex2rgb, KONTUR

KELIME = json.load(open(os.path.join(BOLUM, 'kelimeler.json')))


def kz(dosya, i, son=False):
    """dosyadaki i. kelimenin başlangıç (ya da bitiş) zamanı."""
    w = KELIME[dosya][i]
    return w[2] if son else w[1]


def kara(dosya, parca):
    for w in KELIME[dosya]:
        if parca.lower() in w[0].lower():
            return w[1]
    raise KeyError(parca)


# ------------------------------------------------------------------ ortak

ZEMIN = 975          # bahçede ayak hizası
TEZ_Y = 830          # fırında tezgah üst yüzeyi
TEZ_AYAK = 1010      # fırında tezgah arkasındakilerin ayak hizası

POFI_BAK = dict(yuz=0.35, bak=(0.75, -0.1))
TOSBI_BAK = dict(yuz=-0.35, bak=(-0.75, 0.0))


def sabit(cx=960, cy=540, z=1.0):
    return lambda t: (cx, cy, z)


def kameralar(anahtarlar):
    """[(t0, (cx, cy, z)), ...] — her anahtar ani kesme (çekim içi kesme)."""
    def f(t):
        v = anahtarlar[0][1]
        for t0, k in anahtarlar:
            if t >= t0:
                v = k
        return v(t) if callable(v) else v
    return f


def kaydir(t0, t1, a, b):
    return lambda t: ak(t, [(t0, a), (t1, b)])


def bahce_m(isik='sabah', sus=False):
    def f(ctx, t):
        bahce(ctx, t, isik, sus)
    return f


def firin_m(kapak=None, ates=1.0, saat_dk=None, tel=None):
    def f(ctx, t):
        firin(ctx, t, kapak(t) if callable(kapak) else (kapak or 0.0), ates)
        if saat_dk is not None:
            duvar_saati(ctx, 1000, 200, 78, dakika=saat_dk(t), saat=10)
        if tel is not None:
            # telefon çalıyor: mekandaki sabit telefonun üstüne sallanan telefon
            c = tel(t)
            if c > 0:
                dolgu(ctx, lambda cc: cc.rectangle(1000, 370, 110, 150), '#F6DDB0')
                telefon(ctx, 1060, 440, 0.8, cal=c, t=t)
    return f


def ust_isik(isik):
    def f(ctx, t):
        isik_ortusu(ctx, isik)
    return f


def birlestir(*fonklar):
    def f(ctx, t, *a):
        for fn in fonklar:
            if fn:
                fn(ctx, t, *a)
    return f


def golgeler(*xs, y=ZEMIN, w=150):
    def f(ctx, t, *a):
        for x in xs:
            golge(ctx, x(t) if callable(x) else x, y, w)
    return f


def el_ortasi(eller, ad):
    (x1, y1), (x2, y2) = eller[ad]['sol'], eller[ad]['sag']
    return (x1 + x2) / 2, (y1 + y2) / 2


def yerel(dunya, oyuncu_x, oyuncu_y, s):
    """Dünya koordinatını oyuncunun yerel koordinatına çevirir."""
    return ((dunya[0] - oyuncu_x) / s, (dunya[1] - oyuncu_y) / s)


# ------------------------------------------------------------------ SAHNE 1

def e01():
    """Açılış: güneş doğarken bahçe, jenerik yazısı."""
    def ust(ctx, t):
        if t > 0.6:
            f = min(1, (t - 0.6) / 0.6)
            s = 1 + 0.25 * math.sin(f * math.pi) if f < 1 else 1 + 0.03 * math.sin(t * 3)
            yazi(ctx, 'Pofi ve Tosbi', 960, 350, 190, olcek=s * f,
                 aci=-0.03, renkli=True, t=t)
        if t > 2.0:
            f = min(1, (t - 2.0) / 0.5)
            yazi(ctx, "Pofi'nin Aceleci Simidi", 960, 530, 84, renk='#FFFFFF',
                 olcek=f, kontur='#E8432E', kalin=16)

    c = Cekim('e01', 7.0, bahce_m('sabah'), kaydir(0, 7, (820, 560, 1.12), (1100, 560, 1.12)),
              arka=lambda ctx, t: kuslar(ctx, t, -200, 200),
              ust=ust, solma=(0.6, 0.0))
    c.efekt('kuslar', 0.0, 0.5)
    return c


def c01():
    """Tosbi incir ağacının altında domatesleri suluyor."""
    def poz(t):
        return dict(yuz=0.5, bak=(0.8, 0.4), gulum=0.8,
                    sag_hedef=(130, -250 + 8 * math.sin(t * 2)),
                    kol_sol=(0.25, 0.3), bas_egim_ek=0.05)

    def on(ctx, t, el):
        x, y = el['tosbi']['sag']
        sulama_kabi(ctx, x - 20, y - 10, aci=0.35 + 0.05 * math.sin(t * 2),
                    t=t, akit=1.0)
    o = Oyuncu('tosbi', 1330, ZEMIN, 0.95, poz=poz)
    c = Cekim('c01', 5.0, bahce_m(), kaydir(0, 5, (1380, 600, 1.3), (1420, 610, 1.4)),
              oyuncular=[o], arka=golgeler(1330), on=on)
    c.efekt('kuslar', 0.0, 0.4)
    return c


def c02():
    """Pofi koşarak gelir: "Günaydııın… Tosbiii!" """
    varis = 2.0
    px = lambda t: ak(t, [(0, -250), (varis, 690)])

    def ppoz(t):
        kos = 1.0 if t < varis else max(0, 1 - (t - varis) * 3)
        return dict(yuru=kos, adim=t * 15, egim=0.14 * kos, yuz=0.4,
                    bak=(0.8, -0.1), gulum=0.9, kas=0.4,
                    kol_sag=(2.3, 0.3) if t > 1.6 else (0.5, 0.6),
                    bob_ek=-abs(math.sin(t * 7.5)) * 25 * kos)

    def tpoz(t):
        don = zarf(t, 1.4, 9, 0.4, 0.1)
        return dict(yuz=lerp(0.5, -0.35, don), bak=(lerp(0.6, -0.8, don), 0),
                    kas=0.6 * don, gulum=lerp(0.6, 0.3, don))
    c = Cekim('c02', 4.8, bahce_m(), sabit(960, 560, 1.05),
              oyuncular=[Oyuncu('tosbi', 1250, ZEMIN, 0.95, poz=tpoz),
                         Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz, katman=1)],
              arka=golgeler(px, 1250))
    c.efekt('kosma', 0.0, 0.7)
    c.replik('pofi', 'c02_pofi.mp3', 1.9)
    return c


def c03():
    """Pofi nefes nefese: "Tosbi! Tosbi! Büyük haber!" Tosbi: "Ne oldu Pofi?" """
    c = Cekim('c03', 6.7, bahce_m(), kaydir(0, 6.7, (960, 600, 1.0), (960, 600, 1.035)))

    def ppoz(t):
        yorgun = max(0.0, 1 - t / 4.5)
        nh = lerp(4.0, 1.6, 1 - yorgun)
        salla = zarf(t, 0.3, 1.55, 0.12, 0.25)
        havada = zarf(t, 1.75, 2.85, 0.12, 0.35)
        s1 = 1.2 + 0.5 * math.sin(t * 13)
        s2 = 1.2 + 0.5 * math.sin(t * 13 + math.pi)
        h1 = 1.95 + 0.12 * math.sin(t * 16)
        h2 = 1.95 + 0.12 * math.sin(t * 16 + math.pi)
        sasir = zarf(t, 5.0, 6.7, 0.3, 0.01)
        return dict(
            nefes=math.sin(t * nh * 2 * math.pi) * lerp(0.4, 1.0, yorgun),
            bob_ek=(-abs(math.sin(t * nh * math.pi)) * 10 * yorgun
                    - 12 * havada * abs(math.sin(t * 9))),
            egim_ek=0.04 * salla * math.sin(t * 6.5),
            bas_egim_ek=-0.05 * sasir,
            yuz=0.35, bak=(0.75, -0.1 - 0.15 * sasir),
            kas=0.6 * havada + 0.3 * salla + 0.5 * sasir,
            gulum=0.85 if havada > 0.3 else lerp(0.75, 0.4, sasir),
            kol_sol=(lerp(lerp(0.25, s1, salla), h1, havada),
                     lerp(lerp(0.3, 0.9, salla), 0.3, havada)),
            kol_sag=(lerp(lerp(0.25, s2, salla), h2, havada),
                     lerp(lerp(0.3, 0.9, salla), 0.3, havada)))

    def tpoz(t):
        sasir = zarf(t, 0.5, 2.9, 0.25, 0.4)
        merak = zarf(t, 4.35, 6.7, 0.35, 0.01)
        return dict(yuz=-0.35, bak=(-0.75, 0.0),
                    egim_ek=-0.03 * sasir,
                    bas_egim_ek=-0.13 * merak + 0.04 * sasir,
                    kas=0.7 * sasir + 0.6 * merak,
                    gulum=0.1 if sasir > 0.5 else lerp(0.3, 0.9, merak),
                    el_gozluk=zarf(t, 2.55, 3.45, 0.25, 0.3),
                    kol_sag=(0.22 + 0.25 * merak, 0.3 + 0.9 * merak))
    c.oyuncular = [Oyuncu('pofi', 700, ZEMIN, 0.95, poz=ppoz),
                   Oyuncu('tosbi', 1230, ZEMIN, 0.95, poz=tpoz)]
    c.arka = birlestir(golgeler(700, 1230),
                       lambda ctx, t: kelebek(ctx, lerp(2050, -120, t / 6.7),
                                              300 + 60 * math.sin(t * 2.3), t, 1.1))
    c.replik('pofi', 'c03_pofi.mp3', 0.35)
    c.replik('tosbi', 'c03_tosbi.mp3', 3.25)
    return c


# ------------------------------------------------------------------ SAHNE 2

def c04():
    """Pofi fısıldar; Tosbi: "Ne sürprizi? Hadi söyle!" """
    b1 = 0.9
    s1 = None
    c = Cekim('c04', 7.6, bahce_m(), kaydir(0, 1.0, (960, 560, 1.1), (985, 560, 1.4)))
    s1 = c.replik('pofi', 'c04_pofi.mp3', b1)
    b2 = s1 + 0.35
    c.replik('tosbi', 'c04_tosbi.mp3', b2)
    px = lambda t: ak(t, [(0, 700), (0.8, 830)])

    def ppoz(t):
        fis = zarf(t, 0.6, s1 + 0.2, 0.3, 0.3)
        return dict(POFI_BAK, egim=0.12 * fis, sag_hedef=(95, -395) if fis > 0.3 else None,
                    kas=0.3, gulum=0.8, bak=(0.9, 0.1),
                    bob_ek=-6 * math.sin(t * 3) * (1 - fis))

    def tpoz(t):
        duy = zarf(t, b1 + kara('c04_pofi', 'doğum'), 9, 0.2, 0.1)
        fis = zarf(t, b2 - 0.2, 9, 0.3, 0.1)
        return dict(TOSBI_BAK, kas=0.8 * duy, egim=-0.08 * fis,
                    sol_hedef=(-90, -395) if fis > 0.3 else None,
                    gulum=lerp(0.4, 0.9, duy))
    c.oyuncular = [Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz),
                   Oyuncu('tosbi', 1170, ZEMIN, 0.95, poz=tpoz)]
    c.arka = golgeler(px, 1170)
    return c


def c05():
    """Pofi hayal kurar: çay ve simit balonu; "Simidi biz yapacağız!" """
    c = Cekim('c05', 9.0, bahce_m(), kaydir(0, 9, (900, 470, 1.55), (900, 470, 1.65)))
    bas = 0.6
    c.replik('pofi', 'c05_pofi.mp3', bas)
    hey = bas + kara('c05_pofi', 'Simidi')
    hey2 = bas + KELIME['c05_pofi'][-3][1]   # ikinci "Simidi"
    c.efekt('hayal', 0.5, 0.6)
    c.efekt('zipla', hey2, 0.6)

    def ppoz(t):
        hayal = zarf(t, 0.4, hey2, 0.4, 0.2)
        cos = zarf(t, hey2, 99, 0.15, 0.1)
        return dict(yuz=0.25, bak=(0.6 * hayal, -0.8 * hayal),
                    kirp=0.3 * hayal if hayal > 0.5 else None,
                    sol_hedef=(-25, -330) if hayal > 0.3 else None,
                    sag_hedef=(25, -330) if hayal > 0.3 else None,
                    kol_sol=(lerp(0.25, 2.0, cos), 0.3), kol_sag=(lerp(0.25, 2.0, cos), 0.3),
                    bob_ek=-abs(math.sin((t - hey2) * 7)) * 40 * cos,
                    kas=0.4 * hayal + 0.8 * cos, gulum=0.9)

    def ic(ctx, x, y, s):
        simit(ctx, x - 45 * s, y + 10 * s, 52 * s, 'altin')
        cay_bardagi(ctx, x + 70 * s, y + 40 * s, 1.3 * s)
        buhar(ctx, x + 70 * s, y - 50 * s, c._t, 3, 0.6 * s, 0.8)

    def on(ctx, t, el):
        c._t = t
        f = zarf(t, 0.5, hey2, 1.4, 0.25)
        hayal_balonu(ctx, 1180, 300, f, ic)
        if t > hey2:
            yildizlar(ctx, 760, 260, t, 230, 7)
    c._t = 0
    c.oyuncular = [Oyuncu('pofi', 760, ZEMIN, 0.95, poz=lambda t: {k: v for k, v in ppoz(t).items() if v is not None})]
    c.arka = golgeler(760)
    c.on = on
    return c


def c06():
    """Tosbi endişeli: "Ama Pofi, biz hiç simit yapmadık ki." """
    c = Cekim('c06', 4.6, bahce_m(), sabit(1210, 490, 1.55))
    c.replik('tosbi', 'c06_tosbi.mp3', 0.5)
    tx = lambda t: ak(t, [(0, 1230), (1.2, 1270)])

    def poz(t):
        k = math.sin(t * 5)
        return dict(TOSBI_BAK, kas=-1.0, gulum=-0.5,
                    sol_hedef=(-30 + 10 * k, -200), sag_hedef=(30 - 10 * k, -205),
                    egim_ek=-0.03)
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.95, poz=poz)]
    c.arka = golgeler(tx)
    return c


def c07():
    """Pofi: "Hadi deneyelim!" Tosbi iç çeker, gülümser."""
    c = Cekim('c07', 7.0, bahce_m(), sabit(960, 560, 1.05))
    c.replik('pofi', 'c07_pofi.mp3', 0.4)
    tb = 1.8
    c.replik('tosbi', 'c07_tosbi.mp3', tb)
    ama = tb + kara('c07_tosbi', 'ama')

    def ppoz(t):
        ac = zarf(t, 0.25, 2.6, 0.15, 0.5)
        return dict(POFI_BAK, kol_sol=(lerp(0.25, 1.85, ac), 0.2),
                    kol_sag=(lerp(0.25, 1.85, ac), 0.2), kas=0.5 * ac + 0.2,
                    gulum=0.9, bob_ek=-14 * ac * abs(math.sin(t * 6)))

    def tpoz(t):
        ic = zarf(t, tb - 0.1, ama, 0.3, 0.3)
        gul = zarf(t, ama - 0.1, 99, 0.3, 0.1)
        return dict(TOSBI_BAK, bob_ek=10 * ic, kirp=0.5 * ic if ic > 0.2 else None,
                    gulum=lerp(0.2, 0.95, gul), bas_egim_ek=0.08 * math.sin(t * 4) * gul,
                    el_gozluk=zarf(t, ama + 2.0, ama + 3.0, 0.2, 0.2))
    c.oyuncular = [Oyuncu('pofi', 700, ZEMIN, 0.95, poz=ppoz),
                   Oyuncu('tosbi', 1230, ZEMIN, 0.95,
                          poz=lambda t: {k: v for k, v in tpoz(t).items() if v is not None})]
    c.arka = golgeler(700, 1230)
    return c


def e02():
    """Pofi önde koşar, sabırsızca bekler; Tosbi ağır ağır yürür."""
    c = Cekim('e02', 6.4, bahce_m(), sabit(1050, 560, 1.0), solma=(0, 0.5))
    hb = 2.0
    s = c.replik('pofi', 'e02_pofi.mp3', hb)
    px = lambda t: ak(t, [(0.2, 700), (1.7, 1560), (s + 0.2, 1560), (6.4, 2350)])
    tx = lambda t: lerp(1230, 1560, t / 6.4)

    def ppoz(t):
        kos = 1.0 if (0.2 < t < 1.7 or t > s + 0.2) else 0.0
        bekle = 1.0 - kos
        return dict(yuru=kos, adim=t * 15, egim=0.14 * kos,
                    yon=-1 if (1.75 < t < s + 0.25) else 1, yuz=0.4,
                    bak=(0.8, -0.1), kas=0.6 * bekle, gulum=0.7,
                    kol_sag=(lerp(0.3, 2.2 + 0.3 * math.sin(t * 12), bekle), 0.4),
                    bob_ek=-abs(math.sin(t * 7.5)) * 22 * kos
                    - abs(math.sin(t * 9)) * 6 * bekle)

    def tpoz(t):
        return dict(yuru=0.55, adim=t * 4.5, yuz=0.5, bak=(0.9, 0),
                    gulum=0.5, kas=0.2)
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.95, poz=tpoz),
                   Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz, katman=1)]
    c.arka = golgeler(px, tx)
    c.efekt('kosma', 0.2, 0.6)
    c.efekt('kosma', s + 0.2, 0.6)
    return c


# ------------------------------------------------------------------ SAHNE 3 (fırın)

BABA_X, POFI_FX, TOSBI_FX = 800, 420, 1290


def tezgah_on(*ekler, x1=180, x2=1560, un=True):
    def f(ctx, t, el):
        tezgah(ctx, x1, x2, TEZ_Y, un=un)
        for e in ekler:
            if e:
                e(ctx, t, el)
    return f


def c08():
    """Fırının kuruluş çekimi: raflarda simitler, buhar."""
    def arka(ctx, t):
        for x in (425, 520, 615, 710, 805):
            buhar(ctx, x, 270, t + x * 0.01, 2, 0.6, 0.45)
    c = Cekim('c08', 4.6, firin_m(), kaydir(0, 4.6, (640, 470, 1.35), (1260, 470, 1.35)),
              arka=arka, solma=(0.5, 0))
    c.efekt('firin_ortam', 0.0, 0.5)
    return c


def c09():
    """Baba hamur yoğurur: "Simit mi? Harika fikir! … un, su, tuz, maya." """
    c = Cekim('c09', 10.6, firin_m(), sabit(860, 560, 1.05))
    b = 0.6
    c.replik('baba', 'c09_baba.mp3', b)
    anlar = {ad: b + kara('c09_baba', k) for ad, k in
             (('un', 'Un'), ('su', 'su,'), ('tuz', 'tuz'), ('maya', 'maya'))}
    c.efekt('yogurma', 0.3, 0.5)
    for ad in anlar:
        c.efekt('pop', anlar[ad], 0.5)

    def bpoz(t):
        y = math.sin(t * 7)
        return dict(yuz=0.0, bak=(0.0, 0.7), gulum=0.9, kas=0.3,
                    sol_hedef=(-70 + 10 * y, -300 + 18 * y),
                    sag_hedef=(70 - 10 * y, -300 - 18 * y), egim_ek=0.03 * y,
                    bas_egim_ek=0.04 * y)

    def ppoz(t):
        return dict(yuz=0.45, bak=(0.8, 0.2), gulum=0.9, kas=0.6,
                    sol_hedef=(-60, -250), sag_hedef=(80, -250))

    def tpoz(t):
        return dict(yuz=-0.45, bak=(-0.8, 0.2), gulum=0.8, kas=0.5,
                    sol_hedef=(-80, -250), sag_hedef=(60, -250))

    def ek(ctx, t, el):
        y = math.sin(t * 7)
        boya(ctx, lambda cc: elips(cc, BABA_X, TEZ_Y - 30, 120 + 14 * y, 45 - 8 * y),
             '#F6E9CF', boyut=200)
        bx, by = el['baba']['sol']
        bx2, by2 = el['baba']['sag']
        for x, yy in ((bx, by), (bx2, by2)):
            boya(ctx, lambda cc, x=x, yy=yy: elips(cc, x, yy + 6, 26, 24), '#6E2C14',
                 boyut=70)
        un_bulutu(ctx, BABA_X, TEZ_Y - 50, (t % 1.6) / 1.6, 0.7, int(t / 1.6))
        for i, (ad, mx) in enumerate((('un', 1080), ('su', 1180), ('tuz', 1270),
                                      ('maya', 1360))):
            parla = zarf(t, anlar[ad], anlar[ad] + 1.2, 0.1, 0.5)
            malzeme(ctx, ad, {'un': 1000, 'su': 1085, 'tuz': 1160, 'maya': 1230}[ad],
                    TEZ_Y + 2, 0.8, parla)
    c.oyuncular = [Oyuncu('baba', BABA_X, TEZ_AYAK, 0.85, poz=bpoz),
                   Oyuncu('pofi', POFI_FX, TEZ_AYAK, 0.8, poz=ppoz),
                   Oyuncu('tosbi', TOSBI_FX, TEZ_AYAK, 0.8, poz=tpoz)]
    c.on = tezgah_on(ek)
    return c


def c10():
    """Tosbi: "Maya ne işe yarıyor?" Baba: "Maya hamuru kabartır… Bir saat!" """
    c = Cekim('c10', 11.0, firin_m(), None)
    tb = 0.4
    c.replik('tosbi', 'c10_tosbi.mp3', tb)
    bb = 2.5
    c.replik('baba', 'c10_baba.mp3', bb)
    bir_saat = bb + KELIME['c10_baba'][-3][1]
    c.kamera = kameralar([(0, (TOSBI_FX - 60, 740, 1.6)), (2.3, (BABA_X + 40, 560, 1.5)),
                          (bir_saat - 0.2, (BABA_X, 520, 1.85))])

    def bpoz(t):
        parmak = zarf(t, bb + 0.3, 99, 0.3, 0.1)
        ciddi = zarf(t, bir_saat - 0.1, 99, 0.2, 0.1)
        return dict(yuz=0.15, bak=(0.3, 0.1), gulum=lerp(0.9, 0.3, ciddi),
                    kas=0.4 + 0.6 * ciddi,
                    sag_hedef=(150, -560 + 10 * math.sin(t * 5)) if parmak > 0.5 else None,
                    sol_hedef=(-60, -300))

    def tpoz(t):
        return dict(yuz=-0.45, bak=(-0.8, -0.2), kas=0.6, gulum=0.6,
                    bas_egim_ek=-0.1, el_gozluk=zarf(t, 0.0, 0.8, 0.2, 0.3))

    def ek(ctx, t, el):
        boya(ctx, lambda cc: elips(cc, BABA_X, TEZ_Y - 25, 110, 40), '#F6E9CF', boyut=200)
        if t > bb + 0.6:
            x, y = el['baba']['sag']
            cizgi(ctx, [(x, y - 5), (x + 4, y - 55)], kalin=26)
            cizgi(ctx, [(x, y - 5), (x + 4, y - 55)], kalin=16, renk='#6E2C14')
    c.oyuncular = [Oyuncu('baba', BABA_X, TEZ_AYAK, 0.85,
                          poz=lambda t: {k: v for k, v in bpoz(t).items() if v is not None}),
                   Oyuncu('pofi', POFI_FX, TEZ_AYAK, 0.8, poz=lambda t: dict(yuz=0.45, bak=(0.8, -0.2), kas=0.5)),
                   Oyuncu('tosbi', TOSBI_FX, TEZ_AYAK, 0.8, poz=tpoz)]
    c.on = tezgah_on(ek)
    return c


def c11():
    """Telefon çalar; Baba: "Eyvah, sipariş var!…" ve aceleyle çıkar."""
    c = Cekim('c11', 7.6, None, sabit(860, 540, 1.05))
    c.efekt('telefon', 0.2, 0.8)
    bb = 1.5
    s = c.replik('baba', 'c11_baba.mp3', bb)
    cik = bb + kara('c11_baba', 'Hamuru') + 0.8
    bx = lambda t: ak(t, [(cik, BABA_X), (7.6, -350)])
    c.mekan = firin_m(tel=lambda t: zarf(t, 0.2, 1.3, 0.05, 0.05))

    def bpoz(t):
        sasir = zarf(t, 0.2, 2.5, 0.15, 0.5)
        yuru = 1.0 if t > cik else 0.0
        return dict(yuz=lerp(0.6, 0.0, zarf(t, 2.2, 99, 0.3, 0.1)),
                    bak=(0.8 if t < 2.2 else -0.3, -0.5 if t < 2.2 else 0.1),
                    kas=1.0 * sasir + 0.3, gulum=0.4 if sasir > 0.5 else 0.8,
                    sag_hedef=(250, -500) if 0.8 < t < 1.6 else None,
                    yuru=yuru, adim=t * 10,
                    kol_sag=(2.4 + 0.3 * math.sin(t * 12), 0.3) if t > cik + 0.2 else (0.3, 0.3),
                    yon=-1 if t > cik else 1)

    def ek(ctx, t, el):
        boya(ctx, lambda cc: elips(cc, BABA_X, TEZ_Y - 25, 110, 40), '#F6E9CF', boyut=200)
    c.oyuncular = [Oyuncu('baba', bx, TEZ_AYAK, 0.85,
                          poz=lambda t: {k: v for k, v in bpoz(t).items() if v is not None}),
                   Oyuncu('pofi', POFI_FX, TEZ_AYAK, 0.8,
                          poz=lambda t: dict(yuz=0.4, bak=(0.8 if t < cik else -0.8, -0.3), kas=0.6)),
                   Oyuncu('tosbi', TOSBI_FX, TEZ_AYAK, 0.8,
                          poz=lambda t: dict(yuz=-0.5, bak=(-0.8, -0.3), kas=0.6))]
    c.on = tezgah_on(ek)
    return c


def c12():
    """Pofi ve Tosbi kapıya el sallar: "Tamaaam!" """
    c = Cekim('c12', 3.2, firin_m(), sabit(860, 560, 1.05), solma=(0, 0.35))
    c.replik(('pofi', 'tosbi'), 'c12_ikisi.mp3', 0.4)

    def p(yon):
        return lambda t: dict(yuz=-0.6, bak=(-0.9, -0.1), gulum=0.95, kas=0.5,
                              kol_sol=(2.3 + 0.35 * math.sin(t * 11), 0.3),
                              bas_egim_ek=0.08 * math.sin(t * 6))
    c.oyuncular = [Oyuncu('pofi', POFI_FX, TEZ_AYAK, 0.8, poz=p(1)),
                   Oyuncu('tosbi', TOSBI_FX, TEZ_AYAK, 0.8, poz=p(1))]
    c.on = tezgah_on(lambda ctx, t, el: boya(ctx, lambda cc: elips(cc, BABA_X, TEZ_Y - 25, 110, 40),
                                             '#F6E9CF', boyut=200))
    return c


# ------------------------------------------------------------------ SAHNE 4

PX4, TX4, HAMUR_X = 560, 1180, 870


def hamur_topu(ctx, x, t, sik=0.0):
    boya(ctx, lambda cc: elips(cc, x, TEZ_Y - 28, 115 + 14 * sik, 42 - 8 * sik),
         '#F6E9CF', boyut=200)


def c13():
    """Pofi yoğurur, Tosbi un serper; un bulutu."""
    c = Cekim('c13', 4.6, firin_m(), sabit(870, 560, 1.12), solma=(0.35, 0))
    c.efekt('yogurma', 0.1, 0.6)
    c.efekt('un_puf', 1.2, 0.6)
    c.efekt('un_puf', 3.0, 0.6)

    def ppoz(t):
        y = math.sin(t * 11)
        return dict(yuz=0.3, bak=(0.4, 0.8), gulum=0.95, kas=0.4,
                    sol_hedef=(140 + 15 * y, -260 + 25 * y),
                    sag_hedef=(320 - 15 * y, -260 - 25 * y),
                    bob_ek=-4 * abs(y))

    def tpoz(t):
        return dict(yuz=-0.3, bak=(-0.5, 0.8), gulum=0.8,
                    sol_hedef=(-250 + 20 * math.sin(t * 9), -330 + 12 * math.sin(t * 13)),
                    kol_sag=(0.3, 0.3))

    def ek(ctx, t, el):
        hamur_topu(ctx, HAMUR_X, t, math.sin(t * 11))
        for k in ('sol', 'sag'):
            x, y = el['pofi'][k]
            boya(ctx, lambda cc, x=x, y=y: elips(cc, x, y + 6, 24, 22), '#7A3317', boyut=70)
        x, y = el['tosbi']['sol']
        rnd = random.Random(int(t * 24))
        for i in range(14):
            f = ((t * 2 + i / 14) % 1)
            elips(ctx, x + rnd.uniform(-30, 30), y + 20 + f * (TEZ_Y - y - 40), 4, 4)
            ctx.set_source_rgba(1, 1, 1, 0.9)
            ctx.fill()
        un_bulutu(ctx, HAMUR_X, TEZ_Y - 40, (t - 1.2) / 1.4, 1.0, 2)
        un_bulutu(ctx, HAMUR_X + 60, TEZ_Y - 40, (t - 3.0) / 1.4, 0.9, 5)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82, poz=ppoz),
                   Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82, poz=tpoz)]
    c.on = tezgah_on(ek)
    return c


def e03():
    """Pofi undan hapşırır, yüzü bembeyaz olur, kıkırdar."""
    hap = 1.15
    c = Cekim('e03', 4.4, firin_m(), sabit(PX4 + 40, 676, 1.75))
    c.efekt('hapsirik', hap - 0.55, 0.8)
    c.efekt('un_puf', hap, 0.7)

    def poz(t):
        once = zarf(t, 0.3, hap, 0.5, 0.02)
        sonra = t > hap
        kik = zarf(t, hap + 1.4, 99, 0.2, 0.1)
        return dict(yuz=0.2, bak=(0.2, -0.3),
                    bas_egim_ek=-0.15 * once + (0.12 if hap < t < hap + 0.25 else 0),
                    kirp=0.6 * once if once > 0.1 else None,
                    agiz=0.5 * once + (0.9 if hap < t < hap + 0.3 else 0) + 0.4 * kik * abs(math.sin(t * 14)),
                    un=1.0 if sonra else 0.25, kas=0.5 * once,
                    mutlu=1.0 if kik > 0.5 else 0.0, gulum=0.9,
                    bob_ek=-8 * kik * abs(math.sin(t * 14)),
                    kirp_yok=(hap + 0.4 < t < hap + 1.2) and False)

    def ek(ctx, t, el):
        hamur_topu(ctx, HAMUR_X, t)
        un_bulutu(ctx, PX4 + 40, 300, (t - hap) / 1.2, 1.8, 7)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82,
                          poz=lambda t: {k: v for k, v in poz(t).items() if v is not None})]
    c.on = tezgah_on(ek)
    return c


UN = 0.6   # hapşırıktan sonra Pofi'nin üstündeki un


def c14():
    """Pofi burnunu hamura dayar: "Hmm. Hâlâ kabarmadı." """
    c = Cekim('c14', 3.6, firin_m(), sabit(HAMUR_X - 80, 690, 1.9))
    c.replik('pofi', 'c14_pofi.mp3', 0.6)

    def poz(t):
        return dict(yuz=0.6, bak=(0.6, 0.9), kas=-0.2, gulum=-0.3, un=UN,
                    egim=0.18, bob_ek=40 + 4 * abs(math.sin(t * 9)),
                    sol_hedef=(120, -200), sag_hedef=(300, -200))
    c.oyuncular = [Oyuncu('pofi', PX4 + 60, TEZ_AYAK, 0.82, poz=poz)]
    c.on = tezgah_on(lambda ctx, t, el: hamur_topu(ctx, HAMUR_X, t))
    return c


def c15():
    """Tosbi saate bakar: "Pofi, daha bir dakika oldu. Elli dokuz dakika var." """
    c = Cekim('c15', 4.8, None, None)
    c.replik('tosbi', 'c15_tosbi.mp3', 0.4)
    c.efekt('tik_tak', 1.2, 0.6)
    c.mekan = firin_m(saat_dk=lambda t: ak(t, [(1.4, 0.0), (2.0, 1.0)]))
    c.kamera = kameralar([(0, (TX4 - 40, 620, 1.55)), (1.2, (1000, 205, 3.0)),
                          (2.5, (TX4 - 40, 620, 1.55))])

    def poz(t):
        return dict(yuz=-0.35, bak=(-0.6, -0.9) if t < 2.5 else (-0.8, 0.0),
                    bas_egim_ek=-0.06, kas=0.3, gulum=0.4,
                    el_gozluk=zarf(t, 2.6, 3.6, 0.2, 0.3))
    c.oyuncular = [Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82, poz=poz),
                   Oyuncu('pofi', PX4, TEZ_AYAK, 0.82, poz=lambda t: dict(POFI_BAK, un=UN))]
    c.on = tezgah_on(lambda ctx, t, el: hamur_topu(ctx, HAMUR_X, t))
    return c


def c16():
    """Pofi: "Elli dokuz dakika mı? Çok uzun! Buldum! Fırına koyalım!" """
    c = Cekim('c16', 7.2, firin_m(), sabit(860, 520, 1.25))
    b = 0.4
    c.replik('pofi', 'c16_pofi.mp3', b)
    fikir = b + kara('c16_pofi', 'Buldum')
    c.efekt('fikir', fikir - 0.15, 0.7)

    def poz(t):
        sok = zarf(t, b, fikir - 0.3, 0.15, 0.3)
        fk = zarf(t, fikir - 0.2, 99, 0.15, 0.1)
        goster = zarf(t, fikir + 0.9, 99, 0.3, 0.1)
        return dict(yuz=0.4 * fk, bak=(0.9 * fk, -0.3), un=UN,
                    kas=1.0 * sok + 0.8 * fk, gulum=lerp(0.2, 0.95, fk),
                    sol_hedef=(-60, -470) if sok > 0.5 else None,
                    sag_hedef=(60, -470) if sok > 0.5 else None,
                    kol_sag=(lerp(0.3, 2.0, goster), 0.1),
                    bob_ek=-25 * zarf(t, fikir - 0.2, fikir + 0.4, 0.1, 0.3))

    def ek(ctx, t, el):
        hamur_topu(ctx, HAMUR_X, t)
        if t > fikir - 0.2:
            yildizlar(ctx, PX4, 300, t, 200, 6, s=1.2)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82,
                          poz=lambda t: {k: v for k, v in poz(t).items() if v is not None}),
                   Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82,
                          poz=lambda t: dict(TOSBI_BAK, kas=0.5, gulum=0.4))]
    c.on = tezgah_on(ek)
    return c


def c17():
    """Tosbi: "Emin misin?…" Pofi simit halkası yapar: "Hadi deneyelim!" """
    c = Cekim('c17', 5.6, firin_m(), sabit(870, 560, 1.12))
    s = c.replik('tosbi', 'c17_tosbi.mp3', 0.3)
    pb = s + 0.3
    c.replik('pofi', 'c17_pofi.mp3', pb)

    def ppoz(t):
        return dict(yuz=0.3, bak=(0.3, 0.8) if t < pb - 0.2 else (0.8, -0.1),
                    un=UN, gulum=0.95, kas=0.3,
                    sol_hedef=(180, -290 + 8 * math.sin(t * 8)),
                    sag_hedef=(330, -290 - 8 * math.sin(t * 8)))

    def ek(ctx, t, el):
        (x1, y1), (x2, y2) = el['pofi']['sol'], el['pofi']['sag']
        simit(ctx, (x1 + x2) / 2, (y1 + y2) / 2 + 10, 70, 'cig', aci=0.1 * math.sin(t * 4))
        for x, y in ((x1, y1), (x2, y2)):
            boya(ctx, lambda cc, x=x, y=y: elips(cc, x, y + 6, 24, 22), '#7A3317', boyut=70)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82, poz=ppoz),
                   Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82,
                          poz=lambda t: dict(TOSBI_BAK, kas=-1.0, gulum=-0.4,
                                             el_gozluk=zarf(t, 0.0, 0.8, 0.2, 0.3)))]
    c.on = tezgah_on(ek)
    return c


def c18():
    """Hızlı montaj: pekmeze batır, susama bula, tepsiyi fırına sür."""
    def mekan(ctx, t):
        firin(ctx, t, kapak=1.0 if t > 4.0 else 0.0)
    c = Cekim('c18', 6.2, mekan,
              kameralar([(0, (700, 760, 2.3)), (2.0, (1060, 760, 2.3)),
                         (4.0, (1400, 560, 1.5))]))
    c.efekt('gecis', 1.9, 0.5)
    c.efekt('gecis', 3.9, 0.5)
    c.efekt('tepsi', 4.4, 0.8)

    def on(ctx, t, el):
        if t < 4.0:
            tezgah(ctx, 180, 1560, TEZ_Y)
            kase(ctx, 700, TEZ_Y + 8, 95, renk='#6B3A1E')
            dolgu(ctx, lambda cc: elips(cc, 700, TEZ_Y - 7, 85, 13), '#5A2A10')
            kase(ctx, 1060, TEZ_Y + 8, 95, renk='#E8D7B0')
            for i in range(40):
                rr = random.Random(i)
                dolgu(ctx, lambda cc, rr=rr: elips(cc, 1060 + rr.uniform(-75, 75),
                                                   TEZ_Y - 7 + rr.uniform(-9, 9), 3.5, 2),
                      '#FFF3D0')
            if t < 2.0:
                f = t / 2.0
                y = TEZ_Y - 90 + 70 * math.sin(f * math.pi * 2) ** 2
                simit(ctx, 700, y, 55, 'cig' if f < 0.3 else 'pekmezli', susam=False)
                boya(ctx, lambda cc: elips(cc, 640, y - 10, 22, 20), '#7A3317', boyut=60)
                boya(ctx, lambda cc: elips(cc, 760, y - 10, 22, 20), '#7A3317', boyut=60)
            else:
                f = (t - 2.0) / 2.0
                simit(ctx, 1060 + 30 * math.sin(f * 12), TEZ_Y - 40, 55,
                      'pekmezli', susam=f > 0.3)
                boya(ctx, lambda cc: elips(cc, 1000, TEZ_Y - 60, 22, 20), '#7A3317', boyut=60)
        else:
            f = min(1, (t - 4.2) / 1.2)
            tepsi(ctx, lerp(900, 1400, f), 690, 280, 'pekmezli', 3, 42)
    c.on = on
    return c


def e04():
    """Fırının içinden: Pofi ve Tosbi camdan bakar; turuncu ışık."""
    c = Cekim('e04', 4.2, firin_m(), sabit(960, 742, 1.6))
    c.efekt('tik_tak', 0.0, 0.5)

    def ppoz(t):
        return dict(yuz=0.0, bak=(0.0, 0.0), gulum=0.8, kas=0.6, un=UN,
                    bob_ek=-abs(math.sin(t * 8)) * 22,
                    sol_hedef=(-160, -470), sag_hedef=(160, -470))

    def tpoz(t):
        return dict(yuz=0.0, bak=(0.0, 0.1), gulum=0.5, kas=0.2,
                    el_gozluk=zarf(t, 1.5, 2.6, 0.2, 0.3), sag_hedef=(150, -470))

    def ust(ctx, t):
        ctx.set_source_rgba(1.0, 0.55, 0.15, 0.28)
        ctx.paint()
        ctx.new_path()
        ctx.rectangle(0, 0, W, H)
        ctx.new_sub_path()
        x, y, w, h, r = 170, 110, W - 340, H - 220, 60
        ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        ctx.arc(x + w - r, y + r, r, 1.5 * math.pi, 2 * math.pi)
        ctx.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi)
        ctx.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi)
        ctx.close_path()
        ctx.set_fill_rule(1)
        ctx.set_source_rgb(*hex2rgb('#3A3D42'))
        ctx.fill()
        ctx.set_fill_rule(0)
        cizgi(ctx, [(200, 160), (420, 160)], kalin=6, renk='#FFFFFF')
        g = 0.5 + 0.5 * math.sin(t * 9)
        ctx.set_source_rgba(1.0, 0.6, 0.2, 0.08 * g)
        ctx.paint()
    c.oyuncular = [Oyuncu('pofi', 760, 1150, 0.95, poz=ppoz),
                   Oyuncu('tosbi', 1160, 1150, 0.95, poz=tpoz)]
    c.ust = ust
    return c


# ------------------------------------------------------------------ SAHNE 5

def c19():
    """Fırın açılır: duman, dümdüz simitler."""
    c = Cekim('c19', 4.4, firin_m(kapak=lambda t: ak(t, [(0.4, 0.0), (1.2, 1.0)])),
              sabit(1400, 560, 1.3))
    c.efekt('firin_kapak', 0.3, 0.8)
    c.efekt('duman', 1.0, 0.8)
    c.efekt('womp', 2.0, 0.6)

    def arka(ctx, t):
        if t > 0.9:
            tepsi(ctx, 1400, 690, 260, 'yassi', 3, 40)

    def on(ctx, t, el):
        duman(ctx, 1400, 600, (t - 1.0) / 1.6, 1.3)

    def p(ad):
        def f(t):
            egil = zarf(t, 2.0, 99, 0.4, 0.1)
            d = dict(un=UN if ad == 'pofi' else 0.0, kas=-0.6 * egil + 0.6,
                     gulum=lerp(0.8, -0.4, egil), bak=(0.8 if ad == 'pofi' else -0.8, 0.5))
            d['yuz'] = 0.5 if ad == 'pofi' else -0.5
            d['egim'] = (0.1 if ad == 'pofi' else -0.1) * egil
            return d
        return f
    c.oyuncular = [Oyuncu('pofi', 1030, 1080, 0.85, poz=p('pofi'), katman=2),
                   Oyuncu('tosbi', 1780, 1080, 0.85, poz=p('tosbi'), katman=2)]
    c.arka = arka
    c.on = on
    return c


def c20():
    """Pofi sert simidi ısırır: "Ay! Dişim!" """
    c = Cekim('c20', 3.6, firin_m(), sabit(PX4 + 20, 673, 1.9))
    isir = 0.6
    c.efekt('kirt', isir, 0.9)
    c.replik('pofi', 'c20_pofi.mp3', 1.1)

    def poz(t):
        don = zarf(t, isir, 1.1, 0.02, 0.1)
        aci = zarf(t, 1.0, 99, 0.1, 0.1)
        return dict(yuz=0.1, bak=(0.0, 0.0) if t < 1 else (0.0, -0.4), un=UN,
                    sag_hedef=(60, -350) if t < 1.6 else (120, -250),
                    sol_hedef=(-150, -400) if aci > 0.3 else None,
                    kas=1.0 * don - 0.7 * aci, gulum=-0.6 * aci + 0.6 * (1 - aci),
                    kirp=0.5 * aci if aci > 0.3 else None,
                    egim_ek=0.04 * math.sin(t * 30) * zarf(t, 1.0, 1.8, 0.05, 0.2))

    def on(ctx, t, el):
        x, y = el['pofi']['sag']
        simit(ctx, x - 10, y - 10, 55, 'yassi', aci=-0.4)
        boya(ctx, lambda cc: elips(cc, x, y + 6, 24, 22), '#7A3317', boyut=70)
        if t > 1.0:
            yildizlar(ctx, PX4 + 20, 240, t, 170, 5, s=1.1)
        if isir < t < isir + 0.25:
            yazi(ctx, 'KIRT!', PX4 + 300, 300, 90, renk='#FFD93B', aci=0.15)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82,
                          poz=lambda t: {k: v for k, v in poz(t).items() if v is not None})]
    c.on = birlestir(lambda ctx, t, el: tezgah(ctx, 180, 1560, TEZ_Y), on)
    return c


def c21():
    """Tosbi simide vurur: "tok tok" "Bu simit değil Pofi, bu taş!" """
    c = Cekim('c21', 5.0, firin_m(), sabit(TX4 - 120, 560, 1.5))
    c.efekt('tok_tok', 0.45, 0.9)
    c.replik('tosbi', 'c21_tosbi.mp3', 1.4)

    def poz(t):
        vur = 0.0
        for v in (0.45, 0.85):
            vur = max(vur, zarf(t, v - 0.15, v + 0.1, 0.12, 0.08))
        return dict(yuz=-0.3, bak=(-0.4, 0.7) if t < 1.3 else (-0.8, -0.1),
                    kirp=0.45, gulum=0.05, kas=0.1,
                    sol_hedef=(-280, -250 + 60 * (1 - vur)) if t < 1.3 else None)

    def on(ctx, t, el):
        simit(ctx, TX4 - 320, TEZ_Y - 14, 60, 'yassi')
        for v in (0.45, 0.85):
            if v < t < v + 0.3:
                yazi(ctx, 'TOK', TX4 - 340 + (v - 0.45) * 160, TEZ_Y - 140, 64,
                     renk='#FF8A3D', aci=-0.1)
    c.oyuncular = [Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82, poz=poz),
                   Oyuncu('pofi', PX4, TEZ_AYAK, 0.82,
                          poz=lambda t: dict(POFI_BAK, un=UN, kas=-0.6, gulum=-0.4))]
    c.on = birlestir(lambda ctx, t, el: tezgah(ctx, 180, 1560, TEZ_Y), on)
    return c


def c22():
    """Pofi ağlamaklı; Tosbi elini omzuna koyar: "Üzülme…" """
    c = Cekim('c22', 9.4, firin_m(), sabit(950, 520, 1.3), solma=(0, 0.6))
    s = c.replik('pofi', 'c22_pofi.mp3', 0.5)
    tb = s + 0.3
    c.replik('tosbi', 'c22_tosbi.mp3', tb)
    PX, TX, S = 790, 1130, 0.82

    def ppoz(t):
        uz = zarf(t, 0.2, 99, 0.9, 0.1)
        return dict(un=UN, kulak=uz, yas=uz, kas=-1.0 * uz, gulum=-0.8 * uz,
                    bak=(0.2, 0.6 - 0.8 * zarf(t, tb + 1, 99, 0.4, 0.1)),
                    bas_egim_ek=0.08 * uz, yuz=0.15 + 0.25 * zarf(t, tb, 99, 0.4, 0.1))
    omuz = (PX + 80 * S, TEZ_AYAK - 330 * S)

    def tpoz(t):
        dok = zarf(t, s - 0.2, 99, 0.6, 0.1)
        hedef = yerel(omuz, TX, TEZ_AYAK, S)
        return dict(TOSBI_BAK, kas=-0.6, gulum=0.6,
                    sol_hedef=(lerp(-150, hedef[0], dok), lerp(-150, hedef[1], dok)),
                    egim_ek=-0.06 * dok)
    c.oyuncular = [Oyuncu('pofi', PX, TEZ_AYAK, S, poz=ppoz),
                   Oyuncu('tosbi', TX, TEZ_AYAK, S, poz=tpoz, katman=1)]
    c.on = birlestir(lambda ctx, t, el: tezgah(ctx, 180, 1560, TEZ_Y),
                     lambda ctx, t, el: simit(ctx, 1380, TEZ_Y - 14, 55, 'yassi'))
    return c


def e05():
    """Bahçe yolunda ağır ağır yürürler; Pofi çakıl taşına vurur."""
    c = Cekim('e05', 5.6, bahce_m('ogle'), sabit(960, 560, 1.05), ust=ust_isik('ogle'),
              solma=(0.6, 0))
    px = lambda t: lerp(1500, 820, t / 5.6)
    tx = lambda t: lerp(1820, 1180, t / 5.6)
    vur = 2.4

    def ppoz(t):
        return dict(yon=-1, yuru=0.5, adim=t * 4.2, kulak=0.6, kas=-0.8, gulum=-0.5,
                    bak=(0.3, 0.8), bas_egim_ek=0.12, un=UN * 0.5, yuz=0.2)

    def tpoz(t):
        return dict(yon=-1, yuru=0.45, adim=t * 3.6 + 1, kas=-0.5, gulum=0.1,
                    bak=(0.6, 0.3), yuz=0.3)

    def on(ctx, t, el):
        if t < vur:
            x = px(vur) - 120
            y = ZEMIN - 10
        else:
            f = min(1, (t - vur) / 1.6)
            x = px(vur) - 120 - 420 * f
            y = ZEMIN - 10 - 90 * abs(math.sin(f * math.pi * 2)) * (1 - f)
        cakil(ctx, x, y)
    c.oyuncular = [Oyuncu('tosbi', tx, ZEMIN, 0.95, poz=tpoz),
                   Oyuncu('pofi', px, ZEMIN, 0.95, poz=ppoz, katman=1)]
    c.arka = golgeler(px, tx)
    c.on = on
    return c


# ------------------------------------------------------------------ SAHNE 6

DEDE_X, MASA_X, MASA_Y = 1350, 1350, 840


def masa_on(cay=True, simitler=False, w=560):
    def f(ctx, t, el):
        masa(ctx, MASA_X, MASA_Y, w)
        if cay:
            cay_bardagi(ctx, MASA_X + 150, MASA_Y - 6, 1.1)
            buhar(ctx, MASA_X + 150, MASA_Y - 80, t, 2, 0.5, 0.5)
        if simitler:
            tepsi(ctx, MASA_X - 100, MASA_Y - 8, 220, 'altin', 3, 34)
    return f


def c23():
    """Dede çayını içer: "Ooo, benim minik pandam neden böyle üzgün?" """
    c = Cekim('c23', 4.4, bahce_m('ogle'), sabit(DEDE_X - 120, 540, 1.3), ust=ust_isik('ogle'))
    c.replik('dede', 'c23_dede.mp3', 1.3)

    def poz(t):
        ic = zarf(t, 0.1, 1.1, 0.3, 0.3)
        return dict(yuz=-0.3, bak=(-0.6, -0.1 if t > 1.1 else 0.4), gulum=0.8,
                    kas=0.4 * zarf(t, 1.1, 99, 0.2, 0.1),
                    sag_hedef=(lerp(150, 60, ic), lerp(-300, -470, ic)))

    def on(ctx, t, el):
        masa(ctx, MASA_X, MASA_Y, 560)
        x, y = el['dede']['sag']
        cay_bardagi(ctx, x, y + 25, 1.1)
        boya(ctx, lambda cc: elips(cc, x, y + 4, 26, 24), '#6A4A3A', boyut=70)
    c.oyuncular = [Oyuncu('dede', DEDE_X, 1010, 0.9, poz=poz)]
    c.on = on
    return c


def c24():
    """Pofi başı önde gelir: "Bir şey yapmaya çalıştım Dede…" """
    c = Cekim('c24', 7.2, bahce_m('ogle'), sabit(960, 560, 1.0), ust=ust_isik('ogle'))
    c.replik('pofi', 'c24_pofi.mp3', 1.2)
    px = lambda t: ak(t, [(0, 250), (1.6, 700)])
    tx = lambda t: ak(t, [(0, -50), (1.8, 420)])

    def ppoz(t):
        y = 1.0 if t < 1.6 else 0.0
        return dict(yuru=0.5 * y, adim=t * 4.5, kulak=0.6, kas=-0.9, gulum=-0.5,
                    bak=(0.6, 0.6 - 0.8 * (t > 2.5)), yuz=0.3, bas_egim_ek=0.1,
                    yas=0.4)

    def tpoz(t):
        y = 1.0 if t < 1.8 else 0.0
        return dict(yuru=0.45 * y, adim=t * 3.8, kas=-0.5, gulum=0.2, yuz=0.4,
                    bak=(0.8, 0.0))

    def dpoz(t):
        return dict(yuz=-0.4, bak=(-0.8, 0.2), kas=0.4, gulum=0.5)
    c.oyuncular = [Oyuncu('dede', DEDE_X, 1010, 0.9, poz=dpoz),
                   Oyuncu('tosbi', tx, ZEMIN, 0.92, poz=tpoz, katman=1),
                   Oyuncu('pofi', px, ZEMIN, 0.92, poz=ppoz, katman=2)]
    c.arka = golgeler(px, tx)
    c.on = masa_on()
    return c


def c25():
    """Dede domatesleri gösterir: dün yeşil, bugün azıcık kızardı, yarın kıpkırmızı."""
    c = Cekim('c25', 12.9, bahce_m('ogle'), sabit(1150, 560, 1.12), ust=ust_isik('ogle'))
    db = 0.4
    s = c.replik('dede', 'c25_dede.mp3', db)
    pb = s + 0.2
    c.replik('pofi', 'c25_pofi.mp3', pb)
    dun = db + kara('c25_dede', 'Dün')
    bugun = db + kara('c25_dede', 'bugün')
    yarin = db + kara('c25_dede', 'Yarın')
    soru = db + kara('c25_dede', 'onlara')
    DOM_X = 1760
    domlar = [(dun, 0.0, 120), (bugun, 0.45, -20), (yarin, 1.0, -160)]

    def dpoz(t):
        gos = zarf(t, dun - 0.4, soru, 0.4, 0.4)
        return dict(yuz=0.2 if gos > 0.5 else -0.4,
                    bak=(0.8, 0.0) if gos > 0.5 else (-0.8, 0.1),
                    gulum=0.85, kas=0.3 + 0.4 * zarf(t, soru, s + db, 0.3, 0.3),
                    sag_hedef=(380, -420) if gos > 0.5 else None)

    def ppoz(t):
        bak = zarf(t, dun - 0.3, soru, 0.3, 0.3)
        kik = zarf(t, pb - 0.1, 99, 0.1, 0.1)
        return dict(yuz=0.4, bak=(0.9, -0.2 if bak else -0.1), kulak=0.4 * (1 - kik),
                    kas=lerp(-0.4, 0.5, max(bak, kik)), gulum=lerp(0.1, 0.95, max(bak * 0.6, kik)),
                    mutlu=1.0 if kik > 0.5 and t < pb + 0.9 else 0.0,
                    bob_ek=-10 * kik * abs(math.sin(t * 12)))

    def on(ctx, t, el):
        masa(ctx, MASA_X - 120, MASA_Y, 420)
        cay_bardagi(ctx, MASA_X + 10, MASA_Y - 6, 1.1)
        cizgi(ctx, [(DOM_X, ZEMIN), (DOM_X, 560)], kalin=8, renk='#6B8E3A')
        for i, (an, k, dy) in enumerate(domlar):
            parla = zarf(t, an, an + 1.3, 0.1, 0.5)
            x = DOM_X + (-1) ** i * 55
            y = 760 + dy - 25 * parla
            r = 44 * (1 + 0.2 * parla)
            if parla > 0:
                dolgu(ctx, lambda cc, x=x, y=y, r=r: elips(cc, x, y, r * 1.6, r * 1.6),
                      '#FFF3A0', 0.5 * parla)
            renk = tuple(lerp(a, b, k) for a, b in zip(hex2rgb('#7DBA45'), hex2rgb('#E2402F')))
            boya(ctx, lambda cc, x=x, y=y, r=r: elips(cc, x, y, r, r * 0.9), renk,
                 boyut=r * 2, kalin=4.5)
            dolgu(ctx, lambda cc, x=x, y=y, r=r: elips(cc, x, y - r * 0.8, r * 0.4, r * 0.18),
                  '#3E7A2A')
    c.oyuncular = [Oyuncu('dede', DEDE_X - 60, 1010, 0.9,
                          poz=lambda t: {k: v for k, v in dpoz(t).items() if v is not None}),
                   Oyuncu('tosbi', 470, ZEMIN, 0.92, poz=lambda t: dict(yuz=0.4, bak=(0.8, -0.1), gulum=0.5)),
                   Oyuncu('pofi', 820, ZEMIN, 0.92, poz=ppoz, katman=1)]
    c.arka = golgeler(470, 820)
    c.on = on
    return c


def c26():
    """Dede yakın plan: "Güzel şeyler zaman ister…" """
    c = Cekim('c26', 10.8, bahce_m('ogle'),
              kaydir(0, 10.8, (DEDE_X - 60, 585, 1.75), (DEDE_X - 60, 585, 1.95)),
              ust=ust_isik('ogle'))
    b = 0.4
    c.replik('dede', 'c26_dede.mp3', b)
    sir = b + kara('c26_dede', 'sır')

    def poz(t):
        anlat = zarf(t, sir - 0.4, 99, 0.4, 0.1)
        return dict(yuz=-0.3, bak=(-0.7, 0.1), gulum=0.9, kas=0.3 + 0.3 * anlat,
                    sag_hedef=(150, -500 + 10 * math.sin(t * 3)) if anlat > 0.5 else None,
                    bas_egim_ek=0.05 * anlat)
    c.oyuncular = [Oyuncu('dede', DEDE_X - 60, 1010, 0.9,
                          poz=lambda t: {k: v for k, v in poz(t).items() if v is not None})]
    c.on = lambda ctx, t, el: masa(ctx, MASA_X - 120, MASA_Y, 420)
    return c


def c27():
    """Tosbi fısıldar: "Bir daha deneyelim mi?" Pofi zıplar: "Hadi deneyelim!" """
    c = Cekim('c27', 4.6, bahce_m('ogle'), sabit(780, 560, 1.25), ust=ust_isik('ogle'),
              solma=(0, 0.45))
    c.replik('tosbi', 'c27_tosbi.mp3', 0.3)
    pb = 2.6
    c.replik('pofi', 'c27_pofi.mp3', pb)
    c.efekt('zipla', pb - 0.05, 0.6)

    def tpoz(t):
        fis = zarf(t, 0.1, 2.4, 0.3, 0.3)
        return dict(yuz=0.35, bak=(0.8, 0.0), gulum=0.8, kas=0.4, egim=0.08 * fis,
                    sag_hedef=(90, -395) if fis > 0.4 else None,
                    el_gozluk=zarf(t, 2.5, 3.4, 0.2, 0.2))

    def ppoz(t):
        par = zarf(t, 1.0, 99, 0.3, 0.1)
        zip_ = zarf(t, pb - 0.1, pb + 0.9, 0.1, 0.3)
        return dict(yuz=-0.35, bak=(-0.8, -0.2), kulak=0.5 * (1 - par),
                    kas=lerp(-0.5, 0.9, par), gulum=lerp(-0.2, 0.95, par),
                    bob_ek=-90 * zip_, kol_sol=(lerp(0.25, 2.3, zip_), 0.3),
                    kol_sag=(lerp(0.25, 2.3, zip_), 0.3))

    def on(ctx, t, el):
        if t > 1.0:
            yildizlar(ctx, 1000, 330, t, 210, 6, s=1.1)
    c.oyuncular = [Oyuncu('tosbi', 560, ZEMIN, 0.95,
                          poz=lambda t: {k: v for k, v in tpoz(t).items() if v is not None}),
                   Oyuncu('pofi', 1000, ZEMIN, 0.95, poz=ppoz)]
    c.arka = golgeler(560, 1000)
    c.on = on
    return c


# ------------------------------------------------------------------ SAHNE 7

KASE_X, KUM_X = 870, 1050


def kum_seviyesi(t0, t1, k0, k1):
    return lambda t: ak(t, [(t0, k0), (t1, k1)])


def c28():
    """Tosbi kum saatini tezgaha koyar: "Kum bitene kadar bekleyeceğiz!" """
    c = Cekim('c28', 4.8, firin_m(), sabit(900, 580, 1.15), solma=(0.4, 0))
    c.efekt('kum_ters', 0.9, 0.8)
    c.replik('tosbi', 'c28_tosbi.mp3', 1.3)

    def tpoz(t):
        koy = zarf(t, 0.2, 1.2, 0.3, 0.3)
        return dict(TOSBI_BAK, gulum=0.9, kas=0.5,
                    sol_hedef=(-200, -330) if koy > 0.3 else None)

    def on(ctx, t, el):
        tezgah(ctx, 180, 1560, TEZ_Y)
        kase(ctx, KASE_X, TEZ_Y + 6, 105, hamur=0.4, ortu=True)
        aci = ak(t, [(0.5, math.pi), (1.0, 0.0)])
        kum = 1.0 if t < 1.0 else ak(t, [(1.0, 1.0), (4.8, 0.95)])
        kum_saati(ctx, KUM_X, TEZ_Y - 72, 0.55, kum=kum if t >= 1.0 else 0.0,
                  aci=aci)
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82, poz=lambda t: dict(POFI_BAK, kas=0.6, gulum=0.9)),
                   Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82,
                          poz=lambda t: {k: v for k, v in tpoz(t).items() if v is not None})]
    c.on = on
    return c


def c29():
    """Birlikte sayarlar: 1'den 10'a; ekranda sayılar. "Şimdi şarkı söyleyelim!" """
    c = Cekim('c29', 9.8, firin_m(), sabit(900, 560, 1.12))
    b = 0.3
    c.replik(('pofi', 'tosbi'), 'c29_ikisi.mp3', b)
    pb = b + KELIME['c29_ikisi'][-1][2] + 0.35
    c.replik('pofi', 'c29_pofi.mp3', pb)
    sayilar = [b + w[1] for w in KELIME['c29_ikisi']]
    for an in sayilar:
        c.efekt('pop', an, 0.35)

    def say(t):
        n = sum(1 for an in sayilar if t >= an)
        return n

    def p(ad):
        def f(t):
            n = say(t)
            k = zarf(t, sayilar[max(0, n - 1)], sayilar[max(0, n - 1)] + 0.4, 0.05, 0.3) if n else 0
            kol = (lerp(0.4, 1.6, min(1, n / 10)), 0.4 + 0.3 * k)
            d = dict(gulum=0.95, kas=0.5, bas_egim_ek=0.06 * k * (1 if n % 2 else -1))
            if ad == 'pofi':
                d.update(POFI_BAK, kol_sag=kol)
            else:
                d.update(TOSBI_BAK, kol_sol=kol)
            if t > pb - 0.1:
                d['kol_sol'] = d['kol_sag'] = (2.2, 0.3)
            return d
        return f

    def on(ctx, t, el):
        tezgah(ctx, 180, 1560, TEZ_Y)
        kase(ctx, KASE_X, TEZ_Y + 6, 105, hamur=0.45, ortu=True)
        kum_saati(ctx, KUM_X, TEZ_Y - 72, 0.55, kum=ak(t, [(0, 0.95), (9.8, 0.8)]))

    def ust(ctx, t):
        n = say(t)
        if 0 < n <= 10 and t < pb:
            an = sayilar[n - 1]
            f = min(1, (t - an) / 0.18)
            s = 1 + 0.35 * math.sin(f * math.pi) if f < 1 else 1.0
            renkler = ['#FF6B6B', '#FFD93B', '#6BCBFF', '#9BE36B', '#C77DFF']
            yazi(ctx, str(n), 960, 200, 190, renk=renkler[n % 5], olcek=s * f)
            # alt şerit: o ana kadar sayılanlar
            for i in range(1, n + 1):
                yazi(ctx, str(i), 960 + (i - 5.5) * 110, 1010, 58,
                     renk=renkler[i % 5], kontur='#3B2314')
    c.oyuncular = [Oyuncu('pofi', PX4, TEZ_AYAK, 0.82, poz=p('pofi')),
                   Oyuncu('tosbi', TX4, TEZ_AYAK, 0.82, poz=p('tosbi'))]
    c.on = on
    c.ust = ust
    return c


SARKI_SURE = 30.0


def c30():
    """Şarkı: "Kabar kabar hamurcuk" — tezgahın etrafında dans."""
    c = Cekim('c30', SARKI_SURE, firin_m(), sabit(900, 540, 1.0))
    vurus = 60 / 110

    def p(ad, x0, faz):
        def f(t):
            b = t / vurus
            zip_ = abs(math.sin(b * math.pi))
            el = 1.9 + 0.5 * math.sin(b * math.pi + faz)
            d = dict(gulum=0.95, kas=0.6, mutlu=1.0 if (int(b) % 8) in (6, 7) else 0.0,
                     bob_ek=-28 * zip_, egim=0.12 * math.sin(b * math.pi / 2 + faz),
                     kol_sol=(el, 0.4), kol_sag=(3.7 - el, 0.4),
                     bas_egim_ek=0.1 * math.sin(b * math.pi / 2 + faz))
            d['yuz'] = 0.3 * math.sin(b * math.pi / 4 + faz)
            d['bak'] = (d['yuz'] * 2, -0.2)
            # şarkı söylerken ağız: vokal varken vuruşla açılıp kapanır
            vokal = (4.5 < t < 13.2) or (17.6 < t < 26.8)
            d['agiz'] = (0.35 + 0.5 * abs(math.sin(t * 7.3 + faz))) if vokal else 0.0
            d['agiz_gen'] = 0.5 + 0.4 * math.sin(t * 3.1)
            return d
        return f

    def x(x0, faz):
        return lambda t: x0 + 130 * math.sin(t * 2 * math.pi / (vurus * 8) + faz)

    def on(ctx, t, el):
        tezgah(ctx, 180, 1560, TEZ_Y)
        kase(ctx, KASE_X, TEZ_Y + 6, 105, hamur=lerp(0.45, 0.8, t / SARKI_SURE), ortu=True)
        kum_saati(ctx, KUM_X + 150, TEZ_Y - 72, 0.55, kum=ak(t, [(0, 0.8), (SARKI_SURE, 0.15)]))
        rnd = random.Random(int(t * 3))
        for i in range(10):
            fx = (i * 197 + t * 40) % 1920
            fy = 150 + (i * 83 + math.sin(t + i) * 40) % 500
            k = 0.5 + 0.5 * math.sin(t * 6 + i)
            elips(ctx, fx, fy, 5 * k + 2, 5 * k + 2)
            ctx.set_source_rgba(1, 1, 0.85, 0.85 * k)
            ctx.fill()
        for i, (nx, ny) in enumerate(((300, 250), (1500, 200), (1650, 420))):
            yy = ny + 20 * math.sin(t * 3 + i)
            yazi(ctx, '♪' if i % 2 else '♫', nx + 15 * math.sin(t * 2 + i), yy, 90,
                 renk=['#FF6B6B', '#6BCBFF', '#C77DFF'][i], agirlik='DejaVu Sans')
    c.oyuncular = [Oyuncu('pofi', x(PX4 + 20, 0), TEZ_AYAK, 0.82, poz=p('pofi', PX4, 0)),
                   Oyuncu('tosbi', x(TX4 - 20, math.pi), TEZ_AYAK, 0.82, poz=p('tosbi', TX4, math.pi))]
    c.on = on
    c.replik(('sarki',), os.path.join(BOLUM, 'muzik', 'sarki.mp3'), 0.0, ses=1.0)
    return c


def e06():
    """Kum saatinin yakın planı; son taneler düşer."""
    c = Cekim('e06', 4.2, firin_m(), sabit(KUM_X + 40, 700, 2.2))
    c.efekt('tik_tak', 0.0, 0.5)
    c.efekt('fikir', 3.0, 0.7)

    def on(ctx, t, el):
        tezgah(ctx, 180, 1560, TEZ_Y)
        kum_saati(ctx, KUM_X + 40, TEZ_Y - 72, 0.55, kum=ak(t, [(0, 0.12), (3.0, 0.0)]))
        if t > 3.0:
            yildizlar(ctx, KUM_X + 40, TEZ_Y - 72, t, 100, 5, s=0.7)

    def p(ad):
        def f(t):
            bit = zarf(t, 3.0, 99, 0.1, 0.1)
            d = dict(gulum=lerp(0.6, 0.95, bit), kas=lerp(0.3, 1.0, bit))
            d['yuz'] = 0.6 if ad == 'pofi' else -0.6
            d['bak'] = (0.9 if ad == 'pofi' else -0.9, 0.5 - 0.5 * bit)
            d['bob_ek'] = 40 - 30 * bit
            return d
        return f
    c.oyuncular = [Oyuncu('pofi', KUM_X - 230, TEZ_AYAK + 40, 0.85, poz=p('pofi')),
                   Oyuncu('tosbi', KUM_X + 310, TEZ_AYAK + 40, 0.85, poz=p('tosbi'))]
    c.on = on
    return c


def c31():
    """Pofi bezi kaldırır: hamur kocaman! Baba gelir: "İşte bu!…" """
    c = Cekim('c31', 8.4, firin_m(), sabit(860, 560, 1.05))
    c.efekt('vay', 0.8, 0.7)
    c.replik('pofi', 'c31_pofi.mp3', 1.0)
    bg = 3.2
    bb = 4.5
    c.replik('baba', 'c31_baba.mp3', bb)
    bx = lambda t: ak(t, [(bg, -300), (bb, 260)])

    def ppoz(t):
        kaldir = zarf(t, 0.3, 99, 0.4, 0.1)
        vay = zarf(t, 0.8, 99, 0.2, 0.1)
        return dict(POFI_BAK, kas=1.0 * vay, gulum=0.95,
                    sag_hedef=(lerp(300, 330, kaldir), lerp(-250, -470, kaldir)) if t < 2.6 else None,
                    kol_sol=(lerp(0.25, 1.9, vay * (t > 2.6)), 0.3),
                    bob_ek=-15 * vay * abs(math.sin(t * 8)) * (t < 3.0))

    def bpoz(t):
        yuru = 1.0 if t < bb else 0.0
        return dict(yuru=yuru, adim=t * 9, yuz=0.4, bak=(0.8, 0.3), gulum=0.95,
                    kas=0.6, kol_sag=(1.9, 1.8) if t > bb + 1.0 else (0.3, 0.3))

    def on(ctx, t, el):
        tezgah(ctx, 180, 1560, TEZ_Y)
        kase(ctx, KASE_X, TEZ_Y + 6, 105, hamur=1.0, ortu=t < 0.6)
        if 0.6 <= t < 2.6:
            x, y = el['pofi']['sag']
            boya(ctx, lambda cc: yol_bez(cc, x, y), '#F2F2F2', boyut=120)
        if t > 0.8:
            yildizlar(ctx, KASE_X, TEZ_Y - 150, t, 170, 6, s=1.0)
        kum_saati(ctx, KUM_X + 150, TEZ_Y - 72, 0.55, kum=0.0)
    c.oyuncular = [Oyuncu('baba', bx, TEZ_AYAK, 0.85, poz=bpoz),
                   Oyuncu('pofi', PX4 + 40, TEZ_AYAK, 0.82, poz=lambda t: {k: v for k, v in ppoz(t).items() if v is not None}),
                   Oyuncu('tosbi', TX4 + 60, TEZ_AYAK, 0.82,
                          poz=lambda t: dict(TOSBI_BAK, kas=0.9 * zarf(t, 0.8, 99, 0.2, 0.1),
                                             gulum=0.95, agiz=0.6 * zarf(t, 0.8, 2.0, 0.1, 0.4)))]
    c.on = on
    return c


def yol_bez(c, x, y):
    from cizim import yol as _yol
    _yol(c, [(x - 70, y), (x + 70, y), (x + 60, y + 120), (x + 10, y + 140),
             (x - 50, y + 110)])


def e07():
    """Baba fırından altın simitleri çıkarır; çocuklar sevinir."""
    c = Cekim('e07', 5.4, firin_m(kapak=1.0), sabit(1100, 560, 1.05), solma=(0, 0.5))
    c.efekt('firin_kapak', 0.1, 0.6)
    c.efekt('alkis', 1.8, 0.6)
    tepsi_x = lambda t: ak(t, [(0.4, 1400), (1.6, 1120)])

    def bpoz(t):
        return dict(yuz=0.4, bak=(0.8, 0.4), gulum=0.95, kas=0.4,
                    sol_hedef=((tepsi_x(t) - 140 - 1020) / 0.85, (690 - TEZ_AYAK) / 0.85),
                    sag_hedef=((tepsi_x(t) + 140 - 1020) / 0.85, (690 - TEZ_AYAK) / 0.85))

    def cpoz(ad):
        def f(t):
            sev = zarf(t, 1.6, 99, 0.2, 0.1)
            d = dict(gulum=0.95, kas=0.4 + 0.6 * sev, mutlu=1.0 if sev > 0.5 and (t % 1.2) < 0.6 else 0.0,
                     kol_sol=(lerp(0.25, 2.2, sev), 0.3), kol_sag=(lerp(0.25, 2.2, sev), 0.3),
                     bob_ek=-35 * sev * abs(math.sin(t * 7 + (ad == 'tosbi'))),
                     agiz=0.6 * sev * abs(math.sin(t * 5)))
            d['yuz'] = 0.5
            d['bak'] = (0.8, 0.3)
            return d
        return f

    def on(ctx, t, el):
        tx = tepsi_x(t)
        tepsi(ctx, tx, 690, 280, 'altin', 3, 44)
        buhar(ctx, tx, 620, t, 4, 1.0, 0.7)
        for k in ('sol', 'sag'):
            x, y = el['baba'][k]
            boya(ctx, lambda cc, x=x, y=y: elips(cc, x, y + 4, 28, 26), '#6E2C14', boyut=70)
    c.oyuncular = [Oyuncu('baba', 1020, TEZ_AYAK, 0.85, poz=bpoz),
                   Oyuncu('pofi', 420, ZEMIN + 60, 0.88, poz=cpoz('pofi')),
                   Oyuncu('tosbi', 700, ZEMIN + 60, 0.88, poz=cpoz('tosbi'))]
    c.on = on
    return c


# ------------------------------------------------------------------ SAHNE 8

def e08():
    """Akşamüstü süslü bahçe; masa hazır."""
    def on(ctx, t, el):
        masa(ctx, 1000, 860, 600)
        for i in range(5):
            cay_bardagi(ctx, 790 + i * 60, 852, 1.0)
        tepsi(ctx, 1180, 852, 220, 'altin', 3, 34)
    c = Cekim('e08', 5.0, bahce_m('aksam', sus=True),
              kaydir(0, 5, (760, 480, 1.25), (1120, 520, 1.15)), on=on,
              ust=ust_isik('aksam'), solma=(0.6, 0))
    c.efekt('aksam_ortam', 0.0, 0.5)
    return c


def c32():
    """"Sürpriz! İyi ki doğdun Dede!" — konfeti."""
    c = Cekim('c32', 5.4, bahce_m('aksam', sus=True), sabit(960, 540, 1.0),
              ust=birlestir(ust_isik('aksam'), lambda ctx, t: konfeti(ctx, t, 0.4)))
    c.efekt('surpriz', 0.3, 0.8)
    c.efekt('alkis', 3.8, 0.6)
    c.replik(('anne', 'baba', 'pofi', 'tosbi'), 'c32_hepsi.mp3', 0.5)

    def kutla(t, faz=0.0):
        k = zarf(t, 0.3, 99, 0.2, 0.1)
        return dict(gulum=0.95, kas=0.7 * k, kol_sol=(lerp(0.25, 2.3, k), 0.3),
                    kol_sag=(lerp(0.25, 2.3, k), 0.3),
                    bob_ek=-18 * k * abs(math.sin(t * 6 + faz)), yuz=-0.4, bak=(-0.8, -0.1))

    def dpoz(t):
        sas = zarf(t, 0.3, 1.8, 0.1, 0.5)
        mut = zarf(t, 1.6, 99, 0.4, 0.1)
        return dict(yuz=0.4, bak=(0.8, -0.1), kas=1.0 * sas + 0.5 * mut,
                    agiz=0.7 * sas, gulum=lerp(0.3, 0.95, mut),
                    mutlu=1.0 if mut > 0.5 and t > 3.5 else 0.0, bob_ek=8 * sas)

    def on(ctx, t, el):
        masa(ctx, 1080, 880, 640)
        for i in range(5):
            cay_bardagi(ctx, 860 + i * 60, 872, 1.0)
        tepsi(ctx, 1260, 872, 220, 'altin', 3, 34)
    c.oyuncular = [Oyuncu('dede', 330, ZEMIN, 0.88, poz=dpoz),
                   Oyuncu('anne', 820, 1040, 0.86, poz=lambda t: kutla(t, 0.5)),
                   Oyuncu('baba', 1120, 1040, 0.86, poz=lambda t: kutla(t, 1.0)),
                   Oyuncu('pofi', 1430, 1040, 0.9, poz=lambda t: kutla(t, 1.7)),
                   Oyuncu('tosbi', 1700, ZEMIN, 0.9, poz=lambda t: kutla(t, 2.2), katman=1)]
    c.arka = golgeler(330, 1700)
    c.on = on
    return c


def c33():
    """Dede simidi ısırır: "Hımm!…" Pofi: "Çünkü bu sefer bekledik!" Tosbi: "Ve beklerken çok eğlendik." """
    c = Cekim('c33', 9.8, bahce_m('aksam', sus=True), sabit(1000, 540, 1.08),
              ust=ust_isik('aksam'))
    db = 0.9
    s = c.replik('dede', 'c33_dede.mp3', db)
    pb = s + 0.25
    s2 = c.replik('pofi', 'c33_pofi.mp3', pb)
    tb = s2 + 0.2
    c.replik('tosbi', 'c33_tosbi.mp3', tb)

    def dpoz(t):
        isir = zarf(t, 0.2, 1.1, 0.3, 0.3)
        tad = zarf(t, 0.9, s + 0.5, 0.2, 0.4)
        return dict(yuz=0.0, mutlu=1.0 if tad > 0.5 else 0.0, gulum=0.95,
                    sag_hedef=(lerp(170, 50, isir), lerp(-330, -470, isir)),
                    bas_egim_ek=0.06 * tad * math.sin(t * 3),
                    bak=(-0.6, 0) if t > s + 0.5 and t < tb else (0.6, 0) if t >= tb else (0, 0))

    def on(ctx, t, el):
        masa(ctx, 1000, 880, 560)
        for i in range(4):
            cay_bardagi(ctx, 800 + i * 60, 872, 1.0)
        tepsi(ctx, 1150, 872, 200, 'altin', 2, 36)
        x, y = el['dede']['sag']
        simit(ctx, x - 10, y - 8, 46, 'altin', aci=-0.3)
        boya(ctx, lambda cc: elips(cc, x, y + 4, 26, 24), '#6A4A3A', boyut=70)
        if t > 1.0 and t < s + 0.6:
            for i in range(3):
                kx = 1000 + 150 + i * 40
                ky = 300 - ((t * 60 + i * 30) % 120)
                yazi(ctx, '♥', kx, ky, 46, renk='#FF6B6B', agirlik='DejaVu Sans')
    c.oyuncular = [Oyuncu('dede', 1000, 1050, 0.9, poz=dpoz),
                   Oyuncu('pofi', 520, ZEMIN, 0.95,
                          poz=lambda t: dict(POFI_BAK, gulum=0.95, kas=0.6,
                                             bob_ek=-10 * zarf(t, pb, pb + 2.2, 0.1, 0.2) * abs(math.sin(t * 8)))),
                   Oyuncu('tosbi', 1480, ZEMIN, 0.95,
                          poz=lambda t: dict(TOSBI_BAK, gulum=0.95, kas=0.4,
                                             el_gozluk=zarf(t, tb - 0.9, tb, 0.2, 0.2)))]
    c.arka = golgeler(520, 1480)
    c.on = on
    return c


def c34():
    """Pofi kameraya döner, el sallar: "Bir sonraki maceramızda görüşmek üzere. Hoşça kal!" """
    c = Cekim('c34', 5.6, bahce_m('aksam', sus=True), sabit(960, 500, 1.0),
              ust=ust_isik('aksam'), solma=(0, 0.6))
    c.replik('pofi', 'c34_pofi.mp3', 0.6)

    def arka(ctx, t):
        masa(ctx, 960, 760, 520)
        tepsi(ctx, 1060, 752, 180, 'altin', 2, 30)

    def gul(faz):
        return lambda t: dict(gulum=0.95, mutlu=1.0 if math.sin(t * 2 + faz) > 0.4 else 0.0,
                              bob_ek=-6 * abs(math.sin(t * 5 + faz)), yuz=0.2 * math.sin(faz),
                              agiz=0.4 * max(0, math.sin(t * 7 + faz)))

    def ppoz(t):
        return dict(yuz=0.0, bak=(0.0, 0.0), gulum=0.95, kas=0.5,
                    kol_sag=(2.4 + 0.35 * math.sin(t * 10), 0.4) if t > 0.4 else (0.3, 0.3),
                    bas_egim_ek=0.05 * math.sin(t * 3))
    c.oyuncular = [Oyuncu('dede', 520, 900, 0.62, poz=gul(0.0)),
                   Oyuncu('anne', 760, 900, 0.62, poz=gul(1.0)),
                   Oyuncu('baba', 1180, 900, 0.62, poz=gul(2.0)),
                   Oyuncu('tosbi', 1420, 900, 0.62, poz=gul(3.0)),
                   Oyuncu('pofi', 960, 1240, 1.15, poz=ppoz, katman=2)]
    c.arka = arka
    return c


def abone_butonu(ctx, x, y, s, abone, t):
    """Abone ol butonu (kanal logosu tarzında oynat simgesi) ve zil."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    w, h, r = 600, 140, 40
    renk = '#9AA0A6' if abone else '#FF1E1E'

    def kutu(c):
        c.new_sub_path()
        c.arc(-w / 2 + r, -h / 2 + r, r, math.pi, 1.5 * math.pi)
        c.arc(w / 2 - r, -h / 2 + r, r, 1.5 * math.pi, 2 * math.pi)
        c.arc(w / 2 - r, h / 2 - r, r, 0, 0.5 * math.pi)
        c.arc(-w / 2 + r, h / 2 - r, r, 0.5 * math.pi, math.pi)
        c.close_path()
    boya(ctx, kutu, renk, boyut=w, kalin=9)
    # oynat simgesi
    def simge(c):
        c.new_sub_path()
        c.arc(-190, 0, 46, 0, 2 * math.pi)
    def beyaz_kutu(c):
        c.new_sub_path()
        c.arc(-218, -26, 14, math.pi, 1.5 * math.pi)
        c.arc(-162, -26, 14, 1.5 * math.pi, 2 * math.pi)
        c.arc(-162, 26, 14, 0, 0.5 * math.pi)
        c.arc(-218, 26, 14, 0.5 * math.pi, math.pi)
        c.close_path()
    boya(ctx, beyaz_kutu, '#FFFFFF', golge=False, kalin=5)
    ctx.move_to(-202, -22)
    ctx.line_to(-170, 0)
    ctx.line_to(-202, 22)
    ctx.close_path()
    ctx.set_source_rgb(*hex2rgb(renk))
    ctx.fill()
    yazi(ctx, 'Abone oldun!' if abone else 'Abone ol', 60, 4, 60 if abone else 76,
         renk='#FFFFFF', beyaz=False, kalin=10)
    ctx.restore()


def zil(ctx, x, y, s, salla):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.35 * math.sin(salla * 30) * max(0, 1 - salla))
    ctx.scale(s, s)

    def govde(c):
        c.move_to(-60, 40)
        c.curve_to(-50, 20, -55, -60, 0, -65)
        c.curve_to(55, -60, 50, 20, 60, 40)
        c.close_path()
    boya(ctx, govde, '#FFC928', boyut=140)
    boya(ctx, lambda c: elips(c, 0, 52, 16, 14), '#FFC928', boyut=40)
    boya(ctx, lambda c: elips(c, 0, -70, 10, 10), '#FFC928', boyut=30)
    ctx.restore()
    if 0 < salla < 1:
        for k in (-1, 1):
            for j in range(2):
                rr = 95 + j * 30
                ctx.new_path()
                ctx.arc(x, y, rr * s, (-0.3 if k > 0 else math.pi - 0.3),
                        (0.3 if k > 0 else math.pi + 0.3))
                ctx.set_source_rgba(*KONTUR, 1 - salla)
                ctx.set_line_width(8)
                ctx.stroke()


def imlec(ctx, x, y, bas):
    """Basan el imleci."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1 - 0.15 * bas, 1 - 0.15 * bas)
    def el(c):
        c.move_to(0, 0)
        c.curve_to(-4, -20, -4, -60, 12, -62)
        c.curve_to(28, -62, 26, -30, 26, -10)
        c.line_to(70, -2)
        c.curve_to(95, 4, 92, 40, 80, 70)
        c.line_to(20, 75)
        c.curve_to(0, 60, -30, 30, -32, 12)
        c.curve_to(-30, 0, -14, -2, 0, 14)
        c.close_path()
    boya(ctx, el, '#FFFFFF', boyut=120, kalin=7)
    ctx.restore()


def son():
    """Bitiş kartı: abone ol butonu ve zil."""
    SURE = 8.0
    TIK = 3.4

    def mekan(ctx, t):
        ctx.set_source_rgb(*hex2rgb('#FFD45C'))
        ctx.paint()
        for i in range(14):
            a = i * 2 * math.pi / 14 + t * 0.2
            ctx.move_to(960, 560)
            ctx.arc(960, 560, 1600, a, a + math.pi / 14)
            ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.3)
            ctx.fill()

    def ust(ctx, t):
        yazi(ctx, 'Pofi ve Tosbi', 960, 150, 160, aci=-0.03,
             olcek=1 + 0.03 * math.sin(t * 3), renkli=True, t=t)
        yazi(ctx, 'Bir sonraki bölümde görüşmek üzere!', 960, 285, 62,
             renk='#FFFFFF', kontur='#E8432E', kalin=13)
        if t > 0.8:
            f = min(1, (t - 0.8) / 0.35)
            pop = 1 + 0.3 * math.sin(f * math.pi) if f < 1 else 1 + 0.04 * math.sin(t * 5)
            tik = zarf(t, TIK - 0.05, TIK + 0.2, 0.05, 0.1)
            abone_butonu(ctx, 940, 450, f * pop * (1 - 0.1 * tik), t > TIK, t)
            zil(ctx, 1330, 445, f * 0.8, (t - TIK - 0.6) / 1.2 if t > TIK + 0.6 else -1)
        if 2.2 < t < TIK + 1.2:
            hx, hy = ak(t, [(2.2, (1500, 1000)), (TIK - 0.1, (990, 470))])
            imlec(ctx, hx, hy, zarf(t, TIK - 0.1, TIK + 0.15, 0.05, 0.1))

    def p(ad):
        def f(t):
            d = dict(gulum=0.95, kas=0.5, bob_ek=-12 * abs(math.sin(t * 4 + (ad == 'tosbi'))))
            if ad == 'pofi' and 1.2 < t < TIK:
                d['sag_hedef'] = (330, -470)      # butonu gösterir
            else:
                d['kol_sag'] = (2.4 + 0.35 * math.sin(t * 9 + (ad == 'tosbi')), 0.4)
            return d
        return f
    c = Cekim('son', SURE, mekan, sabit(), ust=ust, solma=(0.3, 0.8))
    c.efekt('pop', 0.8, 0.7)
    c.efekt('pop', TIK, 0.9)
    c.efekt('fikir', TIK + 0.6, 0.8)
    c.oyuncular = [Oyuncu('pofi', 470, 1130, 0.8, poz=p('pofi')),
                   Oyuncu('tosbi', 1500, 1130, 0.8, poz=p('tosbi'))]
    return c


SIRA = [e01, c01, c02, c03, c04, c05, c06, c07, e02,
        c08, c09, c10, c11, c12,
        c13, e03, c14, c15, c16, c17, c18, e04,
        c19, c20, c21, c22,
        e05, c23, c24, c25, c26, c27,
        c28, c29, c30, e06, c31, e07,
        e08, c32, c33, c34, son]

# Müzik yerleşimi: (çekim adı, müzik, ses düzeyi) — müzik o çekimden başlar,
# bir sonraki girişe kadar sürer (gerekirse döngü).
MUZIK = [('e01', 'jenerik', 0.55), ('c01', 'bahce', 0.22), ('c08', 'firin', 0.22),
         ('c18', 'acele', 0.32), ('c19', None, 0), ('c22', 'uzgun', 0.25),
         ('c23', 'dede', 0.2), ('c28', 'firin', 0.2), ('c30', None, 0),
         ('e06', 'firin', 0.18), ('e08', 'dogumgunu', 0.25), ('son', 'kapanis', 0.5)]


if __name__ == '__main__':
    ad = sys.argv[1]
    c = {f.__name__: f for f in SIRA}[ad]()
    if len(sys.argv) > 2:
        c.kare(float(sys.argv[2]), f'/tmp/claude-0/s/748871960340/scratchpad/{ad}.png')
    else:
        import tempfile
        d = '/tmp/claude-0/s/748871960340/scratchpad/onizleme'
        os.makedirs(d, exist_ok=True)
        c.video_cikti(f'{d}/{ad}_v.mp4')
        c.ses_cikti(f'{d}/{ad}.wav')
        os.system(f'ffmpeg -v error -y -i {d}/{ad}_v.mp4 -i {d}/{ad}.wav -c:v copy -c:a aac {d}/{ad}.mp4')
        print(f'{d}/{ad}.mp4')
