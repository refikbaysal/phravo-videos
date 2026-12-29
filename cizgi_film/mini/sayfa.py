"""Yeni filmler sayfasi. python3 sayfa.py CIKTI_KLASORU : bitmis filmlerden (gece/ID.mp4 + rapor) index.html, afis/ ve f/ olusturur"""
import os, sys, json, re, ast, subprocess, shutil
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]; os.makedirs(O+'/afis', exist_ok=True); os.makedirs(O+'/f', exist_ok=True)
DIZI = json.load(open(D+'/filmler.json')); top = 0; cik = []
for d in DIZI:
    fs = []
    for x in d['filmler']:
        v = f"{D}/{x['id']}.mp4"
        if not x.get('hazir') or not os.path.exists(v): continue
        m = re.search(r'^KAPAK\s*=\s*(\d+)', open(f"{D}/{x['id']}.py").read(), re.M); k = x.get('kapak') or int(m.group(1)); a = f"{O}/afis/{x['id']}.jpg"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str((k-1)/24), '-i', v, '-frames:v', '1', '-vf', 'scale=720:-2', '-q:v', '3', a], check=True)
        if not os.path.exists(f"{O}/f/{x['id']}.mp4") or os.path.getsize(f"{O}/f/{x['id']}.mp4") != os.path.getsize(v): shutil.copy(v, f"{O}/f/{x['id']}.mp4")
        sn = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout); b = os.path.getsize(v); top += b; fs.append(dict(id=x['id'], ad=x['ad'], m=x['m'], sn=round(sn), b=b))
    if fs: cik.append(dict(ad=d['ad'], m=d['m'], z=d['z'], y=d['y'], filmler=fs))
h = open(os.path.dirname(D)+'/gece/sayfa_sablon.html').read().replace('/*VERI*/[]', json.dumps(cik, ensure_ascii=False).replace('</', '<\\/')); h = h.replace('Gece çizgi filmleri', 'Mini çizgi filmler').replace('background:#ffcf3f', 'background:#ff9cc0'); open(O+'/index.html', 'w').write(h); print(sum(len(d['filmler']) for d in cik), 'film', round(top/1e6, 1), 'MB')
