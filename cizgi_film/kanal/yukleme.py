"""YouTube yukleme listesi: her film icin asil video, kapak, baslik, aciklama ve yayin saati (Turkiye).
python3 kanal/yukleme.py 2027-01-04   -> kanal/yukleme.json (ilk gun 3 film, sonra gunde 1; ikinci deger verilirse ayda en cok o kadar film)"""
import sys, os, json, datetime as dt, subprocess
from concurrent.futures import ThreadPoolExecutor
ilk = dt.date.fromisoformat(sys.argv[1]); AYLIK = int(sys.argv[2]) if len(sys.argv) > 2 else 999; sys.argv = ['x', '/yok']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kur import DIZI, yol, film
D = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(D)
U = 'https://raw.githubusercontent.com/refikbaysal/phravo-videos/claude/gallant-johnson-1zo73j/cizgi_film/'
L = sorted((dict(film(d, n, x), dizi=d[0]) for d in DIZI for n, x in enumerate(d[4], 1)), key=lambda f: f['g']); P, say, ay = [], {}, {}
for f in L:
    t = ilk + dt.timedelta(f['g']-1); k = say[f['g']] = say.get(f['g'], 0)+1
    if ay.get((t.year, t.month), 0) >= AYLIK: t = (t.replace(day=1) + dt.timedelta(32)).replace(day=1)
    ay[(t.year, t.month)] = ay.get((t.year, t.month), 0)+1; saat = {1: '12:00', 2: '15:00', 3: '18:00'}[k] if f['g'] == 1 else '18:00'
    P.append(dict(id=f['id'], dizi=f['dizi'], baslik=f['t'], aciklama=f['a'], baslik_en=f['en'], aciklama_en=f['a'].split('\n\n')[2]+'\n\nWordless 3D animated short.\n\n'+f['a'].split('\n\n')[-1], etiketler=['çizgi film', 'animasyon', '3D animasyon', 'sözsüz çizgi film', f['dizi'] if f['dizi'] != 'Tek filmler' else 'kısa film'], dosya=os.path.relpath(yol(f['id']), K), video=U+os.path.relpath(yol(f['id']), K), kapak=f"{U}kapak/{f['id']}_dikey.jpg", yayin=f'{t}T{saat}', saat_dilimi='Europe/Istanbul', cocuklara_ozel=True, gorunurluk='public', tur='short'))
def bak(u): return subprocess.run(['curl', '-sIL', '-m', '40', '-o', '/dev/null', '-w', '%{http_code} %header{content-length}', u], capture_output=True, text=True).stdout.split()
with ThreadPoolExecutor(6) as q: R = list(q.map(bak, [p[k] for p in P for k in ('video', 'kapak')]))
for p, v, c in zip(P, R[::2], R[1::2]):
    y = os.path.join(K, p['video'][len(U):]); assert v == ['200', str(os.path.getsize(y))] and c[0] == '200', (p['id'], v, c); assert os.path.getsize(y) < 100e6 and len(p['baslik']) <= 100 and len(p['aciklama']) < 5000
    print(p['yayin'], f"{os.path.getsize(y)/1e6:4.0f} MB", p['dizi'], '|', p['baslik'])
assert len({p['yayin'] for p in P}) == len(P) == 21; json.dump(P, open(D+'/yukleme.json', 'w'), ensure_ascii=False, indent=1); print(len(P), 'film hazir')
