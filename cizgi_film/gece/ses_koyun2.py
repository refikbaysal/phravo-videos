KARE = 612; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
NINNI_A = [72, 67, 69, 67, 64, 65, 69, 67, 62]; NINNI_B = [72, 67, 69, 67, 64, 65, 62, 59, 60]
def mee(t0, ton=420, d=.45, g=.22, pan=0., egim=.9): n = tt(d); x = hece('e', ton, ton*egim, d, .01, .06)*(.62+.38*np.sign(np.sin(TAU*11*n))*np.minimum(1, n/.08)); add(alcak(x, 3800), t0, g, pan, .2)
def cin(t0, g=.07, pan=0.): t = tt(.5); add(sum(np.sin(TAU*f*t)*a for f, a in ((2350, 1), (3520, .4), (4710, .2)))*np.exp(-t*11)*np.minimum(t/.002, 1), t0, g, pan, .35)
def tep(f0, f1, adim, g=.16, pan=0., p=170): [add(pat(p*(1+.15*(k % 2)), .08), T(f0)+k*adim/24, g, pan, .08) for k in range(int((f1-f0)/adim))]
def al(f0, f1, g=.4, h=1., pan=0.):       # nefes alis: hirr
    d = (f1-f0)/24; n = tt(d); u = n/d; x = rng.normal(0, 1, len(n)); x = alcak(x, 900*h); x /= np.abs(x).max(); p = TAU*np.cumsum((24+10*u)*h)/SR; hr = np.maximum(0, np.sin(p))**2; t_ = np.sin(TAU*np.cumsum(78*h*(1+.35*u))/SR)+.5*np.sin(TAU*np.cumsum(156*h*(1+.35*u))/SR); e = np.minimum(1, n/.12)*np.minimum(1, (d-n)/.10)*(.45+.55*u); add((x*.9+t_*.35)*(.22+.78*hr)*e, T(f0), g, pan, .18); add(vus(d, 200, 1300), T(f0), g*.45, pan, .1)
def ver(f0, f1, g=.3, h=1., pan=0.):      # nefes veris: puf-fuuu
    d = (f1-f0)/24; n = tt(d); u = n/d; x = rng.normal(0, 1, len(n)); x = alcak(x, 1500*h)-alcak(x, 350*h); x /= np.abs(x).max(); e = np.minimum(1, n/.05)*(1-u)**.7; fl = .75+.25*np.sin(TAU*15*n); add(x*e*fl, T(f0), g*.9, pan, .2); add(np.sin(TAU*np.cumsum(620*h*(1-.35*u)*(1+.02*np.sin(TAU*7*n)))/SR)*e, T(f0), g*.16, pan, .3); add(pat(130*h, .1), T(f0), g*.6, pan)
def tut(m, d=.36, w=1.):                  # trompet cicegi
    t = tt(d); vib = 1+.006*np.sin(TAU*5.5*t)*np.minimum(1, t/.15); p = TAU*np.cumsum(hz(m)*vib*(1-.03*np.exp(-t*40)))/SR; x = sum(np.sin(p*k)*a for k, a in ((1, 1), (2, .55), (3, .38), (4, .16), (5, .08))); return x*np.minimum(1, t/.025)*np.minimum(1, (d-t)/.09)*w*.55
for k in range(24): [add(np.sin(TAU*3900*tt(.03))*np.hanning(int(.03*SR)), .3+k*1.05+q*.055, .009, .6*(-1)**k, .3) for q in range(3)]
# 1
[add(box(m+12, 1.2), .02+k*.16, .12, 0, .5) for k, m in enumerate((67, 64))]; al(7, 30, .46); mee(T(14), 540, .30, .15, -.3, 1.2); mee(T(18), 470, .30, .12, .3, 1.2); cin(T(16), .05); cin(T(22), .05)
ver(31, 54, .36); add(vus(.5, 300, 1800), T(31), .2); mee(T(33), 600, .42, .18, -.2); mee(T(34), 500, .40, .14, .3); add(gum(.7), T(47), .26, 0, .1); cin(T(48), .08); [add(pop(520-90*k, .08), T(53)+k*.07, .07, .3*(-1)**k) for k in range(2)]
# 2
al(59, 85, .44); tep(64, 80, 3.6, .15, 0, 150); mee(T(66), 480, .40, .13, .2); mee(T(72), 610, .55, .16, -.1, 1.1); [cin(T(f), .05) for f in range(62, 112, 7)]
ver(87, 116, .34); add(vus(.4, 300, 2000), T(84), .22); mee(T(89), 640, .45, .15, -.2); add(tut(76, .30), T(94), .17, .1, .4); add(tut(79, .34), T(102), .17, .1, .4); tep(92, 106, 3.6, .13, .2, 150); mee(T(97), 480, .35, .12, .3)
# 3 bos bakis
[add(pluck(m, .5), T(f), .19, 0, .25) for f, m in ((121, 50), (125, 50), (142, 48))]; ver(128, 142, .28); [cin(T(f), .05) for f in (130, 134, 138)]; al(145, 153, .26); konus(T(142), 'ohh', 400, .10, 0, .2)
# 4 papatyalar
P_ = [55, 59, 62, 64, 67, 71]
for i, f in enumerate((156, 160, 162, 166, 168, 172)): add(pop(380+60*i, .10), T(f), .22, -.3+.12*i); add(pluck(P_[i], .4), T(f), .20, 0, .2)
konus(T(174), 'mm-hm', 420, .15, 0, .12); al(177, 193, .40); ver(193, 210, .38); [add(pop(700+70*k, .07), T(193)+k*.028, .16, .5*(-1)**k) for k in range(6)]; add(vus(.4, 400, 2400), T(193), .22); mee(T(195), 610, .38, .16, 0, 1.2); mee(T(197), 480, .32, .11, -.4); mee(T(196), 380, .34, .11, .4); cin(T(194), .08)
# 5 Topak tikac
al(211, 233, .50); tep(214, 221, 2.2, .16, .2, 150); mee(T(218), 290, .60, .22, .1, 1.25); add(gum(.9), T(232), .44); add(pop(240, .16), T(232), .34); add(boing(120, .4), T(233), .12)
[add(tik(1500), T(f), .045, .3*(-1)**i) for i, f in enumerate((240, 246, 252))]; konus(T(249), 'mee-he', 260, .16, 0, .16); add(vizz(130, 330, .72, 13, .06), T(253), .15, 0, .1); add(alcak(vizz(65, 170, .72, 24, .1), 700), T(253), .22); konus(T(263), 'oo-oo?', 280, .18, 0, .14)
add(gum(1.2), T(270), .44); add(pop(330, .2), T(270), .36); ver(270, 288, .34); add(sweep(420, 1300, .75, .8), T(271), .05, .1, .4); mee(T(271), 330, .75, .22, 0, 1.5)
# 6 gokte kaybolur
add(sweep(1250, 640, .75), T(289), .045, .2, .5); mee(T(290), 330, .40, .06, .2, .8); konus(T(294), 'oooo', 440, .12, 0, .2); add(steel(96, .9), T(308), .08, .3, .6); sirilti(T(309), 3, 96, .03, .05)
# 7 fikir
ver(325, 343, .24); add(tut(76, .30), T(331), .19, .3, .4); add(tut(79, .36), T(338), .19, .3, .4); cin(T(334), .05); [add(steel(m, .8), T(344)+k*.07, .10, .2, .5) for k, m in enumerate((79, 84, 91))]; mee(T(347), 560, .32, .17, -.1, 1.35); add(hisirt(.14, 5), T(358), .08, .3)
for k, m in enumerate([60, 0, 64, 60, 67, 0]): (add(pluck(m, .35), T(346)+k*.16, .20, .1, .2) if m else None)
# 8 ruzgara karsi
ver(369, 397, .36); tep(370, 394, 4.2, .20, .1, 150); [add(bas(m, .35), T(370)+k*.25, .26) for k, m in enumerate((43, 43, 46, 48))]; [cin(T(f), .05) for f in (373, 381, 390)]; konus(T(376), 'hm-ngh', 380, .11, .1, .2)
al(398, 409, .46); add(vus(.4, 300, 2000), T(399), .2); add(pop(300, .14), T(408), .36); add(boing(240, .35), T(409), .10); tep(417, 420, 1.5, .18, .1)
# 9 ninni: cicek calar
al(424, 433, .16, 1.2); akor('C', T(432), 1.3, .10); akor('Am', T(451), 1.2, .10); akor('F', T(468), 1.0, .10); akor('G', T(482), 1.0, .09)
for f, m in zip((434, 441, 446, 451, 461, 466, 471, 476, 481), NINNI_A): add(tut(m, .36 if f not in (451, 481) else .62), T(f), .22, 0, .45); add(box(m+12, 1.4), T(f), .10, .2, .6)
mee(T(442), 540, .30, .10, -.3, 1.2); [cin(T(f), .03, -.2) for f in (446, 461, 476)]
# 10 devrilirler
akor('C', T(495), 1.2, .10); akor('Am', T(514), 1.1, .10); akor('F', T(530), .9, .10)
for f, m in zip((496, 502, 507, 512, 519, 525, 530, 536, 541), NINNI_B): add(tut(m, .34), T(f), .15, .2, .5); add(box(m+12, 1.6), T(f), .15, -.1, .6)
add(sweep(520, 200, .36), T(506), .05, .2, .2); add(gum(.8), T(515), .34, .2); add(gum(.5), T(522), .20, .3); add(kes(hece('a', 420, 260, .62, .02, .12), .61, .1, .25), T(513), .16, -.2, .3); add(gum(.45), T(537), .18, -.2); cin(T(537), .05)
# 11
akor('C', T(547), 1.7, .10)
for f, m in zip((549, 555, 560), (72, 67, 69)): add(tut(m, .34), T(f), .13, 0, .5); add(box(m+12, 1.6), T(f), .13, .1, .6)
add(sweep(1100, 380, .5), T(550), .05, .3, .3); add(gum(1.), T(562), .40, .25); add(boing(160, .4), T(562), .14, .25); cin(T(563), .06, -.2); add(gum(.4), T(571), .14, .25)
[add(box(m, 1.5), T(f), .10, 0, .6) for f, m in ((566, 76), (573, 72))]
al(581, 597, .40, 1.35, .3); add(tik(1500), T(594), .06, -.2); add(pluck(50, .5), T(596), .20, -.1); ver(599, 611, .30, 1.35, .3); konus(T(601), 'ohh', 400, .13, -.2, .24)
bitir()
