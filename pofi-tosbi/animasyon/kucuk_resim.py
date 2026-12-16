"""Bölüm 1 küçük resmi (YouTube thumbnail, 1280x720).

Şaşkın Pofi, elinde taş gibi yassı simit, yanında Tosbi ve "TAŞ GİBİ!" yazısı.
    python3 kucuk_resim.py  ->  bolum01/video2b/pofi_ve_tosbi_b01_kucuk.png
"""
import os

import cairo

from cizim import elips, boya
from esyalar import simit, yazi, yildizlar
from karakterler import pofi, tosbi
from mekanlar import firin

W, H = 1280, 720
CIKTI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     'bolum01', 'video2b', 'pofi_ve_tosbi_b01_kucuk.png')


def ciz(cikti=CIKTI):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    ctx.scale(W / 1920, H / 1080)

    # arka plan: fırın, hafif yakın ve karartılmış
    ctx.save()
    ctx.translate(960, 540)
    ctx.scale(1.15, 1.15)
    ctx.translate(-1000, -560)
    firin(ctx, 0.0, kapak=1.0, ates=1.0)
    ctx.restore()
    g = cairo.RadialGradient(800, 560, 200, 960, 540, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    g.add_color_stop_rgba(1, 0.15, 0.05, 0.0, 0.55)
    ctx.set_source(g)
    ctx.paint()

    # Tosbi: sağda, bıkkın bakış
    tosbi(ctx, 1560, 1330, 1.25,
          dict(yuz=-0.4, bak=(-0.8, 0.1), kirp=0.5, gulum=0.05, kas=0.2))

    # Pofi: büyük, şaşkın, simidi tutuyor
    el = pofi(ctx, 640, 1420, 1.55,
              dict(yuz=0.25, bak=(0.6, 0.3), kas=1.0, agiz=1.0, agiz_gen=0.6,
                   gulum=-0.4, sag_hedef=(275, -400), sol_hedef=(-300, -330),
                   kulak=0.0, un=0.4))
    x, y = (v * 1920 / W for v in el['sag'])
    simit(ctx, x + 40, y - 70, 160, 'yassi', aci=-0.35)
    boya(ctx, lambda c: elips(c, x, y + 8, 40, 36), '#7A3317', boyut=90)
    yildizlar(ctx, x + 40, y - 70, 0.3, 260, 6, s=1.8)

    # kapakta tek ifade: büyük, kalın, beyaz kenarlı sarı harfler
    yazi(ctx, 'TAŞ GİBİ!', 1310, 210, 240, renk='#3B2314', kontur='#3B2314',
         kalin=95, aci=-0.06)
    yazi(ctx, 'TAŞ GİBİ!', 1310, 210, 240, renk='#FFD93B', kontur='#FFFFFF',
         kalin=48, aci=-0.06)

    s.write_to_png(cikti)
    return cikti


if __name__ == '__main__':
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    print(ciz())
