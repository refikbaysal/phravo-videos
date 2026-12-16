"""Sesten ağız hareketi: her kare için açıklık (0..1) ve genişlik (0..1)."""
import subprocess
import numpy as np

SR = 22050


def ses_oku(yol):
    ham = subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-ac', '1',
                          '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(ham, dtype=np.float32)


def sure(yol):
    return len(ses_oku(yol)) / SR


def egri(yol, fps):
    """(acik, gen) dizileri; replik başından itibaren kare kare."""
    x = ses_oku(yol)
    n = int(np.ceil(len(x) / SR * fps))
    pencere = int(SR / fps)
    rms, zcr = [], []
    for i in range(n):
        a = max(0, int(i * SR / fps) - pencere // 2)
        s = x[a:a + pencere * 2]
        if len(s) == 0:
            rms.append(0.0)
            zcr.append(0.0)
            continue
        rms.append(float(np.sqrt(np.mean(s ** 2))))
        zcr.append(float(np.mean(np.abs(np.diff(np.sign(s)))) / 2))
    rms = np.array(rms)
    tavan = np.percentile(rms[rms > 0], 92) if np.any(rms > 0) else 1
    hedef = np.clip((rms / tavan - 0.10) / 0.75, 0, 1)
    # hızlı açılma, yumuşak kapanma
    acik = np.zeros(n)
    for i in range(n):
        onceki = acik[i - 1] if i else 0
        acik[i] = hedef[i] if hedef[i] > onceki else onceki * 0.45 + hedef[i] * 0.55
    # çizgi film hissi için hafif basamaklama
    acik = np.round(acik * 5) / 5
    zcr = np.array(zcr)
    gen = np.clip((zcr - 0.03) / 0.12, 0, 1)
    return acik, gen
