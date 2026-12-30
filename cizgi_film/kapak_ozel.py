"""Filmden bir anin kapaga uygun kadrajla cizimi (yaziya yer acar).  IPLIK=2 python3 kapak_ozel.py FILM CIKTI [genislik] [ornek]
   Yazi ve renk: kapak_gece.py. K: film -> (kare, kamera yeri, hedef, dikey aci, kamera ayarlari)"""
import sys, os, importlib; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, D+'/gece']
FILM, OUT = sys.argv[1:3]; GEN, ORN = (sys.argv[3:]+['270', '8'][len(sys.argv)-3:])[:2]
K = dict(koyun4=(191, (.02, -4.75, 1.10), (.02, -.05, 1.00), 29.6, dict(fst=5.)),
         sicacik6=(470, (.12, -5.6, 1.10), (.06, .1, 1.18), 41., dict(foc=5.2, fst=3.2)),
         inek1=(290, (.05, -9.6, 1.55), (-.10, 0, 2.30), 34., dict(fst=5)))
f, yer, hedef, aci, ek = K[FILM]; sys.argv = ['x', OUT, str(f), GEN, ORN]; m = importlib.import_module(FILM); m.cam.clip_end = 700
def poz(k): m.pose(k); m.camera(yer, hedef, aci, **ek)
if __name__ == '__main__': m.calistir(poz)
