"""HAPSU filminin muzik ve efekt karisimi. Kullanim: python3 ses_hapsu.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; N = SR*20; D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(3)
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
# 1) midede: kalp atisi + yorgun ninni
def heart(g=1.): t = tt(.35); return np.sin(TAU*np.cumsum(70*np.exp(-t*9)+38)/SR)*np.exp(-t*11)*np.minimum(t/.004, 1)*g
for f in (12, 18, 40, 46): add(heart(), T(f), .65, 0, .3)
for k, m in enumerate([76, 74, 71, 67, 71, 69, 64]): add(box(m), .05+k*.36, .14, .3*(-1)**k, .55)
add(pad([40, 47, 52, 55], 2.8, .3), 0, .13, 0, .4)
# 2) fikir!
add(pad([52, 59], 1.0), T(67), .06)
for m, dt in ((88, 0), (92, .05), (95, .10), (100, .15)): add(box(m), T(80)+dt, .20, .2, .6)
for k, m in enumerate([52, 55, 57, 58, 59, 55, 52]): add(pluck(m), T(98)+k*.19, .26, -.2, .15)       # sinsi pizzicato
add(sweep(400, 1100, .35), T(96), .07, .3); add(load('giggle'), T(108), .35, .1, .25)
# 3) gidiklama
for k in range(15):
    add(pluck([64, 67, 70, 71][k % 4]+12*(k % 2)), T(134)+k*.125, .17, .3*(-1)**k, .15)
    add(sweep(700+150*(k % 3), 1000+150*(k % 3), .06), T(141)+k*.105, .06, .5)
add(load('giggle'), T(152), .55, -.1, .25); add(load('rumble')*np.minimum(1, np.linspace(4, 0, len(load('rumble')))), T(179), .60, 0, .3)
t = tt(.9); add(np.sin(TAU*np.cumsum(34+26*t)/SR)*(t/.9)*np.minimum(1, (.9-t)/.05), T(179), .4)
# 4) aa.. aaa.. HAPSU
aa = load('aah'); add(aa[:int(2.0*SR)]*np.minimum(1, np.linspace(20, 0, min(len(aa), int(2.0*SR)))), T(203), .70, 0, .25)
t = tt(1.7); add(sum(np.sin(TAU*hz(m)*t*(1+.03*t)) for m in (76, 77, 82))/3*(t/1.7)**2*np.minimum(1, (1.7-t)/.02), T(209), .16, 0, .4)
add(load('hapsu'), T(250), 1.0, 0, .35); t = tt(1.1); add(np.sin(TAU*np.cumsum(110*np.exp(-t*5)+34)/SR)*np.exp(-t*3.6), T(251), .85)
for k, m in enumerate([91, 88, 83]): add(box(m), T(272)+k*.16, .13, .2, .5)                              # oh be
# 5) ucus: kosturan tema + ruzgar
w = rng.normal(0, 1, int(2.0*SR)); w = np.convolve(w, np.ones(28)/28, 'same'); e = np.minimum(1, np.linspace(0, 6, len(w)))*np.minimum(1, np.linspace(9, 0, len(w))); add(w*e, T(290), .55, 0, .2)
add(load('scared')[:int(.95*SR)]*np.minimum(1, np.linspace(12, 0, len(load('scared')[:int(.95*SR)]))), T(291), .5, 0, .3)
for k, m in enumerate([64, 71, 76, 79, 83, 79, 76, 83, 88, 83, 88, 91, 95]): add(pluck(m), T(291)+k*.125, .24, .3*(-1)**k, .3); add(box(m), T(291)+k*.125, .10, -.3*(-1)**k, .4)
for k, m in enumerate([40, 40, 47, 40, 45, 45, 47]): add(pluck(m), T(291)+k*.25, .40, 0, .1)
add(load('meow'), T(320), .5, 0, .3); add(pad([52, 59, 64, 68], 1.9, .2, .05), T(292), .14, 0, .4)
# 6) TOK + gicirti (muzik birden susar)
add(load('cam'), T(345), 1.0, 0, .35); t = tt(.3); add(np.sin(TAU*120*t)*np.exp(-t*22), T(345), .7)
add(load('gicir'), T(357), .45, 0, .15); add(pluck(88, .15), T(364), .16)
# 7) buyuk resim: genisleyen akor, dev kedi, yildiz, GOZ
add(pad([40, 47, 52, 56, 59, 64], 3.3, 1.4, .6), T(378), .30, 0, .6)
for k, m in enumerate([64, 68, 71, 76, 80, 83, 88]): add(box(m), T(382)+k*.22, .13, .5*(-1)**k, .6)
add(load('dev')*1., T(402), .6, 0, .4); add(sweep(1500, 500, .7), T(425), .07, .4, .4)
for m, dt in ((88, 0), (92, .06), (95, .12), (100, .18)): add(box(m), T(437)+dt, .18, .4, .6)
t = tt(1.4); add((np.sin(TAU*hz(40)*t)+np.sin(TAU*hz(46)*t)+.6*np.sin(TAU*hz(52.1)*t)+.5*np.sin(TAU*hz(58)*t))/3*np.minimum(t/.03, 1)*np.minimum(1, (1.4-t)/.1), T(447), .42, 0, .4)
for f in (463, 466): add(pluck(50, .2), T(f), .35)
ch = load('chomp'); add(ch[:int(.95*SR)]*np.minimum(1, np.linspace(6, 0, min(len(ch), int(.95*SR)))), T(470), .9, 0, .2)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
n_ = int(.02*SR); mix[:n_] *= np.linspace(0, 1, n_)[:, None]; q_ = int(.15*SR); mix[-q_:] *= np.linspace(1, 0, q_)[:, None]
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .89/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
