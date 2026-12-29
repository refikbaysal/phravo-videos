#!/bin/bash
# bitmis filmi olcer: sure, boyut, ses, parlaklik ziplamasi, en buyuk hareket kareleri
for f in "$@"; do python3 - "$f" <<'P'
import sys,cv2,numpy as np,subprocess,re
v='/home/user/phravo-videos/cizgi_film/mini/%s.mp4'%sys.argv[1]; c=cv2.VideoCapture(v); L=[];n=0
while 1:
    ok,x=c.read()
    if not ok: break
    if n%2==0: L.append(cv2.resize(x,(54,96),interpolation=3).astype(float))
    n+=1
m=[a.mean() for a in L]; d=np.abs(np.diff(m)); k=int(d.argmax()); D=[np.abs(a-b).mean() for a,b in zip(L,L[1:])]; h=[int(i)*2+3 for i in np.argsort(D)[-4:]]
o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]; P=re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1]
print(f'{sys.argv[1]:10s} {n} kare {int(c.get(3))}x{int(c.get(4))} ses {I} LUFS tepe {P} | parlaklik {min(m):.0f}-{max(m):.0f}, en buyuk sicrama {d.max():.1f} @ {k*2+3} | hizli anlar {sorted(h)}')
P
done
