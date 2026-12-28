KARE = 618; TOHUM = 22; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# ezgi: inek1'deki "Gevis" (sol-mi-re-do / la-do-sol), vurus gevis turunun yarisi
CIG = .30; TUR = TAU/CIG/24; B = TUR/2; K = (0, 56, 112, 160, 240, 286, 338, 402, 456, 512, 556)
def gev(f0, f1, g=.10, pan=-.3, h=1.7):
    k = int(np.ceil(f0*CIG/TAU))
    while k*TAU/CIG < f1: ye(k*TAU/CIG+1, 1, g, h, pan); add(pat(150, .06), T(k*TAU/CIG+9), g*.7, pan, .1); k += 1
def motor(f0, f1, g=.06, a=55, b=None, tit=11.):
    d = (f1-f0)/24; t = tt(d); fr = hz(a)*(hz(b)/hz(a))**(t/d) if b else hz(a)+0*t; p = TAU*np.cumsum(fr)/SR; add(kes((np.sin(p)+.5*np.sin(1.5*p)+.3*np.sin(2.01*p))*(.75+.25*np.sin(TAU*tit*t)), d, .08, .1), T(f0), g, .1, .2)
def can(f, g=.10, n=1, m=79): [add(steel(m, .8), T(f+k*4), g*.7**k, -.25, .35) for k in range(n)]
def gegirti(t0, d, f0, f1, g):      # guluncan, yuvarlak: alcak titresimli ses
    n = tt(d); u = n/d; f = f0*(f1/f0)**u*(1+.05*np.sin(TAU*3.1*n)); p = TAU*np.cumsum(f)/SR; z = np.maximum(0, np.sin(TAU*np.cumsum(21-7*u)/SR))**.6; x = sum(np.sin(p*k)*(1/(1+((k*(f0+f1)/2-480)/260)**2)+.25/k) for k in range(1, 14)); x = alcak((x+.10*rng.normal(0, 1, len(n)))*(.35+.65*z), 1500); add(x/np.abs(x).max()*np.minimum(1, n/.05)*np.minimum(1, (d-n)/.18), t0, g, -.1, .35)
ortam('ruzgar', 1, 618, .025)
# 1: kilikli daire iner
add(sweep(720, 220, .62), T(1), .13, .3, .3); motor(1, 16, .06, 60, 50); add(gum(.6), T(15), .5, .3); add(boing(150, .5), T(16), .13, .3); [add(tik(520, .06), T(18+5*k), .16*.7**k, .4) for k in range(3)]; gev(1, 56); konus(T(27), 'hi-hi', 460, .16, .3)
# 2: "moo?", isirik, burun duser
konus(T(59), 'muuu-uu?', 400, .34, .15, .2); konus(T(74), 'e?', 440, .16, .2); add(kes(load('chomp'), .35), T(86), .46, -.1); add(pat(300, .06), T(86), .4); konus(T(88), 'o!', 470, .22, .2); add(tik(700, .05), T(92), .2, .2); add(pat(190), T(100), .3, .25); konus(T(97), 'e-e...', 430, .22, .2, .2); ye(100, 1, .26, 1.3, -.3)
# 3: karton cigner, kement
gev(113, 160, .17, -.05, 1.15); add(vizz(500, 260, 1.1, 6, .02), T(121), .05, .1, .3); add(hisirt(.35, 6), T(148), .20, 0); add(pat(150), T(152), .4); can(152, .10, 2); konus(T(126), 'hi-hi-hi', 440, .12, .2)
# 4: gerilir, kalkar, yurur
motor(161, 240, .07, 50, 57); [add(kes(load('gicir'), .35, .02, .1), T(162+11*k), .10, .1) for k in range(3)]; konus(T(163), 'eeee-aaaa!', 380, .24, .1); can(182, .08); add(gum(.3), T(190), .3, -.1); konus(T(187), 'yaa-yaa-yaa!', 450, .28, .1); [add(pat(105, .11), T(199+5.5*k), .34, -.2+.05*k) for k in range(8)]; [can(202+11*k, .055) for k in range(4)]; konus(T(207), 'o? o-o-ooo!', 440, .27, -.2)
# 5: yakit biter
[add(steel(76, .18), T(245+8*k), .09, -.2, .15) for k in range(4)]; motor(241, 268, .06, 55); motor(268, 275, .05, 50, 40, 20.); motor(277, 281, .04, 46, 38, 20.); konus(T(249), 'ii-e?', 420, .20); add(sweep(420, 110, .6), T(268), .09, 0, .3); add(tik(420, .08), T(270), .18); add(tik(380, .08), T(273), .15); konus(T(277), 'e-ooo!', 440, .28)
# 6: pof, cit cit, aglama
add(sweep(300, 90, .3), T(287), .10, .2); add(gum(.8), T(293), .6, .2, .3); add(hisirt(.4, 9), T(293), .28, .2); add(boing(120, .5), T(294), .12, .2); [(add(tik(560, .05), T(304+4*k), .24, .3), add(pat(140, .05), T(304+4*k), .2, .3)) for k in range(2)]; aglat(T(315), 3, 350, .24, .2)
# 7: ip hopurdatma, guruldama, kucuk gegirti, fikir
aglat(T(339), 1, 350, .16, .3); add(kes(load('emis'), .45, .02, .1), T(340), .20, -.3); add(pop(330, .14), T(350), .22, -.3); add(yuvarla(.5), T(351), .14, -.4); gegirti(T(362), .55, 125, 88, .42); add(vus(.4, 250, 1000), T(364), .14, .1); [add(steel(m, .35), T(371+2*k), .10, .2, .4) for k, m in enumerate((67, 71, 74))]; konus(T(376), 'e?', 420, .22, .3); konus(T(384), 'hm-mm...', 390, .22, .3); sirilti(T(394), 6, 79, .07, .05); konus(T(393), 'aaa-ha!', 460, .30, .3)
# 8: ot, ot, ot
[(add(hisirt(.18, 3), T(403+13*k), .14, .1), ye(410+13*k, 2, .24, 1.4, -.2), add(yuvarla(.35), T(412+13*k), .10+.04*k, -.4)) for k in range(3)]; konus(T(404), 'na-na-na', 440, .20, .3); konus(T(430), 'ha-ha!', 460, .20, .3); add(kes(load('gicir'), .3, .02, .1), T(446), .09, .2); add(pat(230), T(454), .35, .2); add(sweep(90, 190, .5), T(440), .10, -.3, .1)
# 9: DEV gegirti + firlama
add(vus(.45, 200, 900), T(459), .14, -.3); gegirti(T(471), 1.05, 112, 66, .80); add(ugul(1., 200)*np.hanning(int(1.*SR)), T(471), .35, 0, .3); konus(T(473), 'ooo!', 430, .18, .3); motor(475, 494, .09, 45, 76, 16.); add(vus(.7, 250, 1800), T(478), .32, .2); add(sweep(200, 1100, .7), T(479), .09, .3, .5); konus(T(482), 'yuu-huuu!', 470, .30, .3, .22); [add(steel(m, .3), T(471+2.5*k), .08, .3) for k, m in enumerate((67, 71, 74, 79))]; can(474, .08, 4); add(pat(160, .08), T(503), .22, -.3); gev(500, 512, .10)
# 10: ayin onunde
konus(T(516), 'muuu-uu!', 420, .28, 0, .2); guldur(T(536), 5, 450, .20); motor(513, 556, .025, 62)
# 11: sessizlik, geri donus, ot
gev(557, 576, .14); add(sweep(900, 240, .45), T(566), .10, .3, .35); add(gum(.6), T(577), .5, .3); add(boing(150, .4), T(578), .12, .3); can(578, .06); add(pop(420), T(583), .24, .3); konus(T(582), 'hi!', 460, .22, .3); add(kes(load('chomp'), .28), T(591), .32, .3); gev(594, 618, .15, -.3); gev(594, 618, .15, .35, 2.1); konus(T(602), 'mmm', 430, .18, .3, .2)
# muzik
BR = [(67, 64, 62, 60), (57, 60, 55, 0), (67, 64, 62, 60), (62, 59, 60, 0)]
def yuruyus(f0, n, g=1., ins=pluck, o=0, j=0):
    for k in range(j, j+n):
        t = T(f0)+(k-j)*B; c = ('C', 'F', 'C', 'G')[(k//4) % 4]; add(bas(AK[c][0]-(0 if k % 2 == 0 else 5), .34), t, .42*g, -.05, .1); uku(AK[c][1:], t+B/2, .06*g) if k % 2 else add(firca(), t+B/2, .08*g, .2); q = BR[(k//4) % 4][k % 4]
        if q: add(ins(q+o), t, .17*g, .12, .3)
yuruyus(18, 3, .8); [add(pluck(m, .4), T(63)+k*B, .16, 0, .3) for k, m in enumerate((60, 59))]; [add(bas(m, .4), T(104)+k*.2, .32) for k, m in enumerate((48, 47))]
yuruyus(113, 4, .8); [add(bas(43+k, .3), T(161)+k*.17, .30) for k in range(6)]; yuruyus(195, 4, 1.1)
[add(pluck(m, .3), T(243)+k*.26, .14, 0, .3) for k, m in enumerate((64, 63, 62, 61, 60, 59))]; akor('Am', T(305), 1.6, .06); [add(piano(m, 1.6, .5), T(310)+k*B, .16, .1, .5) for k, m in enumerate((69, 67, 64))]
[add(box(m+12, 1.2), T(342)+k*B*.9, .10, .1, .5) for k, m in enumerate((67, 64))]; yuruyus(403, 5, 1.); [add(bas(43+2*k, .25), T(456)+k*.15, .24+.03*k) for k in range(4)]
akor('C', T(483), 1.5, .07); [add(box(m, 1.3), T(484)+k*.13, .12, .2*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84, 88))]; akor('F', T(512), 1.0, .07); akor('C', T(534), 1.0, .07); [add(box(m+12, 1.4), T(513)+k*B*.95, .15, .2*(-1)**k, .6) for k, m in enumerate((67, 64, 62, 60))]
F0 = TAU/CIG*28+1; yuruyus(F0, 3, 1., box, 12)
for m in (48, 60, 64, 67, 72): add(piano(m, .9, .5), T(618-13), .16, 0, .3)
bitir()
