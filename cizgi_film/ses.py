"""Muzik (sentez) + efektleri kareye kilitli karistirir -> cikti wav. Kullanim: python3 ses.py CIKTI.wav"""
import numpy as np, subprocess, sys, os, wave
SR = 48000; N = SR*10; D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(3)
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
# 1) ninni
for k, m in enumerate([76, 79, 83, 81, 79, 76, 74, 71, 76]): add(box(m), k*.25, .16, .35*(-1)**k, .5)
add(pad([52, 59, 64, 67], 2.9), 0, .10, 0, .4)
for f in (40, 48, 54): add(sweep(900, 1500, .07), T(f), .16, .4); add(box(88, .5), T(f), .10, .4)
# 2) makara + nese
add(load('reel'), T(62), .30, .3); add(load('meow'), T(68), .55, -.1); add(sweep(300, 1300, .75, 1.4), T(70), .07, .2)
for k, m in enumerate([76, 79, 83, 88, 91]): add(box(m), T(76)+k*.085, .15, .2, .5)
# 3) neseli tema altinda yukselen tehlike
for k, m in enumerate([88, 86, 83, 86, 88, 91]): add(box(m), T(94)+k*.21, .13*(1-.1*k), .2, .5)
add(load('rumble'), T(98), .75, 0, .3)
t = tt(2.15); add(np.sin(TAU*np.cumsum(38+30*(t/2.15)**2)/SR)*(t/2.15)**1.5*np.minimum(1, (2.15-t)/.04), T(95), .42, 0, .1)
add(pad([40, 46, 52, 58], 1.25, .9, .05), T(116), .22, 0, .4)
# 4) sessizlik, tedirgin pizzicato, yutkunma
for f, m in ((156, 64), (161, 63)): add(pluck(m), T(f), .28, -.2, .4)
add(load('gulp'), T(165), .7, 0, .1)
t = tt(1.0); add(sum(np.sin(TAU*hz(m)*t+1.5*np.sin(TAU*7*t)) for m in (87, 88))*np.minimum(t/.3, 1)*np.minimum(1, (1-t)/.05)*.5, T(147), .035, .2, .5)
# 5) ciglik + KAPANIS
add(load('scared')[:int(.80*SR)]*np.minimum(1, np.linspace(12, 0, int(.80*SR)))[:len(load('scared'))], T(172), .55, 0, .2)
add(load('chomp'), T(189), .85, 0, .35); t = tt(.9); add(np.sin(TAU*np.cumsum(95*np.exp(-t*5)+32)/SR)*np.exp(-t*4.5), T(191), .9, 0, .1)
# 6) karanlikta goz kirpma, sonra yildizlar
add(box(95, .3), T(200), .13, -.1, .3)
for f in (206, 211): add(pluck(79, .15), T(f), .30, 0, .1); add(pluck(84, .15), T(f)+.05, .25, 0, .1)
for k in range(24): add(box(rng.choice([76, 79, 83, 86, 88, 91, 95, 98]), 1.), T(218)+.8*(k/24)**.8, .035+.02*rng.random(), rng.uniform(-.9, .9), .7)
add(pad([52, 59, 64, 67], 1.1, 1., .1), T(217), .10, 0, .4); add(box(100), T(233), .2, .5, .6)
# yanki (dairesel evrisim: dongu dikissiz)
ir = rng.normal(0, 1, (N, 2))*np.exp(-np.arange(N)/SR*3.6)[:, None]; ir[:int(.012*SR)] = 0; ir /= np.sqrt((ir**2).sum(0))
mix += np.fft.irfft(np.fft.rfft(wet, axis=0)*np.fft.rfft(ir, axis=0), N, axis=0)*.9
mix = np.tanh(mix*1.25)/np.tanh(1.25); mix *= .89/np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
