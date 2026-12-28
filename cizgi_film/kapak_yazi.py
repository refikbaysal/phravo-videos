"""Kapak renk + yazi. Kullanim: python3 kapak_yazi.py EXR_KLASORU CIKTI_KLASORU [genislik]   (her kapak: yazili ve yazisiz)"""
import sys, os, glob, math, numpy as np, cv2, OpenEXR
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A, B = sys.argv[1:3]; D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(B, exist_ok=True)
# film: pozlama, doygunluk, yazi rengi(ust, alt), kontur, satirlar, yatay(x, y, boy, aci), dikey(x, y, boy, aci)  -- x,y yazinin ortasi, boy = kisa kenara oran
T = dict(
 yem=(1.12, 1.16, '#fff36b', '#ff9d1e', '#2a0a4a', ['YEM', 'MİYİM?'], (.735, .64, .180, -5), (.5, .125, .165, -4)),
 hapsu=(1.08, 1.16, '#ffffff', '#8fe9ff', '#2b0a5e', ['HAPŞUU!'], (.715, .50, .205, -7), (.5, .110, .180, -5)),
 son_isik=(1.28, 1.14, '#fff6a8', '#ffc21f', '#0a1040', ['SAKIN', 'SÖNME!'], (.180, .24, .150, -6), (.5, .125, .180, -4)),
 kahvalti=(.98, 1.20, '#ffffff', '#ffe04a', '#a3160f', ['YEME', 'BENİ!'], (.172, .27, .150, -6), (.5, .125, .190, -4)),
 tek_corap=(.86, 1.22, '#fff36b', '#ffa51e', '#3a0a6e', ['GİTMEE!'], (.300, .84, .180, -5), (.46, .105, .165, -5)),
 sicacik=(1.35, 1.18, '#ffffff', '#9fe4ff', '#0a2a6b', ['ÜŞÜDÜM!'], (.715, .185, .175, -4), (.5, .105, .165, -4)),
 sicacik2=(1.30, 1.16, '#fff6a8', '#ffb01f', '#0c1c5a', ['EV', 'YÜRÜYOR!'], (.235, .23, .140, -5), (.5, .110, .150, -3)),
 sicacik3=(1.25, 1.16, '#ffb347', '#ff6a12', '#ffffff', ['HIRSIZ', 'VAR!'], (.820, .24, .155, 5), (.5, .115, .175, -4)),
 sicacik4=(.90, 1.24, '#fff36b', '#ffa51e', '#1d2470', ['KİM', 'BU?'], (.880, .235, .165, 5), (.5, .115, .185, -4)))
def oku(p):
    with OpenEXR.File(p) as e: return next(iter(e.channels().values())).pixels[..., 2::-1].astype(np.float32)
def renk(x, poz, doy):
    x = np.nan_to_num(x); h, w = x.shape[:2]; k = min(h, w)/1080; hi = np.minimum(np.maximum(x-.9, 0), 6); x = x+sum(cv2.GaussianBlur(hi, (0, 0), s*k)*g for s, g in ((8, .30), (26, .24), (70, .20)))
    x = x*1.05*poz; x = np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1); x = np.where(x <= .0031308, x*12.92, 1.055*np.power(np.maximum(x, 1e-8), 1/2.4)-.055)
    l = x.mean(-1, keepdims=True); x = l+(x-l)*doy; x = np.clip(x, 0, 1); x = x+.10*(x-.5)*(1-np.abs(2*x-1))*2          # hafif karsitlik
    yy, xx = np.mgrid[-1:1:h*1j, -1:1:w*1j]; return np.clip(x*(1-.22*np.clip((xx**2+yy**2)/2, 0, 1)**1.5)[..., None], 0, 1)
hx = lambda s: np.array([int(s[i:i+2], 16) for i in (1, 3, 5)], float)
def yazi(im, ust, alt, kon, sat, yer):
    W, H = im.size; x, y, boy, aci = yer; px = int(boy*min(W, H)); f = ImageFont.truetype(D+'/kapak/TitanOne.ttf', px); k = max(2, int(px*.085)); lh = int(px*.98); G = [f.getbbox(s) for s in sat]; tw = max(g[2]-g[0] for g in G)+6*k; th = lh*len(sat)+int(px*.30)+6*k
    ham = sat; sat = [s.replace('İ', 'I') for s in sat]; G = [f.getbbox(s) for s in sat]; ust_ = int(px*.10); lh = int(px*(1.10 if any('İ' in s for s in ham[1:]) else .98)); th = lh*len(sat)+int(px*.42)+6*k
    m = Image.new('L', (tw, th), 0); d = ImageDraw.Draw(m); mk = Image.new('L', (tw, th), 0); dk = ImageDraw.Draw(mk)
    for i, (s, g) in enumerate(zip(sat, G)):
        p = ((tw-(g[2]-g[0]))//2-g[0], 3*k+ust_+i*lh); d.text(p, s, 255, f); dk.text(p, s, 255, f, stroke_width=k)
        for q, ch in enumerate(ham[i]):      # fontta I noktasi yok: kendimiz koyariz
            if ch == 'İ': cx = p[0]+f.getlength(s[:q])+f.getlength('I')/2+px*.01; gb = f.getbbox('I'); r_ = px*.088; cy = p[1]+gb[1]-r_*1.02; d.ellipse((cx-r_*1.15, cy-r_, cx+r_*1.15, cy+r_), 255); dk.ellipse((cx-r_*1.15-k, cy-r_-k, cx+r_*1.15+k, cy+r_+k), 255)
    M, K = np.array(m)/255., np.array(mk)/255.; t = np.zeros((th, 1, 1))
    for i in range(len(sat)): a = 3*k+ust_+i*lh; b = a+int(px*1.05); t[a:b, 0, 0] = np.linspace(0, 1, b-a)[:max(0, th-a)] if b <= th else np.linspace(0, 1, b-a)[:th-a]
    C = hx(ust)*(1-t)+hx(alt)*t; C = np.broadcast_to(C, (th, tw, 3)); der = int(px*.055); E = K.copy()
    for j in range(1, der+1): E = np.maximum(E, np.roll(K, j, 0))       # asagi dogru kalinlik
    kc = hx(kon); rgb = np.where(M[..., None] > 0, C*M[..., None]+kc*(1-M[..., None]), np.where(K[..., None] > .5, kc, kc*.78)); L = Image.fromarray(np.dstack([rgb, E*255]).clip(0, 255).astype(np.uint8), 'RGBA').rotate(-aci if False else -aci, expand=True, resample=Image.BICUBIC)
    pos = (int(x*W-L.width/2), int(y*H-L.height/2)); s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 255), (pos[0], pos[1]+int(px*.06)), L.split()[3].point(lambda v: int(v*.45))); im = im.convert('RGBA'); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(px*.05))); im.alpha_composite(L, (max(0, pos[0]), max(0, pos[1]))) if min(pos) >= 0 else im.paste(L, pos, L)
    if pos[0] < 0 or pos[1] < 0 or pos[0]+L.width > W or pos[1]+L.height > H: print('  kenara yakin:', sat, pos, L.size, (W, H))
    return im.convert('RGB')
for ad, (poz, doy, ust, alt, kon, sat, Y, V) in T.items():
    for y, yer in (('y', Y), ('d', V)):
        p = f'{A}/{ad}_{y}.exr'
        if not os.path.exists(p): continue
        im = Image.fromarray((renk(oku(p), poz, doy)[..., ::-1]*255+.5).astype(np.uint8)); n = f"{B}/{ad}_{'yatay' if y == 'y' else 'dikey'}"
        im.save(n+'_yazisiz.jpg', quality=93, subsampling=0); yazi(im, ust, alt, kon, sat, yer).save(n+'.jpg', quality=93, subsampling=0)
