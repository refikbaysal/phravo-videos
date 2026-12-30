"""Gece filmlerinin dikey YouTube kapaklari: film karesinin yuksek ornekli EXR'i + yazi.  python3 kapak_gece.py EXR_KOK CIKTI [yalniz,bunlar]
EXR yoksa CIKTI/AD_dikey_yazisiz.jpg uzerine yalnizca yazi basilir. Yazi alt %12'ye konmaz: YouTube orada izlenme sayisini gosterir."""
import sys, os, glob, re, ast; A, B = sys.argv[1:3]; SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else None; sys.argv = ['x', '/yok', B]
import numpy as np; from PIL import Image
from kapak_yazi import renk, oku, yazi
S, M_, T, B_ = ('#fff36b', '#ffa51e'), ('#ffffff', '#9fe4ff'), ('#ffffff', '#ffd3e4'), '#2a0a5e'
K = dict(koyun1=(S, B_, ['ATLAMAM!'], (.5, .110, .155, -4)), koyun2=(M_, B_, ['HORRR!'], (.5, .105, .215, -5)), koyun3=(S, B_, ['GÜNAYDIN!'], (.5, .838, .150, -4)), koyun4=(S, B_, ['YÜNÜM', 'NEREDE?'], (.5, .120, .170, -4)),
 kaktus1=(T, '#8c1452', ['SARIL', 'BANA!'], (.5, .135, .165, -4)), kaktus2=(M_, '#0a3f7a', ['KÜÇÜLDÜ!'], (.5, .815, .165, -4)), kaktus3=(S, '#8a1c10', ['TUTUN!'], (.5, .810, .200, -4)),
 inek1=(S, B_, ['ÇOK AĞIR!'], (.5, .090, .160, -4)), inek2=(S, B_, ['YAKIT', 'BİTTİ!'], (.5, .118, .150, -4)), inek3=(S, B_, ['EHLİYET', 'NEREDE?'], (.5, .135, .150, -4)),
 piyon=(S, B_, ['TAÇ BENİM!'], (.5, .080, .145, -3)), sicacik5=(M_, '#0a1a5a', ["AY'DAYIZ!"], (.5, .085, .165, -4)), sicacik6=(M_, B_, ['ERİYORUM!'], (.5, .090, .145, -4)))
for ad, (r, kon, sat, yer) in K.items():
    if SEC and ad not in SEC: continue
    p = glob.glob(f'{A}/{ad}/*.exr'); ham = f'{B}/{ad}_dikey_yazisiz.jpg'
    if p:
        f = int(os.path.basename(p[0])[:4]); m = re.search(r'^POZ\s*=\s*(.+?)(?:\s+#.*)?$', open(f'gece/{ad}.py').read(), re.M); P = ast.literal_eval(m.group(1)); poz = float(np.interp(f, [a for a, _ in P], [b for _, b in P]))
        im = Image.fromarray((renk(oku(p[0]), poz, 1.2)[..., ::-1]*255+.5).astype(np.uint8)); im.save(ham, quality=92, subsampling=0)
    elif os.path.exists(ham): im = Image.open(ham).convert('RGB')
    else: print('yok', ad); continue
    yazi(im, *r, kon, sat, yer).save(f'{B}/{ad}_dikey.jpg', quality=92, subsampling=0)
