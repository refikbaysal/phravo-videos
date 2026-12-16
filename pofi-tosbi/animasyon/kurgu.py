"""Bölüm 1 kurgusu: tüm çekimleri çizer, sesi/müziği karıştırır, altyazıyı yazar.

Kullanım:
    python3 kurgu.py            # eksik çekimleri çizer, bölümü birleştirir
    python3 kurgu.py --yeniden  # tüm çekimleri baştan çizer
    python3 kurgu.py c05 c06    # yalnız bu çekimleri yeniden çizer, sonra birleştirir

Çıktılar (bolum01/video2b/):
    pofi_ve_tosbi_b01.mp4   bitmiş bölüm (1920x1080, 24 fps, AAC, ~-14 LUFS)
    pofi_ve_tosbi_b01.srt   Türkçe altyazı (YouTube'a ayrı yüklenir)
Ara dosyalar bolum01/yapim/ altında tutulur (git'e girmez).
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
from multiprocessing import Pool

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)

import bolum01  # noqa: E402
from sahne import FPS, metin_temizle  # noqa: E402

KOK = os.path.dirname(BURASI)
BOLUM = os.path.join(KOK, 'bolum01')
YAPIM = os.path.join(BOLUM, 'yapim')
CIKTI = os.path.join(BOLUM, 'video2b')
MUZIK = os.path.join(BOLUM, 'muzik')
AD = 'pofi_ve_tosbi_b01'


def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


# ------------------------------------------------------------ çekimler
def cekim_ciz(ad):
    c = {f.__name__: f for f in bolum01.SIRA}[ad]()
    v = os.path.join(YAPIM, f'{ad}.mp4')
    a = os.path.join(YAPIM, f'{ad}.wav')
    c.video_cikti(v + '.tmp.mp4')
    os.replace(v + '.tmp.mp4', v)
    c.ses_cikti(a)
    return ad


def cekim_bilgisi():
    """Her çekimin gerçek süresi (kare sayısına göre) ve replikleri."""
    bilgi = []
    t = 0.0
    for f in bolum01.SIRA:
        c = f()
        sure = int(round(c.sure * FPS)) / FPS
        bilgi.append(dict(ad=f.__name__, bas=t, sure=sure,
                          replikler=[dict(dosya=os.path.basename(r['yol']),
                                          bas=r['bas'], metin=r['metin'])
                                     for r in c.replikler]))
        t += sure
    return bilgi


# ------------------------------------------------------------ görüntü + diyalog
def goruntu_ve_diyalog(bilgi):
    liste = os.path.join(YAPIM, 'liste.txt')
    with open(liste, 'w') as f:
        for b in bilgi:
            f.write(f"file '{b['ad']}.mp4'\n")
    ff('-f', 'concat', '-safe', '0', '-i', liste, '-c', 'copy',
       os.path.join(YAPIM, 'goruntu.mp4'))

    girdi, filtre = [], []
    for i, b in enumerate(bilgi):
        girdi += ['-i', os.path.join(YAPIM, f"{b['ad']}.wav")]
        filtre.append(f"[{i}:a]apad,atrim=0:{b['sure']:.4f},asetpts=N/SR/TB[a{i}]")
    filtre.append(''.join(f'[a{i}]' for i in range(len(bilgi))) +
                  f'concat=n={len(bilgi)}:v=0:a=1[o]')
    ff(*girdi, '-filter_complex', ';'.join(filtre), '-map', '[o]',
       '-ar', '48000', '-ac', '2', os.path.join(YAPIM, 'diyalog.wav'))


# ------------------------------------------------------------ müzik yatağı
def muzik_yatagi(bilgi):
    bas = {b['ad']: b['bas'] for b in bilgi}
    toplam = bilgi[-1]['bas'] + bilgi[-1]['sure']
    ipuclari = [(bas[ad], parca, ses) for ad, parca, ses in bolum01.MUZIK]
    girdi, filtre, n = [], [], 0
    for i, (t0, parca, ses) in enumerate(ipuclari):
        t1 = ipuclari[i + 1][0] if i + 1 < len(ipuclari) else toplam
        if not parca:
            continue
        d = t1 - t0
        gir = 0.05 if parca == 'jenerik' else 0.8
        cik = min(1.5, d / 3)
        girdi += ['-stream_loop', '-1', '-i', os.path.join(MUZIK, parca + '.mp3')]
        ms = int(t0 * 1000)
        filtre.append(
            f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,'
            f'atrim=0:{d:.3f},asetpts=N/SR/TB,'
            f'afade=t=in:d={gir},afade=t=out:st={d - cik:.3f}:d={cik:.3f},'
            f'volume={ses},adelay={ms}|{ms}[m{n}]')
        n += 1
    filtre.append(''.join(f'[m{i}]' for i in range(n)) +
                  f'amix=inputs={n}:normalize=0,apad,atrim=0:{toplam:.4f}[o]')
    ff(*girdi, '-filter_complex', ';'.join(filtre), '-map', '[o]',
       '-ar', '48000', '-ac', '2', os.path.join(YAPIM, 'muzik.wav'))


def karistir():
    """Müzik diyalog altında kısılır (sidechain), sonra -14 LUFS'e getirilir."""
    filtre = ('[1:a]asplit=2[d1][d2];'
              '[0:a][d1]sidechaincompress=threshold=0.02:ratio=5:attack=30:'
              'release=500:makeup=1[m];'
              '[m][d2]amix=inputs=2:normalize=0,'
              'loudnorm=I=-14:TP=-1.5:LRA=11[o]')
    ff('-i', os.path.join(YAPIM, 'muzik.wav'), '-i', os.path.join(YAPIM, 'diyalog.wav'),
       '-filter_complex', filtre, '-map', '[o]', '-ar', '48000', '-ac', '2',
       os.path.join(YAPIM, 'karisim.wav'))


def birlestir():
    os.makedirs(CIKTI, exist_ok=True)
    ff('-i', os.path.join(YAPIM, 'goruntu.mp4'), '-i', os.path.join(YAPIM, 'karisim.wav'),
       '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
       '-movflags', '+faststart', '-shortest', os.path.join(CIKTI, AD + '.mp4'))


# ------------------------------------------------------------ altyazı
def replik_metinleri():
    spec = importlib.util.spec_from_file_location(
        'lines', os.path.join(KOK, 'araclar', 'lines.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    metin = {}
    for anahtar, _, m_ in m.L:
        metin.setdefault(anahtar.split('__')[0], metin_temizle(m_))
    metin.update({
        'c02_pofi': 'Günaydııın… Tosbiii!',
        'e02_pofi': 'Hadi Tosbi, hadi! Çabuk ol, geç kalıyoruz!',
        'c04_tosbi': 'Ne sürprizi? Hadi söyle!',
    })
    return metin


SARKI = [(4.6, 6.8, 'Kabar kabar hamurcuk,'),
         (6.9, 8.9, 'uyu biraz yumurcuk!'),
         (9.0, 13.2, 'Biz sayarken: bir, iki, üç, dört,\nbeş, altı, yedi, sekiz, dokuz!'),
         (17.7, 19.8, 'Kabar kabar hamurcuk,'),
         (19.9, 22.0, 'sabret biraz yumurcuk!'),
         (22.1, 24.3, 'Az kaldı az, bekle biraz,'),
         (24.4, 27.2, 'en güzel simit sen olacaksın!')]


def satirla(m, en=42):
    if '\n' in m or len(m) <= en:
        return m
    kelimeler = m.split()
    en_iyi = None
    for i in range(1, len(kelimeler)):
        a, b = ' '.join(kelimeler[:i]), ' '.join(kelimeler[i:])
        fark = abs(len(a) - len(b))
        if en_iyi is None or fark < en_iyi[0]:
            en_iyi = (fark, a + '\n' + b)
    return en_iyi[1]


def cumleler(m):
    parca = [p.strip() for p in re.split(r'(?<=[.!?…])\s+', m) if p.strip()]
    # çok kısa cümleleri bir sonrakiyle birleştir
    sonuc = []
    for p in parca:
        if sonuc and len(sonuc[-1]) < 14 and len(sonuc[-1]) + len(p) < 70:
            sonuc[-1] += ' ' + p
        else:
            sonuc.append(p)
    return sonuc


def altyazi(bilgi):
    kelime = json.load(open(os.path.join(BOLUM, 'kelimeler.json')))
    metin = replik_metinleri()
    girdiler = []
    for b in bilgi:
        for r in b['replikler']:
            anahtar = os.path.splitext(r['dosya'])[0]
            t0 = b['bas'] + r['bas']
            if anahtar == 'sarki':
                girdiler += [(t0 + s, t0 + e, m) for s, e, m in SARKI]
                continue
            m = r['metin'] or metin.get(anahtar)
            k = kelime.get(anahtar) or []
            if not m or not k:
                continue
            cm = cumleler(m)
            say = [len(c.split()) for c in cm]
            N, M = sum(say), len(k)
            birikim = 0
            for c, n in zip(cm, say):
                i0 = min(M - 1, round(birikim * M / N))
                birikim += n
                i1 = max(i0, min(M - 1, round(birikim * M / N) - 1))
                girdiler.append((t0 + k[i0][1], t0 + k[i1][2], c))
    girdiler.sort()
    # süreleri düzelt: en az 1.2 sn, biraz uzat, sonrakiyle çakışmasın
    duz = []
    for i, (s, e, m) in enumerate(girdiler):
        e = max(e + 0.35, s + 1.2)
        if i + 1 < len(girdiler):
            e = min(e, girdiler[i + 1][0] - 0.05)
        duz.append((s, e, m))

    def zd(t):
        ms = int(round(t * 1000))
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    with open(os.path.join(CIKTI, AD + '.srt'), 'w', encoding='utf-8') as f:
        for i, (s, e, m) in enumerate(duz, 1):
            f.write(f'{i}\n{zd(s)} --> {zd(e)}\n{satirla(m)}\n\n')
    return len(duz)


# ------------------------------------------------------------ ana akış
if __name__ == '__main__':
    os.makedirs(YAPIM, exist_ok=True)
    adlar = [f.__name__ for f in bolum01.SIRA]
    secilen = [a for a in sys.argv[1:] if a in adlar]
    if '--yeniden' in sys.argv:
        ciz = adlar
    else:
        ciz = secilen + [a for a in adlar if a not in secilen and
                         not os.path.exists(os.path.join(YAPIM, f'{a}.mp4'))]
    if ciz:
        print(f'{len(ciz)} çekim çiziliyor…', flush=True)
        with Pool(4) as p:
            for ad in p.imap_unordered(cekim_ciz, ciz):
                print(' ', ad, flush=True)
    bilgi = cekim_bilgisi()
    print('görüntü ve diyalog birleştiriliyor…', flush=True)
    goruntu_ve_diyalog(bilgi)
    print('müzik yatağı…', flush=True)
    muzik_yatagi(bilgi)
    print('karışım…', flush=True)
    karistir()
    birlestir()
    n = altyazi(bilgi)
    toplam = bilgi[-1]['bas'] + bilgi[-1]['sure']
    print(f'tamam: {AD}.mp4 ({toplam / 60:.1f} dk), {n} altyazı')
