KARE = 944; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# ana ezgi: 1765 oncesinden halk ezgisi "Baa Baa Black Sheep" (kamu mali)
U = lambda f: T(f+14)      # 2. plandan sonraki plan kareleri
A1 = [(60, 2), (60, 2), (67, 2), (67, 2), (69, 1), (71, 1), (72, 1), (69, 1), (67, 4)]; A2 = [(65, 2), (65, 2), (64, 2), (64, 2), (62, 2), (62, 2), (60, 4)]
def tema(P, t0, b, g=.2, ins=None, o=0, rv=.25, pan=.12):
    for k, (m, d) in enumerate(P): add((ins or (lambda m: pluck(m, .45)))(m+o), t0, g, pan*(-1)**k, rv); t0 += d*b
    return t0
def mee(t0, ton=420, d=.45, g=.22, pan=0., egim=.9): n = tt(d); x = hece('e', ton, ton*egim, d, .01, .06)*(.62+.38*np.sign(np.sin(TAU*11*n))*np.minimum(1, n/.08)); add(alcak(x, 3800), t0, g, pan, .2)
def cin(t0, g=.07, pan=0.): t = tt(.5); add(sum(np.sin(TAU*f*t)*a for f, a in ((2350, 1), (3520, .4), (4710, .2)))*np.exp(-t*11)*np.minimum(t/.002, 1), t0, g, pan, .35)
def tep(f0, f1, adim, g=.16, pan=0., p=170): [add(pat(p*(1+.15*(k % 2)), .08), T(f0)+k*adim/24, g, pan, .08) for k in range(int((f1-f0)/adim))]
def kus(t0, g=.03, pan=0., h=1.): [add(vizz(2300*h, 3000*h, .07, 25, .05), t0+k*.11, g, pan, .4) for k in range(3)]
def tel(t0, m=52, d=.8, g=.22, pan=0.): t = tt(d); f = hz(m)*(1+.025*np.exp(-t*9)*np.sin(TAU*13*t)); p = TAU*np.cumsum(f)/SR; add(sum(np.sin(p*k)/k*np.exp(-t*(2.6+1.3*k)) for k in range(1, 9))*np.minimum(t/.002, 1)*np.minimum(1, (d-t)/.05), t0, g, pan, .2)      # gerilen ip
def firr(f0, f1, g=.05, a=900, b=2200, pan=0., hz_=26):      # sokulen yun: hizlanan minik tiklar
    d = (f1-f0)/24; n = int(d*hz_); [add(tik(a*(b/a)**(k/n), .03), T(f0)+k*d/n, g*(.8+.3*(k % 2)), pan, .05) for k in range(n)]
def hart(t0, g=.32, pan=0., n=3): x = load('kitir')[:int(.26*SR)]; add(kes(x, len(x)/SR-.001, .002, .03), t0, g, pan, .08); add(pat(190, .07), t0, g*.8, pan, .05)
def cigne(f0, f1, g=.10, pan=0., h=1.2):
    x = load('kitir')[int(.02*SR):int(.17*SR)]; x = np.interp(np.arange(0, len(x), h), np.arange(len(x)), x); x = alcak(x, 5200); p = 2*np.pi/1.05/24; [add(kes(x, len(x)/SR-.001, .004, .03), U(f0)+k*p, g*(.8+.3*(k % 2)), pan, .05) for k in range(int((f1-f0)/24/p))]
def ruzgar(t0, d, g, a=500): x = alcak(rng.normal(0, 1, int(d*SR)), a); n = tt(d)[:len(x)]; add(x/np.abs(x).max()*np.sin(np.pi*n/d)**.8*(.7+.3*np.sin(TAU*.8*n)), t0, g, 0, .1)
# 1 atlayis, civi (kare 1-58)
[kus(T(f), .022, pn, h) for f, pn, h in ((2, -.5, 1.1), (44, .5, 1.))]; tep(1, 5, 2, .16, .1); add(vus(.40, 300, 1900), T(5), .30, .2); konus(T(6), 'yiii-hu!', 430, .26, .1, .20); cin(T(6), .05, .1)
uku(AK['C'][1:], T(1), .16); uku(AK['F'][1:], T(9), .14, True); add(tik(1900, .07), T(14), .24, .3); tel(T(14), 64, .5, .13, .3); add(pat(130, .14), T(24), .40, .1); add(bas(48, .3), T(24), .34); cin(T(24), .08); tep(27, 40, 3, .17, -.2)
firr(20, 36, .035, 900, 1500, -.1); [tel(T(f), m, 1.0, g, .25) for f, m, g in ((37, 57, .24), (47, 55, .12))]; add(vizz(330, 300, .85, 26, .015), T(38), .05, .3, .2); civ(T(50), .10, 1.5, .4)
# 2 kosu: ezgi pitircik, sokulme
b = .143; tema(A1, U(45), b, .27); [(add(bas(m, .24), U(45)+k*b*4, .42), uku(AK[c][1:], U(45)+k*b*4+b*2, .10), add(firca(), U(45)+k*b*4+b*2, .14, .3)) for k, (m, c) in enumerate(((48, 'C'), (43, 'G'), (53, 'F'), (48, 'C')))]
tep(59, 113, 3.0, .11, .1, 180); firr(60, 114, .050, 800, 2100, -.2, 30); mee(U(62), 520, .32, .16, -.35, 1.2); mee(U(78), 560, .36, .17, -.35, 1.25); [cin(T(f), .025, .15) for f in range(62, 112, 9)]; add(vus(.5, 200, 900), U(45), .10, -.2)
# 3 taa-daa ... pilop
firr(115, 129, .05, 1500, 2300, 0); add(vus(.30, 400, 1400), U(103), .22, -.2); add(pat(150, .14), U(111), .34); [add(steel(m, 1.0), U(112)+k*.055, .10, .1*(-1)**k, .4) for k, m in enumerate((60, 64, 67, 72))]; akor('C', U(112), .55, .10); konus(U(112), 'taa-daa!', 400, .24, 0, .15)
add(pop(330, .12), U(118), .34); add(sweep(700, 260, .30), U(119), .05, -.1); [add(hece('a', a, a*1.25, .20, .01, .12), U(120)+q, .13, pn, .2) for a, q, pn in ((300, 0, -.4), (430, .04, .3), (360, .08, .5))]; add(tik(1500), U(127), .07); add(tik(1500), U(132), .07, .1); [add(pluck(m, .5), U(f), .20, 0, .3) for f, m in ((136, 55), (142, 54), (147, 53))]; kus(U(125), .012, .6, .9); mee(U(138), 400, .30, .14, 0, 1.25)
# 4 kendine bakar, ciglik
[add(pluck(m, .35), U(f), .22, .1, .2) for f, m in ((151, 48), (155, 50), (159, 51))]; add(bas(43, .5), U(161), .30); add(sweep(280, 900, .26), U(162), .07, 0, .2); add(boing(260, .30), U(162), .12); add(tik(1500), U(157), .05)
ciglik(U(168), .55, 440, .30); mee(U(168), 700, .60, .16, 0, 1.15); add(gum(.6), U(168), .26); [add(tik(700+60*(k % 2), .03), U(173)+k*.055, .07) for k in range(8)]; add(vus(.45, 300, 2600), U(184), .34, .3); add(pat(120, .12), U(185), .28); [add(pat(230, .06), U(186)+k*.055, .15, .3) for k in range(5)]
# 5 cali, yaprak kurk
hs = lambda f, d, g, pan=0.: add(hisirt(d, 3), U(f), g, pan, .1)
hs(199, .35, .30); add(gum(.5), U(199), .24); hs(203, .5, .12); hs(209, .28, .24, -.1); hs(214, .3, .20, .1); [add(pluck(m, .25), U(f), .19, .15, .15) for f, m in ((203, 55), (206, 55), (209, 57), (212, 57), (215, 59), (218, 60))]; add(vizz(200, 420, .30, 12, .05), U(216), .08)
hs(222, .4, .34); add(vus(.35, 300, 1800), U(222), .24); [add(steel(m, .9), U(222)+k*.05, .10, .1*(-1)**k, .4) for k, m in enumerate((67, 71, 74, 79))]; konus(U(224), 'ta-daaa!', 430, .24, 0, .15); add(pat(140, .13), U(232), .34)
bb = .27; G0 = U(233)      # podyum
for k, c in enumerate(('C', 'C', 'F', 'G', 'C', 'C')): add(bas(AK[c][0], .22), G0+k*bb, .44); add(firca(), G0+(k+.5)*bb, .22, .3); uku(AK[c][1:], G0+(k+.5)*bb, .13); add(zil(), G0+(k+.5)*bb, .08, .3)
mel([72, 76, 79, 76, 77, 74, 72, 0, 79, 84], G0, bb/2, .20, lambda m: pluck(m, .3)); [konus(U(f), s_, tn, .13, pn, .22, .3) for f, s_, tn, pn in ((226, 'ooo', 250, -.4), (229, 'aaa', 330, .4))]; add(vus(.5, 300, 1200), U(240), .12); cin(U(264), .08, .2); add(steel(88, .8), U(264), .07, .2, .5)
# 6-7 hart hurt
for k in range(3): add(bas((48, 43, 48)[k], .2), U(269)+k*bb, .34); uku(AK[('C', 'G', 'C')[k]][1:], U(269)+(k+.5)*bb, .10)
konus(U(270), 'la-la-la', 420, .14, -.2, .18, .2); add(vizz(180, 260, .30, 8, .04), U(277), .08, .4); hart(U(287), .55, .15); hs(287, .3, .20, .1); add(tik(1500), U(291), .06, -.1); cigne(292, 345, .14, .35); mee(U(296), 380, .26, .13, -.2, 1.3); [add(pluck(m, .4), U(f), .18) for f, m in ((300, 60), (305, 59))]
hart(U(316), .48, -.3); hs(316, .25, .16, -.2); cigne(319, 346, .10, -.4, 1.1); hart(U(324), .48, -.2); hs(324, .25, .16, -.2); cigne(327, 346, .11, -.2, 1.6); [add(pluck(m, .5), U(f), .22, 0, .3) for f, m in ((329, 55), (333, 54))]; add(tik(1500), U(339), .06); add(kes(hece('o', 330, 210, .42, .01, .14), .41, .04, .15), U(334), .12)
# 8 karahindiba tarlasi: vals
w = .20
for k, c in enumerate(('F', 'C', 'G', 'C')): add(bas(AK[c][0], .4), U(347)+k*3*w, .32); [uku(AK[c][1:], U(347)+(k*3+q)*w, .09) for q in (1, 2)]; akor(c, U(347)+k*3*w, .8, .06)
mel([77, 81, 84, 79, 76, 72, 74, 79, 83, 84, 0, 0], U(347), w, .15, lambda m: box(m, 1.2), .2, .5); [add(vus(.28, 250, 1000), U(f), .16, pn) for f, pn in ((349, .2), (358, -.2), (367, .2), (376, 0))]; guldur(U(352), 5, 420, .16); guldur(U(369), 5, 430, .17); hs(352, 1.2, .08); add(pat(130, .14), U(385), .36); add(boing(200, .35), U(385), .13); [cin(U(f), .05) for f in (387, 390, 392)]
add(pop(260, .16), U(393), .34); add(vus(.3, 200, 1500), U(392), .22); sirilti(U(394), 6, 79, .07, .05); konus(U(396), 'taa!', 430, .20, 0, .22)
# 9 burnunda tohum
tema([(72, 2), (72, 2), (79, 2), (79, 2)], U(403), .08, .12, lambda m: box(m, 1.4), 0, .5); konus(U(404), 'hm-hm-hmm', 380, .11, 0, .16, .3); [add(box(m, .9), U(f), .06, .3-.06*i, .7) for i, (f, m) in enumerate(((406, 96), (409, 94), (412, 91), (415, 88)))]; add(tik(2600, .04), U(419), .13); add(tik(1500), U(423), .05)
add(hece('a', 330, 400, .20, .03, .2), U(425), .18); add(kes(hece('a', 330, 520, .42, .04, .22), .41, .02, .03), U(433), .26); add(vizz(180, 520, .55, 14, .04), U(431), .07); [add(pluck(m, .2), U(431)+k*.075, .13) for k, m in enumerate((55, 57, 59, 60, 62, 64, 65))]
# 10 HAPSU
x = rng.normal(0, 1, int(.42*SR)); x = x-alcak(x, 1500); n_ = tt(.42)[:len(x)]; add(x/np.abs(x).max()*np.exp(-n_*9)*np.minimum(1, n_/.004), U(446), .42, 0, .3); add(kes(hece('u', 620, 250, .34, .02, .2), .33, .004, .12), U(446), .42); add(gum(1.), U(446), .46); add(vus(.7, 400, 2600), U(446), .30)
sirilti(U(449), 8, 86, .055, .085); [add(box(m, 1.4), U(f), .05, .4*(-1)**i, .8) for i, (f, m) in enumerate(((464, 91), (470, 88), (477, 86), (485, 83), (494, 79)))]; konus(U(458), 'ooo', 380, .12, 0, .22, .3)
[add(piano(m, 2.4), U(f), .16, .1, .45) for f, m in ((470, 69), (478, 67), (486, 64), (496, 62))]; akor('Am', U(470), 1.5, .08); add(box(98, .6), U(494), .05); mee(U(484), 380, .42, .12, 0, .8)
# 11 aksam, usuyor
ruzgar(U(505), 2.2, .16, 520); akor('Am', U(507), 1.0, .10); akor('F', U(526), 1.1, .10); [add(piano(m, 2.6), U(f), .17, .1, .5) for f, m in ((507, 57), (513, 64), (519, 69), (526, 65), (533, 64), (540, 60))]
[add(tik(900+90*(k % 2), .025), U(509)+k*.062, .045, 0, .05) for k in range(24)]; [add(hisirt(.35, 5), U(f), .08, -.2) for f in (511, 530)]; aglat(U(521), 2, 400, .11); add(tik(1500), U(519), .03)
# 12 ipin ucu
akor('Am', U(547), .7, .07); [add(pluck(m, .5), U(f), .15, .1, .3) for f, m in ((549, 57), (554, 60))]; mee(U(551), 470, .28, .10, 0, .85); tel(U(562), 67, .7, .16, .2); add(vus(.2, 300, 1200), U(562), .12); add(steel(79, .7), U(567), .12, 0, .5); sirilti(U(567), 5, 79, .07, .055); mee(U(570), 520, .30, .18, 0, 1.3); add(pop(520, .1), U(567), .12)
akor('F', U(566), .5, .09); akor('G', U(577), .75, .11); konus(U(574), 'mm?', 230, .15, .4, .2); [mee(U(583+q), tn, .24, .15, pn, 1.1) for q, tn, pn in ((0, 330, .4), (3, 400, -.4))]; [add(pluck(m, .3), U(f), .17) for f, m in ((577, 55), (580, 59), (583, 62), (586, 65))]
# 13 gece orgusu: ezgi muzik kutusu, sis tikirtisi
b = .178; tema(A1, U(591), b, .20, lambda m: box(m, 1.6), 12, .5); tema(A1, U(591), b, .15, lambda m: pluck(m, .4), 0, .2); [akor(c, U(591)+k*b*4, b*4+.25, .10) for k, c in enumerate(('C', 'G', 'F', 'C'))]; [add(bas(m, .4), U(591)+k*b*4, .26) for k, m in enumerate((48, 43, 41, 48))]
[(add(tik(1250+260*(k % 2), .045), U(591)+k*.1138, .085, .25*(-1)**k, .15)) for k in range(27)]; [konus(U(f), s_, tn, .13, pn, .20, .3) for f, s_, tn, pn in ((600, 'mm-hm', 230, -.4), (618, 'hm-hm', 330, .4), (640, 'mmm', 470, -.2))]; konus(U(622), 'mmm', 140, .15, 0, .45, .3)
[add(vizz(4100, 4250, .06, 40, .02), U(594)+k*.52+q*.09, .008, .6, .3) for k in range(6) for q in range(3)]
# 14 sabah
[kus(U(f), .028, pn, h) for f, pn, h in ((668, .5, 1.), (679, -.5, 1.12), (693, .3, .95), (712, -.4, 1.05))]; akor('F', U(667), 1.0, .09); akor('C', U(688), 1.4, .11); [add(tik(900+90*(k % 2), .025), U(667)+k*.062, .035, 0, .05) for k in range(6)]
x = alcak(rng.normal(0, 1, int(.75*SR)), 1500); add(x/np.abs(x).max()*np.hanning(len(x)), U(675), .16, -.1, .1); [add(pluck(m, .4), U(675)+k*.085, .13, .1, .3) for k, m in enumerate((60, 62, 64, 65, 67, 69, 71, 72))]; add(kes(hece('a', 330, 260, .6, .01, .12), .59, .1, .25), U(692), .12); add(tik(1700), U(700), .08); add(tik(1900), U(704), .08); [add(pop(420+60*k, .09), U(706)+k*.045, .20, .2*(-1)**k) for k in range(4)]; add(vus(.25, 300, 1500), U(704), .16); konus(U(710), 'ooo-aa!', 420, .22, 0, .20, .3); sirilti(U(709), 6, 79, .08, .06)
# 15 popolar
for k, c in enumerate(('C', 'F', 'G', 'C')): add(bas(AK[c][0], .24), U(723)+k*.30, .42); add(firca(), U(723)+(k+.5)*.30, .20, .3); uku(AK[c][1:], U(723)+(k+.5)*.30, .13)
mel([67, 69, 71, 72, 74, 71, 72, 72], U(723), .15, .18, lambda m: pluck(m, .25)); guldur(U(735), 4, 260, .15, -.4); guldur(U(738), 4, 350, .14, .4); guldur(U(741), 4, 480, .14, 0); [add(boing(330+40*(k % 2), .12), U(727)+k*.21, .05) for k in range(4)]
# 16 kucak
b = .150; tema([(65, 2), (65, 2), (64, 2), (64, 2), (62, 2)], U(753), .165, .22, lambda m: piano(m, 2.2), 0, .5); tema([(65, 2), (65, 2), (64, 2), (64, 2), (62, 2)], U(753), .165, .12, lambda m: box(m, 1.6), 12, .5); [akor(c, U(753)+k*.66, .95, .13) for k, c in enumerate(('F', 'C', 'G'))]; add(vus(.3, 200, 1200), U(754), .16); add(pat(130, .14), U(761), .30); [konus(U(f), 'mmm', tn, .15, pn, .30, .3) for f, tn, pn in ((763, 230, -.4), (766, 330, .4), (769, 410, 0))]; sirilti(U(766), 7, 84, .055, .11); mee(U(780), 470, .30, .11, .2, 1.1)
# 17 yine cit
[(add(bas(m, .24), U(793)+k*.25, .34), uku(AK[c][1:], U(793)+k*.25+.125, .09)) for k, (m, c) in enumerate(((48, 'C'), (43, 'G')))]; tep(807, 813, 2, .14, .1); add(vus(.5, 300, 1700), U(799), .28, .2); cin(U(799), .05)
bizir(U(806), .45, .05); add(sweep(380, 760, .5), U(805), .05, .2, .3); [add(pluck(m, .2), U(806)+k*.085, .14, .2) for k, m in enumerate((64, 65, 64, 65, 66))]; add(steel(84, .8), U(818), .10, .2, .5); add(pat(140, .13), U(822), .34); add(bas(48, .3), U(822), .34); cin(U(822), .07); konus(U(825), 'ye-ey!', 520, .14, -.3, .14); mee(U(830), 500, .26, .10, -.3, 1.2); add(kes(hece('u', 520, 300, .45, .01, .3), .44, .03, .2), U(841), .15)
[add(pluck(m, .35), U(f), .18, .1) for f, m in ((828, 67), (832, 71), (836, 72))]; add(vus(.4, 300, 1700), U(842), .28, .3); konus(U(843), 'yuu-huu!', 250, .28, .3, .22); add(tik(1900, .07), U(852), .30, .3); tel(U(852), 64, .6, .18, .3); add(gum(.7), U(860), .34); add(pat(110, .14), U(860), .36, .1); tep(877, 890, 3, .20, -.1, 140); firr(874, 898, .055, 800, 1700, -.2, 30); [add(hece('a', 430, 540, .18, .01, .12), U(855), .13, -.4, .2), mee(U(856), 420, .26, .15, 0, 1.25)]; add(vus(.4, 300, 1400), U(866), .24, -.3); konus(U(868), 'la-la-la', 250, .18, -.5, .15, .2)
tel(U(880), 57, 1.1, .20, .1); add(vizz(300, 285, 1.1, 24, .012), U(881), .035, .1, .2); [add(tik(1500), U(f), .06, pn) for f, pn in ((880, .2), (895, 0), (904, 0))]; [add(pluck(m, .5), U(f), .22, 0, .3) for f, m in ((886, 55), (896, 54))]; civ(U(888), .07, 1.4, .5)
add(steel(91, .8), U(912), .10, 0, .5); konus(U(911), 'e-he', 400, .16, 0, .13, .5); [(add(bas(m, .4), U(f), .50), add(pluck(m+q, .5), U(f), .20, .1*(-1)**i, .25)) for i, (f, m, q) in enumerate(((917, 43, 24), (922, 48, 24))) ]; uku(AK['C'][1:], U(922), .18); mee(U(923), 480, .30, .10, -.3, 1.1)
bitir()
