KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
ritim(T(1), .30, ('C', 'F', 'C', 'G'), 16, .50)
# dokunma + dibidibi
for f0, n, g in ((9, 4, .16), (29, 7, .20)):
    add(pop(420), T(f0-3), .22); add(boing(230 if f0 < 20 else 300, .5), T(f0), .30)
    for k in range(n): add(damla(760 if k % 2 else 980), T(f0+2+4*k), g*(1-.09*k), .3*(-1)**k)
konus(T(11), 'u?', 400, .22); konus(T(33), 'o-oo!', 400, .30)
[add(pat(300), T(f), .30) for f in (55, 57)]
# uc cekis
for f0, d, b, g in ((61, .34, 420, .15), (83, .38, 560, .17), (103, .72, 900, .19)): add(vizz(190, b, d, 13, .05), T(f0), g)
konus(T(62), 'uu', 300, .22); konus(T(84), 'uu', 340, .24); konus(T(104), 'iii', 380, .28)
# cat
add(pop(720, .14), T(121), .45); add(tik(1900, .06), T(121), .35); add(pat(260), T(121), .40); add(gum(.6), T(121), .25); add(vus(.25), T(121), .22)
konus(T(125), 'aa?', 420, .28); add(vus(.25), T(134), .20); add(damla(620), T(141), .22); add(damla(820), T(145), .22)
# kahkaha
ritim(T(149), .30, ('C', 'F'), 4, .55); guldur(T(150), 6, 400, .32); guldur(T(167), 4, 420, .28)
# pit
add(pop(1000, .10), T(181), .45); add(box(88, .6), T(181), .22); konus(T(185), 'oo!', 460, .26)
add(box(84, .4), T(195), .14); add(box(91, .4), T(197), .14); guldur(T(194), 3, 450, .28)
bitir()
