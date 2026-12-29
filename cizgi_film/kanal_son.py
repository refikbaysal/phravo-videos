"""kanal.py EXR'larini renklendirir, profil ve afis (2560x1440) olarak kaydeder.  python3 kanal_son.py KLASOR CIKTI"""
import sys, os; A, B = sys.argv[1:3]; sys.argv = ['x', '/yok', B]
import numpy as np, cv2; from PIL import Image
from kapak_yazi import renk, oku, yazi
def ac(p, poz, doy, W, H): x = (renk(oku(p), poz, doy)[..., ::-1]*255+.5).astype(np.uint8); return Image.fromarray(x).resize((W, H), Image.LANCZOS)
if os.path.exists(A+'/p.exr'): ac(A+'/p.exr', 1.0, 1.18, 1000, 1000).save(B+'/profil.jpg', quality=95, subsampling=0)
if os.path.exists(A+'/a.exr'):
    a = ac(A+'/a.exr', 1.0, 1.18, 2560, 1440); a.save(B+'/afis_yazisiz.jpg', quality=94, subsampling=0)
    b = yazi(a, '#fff36b', '#ffa51e', '#2a0a5e', ['TOPAK'], (.5, .447, .136, -3)); b = yazi(b, '#ffffff', '#e4dcff', '#2a0a5e', ['ÇİZGİ FİLM'], (.5, .562, .060, -3)); b.save(B+'/afis.jpg', quality=94, subsampling=0); print(os.path.getsize(B+'/afis.jpg')//1024, 'KB')
