"""EXR -> isilti + ton esleme + vinyet -> PNG. Kullanim: python3 post.py EXR_KLASORU PNG_KLASORU [genislik]"""
import os, OpenEXR
import cv2, sys, glob, numpy as np
from multiprocessing import Pool
A, B = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 0; FILM = sys.argv[4] if len(sys.argv) > 4 else 'yem'; os.makedirs(B, exist_ok=True)
def aces(x): return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1)
def oku(p):
    with OpenEXR.File(p) as e: return next(iter(e.channels().values())).pixels[..., 2::-1].astype(np.float32)
def go(p):
    cv2.setNumThreads(1); f = int(os.path.basename(p)[:4]); x = np.nan_to_num(oku(p))
    h, w = x.shape[:2]; hi = np.minimum(np.maximum(x-.85, 0), 6)
    bl = sum(cv2.GaussianBlur(hi, (0, 0), w*s)*k for s, k in ((.006, .35), (.02, .30), (.06, .28)))
    x = x+bl
    fade = 1. if f < 189 or f > 200 else (max(0, 1-(f-189)/5) if f < 197 else (f-196)/4)
    if FILM == 'hapsu': fade = min(1., f/6, max(0, (476-f)/3))
    if FILM == 'sonisik': fade = min(1., f/10, max(0, (799-f)/14))
    if FILM == 'kahvalti': fade = .55 if f <= 76 else 1. if f < 609 else 0.   # acilis plani sabit, kisik pozlama
    if FILM == 'corap': fade = 0. if f > 620 else 1.2 if 196 < f < 249 or 396 < f < 435 else .88 if f < 141 or 434 < f < 467 else 1. if f < 197 else .70 if f > 538 else .66   # planlar arasi parlaklik dengesi
    if FILM == 'sicacik': fade = 0. if f > 663 else 1.38 if f <= 236 else 1.30 if f <= 284 else 1.10 if f <= 424 else .74 if f <= 488 else .56 if f <= 536 else .70 if f <= 574 else .76
    if FILM == 'sicacik2': fade = 0. if f > 687 else 1. if f <= 48 else .93 if f <= 112 else 1.10 if f <= 160 else .88 if f <= 300 else 1.28 if f <= 362 else .92 if f <= 430 else .95 if f <= 478 else 1.02 if f <= 560 else 1.85 if f <= 640 else .95
    if FILM == 'sicacik3': fade = 0. if f > 657 else .92 if f <= 60 else 1.05 if f <= 108 else 1.75 if f <= 156 else 1.75-.30*(f-156)/12 if f <= 168 else 1.45 if f <= 178 else 1.42 if f <= 240 else 1.25 if f <= 304 else .84
    if FILM == 'sicacik4': fade = 0. if f > 668 else float(np.interp(f, [98, 103, 106, 109, 112], [1., .90, .80, .85, .95])) if f <= 112 else .92 if 292 < f <= 392 else 1.   # ayak kalkarken isik yumusak artar
    x = aces(x*1.05*fade); x = np.where(x <= .0031308, x*12.92, 1.055*np.power(np.maximum(x, 1e-8), 1/2.4)-.055)
    l = x.mean(-1, keepdims=True); x = l+(x-l)*1.10
    if W and W != w: x = cv2.resize(x, (W, W*16//9), interpolation=cv2.INTER_LANCZOS4); s = cv2.GaussianBlur(x, (0, 0), 1.2); x = x+(x-s)*.35; h, w = x.shape[:2]
    yy, xx = np.mgrid[-1:1:h*1j, -1:1:w*1j]; x = x*(1-.24*np.clip((xx**2*.6+yy**2)/1.5, 0, 1)**1.6)[..., None]
    x = x+np.random.default_rng(f).normal(0, .008, (h, w, 1)); cv2.imwrite(f'{B}/{f:04d}.png', (np.clip(x, 0, 1)*255+.5).astype(np.uint8))
if __name__ == '__main__':
    fs = [p for p in sorted(glob.glob(A+'/*.exr')) if not os.path.exists(f"{B}/{os.path.basename(p)[:4]}.png") or W == 0]
    with Pool(4) as q: q.map(go, fs)
