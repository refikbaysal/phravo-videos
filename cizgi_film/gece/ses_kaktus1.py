"""Diken ile Pofuduk 1 - Sarilmak: ses. Serinin ezgisi: mi-sol-la-sol-do (EZGI)"""
KARE = 640; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
EZGI = [64, 67, 69, 67, 72, 71, 67, 0]; EZ2 = [69, 72, 74, 72, 76, 74, 72, 0]
DK, PF, KR, CL = 330, 470, 400, 215       # ses tonlari: Diken, Pofuduk, Kertenkele, Cali
add(kes(alcak(np.tile(load('ruzgar'), 6), 1400), DUR-.2, 1, 1), 0, .05, 0, .1)      # hafif col esintisi
# --- 1 balon
ritim(T(1), .30, ['C', 'F'], 6, .62); mel(EZGI[:6], T(1), .30, .20, pluck)
konus(T(3), 'a-aa!', DK, .28, -.2); add(pop(300, .12), T(8), .16, -.2); add(pat(150), T(17), .20, -.2); add(hisirt(.6, 14), T(14), .05, .3)
add(sweep(520, 640, .18), T(30), .03, .3); [add(hisirt(.12, 3), T(k), .07+.02*i, .3, .1) for i, k in enumerate((34, 38, 41, 44))]; add(vizz(300, 420, .32, 22, .03), T(37), .05, .3); konus(T(37), 'mmm', DK*.95, .13, -.2, .22)
add(pat(260, .10), T(46), .75, .2, .35); add(pop(420, .12), T(46), .45, .2, .3); add(load('kapak')[:int(.25*SR)], T(46), .10, .2)
add(vizz(900, 420, .55, 7, .06), T(48), .06, 0, .4); konus(T(53), 'o-o?', DK, .26, -.2); add(pat(190, .08), T(63), .30, -.2); add(boing(240, .3), T(63), .12, -.2); add(piano(55, 1.2), T(70), .10); add(piano(51, 1.2), T(70), .08)
# --- 2 kertenkele
[add(pat(320+40*(k % 2), .05), T(79+k*3.4), .18, .6-.07*k, .1) for k in range(7)]; konus(T(79), 'la-la-laa', KR, .22, .5, .14); ritim(T(83), .26, ['F', 'C'], 4, .5); mel(EZGI[:4], T(83), .26, .16, pluck)
konus(T(90), 'aa!', DK, .24, -.3); add(hisirt(.25, 4), T(102), .12, 0, .1); add(pat(140), T(108), .25, 0); konus(T(101), 'mmm', KR*.95, .14, .3, .2)
bizir(T(111), .28, .07, .2); [add(tik(1500+90*k), T(111+k*1.7), .05, .2) for k in range(4)]
ciglik(T(118), .50, KR*1.05, .30, .2); add(sweep(260, 900, .28, .7), T(118), .07, .2); add(gum(.7), T(131), .22, .4); konus(T(133), 'ay-ay-ay-ay-ay!', KR*1.15, .20, .6, .085); [add(pat(260+30*(k % 2), .04), T(133+k*2), .20-.018*k, .5+.05*k, .1) for k in range(9)]; add(vus(.5), T(133), .16, .6)
konus(T(120), 'o!', DK, .20, -.3); add(piano(55, 1.3), T(152), .11); add(piano(50, 1.3), T(155), .10)
# --- 3 cali
add(kes(yuvarla(1.2), .95, .15, .08), T(161), .22, .5); ye(163, 4, .09, 1.3, .5); konus(T(166), 'da-da-daa', CL, .20, .5, .13); konus(T(172), 'e-hee?', DK, .18, -.3); add(hisirt(.30, 3), T(181), .16, .3); add(vizz(500, 320, .28, 30, .05), T(182), .06, .3)
konus(T(187), 'u-u', CL*1.2, .20, .3, .12); konus(T(194), 'he-he-he-he', CL*1.35, .20, .35, .10); [add(tik(900), T(196+k*2.4), .04, .3) for k in range(3)]; add(vus(.45), T(203), .26, .5); konus(T(203), 'aa!', CL*1.4, .22, .6, .3); add(kes(yuvarla(1.), .5, .02, .3), T(203), .20, .7)
# --- 4 uzuntu, golge
[add(piano(m, 2.2), T(217)+k*.40, .17, .1*(-1)**k, .5) for k, m in enumerate((64, 67, 69, 67, 63))]; add(yay(45, 2.0), T(216), .10, -.2, .5); add(yay(52, 2.0), T(216), .08, .2, .5); add(yay(48, 1.7, .4, .7), T(247), .09, 0, .5); add(yay(55, 1.7, .4, .7), T(247), .06, 0, .5)
add(hece('u', DK*1.0, DK*.62, .55, .02, .25), T(243), .22, 0, .3); add(sweep(330, 190, .45), T(238), .03)
add(ugul(1.6, 260)*np.hanning(int(1.6*SR)), T(255), .12, 0, .3); [add(box(m, 1.4), T(263)+k*.13, .07, .2, .7) for k, m in enumerate((72, 76, 79))]; konus(T(268), 'o?', DK, .20, 0)
# --- 5 tanisma
sirilti(T(294), 8, 79, .055, .07); [add(yay(m, 2.4, .5, .7), T(294), .06, .1, .5) for m in (53, 57, 60, 64)]; add(vus(.6, 200, 900), T(293), .10, .1); konus(T(309), 'baa-bu!', PF, .30, .2, .16); mel([72, 76, 79, 76], T(300), .25, .10, box)
konus(T(323), 'ga-ga?', PF, .20, .2, .13); konus(T(327), 'u-u-u-u!', DK, .28, -.2, .12); add(boing(220, .3), T(334), .14, -.2); add(pat(150), T(341), .24, -.2); add(boing(200, .3), T(344), .12, -.2); add(pat(150), T(351), .22, -.2)
# --- 6 sarilma
konus(T(353), 'aa-uu', PF, .20, .4, .2); [add(bas(40+k % 2, .5), T(353)+k*.25, .10+.02*k, 0, .3) for k in range(5)]; konus(T(361), 'i-i-i', DK*1.15, .20, -.2, .11); add(vus(.35, 200, 1100), T(372), .16, .2)
add(alcak(hisirt(.5, 10), 900), T(377), .55, .1, .3); add(gum(.5), T(379), .16, .1); add(boing(110, .5), T(379), .10, .1); konus(T(381), 'mmm', PF*.9, .14, .3, .30)
[add(tik(1100), T(388+k*6), .05, 0, .4) for k in range(3)]; add(damla(700), T(393), .10, -.2); konus(T(402), 'ı-e?'.replace('ı', 'i'), DK, .20, -.2)
# --- 7 gidiklanma
[add(box(m, 1.2), T(416)+k*.25, .07, .2, .6) for k, m in enumerate((67, 72, 74))]; bizir(T(424), .45, .04, .3); konus(T(424), 'm-m-mm', PF*1.1, .20, .3, .14); add(sweep(420, 760, .45), T(427), .03, .3)
guldur(T(438), 6, PF, .30, .3); konus(T(441), 'o!', DK, .16, -.2); guldur(T(454), 6, PF*1.05, .30, .3); guldur(T(460), 4, DK, .22, -.2)
b = 24*.32; ritim(T(440), .32, ['C', 'F'], 4, .45); mel(EZGI[:4], T(440), .32, .15, pluck)
# --- 8 yagmur, cicek
guldur(T(473), 6, PF*1.05, .28, .1); guldur(T(490), 5, PF, .24, .1); guldur(T(505), 4, PF*1.05, .18, .1); add(vus(.5, 250, 1300), T(472), .14, .1); ritim(T(471), .32, ['Am', 'F', 'G'], 5, .40); mel(EZ2[:5], T(471), .32, .13, pluck)
r_ = np.random.default_rng(3); [add(damla(r_.uniform(650, 1500)), T(486+k*1.55), .075*(1 if k < 34 else .6), r_.uniform(-.6, .6), .35) for k in range(46)]
add(kes(alcak(rng.normal(0, 1, int(3.2*SR)), 3500), 3.1, .4, .8), T(483), .012, 0, .2); konus(T(503), 'o-o?', DK, .18, 0); add(vizz(240, 620, .55, 14, .05), T(501), .07, 0, .3)
add(pop(330, .16), T(514), .40, 0, .4); sirilti(T(515), 10, 76, .085, .055); [add(box(m, 2.2), T(515), .12, 0, .6) for m in (60, 64, 67, 72)]; konus(T(518), 'vaa-aay!', DK, .32, 0, .20); konus(T(530), 'o-oo!', PF, .22, .1, .18)
t0, b = T(520), .34
for k in range(14): c = ['C', 'F', 'Am', 'G', 'C', 'F', 'C'][k//2]; add(bas(AK[c][0], .3), t0+k*b, .22*(1 if k < 12 else .7)); uku(AK[c][1:], t0+(k+.5)*b, .075); add(zil(), t0+(k+.5)*b, .03, .3, .3)
mel(EZGI+EZ2[:6], t0, b, .15, box); mel(EZGI+EZ2[:6], t0, b, .14, pluck, -.1)
[add(pat(170), T(k), .16, 0) for k in (535.5, 550.5)]; [add(pop(500+60*k, .07), T(523+k*2.6), .06, .5*(-1)**k, .3) for k in range(8)]
# --- 9 son sarilma
add(vus(.45, 200, 1000), T(562), .12, .2); add(alcak(hisirt(.5, 10), 900), T(572), .45, .1, .3); add(gum(.5), T(574), .12); konus(T(576), 'mmmm', DK*.92, .17, -.2, .38); konus(T(580), 'mmmm', PF*.88, .15, .3, .40)
[add(yay(m, 2.9, .7, 1.2), T(574), .055, (m-60)/20, .5) for m in (48, 55, 60, 64, 67)]; sirilti(T(580), 8, 72, .045, .09)
[add(box(m, 1.8), T(604)+k*.17, .11, .1*(-1)**k, .6) for k, m in enumerate((64, 67, 69, 67, 72))]; add(tik(1500), T(606), .05, -.2); uku(AK['C'], T(622), .12); add(piano(48, 1.), T(622), .12); add(box(84, .9), T(625), .07, 0, .6)
bitir()
