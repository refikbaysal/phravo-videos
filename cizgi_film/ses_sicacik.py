"""SICACIK filminin muzik ve efekt karisimi. Kullanim: python3 ses_sicacik.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 666/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(9)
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
# ortam: ruzgar ve ates
ortam('ruzgar', 1, 285, .26); add(kes(load('ruzgar'), 48/24, .05, .1), T(237), .42); ortam('ates', 285, 425, .50); ortam('ates', 201, 237, .10); ortam('ates', 425, 489, .13); ortam('ates', 537, 664, .16)
# ANA EZGI: sol-do-re-mi | re-do-la-sol
EZ = [67, 72, 74, 76, 0, 74, 72, 69, 67]
# 1) kar, dil
b = .29; mel([79, 84, 86, 88, 0, 86, 84, 81, 79, 0, 81, 84], T(1), b, .24, box, .2, .6)
for k, c in enumerate(('C', 'F', 'C')): akor(c, T(1)+k*4*b, 4*b+.3, .055); add(bas(AK[c][0], .5), T(1)+k*4*b, .3)
for k in range(24): add(zil(), T(1)+k*b/2, .055 if k % 2 else .10, .3, .3)
for k in range(5): add(sweep(1500-90*k, 1300-90*k, .12), T(16)+k*.33, .035, .4*(-1)**k, .5)
add(vizz(420, 760, .40, 7, .03), T(45), .12, 0, .3); add(damla(1100), T(65), .6, 0, .3); add(load('gulp'), T(67), .35); add(vizz(620, 820, .35, 6, .03), T(70), .15); [add(box(m), T(66)+k*.07, .16, .2, .6) for k, m in enumerate((91, 96, 100))]
# 2) kus konar, donar
add(sweep(2300, 700, .55), T(86), .13, .5, .3); civ(T(88), .35, 1.05, .4)
for k in range(8): add(hisirt(.07), T(86)+k*.075, .30, .4)
add(pat(330, .1), T(100), .7, -.1); add(vizz(300, 620, .22, 9, .03), T(101), .13); bizir(T(104), 25/24, .50, -.15)
for k in range(9): add(zil(6400+300*k, .3), T(112)+k*.075, .10, -.3+.06*k, .6)
add(load('catirt'), T(129), .45, -.1, .4); add(tik(3100, .1), T(130), .30, -.1, .6); add(vizz(520, 300, .42, 8, .05), T(134), .16); akor('Am', T(118), 1.5, .07); add(piano(57, 1.6), T(130), .22)
# 3) atki
mel([64, 0, 69, 71, 72, 0, 71, 69], T(147), .27, .22, piano, .1, .5); akor('Am', T(147), 1.3, .07); akor('F', T(173), 1.4, .07); add(hisirt(.45), T(157), .30); add(hisirt(.35), T(165), .28, .2); add(sweep(500, 1100, .16), T(164), .14); bizir(T(166), 1.0, .25)
add(vizz(480, 880, .30, 7, .03), T(181), .16, .2); [add(box(m), T(184)+k*.09, .18, .3, .6) for k, m in enumerate((84, 88, 91))]
# 4) uzakta ates: karar ve zip
akor('F', T(201), .9, .10); akor('G', T(221), .8, .10); add(piano(65), T(201), .3); add(piano(69), T(201), .3); add(sweep(260, 180, .2), T(206), .14)
for k in range(3): add(sweep(240+50*k, 640+80*k, .16), T(212+8*k), .18); add(gum(.6), T(220+8*k), .50); add(hisirt(.12, 3), T(220+8*k), .4)
# 5) tipi, kosu
for k in range(13):
    m = (45, 45, 52, 45, 48, 45, 52, 55, 50, 50, 55, 56, 56)[k]; add(bas(m, .2), T(237)+k*.15, .50); add(firca(), T(237)+k*.15+.075, .20, .3); add(pluck(m+12, .2), T(237)+k*.15, .16, -.2)
mel([69, 72, 76, 74, 72, 74, 76, 80], T(237), .235, .20, lambda m: yay(m, .30, .03, .08), 0, .4)
for k in range(5): add(sweep(300, 620, .13), T(237+9*k), .10, .2); add(hisirt(.13, 3), T(245+9*k), .38)
# 6) ates basi: isinma ve erime
t0 = T(285); b = .40; [akor(c, t0+k*4*b/2, 1.1, .075) for k, c in enumerate(('C', 'G', 'Am', 'F'))]; [arp(c, t0+k*2*b, b/2, 4, .13, pluck, 0) for k, c in enumerate(('C', 'G', 'Am', 'F'))]; mel([72, 74, 76, 79, 76, 74, 72, 74], t0, b, .32, piano, .1, .5)
add(pat(280, .1), T(294), .5, .1); bizir(T(296), .9, .26, .1); add(tik(2600, .08), T(312), .25, .1); add(damla(1300), T(313), .4, .1)
for f in (327, 330, 333): add(hisirt(.1), T(f), .4, .1)
add(kes(load('civciv'), 1.5, .02, .2), T(334), .60, .15, .2); [add(damla(f_), T(f), g_, -.3, .4) for f, f_, g_ in ((304, 700, .25), (315, 820, .28), (324, 640, .3), (332, 900, .32), (338, 740, .34), (343, 860, .36), (348, 680, .38), (353, 920, .4), (357, 780, .42), (361, 700, .44))]
# 7) fark eder; veda
[add(damla(f_), T(f), .30, -.3, .4) for f, f_ in ((366, 760), (371, 660), (375, 840), (381, 700), (387, 620), (393, 760), (399, 640), (406, 560))]
add(sweep(900, 600, .2), T(380), .12, .2); civ(T(383), .5, .9, .2); civ(T(393), .5, 1.1, .2); civ(T(399), .45, 1.2, .2); civ(T(406), .5, 1.28, .2)
add(vizz(380, 470, .45, 6, .03), T(387), .12, -.2, .3); add(vizz(470, 300, .60, 6, .03), T(402), .10, -.2, .4); mel([76, 74, 72, 69], T(364), .55, .34, piano, 0, .6); akor('Am', T(363), 1.3, .08); akor('Fm', T(391), 1.6, .09)
add(piano(67, 3.), T(417), .22, 0, .7)
# 8) sabah, su birikintisi
mel([67, 0, 72, 0, 74, 76], T(430), .36, .28, box, 0, .7); add(yay(60, 2.2, .7, .7), T(430), .08, -.2, .5); add(yay(64, 2.2, .7, .7), T(430), .07, .2, .5); civ(T(441), .22, 1.35, .1); add(damla(1250), T(466), .6, .1, .6); add(hisirt(1.1, 12)*2, T(467), .30, 0, .4)
[add(box(m), T(468)+k*.085, .10+.01*k, .3*(-1)**k, .6) for k, m in enumerate((72, 74, 76, 79, 81, 84, 86, 88, 91, 93))]; add(sweep(250, 900, .85), T(468), .07, 0, .5)
# 9) bulut: goz kirpar
t0 = T(489); akor('F', t0, 1.1, .11); akor('G', t0+1., 1.1, .11); [add(box(m), t0+k*.055, .20, .3*(-1)**k, .6) for k, m in enumerate((77, 81, 84, 89))]; add(sweep(300, 760, .25), T(491), .18, 0, .3); add(hisirt(.4, 8)*1.6, T(489), .4)
add(tik(2100, .1), T(516), .42, .2, .6); add(box(96), T(516), .25, .2, .7); [add(zil(5600, .25), T(518)+k*.09, .08, .4*(-1)**k, .6) for k in range(8)]
# 10) kar firtinasi: yeniden yapim
add(kes(load('civciv'), .55, .01, .1), T(537), .5, .1); x = load('girdapkar'); add(kes(x, min(len(x)/SR, 1.45), .03, .12), T(546), .85, 0, .2)
for k in range(12): add(bas(43 if k < 6 else 44, .16), T(546)+k*.097, .30+.02*k); add(firca(), T(546)+k*.097, .10+.015*k)
[add(box(m), T(548)+k*.072, .14, .5*(-1)**k, .4) for k, m in enumerate((67, 71, 74, 79, 83, 86, 91, 86, 91, 95, 98, 103, 107))]
# 11) ta-daa: her yeri yanlis
add(gum(1.), T(575), .7); [add(piano(m, 1.6), T(575), .20, (m-66)/20, .5) for m in (48, 60, 64, 67, 72, 76)]; add(zil(4200, .5), T(575), .25, .2, .5); add(kes(load('civciv'), .7, .02, .1), T(578), .45, .3)
add(vizz(500, 700, .16, 8, .03), T(587), .14); add(vizz(640, 330, .42, 9, .06), T(595), .19); [add(pluck(m, .3), T(596)+k*.16, .28, 0, .2) for k, m in enumerate((64, 63, 62))]
add(vizz(420, 900, .28, 7, .03), T(608), .18); t0 = T(608); b = .20; mel([67, 72, 74, 76, 74, 72], t0, b, .28, box, .2, .4); [add(bas(m), t0+k*2*b, .42) for k, m in enumerate((48, 43, 48))]; [add(zil(), t0+k*b, .10, .3) for k in range(6)]; add(load('giggle')[:int(.7*SR)], T(609), .20, .3, .2)
for k, f in enumerate((614, 621, 628, 636)): add(gum(.8), T(f), .55, .5-.1*k, .2); add(hisirt(.12, 3), T(f), .35, .4)   # ayinin adimlari
civ(T(625), .6, .95, .2); civ(T(630), .5, 1.05, .2)
for k in range(7): bizir(T(628)+k*.05, 34/24-k*.05, .20, -.1+.16*k)
add(kes(load('ayi'), 1.3, .03, .1), T(632), .75, .3, .2); add(vizz(300, 560, .22, 12, .04), T(636), .16, -.3)
for k, m in enumerate((60, 59, 58, 57)): add(pluck(m, .4), T(638)+k*.20, .26, -.1, .3)
add(tik(1300, .07), T(655), .45, -.3, .3); add(pat(300, .08), T(661), .5, -.3, .2); add(pluck(55, .3), T(661), .3)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.02*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .64/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
