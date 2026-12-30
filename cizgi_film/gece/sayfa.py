"""Yeni filmler sayfasi. python3 sayfa.py CIKTI_KLASORU : bitmis filmlerden (gece/ID.mp4 + rapor) index.html, afis/ ve f/ olusturur"""
import os, sys, json, re, ast, subprocess, shutil
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]; os.makedirs(O+'/afis', exist_ok=True); os.makedirs(O+'/f', exist_ok=True)
def hafif(v, c):
    sn = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout); br = str(int((30e6*8/sn-200e3)*.985)); o = ['ffmpeg', '-y', '-v', 'error', '-i', v, '-vf', 'hqdn3d=1:1:2:2', '-c:v', 'libx264', '-b:v', br, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-passlogfile', c+'.log']
    subprocess.run(o+['-preset', 'medium', '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True); subprocess.run(o+['-preset', 'slow', '-pass', '2', '-c:a', 'copy', '-movflags', '+faststart', c], check=True); [os.remove(c+'.log'+e) for e in ('-0.log', '-0.log.mbtree') if os.path.exists(c+'.log'+e)]
DIZI = json.load(open(D+'/filmler.json')); top = 0; cik = []
for d in DIZI:
    fs = []
    for x in d['filmler']:
        v = f"{D}/{x['id']}.mp4"
        if not x.get('hazir') or not os.path.exists(v): continue
        m = re.search(r'^KAPAK\s*=\s*(\d+)', open(f"{D}/{x['id']}.py").read(), re.M); k = x.get('kapak') or int(m.group(1)); a = f"{O}/afis/{x['id']}.jpg"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str((k-1)/24), '-i', v, '-frames:v', '1', '-vf', 'scale=720:-2', '-q:v', '3', a], check=True)
        c = f"{O}/f/{x['id']}.mp4"
        if os.path.getsize(v) > 31e6:       # sayfa dosya siniri 32 MiB: iki gecisli hafif surum (hazirsa yeniden kodlama)
            if not os.path.exists(c) or os.path.getsize(c) > 31e6 or os.path.getmtime(c) < os.path.getmtime(v): hafif(v, c)
        elif not os.path.exists(c) or os.path.getsize(c) != os.path.getsize(v): shutil.copy(v, c)
        sn = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout); b = os.path.getsize(c); top += b; fs.append(dict(id=x['id'], ad=x['ad'], m=x['m'], sn=round(sn), b=b))
    if fs: cik.append(dict(ad=d['ad'], m=d['m'], z=d['z'], y=d['y'], filmler=fs))
h = open(D+'/sayfa_sablon.html').read().replace('/*VERI*/[]', json.dumps(cik, ensure_ascii=False).replace('</', '<\\/')); open(O+'/index.html', 'w').write(h); print(sum(len(d['filmler']) for d in cik), 'film', round(top/1e6, 1), 'MB')
