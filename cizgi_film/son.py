"""EXR klasoru -> renk + isilti -> MP4 veya kontrol fotografi.
python3 son.py EXR film.py sheet CIKTI.png [sutun] [en]        : kontak foy (kare no yazili)
python3 son.py EXR film.py video CIKTI.mp4 SES.wav [crf]       : 1080x1920 24 fps son film
Film dosyasindaki  POZ = [(kare, pozlama), ...]  satiri kareler arasinda dogrusal; plan kesmesinde (112, 1.), (113, .8) gibi yaz.  DOY = 1.20 doygunluk."""
import os, sys, glob, re, ast, subprocess, numpy as np, cv2, OpenEXR
from multiprocessing import Pool
A, FL, MOD, OUT = sys.argv[1:5]; t_ = open(FL).read()
def al(ad, v): m = re.search(rf'^{ad}\s*=\s*(.+?)(?:\s+#.*)?$', t_, re.M); return ast.literal_eval(m.group(1)) if m else v
POZ, DOY = al('POZ', [(1, 1.)]), al('DOY', 1.20)
def oku(p):
    with OpenEXR.File(p) as e: return next(iter(e.channels().values())).pixels[..., 2::-1].astype(np.float32)
def renk(p, W, tane=True):
    cv2.setNumThreads(1); f = int(os.path.basename(p)[:4]); x = np.nan_to_num(oku(p)); h, w = x.shape[:2]; hi = np.minimum(np.maximum(x-.9, 0), 6); q = cv2.resize(hi, (w//4, h//4), interpolation=cv2.INTER_AREA)
    x = x+cv2.resize(sum(cv2.GaussianBlur(q, (0, 0), max(.6, w/4*s))*g for s, g in ((.006, .30), (.02, .24), (.06, .22))), (w, h)); x = x*1.05*float(np.interp(f, [a for a, _ in POZ], [b for _, b in POZ])); x = np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1)
    x = np.where(x <= .0031308, x*12.92, 1.055*np.power(np.maximum(x, 1e-8), 1/2.4)-.055); l = x.mean(-1, keepdims=True); x = l+(x-l)*DOY
    if W != w: x = cv2.resize(x.astype(np.float32), (W, W*16//9), interpolation=cv2.INTER_LANCZOS4 if W > w else cv2.INTER_AREA); h, w = x.shape[:2]; x = x+(x-cv2.GaussianBlur(x, (0, 0), 1.3))*.45 if W > 600 else x
    yy, xx = np.mgrid[-1:1:h*1j, -1:1:w*1j]; x = x*(1-.20*np.clip((xx**2*.6+yy**2)/1.5, 0, 1)**1.6)[..., None]
    if tane: x = x+np.random.default_rng(f).normal(0, .006, (h, w, 1))
    return (np.clip(x, 0, 1)*255+.5).astype(np.uint8)
def foy(a):
    x = renk(a[0], a[1], False); cv2.putText(x, os.path.basename(a[0])[:4].lstrip('0'), (6, 24), 0, .7, (0, 0, 0), 4); cv2.putText(x, os.path.basename(a[0])[:4].lstrip('0'), (6, 24), 0, .7, (0, 255, 255), 2); return x
def tam(p): return renk(p, 1080)
if __name__ == '__main__':
    F = sorted(p for p in glob.glob(A+'/*.exr') if 'gecici' not in p)
    if MOD == 'sheet':
        c = int(sys.argv[5]) if len(sys.argv) > 5 else 6; W = int(sys.argv[6]) if len(sys.argv) > 6 else 270
        with Pool(3) as q: I = q.map(foy, [(p, W) for p in F])
        while len(I) % c: I.append(I[0]*0)
        cv2.imwrite(OUT, np.vstack([np.hstack(I[i:i+c]) for i in range(0, len(I), c)]))
    else:
        n = int(os.path.basename(F[-1])[:4]); assert len(F) == n, f'eksik kare: {n-len(F)}'; crf = sys.argv[6] if len(sys.argv) > 6 else '20'
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '24', '-i', '-', '-i', sys.argv[5], '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
        with Pool(4) as q: [ff.stdin.write(x.tobytes()) for x in q.imap(tam, F, 4)]
        ff.stdin.close(); sys.exit(ff.wait())
