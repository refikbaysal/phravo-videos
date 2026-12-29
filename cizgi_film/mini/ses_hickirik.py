KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
def hik(f, ton=430, g=.42, d=.10): add(hece('i', ton, ton*1.9, d, 0, .05), T(f), g, 0, .15); add(pop(620*ton/430, .09), T(f)+.07, g*.8, 0, .15)
ritim(T(1), .30, ('C', 'F', 'G', 'C'), 8, .55)
for f0, n, t in ((9, 10, 400), (31, 10, 440), (49, 12, 500)): hik(f0, t); add(boing(210, .35), T(f0), .16); add(pat(200), T(f0+n), .30); add(tik(1900), T(f0+16), .22, -.3); add(tik(2300), T(f0+20), .13, -.3)
konus(T(21), 'ı?', 330, .22); konus(T(56), 'oo', 340, .2)
add(vus(.2, 400, 1800), T(64), .3); add(pat(260), T(70), .40)
for f0, t in ((79, 300), (93, 350), (107, 410)): add(hece('u', t, t*1.7, .10, 0, .02), T(f0), .30, 0, .1); add(boing(130, .3), T(f0), .22)
add(vizz(180, 720, (124-74)/24, 14, .06), T(74), .10); bizir(T(82), 1.7, .16)
[add(bas(48+k), T(75)+k*.24, .30) for k in range(9)]
ciglik(T(125), .55, 470, .42); add(gum(1.), T(125), .60); add(boing(150, .6), T(125), .30); add(vus(.5, 300, 2600), T(125), .30)
[add(pop(480+70*k, .08), T(125)+.03*k, .26, .6*(-1)**k) for k in range(9)]
[add(tik(1700+130*k), T(140)+.035*k, .20, .6*(-1)**k) for k in range(11)]
add(gum(.7), T(143), .30); konus(T(148), 'hı?', 330, .22)
ritim(T(159), .30, ('F', 'C'), 3, .45); sirilti(T(157), 6, 84, .08, .06); konus(T(161), 'ohaaa', 330, .26, egim=.8)
hik(185, 620, .40, .07); add(tik(2200), T(197), .20, .2)
add(pluck(60), T(191), .16); add(pluck(55), T(195), .16); add(pluck(72), T(199), .10)
bitir()
