KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
ritim(T(1), .30, ('C', 'F', 'C', 'G'), 13, .55)
# cizirdayan tava
x = rng.normal(0, 1, int(4.9*SR)); x = x-alcak(x, 2500); x /= np.abs(x).max(); n_ = len(x); add(kes(x*np.linspace(.35, 1, n_)*(.7+.3*np.sin(TAU*7*np.arange(n_)/SR)), 4.88, .1, .05), T(1), .17, 0, .05)
# sicrama: ay-ay-ay
for k in range(7): add(boing(230+22*k, .3), T(7+8*k), .20, .3*(-1)**k); add(pat(260), T(15+8*k), .22, .3*(-1)**k)
konus(T(9), 'a-a!', 400, .28); konus(T(23), 'u-u-a!', 430, .28); konus(T(41), 'a-ya-ya-ya!', 460, .30)
# tutma: uc kademe sisme + titreme
for k, f in enumerate((65, 81, 97)): add(vizz(150+60*k, 330+110*k, .34, 14, .05), T(f), .20); add(pop(320+90*k), T(f+5), .22); konus(T(f+4), 'mmm', 330+45*k, .22)
for k in range(26): add(pat(150+5*k, .06), T(73)+1.83*(k/26)**.8, .05+.006*k, .2*(-1)**k)
add(sweep(260, 1150, 1.6, 1.6), T(80), .07)
add(vus(.3), T(81), .16, -.4); add(vus(.3), T(97), .2, .4)
# PAT!
add(gum(1.), T(119), .75); add(pop(420, .14), T(119), .6); add(firca(), T(119), .5); ciglik(T(121), .55, 470, .28)
for k in range(9): add(pop(620+rng.uniform(-150, 350), .07), T(122)+k*.075+rng.uniform(0, .03), .24*(1-.07*k), rng.uniform(-.7, .7))
add(gum(.6), T(139), .35); add(boing(170, .5), T(139), .26); add(tik(1900), T(145), .15); add(tik(2100), T(149), .15)
add(sweep(420, 760, .25), T(153), .07)
add(boing(330, .35), T(159), .28); konus(T(161), 'o?', 400, .28); add(boing(390, .35), T(167), .28); konus(T(169), 'o-vaaa!', 430, .32)
ritim(T(174), .25, ('C', 'G'), 4, .6)
add(vus(.25), T(175), .22, .3); sirilti(T(181), 5, 84, .10); add(vus(.25), T(189), .22, -.3); sirilti(T(194), 4, 88, .08, .04); guldur(T(183), 4, 400, .24)
bitir()
