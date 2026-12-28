"""Diken ile Pofuduk 3 - Ruzgar: ses. Dizinin ezgisi (EZGI) ayni; finalde tam soylenir"""
KARE = 588; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
EZGI = [64, 67, 69, 67, 72, 71, 67, 0]; EZ2 = [69, 72, 74, 72, 76, 74, 72, 0]; DK, PF, KR, CL = 330, 470, 400, 215
def ruzgar(f0, f1, g, fc=1500):      # dalgali ruzgar + ugultu
    d = (f1-f0)/24; x = np.tile(load('ruzgar'), 8); add(kes(alcak(x, fc), d, .15, .25)*(.75+.25*np.sin(TAU*.7*tt(d)+f0)), T(f0), g, 0, .1); n = kes(alcak(rng.normal(0, 1, int(d*SR)), 700), d, .15, .25); add(n*(.6+.4*np.sin(TAU*.9*tt(d)+f0)), T(f0), g*.55, 0, .1)
# 1 firtina, el ele
ruzgar(0, 66, .17); add(vus(.6, 250, 1800), 0, .26, -.3); ciglik(T(3), .34, PF, .18, .3); konus(T(16), 'a-a-aa', PF*1.05, .17, .3, .12); bizir(T(28), 1.0, .035, 0); add(vizz(180, 330, 1.05, 12, .05), T(28), .09); konus(T(29), 'mmmmm', DK*1.05, .17, -.2, .24)
[add(yay(m, 2.3, .3, .3), T(1), .045, 0, .4) for m in (45, 52, 57)]; [add(bas(45, .25), T(1)+k*.25, .17) for k in range(9)]; [add(pop(520+80*i, .05), T(k), .13, .1) for i, k in enumerate((46, 50, 53))]
add(pop(380, .12), T(55), .30, .1); add(vus(.6, 300, 2000), T(55), .28, .3); ciglik(T(56), .55, PF*1.05, .24, .4); ciglik(T(58), .35, DK*.9, .20, -.1)
# 2 uzanir, birakmaz
ruzgar(66, 126, .11); konus(T(70), 'po-fuuu!', DK*1.05, .26, -.1, .22); konus(T(82), 'dii-keeen!', PF*1.15, .12, .5, .22, rv=.5); add(sweep(170, 420, 1.0), T(76), .10, 0, .2); add(boing(150, .6), T(103), .30); add(pat(130), T(104), .3); konus(T(106), 'uf!', DK*.9, .20, 0, .14)
[add(piano(m, 1.7), T(109)+k*.26, .13, .1*(-1)**k, .5) for k, m in enumerate((67, 64, 60))]; add(yay(45, 1.6), T(106), .08, 0, .5); add(hece('a', DK*.85, DK*.62, .32, .01, .4), T(118), .13, 0, .2)
# 3 sikinma: pit, pit
ruzgar(126, 196, .05, 900); [add(bas(40+k, .2), T(136)+k*.085, .15+.02*k) for k in range(8)]; konus(T(139), 'mmmmmm', DK*1.12, .18, 0, .10); add(vizz(140, 380, .65, 14, .06), T(138), .13)
for a, q, h in ((153, 300, .40), (163, 420, .46)): add(pop(q, .14), T(a), h, .1, .3); add(boing(q*.6, .3), T(a+1), .12); add(box(72 if a < 160 else 79, 1.0), T(a), .10, 0, .5)
konus(T(156), 'o?', DK*1.1, .22, 0, .12); konus(T(167), 'oo-oo?', DK*1.15, .22, 0, .14); [add(pluck(m, .3), T(174)+k*.12, .13, .2*(-1)**k, .3) for k, m in enumerate((72, 76, 72, 79))]; konus(T(178), 'hi-hi-hi', DK*1.2, .20, 0, .10); [add(pat(330, .05), T(k), .2) for k in (190, 194)]; konus(T(188), 'haa-di!', DK*1.05, .28, 0, .14)
# 4-5 kosu ve binek: hizli ritim
t0, b = T(197), .27; n = 17; PR = ['C', 'F', 'G', 'C']
for k in range(n):
    c = PR[(k//2) % 4]; add(bas(AK[c][0], .24), t0+k*b, .24); uku(AK[c][1:], t0+(k+.5)*b, .085); add(firca(), t0+(k+.5)*b, .07, .2, .1)
mel((EZGI[:-1]+[72]+EZ2)[:n], t0, b, .17, pluck); mel((EZGI[:-1]+[72]+EZ2)[:n], t0, b, .12, box, -.1)
k = 0; f = 198.
while f < 247: add(pat(290+50*(k % 2), .05), T(f), .24, 0, .1); f += np.pi/.78; k += 1
ruzgar(196, 326, .06); konus(T(199), 'ya-haa!', DK*1.1, .24, 0, .16); add(kes(yuvarla(4.2), 4.0, .4, .1), T(216), .16, -.1); konus(T(222), 'heeey!', KR, .20, -.5, .28); konus(T(232), 'yo-yoo!', CL*1.1, .18, -.3, .15); add(sweep(250, 800, .35), T(249), .15, 0, .2); konus(T(249), 'hop!', DK*1.1, .24, 0, .16); add(boing(170, .4), T(259), .22); konus(T(260), 'uh!', CL, .16, 0, .12)
konus(T(268), 'a-aa!', PF*1.1, .18, .4, .15); konus(T(279), 'dii-ken!', PF*1.1, .19, .3, .16); konus(T(294), 'az-daa!', DK*1.1, .20, 0, .18)
add(gum(.8), T(311), .32); add(pat(190), T(311), .4); add(sweep(260, 1100, .55, .7), T(311), .15, 0, .3); add(vus(.7, 250, 2200), T(311), .26, 0); ciglik(T(312), .50, DK*1.1, .26, 0); konus(T(315), 'ooo!', KR*1.1, .14, -.5, .22)
# 6 yakaladi
ruzgar(326, 398, .045, 800); [add(yay(m, 2.7, .7, .7), T(330), .065, (m-60)/20, .5) for m in (48, 55, 60, 64, 67)]; konus(T(330), 'dii-ken!', PF, .24, .3, .16); konus(T(338), 'poo-fuu!', DK*1.05, .24, -.1, .16); add(alcak(hisirt(.45, 10), 900), T(347), .40, 0, .3); add(gum(.4), T(350), .09)
[add(box(m, 1.6), T(346)+k*.19, .13, .1*(-1)**k, .6) for k, m in enumerate(EZGI[:5])]; konus(T(354), 'mmmm', DK*.92, .15, -.1, .3); konus(T(357), 'mmm', PF*.86, .13, .2, .32); add(pluck(60, .6), T(377), .20, 0, .3); add(pluck(54, .8), T(383), .20, 0, .3); konus(T(379), 'o-ov', DK*.9, .20, -.1, .22); konus(T(389), 'hii?', PF*1.1, .17, .2, .2)
# 7 dusus, ruzgar gulu
add(vizz(1300, 330, 1.0, 5, .02), T(399), .11, 0, .3); ciglik(T(400), .62, DK*1.05, .24, -.1); ciglik(T(401), .60, PF*1.05, .20, .2); add(vus(.9, 400, 2000), T(399), .24); ruzgar(399, 462, .05, 900)
f = 411.; dt = 4.5
while f < 520: add(kes(alcak(hisirt(.12, 4), 2600), .11, .03, .05), T(f), .19 if f < 463 else .07, .3*np.sin(f), .1); f += dt; dt = max(2.6, dt-.35)
[add(box(m, 1.3), T(413)+k*.075, .10, .2*(-1)**k, .6) for k, m in enumerate((60, 64, 67, 72, 76, 79, 84))]; konus(T(423), 'o-ooh?', PF*1.05, .19, .2, .14); [add(yay(m, 2.2, .4, .6), T(420), .06, (m-60)/20, .5) for m in (53, 60, 65, 69)]; konus(T(434), 'yuu-huu!', DK*1.05, .24, -.1, .2); konus(T(444), 'vii-hii!', PF, .20, .2, .18); mel(EZ2[:7], T(425), .23, .14, box); mel(EZ2[:7], T(425), .23, .10, pluck, -.1)
# 8 kok salar
add(gum(.5), T(469), .22); add(pat(170), T(469), .25); add(vus(.7, 250, 1800), T(470), .28, -.4); ruzgar(468, 526, .13); ciglik(T(473), .32, PF*1.05, .19, .3); bizir(T(479), .5, .05); [add(pat(200+30*(k % 2), .06), T(478+k*2.1), .20, .1*(-1)**k, .1) for k in range(6)]; konus(T(479), 'mmmm!', DK*1.1, .19, 0, .13); add(gum(.9), T(491), .30); add(box(48, 1.5), T(492), .14, 0, .5); konus(T(494), 'haa!', DK, .26, 0, .2)
add(kes(yuvarla(.35), .3, .05, .05), T(498), .15, -.5); add(boing(150, .35), T(505), .18, -.4); konus(T(500), 'heey', CL*1.1, .16, -.4, .14); ciglik(T(506), .25, KR*1.05, .17, -.5); add(boing(220, .35), T(513), .16, -.4); konus(T(514), 'yey!', KR, .18, -.4, .16); konus(T(503), 'hi-hii', PF, .16, .3, .13)
t1 = T(492); [add(bas(AK[c][0], .4), t1+k*.36, .20) for k, c in enumerate('FGCF')]; [uku(AK[c][1:], t1+(k+.5)*.36, .08) for k, c in enumerate('FGCF')]
# 9 gun batimi: ezgi tam
b = .30; mel(EZGI[:7], T(523), b, .15, box, 0, .6); mel(EZGI[:7], T(523), b, .12, piano, -.1, .5); [add(yay(m, 2.9, .7, 1.2), T(521), .055, (m-60)/20, .5) for m in (48, 55, 60, 64, 67)]; konus(T(528), 'ooh', PF*.95, .17, .3, .3); add(alcak(hisirt(.5, 10), 900), T(541), .38, 0, .3); add(gum(.4), T(545), .10); konus(T(549), 'mmmm', DK*.92, .16, 0, .30); konus(T(551), 'mmm', PF*.86, .13, .3, .32); konus(T(554), 'mm', CL, .10, -.4, .32)
add(pop(520, .08), T(557), .24, 0, .3); [add(pluck(m, .3), T(562)+k*.14, .11, .1*(-1)**k, .4) for k, m in enumerate((72, 76, 72, 76, 79))]; konus(T(566), 'hi-hi', DK*1.1, .19, 0, .12); konus(T(570), 'baay!', KR, .18, -.4, .2); uku(AK['C'], T(582), .13); add(piano(48, 1.), T(582), .13); add(box(84, .9), T(584), .08, 0, .6)
bitir()
