KARE = 666; TOHUM = 21; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# serinin ezgisi "Gevis": agir, sallanan, komik; sol-mi-re-do / la-do-sol. Gevis turu 2*pi/.30 = 20.94 kare; muzik vurusu da ayni ritimde (b = tur/2)
CIG = .30; TUR = TAU/CIG/24; B = TUR/2
def gev(f0, f1, g=.10, pan=-.3, h=1.7):      # her turda bir yumusak "krup"
    k = int(np.ceil(f0*CIG/TAU))
    while k*TAU/CIG < f1: ye(k*TAU/CIG+1, 1, g, h, pan); add(pat(150, .06), T(k*TAU/CIG+9), g*.7, pan, .1); k += 1
def isin(f0, f1, g=.07, a=58, tit=5.):      # isin ugultusu: yumusak, tiz degil
    d = (f1-f0)/24; t = tt(d); x = sum(np.sin(TAU*hz(a+q)*t+.8*np.sin(TAU*tit*t))/(1+i) for i, q in enumerate((0, 7, 12.05))); add(kes(x*(.8+.2*np.sin(TAU*tit*t)), d, .12, .15), T(f0), g, 0, .3)
def can(f, g=.10, n=1, m=79): [add(steel(m, .8), T(f+k*4), g*.7**k, -.25, .35) for k in range(n)]
ortam('ruzgar', 1, 666, .025)
def cirpi(f, g=.02): t = tt(.35); add(np.sin(TAU*3300*t)*(np.sin(TAU*28*t) > .1)*np.hanning(len(t)), T(f), g, .5, .4)      # agustos bocegi, cok kisik
[cirpi(f) for f in (20, 34, 392, 440, 454, 590, 604, 640)]
# --- 1: isin iner
add(sweep(900, 260, .55), T(1), .10, 0, .4); add(vus(.5, 300, 1500), T(1), .16); isin(6, 66); gev(1, 66); sirilti(T(15), 5, 74, .05, .06)
guldur(T(20), 4, 430, .13, .1); can(26, .07); konus(T(50), 'hi-mm?', 430, .20, .1)
# --- 2: ellerini ovusturur, durur, kola yapisir
isin(67, 116, .05); guldur(T(69), 6, 440, .22); [add(hisirt(.07, 5), T(68+4*k), .05, .1*(-1)**k) for k in range(5)]; konus(T(92), 'e?', 410, .26); konus(T(99), 'ha-ha!', 450, .24); add(gicir_ := kes(load('gicir'), .4, .02, .15), T(104), .12, .2); add(pat(180), T(113), .4, .2)
# --- 3: cicek pof, tas, kazik + kus
isin(117, 200, .055); gev(117, 142); add(pop(420), T(128), .28, .1); add(vizz(330, 620, .9, 7, .02), T(129), .035, 0, .3); add(kes(load('chomp'), .35), T(157), .42, -.15); add(pop(260), T(158), .16, -.15); gev(166, 200, .13)
add(yuvarla(.45), T(134), .22, .4); add(pop(230), T(143), .22, .4); [add(pat(130, .07), T(155+2*k), .16, .3) for k in range(4)]; add(pop(170, .16), T(163), .40, .3); civ(T(164), .20, 1.0, .3); civ(T(171), .14, 1.15, .3); add(vizz(220, 400, 1.2, 6, .02), T(165), .035, .3, .3)
# --- 4: kus pencerede; kol sonuna kadar
isin(201, 272, .06, 60); konus(T(203), 'oo?', 420, .22); civ(T(221), .16, .95, .5); konus(T(226), 'ii-e?', 430, .20); konus(T(235), 'gırr-gırr!'.replace('ı', 'e'), 330, .26); add(kes(np.tile(gicir_, 2), .6, .03, .1), T(242), .16, .2); bizir(T(244), 1.15, .10)
konus(T(243), 'eee-aaaa-aaaa!', 360, .30, egim=-.6); add(sweep(150, 330, 1.2), T(243), .07, 0, .2)
# --- 5: isin ters ceker, asagi kayar
isin(273, 330, .065, 60, 7.); bizir(T(273), .9, .08); gev(273, 330, .08); add(sweep(620, 180, 1.7, .8), T(287), .10, .1, .35); konus(T(289), 'o? o-o-oo!', 430, .28, .1); civ(T(296), .10, 1.05, .3); [add(gicir_, T(292+14*k), .06, .1) for k in range(2)]
# --- 6: panik
isin(331, 366, .05, 57, 9.); [add(tik(700+130*(k % 3)), T(332+5*k), .10, -.1) for k in range(7)]; ciglik(T(332), .55, 430, .22); konus(T(346), 'a-a-a-aaa!', 460, .25); add(sweep(420, 150, 1.4), T(331), .09, 0, .3)
# --- 7: pof, can, kazik, tas
ciglik(T(367), .35, 440, .20, .3); add(sweep(200, 90, .4), T(367), .14, .3); add(gum(.8), T(376), .62, .3, .3); add(hisirt(.4, 9), T(376), .30, .3); add(boing(130, .5), T(378), .14, .3); can(380, .12, 3)
add(sweep(520, 200, .35), T(376), .05, .2); add(pat(120, .14), T(385), .6, .2); civ(T(386), .18, 1.1, .2); add(sweep(700, 300, .5), T(392), .045, .4); add(steel(67, .7), T(403), .22, .35, .3); add(pat(260), T(403), .4, .35); konus(T(405), 'ay!', 430, .28, .3); add(pat(110, .12), T(416), .30, .6); add(yuvarla(.2), T(417), .08, .6); konus(T(420), 'off', 330, .18, .3, egim=1.5)
# --- 8: inek ot koparir, uzatir
gev(431, 441, .10); add(kes(load('emis'), .3, .02, .1), T(434), .12, -.3); add(pop(300, .14), T(436), .22, .3); aglat(T(443), 2, 380, .11, .35); add(hisirt(.4, 7), T(449), .14, -.3); add(kes(load('kitir'), .25, .01, .05), T(458), .26, -.3); add(hisirt(.25, 3), T(460), .18, -.3); can(468, .06)
t_ = tt(1.0); add(hece('u', 118, 92, .75, .01, .05), T(479), .20, -.3, .25)      # kisa, bogazdan "muu"
konus(T(486), 'e?', 420, .20, .3); add(hisirt(.2, 4), T(500), .10, .1)
# --- 9: suphe, isirik, hayranlik
konus(T(517), 'hm-mm?', 400, .27); add(kes(load('chomp'), .3), T(536), .34, 0); [ye(TAU/CIG*k+1+q, 1, .28, 2.0, .05) for k in (26,) for q in (0, 10)]; sirilti(T(555), 8, 79, .075, .055); konus(T(556), 'mm-mm-ooo!', 430, .27); add(boing(320, .3), T(555), .06)
# --- 10: ayni ritimde gevis; el kola... inek bakar... el doner
gev(566, 666, .13, -.3); gev(566, 666, .11, .35, 2.1); guldur(T(619), 3, 420, .10, .35); add(pluck(43, .5), T(634), .30); can(633, .05); add(pop(340, .09), T(645), .14, .3); guldur(T(650), 3, 460, .18, .35); civ(T(657), .08, 1., .1)
# --- muzik: "Gevis" ezgisi. Bolum bolum: neseli tuba yuruyusu -> gerilim -> dususte sus -> yumusak ukulele -> ikili tekrar
BR = [(67, 64, 62, 60), (57, 60, 55, 0), (67, 64, 62, 60), (62, 59, 60, 0)]
def yuruyus(f0, n, g=1., ins=pluck, o=0, sus=0):
    for k in range(n):
        t = T(f0)+k*B; c = ('C', 'F', 'C', 'G')[(k//4) % 4]; add(bas(AK[c][0]-(0 if k % 2 == 0 else 5), .34), t, .42*g, -.05, .1); uku(AK[c][1:], t+B/2, .06*g) if k % 2 else add(firca(), t+B/2, .08*g, .2); q = BR[(k//4) % 4][k % 4]
        if q and not (sus and k % 8 > 3): add(ins(q+o), t, .17*g, .12, .3)
yuruyus(1, 6, .8); yuruyus(67, 4, .8); yuruyus(117, 8, .9, pluck, 0, 1)
for k in range(8): add(bas(40+k//2, .3), T(235)+k*.19, .26+.02*k, 0, .1)      # kol cekilirken yukselen gerilim
for k in range(11): add(pluck(72-k, .35), T(287)+k*.155, .14, .1, .3); add(bas(48-k, .3), T(287)+k*.155, .22)      # dusus: kromatik inis
for k in range(8): add(pluck((55, 58)[k % 2]+k//2, .2), T(331)+k*.17, .13, 0, .2)
add(bas(36, .6), T(376), .5); add(pluck(60, .5), T(420), .12, 0, .4); add(pluck(55, .6), T(426), .12, 0, .4)
akor('F', T(440), 2.2, .06); akor('C', T(490), 2.0, .06)
for k, m in enumerate((67, 64, 62, 60, 57, 60, 55, 0, 67, 64, 62, 64)):
    if m: add(box(m+12, 1.4), T(436)+k*TUR/2.6, .15, .2*(-1)**k, .5)
[add(pluck(m, .35), T(514)+k*B, .20, .1*(-1)**k) for k, m in enumerate((67, 66, 67, 66))]; add(yay(55, .9), T(538), .06, 0, .4); akor('C', T(554), 1.1, .05)
F0 = TAU/CIG*27+1      # ~566: gevis fazina oturur
yuruyus(F0, 7, 1., box, 12); yuruyus(F0+7*B*24+2*B*24, 1, .8, box, 12)
for m in (48, 60, 64, 67, 72): add(piano(m, 1.2, .5), T(655), .16, 0, .4)
bitir()
