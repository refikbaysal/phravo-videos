"""Bölümden dikey Shorts (1080x1920). Bölüm POFI_BOLUM ile seçilir (varsayılan bolum01).

Kareler vektörden yeniden çizilir; kamera o an konuşan karaktere yumuşakça kayar.
Ses, kurgu.py'nin bolumNN/yapim/ altına yazdığı çekim seslerinden alınır
(önce kurgu.py çalışmış olmalı).
    python3 shorts.py                          # 1. bölümün hepsi
    POFI_BOLUM=bolum02 python3 shorts.py 2     # 2. bölümün 2. Shorts'u
Çıktı: bolumNN/video2b/shorts_*.mp4
"""
import os
import subprocess
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kurgu import (YAPIM, CIKTI, MUZIK, FONT, ff, replik_altyazilari,  # noqa: E402
                   duzelt, ass_yaz, bolum, BOLUM_AD)
from esyalar import yazi  # noqa: E402
from sahne import FPS, W, H  # noqa: E402

SW, SH = 1080, 1920
OLCEK = SH / H                      # dünya -> dikey ekran
GORUS = (SW / OLCEK, H)             # z=1'de görünen dünya alanı

# (dosya adı, ekran yazısı, müzik, müzik sesi, [(çekim, baş, son[, 'genis']), ...])
# 'genis': yatay kare olduğu gibi ortada, arkada bulanık büyütülmüş kopyası
# (konuşanı olmayan, iki karakterin birlikte göründüğü çekimler için)
SHORTS_B01 = [
    ('shorts_1_tas_gibi', 'TAŞ GİBİ\nSİMİT!', 'acele', 0.28,
     [('c20', 0.3, 2.3), ('c16', 0, None), ('c17', 0, None), ('c19', 0, None),
      ('c20', 0, None), ('c21', 0, None)]),
    ('shorts_2_kabar_kabar', 'Kabar kabar\nhamurcuk', None, 0,
     [('c30', 4.0, None, 'genis'), ('c31', 0, None)]),
    ('shorts_3_kabardi_mi', 'Sence\nkabardı mı?', 'firin', 0.2,
     [('c14', 0, None), ('c15', 0, None), ('c28', 0, None), ('c31', 0, None)]),
]
SHORTS_B02 = [
    ('shorts_1_tosbi_nerede', 'Sence\nnerede?', 'kovalamaca', 0.25,
     [('c15', 0, None), ('c21', 0, None), ('c22', 0, None)]),
    ('shorts_2_butun_sise', 'Her yer\nköpük!', 'banyo', 0.22,
     [('c29', 0, None), ('c30', 0, None), ('c31', 0, None), ('c32', 0, None, 'genis'),
      ('c36', 0, None)]),
    ('shorts_3_kopuk_kopuk', 'Köpük\nköpük!', None, 0,
     [('c43', 0, None, 'genis'), ('c47', 0, None, 'genis')]),
    ('shorts_4_pofi_bulutu', 'Bu bir\nbulut mu?', 'banyo', 0.2,
     [('c48', 0, None), ('c49', 0, None)]),
]
SHORTS = {'bolum01': SHORTS_B01, 'bolum02': SHORTS_B02}[BOLUM_AD]


def odak_x(c, t, onceki, asil):
    konusan = [r['kim'] for r in c.replikler if r['bas'] <= t < r['son']]
    xs = [o.deger(o.x, t) for o in c.oyuncular
          if any(o.tip in k for k in konusan)]
    if xs:
        return sum(xs) / len(xs)
    if onceki is not None:
        return onceki
    for r in c.replikler:     # çekimin ilk konuşanı
        xs = [o.deger(o.x, t) for o in c.oyuncular if o.tip in r['kim']]
        if xs:
            return sum(xs) / len(xs)
    return asil(t)[0]


def ust_yazi(ctx, metin, gt):
    s = min(1.0, gt / 0.3)
    satirlar = metin.split('\n')
    for i, m in enumerate(satirlar):
        yazi(ctx, m, SW / 2, 210 + i * 150, 140, olcek=0.6 + 0.4 * s, aci=-0.04,
             renkli=True, t=gt)


def genis_ciz(c, t0, t1, ff_stdin, yazi_metni, toplam_t):
    yatay = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    kucuk = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 24, H // 24)
    yuzey = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    for i in range(int(round((t1 - t0) * FPS))):
        t = t0 + i / FPS
        cy = cairo.Context(yatay)
        cy.set_source_rgb(0, 0, 0)
        cy.paint()
        c.ciz(cy, t)
        ck = cairo.Context(kucuk)
        ck.scale(1 / 24, 1 / 24)
        ck.set_source_surface(yatay, 0, 0)
        ck.paint()
        ctx = cairo.Context(yuzey)
        ctx.save()                      # bulanık arka plan
        ctx.scale(SH / (H / 24), SH / (H / 24))
        ctx.translate(-(W / 24 - SW / (SH / (H / 24))) / 2, 0)
        desen = cairo.SurfacePattern(kucuk)
        desen.set_filter(cairo.FILTER_BILINEAR)
        desen.set_extend(cairo.EXTEND_PAD)
        ctx.set_source(desen)
        ctx.paint()
        ctx.restore()
        ctx.set_source_rgba(0, 0, 0, 0.25)
        ctx.paint()
        ctx.save()                      # asıl kare
        ctx.translate(0, (SH - H * SW / W) / 2 + 80)
        ctx.scale(SW / W, SW / W)
        ctx.set_source_surface(yatay, 0, 0)
        ctx.paint()
        ctx.restore()
        if yazi_metni:
            ust_yazi(ctx, yazi_metni, toplam_t + i / FPS)
        yuzey.flush()
        ff_stdin.write(bytes(yuzey.get_data()))


def parca_ciz(c, t0, t1, ff_stdin, yazi_metni, toplam_t):
    asil = c.kamera
    durum = {'x': None}

    def kamera(t):
        cx, cy, z = asil(t)
        hedef = odak_x(c, t, durum['x'], asil)
        durum['x'] = hedef if durum['x'] is None else durum['x'] + 0.12 * (hedef - durum['x'])
        return durum['x'], cy, z
    c.kamera = kamera
    c.gorus = GORUS
    yuzey = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    for i in range(int(round((t1 - t0) * FPS))):
        t = t0 + i / FPS
        ctx = cairo.Context(yuzey)
        ctx.set_source_rgb(0, 0, 0)
        ctx.paint()
        ctx.save()
        ctx.translate(SW / 2, SH / 2)
        ctx.scale(OLCEK, OLCEK)
        ctx.translate(-W / 2, -H / 2)
        c.ciz(ctx, t)
        ctx.restore()
        if yazi_metni:
            ust_yazi(ctx, yazi_metni, toplam_t + i / FPS)
        yuzey.flush()
        ff_stdin.write(bytes(yuzey.get_data()))


def uret(ad, metin, muzik, muzik_ses, parcalar):
    gecici = os.path.join(YAPIM, ad + '_v.mp4')
    p = subprocess.Popen(
        ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra',
         '-s', f'{SW}x{SH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
         '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', gecici],
        stdin=subprocess.PIPE)
    fabrika = {f.__name__: f for f in bolum.SIRA}
    toplam, ses_parca, alt = 0.0, [], []
    for cekim, t0, t1, *kip in parcalar:
        c = fabrika[cekim]()
        t1 = c.sure if t1 is None else t1
        n = int(round((t1 - t0) * FPS))
        (genis_ciz if kip == ['genis'] else parca_ciz)(c, t0, t1, p.stdin, metin, toplam)
        ses_parca.append((cekim, t0, n / FPS))
        reps = [dict(dosya=os.path.basename(r['yol']), bas=r['bas'], metin=r['metin'],
                     kim=r['kim']) for r in c.replikler]
        for s_, e_, m_, k_ in replik_altyazilari(reps):
            if s_ < t1 and e_ > t0:
                alt.append((max(s_, t0) - t0 + toplam, min(e_, t1) - t0 + toplam, m_, k_))
        toplam += n / FPS
    p.stdin.close()
    p.wait()

    girdi, filtre = [], []
    for i, (cekim, t0, d) in enumerate(ses_parca):
        girdi += ['-i', os.path.join(YAPIM, cekim + '.wav')]
        filtre.append(f'[{i}:a]apad,atrim={t0:.4f}:{t0 + d:.4f},asetpts=N/SR/TB[a{i}]')
    n = len(ses_parca)
    filtre.append(''.join(f'[a{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[d]')
    if muzik:
        girdi += ['-stream_loop', '-1', '-i', os.path.join(MUZIK, muzik + '.mp3')]
        filtre.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,'
                      f'atrim=0:{toplam:.3f},afade=t=out:st={toplam - 1.2:.3f}:d=1.2,'
                      f'volume={muzik_ses}[m]')
        filtre.append('[d]asplit=2[d1][d2];[m][d1]sidechaincompress=threshold=0.02:'
                      'ratio=5:attack=30:release=500[mm];'
                      '[mm][d2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]')
    else:
        filtre.append('[d]loudnorm=I=-14:TP=-1.5:LRA=11[o]')
    wav = os.path.join(YAPIM, ad + '.wav')
    ff(*girdi, '-filter_complex', ';'.join(filtre), '-map', '[o]', '-ar', '48000',
       '-ac', '2', '-t', f'{toplam:.3f}', wav)
    cikti = os.path.join(CIKTI, ad + '.mp4')
    ass = os.path.join(YAPIM, ad + '.ass')
    ass_yaz(duzelt(alt), ass, en=SW, boy=SH, boyut=84, alt=330, satir=20)
    ff('-i', gecici, '-i', wav, '-map', '0:v', '-map', '1:a',
       '-vf', f'ass={ass}:fontsdir={FONT}', '-c:v', 'libx264', '-crf', '20',
       '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', cikti)
    print(f'{cikti} ({toplam:.1f} sn)', flush=True)


if __name__ == '__main__':
    sec = [int(a) for a in sys.argv[1:]] or list(range(1, len(SHORTS) + 1))
    from multiprocessing import Pool
    with Pool(min(4, len(sec))) as p:
        p.starmap(uret, [SHORTS[i - 1] for i in sec])
