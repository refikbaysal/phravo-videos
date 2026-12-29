"""MINI STUDYO: 10 saniyelik tek espri filmleri. Hafif, tek renkli fon; her cizim 2 kare tutulur (12 cizim/sn).
from studyo import *  ;  fon('#ustrenk', '#yerrenk')  ;  def pose(f): ... (f = 1..240, 24 fps)  ;  if __name__ == '__main__': calistir(pose)"""
import sys, os; _E = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_E, os.path.dirname(_E)]
from atolye import *
import atolye as _AT
def fon(ust, yer=None):
    """dikissiz stüdyo fonu: yukarida ust rengi, asagida yer rengi (verilmezse ayni renk). Canli, doygun renkler sec; karakterle ZIT olsun"""
    yer = yer or ust; gok('fon_', [(0, yer), (.06, yer), (.30, ust), (1, ust)], ust, 0., 1.05)
    return zemin('yer_', lambda x, y: 0*x, pbr('yerm', yer, .9, Emission_Color=yer, Emission_Strength=.38), (-30, 30), (-9, 60), (4, 4))
def studyo_isik(c=(0, 0, 1), **k): isik(c, **{**dict(key=330, kr='#ffeeda', fill=120, fr='#cfd8ff', rim=280, rr='#ffe6c8', amb=.70, ar='#eae6ff', olcek=1.2), **k})
