"""SICACIK 5 - AY muzik ve efekt. Kullanim: python3 gece/ses_sicacik5.py CIKTI.wav"""
KARE = 648; TOHUM = 15
exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
def yavas(x, h): return np.interp(np.arange(0, len(x), h), np.arange(len(x)), x)
def devses(t, d, a, b, g, w=5, dep=.03, pan=0):      # devin kalin mirilti sesi (4. bolumle ayni)
    n = tt(d); f = a*(b/a)**(n/d)*(1+dep*np.sin(TAU*w*n)); p = TAU*np.cumsum(f)/SR; x = sum(np.sin(p*k)/k**1.1*(1+.9*np.exp(-((f*k-420)/160)**2)) for k in range(1, 12)); x += .25*alcak(rng.normal(0, 1, len(n)), 500); add(x*np.minimum(n/.06, 1)*np.minimum(1, (d-n)/.12)/2.2, t, g, pan, .45)
def bip(t, ns, g=.13, dt=.075, pan=0.):      # robotun sesi: yumusak bip-bup
    for k, m in enumerate(ns):
        if m: x = tt(dt*1.25); f = hz(m); add((np.sin(TAU*f*x)+.22*np.sin(TAU*2*f*x))*np.minimum(x/.008, 1)*np.minimum(1, (dt*1.25-x)/.03), t+k*dt, g, pan, .3)
def titrek(t, d, g, f=100): x = tt(d); add(np.sin(TAU*f*x)*(1+.5*np.sin(TAU*31*x))*np.minimum(x/.02, 1)*np.minimum(1, (d-x)/.08)*.7, t, g, 0, .3)      # ampul vizi
def cay(t, n, g=.12, dt=.10, inis=False): S = (72, 76, 79, 84, 88, 91, 96, 100); [add(box(S[::-1][k % 8] if inis else S[k % 8], 1.), t+k*dt, g, .4*(-1)**k, .8) for k in range(n)]
# uzayin derin ugultusu
for a, b, g in ((1, 140, .10), (141, 346, .08)): add(kes(ugul((b-a)/24, 160), (b-a)/24-.02, .3, .4), T(a), g, 0, .3)
# 1) agir cekimde dusus
add(sweep(900, 260, .60, .9), T(1), .12, 0, .5); civ(T(3), .42, 1.0, -.1); [cik2(T(f), .24, h, p) for f, h, p in ((2, 1.7, -.4), (7, 1.9, .3), (17, 1.8, .2), (25, 1.6, -.2))]
add(pat(200, .16), T(15), .75, -.1, .4); add(gum(.6), T(15), .6, -.1, .4); add(hisirt(.5, 6), T(15), .30, 0, .4)
[add(box(m, 1.2), T(16)+k*.21, .14, .3*(-1)**k, .8) for k, m in enumerate((79, 76, 72, 74, 71, 67))]
for i, f in enumerate((10, 21, 28, 33, 39)): add(pluck((60, 64, 67, 71, 72)[i], .35), T(f), .20, .3*(-1)**i, .5); add(pat(360, .06), T(f), .25, .3*(-1)**i, .3)
add(sweep(300, 210, .45), T(40), .10, .2, .5); add(pat(120, .2), T(50), .75, .2, .4); add(pat(480, .05), T(45), .30, -.1); [add(yay(m, 2.2, .7, .5), T(1), .09, 0, .5) for m in (45, 52, 57, 60)]
# 2) robot
[add(yay(m, 2.3, .4, .5), T(55), .10, 0, .5) for m in (41, 53, 56, 60)]; mel([72, 0, 68, 67, 0, 65, 0, 0, 72, 74, 76, 0, 67, 0, 65, 60], T(56), .135, .17, piano, .1, .6)
bip(T(57), (76, 72), .13)
for f, d in ((72, .35), (86, .55)): add(tik(1500, .08), T(f), .26, .1, .3); add(tik(2100, .06), T(f+1), .14, .1, .3); titrek(T(f), d, .12, 116)
bip(T(88), (79, 84, 88), .13, .07); titrek(T(95), .30, .06, 80); bip(T(98), (74, 70, 65, 62), .13, .11)
# 3) suclu yuzler
mel([57, 0, 56, 0, 55, 0, 52, 0], T(109), .105, .22, pluck, .1, .3); add(sweep(420, 300, .4), T(112), .08, .3, .5); konus(T(113), 'o-o?', 230, .22, -.2); [cik2(T(120+3*k), .20, 1.9, .3*(-1)**k) for k in range(2)]
add(kes(load('ayi'), .55, .03, .2), T(121), .15, .3, .5); [add(pluck(m, .4), T(130)+k*.07, .24, 0, .3) for k, m in enumerate((60, 64, 67, 72))]; civ(T(133), .38, 1.05, -.1)
# 4) deneme 1: ayi
add(sweep(620, 190, .92, 1.1), T(141), .13, 0, .5); [add(pluck((60, 59, 58, 57, 56, 55)[k], .2), T(142)+k*.145, .18, 0, .3) for k in range(6)]; bip(T(153), (84, 84), .12, .09)
add(gum(1.), T(163), .85, 0, .3); add(boing(190, .55), T(163), .26, 0, .4); add(tik(720, .14), T(163), .35, 0, .4); titrek(T(163), .45, .12, 110); [bip(T(165)+k*.10, (86 if k % 2 else 79,), .09, .06) for k in range(8)]; add(sweep(220, 520, .9), T(168), .11, .1, .5); add(kes(load('ayi'), .6, .02, .25), T(170), .18, -.2, .5); [add(box(m, 1.), T(170)+k*.13, .10, .3*(-1)**k, .8) for k, m in enumerate((67, 71, 74, 78, 81, 83))]
# 5) deneme 2: anten
t0 = T(193); [add(bas((48, 53, 48, 55, 48, 53, 48, 55)[k], .2), t0+k*.25, .34) for k in range(5)]; uku(AK['C'][1:], t0+.125, .09); uku(AK['F'][1:], t0+.375, .09); uku(AK['C'][1:], t0+.625, .09); uku(AK['G'][1:], t0+.875, .09)
add(vizz(300, 620, .32, 12, .05), T(196), .10, -.2, .3); cik2(T(198), .28, 1.8, -.2); bip(T(200), (76, 79, 84), .12, .07); add(vizz(620, 380, .14, 14, .05), T(206), .09, 0, .3); add(vizz(380, 820, .34, 12, .05), T(209), .10, .2, .3); cik2(T(210), .28, 1.6, .2); bip(T(212), (84, 88, 91, 96), .12, .065); titrek(T(212), .35, .10, 120)
add(boing(330, .7), T(219), .32, 0, .4); add(vus(.4, 300, 1800), T(219), .30, 0, .3); cik2(T(221), .30, 1.5, -.4); cik2(T(224), .30, 1.7, .4); bip(T(229), (72, 68), .13, .13); [add(box(m, 1.), T(222)+k*.12, .09, .3*(-1)**k, .8) for k, m in enumerate((91, 88, 84, 81, 79))]
# 6) usuyen robot; bakisma
akor('Am', T(241), 1.35, .12); akor('F', T(271), 1.35, .11); mel([69, 0, 72, 71, 0, 69, 64, 0, 0, 65, 0, 64], T(242), .19, .22, piano, .1, .6); bip(T(243), (70, 65, 60), .11, .12); add(pat(260, .1), T(249), .4, .1)
bizir(T(252), .7, .12, .1); bizir(T(276), .5, .08, .1); add(damla(700), T(271), .22, .1, .5); bip(T(262), (62, 60), .08, .14)
add(tik(900, .08), T(273), .26, -.2); add(tik(1150, .08), T(278), .26, -.2); civ(T(280), .34, 1.1, -.2); [add(box(m), T(287)+k*.06, .20, .3*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84))]; civ(T(293), .4, 1.2, -.1)
# 7) atki ve kucaklasma: serinin ezgisi
for k in range(8): add(hisirt(.07, 4), T(302)+k*.09, .20, .5*np.sin(k), .2)
add(sweep(420, 900, .5), T(305), .09, 0, .5); [add(yay(m, 1.4, .5, .4), T(301), .10, 0, .5) for m in (48, 55, 60, 64)]; add(pat(330, .1), T(319), .35); add(hisirt(.2, 5), T(319), .3); bip(T(321), (72, 79), .13, .10); civ(T(330), .32, 1.1, -.2)
for c, f in (('C', 322), ('F', 340), ('G', 358), ('C', 376)): akor(c, T(f), 1.05, .13)
mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0], T(322), .25, .34, piano, .1, .6); [cik2(T(328+4*i), .20, 1.6+.1*i, .5*(-1)**i) for i in range(4)]; [add(pat(300, .07), T(338+3*i), .22, .4*(-1)**i) for i in range(4)]; add(pat(110, .22), T(348), .5, 0, .3); add(kes(load('ayimm'), .9, .05, .3), T(350), .24, -.1, .3); bip(T(350), (76, 79, 84), .10, .12)
x = tt(1.3); add(np.sin(TAU*np.cumsum(98*(1+.5*x/1.3))/SR)*np.sin(np.pi*x/1.3)**2, T(347), .20, 0, .4); arp('G', T(354), .10, 9, .12); cay(T(364), 6, .11)
# 8) isik yayilir
add(sweep(130, 520, 1.5), T(378), .13, 0, .6); v_ = vus(1.5, 200, 2600); add(v_, T(380), .28, 0, .5); [akor(c, T(f), 1.2, .15) for c, f in (('F', 394), ('G', 409))]; mel([72, 74, 76, 79, 0, 81, 79, 84, 0, 88], T(384), .165, .28, steel, -.1, .5); cay(T(384), 16, .10, .095); [add(yay(m, 1.7, .6, .4), T(384), .10, (m-60)/30, .6) for m in (67, 72, 76, 79)]
# 9) sevinc; mavi gezegen
t0 = T(425); ritim(t0, .25, ('C', 'F'), 4, .9); mel([79, 76, 79, 84, 0, 83, 81, 79], t0, .125, .24, steel, -.1, .35); [cik2(T(426+4*i), .22, 1.5+.12*i, .5*(-1)**i) for i in range(4)]; konus(T(427), 'he-hey!', 250, .24, -.2); civ(T(431), .34, 1.1, -.1); bip(T(433), (84, 88, 91), .11, .07)
add(kes(ugul(1.4, 180), 1.35, .4, .3), T(434), .50, 0, .3); [add(yay(m, 1.35, .7, .25), T(434), .12, 0, .5) for m in (36, 43, 48, 51)]; add(sweep(55, 120, 1.2), T(436), .20, 0, .3); add(sweep(500, 800, .14), T(451), .12, .2); [cik2(T(452+3*i), .2, 1.9, .4*(-1)**i) for i in range(2)]
add(tik(900, .08), T(466), .25, 0, .4); devses(T(468), .22, 104, 130, .34); devses(T(474), .55, 128, 100, .38); [add(box(m), T(470)+k*.10, .18, .3*(-1)**k, .7) for k, m in enumerate((72, 76, 79, 84))]; [akor(c, T(f), 1., .11) for c, f in (('C', 468),)]
[add(box(m), T(486)+k*.06, .24, .3*(-1)**k, .6) for k, m in enumerate((79, 84, 88, 91))]; add(sweep(500, 1000, .16), T(485), .12, -.2); guldur(T(490), 4, 260, .22, -.2); bip(T(494), (84, 88), .10)
# 10) gidikla
for k in range(14): add(pluck((76, 79, 77, 80, 79, 82, 81, 84, 83, 86, 85, 88, 87, 90)[k], .16), T(501)+k*.092, .17, .3*(-1)**k, .3); add(hisirt(.05, 3), T(501)+k*.092, .20, .2)
civ(T(505), .22, 1.3, .3)
for f, d, a, b_, g in ((512, .32, 118, 190, .40), (523, .36, 135, 225, .46), (534, .44, 150, 300, .54)): devses(T(f), d, a, b_, g, 8, .03); add(kes(ugul(d+.1, 1200), d, .12, .04), T(f), .28)
[add(yay(m, 1.7, 1.1, .04), T(505), .09, 0, .5) for m in (55, 59, 62, 65)]; [cik2(T(516+8*i), .18, 1.7, .4*(-1)**i) for i in range(3)]; add(vus(.4, 300, 1500), T(533), .25, .4)
# 11) hapsu! eve
add(yavas(load('hapsu'), .66)[:int(1.2*SR)], T(548), .60, .1, .4); add(gum(1.3), T(548), .9, .1, .4); n = tt(.8); w_ = alcak(rng.normal(0, 1, len(n)), 2600); add(w_*np.exp(-n*3.8)*np.minimum(n/.02, 1), T(548), .50, .1, .4); devses(T(548), .45, 250, 95, .45, 12, .05)
t0 = T(558); ritim(t0, .25, ('C', 'G', 'F', 'G'), 6, .85); mel([79, 0, 84, 86, 88, 0, 86, 84, 81, 79, 0, 76], t0, .125, .28, steel, -.1, .4); add(vus(.8, 250, 1800), T(556), .35, 0, .3); add(sweep(700, 1300, .5), T(558), .07, 0, .5)
konus(T(562), 'yu-huu!', 270, .30, -.3); [cik2(T(560+5*i), .24, 1.5+.12*(i % 3), .5*(-1)**i) for i in range(5)]; civ(T(570), .36, 1.1, -.3); add(kes(load('ayi'), .6, .02, .25), T(572), .16, .3, .4); add(sweep(900, 300, .7), T(577), .09, 0, .6); bip(T(566), (84, 88, 84, 88), .06, .09, .1)
# 12) robot: isik titrer, tik!
akor('C', T(593), 1.1, .12); mel([76, 79, 84, 0], T(594), .17, .22, box, .1, .6); bip(T(597), (79, 84, 0, 79, 84), .11, .09); titrek(T(610), .55, .11, 96); add(sweep(700, 210, .45), T(613), .11, 0, .4); bip(T(614), (74, 0, 74), .11, .08)
add(pat(420, .12), T(627), .6, .1, .3); add(tik(900, .10), T(627), .35, .1, .4); add(boing(260, .4), T(627), .18, 0, .4); [add(box(m), T(630)+k*.07, .22, .3*(-1)**k, .7) for k, m in enumerate((72, 76, 79, 84, 88))]; akor('F', T(628), .5, .10); akor('C', T(638), .42, .14); add(piano(72, .6), T(638), .22, 0, .5); add(piano(60, .6), T(638), .2, 0, .5); bip(T(636), (84, 91), .11, .10)
bitir()
