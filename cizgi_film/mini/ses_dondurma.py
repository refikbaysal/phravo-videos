KARE = 204; TOHUM = 21; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
# dans (1-33): neseli ritim; vurus 8 kare
B = 8/24
ritim(T(1), B, ('C', 'F'), 5, .6); mel([72, 76, 79, 76, 77, 81, 79, 76], T(1), B/2, .15, steel)
konus(T(3), 'la-la-li!', 430, .24, -.2); add(vus(.5, 300, 1800), T(5), .22, .4); add(boing(330, .4), T(21), .22, .4); konus(T(27), 'hii!', 620, .22, .4)
# erime: yavaslayan bas + damlalar
for i, k in enumerate((41, 50, 59, 68, 76, 84, 91, 98, 104)): add(bas((45, 44, 43, 42)[i % 4], .28), T(k), .34); add(firca(), T(k)+.12, .10, .3)
add(vizz(520, 260, 1.1, 7, .05), T(45), .10, -.1); add(damla(1100), T(37), .28, -.2)
for i, k in enumerate((49, 57, 65, 72, 79, 85, 91, 97, 103, 109, 117, 126, 135)): add(damla((800, 980, 700, 1080)[i % 4]), T(k), .24, (-.3, .1, -.1, .3)[i % 4])
konus(T(51), 'o-o?', 380, .26, -.2); add(vizz(300, 170, 1.2, 5, .08), T(79), .10, -.2)
ciglik(T(66), .45, 430, .22, -.2); konus(T(82), 'a-ya-ya-ya-ya!', 450, .25, -.2)
konus(T(61), 'e-e-e?', 640, .20, .4); konus(T(76), 'na-na-na?', 660, .18, .4); konus(T(97), 'hmmm', 560, .16, .4)
# hah! + semsiye
add(box(88, 1.), T(113), .22, .3); add(box(95, 1.), T(113)+.06, .16, .3); konus(T(113), 'haa!', 640, .28, .4); add(vus(.35, 300, 2400), T(117), .26, .2)
add(pop(380, .14), T(129), .45); add(vus(.2, 500, 1500), T(129), .22); add(pat(300, .1), T(139), .38); add(tik(1500), T(139), .15)
# golge: oh be
konus(T(143), 'ooh', 330, .22, -.2, .22); arp('F', T(143), .11, 5, .10)
add(pop(520, .12), T(160), .60); add(boing(260, .5), T(161), .30); sirilti(T(163), 6, 79, .07)
# ikisi guler
ritim(T(165), B, ('C',), 3, .55); mel([79, 76, 84], T(165), B, .14, steel); guldur(T(167), 4, 430, .22, -.2); guldur(T(170), 3, 640, .16, .4)
# gunes de terler
add(damla(1300), T(183), .34, .4); add(vizz(1100, 520, .55, 6, .03), T(186), .10, .4); konus(T(191), 'e-he?', 600, .22, .4, .11); add(pluck(60, .3), T(197), .16); add(pluck(67, .25), T(197)+.02, .12)
bitir()
