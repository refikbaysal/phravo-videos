"""ORNEK: domates ziplar, konar, guler"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]
fon('#25b9d6', '#25b9d6')
A = Karakter('dom', lambda P: ell(P, (0, 0, .60), (.56, .50, .58)), (-.7, -.6, -.1), (.7, .6, 1.4), .03, plastik('dm', '#ff4a3d'), yuz=(0, .72), aral=.18, gr=.15, agz=.28, agw=.12, iris='mavi', kapak='#e03a30', kol=(.50, .56), bacak=(.17, .12))
SAP = A.tak(sphere('sap', .16, plastik('sp', '#3fb54a'), None, (0, 0, 1.16), scale=(1, 1, .4)))
TZ = Toz(8, '#ffffff', .10)
def pose(f):
    camera((0, -7.2, 1.15), (0, 0, .92), 26, fst=9); studyo_isik()
    z, e = zipla(f, 30, 16, .7); hava = z > .02
    A.pose((0, 0, z), ez=e+.02*sn(f*.2), lid=kirp(f, 12, 80, 150), mo=k_(f, (24, 0), (32, 1.1), (60, .7), (90, 0)), mc=1, pup=.55, L=(-.72, -.25, 1.15 if hava else .42), R=(.72, -.25, 1.15 if hava else .42)); TZ(f, 46, (0, -.2, .05), 1.)
if __name__ == '__main__': calistir(pose)
