"""Ses kiti. Kullanim (ses_FILM.py):  KARE = 600; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())  ... add(...), T(kare) ...  ; bitir()     Calistir: python3 ses_FILM.py CIKTI.wav
Tum sesler kodla uretilir; kayitli efektler ses/*.mp3 load('ad') ile gelir. T(kare) -> saniye."""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = KARE/24; N = int(SR*DUR); D = '/home/user/phravo-videos/cizgi_film' if not os.path.exists('ses_kit.py') else os.getcwd(); rng = np.random.default_rng(globals().get("TOHUM", 9))
mix = np.zeros((N, 2)); wet = np.zeros((N, 2)); T = lambda f: (f-1)/24
def add(x, t, g=1., pan=0., rv=.25):
    i = np.arange(len(x))+int(t*SR); i %= N   # tasan kuyruk basa sarar: dongu kusursuz
    s = x[:, None]*g*np.array([np.cos((pan+1)*np.pi/4), np.sin((pan+1)*np.pi/4)])*1.3; np.add.at(mix, i, s); np.add.at(wet, i, s*rv)
def load(n):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/ses/{n}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
    k = np.where(np.abs(x) > .02*np.abs(x).max())[0]; x = x[max(0, k[0]-200):k[-1]+2000]; return x/np.abs(x).max()
def tt(d): return np.arange(int(d*SR))/SR
def hz(m): return 440*2**((m-69)/12)
def box(m, d=1.6): t = tt(d); f = hz(m); return (np.sin(TAU*f*t)+.35*np.sin(TAU*f*3.01*t)*np.exp(-t*9)+.15*np.sin(TAU*f*6.2*t)*np.exp(-t*20))*np.exp(-t*3.2)*np.minimum(t/.002, 1)
def pluck(m, d=.4): t = tt(d); f = hz(m); return sum(np.sin(TAU*f*k*t)/k*np.exp(-t*(7+3*k)) for k in range(1, 7))*np.minimum(t/.002, 1)
def pad(ms, d, a=.4, r=.6):
    t = tt(d); e = np.minimum(1, t/a)*np.minimum(1, (d-t)/r); return e*sum(np.sin(TAU*hz(m)*(1+q)*t+q*900)+.3*np.sin(TAU*2*hz(m)*t) for m in ms for q in (-.002, .002))/len(ms)/2
def sweep(a, b, d, p=1.): t = tt(d); f = a*(b/a)**((t/d)**p); return np.sin(TAU*np.cumsum(f)/SR)*np.minimum(t/.01, 1)*np.minimum(1, (d-t)/.05)
TAU = 2*np.pi
def piano(m, d=2.4, v=1.):
    t = tt(d); f = hz(m); return v*sum(np.sin(TAU*f*k*(1+.0004*k*k)*t)*g*np.exp(-t*(1.3+.9*k)) for k, g in ((1, 1), (2, .45), (3, .22), (4, .12), (5, .06)))*np.minimum(t/.005, 1)*np.minimum(1, (d-t)/.1)
def yay(m, d, a=.6, r=.8):   # yumusak yayli
    t = tt(d); vib = .004*np.sin(TAU*5.1*t)*np.minimum(1, t/1.); ph = TAU*np.cumsum(hz(m)*(1+vib))/SR; return sum(np.sin(ph*k*(1+q))/k**1.7 for k in range(1, 6) for q in (-.0015, .0015))*np.minimum(1, t/a)*np.minimum(1, (d-t)/r)*.4
def tik(f=2400, d=.05): t = tt(d); return (np.sin(TAU*f*t)+.5*np.sin(TAU*f*2.7*t))*np.exp(-t*90)
def pat(f=210, d=.09): t = tt(d); return np.sin(TAU*f*t)*np.exp(-t*60)+.25*rng.normal(0, 1, len(t))*np.exp(-t*110)
def hisirt(d, k=6): x = rng.normal(0, 1, int(d*SR)); return np.convolve(x, np.ones(k)/k, 'same')*np.hanning(len(x))
def gum(g=1.): t = tt(.55); return g*(np.sin(TAU*np.cumsum(120*np.exp(-t*16)+46)/SR)*np.exp(-t*8)+.35*rng.normal(0, 1, len(t))*np.exp(-t*45))
def firca(): t = tt(.07); return rng.normal(0, 1, len(t))*np.exp(-t*60)
def bas(m, d=.32): t = tt(d); return (np.sin(TAU*hz(m)*t)+.4*np.sin(TAU*2*hz(m)*t)*np.exp(-t*9))*np.exp(-t*5)*np.minimum(t/.004, 1)*np.minimum(1, (d-t)/.03)
def mel(ns, t0, dt, g, ins=pluck, pan=.15, rv=.3):
    for k, m in enumerate(ns):
        for q in (m if isinstance(m, tuple) else (m,)):
            if q: add(ins(q), t0+k*dt, g, pan*(-1)**k, rv)
def civ(t, g=.5, h=1., pan=0): x = load('cik'); x = np.interp(np.arange(0, len(x), h), np.arange(len(x)), x); add(x, t, g, pan, .2)
def steel(m, d=.9): t = tt(d); f = hz(m); return (np.sin(TAU*f*t+.6*np.sin(TAU*2*f*t)*np.exp(-t*9))+.45*np.sin(TAU*2.01*f*t)*np.exp(-t*4)+.18*np.sin(TAU*4.1*f*t)*np.exp(-t*12))*np.exp(-t*4.2)*np.minimum(t/.004, 1)*np.minimum(1, (d-t)/.05)
def uku(ns, t0, g=.2, up=False):
    for k, m in enumerate(ns[::-1] if up else ns): add(pluck(m, .5), t0+k*.012, g, .2, .2)
def vizz(a, b, d, w=9, dep=.04): t = tt(d); f = a*(b/a)**(t/d)*(1+dep*np.sin(TAU*w*t)); return np.sin(TAU*np.cumsum(f)/SR)*np.minimum(t/.02, 1)*np.minimum(1, (d-t)/.05)
def kes(x, d, fi=.02, fo=.1): x = x[:int(d*SR)].copy(); n = int(fi*SR); x[:n] *= np.linspace(0, 1, n); n = int(fo*SR); x[-n:] *= np.linspace(1, 0, n); return x
AK = dict(C=(48, 55, 60, 64, 67), G=(43, 55, 59, 62, 67), Am=(45, 52, 57, 60, 64), F=(41, 53, 57, 60, 65), Dm=(50, 53, 57, 62, 65), E=(40, 52, 56, 59, 64), Fm=(41, 53, 56, 60, 65))
def zil(f=5200, d=.16): t = tt(d); return (sum(np.sin(TAU*f*k*t) for k in (1, 1.34, 1.71))/3+.4*rng.normal(0, 1, len(t)))*np.exp(-t*38)
def damla(f=900): t = tt(.12); return np.sin(TAU*np.cumsum(f*(1+1.2*t/.12))/SR)*np.exp(-t*32)
def akor(c, t0, d, g=.1): [add(yay(m, d, .4, .5), t0, g, (m-57)/22, .45) for m in AK[c]]
def arp(c, t0, dt, n, g=.18, ins=box, o=12): [add(ins(AK[c][1:][(0, 2, 1, 3)[k % 4]]+o), t0+k*dt, g, .25*(-1)**k, .5) for k in range(n)]
def bizir(t0, d, g, p=0): add(kes(np.tile(load('titreme'), 4), d, .05, .15), t0, g, p, .1)
def ortam(n, f0, f1, g): x = load(n); d = (f1-f0)/24; x = np.tile(x, int(d*SR/len(x))+1); add(kes(x, d, .06, .06), T(f0), g, 0, .05)
EZ = [67, 72, 74, 76, 0, 74, 72, 69, 67]      # serinin ana ezgisi: sol-do-re-mi
from scipy.signal import butter, sosfilt
def alcak(x, fc): return sosfilt(butter(4, fc, 'low', fs=SR, output='sos'), x)
def ugul(d, fc=140): x = alcak(rng.normal(0, 1, int(d*SR)), fc); return x/np.abs(x).max()
def cik2(t, g=.3, h=1.7, pan=0): civ(t, g, h, pan)      # yavru tavsan: inceltilmis cikcik
def yuvarla(d): x = alcak(rng.normal(0, 1, int(d*SR)), 900); x /= np.abs(x).max(); n = np.arange(len(x))/SR; return x*(.55+.45*np.sin(TAU*9*n))*np.linspace(.2, 1, len(x))
def ye(f, n=4, g=.3, h=1.5, pan=0):
    x = load('kitir')[:int(.30*SR)]; x = np.interp(np.arange(0, len(x), h), np.arange(len(x)), x); [add(kes(x, len(x)/SR-.001, .003, .04), T(f)+k*.21, g*(1-.1*k), pan, .1) for k in range(n)]
def ritim(t0, b, prog, n, g=1.):
    for k in range(n): c = prog[(k//2) % len(prog)]; add(bas(AK[c][0], min(.3, b)), t0+k*b, .50*g); add(firca(), t0+(k+.5)*b, .20*g, .3); uku(AK[c][1:], t0+(k+.5)*b, .11*g); add(zil(), t0+k*b, .11*g, .3, .3); add(zil(), t0+(k+.5)*b, .07*g, .3, .3)

# ---- karakter sesi: anlamsiz sevimli heceler (formantli sentez)
_FM = dict(a=(800, 1250, 2700), e=(480, 1900, 2600), i=(300, 2300, 3000), o=(500, 900, 2500), u=(330, 750, 2400))
def hece(v, f0, f1, d, vib=.012, nefes=.03):
    n = tt(d); u = n/d; f = f0*(f1/f0)**u*(1+vib*np.sin(TAU*6*n)); p = TAU*np.cumsum(f)/SR; fo = _FM[v]; x = 0
    for k in range(1, 26):
        fk = k*(f0+f1)/2
        if fk > 7000: break
        g = sum(a/(1+((fk-c*1.12)/b)**2) for c, b, a in zip(fo, (130, 170, 260), (1, .6, .28)))+.03; x = x+np.sin(p*k)*g/k**.35
    x = x+nefes*rng.normal(0, 1, len(n)); x *= np.minimum(1, n/.018)*np.minimum(1, (d-n)/.05); return x/np.abs(x).max()
def konus(t0, soz, ton=300, g=.35, pan=0., hiz=.13, egim=1., rv=.15):
    """konus(T(40), 'ba-di-du?', ton=320): her hecenin unlusu okunur; ! yukselir-guclenir, ? sonda yukselir, uzun unlu (aaa) uzar. ton: temel frekans (dev 90, yetiskin 180, sevimli 320, minik 480)"""
    t = t0; H = [h for h in soz.lower().replace(' ', '-0-').split('-') if h]
    for i, h in enumerate(H):
        if h == '0': t += hiz*.6; continue
        v = [c for c in h if c in 'aeiou'] or ['a']; d = hiz*(1+.75*(len(v)-1)); u = i/max(1, len(H)-1); f = ton*(1.12-.20*u*egim)*rng.uniform(.95, 1.07); f1 = f*(1.45 if '?' in h else 1.25 if '!' in h else .92); add(hece(v[0], f, f1, d), t, g*(1.25 if '!' in h else 1), pan, rv)
        if h[0] in 'ptkcsfhz': add(hisirt(.03, 2), t-.015, g*.22, pan, .1)
        if h[0] in 'bdgpm': add(pat(ton*.6, .04), t-.01, g*.35, pan, .1)
        t += d*.92
    return t
def guldur(t0, n=5, ton=330, g=.3, pan=0.): [add(hece('i' if k % 2 else 'e', ton*(1.25-.05*k), ton*(1.05-.05*k), .085, 0, .12), t0+k*.115, g*(1-.07*k), pan, .15) for k in range(n)]
def aglat(t0, n=3, ton=330, g=.3, pan=0.): [add(hece('u', ton*1.35, ton*.85, .30, .05, .06), t0+k*.38, g, pan, .2) for k in range(n)]
def ciglik(t0, d=.8, ton=420, g=.4, pan=0.): add(hece('a', ton*1.1, ton*1.7, d, .03, .06), t0, g, pan, .25)
def pop(f=500, d=.10): t = tt(d); return np.sin(TAU*np.cumsum(f*(1+2.2*t/d))/SR)*np.exp(-t*26)*np.minimum(t/.002, 1)
def vus(d=.35, a=300, b=2200):      # hizli hareket: suzgecli hisirti
    x = rng.normal(0, 1, int(d*SR)); n = len(x); u = np.arange(n)/n; lo = alcak(x, a+200); hi = alcak(x, b); return (lo*(1-u)+hi*u)*np.sin(np.pi*u)**1.5/2
def boing(a=180, d=.5): t = tt(d); return np.sin(TAU*np.cumsum(a*(1+.9*np.exp(-t*7)*np.abs(np.sin(TAU*7*t))))/SR)*np.exp(-t*6)*np.minimum(t/.004, 1)
def sirilti(t0, n=8, ust=84, g=.12, dt=.05): [add(box(ust+(0, 4, 7, 12, 16, 19, 24, 28)[k % 8], .7), t0+k*dt, g, .4*(-1)**k, .7) for k in range(n)]      # sihir
def bitir(hedef=-14.):
    """yanki + ses duzeyi: hedef LUFS, tepe -1.5 dB alti"""
    global mix
    ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0)); mix = mix+np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
    q = int(.03*SR); mix[:q] *= np.linspace(0, 1, q)[:, None]; q = int(.25*SR); mix[-q:] *= np.linspace(1, 0, q)[:, None]; X = np.fft.rfft(mix, axis=0); fr = np.fft.rfftfreq(N, 1/SR); X *= ((1/(1+(fr/15000)**12))*(1-1/(1+(fr/32)**6)))[:, None]; mix = np.fft.irfft(X, N, axis=0); mix /= np.abs(mix).max()
    def yaz(m):
        with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1)*32767).astype('<i2').tobytes())
    g = 1.
    for _ in range(4):
        m = np.tanh(mix*g*1.1)/1.1; m = np.where(np.abs(m) > .7, np.sign(m)*(.7+.12*np.tanh((np.abs(m)-.7)/.12)), m); yaz(m); o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', sys.argv[1], '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; L = float(o.split('I:')[-1].split('LUFS')[0]); P = float(o.split('Peak:')[-1].split('dBFS')[0])
        if abs(L-hedef) < .4: break
        g *= 10**((hedef-L)/20)
    rms = [round(20*np.log10(np.sqrt((m[int(i*SR):int((i+1)*SR)]**2).mean())+1e-6)) for i in range(int(DUR))]; print(f'SES {DUR:.1f} sn, {L:.1f} LUFS, tepe {P:.1f} dBFS, saniye saniye dB: {rms}')
