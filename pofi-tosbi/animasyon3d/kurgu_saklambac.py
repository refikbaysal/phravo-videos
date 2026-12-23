"""3D Shorts "Tosbi Saklanıyor" kurgusu: kareler + replikler + efektler + müzik + altyazı.

    python3 kurgu_saklambac.py      → shorts3d/saklambac/tosbi_saklaniyor_3d.mp4
"""
import ast
import os
import subprocess

KOK = os.path.dirname(os.path.abspath(__file__))
KL = os.path.join(KOK, '..', 'shorts3d', 'saklambac')
KURGU = os.path.join(KL, 'kurgu')
CIKTI = os.path.join(KL, 'tosbi_saklaniyor_3d.mp4')

# saklambac.py'deki sabitler (bpy'siz okunur)
_kaynak = open(os.path.join(KOK, 'saklambac.py'), encoding='utf-8').read()
_ag = ast.parse(_kaynak)
SABIT = {}
for d in _ag.body:
    if isinstance(d, ast.Assign) and isinstance(d.targets[0], ast.Name) and \
            d.targets[0].id in ('REPLIKLER', 'SON', 'DONMA', 'SAKLAN'):
        SABIT[d.targets[0].id] = ast.literal_eval(d.value)
REPLIKLER, SON = SABIT['REPLIKLER'], SABIT['SON']
DONMA, SAKLAN = SABIT['DONMA'], SABIT['SAKLAN']

# (başlangıç, bitiş, kim, metin)
ALTYAZI = [
    (0.5, 7.2, 'pofi', 'Biiir… ikiii… üüüç… dööört… beeeş…'),
    (7.6, 8.5, 'pofi', '…on!'),
    (8.7, 11.55, 'pofi', 'Önüm, arkam, sağım, solum sobe!'),
    (11.65, 12.6, 'pofi', 'Geliyorum!'),
    (14.25, 16.95, 'pofi', 'Tosbiii! Sen daha bir adım bile gitmemişsin!'),
    (18.8, 20.2, 'tosbi', 'Saklandım bile.'),
    (21.1, 23.6, 'tosbi', 'Hı hı hı…'),
]
BASLIK = [(0.3, 3.6, 'SAKLAMBAÇ!'), (24.0, SON, 'SENCE TOSBİ\\NİYİ SAKLANDI MI?')]
EFEKT = [  # (zaman, dosya, ses düzeyi)
    (1.2, 'sinsi_adim', 0.55), (4.9, 'sinsi_adim', 0.45), (9.2, 'sinsi_adim', 0.35),
    (DONMA - 0.05, 'dongu', 0.8), (DONMA + 0.15, 'circir', 0.7),
    (SAKLAN - 0.05, 'kabuk_tik', 0.9),
]
RENK = {'pofi': '&H001F8AFF', 'tosbi': '&H003AD16B'}


def zd(t):
    s = int(t * 100 + 0.5)
    return f'{s // 360000}:{s // 6000 % 60:02d}:{s // 100 % 60:02d}.{s % 100:02d}'


def ass_yaz(yol):
    st = [
        '[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 0', '',
        '[V4+ Styles]',
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, '
        'Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, '
        'Alignment, MarginL, MarginR, MarginV, Encoding',
        'Style: Alt,Grandstander Black,70,&H00FFFFFF,&H00FFFFFF,&H00241A3B,&H96000000,0,0,0,0,100,100,0,0,'
        '1,7,3,2,90,90,470,1',
        'Style: Baslik,Luckiest Guy,118,&H003BD9FF,&H00FFFFFF,&H00241A3B,&H96000000,0,0,0,0,100,100,2,0,'
        '1,10,5,8,60,60,200,1', '',
        '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text',
    ]
    for (a, b, kim, m) in ALTYAZI:
        st.append(f'Dialogue: 0,{zd(a)},{zd(b)},Alt,,0,0,0,,{{\\1c{RENK[kim]}}}{m}')
    for (a, b, m) in BASLIK:
        st.append(f'Dialogue: 1,{zd(a)},{zd(b)},Baslik,,0,0,0,,'
                  f'{{\\fad(120,0)\\t(0,180,\\fscx112\\fscy112)\\t(180,320,\\fscx100\\fscy100)}}{m}')
    open(yol, 'w', encoding='utf-8').write('\n'.join(st) + '\n')


def ses():
    """Diyalog + efekt + müzik (diyalogda kısılır, donma anında susar)."""
    girdi, filt = [], []
    n = 0
    for (bas, kim, ad) in REPLIKLER:
        girdi += ['-i', os.path.join(KURGU, ad + '.wav')]
        filt.append(f'[{n}]aresample=44100,aformat=channel_layouts=stereo,adelay={int(bas * 1000)}:all=1,'
                    f'volume=1.25[d{n}]')
        n += 1
    nd = n
    for (z, ad, v) in EFEKT:
        girdi += ['-i', os.path.join(KL, 'efekt', ad + '.mp3')]
        filt.append(f'[{n}]aresample=44100,aformat=channel_layouts=stereo,volume={v},'
                    f'adelay={int(z * 1000)}:all=1[e{n}]')
        n += 1
    muz = os.path.join(KL, 'muzik', 'saklambac.mp3')
    girdi += ['-i', muz, '-i', muz]
    m1, m2 = n, n + 1
    devam = 14.0
    filt.append(f'[{m1}]aresample=44100,atrim=0:{DONMA},afade=t=out:st={DONMA - 0.12}:d=0.12,volume=0.3[m1]')
    filt.append(f'[{m2}]aresample=44100,atrim={devam}:{SON},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,'
                f'afade=t=out:st={SON - devam - 1.2}:d=1.2,volume=0.3,adelay={int(devam * 1000)}:all=1[m2]')
    d = ''.join(f'[d{i}]' for i in range(nd))
    filt.append(f'{d}amix=inputs={nd}:normalize=0[dia]')
    filt.append(f'[dia]apad=whole_dur={SON},asplit=2[dia1][dia2]')
    filt.append('[m1][m2]amix=inputs=2:normalize=0[muz]')
    filt.append('[muz][dia2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[muzk]')
    e = ''.join(f'[e{i}]' for i in range(nd, n))
    filt.append(f'[dia1]{e}[muzk]amix=inputs={n - nd + 2}:normalize=0,atrim=0:{SON},'
                f'loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    yol = os.path.join(KURGU, 'karisim.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *girdi, '-filter_complex', ';'.join(filt),
                    '-map', '[out]', '-ar', '44100', yol], check=True)
    return yol


def main():
    ass = os.path.join(KURGU, 'altyazi.ass')
    ass_yaz(ass)
    karisim = ses()
    kareler = os.path.join(KL, 'kareler', '%04d.png')
    subprocess.run([
        'ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', kareler, '-i', karisim,
        '-vf', f'scale=1080:1920:flags=lanczos,ass={ass}',
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', CIKTI], check=True)
    print('tamam:', CIKTI)


if __name__ == '__main__':
    main()
