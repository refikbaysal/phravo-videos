"""SICACIK 2 filminin muzik ve efekt karisimi. Kullanim: python3 ses_sicacik2.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; DUR = 690/24; N = int(SR*DUR); D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(9)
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
ortam('ruzgar', 1, 300, .16); ortam('ates', 49, 101, .30); ortam('ruzgar', 363, 689, .20)
# 1) dev harfler, "2" iner
mel([79, 84, 86, 88], T(1), .17, .30, box, .2, .5); [add(zil(), T(1)+k*.17, .10, .3, .3) for k in range(4)]; add(sweep(1900, 260, .62), T(5), .16, 0, .3)
add(gum(1.4), T(20), 1.1, 0, .2); add(load('gumbur'), T(20), .55, 0, .2); [add(piano(m, 1.8), T(20), .22, (m-62)/20, .5) for m in (48, 55, 60, 64, 67, 72)]; add(zil(4200, .6), T(20), .30, .2, .5)
for k in range(7): add(pat(230+45*k, .08), T(24)+k*.035, .30, -.5+.16*k)
civ(T(22), .55, .85); add(sweep(500, 1300, .22), T(21), .14); mel([79, 76, 79, 84], T(33), .15, .26, box, .1, .4); civ(T(43), .45, 1.1)
# 2) kaldigimiz yer: titreme, ayi atese yurur
for k in range(6): bizir(T(49)+k*.05, 18/24, .20, -.1+.16*k)
add(kes(load('ayi'), 1.0, .03, .1), T(50), .55, .3, .2)
for k, f in enumerate((60, 67.5, 75, 82.5, 89.5)): add(gum(.9), T(f), .45+.09*k, .3-.05*k, .2); add(hisirt(.13, 3), T(f), .38, .3); add(bas((36, 43, 36, 41, 43)[k], .34), T(f), .45); add(pluck((60, 64, 65, 67, 71)[k], .3), T(f)+.155, .20, .2)
add(kes(load('ayimm'), 1.0, .03, .2), T(74), .55, .1, .2); add(vizz(500, 860, .36, 9, .05), T(91), .15, -.4); add(sweep(700, 180, .24), T(94), .20)
add(gum(1.4), T(100), 1.2, 0, .15); add(load('sondur'), T(99), .80, 0, .15); add(vizz(300, 150, .3, 20, .1), T(101), .20)
# 3) keyif... sonra "ayy"
mel([60, 64, 67], T(113), .20, .20, pluck, 0, .3); add(kes(load('ayimm'), .55, .03, .1), T(116), .45, 0, .2); add(tik(1700, .09), T(128), .5, 0, .3); add(sweep(300, 900, .12), T(129), .18); add(vizz(330, 200, .55, 6, .05), T(133), .17)
[add(pluck(m, .45), T(138)+k*.23, .30, 0, .3) for k, m in enumerate((63, 62, 61, 60))]; civ(T(131), .5, .8, -.3); civ(T(137), .5, .85, -.3); civ(T(142), .45, .8, -.3)
for k in range(3): bizir(T(145)+k*.06, 15/24, .20, -.4+.4*k)
# 4) fikir, tugla
akor('Am', T(161), 1., .07); mel([69, 0, 67, 64], T(163), .24, .22, piano, 0, .5); [add(pat(300+40*k, .07), T(173)+k*.10, .40, .2) for k in range(3)]
[add(box(m), T(185)+k*.06, .24, .2, .6) for k, m in enumerate((79, 84, 88, 91, 96))]; add(vizz(480, 980, .22, 8, .03), T(185), .17); add(vizz(260, 420, .30, 14, .05), T(190), .14); add(gum(.6), T(198), .7); add(load('catirt'), T(198), .30, .1, .2); add(sweep(280, 1500, .10), T(198), .28); civ(T(201), .55, 1., .3); civ(T(207), .5, 1.12, .3)
# 5) iglo yapimi: tema, tam gaz
t0 = T(215); b = 7.0/24; pr = ('C', 'F', 'G', 'C')
for k in range(12):
    c = pr[(k//2) % 4] if k < 8 else ('F', 'F', 'G', 'G')[k-8]; add(bas(AK[c][0], .3), t0+k*b, .50); add(firca(), t0+(k+.5)*b, .20, .3); uku(AK[c][1:], t0+(k+.5)*b, .11); add(zil(), t0+k*b, .11, .3, .3); add(zil(), t0+(k+.5)*b, .07, .3, .3); add(pat(330, .08), t0+(k+.5)*b, .25, -.2)
mel([79, 84, 86, 88, 0, 86, 84, 81, 79, 0, 81, 84, 86, 0, 88, 86, 84, 86, 91, 0], t0, b/2, .28, box, .2, .4); mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 69, 72, 74, 0, 76, 74, 72, 74, 79, 0], t0, b/2, .16, steel, -.2, .3)
for k in range(26): f = 226+70*k/27; add(pat(rng.uniform(170, 260), .07), T(f), .34, rng.uniform(-.5, .5), .15); add(hisirt(.06, 3), T(f), .26)
for i in range(8): add(pat(300+50*i, .07), T(287)+i*.034, .28, -.4+.1*i)
[add(box(m), T(291)+k*.05, .20, .3*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84, 88))]; akor('C', T(290), .9, .10)
# 6) sicacik
[akor(c, T(301)+k*.86, 1.2, .10) for k, c in enumerate(('F', 'C', 'F'))]; mel([72, 74, 76, 79, 0, 76, 74, 72], T(303), .27, .30, piano, .1, .6); add(kes(load('uyku'), 58/24, .15, .3), T(302), .42, 0, .2); add(kes(load('mirilti'), 58/24, .1, .3), T(302), .30, 0, .1); ortam('ates', 301, 363, .14)
[add(damla(900+60*i), T(307)+i*.25, .16, .4*(-1)**i, .4) for i in range(5)]; add(pat(420, .06), T(335), .35, -.3); add(vizz(700, 980, .16, 8, .03), T(340), .12, -.3); add(vizz(900, 640, .16, 8, .03), T(349), .12, -.2); civ(T(356), .5, .85, -.3)
# 7) disarida tek basina... yalniz degil
mel([67, 0, 72, 0, 74, 76], T(364), .30, .26, box, 0, .7); add(yay(57, 2., .6, .6), T(363), .10, -.2, .5); add(yay(60, 2., .6, .6), T(363), .08, .2, .5); add(damla(1150), T(390), .55, -.1, .6); add(vizz(520, 380, .32, 6, .03), T(391), .10, .2, .4)
add(pat(330, .07), T(399), .4, -.3); add(pat(360, .07), T(404), .4, -.1); add(pat(340, .07), T(410), .5); akor('F', T(410), 1.0, .11); mel([76, 79, 84], T(411), .20, .30, piano, .1, .6); [add(box(m), T(413)+k*.10, .13, .3*(-1)**k, .6) for k, m in enumerate((84, 88, 91, 96, 100))]; civ(T(416), .35, 1.25, -.1)
# 8) iglo ayaga kalkar
w = tt(.62); add((np.sin(TAU*42*w)+.6*np.sin(TAU*57*w))*np.linspace(.2, 1, len(w)), T(433), .50); [add(bas(43, .14), T(434)+k*.075, .25+.03*k) for k in range(7)]; civ(T(437), .45, .85, .2)
add(load('kir'), T(446), 1.0, 0, .2); add(gum(1.2), T(447), 1., 0, .2); add(sweep(200, 1900, .20), T(446), .20); add(vizz(500, 1100, .30, 13, .05), T(448), .15, .3); add(sweep(120, 420, .45), T(452), .24); add(gum(1.2), T(464), .9); [add(pat(200+30*k, .08), T(458)+k*.09, .3, .5*(-1)**k) for k in range(6)]
[add(piano(m, 1.4), T(464), .20, (m-66)/20, .5) for m in (43, 55, 59, 62, 67, 74)]; add(kes(load('civciv'), .55, .02, .1), T(466), .45, -.2); add(vizz(500, 760, .25, 8, .03), T(468), .16, .3)
# 9) zafer yuruyusu
t0 = T(479); b = 6.54*1.0/24
for k in range(12):
    c = ('C', 'C', 'F', 'F', 'G', 'G', 'C', 'C', 'F', 'G', 'C', 'C')[k]; add(bas(AK[c][0], .3), t0+k*b, .52); uku(AK[c][1:], t0+(k+.5)*b, .12); add(firca(), t0+(k+.5)*b, .20, .3); add(zil(), t0+k*b, .13, .3, .3); add(zil(), t0+(k+.5)*b, .08, .3, .3)
    if k % 2 == 0: add(gum(.9), t0+k*b, .55, 0, .15); add(hisirt(.13, 3), t0+k*b, .35)
mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 69, 72, 74, 76, 74, 71, 72, 0, 79, 0, 84], t0, b/2, .30, steel, -.1, .35); mel([79, 84, 86, 88, 0, 86, 84, 81, 79, 0, 81, 84, 86, 88, 86, 83, 84, 0, 91, 0, 96], t0, b/2, .22, box, .2, .4)
for m in (48, 55, 60, 64): add(yay(m, 3.3, .2, .4), t0, .07, (m-56)/20, .4)
for k in range(4): civ(T(486)+k*.72, .30, 1.+.08*k, .4*(-1)**k)
# 10) hirsiz
mel([72, 74, 76, 79], T(561), .17, .18, box, 0, .5); [add(pluck(m, .25), T(575)+k*.19, .30, -.3, .25) for k, m in enumerate((45, 46, 45, 46, 48, 49, 48, 49))]
add(hisirt(.12), T(584), .28, -.4); add(sweep(500, 780, .14), T(584), .10, -.4); add(sweep(420, 1050, .22), T(593), .13, -.4); add(tik(2300, .08), T(604), .32, -.3, .5); add(yay(70, .5, .05, .2), T(604), .07); [add(firca(), T(608)+k*.055, .06+.02*k, -.3) for k in range(6)]
add(sweep(300, 2600, .10), T(616), .30, -.1); add(tik(1500, .1), T(617), .65, 0, .3); add(pat(500, .1), T(617), .6); add(sweep(1600, 380, .22), T(619), .18, -.3); add(load('giggle')[:int(.32*SR)], T(620), .30, -.4, .2)
add(tik(1900, .06), T(621), .25); add(tik(1900, .06), T(624.5), .25); add(pat(240, .08), T(629), .45); add(vizz(420, 900, .34, 10, .06), T(632), .22); add(load('aah')[:int(.33*SR)], T(632), .22, .1, .3)
# 11) kacis ve "kitir"
for k in range(9): add(bas((45, 45, 48, 45, 50, 45, 51, 50, 48)[k], .16), T(641)+k*.125, .50); add(firca(), T(641)+k*.125+.062, .22, .3); add(pluck((57, 60, 64, 60, 62, 65, 63, 62, 60)[k], .2), T(641)+k*.125, .20, -.2)
for k in range(3): add(sweep(260+60*k, 760+90*k, .16), T(641+9*k), .16, .4-.2*k); add(gum(.45), T(649.5+9*k), .5, .3-.15*k); add(hisirt(.12, 3), T(649.5+9*k), .4)
for k in range(3): add(vizz(620+60*k, 420, .22, 12, .05), T(646+8*k), .09, 0, .5); civ(T(645), .25, .8, .1); civ(T(655), .25, .85, .1)
add(tik(1500, .07), T(668), .3); add(pluck(52, .3), T(672), .32); add(pluck(51, .3), T(677), .32); k_ = load('kitir'); add(kes(k_, min(len(k_)/SR, .36), .003, .08), T(680), 1.2, 0, .1); add(gum(.8), T(688), .6)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.02*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.05); X_ = np.fft.rfft(mix, axis=0); q_ = np.fft.rfftfreq(N, 1/SR); X_ *= (1/(1+(q_/15500)**12))[:, None]; mix = np.fft.irfft(X_, N, axis=0); mix *= .67/np.abs(mix).max()      # tepe payi: AAC tasmasin
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
