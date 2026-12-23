"""SON ISIK filminin muzik ve efekt karisimi. Kullanim: python3 ses_sonisik.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 800/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(3)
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
def bip(fs, d=.09, g=1.): return np.concatenate([np.sin(TAU*f*tt(d)+1.2*np.sin(TAU*f*2*tt(d)))*np.minimum(tt(d)/.006, 1)*np.minimum(1, (d-tt(d))/.03) for f in fs])*g
def tik(f=2400, d=.05): t = tt(d); return (np.sin(TAU*f*t)+.5*np.sin(TAU*f*2.7*t))*np.exp(-t*90)
def pat(): t = tt(.09); return np.sin(TAU*210*t)*np.exp(-t*60)+.25*rng.normal(0, 1, len(t))*np.exp(-t*110)
def cizirt(d): t = tt(d); return np.sign(np.sin(TAU*100*t))*(rng.random(len(t)) > .6)*.5*np.minimum(1, (d-t)/.02)
def mel(ns, t0, dt, g, ins=piano, pan=.15, rv=.45):
    for k, m in enumerate(ns):
        if m: add(ins(m), t0+k*dt, g, pan*(-1)**k, rv)
# ANA EZGI: do majorde uc notalik "iyi geceler" motifi (mi-sol-do) film boyunca doner
# 1) neseli mesai
mel([76, 79, 84, 83, 79, 76, 77, 81, 84, 81, 79, 0], .10, .27, .20, box); mel([60, 67, 64, 67, 60, 67, 65, 69, 60, 69, 67], .10, .27, .13)
for f in (6, 11, 16, 21, 26, 31, 36): add(pat(), T(f), .22, -.4+f/60, .15)
for k in range(8): add(sweep(900+300*(k % 2), 1300-300*(k % 2), .10), T(49)+k*.13, .035, .3)
add(bip([1300, 1700, 2100]), T(12), .07, -.3)
for f, d in ((71, .07), (77, .10), (97, .09), (104, .13), (112, .08), (116, .10)): add(cizirt(d), T(f), .16, .3, .2)
add(bip([900, 700], .10), T(91), .08); add(sweep(620, 45, .75, .6), T(120), .22, 0, .4); t = tt(.5); add(np.sin(TAU*52*t)*np.exp(-t*9), T(121), .55)
add(bip([700, 520], .14), T(131), .08)
# 3) yanmis ampul
for k in range(4): add(tik(1500+100*k, .04), T(146)+k*.09, .25, .2)
for k in range(8): add(tik(3800+300*(k % 3)), T(173)+k*.085, .16, .3, .3)
add(bip([600, 480, 360], .16), T(193), .08); add(yay(45, 3.2), T(141), .10); mel([76, 75, 71, 0, 69], T(146), .52, .15)
# 4) karanliktaki gozler
add(yay(38, 3.4, 1.), T(207), .16, 0, .5); add(yay(53, 2.6, 1.), T(220), .07, .2, .6); add(load('miyik'), T(226), .55, 0, .45); add(bip([800, 1100], .08), T(215), .06)
# 5) karar: ezgi yalniz piyanoda, yavas
mel([64, 67, 72, 71, 67, 64], T(276), .50, .30); mel([48, 55, 45, 52, 41, 48], T(276), .50, .20); add(yay(60, 3.6, 1.2), T(274), .06, -.3, .5); add(yay(64, 3.0, 1.2), T(290), .06, .3, .5)
add(bip([900, 1200, 1500], .08), T(314), .07)
def kalp(): t = tt(.3); return np.sin(TAU*np.cumsum(75*np.exp(-t*9)+42)/SR)*np.exp(-t*13)
for f in (294, 299, 310, 315): add(kalp(), T(f), .50, 0, .2)
add(tik(1900), T(319), .3, -.2); add(tik(2500), T(323), .2, -.2)
for k in range(3): add(tik(1300+120*k), T(327)+k*.10, .22)
add(sweep(500, 1000, .6), T(331), .05, 0, .5)
# 6) kalp yerine oturur; isik dalgasi; robot soner
for k in range(5): add(tik(1300+130*k), T(369)+k*.13, .24, .3)
t = tt(2.6)
for m in (48, 55, 60, 64, 67, 71, 74): add(yay(m, 3.6, .7, 1.6), T(387), .085, (m-60)/30, .6)
add(sweep(180, 900, 1.1, .7)*np.linspace(0, 1, int(1.1*SR)), T(387), .08, 0, .6); mel([72, 76, 79, 84, 88], T(389), .10, .15, box)
add(sweep(1400, 160, 1.0, .8), T(397), .06, -.1, .4); add(bip([500, 380, 260, 180], .17), T(402), .07, -.1, .4)
# 7) gercek boyut: tam ezgi, yaylilar
for c_, f in (([48, 55, 64, 67], 434), ([45, 52, 60, 64, 67], 470), ([41, 53, 57, 60, 65], 500)):
    for m in c_: add(yay(m, 2.1, .5, .7), T(f), .085, (m-57)/25, .6)
mel([76, 79, 84, 83, 79, 76, 0, 77, 81, 79, 76], T(440), .31, .24); mel([88, 91, 96, 95, 91, 88], T(440), .31, .06, box); add(load('mirilti')[:int(1.4*SR)]*np.hanning(int(1.4*SR)), T(488), .16, 0, .1)
# 8) fark etmek
for m in (45, 52, 57, 60): add(yay(m, 2.4, .8, .8), T(522), .08, (m-52)/20, .6)
mel([69, 0, 72, 71, 0, 64], T(528), .32, .22); add(load('mrr'), T(567), .45, .1, .3); add(box(88), T(568), .12, .2); add(box(91), T(571), .12, .2)
# 9) yildiz kalp
for m in (53, 57, 60, 64): add(yay(m, 2.4, 1.0, .5), T(592), .075, (m-57)/20, .6)
mel([72, 76, 79], T(600), .36, .2); add(sweep(600, 2400, .5, 1.5), T(619), .04, .2, .6)
for m, dt in ((84, 0), (88, .05), (91, .10), (96, .15), (100, .20)): add(box(m), T(634)+dt, .15, .3, .7)
add(kalp(), T(636), .6); add(sweep(120, 1500, .55), T(638), .07, 0, .4); add(bip([600, 900, 700, 1100, 1500], .07), T(645), .08, 0, .3)
for m in (48, 55, 60, 64, 67, 72, 76): add(yay(m, 3.1, .25, 1.2), T(648), .085, (m-60)/30, .6)
mel([79, 84, 88, 91, 88, 84, 86, 91], T(652), .19, .20); mel([91, 96, 100, 103, 100, 96, 98, 103], T(652), .19, .07, box); add(bip([1500, 1900, 2300, 1900, 2600], .075), T(675), .07, .1, .3)
# 10) iyi geceler
for c_, f in (([48, 55, 60, 64], 690), ([41, 53, 57, 60], 716), ([43, 50, 55, 59], 738), ([36, 48, 55, 60, 64], 756)):
    for m in c_: add(yay(m, 1.9 if f < 750 else 1.75, .5, .9), T(f), .07, (m-55)/25, .6)
mel([76, 79, 84, 0, 81, 79, 77, 0], T(694), .27, .20, box); add(load('mirilti')*np.hanning(len(load('mirilti'))), T(700), .20, 0, .1)
add(tik(1100, .09), T(752), .5, .1, .3); add(sweep(500, 140, .35), T(752), .06); mel([76, 79, 84], T(758), .33, .20, box); add(bip([1200, 900], .14), T(778), .035, 0, .5)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.5*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .89/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
