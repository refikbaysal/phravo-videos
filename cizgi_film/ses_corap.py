"""TEK CORAP filminin muzik ve efekt karisimi. Kullanim: python3 ses_corap.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 624/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(9)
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
AKOR = dict(C=(60, 64, 67, 72), F=(60, 65, 69, 72), G=(59, 62, 67, 71), Am=(57, 60, 64, 69), Dm=(57, 62, 65, 69))
# ANA EZGI "iki tek": sol-mi-sol-la-sol | mi-re-do
# 1) ziplayan cift: her zip bir vurus (10 kare)
B1 = 10/24
for k, c in enumerate(('C', 'C', 'C', 'F', 'F', 'G', 'G')):
    uku(AKOR[c], T(1)+k*B1, .16); uku(AKOR[c], T(1)+(k+.5)*B1, .10, True); add(bas({'C': 48, 'F': 41, 'G': 43}[c]), T(1)+k*B1, .42, 0, .08)
mel([79, 76, 79, 81, 79, 0, 81, 79, 77, 76, 74, 76, 79], T(1), B1/2, .22, box)
for f in (11, 21, 31): add(pat(260, .07), T(f), .5); add(pat(290, .07), T(f)+.02, .4, .2)
add(vizz(700, 950, .35), T(35), .05, -.2); add(vizz(880, 1180, .35), T(39), .05, .2)
for k, m in enumerate((84, 88, 91)): add(box(m), T(40)+k*.09, .14, 0, .5)
add(sweep(300, 1100, .50), T(65), .18, 0, .2); add(hisirt(.5), T(65), .35); add(load('kapak'), T(82), .9, 0, .15); add(gum(.4), T(83), .4)
# 2) yikama valsi, giderek hizlanir
add(kes(load('camasir'), 2.33, .05, .15), T(85), .42, 0, .05); t0 = T(86); dt = .20
for k in range(14):
    c = ('C', 'G', 'Am', 'F', 'G')[k//3]; m_ = AKOR[c]
    if k % 3 == 0: add(bas(m_[0]-12, .4), t0, .5)
    else: [add(pluck(q, .25), t0, .10, .2) for q in m_[1:]]
    add(box((84, 88, 91, 86, 91, 95, 84, 88, 93, 89, 93, 96, 95, 98)[k]), t0, .13, .3*(-1)**k); t0 += dt; dt *= .965
for k in range(9): add(sweep(500+rng.uniform(0, 500), 1500+rng.uniform(0, 600), .07), T(87)+k*.21, .06, rng.uniform(-.6, .6))
add(load('emis'), T(118), .55, 0, .25); add(sweep(120, 420, .95, 2.), T(118), .16)
# 3) girdap
for m in (45, 51, 57, 60): add(yay(m, 2.0, .15, .3), T(141), .10, (m-52)/15, .4)
for k in range(18): add(bas(33+k//3, .2), T(141)+k*.088, .40); 
add(load('emis')[::-1].copy()[:int(1.6*SR)], T(146), .30, 0, .3); a_ = load('aaa'); add(kes(a_, 1.35, .02, .3), T(152), .50, .2, .4); add(vizz(500, 1900, .30, 20, .02), T(178), .26, 0, .5); add(sweep(1500, 90, .5, .6), T(185), .16, 0, .5); add(gum(.7), T(191), .6, 0, .4); add(tik(1500, .06), T(194), .2, 0, .6)
# 4) ipte yalniz: ezgi yavas ve tek ses
mel([67, 64, 67, 69, 67, 0, 64, 62], T(198), .27, .28, box, 0, .6); add(yay(57, 2.2, .7, .7), T(197), .10, -.2, .5); add(yay(60, 2.2, .7, .7), T(197), .08, .2, .5); add(vizz(420, 300, .5, 6, .02), T(230), .09, .2, .4); add(sweep(1900, 1200, .07), T(244), .16, .3, .7); add(hisirt(1.8, 30)*3, T(199), .16, 0, .2)
# 5) kuma cakilis
add(sweep(1800, 320, .36), T(249), .24, 0, .2); add(gum(), T(257), .9); add(pat(140, .2), T(257), .5)
for k in range(5): add(pat(420+60*(k % 2), .05), T(260)+k*.09, .22, .2*(-1)**k)
add(sweep(250, 1400, .13), T(273), .26); add(pat(200, .1), T(282), .55); add(kes(load('deniz'), 5., .4, .8), T(251), .34, 0, .05)
for k in range(4): add(tik(1100+300*(k % 2), .04), T(284)+k*.06, .12)
# 6-7) kalipso
def kalipso(t0, nb, bt, g=1., mel_=None):
    pr = ('C', 'C', 'F', 'G')
    for k in range(nb):
        c = pr[(k//4) % 4]; r = {'C': 48, 'F': 41, 'G': 43}[c]
        if k % 4 in (0, 2, 3): add(bas((r, 0, r+7, r+4)[k % 4]), t0+k*bt, .46*g, 0, .08)
        add(firca(), t0+(k+.5)*bt, .15*g, .4, .1); add(firca(), t0+k*bt, .07*g, -.4, .1)
        if k % 2: uku(AKOR[c], t0+k*bt, .085*g); uku(AKOR[c], t0+(k+.5)*bt, .06*g, True)
        if k % 4 == 2: add(pat(330, .1), t0+k*bt, .35*g, -.2, .15); 
        if k % 4 == 3: add(pat(420, .08), t0+(k+.5)*bt, .25*g, .2, .15)
    for q, m in (mel_ or []): add(steel(m), t0+q*bt, .26*g, .15, .3)
EZ = [(0, 79), (.5, 76), (1.5, 79), (2, 81), (3, 79), (4, 76), (4.5, 74), (5.5, 72), (6, 76), (7, 79), (8, 81), (8.5, 77), (9.5, 81), (10, 84), (11, 81), (12, 79), (12.5, 74), (13.5, 79), (14, 83), (15, 86)]
BC = 6.5/24
kalipso(T(287), 12, BC, 1., [e for e in EZ if e[0] < 12]); add(load('aah')[:int(1.3*SR)], T(324), .24, 0, .3)
x = sum(np.sin(TAU*np.cumsum(hz(m)*np.linspace(1, .45, int(.5*SR))**1.3)/SR) for m in (60, 65, 69))*np.linspace(1, 0, int(.5*SR)); add(x, T(365), .10); add(sweep(900, 420, .25), T(365), .12); add(tik(2300), T(371), .2)
mel([67, 64, 67, 69], T(374), .24, .26, box, 0, .6); add(yay(57, 1.1, .4, .3), T(372), .10); add(vizz(460, 330, .4, 6, .02), T(373), .09)
# 8) karar + kacis
for k in range(14): add(bas(45, .16), T(400)+k*.0745, .30+.02*k); add(firca(), T(400)+k*.0745, .08+.012*k)
for k, f in enumerate((406, 411, 416, 421)): add(sweep(300+70*k, 560+110*k, .17), T(f), .13+.02*k, .4*(-1)**k); add(hisirt(.2), T(f), .25)
add(sweep(400, 2400, .14), T(425), .30, .3); add(tik(1800, .09), T(425), .5, .3); add(vizz(700, 1500, .36, 14, .05), T(426), .16, .4); add(yay(69, .5, .03, .1), T(425), .10); add(yay(76, .5, .03, .1), T(425), .10)
# 9) dalis
add(hisirt(.55)*1.6, T(436), .55, -.2); add(sweep(1500, 420, .42), T(437), .20, -.2); add(load('kapak'), T(451), 1., 0, .15); add(gum(.5), T(452), .5); add(kes(load('camasir'), .55, .02, .1), T(453), .4); add(sweep(200, 2600, .28), T(454), .20, 0, .4)
for m in (60, 67, 72, 76, 84): add(box(m), T(457), .20, (m-70)/30, .6)
# 10) kavusma
add(kes(load('deniz'), 3.2, .1, .4), T(467), .26, 0, .05); add(box(91), T(473), .2, 0, .6); add(box(96), T(474), .2, 0, .6); add(sweep(1900, 380, .37), T(474), .22, .2, .2); add(gum(), T(483), .8, .2); add(tik(1300), T(491), .22); add(tik(1700), T(493), .22, .2); add(sweep(420, 1300, .28), T(497), .18); add(load('dalga'), T(503), .50, 0, .2)
t1 = T(504); kalipso(t1, 8, BC, 1.05, [e for e in EZ if e[0] < 7.3])
for q, m in [e for e in EZ if e[0] < 7.3]: add(box(m+12), t1+q*BC, .10, -.2, .4)
for m in (48, 55, 60, 64, 67): add(yay(m, 1.9, .1, .3), t1, .07, (m-57)/20, .4)
# 11) golge ... AYAK
w = tt(.62); add((np.sin(TAU*38*w)+.6*np.sin(TAU*51*w))*np.linspace(0, 1, len(w))**1.5, T(552), .55); add(sweep(1300, 160, .30, 1.), T(556), .20); add(hisirt(.35, 10)*2, T(558), .5)
add(load('gumbur'), T(565), 1.0, 0, .2); add(gum(1.3), T(565), 1.1, 0, .2); add(pat(180, .12), T(574), .4); add(pat(230, .1), T(575), .3, .3)
for k in range(5): add(tik(1500+90*k, .03), T(575)+k*.07, .10, .3*(-1)**k)
for k in range(5): f0 = 588+(k*.75+1.57)/.62; add(vizz(620+90*k, 900+110*k, .13, 24, .03), T(f0), .17, -.4+.2*k, .1)
add(vizz(560, 860, .16, 24, .03), T(600.7), .17, -.4, .1); add(load('gulp'), T(596), .40)
c_ = kes(load('cig'), 16/24, .005, .01); add(c_, T(605), 1.5, 0, .1); add(kes(a_, 15/24, .005, .01), T(605), .4, .3, .1); add(yay(76, .6, .02, .02), T(605), .12); add(yay(82, .6, .02, .02), T(605), .12); add(gum(.6), T(621), .5)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.02*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .64/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
