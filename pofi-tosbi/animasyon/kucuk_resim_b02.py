"""Bölüm 2 küçük resmi (YouTube thumbnail, 1280x720).

Köpük dağının tepesinden şaşkın Tosbi (kepinin üstünde bone, burnunda köpük),
köpüğün yanından Pofi'nin kulak uçları ve kuyruğu, düz turkuaz zemin.
    python3 kucuk_resim_b02.py  ->  bolum02/video2b/pofi_ve_tosbi_b02_kucuk.png
"""
import math
import os

import cairo

import kopuk
from cizim import hex2rgb
from esyalar import yazi, yildizlar
from karakterler import pofi, tosbi

W, H = 1280, 720
CIKTI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     'bolum02', 'video2b', 'pofi_ve_tosbi_b02_kucuk.png')


def ciz(cikti=CIKTI):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    ctx.scale(W / 1920, H / 1080)

    # düz turkuaz, ortada hafif aydınlık
    ctx.set_source_rgb(*hex2rgb('#22C3C9'))
    ctx.paint()
    g = cairo.RadialGradient(700, 600, 100, 700, 600, 1200)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.35)
    g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
    ctx.set_source(g)
    ctx.paint()
    for i in range(12):   # ışın
        a = i * 2 * math.pi / 12
        ctx.move_to(700, 620)
        ctx.arc(700, 620, 1800, a, a + math.pi / 12)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.10)
        ctx.fill()

    # Pofi köpüğün arkasında: yalnız kulak uçları ve kuyruğu
    pofi(ctx, 1250, 1600, 1.45, dict(yuz=-0.3, bak=(-0.8, -0.5), kas=0.8, gulum=0.9,
                                    kol_sol=(2.7, 0.3), kol_sag=(2.7, 0.3)))

    # Tosbi: köpük dağının tepesinden şaşkın bakıyor; yüzü karenin ~%40'ı
    el = tosbi(ctx, 690, 1240, 1.55, dict(bone=1.0, yuz=0.12, bak=(0.15, 0.0), kas=1.0,
                                          agiz=0.85, agiz_gen=0.35, gulum=0.2,
                                          sol_hedef=(-210, -330), sag_hedef=(230, -300)))
    bx, by = (v * 1920 / W for v in el['bas'])

    # köpük dağı (Tosbi'nin gövdesini yutar)
    kopuk.daireler(ctx, kopuk.tepe(760, 1220, 1900, 400, 0.0, tohum=3, r=85), kalin=9)
    kopuk.daireler(ctx, kopuk.serit(-100, 2020, 1200, 140, 0.0, tohum=4, r=80), kalin=9)
    # burnunda köpük
    kopuk.daireler(ctx, [(bx + 10, by + 95, 30), (bx + 40, by + 80, 24), (bx - 15, by + 82, 20)],
                   kalin=7)
    # elinde köpük
    for k in ('sol', 'sag'):
        x, y = (v * 1920 / W for v in el[k])
        kopuk.daireler(ctx, [(x, y - 10, 46), (x + 30, y - 40, 34)], kalin=8)

    # baloncuklar
    for x, y, r in ((150, 260, 60), (290, 120, 34), (1180, 540, 46), (1330, 380, 28),
                    (90, 620, 40), (1240, 180, 22), (420, 700, 30)):
        kopuk.baloncuk(ctx, x, y, r)
    yildizlar(ctx, bx, by - 40, 0.3, 520, 7, renk='#FFFFFF', s=1.6)

    yazi(ctx, 'HER YER', 1450, 200, 180, renk='#FFD93B', kontur='#3B2314', kalin=32, aci=-0.06)
    yazi(ctx, 'KÖPÜK!', 1450, 405, 225, renk='#FF5FA2', kontur='#3B2314', kalin=38, aci=-0.06)

    s.write_to_png(cikti)
    return cikti


if __name__ == '__main__':
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    print(ciz())
