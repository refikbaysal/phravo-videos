KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
for a, b, ns in ((5, 27, (60, 62, 64)), (51, 69, (62, 64, 65)), (93, 111, (64, 65, 67)), (135, 171, (60, 62, 64, 65, 67, 69))):
    [add(pluck(m, .3), T(a+6)+k*(b-a-8)/24/len(ns), .20, .2*(-1)**k) for k, m in enumerate(ns)]; add(pat(190, .08), T(a+7), .22); add(pat(200, .08), T(a+7)+.03, .18)
for i, (b, tn) in enumerate(((27, 420), (69, 470), (111, 440), (171, 400))):
    konus(T(b)-.16, 'ce', tn*.9, .26); konus(T(b), 'eee!', tn, .40); add(pop(480+60*i), T(b), .24); add(steel((72, 74, 76, 79)[i]), T(b), .12, 0, .4); add(vus(.25, 400, 2200), T(b)-.05, .14)
guldur(T(38), 3, 470, .24); guldur(T(80), 3, 500, .24); guldur(T(122), 4, 480, .26)
konus(T(150), 'hi-hi', 500, .18); ritim(T(172), .20, ('C', 'G'), 6, .55); mel([72, 76, 79, 84, 79], T(174), .16, .14, steel); add(tik(3000), T(181), .08); konus(T(186), 'yee!', 380, .30)
bitir()
