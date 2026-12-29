"""EKSI: mavi minik yaratik limonu yalar, yuzu burusur, saci dikilir, titrer; toparlanir... ve hemen bir daha yalar"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]; KAPAK = 61
fon('#ff6f9f', '#ff6f9f')
A = Karakter('mav', lambda P: smin(ell(P, (0, 0, .56), (.58, .50, .54)), ell(P, (0, 0, .98), (.44, .40, .36)), .25), (-.8, -.7, -.1), (.8, .7, 1.6), .03, kece('mvm', '#2f8cf5', '#49a4ff'), yuz=(0, .90), aral=.185, gr=.155, agz=.30, agw=.13, iris='amber', kapak='#2476d8', kol=(.50, .62), bacak=(.20, .12))
SAC = []
for i, (x, a) in enumerate(((-.16, -.55), (-.05, -.18), (.06, .18), (.17, .55))):
    g = empty('sacg'); g.location = (x, .02, 1.28-abs(x)*.35); A.tak(g); o = sphere('sac', .055, plastik('sacm%d' % i, '#ffd23a'), g, (0, 0, .13), 20, (1, 1, 2.6)); SAC.append((g, a))
LIM = empty('lim'); donel('kab', [(0, -.055), (.25, -.055), (.285, -.03), (.285, .03), (.25, .055), (0, .055)], plastik('kabm', '#ffd400'), LIM, 48).rotation_euler = (pi/2, 0, 0)
donel('ic', [(0, -.062), (.235, -.062), (.235, .062), (0, .062)], pbr('icm', '#fffbe0', .5), LIM, 48).rotation_euler = (pi/2, 0, 0)
for k in range(8):
    a = k*TAU/8; o = sphere('dil', .1, plastik('dlm', '#ffe95a') if k == 0 else bpy.data.materials['dlm'], LIM, (.138*sn(a), -.05, .138*cs(a)), 20, (.42, .30, .92)); o.rotation_euler = (0, a, 0)
DIL = sphere('yala', .1, m_dil, None, (0, 0, 0), 24, (.85, 1.5, .42))
TER = [sphere('dam', .045, plastik('damm', '#c9f2ff'), None, (0, 0, 0), 14, (1, 1, 1.4)) for _ in range(6)]
def eks(f, a, b): return back(ur(f, a, a+5))*(1-yum(f, b-9, b)) if a <= f < b else 0.
def pose(f):
    camera((0, -7.9, 1.2), (0, 0, .98), 26, fst=9); studyo_isik((0, 0, 1))
    y1, y2 = kirp(f, 41, n=9), kirp(f, 169, n=9); yal = min(1, 1.25*max(y1, y2)); e = max(eks(f, 53, 122), .95*eks(f, 181, 212)); ti = e*(.03*sn(f*2.4)+.02*sn(f*3.7)); mut = yum(f, 122, 130)*(1-yum(f, 150, 156))
    yak = yum(f, 17, 37)*(1-yum(f, 49, 57))+yum(f, 151, 165)*(1-yum(f, 177, 184)); mer = yum(f, 5, 13)*(1-yum(f, 33, 39))
    R = Vector((.70, -.42, .80+.12*mer)).lerp(Vector((.30, -.84, .33)), yak); R = R.lerp(Vector((.76, -.35, .50)), min(1, e)*(1-.0)); L = Vector((-.72, -.22, .48)).lerp(Vector((-.80, -.25, 1.20)), min(1, e)).lerp(Vector((-.62, -.40, .30)), .0)
    if e > .05: L += Vector((.04*sn(f*2.9), 0, .05*sn(f*2.2))); R += Vector((.03*sn(f*2.7), 0, .03*sn(f*3.1)))
    A.pose((ti, 0, 0), ez=.03*sn(f*.25)*(1-min(1, e))-.17*e+.04*yal, yan=ti*1.5, egil=.10*yak-.08*e, by=.05*yak, L=tuple(L), R=tuple(R), lid=max(min(1, e*1.05), kirp(f, 9, 135), .30*yal), mutlu=False if mut < .5 else True,
           mo=max(.55*yal, .32*mer*yum(f, 13, 19), .95*mut, .34*min(1, e)*(1+.35*sn(f*2.2))), mc=0. if e > .1 else 1., mw=1-.52*min(1, e)-.25*yal, mz=.45*e, kas=-1.5*min(1, e)-.1*mer, kasy=-.9*min(1, e)+.8*mer+.6*mut, pup=.55+.15*mer, gx=.55*mer*(1-yak)+.25*yak, gz=-.35*yak-.15*mer)
    for i, (g, a) in enumerate(SAC): g.rotation_euler = (0, a*(1.25-1.05*min(1, e))+.10*sn(f*.25+i)*(1-min(1, e))+.09*e*sn(f*2.6+i*2), 0); g.scale = (1, 1, 1+.75*e)
    LIM.scale = (.80,)*3; LIM.location = R+Vector((.02, -.14, .16)); LIM.rotation_euler = (0, .15*sn(f*.12)-.35*min(1, e), 0)
    show([DIL], yal > .08); mz_ = A.dunya((.05, -.50, .60)); DIL.location = mz_+Vector((.06*yal, -.10*yal, -.01+.05*sn(ur(f, 33, 49)*pi) if f < 100 else .02)); DIL.scale = (max(yal, .05), max(yal, .05), max(yal, .05)); DIL.rotation_euler = (-.25, 0, -.45)
    for i, o in enumerate(TER): t = ((f-57+i*5) % 26)/26; v = 57+i*3 <= f < 112 or f >= 185+i*2; show([o], v and .04 < t < .9); s = -1 if i % 2 else 1; o.location = (s*(.48+.42*t), -.25, 1.30+.75*t-1.25*t*t+.05*i); o.rotation_euler = (0, s*(.6+t), 0)
if __name__ == '__main__': calistir(pose)
