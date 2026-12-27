"""SICACIK 4 filminin muzik ve efekt karisimi. Kullanim: python3 ses_sicacik4.py CIKTI.wav"""
import os
D = os.path.dirname(os.path.abspath(__file__)); K_ = open(f'{D}/ses_sicacik3.py').read()
bas_, son_ = K_.split("ortam('ruzgar', 1, 108, .18)")[0], K_.split('# yanki (dairesel')[1]      # calgilar ve son karisim 3. bolumle ortak
exec(bas_.replace('660/24', '672/24').replace('rng(9)', 'rng(14)'))
def devses(t, d, a, b, g, w=5, dep=.03, pan=0):      # devin kalin mirilti sesi
    n = tt(d); f = a*(b/a)**(n/d)*(1+dep*np.sin(TAU*w*n)); p = TAU*np.cumsum(f)/SR; x = sum(np.sin(p*k)/k**1.1*(1+.9*np.exp(-((f*k-420)/160)**2)) for k in range(1, 12)); x += .25*alcak(rng.normal(0, 1, len(n)), 500); add(x*np.minimum(n/.06, 1)*np.minimum(1, (d-n)/.12)/2.2, t, g, pan, .45)
def yavas(x, h): return np.interp(np.arange(0, len(x), h), np.arange(len(x)), x)      # h<1: kalin ve yavas
ortam('ruzgar', 1, 112, .20); ortam('ruzgar', 113, 292, .15); ortam('ruzgar', 293, 440, .08); ortam('ruzgar', 441, 512, .10)
# 1) ayak iner
u_ = ugul(2.05, 200); add(u_*np.linspace(.05, 1, len(u_))**1.6, T(1), .60); add(sweep(900, 160, 2.0, .8), T(1), .10, 0, .4); [add(yay(m, 2.1, .8, .05), T(1), .11, 0, .5) for m in (38, 44, 50)]
for k in range(8): add(pluck((52, 53)[k % 2], .22), T(1)+k*(.30-.018*k), .16+.02*k, 0, .3)
for i, f in enumerate((5, 13, 21, 30, 38)): cik2(T(f), .28, 1.6+.12*(i % 3), .5*(-1)**i)
civ(T(9), .35, .9, -.1); civ(T(26), .4, 1.05, -.1); bizir(T(18), 1.2, .15, -.2)
add(load('dev')[:int(.9*SR)], T(50), 1.2, 0, .2); add(gum(1.6), T(50), 1.2, 0, .3); add(hisirt(.5, 6), T(50), .40)
add(tik(1700, .07), T(60), .22); add(tik(1900, .07), T(62), .18)
# 2) kule ve gidiklama
[add(pluck(m, .25), T(63)+k*.17, .20, 0, .4) for k, m in enumerate((52, 55, 52, 56, 52, 55))]
for k in range(2): add(sweep(420, 980, .13), T(64+7*k), .18, .5); add(pat(330, .07), T(70+7*k), .40, .4); cik2(T(65+7*k), .28, 1.8, .4)
add(sweep(480, 1300, .20), T(78), .20, .4); cik2(T(82), .34, 1.9, .3)
for k in range(9): add(pluck((76, 79, 77, 80, 79, 82, 81, 84, 83)[k], .16), T(84)+k*.08, .20, .3*(-1)**k, .3); add(hisirt(.05, 3), T(84)+k*.08, .22, .2)
for k in range(6): devses(T(86)+k*.115, .10, 118+9*(k % 2), 104, .46, 5, .02)      # hi hi hi
add(kes(yavas(load('giggle'), .62), .75, .03, .15), T(87), .20, 0, .4)
add(sweep(160, 620, .5), T(100), .16, 0, .4); add(hisirt(.5, 6), T(100), .45); add(ugul(.6, 260), T(100), .30); civ(T(103), .45, 1.1, -.1)
# 3) dev
add(load('dev')[:int(1.2*SR)], T(124), 1.4, -.1, .3); add(gum(1.8), T(124), 1.4, 0, .4); add(load('gumbur')[:int(1.1*SR)], T(124), .65)
for m, d_, g in ((36, 2.4, .16), (43, 2.4, .13), (48, 2.3, .12), (55, 2.2, .11), (60, 2.1, .10), (63, 2., .09), (67, 1.9, .09)): add(yay(m, d_, .9, .5), T(120), g, (m-52)/24, .6)
[add(box(m), T(140)+k*.16, .15, .3*(-1)**k, .8) for k, m in enumerate((60, 63, 67, 72, 75, 79))]
[add(vizz(520+60*k, 380, .30, 9, .05), T(134)+k*.22, .08, .3*(-1)**k, .4) for k in range(3)]; add(bas(60, .2), T(161), .3); devses(T(163), .5, 105, 88, .30)
# 4) yuz egilir
add(sweep(520, 150, .8), T(180), .14, 0, .5); add(hisirt(.8, 8), T(180), .40); add(gum(1.1), T(200), .8, 0, .3)
bizir(T(184), .6, .12, .3); cik2(T(190), .26, 1.7, -.5); add(tik(900, .08), T(203), .3); add(tik(1000, .08), T(228), .3)
mel([60, 0, 63, 62, 0, 60, 55], T(198), .20, .26, piano, 0, .6); devses(T(207), .32, 112, 128, .34)
add(kes(ugul(1.0, 700), .75, .15, .3), T(214), .50, 0, .3); devses(T(214), .60, 150, 92, .55, 6, .04)      # hooof
bizir(T(216), .6, .14, -.2); civ(T(222), .35, 1., -.1); akor('Fm', T(206), 1.3, .10)
# 5) usuyen parmaklar, fikir
bizir(T(237), 1.1, .24, -.3); [add(tik(1500+90*(k % 5), .05), T(238)+k*.062, .16, -.4) for k in range(17)]; akor('Am', T(238), 1.1, .10); mel([64, 62, 60, 59], T(240), .22, .22, piano, 0, .6)
[add(box(m), T(264)+k*.06, .26, .3*(-1)**k, .6) for k, m in enumerate((72, 76, 79, 84, 88))]; add(sweep(400, 900, .18), T(262), .14); civ(T(273), .5, 1.1, -.1)
for i in range(4): add(sweep(500, 1050, .11), T(274+3*i), .12, .4*(-1)**i); cik2(T(272+4*i), .30, 1.6+.1*i, .4*(-1)**i); add(pat(340, .06), T(281+2*i), .26, .4*(-1)**i)
# 6) her parmaga bir baslik: serinin ezgisi
t0 = T(293); b = 6./24; ritim(t0, b, ('C', 'F', 'G', 'C'), 16); mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 69, 72, 74, 76, 79, 0, 76, 79, 81, 79, 0, 76, 74, 72, 74, 0, 71, 0, 72, 0, 84, 0], t0, b/2, .29, steel, -.1, .35)
for k in range(12): add(pat(300, .06), T(296+7*k), .24, -.2); 
for i, (f, m) in enumerate(((308, 60), (326, 64), (343, 67), (358, 72), (373, 76))):
    add(sweep(1250, 420, .28), T(f-6), .14, 0, .3); [add(box(m+q), T(f+1)+.03*k, .22, 0, .5) for k, q in enumerate((0, 4, 7, 12))]; add(pluck(m-12, .3), T(f+1), .30)
add(gum(1.), T(309), .7); [add(tik(700+70*k, .06), T(309)+k*.04, .25) for k in range(5)]; add(pat(240, .12), T(327), .7); add(tik(1300, .08), T(327), .3)
add(hisirt(.35, 4), T(341), .45); add(sweep(300, 480, .3), T(343), .14); [add(pat(420+40*k, .06), T(359+k), .34, .1*k-.2) for k in range(5)]; [cik2(T(360+4*k), .30, 1.6+.12*k, .3*(-1)**k) for k in range(3)]
add(gum(1.4), T(374), 1., -.1, .2); add(kes(load('ayimm'), .7, .04, .2), T(379), .34, -.2)
# 7) ohh
for k in range(3): devses(T(394+3*k), .10, 120+14*k, 130+14*k, .22)
devses(T(404), 1.05, 150, 96, .60, 5, .035); add(kes(yavas(load('mirilti'), .7), 1.5, .2, .4), T(408), .30, 0, .3); [akor(c, T(400)+k*.8, 1., .13) for k, c in enumerate(('F', 'C'))]
mel([79, 84, 86, 88, 0, 86, 84, 91], T(410), .16, .22, box, .2, .6); add(sweep(500, 900, .15), T(408), .12)
# 8) bulutlarin ustunde: ninni
[akor(c, T(441)+k*.75, 1.05, .12) for k, c in enumerate(('C', 'Am', 'F', 'G'))]; mel([67, 72, 74, 76, 0, 74, 72, 69, 67, 0, 71, 0], T(443), .24, .30, piano, .1, .6); arp('C', T(441), .19, 4, 3 and .10); arp('Am', T(459), .19, 4, .10); arp('F', T(477), .19, 4, .10); arp('G', T(495), .19, 4, .10)
add(sweep(180, 420, .9), T(441), .10, 0, .5); add(hisirt(.9, 8), T(441), .22); civ(T(468), .32, 1.05, -.2); cik2(T(478), .24, 1.7, .2); cik2(T(486), .22, 1.9, .3); devses(T(488), .45, 104, 118, .20)
# 9) kar tanesi... ha... ha...
add(sweep(1900, 1300, .36), T(513), .07, .2, .6); add(box(96, .8), T(522), .26, 0, .7); [add(hisirt(.07, 3), T(523)+k*.12, .14) for k in range(3)]
for f, d, a, b_, g in ((525, .36, 118, 190, .42), (539, .36, 135, 225, .50), (551, .62, 150, 300, .58)): devses(T(f), d, a, b_, g, 8, .03); add(kes(ugul(d+.1, 1200), d, .12, .04), T(f), .30)
[add(yay(m, 1.95, 1.2, .04), T(523), .09, 0, .5) for m in (55, 56, 62, 65)]; [add(pluck(52+k, .18), T(525)+1.9*(1-(1-k/16)**1.5), .16+.01*k) for k in range(16)]; civ(T(533), .3, .9, -.4); cik2(T(546), .3, 1.6, .4)
# HAPSUU
add(yavas(load('hapsu'), .62)[:int(1.3*SR)], T(571), .75, 0, .4); add(load('dev')[:int(1.1*SR)], T(571), 1.2, 0, .3); add(gum(1.7), T(571), 1.2, 0, .4); w_ = rng.normal(0, 1, int(.9*SR)); w_ = alcak(w_, 3200); n = tt(.9); add(w_[:len(n)]*np.exp(-n*3.6)*np.minimum(n/.01, 1), T(571), .75, 0, .4); devses(T(571), .5, 260, 90, .6, 12, .05)
# 10) aya dogru
add(sweep(1500, 330, 1.95, .8), T(586), .15, 0, .6); add(vizz(1900, 420, 1.9, 7, .05), T(587), .07, .1, .6); ortam('ruzgar', 583, 634, .30)
for k in range(8): cik2(T(587)+k*.20, .34*(1-.10*k), 1.5+.12*(k % 4), .6*(-1)**k*(1-k/9))
civ(T(588), .5, 1.2, -.3); civ(T(599), .30, 1.3, -.2); add(kes(load('ayi'), .8, .02, .3), T(592), .26, .2, .5); [add(box(m), T(590)+k*.11, .13, .3*(-1)**k, .8) for k, m in enumerate((91, 88, 86, 84, 79, 76, 74, 72, 67, 64, 62, 60))]
add(pat(180, .16), T(634), 1., .1, .5); add(gum(.8), T(634), .7, .1, .5); add(tik(1500, .3), T(634), .5, .1, .7); add(kes(load('cam'), .4, .005, .15), T(635), .16, .1, .5)
for k, f in enumerate((645, 646.5, 647.6, 648.8)): add(vizz(118, 116, .05, 50, .02), T(f), .22, 0, .3); add(tik(2100-200*k, .05), T(f), .35, 0, .5)
add(sweep(900, 60, .5), T(650), .26, 0, .5); add(tik(500, .15), T(650), .5, 0, .6); civ(T(660), .42, .85, .1)
exec('# yanki (dairesel'+son_)
