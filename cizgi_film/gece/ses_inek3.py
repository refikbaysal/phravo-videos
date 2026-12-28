KARE = 588; TOHUM = 23; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# ezgi: inek1'deki "Gevis" (sol-mi-re-do / la-do-sol), vurus gevis turunun yarisi
CIG = .30; TUR = TAU/CIG/24; B = TUR/2
def gev(f0, f1, g=.10, pan=-.3, h=1.7):
    k = int(np.ceil(f0*CIG/TAU))
    while k*TAU/CIG < f1: ye(k*TAU/CIG+1, 1, g, h, pan); add(pat(150, .06), T(k*TAU/CIG+9), g*.7, pan, .1); k += 1
def motor(f0, f1, g=.06, a=55, b=None, tit=11.):
    d = (f1-f0)/24; t = tt(d); fr = hz(a)*(hz(b)/hz(a))**(t/d) if b else hz(a)+0*t; p = TAU*np.cumsum(fr)/SR; add(kes((np.sin(p)+.5*np.sin(1.5*p)+.3*np.sin(2.01*p))*(.75+.25*np.sin(TAU*tit*t)), d, .08, .1), T(f0), g, .1, .2)
def can(f, g=.10, n=1, m=79): [add(steel(m, .8), T(f+k*4), g*.7**k, -.25, .35) for k in range(n)]
def isin(f0, f1, g=.07, a=58, tit=5.):      # isin ugultusu: yumusak, tiz degil
    d = (f1-f0)/24; t = tt(d); x = sum(np.sin(TAU*hz(a+q)*t+.8*np.sin(TAU*tit*t))/(1+i) for i, q in enumerate((0, 7, 12.05))); add(kes(x*(.8+.2*np.sin(TAU*tit*t)), d, .12, .15), T(f0), g, 0, .3)
def horul(f, g=.10, pan=-.2): add(kes(alcak(rng.normal(0, 1, int(.42*SR)), 700)*np.hanning(int(.42*SR)), .42, .05, .1), T(f), g*1.6, pan, .1); add(hece('u', 190, 150, .26, .02, .3), T(f+11), g, pan, .15)
ortam('ruzgar', 1, 168, .025); ortam('ruzgar', 169, 466, .09); ortam('ruzgar', 467, 588, .022)
# 1: uyku, hop, kubbe migfer
horul(1, .12); horul(27, .09); add(vus(.5, 250, 1200), T(1), .18, -.2); add(sweep(260, 520, .45), T(1), .07, -.1, .2); can(3, .07); add(gum(.9), T(13), .62, .2); add(boing(130, .5), T(14), .15, .2); [add(tik(480, .06), T(16+4*k), .14*.7**k, .3) for k in range(3)]; can(14, .10, 2)
add(sweep(400, 1050, .33, .7), T(14), .08, .2, .3); add(sweep(1050, 480, .33, 1.4), T(22), .08, .2, .3); add(tik(620, .10), T(30), .34, .2); add(steel(84, .5), T(30), .10, .2, .35); gev(33, 62, .15, .2); konus(T(42), 'e?', 420, .24, -.3)
# 2: kol
gev(90, 104, .13, .1); add(kes(load('gicir'), .3, .02, .1), T(70), .06, .2); add(vus(.3, 250, 800), T(68), .07, .2); add(pat(150), T(83), .45, .2); add(tik(700, .08), T(85), .26, .2); [add(steel(m, .3), T(86+2.5*k), .10, .2, .4) for k, m in enumerate((67, 71, 74))]; motor(86, 104, .06, 42, 52, 15.); can(89, .06, 3)
# 3: kalkis, isin, hop!
motor(105, 168, .06, 50, 58); add(vus(.7, 250, 1600), T(105), .26, .2); konus(T(107), 'e-ee-ei!', 460, .28, -.3); [add(pat(230, .06), T(108+7.5*k), .16, -.3+.08*k) for k in range(4)]; isin(130, 164, .07); konus(T(135), 'o...', 400, .20); add(sweep(280, 1250, .42), T(140), .12, 0, .4); konus(T(141), 'aaaa-iii!', 480, .30); add(pop(420), T(150), .16)
# 4: ucus
motor(169, 278, .04, 55); aglat(T(171), 2, 400, .15, .3); gev(169, 228, .10, -.2); can(176, .05, 3); konus(T(196), 'o?', 430, .22, .3); konus(T(206), 'yuuu-huuu!', 470, .32, .3, .2); civ(T(184), .12, 1.2, -.1)
# 5: takla
konus(T(231), 'hi-hi-hi', 470, .18, -.2); add(sweep(330, 990, .5), T(241), .10, 0, .4); add(sweep(990, 330, .5), T(253), .10, 0, .4); add(vus(.9, 250, 1700), T(242), .30); konus(T(243), 'uuu-uuu-aaa!', 480, .28); civ(T(252), .14, 1.1); can(255, .09, 3); add(vus(.4, 300, 1200), T(264), .18, .3)
# 6: kocaman gemi, kapak
motor(279, 288, .04, 55); add(kes(load('gicir'), .35, .02, .12), T(285), .11, .1); konus(T(285), 'o-o!', 440, .22, .3); motor(284, 340, .085, 36, 33, 6.); add(sweep(420, 105, .85), T(283), .11, -.3, .5); [add(steel(m, 1.2), T(304+5*k), .09, -.3, .6) for k, m in enumerate((55, 60))]; konus(T(305), 'iii...', 430, .18, .3); add(vus(.7, 200, 900), T(318), .20, -.3); add(sweep(130, 260, .6), T(318), .10, -.3, .3); add(tik(420, .1), T(333), .18, -.3); add(steel(67, 1.), T(334), .12, -.3, .5)
# 7: bakisma, ehliyet, HAM
gev(334, 362, .13, -.35, 1.2); gev(341, 376, .11, .35); [add(tik(900, .04), T(349+9*k), .06, 0) for k in range(2)]; add(vus(.35, 400, 1500), T(362), .12, -.2); sirilti(T(372), 5, 76, .08, .06); konus(T(367), 'aaa! hi-hi!', 460, .26); add(kes(load('chomp'), .35), T(389), .52, .2); add(pat(160), T(390), .35, .2); konus(T(394), 'aaaa!', 480, .34)
# 8: yalniz iki cigneme; ic cekis; o da cigner
gev(396, 466, .36, -.4, 1.2); gev(396, 466, .32, .4, 1.6); add(hece('u', 330, 210, .55, .03, .25), T(438), .16, 0, .2); gev(452, 466, .16, 0, 2.1); konus(T(454), 'hm!', 420, .16)
# 9: hep birlikte
gev(467, 588, .09, -.4, 1.6); gev(467, 588, .10, .4, 1.2); gev(470, 508, .12, 0, 2.1); konus(T(476), 'mmm', 430, .16, 0, .22); add(hece('a', 330, 250, .75, .03, .2), T(506), .22, 0, .25); civ(T(500), .08, 1.2, .3); horul(545, .09, 0); horul(571, .08, 0); can(530, .04); add(box(88, 1.2), T(565), .16, -.3, .6); add(tik(1500, .04), T(565), .05, -.3)
# muzik
BR = [(67, 64, 62, 60), (57, 60, 55, 0), (67, 64, 62, 60), (62, 59, 60, 0)]
def yuruyus(f0, n, g=1., ins=pluck, o=0, j=0):
    for k in range(j, j+n):
        t = T(f0)+(k-j)*B; c = ('C', 'F', 'C', 'G')[(k//4) % 4]; add(bas(AK[c][0]-(0 if k % 2 == 0 else 5), .34), t, .42*g, -.05, .1); uku(AK[c][1:], t+B/2, .06*g) if k % 2 else add(firca(), t+B/2, .08*g, .2); q = BR[(k//4) % 4][k % 4]
        if q: add(ins(q+o), t, .17*g, .12, .3)
[add(box(m+12, 1.2), T(2)+k*.26, .07, .1, .5) for k, m in enumerate((67, 64))]; yuruyus(33, 2, .8); [add(bas(43+k, .3), T(62)+k*.21, .28) for k in range(4)]; yuruyus(107, 3, .9); akor('Am', T(141), 1., .05)
yuruyus(170, 5, .9); akor('F', T(204), 1.0, .07); akor('C', T(231), 1.0, .07); [add(box(m, 1.3), T(231)+k*B*.55, .14, .2*(-1)**k, .6) for k, m in enumerate((79, 76, 74, 72, 74, 76, 79, 84))]; akor('G', T(255), .9, .07)
[add(piano(m, 1.6, .5), T(288)+k*.42, .20, -.2, .5) for k, m in enumerate((43, 43, 48, 41))]; akor('F', T(320), .8, .06)
[add(pluck(m, .4), T(341)+k*B, .15, 0, .3) for k, m in enumerate((67, 64, 67, 64))]; [add(bas(43+2*k, .3), T(378)+k*.15, .24) for k in range(3)]
F0 = TAU/CIG*22+1; yuruyus(F0+7, 9, 1.05, box, 12); akor('C', T(470), 1.7, .05); akor('F', T(512), 1.6, .05); akor('G', T(545), .8, .045)
for k, m in enumerate((48, 55, 60, 64, 67, 72)): add(piano(m, 1.0, .5), T(565)+k*.035, .15, 0, .35)
bitir()
