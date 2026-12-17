"""Çekim çerçevesi: oyuncular, otomatik canlılık (göz kırpma, nefes, konuşma),
kamera, replik ve efekt yerleşimi, kare akışı."""
import math
import os
import random
import re
import subprocess
import cairo
from dudak import egri, sure as ses_suresi
from karakterler import KARAKTER
from cizim import lerp

W, H = 1920, 1080
FPS = 24
KOK = os.path.dirname(os.path.abspath(__file__))
BOLUM = os.path.join(KOK, '..', os.environ.get('POFI_BOLUM', 'bolum01'))
SES = os.path.join(BOLUM, 'ses')
EFEKT = os.path.join(BOLUM, 'efekt')


def ak(t, anahtarlar):
    """Anahtar karelerle yumuşak geçiş: [(t0, v0), (t1, v1), ...].
    v sayı ya da demet olabilir."""
    if t <= anahtarlar[0][0]:
        return anahtarlar[0][1]
    for (t0, v0), (t1, v1) in zip(anahtarlar, anahtarlar[1:]):
        if t0 <= t <= t1:
            f = (t - t0) / max(1e-6, t1 - t0)
            f = f * f * (3 - 2 * f)
            if isinstance(v0, tuple):
                return tuple(lerp(a, b, f) for a, b in zip(v0, v1))
            return lerp(v0, v1, f)
    return anahtarlar[-1][1]


def zarf(t, bas, son, gir=0.15, cik=0.2):
    if t <= bas or t >= son:
        return 0.0
    a = min(1.0, (t - bas) / gir) if gir > 0 else 1.0
    b = min(1.0, (son - t) / cik) if cik > 0 else 1.0
    s = min(a, b)
    return s * s * (3 - 2 * s)


class Oyuncu:
    def __init__(self, ad, x, y, s=0.95, poz=None, tip=None, katman=0,
                 ses=None, tohum=None, sabit=None):
        self.ad = ad
        self.tip = tip or ad
        self.x, self.y, self.s = x, y, s
        self.poz = poz
        self.katman = katman
        self.ses = ses or [self.tip]
        self.sabit = sabit or {}
        rnd = random.Random(tohum if tohum is not None else hash(ad) % 1000)
        self.faz = rnd.uniform(0, 6.28)
        t, self.kirpmalar = rnd.uniform(0.4, 2.0), []
        while t < 120:
            self.kirpmalar.append(t)
            t += rnd.uniform(2.2, 4.6)

    def deger(self, v, t):
        return v(t) if callable(v) else v


class Cekim:
    def __init__(self, ad, sure, mekan, kamera=None, oyuncular=(),
                 arka=None, on=None, ust=None, solma=(0.0, 0.0),
                 mekan_onbellek=False):
        self.ad = ad
        self.sure = sure
        self.mekan = mekan
        self.kamera = kamera or (lambda t: (960, 540, 1.0))
        # z=1'de görünen dünya alanı (dikey Shorts çıktısında daralır)
        self.gorus = (W, H)
        self.oyuncular = list(oyuncular)
        self.arka = arka
        self.on = on
        self.ust = ust
        self.solma = solma
        self.replikler = []
        self.efektler = []
        self._egri = {}
        self.mekan_onbellek = mekan_onbellek
        self._mo = {}

    # ------------------------------------------------ ses
    def replik(self, kim, dosya, bas, metin=None, ses=1.0):
        yol = dosya if os.path.isabs(dosya) else os.path.join(SES, dosya)
        kimler = (kim,) if isinstance(kim, str) else tuple(kim)
        d = ses_suresi(yol)
        r = dict(kim=kimler, yol=yol, bas=bas, son=bas + d, metin=metin,
                 ses=ses)
        self.replikler.append(r)
        self._egri[yol] = egri(yol, FPS)
        return bas + d

    def efekt(self, ad, bas, ses=0.8):
        self.efektler.append(dict(yol=os.path.join(EFEKT, ad + '.mp3'),
                                  bas=bas, ses=ses))

    def agiz(self, tip, t):
        a, g = 0.0, 0.5
        for r in self.replikler:
            if tip in r['kim'] and r['bas'] <= t < r['son']:
                ac, ge = self._egri[r['yol']]
                i = int((t - r['bas']) * FPS)
                if i < len(ac):
                    a, g = max(a, float(ac[i])), float(ge[i])
        return a, g

    def konusma_zarfi(self, tip, t):
        v = 0.0
        for r in self.replikler:
            if tip in r['kim']:
                v = max(v, zarf(t, r['bas'], r['son'], 0.15, 0.25))
        return v

    # ------------------------------------------------ çizim
    def otomatik(self, o, t):
        tip = o.tip
        a, g = 0.0, 0.5
        k = 0.0
        for s in o.ses:
            aa, gg = self.agiz(s, t)
            if aa > a:
                a, g = aa, gg
            k = max(k, self.konusma_zarfi(s, t))
        kirp = 0.0
        for kt in o.kirpmalar:
            d = t - kt
            if 0 <= d < 0.16:
                kirp = math.sin(d / 0.16 * math.pi)
        f = o.faz
        p = dict(
            t=t,
            nefes=math.sin(t * 1.5 * 2 * math.pi + f) * 0.6,
            bob=-a * 5 - 1.5 * math.sin(t * 1.5 * 2 * math.pi + f),
            egim=0.015 * math.sin(t * 1.1 + f),
            bas_egim=(0.05 * math.sin(t * 6.5 + f) * k + a * 0.03
                      + 0.02 * math.sin(t * 0.9 + f)),
            agiz=a, agiz_gen=g, kirp=kirp,
        )
        p.update(o.sabit)
        if o.poz:
            for kk, v in (o.poz(t) or {}).items():
                if v is None:
                    continue
                if kk.endswith('_ek'):
                    p[kk[:-3]] = p.get(kk[:-3], 0.0) + v
                else:
                    p[kk] = v
        if p.get('kirp_yok'):
            p['kirp'] = 0.0
        return p

    def ciz(self, ctx, t):
        cx, cy, z = self.kamera(t)
        # Kamera dekorun dışına taşmasın (kenarlarda siyah boşluk kalmasın)
        z = max(z, 1.0)
        gw, gh = self.gorus
        cx = min(max(cx, gw / 2 / z), W - gw / 2 / z)
        cy = min(max(cy, gh / 2 / z), H - gh / 2 / z)
        ctx.save()
        ctx.translate(W / 2, H / 2)
        ctx.scale(z, z)
        ctx.translate(-cx, -cy)
        if self.mekan_onbellek:
            anahtar = (round(cx, 1), round(cy, 1), round(z, 4))
            if anahtar not in self._mo:
                self._mo.clear()
                s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
                c2 = cairo.Context(s)
                c2.set_matrix(ctx.get_matrix())
                self.mekan(c2, t)
                self._mo[anahtar] = s
            ctx.save()
            ctx.identity_matrix()
            ctx.set_source_surface(self._mo[anahtar], 0, 0)
            ctx.paint()
            ctx.restore()
        else:
            self.mekan(ctx, t)
        if self.arka:
            self.arka(ctx, t)
        eller = {}
        self.kafalar = {}
        for o in sorted(self.oyuncular, key=lambda o: o.katman):
            p = self.otomatik(o, t)
            if p.get('gizli'):
                continue
            el = KARAKTER[o.tip](ctx, o.deger(o.x, t), o.deger(o.y, t),
                                 o.deger(o.s, t), p)
            eller[o.ad] = {k: ctx.device_to_user(*v) for k, v in el.items()}
            self.kafalar[o.ad] = (el.get('bas'), el.get('cene'))
        if self.on:
            self.on(ctx, t, eller)
        ctx.restore()
        if self.ust:
            self.ust(ctx, t)
        a, b = self.solma
        al = 0.0
        if a > 0 and t < a:
            al = 1 - t / a
        if b > 0 and t > self.sure - b:
            al = max(al, (t - (self.sure - b)) / b)
        if al > 0:
            ctx.set_source_rgba(0, 0, 0, min(1, al))
            ctx.paint()

    # ------------------------------------------------ çıktı
    def ses_cikti(self, cikti):
        """Diyalog ve efektleri tek wav'a karıştırır (48 kHz stereo)."""
        parcalar = [(r['yol'], r['bas'], r['ses']) for r in self.replikler]
        parcalar += [(e['yol'], e['bas'], e['ses']) for e in self.efektler
                     if os.path.exists(e['yol'])]
        if not parcalar:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                            'anullsrc=r=48000:cl=stereo', '-t', str(self.sure),
                            cikti], check=True)
            return
        girdi, filtre = [], []
        for i, (y, b, v) in enumerate(parcalar):
            girdi += ['-i', y]
            ms = int(b * 1000)
            filtre.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,'
                          f'volume={v},adelay={ms}|{ms}[a{i}]')
        n = len(parcalar)
        filtre.append(''.join(f'[a{i}]' for i in range(n)) +
                      f'amix=inputs={n}:normalize=0,apad=whole_dur={self.sure}[o]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *girdi, '-filter_complex',
                        ';'.join(filtre), '-map', '[o]', '-t', f'{self.sure:.3f}',
                        '-ar', '48000', '-ac', '2', cikti], check=True)

    def video_cikti(self, cikti, w=W, h=H):
        ff = subprocess.Popen(
            ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra',
             '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
             '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', cikti],
            stdin=subprocess.PIPE)
        yuzey = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        n = int(round(self.sure * FPS))
        for i in range(n):
            ctx = cairo.Context(yuzey)
            if (w, h) != (W, H):
                ctx.translate(w / 2, h / 2)
                ctx.scale(h / H, h / H)
                ctx.translate(-W / 2, -H / 2)
            ctx.set_source_rgb(0, 0, 0)
            ctx.paint()
            self.ciz(ctx, i / FPS)
            yuzey.flush()
            ff.stdin.write(bytes(yuzey.get_data()))
        ff.stdin.close()
        ff.wait()

    def kare(self, t, cikti):
        yuzey = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(yuzey)
        self.ciz(ctx, t)
        yuzey.write_to_png(cikti)


def metin_temizle(m):
    return re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', '', m)).strip()
