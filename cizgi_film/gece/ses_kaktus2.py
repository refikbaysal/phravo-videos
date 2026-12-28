"""Diken ile Pofuduk 2 - Golge: ses. Dizinin ezgisi (EZGI) kaktus1 ile ayni"""
KARE = 600; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
EZGI = [64, 67, 69, 67, 72, 71, 67, 0]; EZ2 = [69, 72, 74, 72, 76, 74, 72, 0]; DK, PF, KR, CL = 330, 470, 400, 215
add(kes(alcak(np.tile(load('ruzgar'), 6), 1400), DUR-.2, 1, 1), 0, .04, 0, .1); add(alcak(hisirt(7.6, 3), 5000)*np.sin(TAU*11*tt(7.6))**2, 0, .010, 0, .1)      # esinti + ogle sicagi circiri
def tss(t, d, g, p=0): add(kes(alcak(rng.normal(0, 1, int(d*SR)), 6000)-alcak(rng.normal(0, 1, int(d*SR)), 900)*.5, d, .02, d*.6), t, g, p, .15)
# 1 dans, tas
adim = [k*np.pi/1.15 for k in range(1, 11)]; [add(pat(300+50*(k % 2), .05), T(1+a), .26, -.2*(-1)**k, .1) for k, a in enumerate(adim) if a < 29]; [add(pluck(m, .25), T(1)+k*.114*1.0, .11, .2*(-1)**k, .2) for k, m in enumerate((64, 71, 65, 71, 64, 71, 65, 71, 67, 72))]
konus(T(2), 'ay-ay-ay-ay-ay!', KR*1.1, .24, -.1, .13); konus(T(22), 'o-hoo!', KR, .22, 0, .12); add(vus(.35), T(30), .14); add(pat(150), T(40), .32); konus(T(42), 'aahh', KR*.85, .17, 0, .26)
tss(T(47), .75, .075, .2); add(vizz(500, 1300, .25, 24, .04), T(51), .035); ciglik(T(56), .42, KR*1.05, .27, .1); add(sweep(300, 1100, .3, .7), T(56), .07, .1); add(vus(.4), T(56), .20)
# 2 baygin, golge
[add(piano(m, 1.6), T(66)+k*.42, .13, .1*(-1)**k, .5) for k, m in enumerate((64, 63, 60))]; add(yay(45, 1.5), T(65), .07, -.2, .5); [add(hece('a', DK*.72, DK*.60, .20, .01, .5), T(k), .10, 0, .15) for k in (68, 77, 86)]; [add(damla(800), T(k), .09, .2) for k in (82, 92)]
add(vus(.6, 200, 900), T(91), .12, 0); [add(box(m, 1.6), T(98)+k*.10, .09, .2, .7) for k, m in enumerate((67, 72, 76, 79))]; konus(T(98), 'ooohhh', DK, .25, 0, .28); add(pop(420, .1), T(105), .16)
# 3 semsiye
ritim(T(121), .32, ['C', 'F'], 4, .5); mel(EZGI[:4], T(121), .32, .17, box); mel(EZGI[:4], T(121), .32, .10, pluck); konus(T(124), 'la-la-laa', PF, .18, .1, .16); konus(T(136), 'mm-mmm', DK, .15, -.1, .22)
def puf(f, g=1.): tss(T(f-4), .45, .055*g); add(pop(330, .14), T(f), .26*g, 0, .3); add(vizz(900, 480, .30, 10, .05), T(f), .05*g, 0, .3)
puf(156); konus(T(161), 'u-u?', PF*1.1, .20, .1, .12); konus(T(174), 'hi-hii', PF*1.05, .17, .1, .13); add(yay(48, 1.6, .4, .5), T(158), .06, 0, .4)
# 4 eriyor: her pufta ses incelir
for i, a in enumerate((194, 211, 228)): puf(a, 1.1); konus(T(a+2), 'o!', PF*(1.12+.14*i), .18, .1, .10); konus(T(a+9), 'hi-hi', PF*(1.12+.16*i), .14-.02*i, .1, .10); [add(piano(m, 1.5), T(a+1), .10, 0, .5) for m in ((60, 64), (58, 62), (56, 60))[i]]
add(yay(53, 2.4, .5, .8), T(187), .05, 0, .5)
# 5 fark edis
add(box(88, .6), T(247), .05, .2); konus(T(251), 'mm?', DK, .17, 0, .2); add(tik(1200), T(260), .05); add(vizz(1300, 700, .60, 6, .06), T(267), .05, .2, .4); add(pop(700, .07), T(282), .16, .2); konus(T(284), 'hi', PF*1.55, .11, .3, .12)
ciglik(T(290), .55, DK*1.0, .25, 0); add(yay(51, .9, .05, .3), T(290), .10, -.2, .4); add(yay(57, .9, .05, .3), T(290), .08, .2, .4); konus(T(302), 'hi-i', PF*1.6, .10, .3, .11)
# 6 karar, sikinma
konus(T(310), 'a-a-a-a!', DK*1.05, .20, 0, .09); [add(bas(45+k % 2, .3), T(310)+k*.17, .16) for k in range(5)]
def lik(t, g=.3): add(sweep(190, 420, .13), t, g, 0, .15); add(sweep(330, 160, .12), t+.13, g*.7, 0, .15)
[lik(T(k), .20) for k in (324, 330)]; add(box(84, 1.2), T(338), .14, 0, .6); add(box(91, 1.2), T(340), .10, 0, .6); konus(T(340), 'a-haa!', DK, .30, 0, .15); add(vus(.35, 200, 1000), T(343), .10)
bizir(T(352), .9, .05); add(vizz(140, 330, 1.0, 13, .06), T(352), .13); [add(bas(40+k, .2), T(353)+k*.11, .15+.02*k) for k in range(9)]; konus(T(353), 'mmmmm', DK*1.1, .16, 0, .30)
# 7 fiskiye
add(vus(.35), T(367), .14, .1)
for i, (a, b) in enumerate(((378, 392), (395, 409), (412, 430))):
    d = (b-a)/24; add(pop(260+50*i, .16), T(a), .38, 0, .3); x = kes(alcak(rng.normal(0, 1, int(d*SR)), 3800), d, .04, .2); add(x, T(a), .075, -.2, .2); add(kes(alcak(rng.normal(0, 1, int(d*SR)), 2500), d, .04, .2), T(a), .075, .2, .2); [add(damla(rng.uniform(600, 1300)), T(a)+k*.05, .05, rng.uniform(-.6, .6), .3) for k in range(int(d/.05))]; add(sweep(200+60*i, 420+120*i, .35), T(a+5), .10, 0, .3); add(boing(160-20*i, .4), T(b-3), .14); konus(T(a+5), ('o!', 'oo!', 'vaaay!')[i], PF*(1.45-.22*i), .20+.04*i, .1, .16)
t0, b = T(378), .355; ritim(t0, b, ['F', 'G', 'C'], 6, .5); mel([65, 69, 72, 71, 74, 79], t0, b, .15, pluck); [add(yay(m, 1.3, .2, .6), T(412), .06, 0, .5) for m in (48, 60, 64, 67)]
add(vizz(600, 260, .5, 7, .08), T(430), .05, 0, .3); add(damla(1000), T(434), .16)
# 8 golge, yagmur
[add(yay(m, 2.8, .5, .9), T(437), .05, (m-58)/20, .5) for m in (48, 55, 64)]; konus(T(438), 'e-hee', DK*1.05, .16, 0, .16); [add(pat(320+30*(k % 2), .04), T(441+k*3.3), .15, -.6+.07*k, .1) for k in range(6)]; konus(T(446), 'ya-yaa!', KR, .19, -.4, .13); add(kes(yuvarla(1.), .85, .15, .1), T(446), .14, .5); konus(T(458), 'da-daa', CL, .17, .4, .15); konus(T(463), 'ohhh', KR*.9, .15, -.4, .28)
r_ = np.random.default_rng(3); [add(damla(r_.uniform(650, 1500)), T(468+k*1.5), .055*min(1, k/8), r_.uniform(-.7, .7), .35) for k in range(48)]; add(kes(alcak(rng.normal(0, 1, int(3.4*SR)), 3500), 3.3, .6, 1.), T(468), .010, 0, .2)
for i, a in enumerate((484, 495, 506)): add(pop(260+70*i, .14), T(a), .34, 0, .3); add(boing(150+30*i, .35), T(a), .13); [add(box(m, .9), T(a), .08, 0, .5) for m in ((64, 67), (67, 72), (72, 76))[i]]
konus(T(512), 'yaa-haay!', DK, .30, 0, .20); konus(T(515), 'yey!', KR, .16, -.4, .2); konus(T(516), 'yoo!', CL*1.1, .16, .4, .2)
t0, b = T(484), .36
for k in range(12): c = ['F', 'G', 'C', 'F', 'G', 'C'][k//2]; add(bas(AK[c][0], .3), t0+k*b, .22*(1 if k < 10 else .7)); uku(AK[c][1:], t0+(k+.5)*b, .075); add(zil(), t0+(k+.5)*b, .03, .3, .3)
mel(EZ2[:4]+EZGI, t0, b, .15, box); mel(EZ2[:4]+EZGI, t0, b, .13, pluck, -.1)
# 9 mutlu yigin
add(alcak(hisirt(.5, 10), 900), T(533), .40, 0, .3); add(gum(.4), T(535), .10); konus(T(545), 'mmmm', DK*.92, .16, 0, .36); konus(T(549), 'mmmm', PF*.86, .14, .1, .38); konus(T(553), 'mmm', KR*.9, .09, -.5, .32); konus(T(558), 'mmm', CL, .10, .5, .32)
[add(yay(m, 3.0, .7, 1.3), T(530), .05, (m-60)/20, .5) for m in (48, 55, 60, 64, 67)]; [add(box(m, 1.8), T(568)+k*.17, .11, .1*(-1)**k, .6) for k, m in enumerate((64, 67, 69, 67, 72))]; konus(T(579), 'hi-hi', DK, .16, 0, .12); uku(AK['C'], T(588), .11); add(piano(48, .9), T(588), .11); add(box(84, .8), T(591), .06, 0, .6)
bitir()
