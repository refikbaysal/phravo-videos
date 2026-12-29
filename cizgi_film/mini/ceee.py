"""CE-EE: turuncu kedi yavrusu gozlerini kapatip acar, her acista baska bir yuz; son acista gozluk ve biyik takmistir"""
from studyo import *
KARE = 204; POZ = [(1, 1.)]; KAPAK = 187
fon('#3d5bf0', '#3d5bf0')
A = Karakter('ked', lambda P: smin(ell(P, (0, 0, .62), (.60, .50, .60)), ell(P, (0, 0, .34), (.52, .46, .33)), .2), (-.8, -.7, -.1), (.8, .7, 1.4), .03, plastik('kdm', '#ff9a2b'), yuz=(0, .78), aral=.20, gr=.155, agz=.29, agw=.14, iris='yesil', kapak='#ef8519', kol=(.52, .50), bacak=(.20, .12), kolr=.075, elr=.175, elm=plastik('elk', '#fff0d8'), aym=plastik('ayk', '#fff0d8'))
for k in (-1, 1):
    for r, m, y in ((.20, '#ff9a2b', 0), (.12, '#ffc2cf', -.055)): o = donel('kul', [(0, r*1.75), (r*.16, r*1.62), (r*.75, r*.3), (r, -.12), (0, -.14)], plastik('klm%s%d' % (m[1:4], k), m), None, 32); A.tak(o); o.scale = (1, .55, 1); o.location = (k*.34, -.02+y, 1.08); o.rotation_euler = (0, k*.38, 0)
BUR = A.tak(sphere('bur', .05, plastik('brm', '#ff5d7d'), None, (0, A.yuzey(0, .62)-.01, .625), 20, (1.3, .7, .9)))
GOZ = empty('gozl'); A.tak(GOZ); GOZ.location = (0, 0, .79); _gm = plastik('gzm', '#15131f'); _bm = plastik('bym', '#5a2f16')
for k in (-1, 1): sphere('cm', .20, _gm, GOZ, (k*.215, -.66, 0), 40, (1.05, .22, .86)); sphere('pr', .035, m_hl, GOZ, (k*.215-.07, -.712, .07), 14, (1.7, .3, .8)).rotation_euler = (0, -.6, 0)
tube('kop', [(-.10, -.67, .04), (0, -.69, .07), (.10, -.67, .04)], .026, _gm, GOZ)
BIY = empty('biyk'); A.tak(BIY); BIY.location = (0, A.yuzey(0, .57)-.075, .575)
for k in (-1, 1): sphere('by', .085, _bm, BIY, (k*.085, 0, 0), 24, (1.25, .55, .72)); sphere('by2', .05, _bm, BIY, (k*.205, .02, .045), 20, (1.5, .6, .7)).rotation_euler = (0, -k*.6, 0)
KP = [(5, 27), (51, 69), (93, 111), (135, 171)]
YZ = [dict(mo=1.05, mc=1., pup=.62, kasy=.7), dict(mo=1.25, mc=.2, mw=.75, pup=.30, kasy=1.3), dict(mo=.75, mc=1., mw=1.35, mutlu=True, lid=1.), dict(mo=.80, mc=1., kasy=1.1, mz=-.45)]
def pose(f):
    camera((0, -7.6, 1.15), (0, 0, .90), 26, fst=9); studyo_isik((0, 0, .9))
    c = 0.; i = -1; ac = 0.
    for j, (a, b) in enumerate(KP):
        c = max(c, yum(f, a, a+8)*(1-yum(f, b, b+4)))
        if f >= b: i = j; ac = back(ur(f, b, b+6)); ge = f-b
    y = dict(mo=.35, mc=1.) if i < 0 else dict(YZ[i]); kal = max(0., 1-c*1.6)
    son_ = f >= 171; goz1 = yum(f, 149, 153)*(1-yum(f, 159, 163))       # tek gozle dikizler
    if c > .5: y = dict(mo=0., mc=.9 if (f % 200) < 145 else 1.)
    dil = 0
    el = []
    for k in (-1, 1):
        ac_ = Vector((k*.80, -.30, .98+.05*sn(f*.5))) if (i >= 0 and ge < 20 and c < .5) else Vector((k*.70, -.28, .44)); 
        if son_ and f >= 171: ac_ = Vector((.80, -.36, 1.02+.03*sn(f*.6))) if k > 0 else Vector((-.60, -.44, .36))
        kap = Vector((k*.20, -.74, .77)); 
        if k > 0: kap = kap+Vector((.12, .02, -.26))*goz1
        el.append(tuple(ac_.lerp(kap, c)))
    ez = .02*sn(f*.25)-.05*c+(.16*math.exp(-ge*.22)*cs(ge*.55) if i >= 0 and c < .5 else 0)
    A.pose((0, 0, 0), yan=(.05*sn(f*.4)*(1-c) if i < 3 else .07*sn((f-171)*.33)), ez=ez, L=el[0], R=el[1], gx=.35*goz1, **{**dict(lid=kirp(f, 41, 85)), **y})
    show(tree(GOZ)[1:]+tree(BIY)[1:], son_); GOZ.rotation_euler = (0, .02*sn(f*.4), 0)
if __name__ == '__main__': calistir(pose)
