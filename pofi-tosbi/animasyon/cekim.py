"""Çekim çerçevesi: replikleri yerleştirir, kareleri çizip ffmpeg'e akıtır."""
import math
import os
import subprocess
import tempfile
import cairo
from dudak import egri, sure

W, H = 1920, 1080


class Replik:
    def __init__(self, karakter, ses, bas):
        self.karakter = karakter
        self.ses = ses
        self.bas = bas
        self.sure = sure(ses)
        self.son = bas + self.sure


class Cekim:
    def __init__(self, ad, sure_sn, fps=24):
        self.ad = ad
        self.sure = sure_sn
        self.fps = fps
        self.replikler = []
        self._egriler = {}

    def replik(self, karakter, ses, bas):
        r = Replik(karakter, ses, bas)
        self.replikler.append(r)
        self._egriler[id(r)] = egri(ses, self.fps)
        return r

    def agiz(self, karakter, t):
        """t anında karakterin ağız açıklığı ve genişliği."""
        for r in self.replikler:
            if r.karakter == karakter and r.bas <= t < r.son:
                acik, gen = self._egriler[id(r)]
                i = int((t - r.bas) * self.fps)
                if i < len(acik):
                    return float(acik[i]), float(gen[i])
        return 0.0, 0.5

    def konusuyor(self, karakter, t):
        return any(r.karakter == karakter and r.bas <= t < r.son
                   for r in self.replikler)

    def ses_karisimi(self, cikti):
        girdiler, filtre = [], []
        for i, r in enumerate(self.replikler):
            girdiler += ['-i', r.ses]
            ms = int(r.bas * 1000)
            filtre.append(f'[{i}:a]aresample=48000,adelay={ms}|{ms}[a{i}]')
        n = len(self.replikler)
        karis = ''.join(f'[a{i}]' for i in range(n))
        filtre.append(f'{karis}amix=inputs={n}:normalize=0,'
                      f'apad=whole_dur={self.sure}[out]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *girdiler,
                        '-filter_complex', ';'.join(filtre), '-map', '[out]',
                        '-t', str(self.sure), '-ac', '2', cikti], check=True)

    def isle(self, ciz, cikti):
        """ciz(ctx, t) her kareyi çizer. Sonuç: sesli mp4."""
        os.makedirs(os.path.dirname(cikti) or '.', exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            wav = os.path.join(tmp, 'ses.wav')
            self.ses_karisimi(wav)
            ff = subprocess.Popen(
                ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo',
                 '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(self.fps),
                 '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium',
                 '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
                 '-b:a', '192k', '-shortest', '-movflags', '+faststart',
                 cikti], stdin=subprocess.PIPE)
            yuzey = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            n = int(round(self.sure * self.fps))
            for i in range(n):
                ctx = cairo.Context(yuzey)
                ciz(ctx, i / self.fps)
                yuzey.flush()
                ff.stdin.write(bytes(yuzey.get_data()))
            ff.stdin.close()
            ff.wait()
        return cikti


# ---------------------------------------------------------------- yardımcılar

def zarf(t, bas, son, gir=0.15, cik=0.2):
    """bas..son arasında 1, kenarlarda yumuşak geçişli 0..1 eğrisi."""
    if t <= bas or t >= son:
        return 0.0
    a = min(1.0, (t - bas) / gir) if gir > 0 else 1.0
    b = min(1.0, (son - t) / cik) if cik > 0 else 1.0
    s = min(a, b)
    return s * s * (3 - 2 * s)


def kirpma(t, anlar, sure=0.16):
    """Göz kırpma: verilen anlarda kısa kapanma."""
    for a in anlar:
        d = t - a
        if 0 <= d < sure:
            return math.sin(d / sure * math.pi)
    return 0.0
