"""SICACIK 3 filminin muzik ve efekt karisimi. Kullanim: python3 ses_sicacik3.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 660/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(9)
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
ortam('ruzgar', 1, 108, .18); ortam('ruzgar', 305, 616, .12); ortam('ruzgar', 616, 657, .26)
# 1) kovalamaca
t0 = T(1); b = 5.5/24
for k in range(11): add(bas((45, 45, 48, 45, 50, 45, 51, 50, 48, 47, 45)[k], .2), t0+k*b, .55); add(bas((57, 57, 60, 57, 62, 57, 63, 62, 60, 59, 57)[k], .14), t0+(k+.5)*b, .22); add(firca(), t0+(k+.5)*b, .24, .3); add(zil(), t0+k*b, .12, .3, .3); add(zil(), t0+(k+.5)*b, .08, .3, .3)
mel([69, 72, 76, 72, 75, 72, 69, 0, 71, 74, 77, 74, 76, 74, 71, 0, 72, 76, 81, 80], t0, b/2, .27, pluck, .1, .3); mel([81, 84, 88, 84, 87, 84, 81, 0, 83, 86, 89, 86, 88, 86, 83, 0, 84, 88, 93, 92], t0, b/2, .13, box, -.2, .4)
for k in range(6): add(gum(1.), T(1+11*k), .75, .1, .15); add(hisirt(.13, 3), T(1+11*k), .35, .1)
for k in range(6): add(sweep(320, 820, .15), T(2+10*k), .13, -.1); add(pat(260, .08), T(11+10*k), .38, -.1); add(hisirt(.08, 3), T(11+10*k), .28)
for k in range(4): civ(T(6+14*k), .32, .85+.05*k, .2)
for k in range(3): add(vizz(700, 430, .26, 12, .06), T(12+17*k), .11, 0, .4)
add(tik(1500, .07), T(24), .25)
# 2) delik
for k in range(2): add(sweep(320, 820, .15), T(61+5*k), .13, .3-.2*k); add(pat(260, .08), T(66+5*k), .4, .2)
add(sweep(1500, 220, .34), T(71), .24, 0, .5); add(gum(.7), T(77), .55); add(hisirt(.2, 4), T(74), .4)
for f in (65, 71, 76): add(gum(.9), T(f), .55, .4)
add(hisirt(.36, 5), T(76), .55, .2); add(gum(1.3), T(81), 1., .1, .2); add(vizz(300, 170, .4, 14, .08), T(82), .16)
add(sweep(400, 1050, .2), T(82), .16, -.1); add(pat(300, .09), T(90), .5, -.3); add(sweep(600, 1300, .18), T(84), .12, .1); add(pat(360, .07), T(93), .35, -.1)
add(pluck(64, .3), T(92), .30, -.2); add(pluck(68, .3), T(95), .30, .1); add(tik(1700, .08), T(98), .3); civ(T(95), .4, 1.05)
add(sweep(420, 1100, .16), T(99), .17, -.1); add(sweep(1100, 260, .22), T(103), .18, 0, .5); add(sweep(560, 1300, .14), T(101), .13); add(sweep(1300, 320, .2), T(105), .15, 0, .5); civ(T(102), .4, 1.1)
# 3) karanlik, gozler, sonra isik
add(ugul(2.6)*np.linspace(1, .15, int(2.6*SR)), T(109), .30); [add(damla(700+130*(i % 3)), T(111)+i*.55, .22, .5*(-1)**i, .8) for i in range(6)]; add(yay(45, 2.2, .5, .5), T(110), .10); add(yay(51, 1.4, .5, .4), T(126), .07)
for k in range(4): add(pat(210+20*k, .08), T(111+4*k), .30, -.4+.1*k, .5)
for i, f in enumerate((124, 128, 131, 133, 136, 138, 140)): add(tik(1300+140*i, .06), T(f), .30, -.2+.12*i, .6); add(box(75+i, .5), T(f), .13, -.2+.12*i, .7)
for i, f in enumerate((131, 137, 142)): cik2(T(f)+.1, .12, 1.9, .3)
add(vizz(500, 1050, .30, 11, .07), T(138), .22, -.3); civ(T(139), .5, .9, -.2); bizir(T(141), 18/24, .20, -.3); [add(pluck(m, .25), T(143)+k*.10, .2, 0, .4) for k, m in enumerate((52, 51, 52, 51, 52, 51))]
add(sweep(300, 900, .5), T(157), .06, .4); [akor(c, T(159)+k*.4, 1., .11) for k, c in enumerate(('F', 'C'))]; [add(box(m), T(161)+k*.08, .18, .3*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84))]; cik2(T(168), .30, 1.8, .2); cik2(T(171), .28, 2.0, .4); cik2(T(175), .26, 1.7, .1)
# 4) anne ve yavrular: ezginin huzunlu hali
mel([64, 69, 71, 72, 0, 71, 69, 65, 64], T(181), .27, .32, piano, .0, .6); akor('Am', T(180), 1.2, .11); akor('F', T(208), 1.2, .11); add(yay(57, 2.4, .5, .6), T(180), .08, -.2, .5)
for i, f in enumerate((186, 194, 201, 212, 222, 231)): cik2(T(f), .24, 1.6+.12*(i % 3), .5*(-1)**i)
add(vizz(560, 420, .35, 6, .04), T(208), .13, .1, .4); add(vizz(480, 620, .3, 6, .04), T(228), .12, .1, .4); bizir(T(190), .8, .08, .2)
# 5) "sizin olsun"
[akor(c, T(241)+k*.88, 1.1, .11) for k, c in enumerate(('F', 'G', 'C'))]; add(tik(1900, .06), T(255), .25, -.3); mel([67, 72, 74, 76], T(258), .20, .30, piano, .1, .6); add(sweep(400, 700, .2), T(267), .12); add(pat(420, .08), T(274), .35)
for i in range(5): ye(276+i+(i % 3), 5, .30, 1.35+.12*i, -.5+.25*i)
[add(box(m), T(274)+k*.09, .20, .3*(-1)**k, .6) for k, m in enumerate((79, 84, 86, 88, 91))]; mel([79, 84, 86, 88, 0, 86, 84], T(281), .15, .22, box, .1, .5)
add(sweep(420, 1500, .13), T(285), .30, -.2); add(tik(1300, .1), T(287), .5, -.2); cik2(T(290), .42, 1.6, -.2); cik2(T(296), .34, 1.8, -.2); add(vizz(480, 760, .3, 8, .03), T(291), .13, -.2)
# 6) kartoplari
ritim(T(305), 7.0/24, ('C', 'F', 'G', 'C'), 9); mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 69, 72, 74, 76, 79, 0], T(305), 3.5/24, .28, steel, -.1, .35)
for i, (h, d) in enumerate(((319, -1), (331, 1), (344, -1), (354, 1))):
    add(yuvarla(.75), T(max(305, h-18)), .26, .5*d); add(gum(1.1), T(h), .8, .2*d, .2); add(hisirt(.16, 3), T(h), .5, .2*d); add(sweep(260*1.18**i, 620*1.18**i, .22), T(h), .24); add(box(72+(0, 4, 7, 12)[i]), T(h)+.1, .30, 0, .5); cik2(T(h+3), .28, 1.6+.1*i, .5*d)
# 7) burun denemeleri
for i, f in enumerate((370, 384, 398, 412)): add(sweep(500, 1400, .09), T(f-1), .24); add(tik(1100+150*i, .1), T(f), .6, 0, .3); add(sweep(900, 260, .2), T(f+10), .15) if i < 3 else None; [add(bas(m, .2), T(f)+k*.14, .42) for k, m in enumerate((48, 43))]; add(firca(), T(f)+.07, .2)
[add(pluck(m, .3), T(371)+k*.13, .28) for k, m in enumerate((60, 57, 53))]; add(gum(.8), T(381), .5)
[add(box(m), T(385)+k*.05, .18, .2, .5) for k, m in enumerate((84, 88, 91))]; add(vizz(120, 118, .4, 50, .02), T(385), .08); add(kes(load('cam'), .3, .005, .1), T(396), .14)
[add(zil(3800+500*k, .4), T(399)+k*.12, .22, .2, .5) for k in range(3)]; add(tik(2600, .1), T(409), .3)
cik2(T(413), .42, 1.6); cik2(T(417), .40, 1.8); add(load('giggle')[:int(.35*SR)], T(414), .22, 0, .3); add(sweep(600, 1200, .14), T(421), .14)
[add(vizz(hz(m), hz(m)*.97, .26, 6, .02), T(423)+k*.19, .14, 0, .4) for k, m in enumerate((58, 57, 54))]
# 8) aranan burun
for k in range(8): add(hisirt(.05, 3), T(433)+k*.055, .18+.02*k, .5-.05*k)
civ(T(435), .5, 1.05, .3); add(sweep(700, 1500, .3), T(434), .10, .3); add(pat(420, .1), T(444), .65); add(tik(1500, .1), T(444), .5); add(sweep(300, 700, .12), T(444), .18); add(tik(1900, .06), T(450), .25); add(tik(1900, .06), T(453), .25); civ(T(449), .55, 1.1)
[add(box(m), T(453)+k*.06, .22, .3*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84, 88, 91))]; [akor(c, T(455)+k*.75, 1., .12) for k, c in enumerate(('C', 'F'))]; mel([79, 84, 86, 88, 0, 86, 84], T(458), .19, .30, piano, .1, .6); add(vizz(480, 900, .3, 8, .03), T(456), .15); add(kes(load('mirilti'), 1.2, .1, .3), T(461), .26); cik2(T(456), .3, 1.7, -.5); cik2(T(460), .3, 1.6, .5)
# 9) hep birlikte... ve kamera yukselir
t0 = T(491); b = 6./24; ritim(t0, b, ('C', 'F', 'G', 'C'), 14); mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 69, 72, 74, 76, 74, 71, 72, 0, 79, 0, 84], t0, b/2, .30, steel, -.1, .35); mel([79, 84, 86, 88, 0, 86, 84, 81, 79, 0, 81, 84, 86, 88, 86, 83, 84, 0, 91, 0, 96], t0, b/2, .20, box, .2, .4)
for k in range(5): add(gum(.8), t0+k*.5, .45); cik2(t0+.2+k*.45, .24, 1.6+.1*(k % 3), .5*(-1)**k)
for k in range(9): add(pat(300, .06), T(491+6*k), .25, .4*(-1)**k)
for m, d_ in ((48, 3.), (55, 2.9), (60, 2.8), (64, 2.7), (67, 2.6)): add(yay(m, d_, 1.2, .35), T(541), .085, (m-58)/20, .5)
[add(box(m), T(550)+k*.22, .13*(1-.07*k), .3*(-1)**k, .8) for k, m in enumerate((79, 84, 86, 88, 91, 88, 86, 84, 79))]; add(sweep(180, 420, 2.2), T(548), .04); [add(yay(m, 1.1, .5, .15), T(590), .07, 0, .5) for m in (50, 56, 62, 68)]
# DEV ADIM
add(load('dev')[:int(1.05*SR)], T(616), 1.3, 0, .2); add(gum(1.6), T(616), 1.3, 0, .3); add(load('gumbur')[:int(.9*SR)], T(616), .6)
for k in range(6): add(hisirt(.12, 3), T(618)+k*.06, .22, -.5+.2*k)
bizir(T(622), .7, .16); civ(T(620), .35, .9); add(vizz(600, 420, .3, 14, .06), T(623), .12, 0, .5)
u_ = ugul(1.45, 220); add(u_*np.linspace(0, 1, len(u_))**1.5, T(622), .55); add(yay(38, 1.45, .9, .05), T(622), .22); add(yay(44, 1.2, .9, .05), T(628), .14)
add(load('dev')[:int(.7*SR)], T(640), 1.4, 0, .2); add(gum(1.7), T(640), 1.4, 0, .3)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.02*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.05); X_ = np.fft.rfft(mix, axis=0); q_ = np.fft.rfftfreq(N, 1/SR); X_ *= (1/(1+(q_/15500)**12))[:, None]; mix = np.fft.irfft(X_, N, axis=0); mix *= .67/np.abs(mix).max()      # tepe payi: AAC tasmasin
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
