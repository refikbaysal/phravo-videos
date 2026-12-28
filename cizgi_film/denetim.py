"""Otomatik denetim: python3 denetim.py FILM.mp4 film.py KONTAK_ONEK [KESMELER virgullu]  -> rapor + ONEK_0.jpg.. (her biri 24 kare) + ONEK_kesme.jpg (kesmelerin oncesi/sonrasi)
film.py icinde  KESME = (62, 112, ...)  varsa oradan okur (planin SON karesi)."""
import sys, re, ast, subprocess, json, numpy as np, cv2
V, FL, O = sys.argv[1:4]; t = open(FL).read(); m = re.search(r'^KESME\s*=\s*(.+?)(?:\s+#.*)?$', t, re.M); K = tuple(ast.literal_eval(m.group(1))) if m else ()
j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V], capture_output=True, text=True).stdout); s = {x['codec_type']: x for x in j['streams']}; v = s['video']; S = []
def sorun(x): S.append(x); print('  SORUN:', x)
sure = float(j['format']['duration']); print(f"{V}: {v['width']}x{v['height']} {v['r_frame_rate']} {sure:.2f} sn {int(j['format']['size'])/1e6:.1f} MB")
if (v['width'], v['height']) != (1080, 1920): sorun('boyut')
if not 20 <= sure <= 40.2: sorun('sure 20-40 sn disinda')
if 'audio' not in s: sorun('ses yok')
c = cv2.VideoCapture(V); I, big = [], {}; n = 0
while True:
    ok, x = c.read()
    if not ok: break
    n += 1; I.append(cv2.resize(x, (216, 384), interpolation=cv2.INTER_AREA))
A = np.array([i.mean() for i in I]); D = np.array([0]+[np.abs(I[k].astype(int)-I[k-1]).mean() for k in range(1, n)]); print('kare', n, 'kesme', K, 'plan ort parlaklik', [int(A[a:b].mean()) for a, b in zip((0,)+K, K+(n,))])
for k in range(1, n):
    if k not in K and abs(A[k]-A[k-1]) > 6: sorun(f'kesme disi parlaklik sicramasi {k}->{k+1}: {A[k-1]:.0f}->{A[k]:.0f}')
    if k not in K and D[k] > max(22, 5*np.median(D[max(1, k-6):k+7])): sorun(f'kesme disi goruntu sicramasi {k}->{k+1} (fark {D[k]:.0f})')
for a in K:
    if a < n and (abs(A[a]-A[a-1]) > 70): print('  uyari: kesmede buyuk parlaklik farki', a, int(A[a-1]), int(A[a]))
kar = [k+1 for k in range(n) if A[k] < 8]; pat = [k+1 for k in range(n) if A[k] > 225]; don = 0; dn = []
for k in range(1, n):
    don = don+1 if D[k] < .12 else 0
    if don == 14: dn.append(k-12)
if [k for k in kar if 12 < k < n-24]: sorun(f'ortada karanlik kareler {kar[:8]}')
if pat: sorun(f'patlamis kareler {pat[:8]}')
if dn: sorun(f'0.6 sn+ tamamen donuk: {dn}')
o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', V, '-af', 'ebur128=peak=true,silencedetect=n=-45dB:d=1.2', '-f', 'null', '-'], capture_output=True, text=True).stderr; L = float(o.split('I:')[-1].split('LUFS')[0]); P = float(o.split('Peak:')[-1].split('dBFS')[0]); print(f'ses {L:.1f} LUFS tepe {P:.1f} dBFS sessizlik {re.findall(r"silence_start: ([0-9.]+)", o)}')
if not -16.5 < L < -12: sorun('ses duzeyi')
if P > -.8: sorun('ses tepesi')
def et(i): x = cv2.resize(I[i], (216, 384)).copy(); [cv2.putText(x, str(i+1), (5, 22), 0, .65, q, w) for q, w in (((0, 0, 0), 4), ((0, 255, 255), 2))]; return x
ix = np.linspace(0, n-1, 72).astype(int)
for p in range(3): cv2.imwrite(f'{O}_{p}.jpg', np.vstack([np.hstack([et(i) for i in ix[p*24+r*8:p*24+r*8+8]]) for r in range(3)]))
if K: X = [np.vstack([et(a-1), et(min(n-1, a))]) for a in K]; cv2.imwrite(f'{O}_kesme.jpg', np.hstack(X))
print('SONUC:', 'TEMIZ' if not S else f'{len(S)} sorun')
