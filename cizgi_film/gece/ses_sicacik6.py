"""SICACIK 6 - BAHAR muzik ve efekt. Kullanim: python3 gece/ses_sicacik6.py CIKTI.wav"""
KARE = 1440; TOHUM = 16
exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
def yavas(x, h): return np.interp(np.arange(0, len(x), h), np.arange(len(x)), x)
def devses(t, d, a, b, g, w=5, dep=.03, pan=0):      # devin kalin mirilti sesi (4. ve 5. bolumle ayni)
    n = tt(d); f = a*(b/a)**(n/d)*(1+dep*np.sin(TAU*w*n)); p = TAU*np.cumsum(f)/SR; x = sum(np.sin(p*k)/k**1.1*(1+.9*np.exp(-((f*k-420)/160)**2)) for k in range(1, 12)); x += .25*alcak(rng.normal(0, 1, len(n)), 500); add(x*np.minimum(n/.06, 1)*np.minimum(1, (d-n)/.12)/2.2, t, g, pan, .45)
def bip(t, ns, g=.13, dt=.075, pan=0.):      # robotun sesi
    for k, m in enumerate(ns):
        if m: x = tt(dt*1.25); f = hz(m); add((np.sin(TAU*f*x)+.22*np.sin(TAU*2*f*x))*np.minimum(x/.008, 1)*np.minimum(1, (dt*1.25-x)/.03), t+k*dt, g, pan, .3)
def cay(t, n, g=.12, dt=.10, inis=False): S = (72, 76, 79, 84, 88, 91, 96, 100); [add(box(S[::-1][k % 8] if inis else S[k % 8], 1.), t+k*dt, g, .4*(-1)**k, .8) for k in range(n)]
def adam(f, soz, g=.28, ton=245, **k): return konus(T(f), soz, ton, g, -.1, **k)      # kardan adamin sesi
def tip(f, g=.2, h=700, pan=0): add(damla(h), T(f), g, pan, .4)
def kusluk(f0, f1, n, g=.10):      # uzaktan bahar kuslari
    for k in range(n): t = T(f0)+(f1-f0)/24*(k+.3*rng.random())/n; m = rng.choice((91, 93, 96, 98)); [add(sweep(hz(m), hz(m+(3, -2, 5)[(k+j) % 3]), .07), t+j*.10, g*.6, .7*(-1)**k, .6) for j in range(2+k % 2)]

# 1) karda tek bir cicek
ortam('ruzgar', 1, 80, .16); [add(yay(m, 1.7, .5, .5), T(1), .07, 0, .5) for m in (48, 55, 60)]
add(sweep(160, 620, .20), T(7), .20, .2, .3); add(pop(420, .14), T(9), .55, .25, .4); add(pat(260, .1), T(9), .5, .25, .3); add(hisirt(.35, 6), T(9), .26, .25, .3); add(boing(300, .55), T(17), .16, .25, .4)
adam(12, 'o-o?', .24); [add(steel(m, 1.), T(22)+k*.085, .20, .3, .6) for k, m in enumerate((67, 72, 76, 79, 84))]; add(sweep(500, 1050, .3), T(22), .08, .3, .5)
civ(T(33), .28, 1.2, -.2); adam(42, 'aaa!', .26, 260); mel([67, 72, 74, 76], T(48), .30, .24, box, .2, .7); [add(yay(m, 1.5, .5, .5), T(46), .09, 0, .5) for m in (52, 55, 60, 64)]
# 2) bahar dalgasi: serinin ezgisi neseli
add(sweep(140, 560, 1.6), T(79), .11, 0, .6); add(vus(2.2, 200, 2400), T(82), .24, 0, .5); [add(pop(420+45*(k % 6), .09), T(93)+k*.125, .15, .6*np.sin(k*2.1), .3) for k in range(15)]
t0 = T(93); ritim(t0, .25, ('C', 'F', 'C', 'G'), 9, .72); mel([67, 72, 74, 76, 0, 74, 72, 69, 67], t0, .25, .27, steel, .1, .4); mel([79, 0, 84, 0, 88, 0, 86, 84], t0+.125, .25, .10, box, .4, .7)
[add(boing(240, .25), T(98+13*k), .11, -.2, .2) for k in range(4)]; [cik2(T(104+10*i), .20, 1.5+.12*(i % 3), .5*(-1)**i) for i in range(4)]; adam(100, 'he-hey!', .24, 260); adam(126, 'la-la-la', .18, 280); kusluk(118, 215, 7)
# 3) ayinin igloo kazagi erir
for k, f in enumerate(range(152, 175, 5)): tip(f, .17, 640+70*(k % 3), .3*(-1)**k)
mel([60, 0, 59, 0, 57, 0, 55], T(152), .13, .18, pluck, .1, .3); add(kes(load('ayimm'), .7, .05, .3), T(153), .16, .1, .3); add(kes(load('catirt'), .4, .01, .1), T(169), .22, 0, .2)
for k in range(11): add(pat(130+17*(k*5 % 7), .13), T(173)+k*.052, .42*(1-.03*k), .5*np.sin(k*1.7), .3)
add(gum(.6), T(181), .5, 0, .3); add(hisirt(.7, 7), T(174), .30, 0, .3); [cik2(T(174+3*k), .26, 1.4+.1*k, .6*(-1)**k) for k in range(4)]; add(hisirt(.4, 3), T(184), .2, 0, .4); [tip(184+2*k, .16, 600+60*k, .3*(-1)**k) for k in range(4)]
add(boing(170, .6), T(186), .22, 0, .4); add(tik(900, .08), T(193), .24, 0, .5); add(kes(load('ayi'), .6, .02, .25), T(190), .20, 0, .4); add(sweep(620, 220, .5), T(196), .12, 0, .5)
[guldur(T(197+5*i), 4, 460+40*i, .15, .5*(-1)**i) for i in range(3)]; [add(pluck(m, .4), T(203)+k*.08, .20, .2, .3) for k, m in enumerate((79, 76, 72, 67))]
# 4) guler... guler... o da damliyor
guldur(T(218), 8, 250, .26, -.1); [add(pluck((72, 76, 79, 76)[k % 4], .25), T(217)+k*.125, .13, .2, .3) for k in range(8)]; akor('C', T(217), 1.2, .08); kusluk(217, 285, 4, .07)
add(sweep(900, 420, .55, 1.2), T(238), .12, -.1, .4); tip(251, .26, 760); adam(246, 'o?', .22); [add(pluck(m, .3), T(246)+k*.21, .16, 0, .3) for k, m in enumerate((64, 63, 62, 61, 60))]
[tip(f, .22, h, p) for f, h, p in ((257, 640, -.3), (262, 700, .3), (266, 580, -.2), (275, 660, .3), (279, 600, -.3), (284, 700, .1))]; adam(260, 'e-e?', .22, 235)
[add(yay(m, .85, .02, .5), T(270), .12, 0, .5) for m in (45, 51, 57, 60, 66)]; add(gum(.6), T(270), .45, 0, .4); adam(271, 'aaa!', .34, 300); civ(T(272), .32, 1.3, -.1)
# 5) yelpaze, sonra ayinin sicak nefesi
t0 = T(296); [add(bas((48, 55, 53, 55, 48)[k], .2), t0+k*.28, .30) for k in range(5)]; [add(vus(.17, 300, 1700), T(295)+k*.21, .20, .5*(-1)**k, .2) for k in range(7)]; [add(firca(), T(295)+k*.21+.1, .10, .5*(-1)**k) for k in range(7)]
mel([76, 74, 72, 74, 76, 0, 79], t0, .14, .18, steel, .1, .4); adam(305, 'ooo', .24, 235); [cik2(T(298+9*i), .14, 1.8, .5*(-1)**i) for i in range(2)]
add(kes(ugul(.55, 900), .54, .25, .05), T(317), .30, .3, .2); devses(T(318), .5, 105, 165, .20, 6, .02, .3); add(sweep(190, 380, .5), T(318), .09, .3, .3)
x = alcak(rng.normal(0, 1, int(.85*SR)), 760); x /= np.abs(x).max(); add(kes(x, .84, .06, .35), T(331), .62, .1, .3); add(kes(load('ayi'), .8, .03, .3), T(331), .24, .3, .3); devses(T(331), .7, 150, 92, .22, 9, .04, .3); adam(333, 'uuu-uuu', .22, 290)
add(sweep(520, 130, .9, .8), T(336), .13, -.1, .4); [tip(338+3*k, .20, 720-40*k, .4*(-1)**k) for k in range(9)]; [add(yay(m, .7, .05, .4), T(351)+k*.30, .11, 0, .5) for k, m in enumerate((58, 57))]; adam(352, 'o-ov', .24, 220); add(kes(load('ayimm'), .5, .03, .2), T(357), .14, .3, .3)
# 6) devin golgesi... ve ter damlasi
add(kes(ugul(1.4, 150), 1.35, .5, .3), T(368), .42, 0, .3); add(sweep(300, 90, 1.0), T(370), .13, 0, .4); add(gum(.8), T(392), .5, 0, .4); devses(T(393), .8, 104, 128, .30); adam(389, 'aah', .24, 230); [add(box(m), T(394)+k*.09, .16, .3*(-1)**k, .7) for k, m in enumerate((72, 76, 79, 84))]; akor('F', T(392), 1.0, .10)
[cik2(T(400+7*i), .18, 1.6+.1*i, .5*(-1)**i) for i in range(2)]; [add(pluck(48+k, .2), T(405)+k*.085, .14, 0, .3) for k in range(8)]; add(vizz(500, 760, .5, 11, .05), T(406), .08, 0, .4)
add(sweep(1250, 330, .38, 1.1), T(419), .16, 0, .4); add(pat(150, .2), T(428), .8, 0, .4); add(hisirt(.4, 4), T(428), .40, 0, .4); add(gum(.6), T(428), .5, 0, .3); [tip(429+2*k, .22, 560+90*(k % 4), .5*(-1)**k) for k in range(7)]
devses(T(434), .42, 150, 104, .32, 6, .04); adam(436, 'pu-u', .20, 300); [add(yay(m, .5, .03, .3), T(435), .09, 0, .4) for m in (53, 56, 59)]
# 7) gun batimi: ufacik kaldi
for c, f in (('Am', 445), ('F', 469), ('C', 493), ('G', 517)): akor(c, T(f), 1.12, .115); add(piano(AK[c][0]+12, 1.2), T(f), .13, -.2, .5)
mel([69, 0, 72, 71, 0, 69, 64, 0, 65, 0, 69, 67, 0, 0, 67, 72, 74, 76, 0, 74, 72, 0], T(446), .17, .30, piano, .1, .6)
adam(452, 'mmm', .14, 215, hiz=.2); [tip(f, .20, 520, .1) for f in (478, 500, 520)]; aglat(T(488), 2, 620, .10, -.4); adam(509, 'aaa', .15, 225); add(hisirt(.35, 7), T(512), .24, -.2, .3); civ(T(531), .20, .95, -.2); tip(536, .16, 640)
# 8) fener ve Ay
[add(yay(m, 2.8, .6, .6), T(541), .10, 0, .6) for m in (41, 53, 57, 60, 64)]; mel([72, 0, 76, 0, 79, 0, 77, 0, 72], T(542), .22, .14, box, .2, .8)
for f in (552, 563): add(tik(1300, .08), T(f), .22, .3, .3); add(vus(.28, 300, 1500), T(f), .16, -.1); add(tik(1700, .08), T(f+7), .22, .3, .3)
civ(T(545), .22, 1.1, -.2)
for f in (578, 586): add(sweep(420, 260, .16), T(f), .18, 0, .7); add(box(79, 1.2), T(f+3), .20, .1, .9); add(gum(.4), T(f), .30, 0, .5)
civ(T(592), .44, 1.2, -.1); civ(T(599), .36, 1.35, 0); cay(T(592), 5, .10, .09); [cik2(T(596+3*i), .14, 1.7, .4*(-1)**i) for i in range(2)]
# 9) robotta yedek ampul var
[add(yay(m, 2.8, .4, .5), T(607), .09, 0, .5) for m in (48, 55, 60, 64)]; mel([60, 64, 67, 72, 0, 71, 69, 67, 0, 72, 74, 76], T(608), .165, .18, pluck, .1, .4)
bip(T(609), (76, 79, 84), .13); add(boing(330, .35), T(612), .12, .1, .4); [add(tik(700+80*(k % 2), .06), T(626)+k*.12, .20, .1, .2) for k in range(5)]; bip(T(629), (79, 84, 88, 84), .11)
add(sweep(210, 640, .36), T(640), .16, .1, .4); add(pop(330, .16), T(645), .35, .1, .4); add(tik(2600, .3), T(646), .10, .1, .8); bip(T(648), (72, 74, 76), .11, .07); add(vus(.55, 250, 2600), T(655), .50, -.2, .4); add(sweep(420, 1500, .5), T(656), .11, -.4, .6); add(boing(260, .3), T(655), .14)
bip(T(663), (88, 91, 0, 88, 91), .12, .08); cay(T(664), 5, .09, .08)
# 10) parasut
add(sweep(1050, 300, 1.75), T(679), .10, 0, .6); ortam('ruzgar', 679, 724, .20); [akor(c, T(f), .95, .12) for c, f in (('F', 679), ('G', 700), ('C', 722))]; mel([84, 83, 81, 79, 0, 77, 76, 74, 0, 72], T(680), .175, .19, steel, .1, .5)
[cik2(T(690+8*i), .18, 1.5+.12*i, .5*(-1)**i) for i in range(4)]; adam(700, 'ooo?', .18, 300); add(gum(1.), T(722), .85, 0, .4); add(tik(1900, .35), T(722), .18, .1, .8); add(boing(150, .5), T(723), .20, 0, .4)
add(vus(.7, 250, 1500), T(727), .32, .2, .3); add(hisirt(.6, 8), T(729), .26, .1, .3); [cik2(T(730+4*i), .20, 1.6, .5*(-1)**i) for i in range(2)]; civ(T(737), .34, 1.15, 0); [add(box(m), T(738)+k*.08, .18, .3*(-1)**k, .7) for k, m in enumerate((79, 84, 88, 91))]; guldur(T(744), 3, 480, .12, .4)
# 11) el birligi: kartoplari, devin buz nefesi, cam kapanir
t0 = T(757); [add(bas((48, 48, 53, 53, 55, 55)[k], .2), t0+k*.25, .32) for k in range(6)]; [add(firca(), t0+(k+.5)*.25, .14, .3) for k in range(6)]
for k, h in enumerate((764, 772, 780, 787)): add(vus(.32, 350, 1900), T(h-9), .30, .6*(-1)**(k+1), .2); cik2(T(h-9), .22, 1.5+.1*k, .6*(-1)**(k+1)); add(pat(230-10*k, .13), T(h), .62, 0, .3); add(hisirt(.16, 5), T(h), .30, 0, .3); add(boing(200+40*k, .28), T(h), .15, 0, .3); add(steel((67, 72, 76, 79)[k], .6), T(h), .24, .1, .5)
adam(789, 'o-hoo!', .24, 255); add(kes(ugul(.4, 1100), .38, .2, .04), T(785), .22, 0, .2)
x = alcak(rng.normal(0, 1, int(1.05*SR)), 3000)-alcak(rng.normal(0, 1, int(1.05*SR)), 400)*.3; x /= np.abs(x).max(); add(kes(x, 1.04, .08, .35), T(793), .46, 0, .5); devses(T(793), .75, 128, 104, .22, 7, .03); [add(box(96+(0, 3, 7, 4, 10)[k % 5], .7), T(796)+k*.055, .060, .6*np.sin(k*1.9), .9) for k in range(14)]
add(sweep(700, 240, .24), T(810), .14, 0, .4); add(gum(1.), T(817), .85, 0, .4); add(tik(1650, .5), T(817), .30, 0, .9); add(tik(2480, .4), T(817), .12, 0, .9); add(kes(yavas(load('girdapkar'), .9), 1.0, .06, .4), T(817), .20, 0, .5); [add(pluck(55+k, .2), T(818)+k*.052, .15, 0, .3) for k in range(12)]
add(pop(380, .16), T(834), .50, 0, .4); akor('C', T(834), .75, .20); add(steel(72, 1.2), T(834), .24, 0, .6); add(steel(79, 1.2), T(834), .20, .2, .6); add(steel(84, 1.2), T(834), .20, -.2, .6); adam(835, 'ta-daa!', .34, 290); [cik2(T(837+2*i), .24, 1.5+.12*i, .6*(-1)**i) for i in range(4)]; civ(T(838), .36, 1.2, 0)
# 12) kardan adam ilk kez baharin icinde: serinin ezgisi
for c, f in (('C', 847), ('F', 872), ('G', 897), ('C', 922)): akor(c, T(f), 1.15, .14); add(piano(AK[c][0], 1.4), T(f), .20, -.2, .5)
mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 71, 74, 72, 0, 76, 79], T(848), .255, .34, piano, .1, .6); arp('C', T(850), .13, 7, .08); arp('F', T(873), .13, 7, .08); arp('G', T(898), .13, 7, .08); arp('C', T(923), .13, 7, .10)
adam(862, 'ooo', .20, 235); adam(880, 'a-a?', .18, 270); [add(firca(), T(876)+k*.09, .035, .3, .2) for k in range(10)]; add(box(91, 1.), T(900), .20, .1, .8); adam(904, 'hi-hi', .22, 300); kusluk(850, 945, 7, .07)
[add(pop(500+60*k, .1), T(926)+k*.16, .14, .4*(-1)**k, .4) for k in range(5)]; [cik2(T(906+9*i), .16, 1.5+.1*i, .6*(-1)**i) for i in range(4)]; add(kes(load('ayimm'), .8, .05, .3), T(930), .20, .4, .3)
# 13) araba gezisi
t0 = T(949); ritim(t0, .25, ('C', 'G', 'Am', 'F'), 16, .92); mel([79, 0, 84, 86, 88, 0, 86, 84, 83, 0, 86, 84, 83, 0, 79, 0, 81, 0, 84, 86, 88, 0, 86, 84, 81, 0, 79, 81, 84, 0, 84, 0], t0, .125, .27, steel, -.1, .4)
[add(kes(yavas(load('gicir'), 1.3), .16, .01, .06), T(951)+k*.5, .09, .3*(-1)**k, .2) for k in range(8)]; [add(tik(620+90*(k % 2), .05), T(949)+k*.125, .10, .4*(-1)**k, .1) for k in range(31)]; adam(953, 'yu-huu!', .32, 280); adam(988, 'yu-huu!', .26, 305); adam(1020, 'he-hey!', .26, 285)
[cik2(T(958+9*i), .20, 1.4+.12*(i % 4), .6*(-1)**i) for i in range(9)]; add(kes(load('ayi'), .6, .02, .25), T(972), .16, .3, .4); add(kes(load('ayimm'), .6, .02, .25), T(1008), .16, .3, .4); [civ(T(f), .28, 1.2, .3) for f in (966, 1000, 1034)]
# 14) yaz: herkes pisiyor
n = tt(4.1); c_ = alcak(rng.normal(0, 1, len(n)), 5200)-alcak(rng.normal(0, 1, len(n)), 2600); c_ = c_/np.abs(c_).max()*(.55+.45*np.sin(TAU*17*n))*(.6+.4*np.sin(TAU*.7*n)); add(kes(c_, 4.05, .3, .5), T(1046), .060, .4, .3)
mel([64, 0, 0, 62, 0, 60, 0, 0, 59, 0, 0, 57], T(1047), .13, .20, pluck, .1, .4); [add(bas(m, .3), T(1046)+k*.62, .28) for k, m in enumerate((45, 45, 43))]
[add(kes(ugul(.16, 1600), .15, .03, .08), T(1048)+k*.26, .15, .5*(-1)**k, .1) for k in range(6)]; add(kes(load('ayimm'), .8, .05, .3), T(1052), .18, .4, .3); [tip(1056+7*k, .14, 520, .5*(-1)**k) for k in range(3)]; adam(1062, 'mm-hmm', .18, 235)
for k in range(5): add(sweep(320+40*k, 900+60*k, .16), T(1078+7*k), .09, .5*(-1)**k, .3); add(pop(300+45*k, .13), T(1089+7*k-1), .42, .5*(-1)**k, .3); add(vizz(1300, 900, .16, 16, .06), T(1090+7*k), .045, .5*(-1)**k, .3); add(pluck((60, 62, 64, 65, 67)[k], .3), T(1089+7*k-1), .20, 0, .3)
adam(1102, 'o?', .22, 260); add(vus(.2, 300, 1800), T(1101), .18, -.1); [cik2(T(1108+6*i), .16, 1.7, .5*(-1)**i) for i in range(2)]; adam(1121, 'e-hey!', .30, 285); cay(T(1122), 8, .13, .09); add(sweep(400, 1100, .6), T(1132), .10, 0, .6)
# 15) hepsi iceride
for c, f in (('C', 1147), ('F', 1166), ('C', 1185)): akor(c, T(f), .95, .13)
mel([72, 76, 79, 84, 0, 83, 81, 79, 0, 76, 74, 72, 0, 79], T(1148), .16, .22, box, .2, .7); mel([48, 0, 55, 0, 53, 0, 57, 0, 48, 0, 55], T(1148), .20, .14, pluck, 0, .3); [cik2(T(1150+8*i), .18, 1.4+.1*(i % 4), .6*(-1)**i) for i in range(5)]; guldur(T(1152), 4, 270, .18, -.2); add(kes(load('ayimm'), 1.0, .05, .4), T(1162), .26, .1, .3); adam(1180, 'mmm', .18, 230, hiz=.2); ortam('ruzgar', 1147, 1204, .10)
add(sweep(170, 70, .9), T(1203), .26, 0, .4); add(kes(ugul(1.35, 130), 1.3, .4, .3), T(1204), .55, 0, .3); [add(yay(m, 1.2, .4, .3), T(1206), .11, 0, .4) for m in (41, 47, 50)]; [cik2(T(1213+4*i), .22, 1.3-.1*i, .5*(-1)**i) for i in range(3)]; adam(1216, 'o-o?', .24, 250)
# 16) dev kureyi bulur
add(gum(1.4), T(1243), .95, 0, .4); add(gum(.8), T(1250), .55, 0, .4); devses(T(1240), .75, 118, 84, .42, 4, .03); [add(kes(ugul(.24, 900), .23, .05, .1), T(1246)+k*.36, .24, 0, .2) for k in range(3)]; [tip(1248+6*k, .16, 380, .3*(-1)**k) for k in range(3)]; bizir(T(1246), .6, .07, 0)
add(sweep(110, 360, .8), T(1264), .16, 0, .4); add(hisirt(.4, 7), T(1264), .24, 0, .3); [add(pluck(m, .3), T(1266)+k*.10, .20, 0, .3) for k, m in enumerate((55, 59, 62, 65, 67, 71))]; [cik2(T(1267+3*i), .24, 1.7+.1*i, .5*(-1)**i) for i in range(4)]
devses(T(1284), .30, 120, 200, .38); devses(T(1292), .60, 190, 150, .44, 6, .05); [add(box(m), T(1287)+k*.07, .22, .3*(-1)**k, .7) for k, m in enumerate((72, 76, 79, 84, 88))]; akor('C', T(1287), .95, .12)
# 17) sallar!
t0 = T(1310); ritim(t0, .2114, ('C', 'F'), 9, .75)
for k in range(9): add(hisirt(.13, 2), t0+k*.2114, .24, .6*(-1)**k, .2); add(tik(1500+200*(k % 3), .12), t0+k*.2114+.05, .13, .5*(-1)**k, .5); add(pat(210+20*(k % 4), .08), t0+k*.2114+.1, .26, .5*(-1)**(k+1), .2)
mel([84, 88, 86, 89, 88, 91, 89, 93, 91, 95, 93, 96, 95, 98, 96, 100], t0, .1057, .15, steel, .2, .4); adam(1312, 'vo-vo-voo-voo-vov!', .28, 320); [cik2(T(1313+4*i), .26, 1.3+.15*(i % 4), .7*(-1)**i) for i in range(9)]; add(kes(load('ayi'), .9, .02, .3), T(1322), .22, .2, .3)
for k in range(6): devses(T(1322)+k*.20, .13, 150-6*k, 128-6*k, .30, 5, .02)
add(sweep(900, 260, .5), T(1350), .12, 0, .5); add(vizz(700, 420, .5, 9, .08), T(1351), .09, 0, .4); adam(1356, 'o-oo', .18, 260); [cik2(T(1356+4*i), .12, 1.2, .4*(-1)**i) for i in range(2)]
# 18) yanagina yaslar... kelebek... ha... haa... haaa
[add(yay(m, 1.9, .3, .5), T(1369), .11, 0, .5) for m in (48, 55, 60, 64)]; mel([67, 72, 74, 76, 0, 74, 72], T(1370), .20, .26, piano, .1, .6); add(pop(240, .2), T(1378), .30, .3, .3); add(kes(yavas(load('mirilti'), .7), 1.2, .2, .4), T(1378), .32, 0, .3); devses(T(1379), .9, 128, 104, .30, 4, .03)
[add(firca(), T(1384)+k*.075, .05, .5-.05*k, .2) for k in range(11)]; add(box(96, .9), T(1404), .26, 0, .8); add(tik(2200, .08), T(1405), .10, 0, .5)
for f, d, a, b_, g in ((1412, .30, 118, 185, .40), (1422, .36, 135, 222, .48), (1432, .36, 150, 300, .56)): devses(T(f), d, a, b_, g, 8, .03); add(kes(ugul(d, 1200), d-.01, .12, .04), T(f), .32)
[add(yay(m, 1.2, .8, .06), T(1412), .10, 0, .4) for m in (55, 59, 62, 65)]; [add(pluck(55+k, .15), T(1412)+k*.095, .13+.012*k, 0, .2) for k in range(12)]; adam(1420, 'o-o!', .20, 290); [cik2(T(1424+4*i), .20, 1.6+.1*i, .5*(-1)**i) for i in range(3)]
bitir()
