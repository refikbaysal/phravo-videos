KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
ritim(T(1), .30, ('C', 'F', 'G'), 6, .6)                       # merakli giris
konus(T(3), 'uuu?', 400, .30); konus(T(15), 'hı-hı', 380, .24)
add(vus(.3), T(27), .30); add(sweep(420, 1100, .32), T(29), .12); add(sweep(1100, 480, .26), T(37), .11); add(pop(420), T(43), .34); add(load('gulp'), T(45), .40)
ye(48, 3, .20); konus(T(57), 'mmm', 330, .26)
[add(tik(1500), T(f), .13) for f in (61, 66)]                  # sessizlik
add(boing(330, .4), T(71), .24); konus(T(73), 'o-o?', 400, .30)
add(vizz(180, 900, 1.35, 11, .05), T(72), .15); [add(box(60+2*k, .5), T(75)+k*.105, .14) for k in range(11)]; add(yuvarla(1.3), T(74), .12)
add(sweep(300, 160, .16), T(102), .18)
# buhar ve hoplama
ritim(T(107), .20, ('G', 'C', 'G', 'F'), 10, .62)
add(vizz(1500, 2100, 2.0, 7, .03), T(105), .055); add(hisirt(2.2, 3), T(103), .13)
for a, b, h in ((107, 119, 480), (125, 139, 540), (145, 157, 500)): add(gum(.7), T(a), .30); add(vus(.35, 500, 4500), T(a), .34); ciglik(T(a), .46, h, .30); add(boing(230, .4), T(b), .24); add(gum(.6), T(b), .24)
# puf ve poz
add(sweep(220, 420, .22), T(159), .12); add(pop(300, .14), T(165), .42); add(vus(.45, 300, 1500), T(165), .30); konus(T(165), 'pu', 300, .24)
add(vizz(900, 260, .5, 5, .02), T(166), .09); konus(T(177), 'ooo!', 380, .28)
mel([72, 76, 79, 84], T(181), .10, .20); ritim(T(187), .15, ('C', 'C'), 3, .45); sirilti(T(187), 5, 84, .10); guldur(T(189), 3, 380, .24)
bitir()
