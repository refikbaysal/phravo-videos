"""Ana sayfadaki videolar: butun filmler AYNI goruntu kalitesinde, toplam boy sinirinin altinda.
python3 kanal/kodla.py olc            : ornek parcalarla CRF -> toplam boy ve VMAF tahmini
python3 kanal/kodla.py CIKTI/f        : hepsini HEDEF boyuna iki gecisle kodlar (varsa atlar)"""
import sys, os, json, re, subprocess; from multiprocessing import Pool
sys.argv, A = ['x', '/yok'], sys.argv[1:]; from kur import DIZI, yol, sure
G = '/tmp/claude-0/s/634759156093/scratchpad/duzen/kod'; ID = [f[0] for d in DIZI for f in d[4]]; cal = lambda *a: subprocess.run(a, capture_output=True, text=True, check=True)
SES = dict(hapsu=-1.9, son_isik=-2.3, kahvalti=-.8)      # dB: butun liste ayni ses duzeyinde (-14 LUFS) olsun
HEDEF = {'koyun1': 6.9, 'koyun2': 6.9, 'koyun3': 7.1, 'koyun4': 24.9, 'sicacik': 6.2, 'sicacik2': 13.5, 'sicacik3': 10.5, 'sicacik4': 14.5, 'sicacik5': 8.7, 'sicacik6': 30.4, 'kaktus1': 5.6, 'kaktus2': 7.4, 'kaktus3': 7.6, 'inek1': 6.7, 'inek2': 6.6, 'inek3': 6.9, 'piyon': 6.2, 'hapsu': 11.6, 'son_isik': 11.1, 'kahvalti': 14.0, 'tek_corap': 9.2}      # MB goruntu: 'olc' ciktisi + son kodlamanin VMAF olcumuyle duzeltildi (sicacik6 dosya sinirina takilir)
VF = 'hqdn3d=.8:.8:2:2'; X = ['-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']; X4 = ['-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-g', '96']
def ornek(a):
    i, crf = a; p = yol(i); n = round(sure(p)*24); S = '+'.join(f'between(n,{int(n*k)},{int(n*k)+23})' for k in (.12, .37, .62, .85)); o = f'{G}/{i}_{crf}.mp4'
    cal('ffmpeg', '-y', '-v', 'error', '-threads', '1', '-i', p, '-vf', f"select='{S}',setpts=N/24/TB,{VF}", *X4, '-threads', '1', '-crf', str(crf), *X, '-r', '24', '-an', o)
    r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', o, '-i', p, '-lavfi', f"[1:v]select='{S}',setpts=N/24/TB[b];[0:v]setpts=N/24/TB[a];[a][b]libvmaf=n_threads=1:n_subsample=3", '-f', 'null', '-'], capture_output=True, text=True).stderr
    return i, crf, os.path.getsize(o)/96*n/1e6, float(re.search(r'VMAF score: ([\d.]+)', r).group(1))
def tam(a):
    i, O = a; o = f'{O}/{i}.mp4'; p = yol(i)
    if os.path.exists(o): return i, os.path.getsize(o)
    br = int(HEDEF[i]*8e3/sure(p)); L = f'{G}/{i}.log'; K_ = ['ffmpeg', '-y', '-v', 'error', '-i', p, '-vf', VF, *X4, '-threads', '2', '-b:v', f'{br}k', '-maxrate', f'{max(9000, br*2)}k', '-bufsize', '14M', *X, '-passlogfile', L]
    cal(*K_, '-pass', '1', '-an', '-f', 'null', '/dev/null'); cal(*K_, '-pass', '2', *(['-af', f'volume={SES[i]}dB'] if i in SES else []), '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', o+'.g.mp4'); os.replace(o+'.g.mp4', o); return i, os.path.getsize(o)
if __name__ == '__main__':
    if A[0] == 'olc':
        os.makedirs(G, exist_ok=True); C = [int(c) for c in A[1:]] or [24, 28]
        with Pool(4) as q: R = q.map(ornek, [(i, c) for c in C for i in ID], 1)
        for c in C: r = [x for x in R if x[1] == c]; print('CRF', c, 'tahmini toplam', round(sum(x[2] for x in r)+589*160e3/8e6, 1), 'MB  VMAF ort', round(sum(x[3] for x in r)/len(r), 1), 'en dusuk', min((round(x[3], 1), x[0]) for x in r), '\n  ', ' '.join(f'{x[0]}:{x[2]:.0f}/{x[3]:.0f}' for x in r))
    else:
        os.makedirs(A[0], exist_ok=True); os.makedirs(G, exist_ok=True)
        with Pool(3) as q:
            for i, b in q.imap_unordered(tam, [(i, A[0]) for i in sorted(ID, key=lambda i: -os.path.getsize(yol(i)))], 1): print(i, round(b/1e6, 1), flush=True)
