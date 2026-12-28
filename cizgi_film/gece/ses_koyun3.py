KARE = 592; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
NINNI_A = [72, 67, 69, 67, 64, 65, 69, 67, 62]; NINNI_B = [72, 67, 69, 67, 64, 65, 62, 59, 60]; YER = (0, 1, 2, 3, 5, 6, 7, 8, 9)      # 12'lik olcude notalarin yeri
def mee(t0, ton=420, d=.45, g=.22, pan=0., egim=.9): n = tt(d); x = hece('e', ton, ton*egim, d, .01, .06)*(.62+.38*np.sign(np.sin(TAU*11*n))*np.minimum(1, n/.08)); add(alcak(x, 3800), t0, g, pan, .2)
def cin(t0, g=.07, pan=0.): t = tt(.5); add(sum(np.sin(TAU*f*t)*a for f, a in ((2350, 1), (3520, .4), (4710, .2)))*np.exp(-t*11)*np.minimum(t/.002, 1), t0, g, pan, .35)
def tep(f0, f1, adim, g=.16, pan=0., p=170): [add(pat(p*(1+.15*(k % 2)), .08), T(f0)+k*adim/24, g, pan, .08) for k in range(int((f1-f0)/adim))]
def ay_ses(t0, soz, ton=150, g=.30, hiz=.17, egim=1.): return konus(t0, soz, ton, g, -.1, hiz, egim, .3)
def gun(t0, soz, ton=440, g=.24, hiz=.10, egim=1., pan=.2): return konus(t0, soz, ton, g, pan, hiz, egim, .15)
def horul(t0, g=.10, h=1.): x = alcak(rng.normal(0, 1, int(.85*SR)), 420*h); n = tt(.85); x = x/np.abs(x).max()*(.5+.5*np.sin(TAU*23*n))*np.sin(np.pi*n/.85)**1.5; add(x, t0, g, 0, .2); add(sweep(520*h, 300*h, .55)*np.hanning(int(.55*SR)), t0+1.0, g*.30, 0, .3)
def ninni(N, t0, b, g=.2, ins=None, o=12, rv=.5): [add((ins or (lambda m: box(m, 1.8)))(m+o), t0+k*b, g, .15*(-1)**k, rv) for k, m in zip(YER, N)]
def kus(t0, g=.03, pan=0., h=1.): [add(vizz(2300*h, 3000*h, .07, 25, .05), t0+k*.11, g, pan, .4) for k in range(3)]
# 1 enerjik uyanis
horul(T(1), .08); add(pop(420, .14), T(3), .30, .3); add(boing(300, .35), T(4), .14, .3); sirilti(T(4), 4, 79, .06, .05); gun(T(10), 'hop!-hop!-hop!-hop!', 470, .20, .155)
for k in range(9): add(pluck((60, 67, 64, 67, 62, 67, 65, 67, 67)[k]+12, .25), T(6)+k*.13, .15, .2, .15); add(firca(), T(6)+k*.13, .08, -.2, .1)
add(vizz(260, 200, .24, 14), T(27), .06, .3); add(vus(.35, 300, 2200), T(33), .26, .2); add(sweep(420, 1050, .32), T(33), .06, .2, .3); gun(T(34), 'yiii!', 500, .15, .12)
add(gum(.8), T(40), .40, .1); add(tik(640, .10), T(40), .20, .1); add(boing(170, .5), T(41), .13, .1); ay_ses(T(43), 'mm', 130, .20, .28); gun(T(48), 'uu', 420, .16, .25, 1.4); [add(tik(1500), T(f), .04) for f in (52, 56)]
# 2 iter, sarilir
[gun(T(f), z, 400, .17, .16) for f, z in ((61, 'hn-gh'), (71, 'hn-ngh'), (81, 'hnnn-gh!'))]; [add(pluck(m, .35), T(60)+k*.17, .21, .1, .15) for k, m in enumerate((48, 50, 51, 53, 54, 55, 56, 57))]; add(vizz(150, 240, 1.2, 9, .05), T(62), .08, .1)
add(vus(.45, 200, 1200), T(88), .24, -.2); add(pat(120, .14), T(98), .36); add(boing(210, .3), T(98), .10); gun(T(98), 'ık'.replace('ı', 'i'), 520, .18, .10); ay_ses(T(102), 'mmm', 130, .20, .32); horul(T(108), .07); gun(T(112), 'e-e?', 430, .12, .13); [add(tik(1500), T(f), .045, .2*(-1)**i) for i, f in enumerate((104, 109, 114))]
# 3 tepinme, sss
tep(121, 143, 3.7, .20, 0, 140); gun(T(122), 'ba-da-bi-da-bu-da-ba-da!', 480, .22, .105, .3, 0); mee(T(130), 480, .3, .09, -.3)
x = rng.normal(0, 1, int(.62*SR)); x = x-alcak(x, 2600); x = alcak(x, 6500); add(x/np.abs(x).max()*np.hanning(len(x))**.6, T(146), .10, 0, .15); add(pluck(60, .4), T(143), .16); gun(T(157), 'ohh', 400, .15, .30, 1.3, 0); cin(T(146), .05)
# 4 parmak ucunda tasima: pizzicato ninni
for k, m in enumerate((60, 55, 57, 55, 0, 52, 53, 57, 55)): (add(pluck(m, .4), T(169)+k*.173, .24, .2*(-1)**k, .2) if m else None)
tep(171, 206, 5.07, .13, 0, 210); [add(bas(m, .3), T(169)+k*.345, .22) for k, m in enumerate((48, 45, 41, 43))]; gun(T(174), 'hi-hi-hi', 460, .11, .17); mee(T(186), 380, .25, .08, .3); horul(T(180), .06)
cin(T(206), .12); add(boing(140, .5), T(206), .16); add(gum(.5), T(207), .26); mee(T(208), 600, .30, .15, -.2, 1.2); mee(T(209), 330, .34, .12, .3); add(sweep(500, 260, .5), T(209), .05, 0, .3); add(vizz(210, 170, .6, 5, .08), T(212), .10)
# 5 burun buruna
ay_ses(T(236), 'mm-mh?', 140, .22, .24); gun(T(231), 'ba-da-', 470, .12); add(pop(300, .12), T(255), .18); add(steel(76, .8), T(256), .07, .2, .5); [add(tik(1500), T(f), .05, .3*(-1)**i) for i, f in enumerate((262, 267))]
for k, m in enumerate((60, 64, 67)): add(piano(m+12, 2.0), T(266)+k*.22, .14, .1*k, .5)
akor('C', T(264), 1.1, .09); gun(T(272), 'oo', 430, .12, .22, 1.3)
# 6 sarilma: ninni yayli+piyano
b = .305; t6 = T(281)
for i, c in enumerate(('C', 'Am', 'F', 'G')): akor(c, t6+i*.70, .95, .11)
ninni(NINNI_A, t6, b*.92, .20, lambda m: piano(m, 2.0), 0); ay_ses(T(285), 'ooh', 150, .24, .26, .6); gun(T(300), 'mm!', 460, .12, .14); add(vus(.3, 300, 1800), T(304), .18); add(pat(130, .14), T(313), .30); gun(T(315), 'hi-hi', 440, .15); ay_ses(T(320), 'mmm', 140, .18, .4, .4); sirilti(T(318), 7, 79, .05, .07); add(sweep(180, 420, 1.1)*np.hanning(int(1.1*SR)), T(320), .08, 0, .5)
# 7 tutulma: genis akorlar, alkis
for i, (c, d) in enumerate((('C', 1.0), ('F', 1.0), ('G', .95))): akor(c, T(347)+i*.93, 1.4, .13); add(bas(AK[c][0], .6), T(347)+i*.93, .24)
ninni(NINNI_B, T(347), .262, .20, lambda m: piano(m, 2.2), 0); ninni(NINNI_B, T(347), .262, .10); sirilti(T(352), 8, 84, .05, .10); add(kes(ugul(2.6, 220), 2.59, .8, .8), T(347), .10)
konus(T(355), 'ooo', 420, .12, -.1, .30, .3); [add(pat(420+60*(k % 2), .06), T(369)+k*.238*.5, .11, .2*(-1)**k, .2) for k in range(15)]; mee(T(372), 540, .32, .10, -.2, 1.2); mee(T(384), 330, .36, .09, .3); mee(T(396), 470, .32, .08, .1); [cin(T(f), .035, -.1) for f in (374, 386, 398)]
# 8 cak! ve dogus
akor('F', T(415), 1.0, .11); add(vus(.35, 300, 2000), T(430), .22); add(pat(520, .10), T(436), .42); add(firca(), T(436), .30); gun(T(437), 'hey!', 420, .20, .22); ay_ses(T(439), 'he-ey', 160, .20, .2)
akor('G', T(436), 1.0, .11); add(sweep(620, 210, 1.1), T(442), .045, -.3, .4); [add(piano(m, 1.8), T(448)+k*.125, .11+.006*k, .1, .4) for k, m in enumerate((60, 64, 67, 72, 76, 79, 84))]; akor('C', T(466), 1.3, .13); add(kes(hisirt(1.0, 5), .99, .4, .4), T(455), .05); [kus(T(f), .025, pn, h) for f, pn, h in ((462, .5, 1.), (476, -.5, 1.12), (484, .3, .95))]; ay_ses(T(458), 'aah', 140, .14, .34, .7)
# 9 gunes sayar... ve dalar
[kus(T(f), .018, pn, h) for f, pn, h in ((492, -.5, 1.1), (512, .5, 1.), (530, -.3, .95))]
t = T(489)
for k, m in zip(YER, NINNI_A): add(box(m+12, 1.7), T(489)+k*.27+.006*k*k, .20-.008*k, .15*(-1)**k, .5); add(pluck(m, .4), T(489)+k*.27+.006*k*k, .12-.008*k, -.1, .2)
for i, c in enumerate(('C', 'F', 'G')): akor(c, T(489)+i*.98, 1.2, .09)
gun(T(496), 'bi!', 420, .22, .18, 1, 0); add(pop(420, .1), T(497), .12); gun(T(520), 'i-ki', 380, .19, .19, 1, 0); add(pop(510, .1), T(521), .10); tep(490, 552, 5.07, .09, .3, 190); [cin(T(f), .03, .2) for f in range(500, 552, 10)]
add(kes(hece('a', 330, 200, .80, .02, .12), .79, .12, .25), T(526), .18, 0, .3); gun(T(547), 'uu', 330, .10, .28, .5, 0); horul(T(562), .10, 1.4)
add(pluck(55, .4), T(553), .16, .2); mee(T(558), 520, .22, .09, .2, 1.3); add(tik(1500), T(566), .05); add(pluck(50, .6), T(570), .22, .1); add(pluck(44, .7), T(576), .22, .1); cin(T(570), .06, .2); konus(T(579), 'o-oh', 420, .18, .1, .17)
bitir()
