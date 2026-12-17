"""Bölüm kurgusu: tüm çekimleri çizer, sesi/müziği karıştırır, altyazıyı yazar.

Kullanım (bölüm POFI_BOLUM ile seçilir, varsayılan bolum01):
    POFI_BOLUM=bolum02 python3 kurgu.py
    python3 kurgu.py            # eksik çekimleri çizer, bölümü birleştirir
    python3 kurgu.py --yeniden  # tüm çekimleri baştan çizer
    python3 kurgu.py c05 c06    # yalnız bu çekimleri yeniden çizer, sonra birleştirir

Çıktılar (bolumNN/video2b/):
    pofi_ve_tosbi_bNN.mp4   bitmiş bölüm (1920x1080, 24 fps, AAC, ~-14 LUFS, gömülü altyazı)
    pofi_ve_tosbi_bNN.srt   Türkçe altyazı
Ara dosyalar bolumNN/yapim/ altında tutulur (git'e girmez).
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

BOLUM_AD = os.environ.setdefault('POFI_BOLUM', 'bolum01')
bolum = importlib.import_module(BOLUM_AD)
from sahne import FPS, metin_temizle  # noqa: E402

KOK = os.path.dirname(BURASI)
BOLUM = os.path.join(KOK, BOLUM_AD)
YAPIM = os.path.join(BOLUM, 'yapim')
CIKTI = os.path.join(BOLUM, 'video2b')
MUZIK = os.path.join(BOLUM, 'muzik')
AD = 'pofi_ve_tosbi_b' + BOLUM_AD[-2:]


def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


# ------------------------------------------------------------ çekimler
def cekim_ciz(ad):
    c = {f.__name__: f for f in bolum.SIRA}[ad]()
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
    for f in bolum.SIRA:
        c = f()
        sure = int(round(c.sure * FPS)) / FPS
        bilgi.append(dict(ad=f.__name__, bas=t, sure=sure,
                          replikler=[dict(dosya=os.path.basename(r['yol']),
                                          bas=r['bas'], metin=r['metin'],
                                          kim=r['kim'])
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
    ipuclari = [(bas[ad], parca, ses) for ad, parca, ses in bolum.MUZIK]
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


FONT = os.path.join(BURASI, 'font')


def birlestir():
    """Görüntü + karışım; altyazı videoya gömülür (yeniden kodlama)."""
    os.makedirs(CIKTI, exist_ok=True)
    ass = os.path.join(YAPIM, AD + '.ass')
    ff('-i', os.path.join(YAPIM, 'goruntu.mp4'), '-i', os.path.join(YAPIM, 'karisim.wav'),
       '-map', '0:v', '-map', '1:a', '-vf', f'ass={ass}:fontsdir={FONT}',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '192k',
       '-movflags', '+faststart', '-shortest', os.path.join(CIKTI, AD + '.mp4'))


# ------------------------------------------------------------ altyazı
def replik_metinleri():
    spec = importlib.util.spec_from_file_location(
        'satirlar', os.path.join(KOK, 'araclar', getattr(bolum, 'SATIR_DOSYASI', 'lines.py')))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    metin = {}
    for anahtar, _, m_ in m.L:
        metin.setdefault(anahtar.split('__')[0], metin_temizle(m_))
    if BOLUM_AD == 'bolum01':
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
    """İki dengeli satıra böler; sığmazsa satır satır doldurur."""
    if '\n' in m or len(m) <= en:
        return m
    kelimeler = m.split()
    en_iyi = None
    for i in range(1, len(kelimeler)):
        a, b = ' '.join(kelimeler[:i]), ' '.join(kelimeler[i:])
        fark = abs(len(a) - len(b))
        if en_iyi is None or fark < en_iyi[0]:
            en_iyi = (fark, a, b)
    if max(len(en_iyi[1]), len(en_iyi[2])) <= en * 1.15:
        return en_iyi[1] + '\n' + en_iyi[2]
    satirlar, s = [], ''
    for k in kelimeler:
        if s and len(s) + 1 + len(k) > en:
            satirlar.append(s)
            s = k
        else:
            s = (s + ' ' + k).strip()
    return '\n'.join(satirlar + [s])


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


# Konuşana göre altyazı rengi (çocuklar kimin konuştuğunu renkten tanır)
KISI_RENK = {'pofi': '#FFA53A', 'tosbi': '#93EE5E', 'baba': '#6FD6FF',
             'dede': '#FFE45C', 'anne': '#FF9AD5'}
SARKI_RENK = '#FFE94D'
# Ekranda zaten yazıyla gösterilen replikler (altyazı üst üste binmesin)
ALTYAZISIZ = getattr(bolum, 'ALTYAZISIZ', {'c29_ikisi'})
# Şarkı dosyası adı → [(baş, son, söz)] (şarkının başına göre)
SARKILAR = getattr(bolum, 'SARKILAR', {'sarki': SARKI})


def replik_altyazilari(replikler):
    """Bir çekimin replik listesinden (baş, son, metin, tür) — çekime göre zaman."""
    kelime = json.load(open(os.path.join(BOLUM, 'kelimeler.json')))
    metin = replik_metinleri()
    girdiler = []
    for r in replikler:
        anahtar = os.path.splitext(r['dosya'])[0]
        t0 = r['bas']
        if anahtar in SARKILAR:
            girdiler += [(t0 + s, t0 + e, m, 'sarki') for s, e, m in SARKILAR[anahtar]]
            continue
        if anahtar in ALTYAZISIZ:
            continue
        kim = r['kim'][0] if len(r['kim']) == 1 else 'hepsi'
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
            girdiler.append((t0 + k[i0][1], t0 + k[i1][2], c, kim))
    return girdiler


def duzelt(girdiler):
    """En az 1.2 sn, biraz uzat, sonrakiyle çakışmasın."""
    girdiler = sorted(girdiler)
    duz = []
    for i, (s, e, m, kim) in enumerate(girdiler):
        e = max(e + 0.35, s + 1.2)
        if i + 1 < len(girdiler):
            e = min(e, girdiler[i + 1][0] - 0.05)
        duz.append((s, e, m, kim))
    return duz


def srt_yaz(duz, yol):
    def zd(t):
        ms = int(round(t * 1000))
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    with open(yol, 'w', encoding='utf-8') as f:
        for i, (s, e, m, kim) in enumerate(duz, 1):
            f.write(f'{i}\n{zd(s)} --> {zd(e)}\n{satirla(m)}\n\n')


def _ass_renk(h):
    h = h.lstrip('#')
    return f'&H00{h[4:6]}{h[2:4]}{h[0:2]}&'.upper()


def ass_yaz(duz, yol, en=1920, boy=1080, boyut=84, alt=40, satir=34):
    """Videoya gömülecek, çocuk dostu ASS altyazı."""
    kontur = _ass_renk('#2A1608')
    bas = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {en}
PlayResY: {boy}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Konusma,Grandstander Black,{boyut},&H00FFFFFF&,&H00FFFFFF&,{kontur},&H96000000&,0,0,0,0,100,100,1,0,1,{boyut * 0.17:.1f},{boyut * 0.07:.1f},2,60,60,{alt},1
Style: Kenar,Grandstander Black,{boyut},&H00FFFFFF&,&H00FFFFFF&,&H00FFFFFF&,&H00000000&,0,0,0,0,100,100,1,0,1,{boyut * 0.075:.1f},0,2,60,60,{alt},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    def zd(t):
        cs = int(round(t * 100))
        return f'{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}'
    pop = r'{\fscx70\fscy70\t(0,140,\fscx108\fscy108)\t(140,230,\fscx100\fscy100)}'
    with open(yol, 'w', encoding='utf-8') as f:
        f.write(bas)
        parcali = []
        for s, e, m, kim in duz:       # en fazla 2 satır: fazlası sıradaki parçaya
            sat = satirla(m, satir).split('\n')
            gruplar = ['\n'.join(sat[k:k + 2]) for k in range(0, len(sat), 2)]
            top = sum(len(g) for g in gruplar)
            t = s
            for g in gruplar:
                d = (e - s) * len(g) / top
                parcali.append((t, t + d, g, kim))
                t += d
        for s, e, m, kim in parcali:
            m = m.replace('\n', r'\N')
            if kim == 'sarki':
                renk = _ass_renk(SARKI_RENK)
                n1 = r'{\fnDejaVu Sans\c' + _ass_renk('#FF5FA2') + r'}♪ '
                n2 = r'{\fnDejaVu Sans\c' + _ass_renk('#3EC1F3') + r'} ♫'
                yazi_ = n1 + r'{\fnGrandstander Black\c' + renk + '}' + m + n2
                for kat, stil in ((0, 'Konusma'), (1, 'Kenar')):
                    f.write(f'Dialogue: {kat},{zd(s)},{zd(e)},{stil},,0,0,0,,{pop}{yazi_}\n')
            else:
                renk = _ass_renk(KISI_RENK.get(kim, '#FFFFFF'))
                for kat, stil in ((0, 'Konusma'), (1, 'Kenar')):
                    f.write(f'Dialogue: {kat},{zd(s)},{zd(e)},{stil},,0,0,0,,'
                            f'{pop}{{\\c{renk}}}{m}\n')


def altyazi(bilgi):
    girdiler = []
    for b in bilgi:
        girdiler += [(b['bas'] + s, b['bas'] + e, m, kim)
                     for s, e, m, kim in replik_altyazilari(b['replikler'])]
    duz = duzelt(girdiler)
    srt_yaz(duz, os.path.join(CIKTI, AD + '.srt'))
    ass_yaz(duz, os.path.join(YAPIM, AD + '.ass'))
    return len(duz)


# ------------------------------------------------------------ ana akış
if __name__ == '__main__':
    os.makedirs(YAPIM, exist_ok=True)
    adlar = [f.__name__ for f in bolum.SIRA]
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
    n = altyazi(bilgi)
    print('altyazı gömülüyor…', flush=True)
    birlestir()
    toplam = bilgi[-1]['bas'] + bilgi[-1]['sure']
    print(f'tamam: {AD}.mp4 ({toplam / 60:.1f} dk), {n} altyazı')
