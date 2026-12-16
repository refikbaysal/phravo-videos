"""Bölüm 1 · c03: Pofi nefes nefese gelir, Tosbi merakla sorar.

Pofi:  "Tosbi! Tosbi! Büyük haber!"            (2,1 sn)
Tosbi: "Ne oldu Pofi? Yine mi bahçede kurbağa buldun?"  (2,9 sn)
"""
import math
import os
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)

import cairo
from cekim import Cekim, zarf, kirpma, W, H
from karakterler import pofi, tosbi
from mekanlar import bahce, golge, kelebek
from cizim import lerp

SES = os.path.join(KOK, '..', 'bolum01', 'ses')
CIKTI = os.path.join(KOK, '..', 'bolum01', 'video2b', 'c03.mp4')

c = Cekim('c03', 6.7)
P = c.replik('pofi', os.path.join(SES, 'c03_pofi.mp3'), 0.35)
T = c.replik('tosbi', os.path.join(SES, 'c03_tosbi.mp3'), 3.25)

# arka planı bir kez çiz (bulutlar dışında sabit); bulutlar çok yavaş kaydığı
# için her karede yeniden çizmek yerine 0,5 sn'de bir yenilenir
_arka = {}


def arka(t):
    k = round(t * 2) / 2
    if k not in _arka:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        bahce(cairo.Context(s), k)
        _arka.clear()
        _arka[k] = s
    return _arka[k]


def pofi_poz(t):
    a, g = c.agiz('pofi', t)
    konus = c.konusuyor('pofi', t)
    # nefes nefese: başta güçlü, giderek sakinleşir
    yorgun = max(0.0, 1 - t / 4.5)
    nefes_hiz = lerp(4.0, 1.6, 1 - yorgun)
    nefes = math.sin(t * nefes_hiz * 2 * math.pi) * lerp(0.4, 1.0, yorgun)
    bob = -abs(math.sin(t * nefes_hiz * math.pi)) * 10 * yorgun - a * 6
    # "Tosbi! Tosbi!": kollar sırayla sallanır; "Büyük haber!": iki kol havada
    salla = zarf(t, 0.3, 1.55, 0.12, 0.25)
    havada = zarf(t, 1.75, 2.85, 0.12, 0.35)
    s1 = 1.2 + 0.5 * math.sin(t * 13)
    s2 = 1.2 + 0.5 * math.sin(t * 13 + math.pi)
    h1 = 1.95 + 0.12 * math.sin(t * 16)
    h2 = 1.95 + 0.12 * math.sin(t * 16 + math.pi)
    sol = (lerp(lerp(0.25, s1, salla), h1, havada),
           lerp(lerp(0.3, 0.9, salla), 0.3, havada))
    sag = (lerp(lerp(0.25, s2, salla), h2, havada),
           lerp(lerp(0.3, 0.9, salla), 0.3, havada))
    # Tosbi konuşurken: "kurbağa" sorusunda şaşırıp göz kocaman
    sasir = zarf(t, 5.0, 6.7, 0.3, 0.01)
    return dict(
        bob=bob + (-12 * havada * abs(math.sin(t * 9))),
        nefes=nefes,
        egim=0.03 * math.sin(t * 1.3) + 0.04 * salla * math.sin(t * 6.5),
        bas_egim=(0.06 * math.sin(t * 7) * (1 if konus else 0)
                  - 0.05 * sasir + 0.03 * math.sin(t * 1.1)),
        yuz=0.35,
        bak=(0.75, -0.1 - 0.15 * sasir),
        kirp=kirpma(t, [1.62, 3.55, 4.9]),
        kas=0.6 * havada + 0.3 * salla + 0.5 * sasir,
        agiz=a, agiz_gen=g,
        gulum=lerp(0.7, 0.9, havada) if konus else lerp(0.75, 0.4, sasir),
        kol_sol=sol, kol_sag=sag,
    )


def tosbi_poz(t):
    a, g = c.agiz('tosbi', t)
    konus = c.konusuyor('tosbi', t)
    # Pofi bağırırken şaşkın; sonra gözlüğünü düzeltir; sonra merakla sorar
    sasir = zarf(t, 0.5, 2.9, 0.25, 0.4)
    gozluk = zarf(t, 2.55, 3.45, 0.25, 0.3)
    merak = zarf(t, 4.35, 6.7, 0.35, 0.01)
    return dict(
        bob=-1.5 * math.sin(t * 1.6 * 2 * math.pi) - a * 5,
        nefes=math.sin(t * 1.4 * 2 * math.pi) * 0.5,
        egim=-0.02 * math.sin(t * 1.2) - 0.03 * sasir,
        bas_egim=(-0.13 * merak + 0.05 * math.sin(t * 6) * (1 if konus else 0)
                  + 0.04 * sasir),
        yuz=-0.35,
        bak=(-0.75, 0.0),
        kirp=kirpma(t, [0.9, 2.3, 3.95, 6.2]),
        kas=0.7 * sasir + 0.6 * merak,
        agiz=a, agiz_gen=g,
        gulum=lerp(0.3, 0.9, merak) if not sasir > 0.5 else 0.1,
        el_gozluk=gozluk, t=t,
        kol_sol=(0.22 + 0.25 * merak, 0.3 + 0.9 * merak),
        kol_sag=(0.22, 0.3),
    )


def ciz(ctx, t):
    # hafif kamera yaklaşması
    z = lerp(1.0, 1.035, t / c.sure)
    ctx.save()
    ctx.translate(960, 620)
    ctx.scale(z, z)
    ctx.translate(-960, -620)
    ctx.set_source_surface(arka(t), 0, 0)
    ctx.paint()
    golge(ctx, 700, 975, 150)
    golge(ctx, 1230, 975, 150)
    pofi(ctx, 700, 975, 0.95, pofi_poz(t))
    tosbi(ctx, 1230, 975, 0.95, tosbi_poz(t))
    # kelebek sağdan sola süzülür
    kx = lerp(2050, -120, t / c.sure)
    ky = 300 + 60 * math.sin(t * 2.3)
    kelebek(ctx, kx, ky, t, 1.1)
    ctx.restore()


if __name__ == '__main__':
    print(c.isle(ciz, CIKTI))
