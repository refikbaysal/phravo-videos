KARE = 662; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# serinin ninnisi (3/4): A sorar, B cevaplar.  Diger bolumler NINNI_A / NINNI_B'yi kullanabilir
NINNI_A = [72, 67, 69, 67, 0, 64, 65, 69, 67, 62, 0, 0]; NINNI_B = [72, 67, 69, 67, 0, 64, 65, 62, 59, 60, 0, 0]
def mee(t0, ton=420, d=.45, g=.22, pan=0., egim=.9): n = tt(d); x = hece('e', ton, ton*egim, d, .01, .06)*(.62+.38*np.sign(np.sin(TAU*11*n))*np.minimum(1, n/.08)); add(alcak(x, 3800), t0, g, pan, .2)
def cin(t0, g=.07, pan=0.): t = tt(.5); add(sum(np.sin(TAU*f*t)*a for f, a in ((2350, 1), (3520, .4), (4710, .2)))*np.exp(-t*11)*np.minimum(t/.002, 1), t0, g, pan, .35)      # Pitir'in cani
def tep(f0, f1, adim, g=.16, pan=0., p=170): [add(pat(p*(1+.15*(k % 2)), .08), T(f0)+k*adim/24, g, pan, .08) for k in range(int((f1-f0)/adim))]
def ay_ses(t0, soz, ton=150, g=.30, hiz=.17, egim=1.): return konus(t0, soz, ton, g, 0, hiz, egim, .3)
def horul(t0, g=.10): x = alcak(rng.normal(0, 1, int(.85*SR)), 420); n = tt(.85); x = x/np.abs(x).max()*(.5+.5*np.sin(TAU*23*n))*np.sin(np.pi*n/.85)**1.5; add(x, t0, g, 0, .2); add(sweep(520, 300, .55)*np.hanning(int(.55*SR)), t0+1.05, g*.30, 0, .3)
def fren(t0, g=.2): add(vus(.38, 500, 3000), t0-.06, g*1.1, 0, .15); add(vizz(620, 300, .26, 22, .10), t0-.02, g*.35, 0, .15)
# gece ortami: cok kisik cirik bocegi
for k in range(26): [add(np.sin(TAU*3900*tt(.03))*np.hanning(int(.03*SR)), .3+k*1.05+q*.055, .010, .6*(-1)**k, .3) for q in range(3)]
# 1-2 ninni: kutu + yayli, gozler kapandikca yavaslar
t = .05
for k, m in enumerate(NINNI_A):
    if m: add(box(m+12, 1.8), t, .24*(1-.03*k), .15*(-1)**k, .5); (add(box(m, 1.4), t, .07, 0, .5) if k % 3 == 0 else None)
    t += .325+.010*k
for i, c in enumerate(('C', 'Am', 'F', 'G')): akor(c, .0+i*1.10, 1.35, .10)
add(boing(260, .3), T(9)-.03, .10); tep(10, 24, 4, .13, .4); mee(T(3), 330, .38, .13, .2)
tep(27, 35, 4, .12, -.4); add(vus(.35, 300, 1600), T(34), .22, -.1); add(pat(150, .12), T(50), .30, .1); tep(52, 64, 4, .11, .4); mee(T(38), 500, .32, .13, 0)
ay_ses(T(3), 'bi', 150, .26); ay_ses(T(40), 'i-ki', 145, .26, .14); [add(pop(420+90*i), T(a), .12) for i, a in enumerate((3, 39))]
add(kes(hece('a', 175, 105, .95, .02, .12), .94, .12, .3), T(67), .24, 0, .4); ay_ses(T(88), 'uu', 120, .16, .3, .4)
# 3 kosu ve zink
tep(99, 121, 3.0, .20, .1, 200); [cin(T(f), .045, .1) for f in range(100, 121, 6)]; mee(T(101), 560, .30, .17); mel([60, 64, 67, 72], T(105), .15, .12, pluck, .1, .15)
fren(T(121), .22); add(boing(150, .55), T(122), .20); cin(T(122), .10); cin(T(127), .06); add(load('gulp'), T(136), .26, 0, .1); [add(tik(1500), T(f), .05, .3) for f in (131, 141)]
# 4 goz pat acilir
add(pop(300, .14), T(147), .34); add(steel(76, .7), T(147), .10, .2, .4); add(steel(82, .7), T(147)+.02, .07, -.2, .4); ay_ses(T(149), 'hi?', 165, .32, .22); add(sweep(420, 250, .28), T(155), .06, 0, .2); [add(tik(1500), T(f), .05, .3*(-1)**i) for i, f in enumerate((160, 166))]
# 5 ikinci deneme: parmak ucu pizzicato
for i, m in enumerate([48, 0, 51, 0, 53, 54, 55, 0]): (add(pluck(m, .4), T(171)+i*.125, .24, .1, .2) if m else None)
tep(171, 185, 3.5, .10, -.2); add(hisirt(.12, 5), T(187), .07, -.2); add(hisirt(.12, 5), T(190), .07, -.2); konus(T(186), 'hm!', 420, .14, -.2)
tep(192, 204, 2.6, .20, -.1, 210); fren(T(204), .20); add(boing(130, .6), T(205), .18); cin(T(205), .10); mee(T(206), 600, .30, .15, 0, 1.25); add(pat(140, .12), T(213), .24); ay_ses(T(208), 'oo', 170, .24, .24, 1.2)
# 6 yay
bizir(T(226), .62, .09); [add(vizz(260+30*i, 330+30*i, .10, 20, .05), T(226)+i*.12, .09) for i in range(5)]; konus(T(224), 'hi-hi', 430, .13)
add(boing(210, .8), T(242), .34); add(vus(.45, 300, 2400), T(242), .30); add(sweep(330, 990, .55, .7), T(243), .055, 0, .4); konus(T(244), 'yii!', 480, .20, 0, .30)
[cin(T(f), .05, -.3) for f in (258, 264, 270, 276)]; add(pluck(67, .3), T(262), .15, -.2); add(pluck(66, .3), T(268), .15, .2); konus(T(264), 'he-he', 440, .16, -.3, .10); ay_ses(T(271), 'mm?', 150, .22, .22)
add(sweep(1100, 300, .62, 1.2), T(281), .06, -.2, .3); konus(T(283), 'aaa!', 520, .18, -.2, .2); add(gum(), T(297), .42, -.15, .2); add(vus(.3, 200, 900), T(298), .18, -.15); cin(T(298), .08, -.2); ay_ses(T(299), 'of', 140, .16, .16)
# 7 tren
tep(305, 332, 2.4, .13, .1, 160); konus(T(306), 'e-e-eh', 210, .17, .1, .16); mee(T(312), 600, .35, .14, -.1); mee(T(323), 640, .30, .14, -.1, 1.2); mel([48, 50, 51, 53, 54, 55, 56, 57], T(306), .125, .16, pluck, .1, .15); add(vus(.7, 250, 900), T(312), .10)
for i, (f, tn) in enumerate(((332, 250), (341, 470), (349, 520))): add(gum(.8), T(f), .34-.03*i, .1*i, .15); add(boing(170+40*i, .35), T(f)+.02, .12, .1*i); mee(T(f)+.03, tn, .26, .16, .12*i); cin(T(f)+.02, .07, -.1); add(tik(700, .06), T(f), .10)
mee(T(359), 560, .42, .12, -.1, .7); [add(sweep(300, 220, .16), T(362)+.0, .05)]
# 8 yalvaris
for a, m in ((0, 69), (.42, 65), (.84, 64)): add(yay(m, .62, .12, .3), T(374)+a, .17, .1, .5)
akor('Dm', T(373), 1.2, .10); ay_ses(T(379), 'uu-uu-uu?', 170, .28, .17)
# 9 bakinma, fark etme
add(pluck(55, .3), T(405), .18, -.4); add(pluck(57, .3), T(411), .18, -.4); add(pluck(60, .3), T(419), .18, .4); mee(T(406), 520, .26, .10, 0, .8); [cin(T(f), .035) for f in (406, 420)]
add(steel(84, 1.), T(428), .13, .3, .5); add(steel(91, 1.), T(428)+.08, .09, .3, .5); mee(T(430), 540, .34, .18, 0, 1.35); cin(T(429), .08)
# 10-11 kasila kasila yuruyus: ninni bu kez adim ritminde
B = .252; t0 = T(441); ritim(t0, B, ('C', 'F', 'C', 'G'), 14, .60)
for k, m in enumerate([72, 67, 69, 67, 64, 0, 65, 69, 67, 62, 0, 0, 72, 74]): (add(steel(m, .6), t0+k*B, .10, .1*(-1)**k, .25), add(pluck(m-12, .3), t0+k*B, .10, -.1, .2)) if m else None
[cin(T(f), .045, .1) for f in range(456, 530, 12)]; tep(453, 530, 6, .08, .1, 230)
add(kes(load('gicir'), .85, .03, .3), T(467), .16, .3, .2); add(pat(260, .08), T(488), .10, .4)
for i, f in enumerate((499, 502, 504)): add(pop(260+40*i, .12), T(f), .16, -.4+.1*i)
ay_ses(T(505), 'ooo', 160, .22, .22, .4)
# 12 suru gecer, 'e olur'
for i, c in enumerate(('C', 'Am', 'G', 'C')): akor(c, T(531)+i*1.29, 1.6, .11)
t = T(531)
for k, m in enumerate(NINNI_B):
    if m: add(box(m+12, 2.), t, .20, .15*(-1)**k, .55); (add(box(m, 1.6), t, .08, 0, .5) if k % 3 == 0 else None)
    t += .405+.006*k
tep(531, 588, 5.6, .09, .3, 170); mee(T(534), 260, .34, .11, .3); mee(T(566), 470, .30, .09, .4); mee(T(578), 540, .28, .07, .2)
ay_ses(T(546), 'e-o-uu', 155, .30, .17, .8); add(kes(hece('a', 150, 95, .7, .01, .15), .69, .1, .3), T(570), .14, 0, .4)
# 13 uyku
horul(T(594), .11); horul(T(640), .08); add(pop(620, .10), T(632), .14, -.2); cin(T(633), .08, -.2); sirilti(T(634), 5, 84, .045, .06); konus(T(637), 'hi', 460, .12, -.2)
bitir()
