import sys; _p = sys.path.pop(0); import dis, inspect; sys.path.insert(0, _p)
KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
ritim(T(1), .30, ('C', 'F', 'C', 'G'), 13, .50)                       # kopuk buyurken neseli ritim, sessizlikte susar
add(sweep(1500, 520, .48), T(1), .10); add(damla(700), T(13), .45); add(pat(260), T(13), .30); konus(T(15), 'uu?', 430, .30)
for k in range(8): add(kes(hisirt(.24, 5), .23, .04, .08), T(27+k*7.2), .16+.012*k, .3*(-1)**k)      # ovma
konus(T(31), 'la-la-li-la', 440, .24, hiz=.20)
for k in range(12): add(pop(420+45*k, .10), T(30+k*5), .13+.006*k, .35*(-1)**k)                       # kopuk toplari
konus(T(60), 'oo?', 420, .34); konus(T(72), 'e-e-e?', 440, .28)
for f, q in ((92, 620), (98, 760), (104, 480)): add(pop(q, .14), T(f), .50); add(pat(180), T(f), .16)     # goz, goz, gaga
add(hece('a', 330, 430, .24, .02, .20), T(109), .20); add(hece('a', 360, 640, .42, .03, .22), T(116), .30)     # haa... haaa...
h = load('hapsu'); print('hapsu sn', len(h)/SR)
ciglik(T(126), .26, 520, .34); add(kes(hisirt(.5, 3), .5, .005, .30), T(127), .50); add(gum(1.), T(127), .55); add(vus(.45), T(127), .50)
for k in range(9): add(pat(170+22*(k*5 % 7), .10), T(135+k*2.1), .24-.015*k, .6*(-1)**k); add(damla(500+60*(k*3 % 5)), T(136+k*2.1), .10, .5*(-1)**k)
add(boing(260, .7), T(134), .30); add(tik(1800), T(147), .12); add(tik(1800), T(153), .12); konus(T(155), 'aa?', 460, .34)
for k in range(5): add(bas((43, 0, 46, 48, 43)[k] or 43), T(168)+k*.22, .42*(1-.08*k)); add(firca(), T(168)+(k+.5)*.22, .14)   # havali yuruyus basi
add(vus(.30, 400, 2600), T(177), .24); add(boing(340, .35), T(184), .18); konus(T(186), 'ye-ee', 380, .32); add(zil(6000, .3), T(190), .16); sirilti(T(185), 4, 84, .07)
bitir()
