"""KAHVALTI filminin muzik ve efekt karisimi. Kullanim: python3 ses_kahvalti.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 612/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(5)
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
# 1) sabah: tembel ezgi, esneme, sonra tehdit
mel([67, 72, 76, 74, 72, 0, 69, 0], .15, .25, .30, box); mel([48, 55, 52, 55, 45, 52], .15, .25, .28, bas)
add(sweep(520, 880, .45)*.6, T(26), .16, 0, .3); add(sweep(880, 330, .50), T(37), .10, 0, .3); add(hisirt(.6), T(48), .35, .2)
mel([(41, 47), (41, 47)], T(56), .25, .40, bas); add(yay(47, 1.1, .1, .3), T(57), .12); add(yay(53, 1.1, .1, .3), T(57), .10); add(hisirt(.5), T(63), .3, .3); add(sweep(300, 900, .35), T(66), .07)
# 2) asci: cizirti + kendini begenmis caz
z = load('cizir'); z = z[:int(2.3*SR)].copy(); n_ = int(.08*SR); z[:n_] *= np.linspace(0, 1, n_); z[-n_:] *= np.linspace(1, 0, n_); add(z, T(77), .30, -.25, .08)
mel([45, 48, 52, 54, 55, 54, 52, 48], T(77), .275, .46, bas); mel([0, (60, 64, 69), 0, (60, 64, 69), 0, (62, 66, 69), 0, (60, 64, 69)], T(77), .275, .13)
for k in range(8): add(firca(), T(77)+k*.275+(.05 if k % 2 else 0), .10, .4, .1)
add(load('gulp'), T(116), .40, .1); add(hisirt(.3, 3), T(97), .10)
# 3) yutkunma, gerilim
add(yay(50, 1.5, .1, .2), T(131), .10, -.3); add(yay(56, 1.5, .1, .2), T(131), .09, .3); add(load('gulp'), T(143), .60, 0, .2)
for k in range(12): add(tik(1700+60*k), T(131)+k*.115, .12, .2*(-1)**k)
add(sweep(260, 1500, .33), T(156), .22, 0, .3); add(hisirt(.35), T(157), .4)
# 4-5) kovalamaca: 184 bpm
BT = 60/184; t0 = T(173); nb = int((T(283)-t0)/BT)
rif = [45, 52, 45, 52, 43, 50, 43, 50, 41, 48, 41, 48, 40, 47, 40, 44]; ez = [69, 72, 76, 72, 74, 71, 67, 71, 72, 69, 65, 69, 71, 68, 64, 68]*2
for k in range(nb):
    add(bas(rif[k % 16]), t0+k*BT, .50, 0, .08); add(firca(), t0+(k+.5)*BT, .20, .35, .1)
    for j in range(2): add(pluck(ez[(2*k+j) % 32]+12*(k >= 8)), t0+(k+j/2)*BT, .21, .3*(-1)**j, .2)
    if k % 2: add(pat(330, .12), t0+k*BT, .35, -.2, .15)
for f in list(np.arange(178, 232, 2.513))+list(np.arange(269, 292, 2.513)): add(pat(620, .04), T(f), .30, (f-230)/90, .1)
add(gum(.4), T(173), .35)
for f in (176, 196, 228, 254): add(gum(), T(f), .95, .1, .25)
add(sweep(400, 1300, .40), T(232), .15, 0, .2); add(hisirt(.85, 10)*2, T(243), .55, .1, .1); add(sweep(900, 1500, .7), T(243), .07); add(load('chomp')[:int(.25*SR)], T(254), .25); add(sweep(1300, 500, .28), T(262), .12)
# 6) ucurum: fren, denge, sessizlik
d_ = .42; t = tt(d_); add(np.sin(TAU*np.cumsum(1500-900*t/d_+80*np.sin(TAU*38*t))/SR)*np.hanning(len(t)), T(291), .22, .1, .2); add(hisirt(.4, 3), T(291), .22)
for k in range(9): add(sweep(500+90*(k % 2), 640-130*(k % 2), .12), T(301)+k*.125, .09, .3*(-1)**k, .3)
add(yay(76, 1.3, .3, .2), T(300), .07, 0, .5); add(yay(77, 1.3, .3, .2), T(300), .06, 0, .5); add(tik(900, .1), T(328), .4)
# 7) dusus
a_ = load('aaa'); add(a_[:int(1.75*SR)]*np.linspace(1, .5, len(a_[:int(1.75*SR)])), T(334), .55, 0, .35); add(sweep(1700, 260, 2.1, 1.1), T(341), .10, 0, .4); w_ = hisirt(2.2, 14)*2; add(w_*np.linspace(.3, 1, len(w_)), T(340), .45, 0, .1)
for k in range(10): add(yay(74-k, .24, .02, .1), T(341)+k*.2, .07, .2*(-1)**k, .4)
# 8) avuc: yumusak inis, ferahlama, catirt
add(gum(.6), T(392), .45); add(pat(150, .2), T(392), .35); mel([72, 76, 79, 84], T(406), .17, .24, box); add(yay(60, 1.5, .4, .4), T(398), .09); add(yay(64, 1.5, .4, .4), T(398), .08); add(load('mrr'), T(410), .22, .2)
for f, g in ((430, .5), (440, .55), (448, .7), (455, .85)): add(load('catirt'), T(f), g, .1, .25)
for k, f in enumerate((431, 441, 449, 456)): add(yay(56+k, .33, .03, .15), T(f), .12, 0, .4); add(yay(62+k, .33, .03, .15), T(f), .10, 0, .4)
# 9) civciv
add(sweep(300, 1900, .16), T(460), .22); add(load('catirt'), T(460), .8, -.1, .3)
for m, q in ((72, 0), (76, .05), (79, .1), (84, .15), (88, .2)): add(box(m), T(461)+q, .20, 0, .5)
civ(T(487), .75); civ(T(497), .75, 1.12); add(sweep(500, 1300, .3), T(503), .10); add(pat(400, .08), T(512), .3); add(load('aah')[:int(1.3*SR)], T(489), .20, 0, .4)
for m in (53, 57, 60, 64, 67): add(yay(m, 2.3, .5, .6), T(486), .075, (m-59)/20, .5)
mel([76, 79, 84, 88, 84, 86], T(508), .21, .20, box); civ(T(521), .6, .95, .1); civ(T(528), .6, 1.1, -.1)
# 10) mutlu kahvalti... ve digerleri
mel([72, 76, 79, 76, 77, 74], T(541), .20, .28, box); mel([48, 55, 48, 55, 43], T(541), .20, .35, bas); add(load('mirilti')[:int(1.3*SR)]*np.hanning(int(1.3*SR)), T(541), .20, 0, .1)
for f in (546, 553, 560): civ(T(f), .22, 1.2, .3)
for k, f in enumerate((566, 573, 578, 584, 588)): add(load('catirt'), T(f)-.18, .45, -.4+.15*k, .2); add(sweep(400+60*k, 1500+100*k, .12), T(f), .13, -.4+.15*k); civ(T(f)+.06, .55, 1+.07*k, -.4+.15*k)
add(bas(41, .5), T(580), .5); add(bas(40, .5), T(588), .5); c_ = load('cikcik'); c_ = c_[:int((T(609)-T(588))*SR)]; add(c_, T(588), .55, -.2, .1)
add(load('gulp'), T(600), .45, .1, .1); add(gum(.8), T(609), .6, 0, .2)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.02*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .79/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
