"""Sound for "It's no use + -ing" -> mix.wav (48 kHz stereo, exactly DUR seconds).
Run from the library root (build.sh does it):  $LIB/.venv/bin/python <project>/audio.py
Voice: edge-tts (vo/*.wav), the loudest thing in the mix. Chalk: synthesised grains, one chain per stroke (the CC chalk
recordings the style names were not reachable when this was made). Score: physically modelled nylon guitar, kalimba
and upright-bass pizzicato (core/audio/pluck.py), silent under the wipe."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar')
sys.path.insert(0, LIB)
import numpy as np, soundfile as sf, soxr
from core.audio import pluck as P
from core.audio.sfx import SR, add, noise, bp, hp, lp, t_, brown, thump

rng = np.random.default_rng(7)
EV = json.load(open(os.path.join(HERE, 'events.json')))
DUR = EV['dur']; ev = EV['ev']; N = int(round(DUR * SR))
first = lambda k: next(e for e in ev if e['type'] == k)
vo = {e['id']: e['t'] for e in ev if e['type'] == 'vo'}
voice, fx, mus = (np.zeros((N, 2), np.float32) for _ in range(3))

def fade(x, a=.004, b=.03):
    n = len(x); a, b = min(int(a * SR), n // 2), min(int(b * SR), n // 2)
    x = x.copy(); x[:a] *= np.linspace(0, 1, a); x[n - b:] *= np.linspace(1, 0, b); return x

# ---------------------------------------------------------------- voice
for vid, t in vo.items():
    x, sr = sf.read(os.path.join(HERE, 'vo', vid + '.wav'), dtype='float32')
    if x.ndim > 1: x = x.mean(1)
    x = soxr.resample(x, sr, SR); x = hp(x, 90).astype(np.float32)
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .085                 # every line at the same speaking level
    add(voice, x, t, 1.0, 0)
vpres = np.abs(voice[:, 0]); k = int(.25 * SR)
vpres = np.convolve(vpres, np.ones(k) / k, 'same'); vpres = np.clip(vpres / (vpres.max() + 1e-9) * 3, 0, 1)

# ---------------------------------------------------------------- chalk (synthesised)
def chalk(d, v, color='white'):
    """one stroke: scratchy band-limited noise whose grain comes from a fast random amplitude, a pressed start, a lift"""
    n = int((d + .05) * SR)
    x = noise(n / SR)
    grit = np.abs(lp(noise(n / SR), 70)); grit = grit / (grit.max() + 1e-9)
    spikes = (rng.random(n) < 900 / SR) * rng.random(n) * 3
    x = x * (.35 + grit) + lp(spikes, 3000) * 2
    x = bp(x, 900, 7000) if color == 'white' else bp(x, 600, 3400) if color == 'orange' else bp(x, 800, 5200)
    env = np.ones(n); a = int(.01 * SR); env[:a] = np.linspace(.2, 1, a)
    env[int(.015 * SR):int(.04 * SR)] *= 1.25                       # the press at the start
    r = int(.04 * SR); env[-r:] *= np.linspace(1, 0, r)
    x = x * env; x = x / (np.abs(x).max() + 1e-9)
    return (x * v).astype(np.float32)
def knock(v):
    x = thump(1.0, 190)[:int(.06 * SR)] + hp(noise(.06), 2000) * np.exp(-t_(.06) / .006) * .5
    return (fade(x, .001, .02) * v).astype(np.float32)
for e in ev:
    if e['type'] != 'chalk' or e['t'] < 0: continue
    d = max(.04, e['d']); size = min(1.0, e['len'] / 600)
    v = (.05 + .12 * size) * (.8 if e['color'] == 'kid' else 1.0)
    add(fx, chalk(d, v, e['color']), e['t'], 1.0, e['pan'])
    if d > .1 and rng.random() < .5: add(fx, knock(v * .6), e['t'] - .004, 1.0, e['pan'])

# ---------------------------------------------------------------- room, wipe, bell
room = lp(brown(DUR), 900) * .006; fx[:, 0] += room[:N]; fx[:, 1] += np.roll(room, 997)[:N]
e = first('wipe'); d = e['d'] + .1                                  # one soft felt pass, three sweeps
w = bp(noise(d), 260, 2100) * .2
w *= np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** 1.1 * (1 + .45 * np.sin(2 * np.pi * (3 / e['d']) * t_(d)))
add(fx, w.astype(np.float32), e['t'], 1.0, 0)
e = first('bell'); d = 2.0                                          # a school bell far down the corridor
b = (np.sign(np.sin(2 * np.pi * 980 * t_(d))) * .3 + np.sin(2 * np.pi * 1960 * t_(d)) * .2) * (.6 + .4 * np.sin(2 * np.pi * 24 * t_(d)))
b = lp(bp(b, 600, 3000), 2000) * np.minimum(1, t_(d) / .05) * np.exp(-np.maximum(0, t_(d) - 1.5) / .15) * .035
add(fx, b.astype(np.float32), e['t'], 1.0, .5)

# ---------------------------------------------------------------- score (84 bpm, A minor -> C)
def pl(t, inst, p, dur, v, pan=0, g=1.0, **kw):
    if 0 <= t < DUR: add(mus, P.pluck(inst, p, dur, v, **kw), t, g, pan)
beat = 60 / 84; wipe0 = first('wipe')['t']
# the pupil's attempt: a sparse, slightly unsure figure, stopping before the wipe
for i, p in enumerate(['A3', 'E4', 'C4', 'E4', 'A3', 'E4', 'B3', 'E4']):
    t = .3 + i * beat
    if t > wipe0 - .3: break
    pl(t, 'nylon_guitar', p, 2.5, .5 if i % 2 == 0 else .4, -.2 + .4 * (i % 2), .7)
    if i % 4 == 0: pl(t, 'upright_bass_pizz', 'A1', 1.2, .55, 0, .8)
# silence under the wipe and the first white chalk; the underline "sounds" a note
pk = [e for e in ev if e['type'] == 'pluck']
pl(pk[0]['t'], 'kalimba', 'E5', 2.5, .55, .15, .8)
# the rule: home chord, then a calm figure in C under the explanation
t1 = pk[1]['t']
pl(t1, 'kalimba', 'C5', 3, .55, -.15, .75); pl(t1 + .01, 'kalimba', 'G5', 3, .45, .15, .6); pl(t1, 'upright_bass_pizz', 'C2', 1.5, .6, 0, .85)
for i, p in enumerate(['C3', 'G3', 'E4', 'G3', 'C4', 'G3', 'E4', 'D4']):
    t = t1 + (i + 1) * beat
    if t > DUR - 1.6: break
    pl(t, 'nylon_guitar', p, 2.5, .42, -.25 + .5 * (i % 2), .65)
t2 = pk[2]['t']
pl(t2 + .6, 'nylon_guitar', 'C4', 3.5, .55, 0, .7); pl(t2 + .6, 'nylon_guitar', 'C5', 3.0, .35, .1, .5, harmonic=True)

duck = (1 - .86 * vpres)[:, None]                                  # about -17 dB under the voice, full level in the pauses
# ---------------------------------------------------------------- master: about -16 LUFS, true peak under -2 dBFS (mux.sh finishes at -14)
def lufs(x):                                                        # BS.1770 K-weighted integrated loudness (gated)
    from scipy.signal import lfilter
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585]
    b2, a2 = [1, -2, 1], [1, -1.99004745483398, .99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0); blk = int(.4 * SR); hop = int(.1 * SR)
    ms = np.array([np.mean(np.sum(y[i:i + blk] ** 2, 1)) for i in range(0, len(y) - blk, hop)])
    l = -.691 + 10 * np.log10(ms + 1e-12); ms = ms[l > -70]; l0 = -.691 + 10 * np.log10(ms.mean()) - 10
    ms = ms[-.691 + 10 * np.log10(ms + 1e-12) > l0]; return -.691 + 10 * np.log10(ms.mean())
def limit2(x, ceil, look=.004):                                   # linked stereo look-ahead limiter
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    n = int(look * SR); m = maximum_filter1d(np.abs(x).max(1), size=2 * n + 1)
    g = uniform_filter1d(np.minimum(1, ceil / np.maximum(m, 1e-9)), size=n); return x * g[:, None]
stems = {'voice': voice, 'chalk+fx': fx * .9, 'score': mus * .8 * duck}
mix = sum(stems.values()).astype(np.float64)
raw = {k: lufs(v.astype(np.float64)) for k, v in stems.items()}
for _ in range(4):
    mix *= 10 ** ((-16 - lufs(mix)) / 20); mix = limit2(mix, .6)
over = soxr.resample(mix, SR, SR * 4); tp = 20 * np.log10(np.abs(over).max() + 1e-12)
if tp > -2.0: mix *= 10 ** ((-2.0 - tp) / 20)
mix = mix[:N].astype(np.float32)
if len(mix) < N: mix = np.pad(mix, ((0, N - len(mix)), (0, 0)))
sf.write(os.path.join(HERE, 'mix.wav'), mix, SR, subtype='PCM_24')
g0 = lufs(mix.astype(np.float64)) - lufs(sum(stems.values()).astype(np.float64))
print(f'mix.wav  {DUR:.2f} s  {lufs(mix.astype(np.float64)):.1f} LUFS')
print('stems (relative, LUFS):', {k: round(v + g0, 1) for k, v in raw.items()})
